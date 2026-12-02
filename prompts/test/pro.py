"""PRO video prompts (Scenes 14-20): the numbered structure that worked for Scenes 1-12, tightened to stay under
4,000 characters, plus: Nigerian accents, dialogue-only sound, lines that fit the clip, eye/face locks, subtle acting."""
import re
import render_all as r

SUBTLE = {
 "ANGRY": "anger held in: a tight jaw, a hard, steady look, controlled breathing",
 "COLD": "a still face, the eyes slightly narrowed, a small thin smile",
 "SAD": "eyes glistening, a small catch in the breath, the shoulders slightly lowered",
 "CRYING": "tears welling, one or two falling, a soft unsteady breath",
 "SHOCKED": "the eyes widening a little, the breath stopping, the body going still",
 "AFRAID": "a quick glance, a swallow, shallow breathing",
 "DESPERATE": "searching eyes, a slight lean forward",
 "HAPPY": "a genuine smile that reaches the eyes",
 "TENDER": "soft eyes, slow gentle movements",
 "DETERMINED": "a steady gaze, a slow breath, an upright posture",
 "CURIOUS": "a slight tilt of the head, the eyebrows lifting a little",
 "CALM": "a relaxed face and natural breathing",
}
TONE = {"ANGRY": "firm, the voice raised a little but controlled, not shouting", "COLD": "quiet and flat", "SAD": "softly, the voice a little unsteady",
        "CRYING": "softly through tears", "SHOCKED": "barely above a whisper", "AFRAID": "quietly, a little shaky", "DESPERATE": "urgently but quietly",
        "HAPPY": "warmly, a light smile in the voice", "TENDER": "gently", "DETERMINED": "steady and calm", "CURIOUS": "curiously", "CALM": "naturally"}
EYES = ("natural human eyes: both the same size and shape, pupils centred and aligned, both looking the same way, a steady gaze, "
        "soft natural blinks every few seconds")

def sec(x):
    m, s_ = x.split(":"); return int(m) * 60 + int(s_)

def ts(x):
    return f"{x // 60}:{x % 60:02d}"

def video_pro(scn, s, start_text, accent_short, who_tag, clean_action):
    s = r.fit_length(s)
    dur, who = s.get("dur", 10), s["who"]
    talkers = list(dict.fromkeys(r.parse_owner(o)[1] for _, o, _ in s["dialogue"] if r.parse_owner(o)[0] == "on" and r.parse_owner(o)[1] in r.C))
    L = [f"SET GROK TO {dur} SECONDS, HIGHEST QUALITY (1080p). START IMAGE: {start_text}.",
         "ORDER TO GROK: make this video with every item below, exactly as written: the exact words and nothing more, every action at its time, "
         "everyone in their places, natural eye contact and real, subtle emotion. Do not add, leave out or change anything."]
    L.append(f"1. SCENE: {r.desound(r._flow_clean(s['scene']))}")
    cov = s.get("_cover")
    if cov in ("WIDE", "PUSH"):
        L.append(f"2. FOCUS: both {r.name(s['_speaker']).title()} and {r.name(s['_partner']).title()} in the frame; {r.name(s['_speaker']).title()} is speaking.")
    elif cov in ("CLOSE", "OTS"):
        L.append(f"2. FOCUS: {r.name(s['_speaker']).title()}'s face while speaking, the mouth clearly visible.")
    elif who:
        L.append(f"2. FOCUS: {', '.join(r.name(k).title() for k in who)}.")
    prev = s.get("_prev")
    if prev and who and prev.get("timeline"):
        L.append(f"2A. CONTINUITY: at 0:00 everyone is exactly as the last clip ended ({r.desound(prev['timeline'][-1][1]).rstrip('.')}): same positions, eyelines, feelings, clothes and props. No reset.")
    if who:
        if s["dialogue"] and len(who) >= 2 and not s.get("split"):
            L.append(f"2B. EYES: they look at each other while talking and listening; nobody looks into the lens. {EYES[0].upper() + EYES[1:]}.")
        else:
            L.append(f"2B. EYES: the gaze follows the person or action they are with; nobody looks into the lens. {EYES[0].upper() + EYES[1:]}.")
        feel = []
        for k in who:
            f_ = r._flow_face(s, k)
            for a_, b_ in ((r"\broaring\b", "firm"), (r"\bshouting\b", "firm"), (r"\bsobbing\b", "crying softly"), (r"\bterrified\b", "frightened")):
                f_ = re.sub(a_, b_, f_)
            feel.append(f"{r.name(k).title()}: {f_} ({SUBTLE[r.arc_name(s, k)]})")
        L.append("2C. EMOTION AND BODY LANGUAGE (subtle, natural, never exaggerated): " + "; ".join(feel) + ".")
        pos = r._positions_only(s.get("_block"))
        if pos:
            L.append(f"2D. STAGING: {r._flow_clean(pos)} Nobody changes side, sitting people stay sitting unless an action says otherwise.")
        L.append("2E. REACTIONS: listeners react quietly and truthfully with the eyes, breath and small head movements, lips closed.")
        hands = []
        s["_busy"] = {k: r.hands_busy_all_shot(scn, s, k) for k in who}
        first = [a for t, a in s["timeline"] if t.startswith("0:00")]
        for k in who:
            if s["_busy"].get(k):
                hands.append(f"{r.name(k).title()}: keeps holding what {'she' if k in r.FEM else 'he'} is holding")
                continue
            bc, _ = r.behaviour_cell(scn, s, k, "START", False, first, None)
            if bc and not re.search(r"busy|follow the emotion|exactly what the ACTION", bc):
                hands.append(bc.replace(", done smoothly", "").replace(f"{r.name(k).upper()}: ", f"{r.name(k).title()}: "))
        L.append("2F. MOVEMENT: every movement is smooth, unhurried and complete, at a natural human speed; real hands with five fingers holding things properly."
                 + (" Hands: " + "; ".join(hands) + "." if hands else ""))
        if s.get("_state"):
            L.append(f"2G. KEEP FROM EARLIER: {r._flow_clean(s['_state'])}")
    # ---- dialogue
    if s["dialogue"]:
        d = ["3. DIALOGUE (exact words, word for word):"]
        for t, o, line in s["dialogue"]:
            kd, k, look = r.parse_owner(o)
            if kd == "on" and k in r.C:
                quiet = [x for x in who if x != k]
                d.append(f"   {t}: {who_tag(scn, k).upper()} says, \"{line}\" - {TONE[r.arc_name(s, k)]}, in {accent_short.get(k, 'a Nigerian accent')}."
                         + (f" {' and '.join(who_tag(scn, x) for x in quiet).capitalize()} {'keeps' if len(quiet) == 1 else 'keep'} lips closed." if quiet else ""))
            elif kd == "x":
                d.append(f"   {t}: {k} ({look}) says, \"{line}\".")
            else:
                d.append(f"   {t}: a voice {'from the phone' if kd == 'phone' else 'off-camera'} says, \"{line}\"; everyone in the frame keeps lips closed.")
        d.append("   Only these words are spoken, each line complete and finished before the clip ends. One person speaks at a time; only the speaker's lips move.")
        L += d
    else:
        L.append("3. DIALOGUE: none. Every mouth stays closed.")
    # ---- timestamps (actions never start in the middle of a line)
    say = [(sec(t.split("-")[0]), sec(t.split("-")[1])) for t, _, _ in s["dialogue"]]
    rows = []
    for t, a in s["timeline"]:
        a2 = clean_action(r.desound(a))
        if not a2: continue
        x0, y0 = sec(t.split("-")[0]), sec(t.split("-")[1])
        for x, y in say:
            if x < x0 < y and y0 > y: x0 = y
        rows.append((x0, y0, a2))
    if rows:
        last = max([y for _, y in say] or [-1])
        L.append("4. TIMESTAMPS: " + " ".join(f"{ts(x)}-{ts(y)} {a.rstrip('.')}" + (" (silent)" if s["dialogue"] and x >= last else "") + "." for x, y, a in sorted(rows)))
    ch = s.get("_change")
    if ch:
        L.append(f"   At {ts(ch['at'])} {r.name(ch['who']).title()}'s face changes slowly and naturally: {r.change_image_flow(scn, s, ch).split('expression: ', 1)[-1].split('.')[0]}.")
    if s.get("split") and len(who) >= 2:
        L.append(f"   Split screen: {r.name(who[0]).title()} stays in the left half, {r.name(who[1]).title()} in the right half, each with a phone; each speaks only in their own half.")
    L.append("4A. ENDING: everyone keeps breathing and moving naturally to the last frame; no freeze, no fade.")
    cam = "locked, static"
    if cov == "PUSH" and r.arc_name(s, s["_speaker"]) in ("SAD", "CRYING", "ANGRY", "DESPERATE", "TENDER", "SHOCKED", "AFRAID"):
        cam = f"slow, gentle push-in toward {r.name(s['_speaker']).title()}'s face"
    elif re.search(r"dolly|track|crane|pan", s["camera"].lower()) and not cov:
        cam = s["camera"].rstrip(".").lower() + ", slow and smooth"
    L.append(f"5. CAMERA: {cam}; one continuous shot, no cuts.")
    L.append(f"6. LIGHT: {r._flow_clean(s.get('mood') or r.MOODS[scn])}")
    L.append("7. LOOK: photorealistic 35mm feature film, 1080p, sharp focus on faces and eyes, natural colour, soft film grain, natural skin texture. "
             "Every face, hairstyle and outfit stays exactly as in the start image in every frame.")
    if talkers:
        L.append("8. LIP-SYNC: the lips match every word exactly, with natural jaw movement and breaths; before and after the words the mouth rests closed. Expressions stay natural, never exaggerated.")
    L.append("9. SOUND: only the spoken words, clear and close, in natural Nigerian voices. Near-total silence otherwise. No background music, no sound effects."
             if talkers or s["dialogue"] else "9. SOUND: near-total silence. No dialogue, no background music, no sound effects.")
    L.append(f"10. DURATION: exactly {dur} seconds.")
    L.append("FINAL CHECK: exact words only, from the right person; listeners' lips closed; natural eyes and blinks; subtle, true emotion; smooth movement; same faces; only the spoken words in the sound.")
    out = "\n".join(L)
    if len(out) > 3950:                                     # stay safely under Grok's 4,096-character limit
        L = [x for x in L if not x.startswith("2E.")]
        L = [re.sub(r"^(6\. LIGHT: [^.]*\.).*$", r"\1", x) for x in L]
        out = "\n".join(L)
    return out
