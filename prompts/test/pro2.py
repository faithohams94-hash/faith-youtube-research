"""PRO v2 video prompts (Scenes 14-20) for Grok Imagine.

Built on pro.py, with these changes:
- FACE LOCK and EYE LOCK sit at the top of every prompt: no melting or morphing, eyes stay identical.
- Eyes that are closed (sleeping) are locked closed, so no gaze or blink rules contradict them.
- WHO IS WHO: each person is named once by their clothes and place in the frame.
- SECOND-BY-SECOND table: each time slot lists the action or spoken line, then each person's
  EMOTION, BODY language and FACE expression.
- Hands stay still unless an action moves them. Random fidgets are the main cause of glitches.
- Shouted lines are delivered firmly, without screaming.
"""
import re
import render_all as r
from pro import TONE, sec, ts

FACE = {  # subtle facial expression per emotion
 "ANGRY": "jaw set, brows slightly lowered, lips pressed",
 "COLD": "still face, eyes slightly narrowed",
 "SAD": "eyes glistening, brows slightly raised in the middle, mouth soft",
 "CRYING": "eyes red and wet, a tear or two on the cheek, lips trembling slightly",
 "SHOCKED": "eyes a little wider, lips slightly parted",
 "AFRAID": "brows drawn together, eyes alert, a small swallow",
 "DESPERATE": "searching eyes, brows lifted, lips slightly parted",
 "HAPPY": "a real smile that reaches the eyes",
 "TENDER": "soft eyes, a small warm smile",
 "DETERMINED": "steady eyes, a calm firm mouth",
 "CURIOUS": "eyebrows lifted a little, head slightly tilted",
 "CALM": "relaxed face, soft natural expression",
}
BODY = {  # subtle body language per emotion
 "ANGRY": "shoulders set, very still, upright",
 "COLD": "upright and still, chin slightly raised",
 "SAD": "shoulders slightly lowered, head a little bowed",
 "CRYING": "shoulders slightly shaking, slow unsteady breaths",
 "SHOCKED": "goes still, breath held for a moment",
 "AFRAID": "slightly drawn back, shallow breathing",
 "DESPERATE": "leaning slightly forward",
 "HAPPY": "relaxed open shoulders",
 "TENDER": "leaning gently toward the other person",
 "DETERMINED": "upright, steady breathing",
 "CURIOUS": "leaning in slightly",
 "CALM": "relaxed, natural breathing",
}
FEEL = {"ANGRY": "angry, held in", "COLD": "cold", "SAD": "sad", "CRYING": "deeply hurt", "SHOCKED": "shocked", "AFRAID": "afraid",
        "DESPERATE": "desperate", "HAPPY": "happy", "TENDER": "tender", "DETERMINED": "determined", "CURIOUS": "curious", "CALM": "calm"}
CHANGE_TO = {"CRYING": "CRYING", "ANGRY": "ANGRY", "SHOCKED": "SHOCKED", "HAPPY": "HAPPY"}

FACE_LOCK = ("FACE LOCK: every face stays exactly the face in the start image in every frame: the same face shape, eyes, nose, lips, jawline, "
             "skin tone, hairline and age. Faces stay solid, sharp and real while talking, turning or moving; no melting, morphing, warping, "
             "stretching, blurring or smearing; no change of identity.")
EYE_OPEN = ("EYE LOCK: real human eyes that never change: both the same size and shape, clear whites, round irises, pupils centred and aligned, "
            "small natural catchlights, sharp focus. The eyes do not drift, cross, wander, roll, bulge or change colour. Natural quick blinks every "
            "3 to 5 seconds. Each person looks at the person or thing they are with, never into the lens.")
EYE_SHUT = "EYE LOCK ({who}): eyes stay gently closed for the whole clip (asleep); eyelids smooth and natural, never opening."


def asleep(s, k):
    return bool(re.search(r"\basleep|eyes (closed|shut)|sleeping", r._flow_face(s, k)))


def face_text(s, k, emo):
    f = r._flow_face(s, k)
    for a, b in ((r"\broaring\b", "firm"), (r"\bshouting\b", "firm"), (r"\bsobbing\b", "crying softly"), (r"\bterrified\b", "frightened"),
                 (r"squeezed shut", "closed"), (r"^at the start of the moment, the feeling just beginning: ", "")):
        f = re.sub(a, b, f)
    if asleep(s, k):
        return f
    return f"{f}; {FACE[emo]}" if FACE[emo].split(",")[0] not in f else f


def tone_for(s, k, line):
    shout = re.search(r"\b[A-Z]{3,}\b", line) or line.count("!") >= 2
    if shout:
        return "calls out firmly and clearly, strong but not screaming"
    return TONE[r.arc_name(s, k)]


def shot_tag(scn, s, k, who_tag):
    """The person described by the clothes they wear IN THIS SHOT (the per-shot wardrobe wins over the scene default)."""
    full = who_tag(scn, k)
    base, _, wear = full.partition(" in ")
    m = re.search(r"\bwears? (.+?)(?=;| and is | and has |, |\.|$)", r._flow_state(s, k))
    if m:
        wear = re.sub(r"^(only )?(his|her|their) ", "", m.group(1).strip())
        wear = ("an " if wear[:1].lower() in "aeiou" else "a ") + wear if not re.match(r"^(a|an|the)\b", wear) else wear
    wear = re.split(r" (?:in|at) the ", wear)[0].strip()
    return f"{base} in {wear}" if wear else base


def video_pro2(scn, s, start_text, accent_short, who_tag, clean_action):
    _wt = who_tag
    who_tag = lambda scn_, k: shot_tag(scn_, s, k, _wt)
    s = r.fit_length(s)
    dur, who = s.get("dur", 10), s["who"]
    nm = lambda k: r.name(k).title()
    L = [f"SET GROK TO {dur} SECONDS, HIGHEST QUALITY (1080p). START IMAGE: {start_text}.",
         "ORDER TO GROK: follow every line below exactly. Same faces, same eyes, every action done fully at its time, the exact words from the "
         "right person, real and subtle emotion. Add nothing, leave nothing out."]
    L.append(f"SCENE: {r.desound(r._flow_clean(s['scene']))}")

    # ---- locks
    if who:
        L.append(FACE_LOCK)
        shut = [k for k in who if asleep(s, k)]
        if len(shut) < len(who):
            L.append(EYE_OPEN)
        for k in shut:
            L.append(EYE_SHUT.format(who=nm(k)))

    # ---- who is who
    if who:
        tags = [f"{nm(k).upper()} = {who_tag(scn, k)}" for k in who]
        L.append("WHO IS WHO: " + "; ".join(tags) + ".")
        pos = r._positions_only(s.get("_block"))
        if pos:
            L.append(f"PLACES: {r._flow_clean(pos)} Nobody swaps sides; seated people stay seated unless an action says otherwise.")
        prev = s.get("_prev")
        if prev and prev.get("timeline") and set(prev.get("who") or []) & set(who):
            L.append(f"CONTINUITY: 0:00 starts exactly where the last clip ended ({r.desound(prev['timeline'][-1][1]).rstrip('.')}).")
        if s.get("_state"):
            L.append(f"KEEP: {r._flow_clean(s['_state'])}")

    # ---- build time slots from actions + dialogue
    say = [(sec(t.split("-")[0]), sec(t.split("-")[1]), o, line) for t, o, line in s["dialogue"]]
    acts = []
    for t, a in s["timeline"]:
        a2 = clean_action(r.desound(a))
        if not a2:
            continue
        x0, y0 = sec(t.split("-")[0]), sec(t.split("-")[1])
        for x, y, _, _ in say:                                  # never start an action in the middle of a line
            if x < x0 < y and y0 > y:
                x0 = y
        acts.append((x0, min(y0, dur), a2.rstrip(".")))
    cuts = sorted({0, dur} | {x for x, _, _ in acts} | {y for _, y, _ in acts} | {x for x, _, _, _ in say} | {y for _, y, _, _ in say})
    cuts = [c for c in cuts if 0 <= c <= dur]
    ch = s.get("_change")
    ch_at = max([c for c in cuts if ch and c <= ch["at"]] or [0]) if ch else None

    def emo_at(k, t):
        e = r.arc_name(s, k)
        if ch and ch["who"] == k and t >= ch_at:
            e = CHANGE_TO.get(ch["kind"], e)
        return e

    def feel_of(k, e):
        if ch and ch["who"] == k and e == "CRYING" and (re.search(r"happy|smil", ch["face"]) or r.arc_name(s, k) in ("TENDER", "HAPPY")):
            return "moved to tears (happy, touched)"
        return FEEL[e]

    rows, last_state, last_spk = [], {}, None
    for a, b in zip(cuts, cuts[1:]):
        if b <= a:
            continue
        parts = []
        spk_now = None
        for x, y, o, line in say:
            kd, k, _ = r.parse_owner(o)
            if x <= a < y and kd == "on" and k in r.C:
                spk_now = k
        for x, y, o, line in say:
            if x == a:
                kd, k, look = r.parse_owner(o)
                if kd == "on" and k in r.C:
                    parts.append(f"SPEAKS: {who_tag(scn, k).upper()} ({nm(k)}) says \"{line}\" - {tone_for(s, k, line)}, {accent_short.get(k, 'a Nigerian accent')}; "
                                 + ("everyone else keeps lips closed" if len(who) > 1 else "mouth closed after the line"))
                elif kd == "x":
                    parts.append(f"SPEAKS: {k} ({look}) says \"{line}\"")
                else:
                    parts.append(f"VOICE {'from the phone' if kd == 'phone' else 'off-camera'}: \"{line}\"; everyone in the frame keeps lips closed")
        act = [t for x, y, t in acts if x <= a < y]
        if spk_now:
            last_spk = spk_now
        def _who_pron(t):
            m = re.match(r"^(He|She)\b", t)
            if not m:
                return t
            fem = m.group(1) == "She"
            cand = [k for k in who if (k in r.FEM) == fem]
            pick = cand[0] if len(cand) == 1 else (last_spk if last_spk in cand else None)
            return nm(pick) + t[len(m.group(1)):] if pick else t
        act = [_who_pron(t) for t in act]
        if act:
            parts.append("ACTION: " + "; ".join(act))
        elif not parts:
            parts.append("ACTION: everyone holds their position, breathing naturally" + (", lips closed" if who else ""))
        people = []
        moving = bool(re.search(r"\b(runs?|running|walks?|walking|hurr(y|ies)|rush(es)?|steps?|enters?|climbs?|kneels?|stands? up|rises?|turns? to leave|leaves?)\b", " ".join(act).lower()))
        for k in who:
            e = emo_at(k, a)
            st = (e, asleep(s, k), moving)
            if last_state.get(k) == st:
                if spk_now == k:
                    people.append(f"{nm(k)}: speaking, still {feel_of(k, e)}, same face, natural small head and jaw movement with the words")
                elif spk_now:
                    people.append(f"{nm(k)}: listening, still {feel_of(k, e)}, eyes on {nm(spk_now)}, lips closed, natural blinks")
                elif any(re.search(r"\b" + re.escape(r._short(k)) + r"\b", t.lower()) for t in act):
                    people.append(f"{nm(k)}: doing the action, still {feel_of(k, e)}, same face")
                else:
                    people.append(f"{nm(k)}: still {feel_of(k, e)}, same face, breathing naturally")
                continue
            last_state[k] = st
            if asleep(s, k):
                people.append(f"{nm(k)}: EMOTION {feel_of(k, e)} (in a dream) | BODY {BODY[e]} | FACE {face_text(s, k, e)}")
            elif ch and ch["who"] == k and a >= ch_at:
                people.append(f"{nm(k)}: EMOTION {feel_of(k, e)} (changing slowly) | BODY {BODY[e]} | FACE {ch['face']}")
            else:
                body = "moves smoothly and naturally with the action, the feeling shown in the face" if moving else BODY[e]
                people.append(f"{nm(k)}: EMOTION {feel_of(k, e)} | BODY {body} | FACE {face_text(s, k, e)}")
        row = f"{ts(a)}-{ts(b)}  " + ". ".join(parts) + "."
        if people:
            row += "  " + " || ".join(people) + "."
        rows.append(row)
    L.append("SECOND BY SECOND (do each line at exactly its time):")
    L += ["  " + x for x in rows]

    # ---- rules
    if s["dialogue"]:
        L.append("DIALOGUE RULES: only these words, word for word, each line finished before the clip ends. One person speaks at a time; only the "
                 "speaker's lips move, matching every word with natural jaw movement; every other mouth stays closed. Unique natural Nigerian accents, no American or British accent.")
    else:
        L.append("DIALOGUE: none. Every mouth stays closed.")
    hands = []
    for k in who:
        if r.hands_busy_all_shot(scn, s, k):
            hands.append(f"{nm(k)} keeps holding what {'she' if k in r.FEM else 'he'} is holding")
    L.append("ACTION RULES: each action starts at its time and is finished completely, smoothly and at a real human speed, never rushed or "
             "skipped. Bodies stay solid and in proportion; real hands with five fingers; hands rest naturally and only move when an action says so"
             + ("; " + "; ".join(hands) if hands else "") + ". Emotions are subtle and real, never exaggerated. No new people appear; nothing appears or disappears.")
    L.append("ENDING: everyone keeps breathing and moving naturally to the last frame; no freeze, no fade.")
    cov = s.get("_cover")
    cam = "locked, static (a steady camera keeps the faces stable)"
    if cov == "PUSH" and r.arc_name(s, s["_speaker"]) in ("SAD", "CRYING", "ANGRY", "DESPERATE", "TENDER", "SHOCKED", "AFRAID"):
        cam = f"very slow, gentle push-in toward {nm(s['_speaker'])}'s face"
    elif re.search(r"dolly|track|crane|pan", s["camera"].lower()) and not cov and not who:
        cam = s["camera"].rstrip(".").lower() + ", slow and smooth"
    L.append(f"CAMERA: {cam}; one continuous shot, no cuts.")
    L.append(f"LIGHT: {r._flow_clean(s.get('mood') or r.MOODS[scn])}")
    L.append("LOOK: photorealistic 35mm feature film, 1080p, tack-sharp focus on faces and eyes, natural colour, natural skin texture, soft film grain. "
             "Faces, hair, clothes and props stay exactly as in the start image.")
    L.append("SOUND: only the spoken words, clear and close, in natural Nigerian voices; silence otherwise. No music, no sound effects."
             if s["dialogue"] else "SOUND: silence. No dialogue, no music, no sound effects.")
    L.append(f"DURATION: exactly {dur} seconds.")
    L.append("FINAL CHECK: same faces, no melting; same real eyes, no drifting; exact words from the right person; every action done fully at its time; subtle emotion.")
    out = "\n".join(L)
    # stay under Grok's 4,096-character limit: shorten the least important lines first
    SHORT = {
        "FACE LOCK:": "FACE LOCK: every face stays exactly as in the start image (shape, eyes, nose, lips, skin tone, hair, age) in every frame; solid and sharp, no melting, morphing or warping.",
        "EYE LOCK:": "EYE LOCK: real eyes that never change: same size and shape, pupils centred and aligned, clear and sharp, no drifting or crossing; natural blinks every 3 to 5 seconds; nobody looks into the lens.",
        "ACTION RULES:": None,
    }
    steps = [
        lambda L: [re.sub(r"^(LIGHT: [^.]*\.).*$", r"\1", x) for x in L],
        lambda L: [next((v for k, v in SHORT.items() if v and x.startswith(k)), x) for x in L],
        lambda L: [x.replace(" Faces, hair, clothes and props stay exactly as in the start image.", "")
                    .replace(" Nobody swaps sides; seated people stay seated unless an action says otherwise.", " Nobody swaps sides.") for x in L],
        lambda L: [x for x in L if not x.startswith("CONTINUITY:")],
        lambda L: [x.replace("ENDING: everyone keeps breathing and moving naturally to the last frame; no freeze, no fade.", "ENDING: natural movement to the last frame, no freeze.") for x in L],
        lambda L: [x for x in L if not x.startswith("FINAL CHECK")],
        lambda L: [x for x in L if not x.startswith("KEEP:")],
    ]
    for st in steps:
        if len(out) <= 3950:
            break
        L = st(L)
        out = "\n".join(L)
    return out
