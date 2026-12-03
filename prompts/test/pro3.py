"""PRO v3 video prompts for Grok Imagine 1.5 (image-to-video).

Why v3: Grok reads a prompt like a short shot brief, and the first words weigh the most. Long rule lists get
diluted, and the v2 prompts were about 3,500 characters with the locks at the top. That left the accent,
emotion and lip-sync weak. v3 is short and action-first:
  - the beats come first, in time order;
  - each spoken line has the speaker's cue (who, by clothes), their face and body WHILE speaking,
    the Nigerian accent and the emotion in the voice, then the line in quotes;
  - the listener's reaction comes right after, with lips closed;
  - a Sound block describes each speaker's voice and accent;
  - one closing line covers the camera, face and eye stability, subtle acting and the length.
The shots, ids, order and lengths are unchanged, so they still match the images already made.
"""
import re
import render_all as r
from pro import sec

VOICE = {"ANGRY": "low, firm and controlled, the anger held under the words", "COLD": "quiet, slow and flat",
         "SAD": "soft, with a small catch in the throat", "CRYING": "soft and unsteady through tears",
         "SHOCKED": "almost a whisper, in disbelief", "AFRAID": "quiet and a little shaky",
         "DESPERATE": "urgent but quiet, pleading", "HAPPY": "warm and bright, a smile in the voice",
         "TENDER": "soft, low and gentle", "DETERMINED": "steady, low and clear",
         "CURIOUS": "thoughtful, rising on the question", "CALM": "natural and relaxed"}
SPEAK = {"ANGRY": "jaw tight, brows lowered, eyes fixed on {L}, leaning forward slightly",
         "COLD": "face still, eyes slightly narrowed on {L}, chin a little raised",
         "SAD": "eyes glistening, brows lifting in the middle, shoulders low, looking at {L}",
         "CRYING": "tears on the cheeks, lips trembling between the words, looking at {L}",
         "SHOCKED": "eyes wide, body very still, staring at {L}",
         "AFRAID": "eyes flicking to {L}, a small swallow before the words",
         "DESPERATE": "brows pulled up, eyes wet, leaning toward {L}",
         "HAPPY": "a real smile reaching the eyes, small nods, looking at {L}",
         "TENDER": "soft eyes, a small warm smile, leaning gently toward {L}",
         "DETERMINED": "steady eyes on {L}, a small firm nod at the end",
         "CURIOUS": "eyebrows lifting, head tilting slightly toward {L}",
         "CALM": "relaxed face, small natural nods, looking at {L}"}
LISTEN = {"ANGRY": "jaw tight, eyes hard", "COLD": "face still and unreadable", "SAD": "eyes glistening, shoulders low",
          "CRYING": "tears on the cheeks, breath unsteady", "SHOCKED": "eyes widening, body going still",
          "AFRAID": "eyes wide, a small swallow", "DESPERATE": "eyes wet, leaning in",
          "HAPPY": "smiling warmly", "TENDER": "soft eyes, a small warm smile", "DETERMINED": "steady eyes, upright",
          "CURIOUS": "head tilted, eyebrows lifted a little", "CALM": "relaxed, eyes on the speaker"}
SHORT = {"ireti": "the young woman", "chief": "the old man", "femi": "the man in gold glasses", "ronke": "the woman in the black head wrap",
         "audu": "the old man in the white cap", "hassan": "the doctor", "lekan": "the heavy-set man", "funmi": "the older woman",
         "dayo": "the young man", "segun": "the man with the greying beard", "kunle": "the bald man", "lola": "the woman with wavy hair",
         "gabriel": "the man in aviator glasses", "ajala": "the old musician"}
VOICE_OF = {"ireti": "a young woman's voice with a clear Yoruba-Nigerian accent",
            "chief": "a deep, slow, elderly man's voice with a strong Yoruba-Nigerian accent",
            "femi": "a smooth man's voice with an educated Lagos Nigerian accent", "gabriel": "a man's voice with an Igbo-Nigerian accent",
            "funmi": "a soft older woman's voice with a Yoruba-Nigerian accent", "dayo": "a young man's voice with a Lagos Nigerian accent",
            "ronke": "a crisp, sharp woman's voice with a Yoruba-Nigerian accent", "audu": "a gentle old man's voice with a Hausa-Nigerian accent",
            "hassan": "a calm man's voice with a northern Hausa-Nigerian accent", "lekan": "a smooth, deep man's voice with a Yoruba-Nigerian accent",
            "segun": "a polished man's voice with a Yoruba-Nigerian accent", "kunle": "a gruff man's voice with a Yoruba-Nigerian accent",
            "lola": "a woman's voice with a Nigerian accent softened by London", "ajala": "a big, warm old man's voice with a Yoruba-Nigerian accent"}
CHANGE_TO = {"CRYING": "CRYING", "ANGRY": "ANGRY", "SHOCKED": "SHOCKED", "HAPPY": "HAPPY"}


def tone_of(k, e, line):
    if re.search(r"\b[A-Z]{3,}\b", line) or line.count("!") >= 2:
        return "calling out, strong and sharp but not screaming"
    return VOICE[e]


def cap(t):
    return t[:1].upper() + t[1:] if t else t


def video_pro3(scn, s, start_text, shot_tag, clean_action):
    s = r.fit_length(s)
    dur, who = s.get("dur", 10), s["who"]
    he = lambda k: "she" if k in r.FEM else "he"
    his = lambda k: "her" if k in r.FEM else "his"
    # descriptors: full on first mention, short after; full every time if two people share a short name
    shorts = {k: SHORT.get(k, r.name(k)) for k in who}
    clash = {k for k in who if list(shorts.values()).count(shorts[k]) > 1}
    seen = set()

    def desc(k):
        if k not in seen or k in clash:
            seen.add(k)
            return shot_tag(scn, s, k)
        return shorts[k]

    def asleep(k):
        return bool(re.search(r"\b(asleep|sleeping)\b", r._flow_face(s, k)))

    def names_to_desc(t):
        for k in sorted(who, key=lambda k: -len(r.name(k))):
            for nm_ in dict.fromkeys([r.name(k), r.name(k).title(), r.name(k).upper(), r._short(k).upper(), r._short(k).title(), r._short(k).capitalize()]):
                if re.search(r"\b" + re.escape(nm_) + r"\b", t):
                    first = True

                    def rep(m):
                        nonlocal first
                        out = desc(k) if first else shorts[k]
                        first = False
                        return out
                    t = re.sub(r"\b" + re.escape(nm_) + r"\b", rep, t)
        for k, d in SHORT.items():                      # people mentioned but not in the frame
            if k in who:
                continue
            for nm_ in dict.fromkeys([r.name(k), r.name(k).upper(), r._short(k).upper(), r._short(k).title()]):
                t = re.sub(r"\b" + re.escape(nm_) + r"\b", d, t)
        return t

    ch = s.get("_change")

    def emo(k, t):
        e = r.arc_name(s, k)
        if ch and ch["who"] == k and t >= ch["at"]:
            e = CHANGE_TO.get(ch["kind"], e)
        return e

    # ---- events in time order
    say = []
    for t, o, line in s["dialogue"]:
        say.append((sec(t.split("-")[0]), sec(t.split("-")[1]), o, line))
    acts = []
    for t, a in s["timeline"]:
        a2 = clean_action(r.desound(a))
        if not a2:
            continue
        x0, y0 = sec(t.split("-")[0]), sec(t.split("-")[1])
        for x, y, _, _ in say:
            if x < x0 < y and y0 > y:
                x0 = y
        if any(x <= x0 and y0 <= y for x, y, _, _ in say) and re.search(r"\b(voice|says?|shouts?|yells?|calls?)\b", a2.lower()):
            continue
        a2 = a2.rstrip(".")
        person = re.match(r"^(he|she|they|both)\b", a2.lower()) or any(re.match(r"^(the )?" + re.escape(r._short(k).lower()) + r"\b", a2.lower()) for k in who)
        if who and person and min(y0, dur) - x0 >= 3 and "breath" not in a2.lower() and not any(x0 <= x < y0 for x, _, _, _ in say):
            a2 += ", breathing naturally, small natural blinks"
        acts.append((x0, min(y0, dur), a2))
    ev = sorted([(x, 1, y, ("act", a)) for x, y, a in acts] + [(x, 0, y, ("say", (o, line))) for x, y, o, line in say])

    beats, top, audio = [], [], []
    # opening: starting expressions of everyone in frame (image-to-video: only what moves / feels)
    if who:
        start = []
        for k in who:
            f = r._flow_face(s, k)
            f = re.sub(r"^at the start of the moment, the feeling just beginning: ", "", f)
            start.append(f"{desc(k)}: {f}")
        beats.append("At the start, " + "; ".join(start) + ".")
    ch_done = False
    for x, _, y, (kind, val) in ev:
        stamp = f"{x}-{y}s:"
        if ch and not ch_done and x >= ch["at"] - 1 and ch["who"] in who:
            beats.append(f"{ch['at']}s: {cap(desc(ch['who']))}'s face changes slowly: {ch['face']}.")
            ch_done = True
        if kind == "act":
            beats.append(f"{stamp} {cap(names_to_desc(val))}.")
            continue
        o, line = val
        kd, k, look = r.parse_owner(o)
        if kd == "on" and k in r.C and k in who:
            e = emo(k, x)
            others = [q for q in who if q != k]
            pk = s.get("_partner") if s.get("_partner") and s.get("_partner") != k else None
            L = (shorts[others[0]] if others else ("the phone" if r.PHONE_RE.search(s["frame"]) else
                 (SHORT.get(pk, r.name(pk)) + " just off-screen" if pk else "the person in front of " + ("her" if k in r.FEM else "him"))))
            face = SPEAK[e].format(L=L)
            if asleep(k):
                face = "eyes closed, still asleep, frowning in the dream"
            voice = tone_of(k, e, line)
            b = (f"{stamp} {cap(desc(k))} speaks out loud, {face}: \"{line}\" - {voice}, in {VOICE_OF.get(k, 'a voice with a Nigerian accent')}. "
                 f"{cap(his(k))} mouth opens and moves in sync with every word.")
            top.append(f"{cap(shot_tag(scn, s, k))} speaks out loud to {L}, saying: \"{line}\"")
            audio.append(f"{shorts[k]} says \"{line}\" ({VOICE_OF.get(k, 'a Nigerian accent')}, {voice.split(',')[0]})")
            for q in others:
                b += f" {cap(desc(q))} listens quietly, {LISTEN[emo(q, x)]}."
            beats.append(b)
        elif kd == "x":
            beats.append(f"{stamp} {k} ({look}) speaks out loud: \"{line}\"")
            top.append(f"{k} speaks out loud, saying: \"{line}\"")
            audio.append(f"{k} says \"{line}\"")
        else:
            src = "from the phone" if kd == "phone" else "from off-screen"
            beats.append(f"{stamp} A voice {src} says out loud: \"{line}\" The people in the frame listen quietly.")
            audio.append(f"a voice {src} says \"{line}\"")
    if ch and not ch_done and ch["who"] in who:
        beats.append(f"{ch['at']}s: {cap(desc(ch['who']))}'s face changes slowly: {ch['face']}.")
    last = max([y for _, _, y, _ in ev] or [0])
    if who and last < dur:
        beats.append(f"{last}-{dur}s: they hold the moment, breathing naturally, small natural blinks.")
    if s.get("split") and len(who) >= 2:
        beats.insert(0, f"Split screen: {shorts[who[0]]} on the left, {shorts[who[1]]} on the right, each on a phone.")

    # ---- sound
    talkers = list(dict.fromkeys(r.parse_owner(o)[1] for _, o, _ in s["dialogue"]
                                 if r.parse_owner(o)[0] == "on" and r.parse_owner(o)[1] in who))
    if s["dialogue"]:
        voices = "; ".join(f"{shorts[k]}: {VOICE_OF.get(k, 'a Nigerian accent')}, "
                           + tone_of(k, r.arc_name(s, k), " ".join(l for _, o, l in s["dialogue"] if r.parse_owner(o)[1] == k)).split(',')[0]
                           for k in talkers)
        sound = ("Audio: spoken dialogue, loud and clearly audible: " + "; then ".join(audio)
                 + ". Nigerian English, like a Nollywood film. One person speaks at a time. No music, no sound effects.")
    else:
        sound = "Sound: near silence, soft room tone only. No dialogue, no music, no sound effects."

    keep = ("Camera locked, static, one continuous shot. Keep every face, eye, hairstyle and outfit exactly as in the image: "
            "real, steady eyes with natural blinks, faces solid and sharp. Subtle, natural acting; smooth, complete movements at real speed. "
            f"{dur} seconds, 16:9, 1080p.") if who else f"Camera {('locked, static' if not re.search(r'dolly|track|crane|pan', s['camera'].lower()) else s['camera'].rstrip('.').lower() + ('' if 'slow' in s['camera'].lower() else ', slow and smooth'))}. Photorealistic. {dur} seconds, 16:9, 1080p."
    prompt = "\n".join(([" ".join(top)] if top else []) + beats + [sound, keep])
    return (f"SET GROK TO {dur} SECONDS, 1080p. START IMAGE: {start_text}.\n"
            f"PASTE THIS PROMPT:\n{prompt}")
