"""PRO v4 video prompts for Grok Imagine (Scenes 14-20).

Built on the numbered Scene 1-12 structure that worked, made stronger:
  - Grok gets simple, direct, step-by-step orders, written plainly, as you would explain to a child.
  - THE PEOPLE: every person is given a label and described by the clothes they wear in THIS shot.
  - WHO TALKS: each speaker's own voice and accent (from the character sheet), and the emotion they must show.
  - SECOND BY SECOND: each time slot says who SAYS what (named by clothes), with the voice and emotion. While
    they talk, the face and the hands/body are timed in two halves (e.g. 0:01-0:03 hand on chest,
    0:03-0:06 points), and the listener's reaction is given too. Silent actions get face and body as well.
  - Eyes and face locks, dialogue-only sound, 1080p, and a final check, all under 4,000 characters.
The shots, ids, order and lengths are unchanged, so the images already made still match.
"""
import re
import render_all as r
from pro import sec

TONE = {"ANGRY": "angry: firm and louder, the anger clear in the voice, but not screaming",
        "COLD": "cold: quiet, slow and flat, every word sharp",
        "SAD": "sad: soft and slow, a small catch in the throat",
        "CRYING": "crying: soft and shaking, the voice breaking on some words",
        "SHOCKED": "shocked: almost a whisper, slow, in disbelief",
        "AFRAID": "afraid: quick, quiet and a little shaky",
        "DESPERATE": "desperate: urgent and pleading, rising at the end",
        "HAPPY": "happy: warm and bright, a smile and a small laugh in the voice",
        "TENDER": "tender: soft, low and gentle",
        "DETERMINED": "determined: steady, low, clear and sure",
        "CURIOUS": "curious: thoughtful, the voice rising on the question",
        "CALM": "calm: natural and relaxed"}
# (face first half, hands/body first half, face second half, hands/body second half) while TALKING
GEST = {"ANGRY": ("brows pulled down, jaw tight, eyes hard on {L}", "one hand slowly tightens into a fist",
                  "nostrils flare a little as the voice gets louder", "points one finger at {L} on the last words, then lowers it"),
        "COLD": ("face still, eyes narrowed on {L}", "hands stay still, chin slightly raised",
                 "a small thin smile at one corner of the mouth", "one slow, small wave of the hand"),
        "SAD": ("eyes glisten, brows lift in the middle", "one hand moves slowly to the chest",
                "lips tremble a little between the words", "the hand stays pressed on the chest, shoulders low"),
        "CRYING": ("tears run down, lips tremble", "one hand wipes a tear from the cheek",
                   "the chin quivers as the voice breaks", "the hand covers the mouth for a moment after the last word"),
        "SHOCKED": ("eyes widen, lips part", "the body goes completely still",
                    "the breath catches", "one hand rises slowly to the chest"),
        "AFRAID": ("eyes flick to {L}, a small swallow", "fingers twist together",
                   "brows draw together", "the hands press together in front"),
        "DESPERATE": ("brows pulled up, eyes wet, looking at {L}", "leans toward {L}, palms open",
                      "the voice rises, eyes searching {L}'s face", "one hand reaches toward {L}"),
        "HAPPY": ("a smile that reaches the eyes, looking at {L}", "one open hand moves with the words",
                  "a small laugh in the eyes", "a small nod and a wider smile"),
        "TENDER": ("soft eyes, a small warm smile at {L}", "a gentle open hand",
                   "leans in a little", "a slow, gentle nod"),
        "DETERMINED": ("steady eyes on {L}, calm firm mouth", "hands still, body upright",
                       "the chin lifts slightly", "one small firm nod on the last word"),
        "CURIOUS": ("eyebrows lift, head tilts toward {L}", "one hand rises to the chin",
                    "eyes narrow a little, thinking", "the hand comes down, eyes on {L}"),
        "CALM": ("relaxed face, eyes on {L}", "one hand moves gently with the words",
                 "small natural nods", "the hands settle")}
LISTEN = {"ANGRY": "jaw tight, eyes hard", "COLD": "face still, unreadable", "SAD": "eyes glistening, shoulders low",
          "CRYING": "tears on the cheeks, breath unsteady", "SHOCKED": "eyes widening, body still",
          "AFRAID": "eyes wide, a small swallow", "DESPERATE": "eyes wet, leaning in",
          "HAPPY": "smiling warmly", "TENDER": "soft eyes, a small warm smile", "DETERMINED": "steady eyes, upright",
          "CURIOUS": "head tilted, eyebrows lifted a little", "CALM": "relaxed, eyes on the speaker"}
SILENT = {"ANGRY": "jaw tight, brows down", "COLD": "face still, eyes narrowed", "SAD": "eyes glistening, mouth soft",
          "CRYING": "tears on the cheeks", "SHOCKED": "eyes wide, lips slightly parted", "AFRAID": "brows drawn together, eyes alert",
          "DESPERATE": "brows pulled up, eyes wet", "HAPPY": "a warm real smile", "TENDER": "soft eyes, a small warm smile",
          "DETERMINED": "steady eyes, calm mouth", "CURIOUS": "eyebrows lifted, head tilted", "CALM": "relaxed face"}
CHANGE_TO = {"CRYING": "CRYING", "ANGRY": "ANGRY", "SHOCKED": "SHOCKED", "HAPPY": "HAPPY"}


def label(k):
    return re.sub(r"\s*\(\d+\)$", "", r.C[k][0]).strip() if k in r.C else r.name(k).upper()


def voice(k):
    v = r.C[k][2] if k in r.C else "a Nigerian accent"
    return re.sub(r"^[^:]*:\s*", "", v)


def video_pro4(scn, s, start_text, shot_tag, clean_action):
    s = s if s.get("_nofit") else r.fit_length(s)
    dur, who = s.get("dur", 10), s["who"]
    he = lambda k: "she" if k in r.FEM else "he"
    his = lambda k: "her" if k in r.FEM else "his"
    ch = s.get("_change")

    def asleep(k):
        return bool(re.search(r"\b(asleep|sleeping)\b", r._flow_face(s, k)))

    def emo(k, t):
        e = r.arc_name(s, k)
        if ch and ch["who"] == k and t >= ch["at"]:
            e = CHANGE_TO.get(ch["kind"], e)
        return e

    def labels(t):
        var = {}
        for k in r.C:
            for nm_ in (r.name(k), r.name(k).title(), r.name(k).upper(), label(k), r._short(k).upper(), r._short(k).title()):
                if len(nm_) > 2:
                    var.setdefault(nm_, label(k))
        pat = re.compile(r"\b(" + "|".join(re.escape(v) for v in sorted(var, key=len, reverse=True)) + r")\b(?!\))")
        parts = re.split(r'("[^"]*")', t)   # never change names inside quotes (screen text, spoken words)
        out_ = "".join(p_ if p_.startswith('"') else pat.sub(lambda m: var[m.group(1)], p_) for p_ in parts)
        return re.sub(r"\b(?:Dr|DR)\.? (DR\. )", r"\1", out_)

    busy = {k: r.hands_busy_all_shot(scn, s, k) for k in who}

    # ---- events
    say = [(sec(t.split("-")[0]), sec(t.split("-")[1]), o, line) for t, o, line in s["dialogue"]]
    acts = []
    for t, a in s["timeline"]:
        a2 = clean_action(r.desound(a))
        if not a2:
            continue
        x0, y0 = sec(t.split("-")[0]), min(sec(t.split("-")[1]), dur)
        for x, y, _, _ in say:
            if x < x0 < y and y0 > y:
                x0 = y
        if any(x <= x0 and y0 <= y for x, y, _, _ in say) and re.search(r"\b(voice|says?|shouts?|yells?|calls?|asks?)\b", a2.lower()):
            continue
        acts.append((x0, y0, labels(a2.rstrip("."))))
    pic = s.get("_pic") or {}
    frame_txt = (pic.get("frame") or "").lower()
    hands_only = bool(re.search(r"close-up of [^.]*hand", frame_txt)) and "face" not in frame_txt
    if acts and re.search(r"\bsit(s|ting)\b", frame_txt):
        x0, y0, a0 = acts[0]
        if re.search(r"\b(sits? down|and sits|pulls? (up )?a stool|takes? a seat)\b", a0.lower()):
            k0 = next((k for k in who if label(k) in a0), who[0] if who else None)
            acts[0] = (x0, y0, f"{label(k0)} is ALREADY sitting, exactly as in the picture. {cap(he(k0))} stays seated, settles a little and does not stand up or sit down again")
    ev = sorted([(x, 1, y, ("act", a)) for x, y, a in acts] + [(x, 0, y, ("say", (o, line))) for x, y, o, line in say])

    def ts(a, b):
        return f"0:{a:02d}-0:{b:02d}"

    rows = []
    for x, _, y, (kind, val) in ev:
        if kind == "act":
            mentioned = [k for k in who if label(k) in val or re.search(r"\b(he|she|his|her)\b", val.lower()) and len(who) == 1]
            row = f"   {ts(x, y)}  ACTION: {val}."
            faces = []
            for k in who:
                if asleep(k):
                    faces.append(f"{label(k)}: eyes closed, asleep")
                else:
                    faces.append(f"{label(k)}: {SILENT[emo(k, x)]}")
            if any(sx <= x and y <= sy for sx, sy, _, _ in say) and re.search(
                    r"\b(remembers?|listens?|waits?|lowers? (his|her) voice)\b|^\w+( \w+)? (smiles|laughs gently|nods|sighs)$", val.lower()):
                continue  # already shown by the talking/listening rows
            if not hands_only and faces:
                row += " FACES: " + "; ".join(faces) + "."
            rows.append(row)
            continue
        o, line = val
        kd, k, look = r.parse_owner(o)
        if kd == "on" and k in r.C and k in who:
            e = emo(k, x)
            others = [q for q in who if q != k]
            pk = s.get("_partner") if s.get("_partner") and s.get("_partner") != k else None
            on_phone = bool(re.search(r"\bphone\b", frame_txt + " " + s.get("scene", ""))) and pk not in s.get("_who_all", who)
            L = label(others[0]) if others else ("a fixed point ahead, the phone at the ear" if on_phone else label(pk) if pk else "the other person")
            vc = re.search(r"(\w+) hold(?:s|ing) [\w' ]*phone up in a video call", frame_txt + " " + (s.get("_state") or ""))
            if vc and vc.group(1).lower() == r.name(k).split()[0].lower():
                L = f"the face on the phone screen in {his(k)} hand"   # a video call: eyes on the screen, not on the person beside
            shout = re.search(r"\b[A-Z]{3,}\b", line) or line.count("!") >= 2
            tone = "calling out loud and sharp, but not screaming" if shout else TONE[e]
            g = GEST[e]
            f1, h1, f2, h2 = (x.format(L=L) for x in g)
            if busy.get(k):
                h1 = h2 = f"keeps holding what {he(k)} is holding; only the head and shoulders move"
            if asleep(k):
                f1, h1, f2, h2 = "eyes closed, frowning in the dream", "twists slightly in the chair", "eyes still closed", "the head turns a little"
            rows.append(f"   {ts(x, y)}  {label(k)} ({shot_tag(scn, s, k)}) SAYS: \"{line}\"")
            acc = next((p_ for p_ in re.split(r", |; ", voice(k)) if "accent" in p_), "Nigerian accent")
            rows.append(f"      Voice: {tone}, in {his(k)} {acc}. {cap(his(k))} mouth opens and the lips match every word.")
            mid = x + max(1, (y - x) // 2)
            if y - x >= 3:
                rows.append(f"      {ts(x, mid)} face: {f1} | body: {h1}.")
                rows.append(f"      {ts(mid, y)} face: {f2} | body: {h2}.")
            else:
                rows.append(f"      face: {f1} | body: {h1}.")
            for q in others:
                rows.append(f"      {label(q)} only listens, mouth closed: {LISTEN[emo(q, x)]}.")
        elif kd == "x":
            rows.append(f"   {ts(x, y)}  {k} ({look}) SAYS: \"{line}\"")
        else:
            acc = re.search(r"(?:[\w-]+ )?[\w-]*Nigerian accent", voice(k)) if k in r.C else None
            acc = f", in {his(k)} {acc.group(0)}" if acc else ""
            if kd == "phone" and k in r.C:
                rows.append(f"   {ts(x, y)}  {label(k)}'s VOICE from the phone (a little thin, like a real phone line{acc}) SAYS: \"{line}\" Everyone in the picture only listens, mouths closed.")
            elif kd == "memory" and k in r.C:
                rows.append(f"   {ts(x, y)}  {label(k)}'s VOICE, soft and echoing like a memory in the head (nobody in the room says it{acc}): \"{line}\" Every mouth stays closed.")
            else:
                src = "from the phone" if kd == "phone" else "from off-screen"
                rows.append(f"   {ts(x, y)}  A VOICE {src} SAYS: \"{line}\" Everyone in the picture only listens, mouths closed.")
    if ch and ch["who"] in who:
        rows.append(f"   At 0:{ch['at']:02d} {label(ch['who'])}'s face changes slowly and naturally: {ch['face']}.")
    last = max([y for _, _, y, _ in ev] or [0])
    if who and last < dur:
        rows.append(f"   {ts(last, dur)}  Everyone holds the moment: breathing, blinking, small natural movements, mouths closed.")

    # ---- prompt
    P = ["GROK, PLEASE MAKE EXACTLY THIS VIDEO. Read every line. Do only what is written here. Do not add anything. Do not leave anything out. Do not change anything.",
         f"1. WHAT HAPPENS: {r.desound(r._flow_clean(s['scene']))}"]
    if who:
        ppl = [f"   - {label(k)} = {shot_tag(scn, s, k)}." for k in who]
        P.append("2. THE PEOPLE (exactly as in the picture):\n" + "\n".join(ppl))
        pos = (pic.get("pos") or (None if "close-up" in frame_txt else r._positions_only(s.get("_block")))) if pic else r._positions_only(s.get("_block"))
        if pic:
            P.append(f"   THE PICTURE AT 0:00 (start exactly like this and keep this framing): {labels(pic['frame'])}"
                     + (" Only the hands are in the frame; no faces appear and the camera does not move up to the faces." if hands_only else ""))
        if pic.get("moments"):
            P.append("   THE OTHER PICTURES OF THIS SHOT (the video must pass through these moments; same people, same place, same framing): "
                     + labels("; ".join(pic["moments"])) + ".")
        if pos and not hands_only:
            P.append(f"   Where they are: {labels(r._flow_clean(pos))} Nobody moves to a different place unless the clock says so.")
        talkers = list(dict.fromkeys(r.parse_owner(o)[1] for _, o, _ in s["dialogue"]
                                     if r.parse_owner(o)[0] == "on" and r.parse_owner(o)[1] in who))
        tl = []
        for k in talkers:
            tl.append(f"   - {label(k)} TALKS. {cap(his(k))} voice: {voice(k)}. "
                      f"{cap(he(k))} shows the feeling clearly in the face, voice and body, real and not over the top.")
        for k in who:
            if k not in talkers:
                tl.append(f"   - {label(k)} does NOT talk. {cap(his(k))} mouth stays closed the whole time; {he(k)} only reacts with the face and eyes.")
        if not hands_only:
            P.append("3. WHO TALKS AND HOW THEY SOUND:\n" + "\n".join(tl))
    P.append("4. SECOND BY SECOND (follow the clock exactly):\n" + "\n".join(rows))
    if s["dialogue"]:
        P.append("5. TALKING RULES: say ONLY the words in quotes, word for word, every word finished before the end. One person talks at a time. "
                 "The person talking moves their lips to match every word, with natural breaths. Every other mouth stays closed. "
                 "Each person keeps their own Nigerian accent. No American or British voice.")
    else:
        P.append("5. TALKING: nobody talks in this clip. All mouths stay closed.")
    if who and not hands_only:
        P.append("6. FACES AND EYES: every face stays exactly the same as in the picture from the first second to the last: the same face, eyes, nose, lips, skin and hair. "
                 "Faces stay sharp and solid. No melting, no stretching, no morphing. "
                 + ("Eyes: real human eyes, both the same size, pupils centred and steady, looking at the right person, never into the camera; normal blinks every 3 to 5 seconds."
                    if not all(asleep(k) for k in who) else "")
                 + "".join(f" {label(k)}'s eyes stay closed the whole time (asleep)." for k in who if asleep(k)))
        P.append("7. MOVEMENT: every movement is slow, smooth and complete, like a real person. Hands have five fingers and hold things properly. "
                 "Hands move only as the clock says. No new people. Nothing appears or disappears.")
    cam = "still, on a tripod, no shaking, no zoom"
    if not who and re.search(r"dolly|track|crane|pan", s["camera"].lower()):
        cam = s["camera"].rstrip(".").lower() + ("" if "slow" in s["camera"].lower() else ", slow and smooth")
    P.append(f"8. CAMERA: {cam}. One continuous shot, no cuts.")
    P.append("9. LIGHT: keep the light and colours exactly as in the picture; no flicker." if who else f"9. LIGHT: {r._flow_clean(s.get('mood') or r.MOODS[scn]).split('.')[0]}.")
    P.append("10. SOUND: " + ("ONLY the spoken words above, loud and clear, in the people's Nigerian voices. No music. No sound effects. No background noise."
                              if s["dialogue"] else "silence. No talking, no music, no sound effects."))
    P.append(f"11. QUALITY AND LENGTH: photorealistic Nollywood feature film, 1080p, sharp focus on faces and eyes, natural colour and skin. Exactly {dur} seconds.")
    if who:
        P.append("CHECK BEFORE YOU FINISH: the same faces; perfect eyes; only the words in quotes, said by the right person"
                 + (" with feeling and the right accent" if s["dialogue"] else "") + "; every action done at its time.")
    out = "\n".join(P)
    # stay under Grok's 4,096-character limit
    trims = [
        lambda t: re.sub(r"(\n9\. LIGHT: [^.]*\.)[^\n]*", r"\1", t),
        lambda t: re.sub(r"\n   Where they are: [^\n]*", "", t),
        lambda t: t.replace(" Hands have five fingers and hold things properly.", ""),
        lambda t: re.sub(r"\nCHECK BEFORE YOU FINISH[^\n]*", "", t),
        lambda t: t.replace("GROK, PLEASE MAKE EXACTLY THIS VIDEO. Read every line. Do only what is written here. Do not add anything. Do not leave anything out. Do not change anything.",
                            "GROK, MAKE EXACTLY THIS VIDEO. Do only what is written. Add nothing."),
        lambda t: re.sub(r"(\n   \d:\d\d-\d:\d\d  ACTION: [^\n]*?) FACES: [^\n]*", r"\1", t),
        lambda t: re.sub(r"\n6\. FACES AND EYES: [^\n]*", "\n6. FACES AND EYES: the same faces as in the picture, sharp and solid, no melting or morphing; real eyes, same size, steady, looking at the right person, never into the camera; normal blinks.", t),
        lambda t: re.sub(r"\n   THE OTHER PICTURES OF THIS SHOT[^\n]*", "", t),
        lambda t: re.sub(r"\n      [A-Z][A-Z .']+ only listens, mouth closed: [^\n]*", "", t),
    ]
    for f in trims:
        if len(out) <= 3950:
            break
        out = f(out)
    return f"SET GROK TO {dur} SECONDS, 1080p, WITH SOUND ON. START IMAGE: {start_text}.\nPASTE THIS PROMPT:\n{out}"


def cap(t):
    return t[:1].upper() + t[1:] if t else t
