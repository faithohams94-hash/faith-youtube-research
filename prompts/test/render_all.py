import re
"""Renders ALL scenes into image + video prompts in the director format that passed the Scene 1-2 test.
Scenes 1-2 come from shots_s1_s2.py; scenes 3-32 come from directed/*.txt (compact format below).

Format of directed/*.txt:
## <scene> | <title>
MOOD: <mood and lighting for the whole scene>
# <shot id> | <title> | who: a, b | start: New image / Last frame of X | photo: <prop text, optional>
F: <frame for the image>
S: <one sentence: what this video is>
X: <star and focus, optional>
D: <0:01-0:05> | <owner> | <exact line>      owner = character key, or phone:/tv:/screen:/pa:/off:/memory:<key>, or x:<Name>=<look>
T: <0:00-0:02> | <action>                    (several)
C: <camera>
"""
import pathlib, sys, re
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import build
import shots_s1_s2 as S12

C, VIS = build.C, build.VIS
FEM = {"ireti", "funmi", "ronke", "grace", "chioma", "lola"}
SCENES = {}
for f in sorted((HERE.parent / "scenes").glob("*.txt")):
    for s in build.parse(f.read_text()):
        SCENES[s["num"]] = s

for _l in (HERE / "wardrobe.txt").read_text().splitlines():
    if _l.strip() and not _l.startswith("#"):
        _s, _k, _w = [x.strip() for x in _l.split("|", 2)]
        SCENES[_s]["wear"][_k] = _w

SRC = {
 "phone": "ONLY out of the phone's speaker and must sound like a real phone line: thin, slightly tinny and compressed, a little crackle, as heard through a phone",
 "tv": "ONLY out of the TV's speaker, like a real TV broadcast: slightly boxy and distant",
 "screen": "ONLY out of the big wall screen's speakers, like a real video call: slightly compressed and digital",
 "pa": "ONLY through the concert hall's loudspeakers from the stage microphone: big, echoing, clearly from the stage",
 "off": "from OFF-SCREEN, outside the frame: a real voice in the same place but not visible, a little further away",
 "memory": "as a soft, echoing memory, gentle and distant, like a remembered voice in his head; nobody in the room says it",
}
LOOK = ("Photorealistic cinematic feature film, shot on 35mm cinema camera, highest resolution, razor-sharp and crystal clear, faces well exposed so every detail shows, "
        "shallow depth of field, rich but natural colour with a soft film grade, soft film grain, matte natural skin with real texture. No shine, no glow, no bloom, no HDR, no plastic skin. "
        "Every face stays exactly the same person as in the image in every frame: no morphing, no new faces, no new people. No text on screen.")

def name(k): return C[k][0].split(" (")[0]
def pro(k): return "her" if k in FEM else "his"
def she(k): return "she" if k in FEM else "he"

def ident(scn, k):
    if scn in S12.ID and k in S12.ID[scn]: return S12.ID[scn][k]
    w = SCENES[scn]["wear"].get(k, "")
    w = re.split(r",| \(|;", w)[0].strip()
    return VIS[k] + (f", wearing {w}" if w else "")

def parse_owner(o):
    if o.startswith("x:"):
        nm, look = (o[2:].split("=", 1) + [""])[:2]
        return ("x", nm.strip(), look.strip())
    if ":" in o:
        src, k = o.split(":", 1); return (src, k.strip(), None)
    return ("on", o.strip(), None)


ACTION_RE = re.compile(r"\b(throws?|threw|flicks?|slaps?|push(?:es)?|pushed|hits?|punch(?:es)?|drops?|closes?|shuts?|opens?|hands?\b|gives?|snatch(?:es)?|grabs?|picks? (?:it |the \w+ )?up|puts? (?:it |the \w+ )?down|places?|sets? (?:it )?down|lays?|hugs?|kneels?|stands?\b|sits?\b|walks? (?:out|away|in)|leaves?|storms? off|runs?|pours?|writes?|takes?|tears?|bangs?|kicks?|wipes?|lifts?|lowers?|swallows?|flush(?:es)?|presses?|unlocks?|locks?|falls?|catches?|slides?|rolls?|waves?|points?|taps?|squeezes?|turns? away|pulls?|rocks?)\b", re.I)

def onscreen_speakers(s):
    return [parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on"]

BLOCK = {}
_cur = None
for _l in (HERE / "blocking.txt").read_text().splitlines():
    _l = _l.strip()
    if not _l or _l.startswith("# "): continue
    if _l.startswith("## "): _cur = _l[3:].strip(); BLOCK[_cur] = []; continue
    _id, _t = [x.strip() for x in _l.split("|", 1)]; BLOCK[_cur].append((_id, _t))

STATE = {}
_cur = None
for _l in (HERE / "state.txt").read_text().splitlines():
    _l = _l.strip()
    if not _l or _l.startswith("# "): continue
    if _l.startswith("## "): _cur = _l[3:].strip(); STATE[_cur] = []; continue
    _id, _t = [x.strip() for x in _l.split("|", 1)]; STATE[_cur].append((_id, _t))

def add_reactions(shots, scn):
    """From Scene 12: after a strong line that the listener does not answer on screen, add a 5-second reaction shot."""
    cands = []
    for i, s in enumerate(shots):
        if int(scn) < 12: continue
        split = bool(s.get("split"))
        S, P = s.get("_speaker"), s.get("_partner")
        if split:
            others = [w for w in s["who"] if w != S]
            P = others[0] if others else None
        if not (S and P and P in C) or (PHONE_RE.search(s["frame"]) and not split): continue
        present = P in s["who"] or re.search(r"\b" + re.escape(name(P).split()[-1].lower()) + r"\b", (s.get("_block") or "").lower())
        if not present: continue                                                # only someone who is really in the room
        line = " ".join(l for _, o, l in s["dialogue"] if parse_owner(o)[0] == "on")
        if len(line.split()) < 8: continue
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        if not split and nxt and (nxt.get("_speaker") == P or (P in nxt["who"] and not nxt["dialogue"])): continue
        if split and nxt and not nxt["dialogue"]: continue                      # the call is ending: the after-call shot shows the reaction
        if nxt and nxt["start"].lower().startswith("last frame"): continue     # never break a chained take
        if nxt and nxt.get("_speaker") == S: continue                           # same person keeps talking: react after they finish
        tells = [t for keys, t in ACT_RULES if any(k in (s["scene"] + " " + " ".join(a for _, a in s["timeline"])).lower() for k in keys)]
        tell = tells[0].split(":", 1)[1].strip() if tells else "a visible change in the eyes, a breath, a small movement of the head"
        short = line if len(line) < 90 else line[:87].rsplit(" ", 1)[0] + "…"
        if split:
            cands.append((len(line.split()) + 100, i, {"id": s["id"] + "r", "title": f"On the call: {name(P)} reacts", "who": [P], "dur": 5, "start": "New image",
                    "frame": f"Full-frame close-up of {name(P)} alone in {pro(P)} own place on the other end of the phone call (exactly the same place, light and clothes as {pro(P)} half of the split screen), the phone pressed to {pro(P)} ear, face clearly visible in three-quarter view, reacting to what {name(S)} just said.",
                    "scene": f"On the phone, {name(P)} reacts to {name(S)}'s words: \"{line if len(line) < 90 else line[:87].rsplit(' ', 1)[0] + '…'}\"",
                    "focus": f"{name(P)}'s face reacting, full frame, phone at {pro(P)} ear.",
                    "block": f"Only {name(P)} is in the frame, alone in {pro(P)} own place, holding the phone to {pro(P)} ear. No split screen in this shot.",
                    "dialogue": [], "camera": "Static close-up, a very slow push-in.",
                    "timeline": [("0:00-0:02", f"{name(P)} listens, the phone at {pro(P)} ear, taking in the words."),
                                 ("0:02-0:05", f"{name(P)}'s face and body react: {tell}.")]}))
            continue
        cands.append((len(line.split()), i, {"id": s["id"] + "r", "title": f"Reaction: {name(P)}", "who": [P], "dur": 5, "start": "New image",
                    "frame": f"Close-up of {name(P)} reacting to what {name(S)} just said, face clearly visible in three-quarter view, eyes on {name(S)} just out of frame, in exactly the same place, posture and clothes as in the previous shot.",
                    "scene": f"{name(P)} reacts to {name(S)}'s words: \"{short}\"",
                    "focus": f"{name(P)}'s face reacting.",
                    "dialogue": [], "camera": "Static close-up.",
                    "timeline": [("0:00-0:02", f"{name(P)} hears the last words and takes them in, eyes on {name(S)}."),
                                 ("0:02-0:05", f"{name(P)}'s face and body react: {tell}.")]}))
    if scn in FROZEN:                                      # images already made: keep exactly the reaction shots that have images
        cands = [c for c in cands if c[2]["id"] in FROZEN[scn]]
    budget = max(0, 30 - len(shots))                      # never more than 30 shots in a scene
    keep = {i: r for _, i, r in sorted(cands, key=lambda c: -c[0])[:budget]}
    out = []
    for i, s in enumerate(shots):
        out.append(s)
        if i in keep: out.append(keep[i])
    return out

def plan_continuity(shots, scn="0"):
    """Give every shot its previous shot, its conversation partner and eyeline notes."""
    order = {sh["id"]: i for i, sh in enumerate(shots)}
    for _id, _t in BLOCK.get(scn, []):
        assert _id in order, ("blocking id not found", scn, _id)
    for i, s in enumerate(shots):
        s["_scn"] = scn
        s["_prev"] = shots[i - 1] if i > 0 else None
        blk = [t for _id, t in BLOCK.get(scn, []) if order[_id] <= i]
        s["_block"] = blk[-1] if blk else None
        st = [t for _id, t in STATE.get(scn, []) if _id in order and order[_id] <= i]
        s["_state"] = st[-1] if (st and int(scn) >= 12) else None
        if s.get("block"): s["_block"] = s["block"]
        if s.get("props"): s["_state"] = s["props"]
        sp = list(dict.fromkeys(onscreen_speakers(s)))
        s["_speaker"] = sp[0] if sp else None
        partner = None
        if s["_speaker"]:
            others = [w for w in s["who"] if w != s["_speaker"]]
            if others:
                partner = others[0]
            else:
                near = list(range(i - 1, max(-1, i - 4), -1)) + list(range(i + 1, min(len(shots), i + 4)))
                for pool in ("speakers", "who"):          # someone who actually speaks nearby comes first
                    for j in near:
                        cands = onscreen_speakers(shots[j]) if pool == "speakers" else shots[j]["who"]
                        for k in cands:
                            if k != s["_speaker"] and k in C:
                                partner = k; break
                        if partner: break
                    if partner: break
        s["_partner"] = partner
    if int(scn) >= 7:
        plan_coverage(shots)
    return shots

PHONE_RE = re.compile(r"phone (?:held|to)|on the phone|phone up|holding (?:his|her) phone|phone in (?:his|her) hand|phone call|phone low|phone to (?:his|her) ear|phone at (?:his|her) ear|phone screen|video call|wall screen", re.I)

def plan_coverage(shots):
    """Film-style coverage: wide two-shot to open a conversation and after a long speech,
    a close-up on whoever gives a longer opinion, and over-the-shoulder shots for quick replies."""
    prev_pair, prev_cov, prev_spk = None, None, None
    for s in shots:
        S, P = s.get("_speaker"), s.get("_partner")
        is_call = bool(PHONE_RE.search(s["frame"])) or any(parse_owner(o)[0] in ("phone", "screen", "tv", "pa") for _, o, _ in s["dialogue"])
        present = bool(P) and P in C and (P in s["who"] or (s.get("_block") and re.search(r"\b" + re.escape(name(P).split()[-1].lower()) + r"\b", s["_block"].lower())) or not s.get("_block"))
        if S and P and P in C and not is_call and present:
            pair = frozenset((S, P))
            words = len(" ".join(l for _, o, l in s["dialogue"]).split())
            chained = s["start"].lower().startswith("last frame")
            if chained and pair == prev_pair and prev_cov: cov = prev_cov          # same frame continues: keep the framing
            elif pair != prev_pair: cov = "WIDE"                                 # a conversation opens wide
            elif words >= 14: cov = "PUSH" if int(s.get("_scn", "0")) >= 12 else "CLOSE"   # a longer opinion: in to the face (12+: two-shot, push in, back out)
            elif prev_cov in ("CLOSE", "PUSH") and S != prev_spk: cov = "WIDE"             # after someone's speech, back to wide
            elif prev_cov == "OTS": cov = "WIDE"
            else: cov = "OTS"
            s["_cover"] = cov
            if cov in ("WIDE", "OTS", "PUSH") and P not in s["who"]:
                s["who"] = list(s["who"]) + [P]
            prev_pair, prev_cov, prev_spk = pair, cov, S
        elif not s["who"]:
            prev_pair, prev_cov, prev_spk = None, None, None

def cover_frame(s):
    S, P, cov = s["_speaker"], s["_partner"], s["_cover"]
    nS, nP = name(S), name(P)
    if cov == "PUSH":
        return (f"TWO-SHOT (the camera will later move in to {nS}'s face): {nS} and {nP} both fully visible in their places, faces clearly seen in three-quarter profile, looking at each other; {nS} is about to speak, the feeling already on {pro(S)} face.")
    if cov == "WIDE":
        return (f"WIDE TWO-SHOT: the whole moment exactly as the STAGING describes, everyone in their places and on their own side of the frame. "
                f"{nS} and {nP} are both fully visible, faces clearly seen in three-quarter profile, looking at each other; {nS} is speaking to {nP}.")
    if cov == "CLOSE":
        return (f"MEDIUM CLOSE-UP on {nS} while {she(S)} speaks, filmed from the same side of the room as the wide shot, so {nS} is on the same side of the frame as in the wide shot; "
                f"{nP} is just out of frame, and {nS}'s eyes are on {nP}.")
    return (f"OVER-THE-SHOULDER SHOT: over {nP}'s shoulder onto {nS}'s face. The back of {nP}'s head and shoulder are soft in the foreground on {nP}'s own side of the frame; "
            f"{nS} is in sharp focus, eyes on {nP}.")

def eyeline(scn, s):
    who = s["who"]
    if not who:
        return None
    phone = any(parse_owner(o)[0] in ("phone", "screen") for _, o, _ in s["dialogue"])
    if s.get("_speaker"):
        S, P = s["_speaker"], s.get("_partner")
        fr = s["frame"].lower()
        if re.search(r"phone (?:held|to|at)|on the phone|phone up|holding (?:his|her) phone|phone in (?:his|her) hand|phone call|phone low", fr):
            if scn != "1" and not re.search(r"video call|screen", fr + " " + s["scene"].lower()):
                return f"{name(S)} speaks into the phone at {pro(S)} ear, eyes looking ahead or down into the distance as people do on a call. Nobody looks into the camera lens at any moment."
            return f"{name(S)} keeps {pro(S)} eyes on the phone screen, talking to the face on the video call. Nobody looks into the camera lens at any moment."
        if P:
            off = "" if P in who else f" ({name(P)} is just off-camera, exactly where the previous shot placed {'her' if P in FEM else 'him'})"
            back = "".join(f" {name(w)} looks back at {name(S)}." for w in who if w != S)
            return f"{name(S)} looks directly into {name(P)}'s eyes while speaking{off}.{back} Eye contact is held for the whole clip unless the timestamps say someone looks away. Nobody looks into the camera lens at any moment."
        return f"{name(S)} looks at the person {she(S)} is speaking to, just off-camera. Nobody looks into the camera lens at any moment."
    if phone:
        return "Everyone in the frame keeps their eyes on the phone or screen they are listening to, or looks down in thought. Nobody looks into the camera lens at any moment."
    if len(who) > 1:
        return "Everyone keeps looking where they were looking in the first frame (at each other, or at the action), and only changes when the timestamps say so. Nobody looks into the camera lens at any moment."
    return f"{name(who[0])}'s eyes follow the action exactly as written; {she(who[0])} never looks into the camera lens."

ACT_RULES = [
 (("cold", "smug", "superior", "satisfied", "victorious", "triumphant and cruel", "fake", "oily", "watchful"),
  "coldness lives in the face: a very still face, narrowed eyes, a small tight smile that never reaches the eyes, the chin slightly raised"),
 (("curious", "intrigued", "puzzled", "thoughtful", "suspicious"),
  "curiosity lives in the face: the eyebrows lift slightly, the head tilts, the eyes narrow in thought"),
 (("angry", "anger", "fury", "furious", "rage", "roar", "shout", "cruel", "threat", "glare", "snap", "storm", "bitter", "mock"),
  "anger lives in the body: jaw clenched, the veins on the neck and temples standing out, nostrils flaring, eyes hard, chest heaving, a pointing finger or tightening fists"),
 (("cry", "tears", "sob", "grie", "sad", "broken", "devastat", "heartbr", "weep", "hurt", "pain", "lonely"),
  "sadness lives in the body: the eyes turning red and wet, lips trembling, chin quivering, shoulders sinking, the breath catching, a hand wiping tears away"),
 (("shock", "stunned", "freez", "horror", "realis", "gasp", "widen", "pale", "trap"),
  "shock lives in the body: eyes widening, the breath stopping, the mouth falling slightly open, a hand rising to the mouth or chest, the whole body going still"),
 (("fear", "afraid", "nervous", "terrif", "panic", "scared", "trembl", "frighten", "desperate", "worr", "anxious", "troubled", "concern", "tense", "uneasy"),
  "fear lives in the body: quick shallow breathing, eyes darting, swallowing hard, trembling hands"),
 (("joy", "laugh", "happy", "grin", "celebrat", "proud", "delight", "overjoy"),
  "joy lives in the body: eyes crinkling, a smile that reaches the eyes, shoulders lifting, light open gestures"),
 (("tender", "gentle", "patient", "loving", "bless", "hug", "comfort", "warm"),
  "tenderness lives in the body: soft eyes, a slow careful touch, leaning in, a gentle breath"),
 (("firm", "determin", "steady", "resolv", "dignity", "brave", "commanding", "calm"),
  "determination lives in the body: chin lifted, steady eyes that do not blink away, one slow deep breath, a still, upright posture"),
]

def acting(scn, s):
    txt = " ".join([s["scene"], s.get("_block") or ""] + [a for _, a in s["timeline"]]).lower()
    tells = [t for keys, t in ACT_RULES if any(k in txt for k in keys)][:3]
    base = "Play it like a real person living this moment, not like an AI: every word and every movement matches the feeling. Each line is spoken the way a real person would say it in this situation, with real breathing and natural pauses."
    return base + (" " + " ".join(t[0].upper() + t[1:] + "." for t in tells) if tells else "")

SMOOTH = ("Every movement is smooth, continuous and natural, like a real actor on a film set: no jerks, no robotic or sudden moves, no frozen bodies. "
          "Each action starts gently, carries through with real weight and finishes gently: sitting down, standing up, walking in, walking out and closing the door, "
          "picking things up and putting them down, touching, hugging, pushing, throwing.")
DETAILS = ("Hands and faces are alive like a real person's: hands hold, adjust, rest in a pocket or on the table, touch the face or glasses while thinking, then settle back smoothly. "
           "Small details (a breath before speaking, a glance down, fingers tightening, a hand going into a pocket and coming back out) give the moment life, but never distract from the main action.")

ACCENT = {
 "ireti": "a pure Yoruba-Nigerian accent of a young Lagos woman", "chief": "a pure, heavy Yoruba-Nigerian accent of an elderly Lagos chief",
 "femi": "an educated Lagos Nigerian accent (clearly Nigerian, not American or British)", "gabriel": "a pure Igbo-Nigerian accent",
 "funmi": "a pure Yoruba-Nigerian accent of a Lagos mother", "dayo": "a Lagos street Nigerian accent of a young man",
 "ronke": "a crisp Yoruba-Nigerian accent", "audu": "a pure Hausa-Nigerian accent", "hassan": "a northern Hausa-Nigerian accent",
 "lekan": "a smooth Yoruba-Nigerian accent", "grace": "a soft Nigerian accent", "okoro": "a pure Igbo-Nigerian accent",
 "jide": "a heavy Lagos Nigerian accent with a pidgin flavour", "chioma": "a pure Igbo-Nigerian accent of a young Lagos woman",
 "segun": "a polished Yoruba-Nigerian accent", "kunle": "a Yoruba-Nigerian accent", "lola": "a Nigerian accent softened by years in London, still clearly Nigerian",
 "ajala": "a pure Yoruba-Nigerian accent"}
GESTURES = {
 "ireti": "folds her hands in front of her, tucks a loose braid behind her ear, wipes a tear away fast, smooths the front of her clothes",
 "chief": "drums his fingers on the armrest or the top of his cane, rubs his white beard slowly, grips the armrest, turns his face away when hurt",
 "femi": "pushes his glasses up, glances at his watch, slips a hand into his trouser pocket and takes it back out, rubs his eyes, straightens his cufflink",
 "gabriel": "leans in with his forearms on the table, adjusts his glasses, rests a gentle hand on a friend's shoulder, opens his palms when explaining",
 "funmi": "presses a hand to her chest, adjusts her head wrap, strokes her child's hand, clasps her hands in her lap",
 "dayo": "scratches the back of his head, fidgets with his bag strap, waves his hands when excited, drops his shoulders when hurt",
 "ronke": "keeps her hands folded at her waist, smooths her dress, straightens her white collar, holds her chin a little too high",
 "audu": "strokes his beard, nods slowly, rests his hands on his knees",
 "hassan": "clasps his hands calmly, holds a file or pen, touches the stethoscope around his neck, gives one slow nod",
 "lekan": "pats people on the arm or shoulder, adjusts his gold watch, touches his gold-rimmed glasses, spreads his hands wide",
 "grace": "clasps her hands, touches her name badge, straightens her scrubs",
 "okoro": "closes his file before bad news, rubs the back of his neck, rests a hand gently on a shoulder",
 "jide": "wipes sweat off his forehead with his hand, points his finger, slaps the counter, puts his hands on his hips",
 "chioma": "puts a hand on her hip, chews gum, rolls her eyes, flicks her hand dismissively",
 "segun": "checks his watch, adjusts his tie, rubs his forehead, leans back in his chair",
 "kunle": "pushes his glasses up his nose, folds his arms, taps a pen",
 "lola": "presses her fingers to her lips, touches her earring, wraps her arms around herself",
 "ajala": "points into the crowd, lifts his gold guitar, shades his eyes, throws his head back laughing"}

def own_feeling(s, k):
    """The character's own feeling from the last sentence of the staging map, e.g. 'Femi worried; Ireti steady'."""
    blk = (s.get("_block") or "").strip()
    if not blk: return None
    last = re.split(r"(?<=\.)\s+", blk)[-1]
    first = name(k).split()[-1] if k in ("ronke", "audu", "hassan", "okoro", "jide", "lekan", "grace") else name(k).split()[0]
    m = re.search(r"\b" + re.escape(first) + r"\b\s+([^;.]+)", last, re.I)
    return m.group(1).strip() if m else None

def face_box(scn, s, k):
    feel = own_feeling(s, k)
    src = (feel or " ".join([s["scene"]] + [a for _, a in s["timeline"]])).lower()
    tells = [t.split(":", 1)[1].strip() for keys, t in ACT_RULES if any(x in src for x in keys)][:2]
    speaking = k == s.get("_speaker") or any(parse_owner(o)[1] == k and parse_owner(o)[0] == "on" for _, o, _ in s["dialogue"])
    role = "while speaking, the face carries every word" if speaking else "while listening, the face reacts to every word"
    mood = f"feeling {feel}" if feel else "feeling what this moment means"
    return (f"{name(k).upper()} ({mood}): {role}; " + ("; ".join(tells) if tells else "small, real changes in the eyes and mouth")
            + "; the head turns and tilts naturally toward the person they are with.")


# ---------------------------------------------------------------------------------------------
# DIRECTOR'S LOCKS (from Scene 12): one ACCENT LOCK per character and one EMOTION LOCK per feeling.
# ---------------------------------------------------------------------------------------------
ACCENT_LOCK = {
 "ireti": "IRETI: a young Yoruba woman from Mushin, Lagos. Warm, clear Nigerian English with a Yoruba rhythm: every syllable given its own even beat, soft rolled r, vowels pure and open. Respectful 'sir' and 'ma'. Bright and musical when happy, low and quiet when hurt.",
 "chief": "CHIEF ADENUGA: an elderly Yoruba Lagos chief. Deep, slow, heavy Yoruba-Nigerian English, slightly hoarse with age, rolling r, long weighed pauses between phrases, the voice of a man used to being obeyed.",
 "femi": "FEMI: an educated young Lagos man. Crisp, quicker Nigerian English with Nigerian vowels and rhythm, a light Yoruba lilt that gets stronger when he is emotional. Never American, never British.",
 "gabriel": "GABRIEL: an Igbo man from the east, living in Lagos. Quick, lively Igbo-Nigerian English, clipped consonants, the voice rising and falling in Igbo tones, warm and friendly.",
 "funmi": "MAMA FUNMI: a Yoruba Lagos mother, weak from illness. Soft, breathy, sing-song Yoruba-Nigerian English, tender and slow, the voice of a praying mother.",
 "dayo": "DAYO: a teenage Lagos boy. Fast, excited Lagos Nigerian English with a Pidgin flavour, high energy, his voice cracking when emotional.",
 "ronke": "AUNTY RONKE: a strict Yoruba housekeeper. Crisp, formal Yoruba-Nigerian English, every word sharp and controlled, cold and polite on top, sharp underneath.",
 "audu": "MALLAM AUDU: an elderly Hausa gateman from the north. Slow, gentle Hausa-Nigerian English, soft consonants and a calm northern rhythm, simple words, a warm smile in the voice.",
 "hassan": "DR. HASSAN: a northern Hausa doctor. Calm, measured, formal Nigerian English with a soft northern rhythm, every word clear and careful.",
 "lekan": "LEKAN: a rich Yoruba businessman. Deep, smooth, honeyed Yoruba-Nigerian English, slow and oily, false warmth on every word.",
 "segun": "SEGUN: a busy Yoruba executive in Abuja. Polished, quick, formal Yoruba-Nigerian English, the voice of a man always in a hurry.",
 "kunle": "KUNLE: a Yoruba banker in Port Harcourt. Gruff, blunt Yoruba-Nigerian English, short sentences.",
 "lola": "LOLA: a Nigerian woman who has lived in London for years. Clearly Nigerian English, softened at the edges by London, gentle and emotional.",
 "ajala": "COMMANDER AJALA: an old Yoruba juju music star. A big, joyful showman's Yoruba-Nigerian voice, laughing between words.",
}
def accent_lock(k):
    return ACCENT_LOCK.get(k) or f"{name(k).upper()}: {ACCENT.get(k, 'a natural Nigerian accent')}."

EMOTION_LOCK = [
 # (name, keywords, VOICE, FACE, BODY)
 ("ANGRY", ("angry", "anger", "fury", "furious", "rage", "roar", "shout", "glare", "snap", "storm", "bitter", "out!", "fired", "hard", "sharp"),
  "the voice rises and hardens, words are bitten off and pushed out through the teeth, breath short and loud between phrases",
  "jaw clenched, the veins on the neck and temples standing out, nostrils flaring, eyes hard and fixed, brows pulled down",
  "chest heaving, shoulders rising, fists tightening or a finger pointing, leaning forward"),
 ("COLD", ("cold", "smug", "superior", "contempt", "satisfied", "victorious", "cruel", "fake", "oily", "watchful", "dismiss", "secretive"),
  "the voice goes quiet, slow and flat, each word placed carefully like a blade, no warmth at all",
  "a very still face, narrowed eyes, a thin smile that never reaches the eyes, the chin slightly raised",
  "very little movement, hands folded or still, looking down at the other person"),
 ("SAD", ("sad", "chin trembl", "lips trembl", "lip trembl", "voice break", "hurt", "pain", "lonely", "broken", "heartbr", "devastat", "grie", "mourn", "alone", "ashamed"),
  "the voice is low and soft, it cracks and catches on the important words, small pauses to swallow",
  "eyes turning red and wet, the lips trembling, the chin quivering, the brows pulled up in the middle",
  "shoulders sinking, head lowering, hands holding each other or the chest, slow heavy breathing"),
 ("CRYING", ("cry", "crying", "tears", "sob", "weep"),
  "the words come out broken between sobs, the voice wet and shaking, breath catching",
  "tears running down the cheeks, red swollen eyes, the mouth pulled down, the face crumpling",
  "shoulders shaking, a hand wiping the tears away or covering the mouth"),
 ("SHOCKED", ("shock", "stunned", "freez", "frozen", "horror", "gasp", "pale", "speechless", "white", "stammer"),
  "the voice drops to almost a whisper or stops, words come out slowly, disbelieving",
  "eyes wide open, the mouth falling slightly open, the colour leaving the face",
  "the whole body going still, the breath stopping, a hand rising slowly to the mouth or chest"),
 ("AFRAID", ("fear", "afraid", "nervous", "terrif", "panic", "scared", "trembling hands", "hands tremble", "frighten", "worr", "anxious", "troubled", "uneasy", "tense", "alert"),
  "the voice is quick, quiet and unsteady, words rushing, swallowing between them",
  "eyes darting, brows raised and pulled together, lips pressed tight",
  "quick shallow breathing, trembling hands, glancing over the shoulder, stepping back"),
 ("DESPERATE", ("desperate", "plead", "begging", "please"),
  "the voice is urgent and breaking, rising at the end of each phrase, almost begging",
  "eyes wide and wet, searching the other person's face, brows pulled up",
  "leaning in, hands open or reaching out, the breath fast"),
 ("HAPPY", ("joy", "laugh", "happy", "grin", "celebrat", "proud", "delight", "overjoy", "smil", "bright", "excited", "playful", "cheer"),
  "the voice is bright, warm and quick, a laugh bubbling under the words",
  "eyes crinkling, a full smile that reaches the eyes, cheeks lifted",
  "shoulders lifting, light open gestures, the body leaning toward the other person"),
 ("TENDER", ("tender", "gentle", "loving", "bless", "hug", "comfort", "warm", "soft", "kind", "moved", "touched", "peaceful", "grateful", "sincere"),
  "the voice is soft, low and slow, every word given with care, almost a whisper at the end",
  "soft eyes, a small warm smile, the face relaxed and open",
  "leaning in, a slow careful touch, a gentle breath out"),
 ("DETERMINED", ("firm", "determin", "steady", "resolv", "dignity", "brave", "commanding", "calm", "decisive", "serious", "upright", "dignified", "confident"),
  "the voice is steady, low and clear, no rush, each word final",
  "steady eyes that do not blink away, the jaw set, the chin lifted",
  "a still, upright posture, one slow deep breath before speaking"),
 ("CURIOUS", ("curious", "intrigued", "puzzled", "thoughtful", "suspicious", "confused", "surprised", "hopeful"),
  "the voice lifts with the question, slower, thinking while speaking",
  "eyebrows lifting slightly, the head tilting, the eyes narrowing in thought",
  "leaning slightly forward, still hands, a small step closer"),
]

SAD_WORDS = ("dying", "died", "dead", "death", "collapsed", "nobody comes", "nobody came", "alone", "forgive", "sorry", "lost")
FACES = {}
for _l in (HERE / "faces.txt").read_text().splitlines():
    if _l.strip() and not _l.startswith("#"):
        _i, _k, _e = [x.strip() for x in _l.split("|", 2)]
        FACES[(_i, _k)] = _e

def _match(src):
    return [e for e in EMOTION_LOCK if any(re.search(r"\b" + re.escape(x), src) for x in e[1])]

def emotions_of(s, k):
    hand = FACES.get((s.get("_oid", s["id"]).replace("-B", ""), k))
    if hand:                                                # hand-checked face (Scenes 15-24) always wins
        found = _match(hand.lower())
        if re.search(r"false|forced|thin smile", hand):
            found = [e for e in EMOTION_LOCK if e[0] == "COLD"] + [e for e in found if e[0] not in ("COLD", "HAPPY")]
        elif re.search(r"laugh|smil", hand) and not re.search(r"hidden|trying not", hand):
            found = [e for e in EMOTION_LOCK if e[0] == "HAPPY"] + [e for e in found if e[0] != "HAPPY"]
        elif re.search(r"\basleep\b", hand):
            found = [e for e in EMOTION_LOCK if e[0] == "AFRAID"] if "frighten" in hand else found
        return found[:2], hand
    feel = own_feeling(s, k)
    mine = " ".join(l for _, o, l in s["dialogue"] if parse_owner(o)[1] == k).lower()
    shot = " ".join([s["scene"], s["frame"]] + [a for _, a in s["timeline"]]).lower()
    # 1) what this shot's own action rows say about THIS person ("He says it coldly") wins
    def short(x):
        return name(x).split()[-1].lower() if x in ("ronke", "audu", "hassan", "okoro", "jide", "lekan", "grace") else name(x).split()[0].lower()
    mine_acts = []
    for _, a in s["timeline"]:
        for cl in re.split(r"[;]", a.lower()):
            pr = re.match(r"\s*(he|his|she|her)\b", cl)
            if re.search(r"\b" + re.escape(short(k)) + r"\b", cl) or (pr and (pr.group(1) in ("she", "her")) == (k in FEM) and (len([w for w in s["who"] if (w in FEM) == (k in FEM)]) == 1 or k == s.get("_speaker"))):
                mine_acts.append(cl)
    tl = " ".join(mine_acts)
    found = _match(tl) if tl else []
    src = tl
    if not found:
        found = _match(feel.lower()) if feel else []
        src = feel.lower() if found else shot                  # the character's own feeling wins; the shot text is only a fallback
    if not found:
        found = _match(shot)
    if any(w in mine for w in SAD_WORDS) and not any(e[0] in ("SAD", "CRYING") for e in found[:2]):
        found.insert(min(1, len(found)), next(e for e in EMOTION_LOCK if e[0] == "SAD"))
    if re.search(r"with joy|for joy|laugh|celebrat|overjoy", src):         # 'shouts with joy' is joy, not anger
        found = [e for e in found if e[0] not in ("ANGRY", "COLD", "AFRAID")] or [next(e for e in EMOTION_LOCK if e[0] == "HAPPY")]
        found = [next(e for e in EMOTION_LOCK if e[0] == "HAPPY")] + [e for e in found if e[0] != "HAPPY"]
    neg = {"ANGRY", "COLD", "SAD", "CRYING", "SHOCKED", "AFRAID", "DESPERATE"}
    if any(e[0] in neg for e in found) and not re.search(r"smil|laugh|grin|joy", src):
        found = [e for e in found if e[0] not in ("HAPPY", "TENDER")]
    return found[:2], feel

def emotion_lock(s, k, speaking):
    found, feel = emotions_of(s, k)
    if not found:
        return f"{name(k).upper()}: real, truthful feeling for this exact moment: small, living changes in the eyes, mouth and breathing."
    parts = []
    for nm, _, voice, face, body in found:
        parts.append(f"{nm}: " + (f"VOICE: {voice}. " if speaking else "") + f"FACE: {face}. BODY: {body}.")
    return f"{name(k).upper()} ({'feeling ' + feel if feel else 'this moment'}, {'while speaking' if speaking else 'while listening, mouth closed'}): " + " ".join(parts)

def delivery(s, k):
    found, _ = emotions_of(s, k)
    return f" Delivery: {found[0][0].lower()}, {found[0][2]}." if found else ""

SOUND_FX = [
 (r"(open|clos|shut|slam|push)\w*[^.;]{0,25}\bdoors?\b|\bdoors?\b[^.;]{0,20}(open|clos|shut|swing|slam)", "the door handle turning and the door swinging and closing with a real wooden sound"),
 (r"\bknock", "real knocks on wood"),
 (r"\b(walk|walks|walking|steps|tiptoe|strides|hurr)", "real footsteps matching every step on the floor surface (marble, tiles, concrete or grass)"),
 (r"\b(run|runs|running|rushing)", "fast running footsteps and hard breathing"),
 (r"\b(splash|into the water|into the toilet|into the bowl|fountain|throws? .* water|lagoon)", "a real splash of water at the exact moment the object or water hits"),
 (r"\bflush", "a real toilet flush"),
 (r"\b(push|pushes|shove)", "the real thud and shuffle of a body being pushed"),
 (r"\b(tray|bowl|cup|cups|tea|plate|glass|spoon)", "real clinks of cups, plates and spoons"),
 (r"\b(falls? (to|on|onto|off|into)|drops? (the|a|his|her|onto|to the|into)|dropped|hits the floor|rolls on the floor|lands on)", "a real thud as it hits the floor"),
 (r"\b(phone rings|ringing|buzz)", "the phone really ringing or buzzing"),
 (r"\brain\b", "real rain"),
 (r"\b(thunder|lightning)", "real thunder"),
 (r"\b(applaud|clap|applause)", "real clapping"),
 (r"\bwheelchair\b", "wheelchair wheels rolling softly"),
 (r"\bcane\b", "the cane tapping on the floor"),
 (r"\b(car|cars|suv|van)\b", "a real car engine and car doors"),
 (r"\b(paper|papers|envelope|file|forms|report)\b", "paper rustling"),
]

def action_sounds(s):
    txt = " ".join([s["frame"], s["scene"]] + [a for _, a in s["timeline"]]).lower()
    out = []
    for pat, snd in SOUND_FX:
        if re.search(pat, txt) and snd not in out:
            out.append(snd)
    return out[:5]

VOICE_KINDS = ("phone", "screen", "tv", "pa", "off", "memory")

def voice_only(scn, s):
    return int(scn) >= 7 and s["dialogue"] and all(parse_owner(o)[0] in VOICE_KINDS for _, o, _ in s["dialogue"])


# EMOTION ARC (from Scene 12): how each feeling grows second by second. Each phase = (VOICE while speaking, FACE & HANDS & BODY).
EMOTION_ARC = {
 "ANGRY": {"START": ("", "jaw tight and working, eyes fixed hard on the other person, breathing slow and heavy through the nose, one hand resting still"),
           "BUILD": ("starts low and tight, holding the anger back", "leaning forward a little, brows pulling down, one hand lifting off the armrest or from the side"),
           "PEAK": ("bursts out loud and hard on these words, bitten off through the teeth", "the veins on the neck and temples standing out, nostrils flaring, eyes blazing, a finger pointing or a fist tightening, chest rising"),
           "AFTER": ("", "chest heaving, breathing hard through the nose, the pointing hand slowly coming back down, eyes still hard")},
 "COLD": {"START": ("", "very still face, a slow blink, hands folded or resting still"),
          "BUILD": ("quiet, slow and flat", "the chin rising slightly, a thin smile starting at the corner of the mouth"),
          "PEAK": ("each word placed slowly like a blade, no warmth", "eyes narrowing, leaning in slightly, the thin smile never reaching the eyes"),
          "AFTER": ("", "a small cold smile, hands folding calmly, looking down at the other person")},
 "SAD": {"START": ("", "eyes lowering, a slow heavy breath in, shoulders sinking"),
         "BUILD": ("quiet and soft, a catch in the throat", "eyes filling with tears, brows pulling up in the middle, one hand moving to the chest"),
         "PEAK": ("the voice cracks and breaks on these words", "lips trembling, chin quivering, a tear falling down the cheek"),
         "AFTER": ("", "looking down, wiping the tear away with the back of the hand, a shaky breath out")},
 "CRYING": {"START": ("", "lips pressed together, tears welling up, a shaky breath"),
            "BUILD": ("wet and shaking, broken between small sobs", "tears running down, the face starting to crumple"),
            "PEAK": ("breaking into a sob on these words", "the face crumpling, shoulders shaking, a hand covering the mouth"),
            "AFTER": ("", "the hand wiping both cheeks, a long shaky breath, eyes red and swollen")},
 "SHOCKED": {"START": ("", "the body freezing, eyes widening"),
             "BUILD": ("almost a whisper, slow and disbelieving", "the mouth falling slightly open, the colour leaving the face"),
             "PEAK": ("the words come out in disbelief, the breath catching", "a hand rising slowly to the mouth or chest, the breath stopping"),
             "AFTER": ("", "a slow breath out, still staring, the hand slowly coming down")},
 "AFRAID": {"START": ("", "a quick glance away, swallowing hard, hands fidgeting"),
            "BUILD": ("quick, quiet and unsteady", "eyes darting, lips pressed tight, shoulders rising"),
            "PEAK": ("the voice shaking on these words", "eyes wide, a small step back, a trembling hand pressing to the chest"),
            "AFTER": ("", "quick shallow breaths, glancing over the shoulder")},
 "DESPERATE": {"START": ("", "leaning in, hands open, eyes searching the other person's face"),
               "BUILD": ("urgent, rising at the end of each phrase", "brows pulled up, eyes wet, the breath fast"),
               "PEAK": ("breaking and begging on these words", "a hand reaching out toward the other person, eyes wide and wet"),
               "AFTER": ("", "hands dropping slowly, waiting, eyes still searching")},
 "HAPPY": {"START": ("", "a smile beginning in the eyes, shoulders relaxing"),
           "BUILD": ("bright, warm and quick", "the smile spreading, hands opening, leaning toward the other person"),
           "PEAK": ("a laugh bursting through these words", "a full smile that reaches the eyes, head tipping back, a hand clapping or touching the other person's arm"),
           "AFTER": ("", "still smiling, shaking the head happily, a happy breath out")},
 "TENDER": {"START": ("", "soft eyes, the face relaxed and open"),
            "BUILD": ("soft, low and slow", "leaning in a little, a small warm smile"),
            "PEAK": ("almost a whisper on these words, full of care", "a slow gentle touch of the hand, eyes shining"),
            "AFTER": ("", "a small warm smile, holding the look, a gentle breath out")},
 "DETERMINED": {"START": ("", "one slow deep breath in, the chin lifting, the back straightening"),
                "BUILD": ("steady, low and clear", "steady eyes that do not blink away, hands still"),
                "PEAK": ("firm and final on these words", "the jaw set, one small firm nod, eyes not moving from the other person"),
                "AFTER": ("", "staying upright and still, holding the look")},
 "CURIOUS": {"START": ("", "the head tilting slightly, eyes narrowing in thought"),
             "BUILD": ("slower, thinking while speaking", "brows lifting, a hand rising to the chin"),
             "PEAK": ("lifting with the question", "leaning forward, the hand coming down from the chin, eyes fixed on the other person"),
             "AFTER": ("", "waiting for the answer, the head still tilted")},
 "CALM": {"START": ("", "relaxed face, natural breathing, eyes on the other person"),
          "BUILD": ("natural and clear", "small natural nods, hands moving gently with the words"),
          "PEAK": ("clear and sure on these words", "one open hand gesture, eyes steady"),
          "AFTER": ("", "the hand settling, natural breathing, still looking at the other person")},
}

def arc_name(s, k):
    found, _ = emotions_of(s, k)
    return found[0][0] if found else "CALM"

def arc_cell(s, k, phase, speaking):
    nm = arc_name(s, k)
    voice, body = EMOTION_ARC[nm][phase]
    if phase != "PEAK":
        body = ", ".join(p for p in body.split(", ") if not re.search(r"\bhands?\b|finger|fist|\barm\b", p)) or "the feeling held in the face"
    label = {"START": "starting", "BUILD": "building", "PEAK": "at its strongest", "AFTER": "after"}[phase]
    txt = f"{name(k).upper()} ({nm.lower()}, {label}): "
    if speaking and voice:
        txt += f"VOICE: {voice}; "
    elif not speaking:
        txt += "mouth closed, "
    if s.get("split") or (len(s["who"]) == 1 and PHONE_RE.search(s["frame"])):   # alone on a call: the phone stays at the ear
        for x, y in (("a slow gentle touch of the hand", "the free hand pressing gently to the chest"),
                     ("reaching out to touch the other person's arm", "the free hand gripping the phone tighter"),
                     ("a hand clapping or touching the other person's arm", "the free hand flying up in joy"),
                     ("a finger pointing or a fist tightening", "the free hand tightening into a fist"),
                     ("a hand reaching out toward the other person", "the free hand gripping the phone tighter"),
                     ("one hand lifting off the armrest or from the side", "the free hand lifting"),
                     ("a hand covering the mouth", "the free hand covering the mouth")):
            body = body.replace(x, y)
        body += ", the phone staying at the ear"
    return txt + body

# BEHAVIOUR CHAINS (from Scene 12): what each person's hands do, second by second. Each chain = START, BUILD, AFTER
# (at the strongest moment the hands follow the emotion). Every gesture that starts is finished smoothly.
BEHAVIOUR = {
 "chief":   {"listen": ("his fingers drumming slowly on the armrest", "the fingers stop and his hand grips the armrest", "the grip loosens and the hand rests on his knee"),
             "speak":  ("his hand rubbing his white beard slowly", "the hand comes down from the beard and lifts a little with his words", "the hand rests back on the armrest")},
 "chief_cane": {"listen": ("both hands resting on top of his ivory cane", "his fingers tightening around the cane handle", "the fingers relax on the cane"),
             "speak":  ("both hands resting on top of his ivory cane", "one hand lifts off the cane and moves with his words", "the hand returns to the top of the cane")},
 "ireti":   {"listen": ("her hands folded in front of her", "one hand tucks a loose braid behind her ear, then comes back down", "her hands fold together again"),
             "speak":  ("her hands clasped at her waist", "one hand opens gently, palm up, as she speaks", "the hand returns and her hands clasp again")},
 "femi":    {"listen": ("his right hand resting on his chin, thinking", "the hand comes down from his chin and slides smoothly into his trouser pocket", "the hand comes back out of the pocket and rests at his side"),
             "speak":  ("he pushes his glasses up with one finger", "the hand comes down and moves with his words, palm open", "the hand settles back at his side")},
 "gabriel": {"listen": ("his arms folded", "one hand comes up and adjusts his glasses", "his arms unfold and his hands rest at his sides"),
             "speak":  ("his forearms forward, hands together", "his palms open as he explains", "his hands come back together")},
 "funmi":   {"listen": ("her hands clasped together", "one hand presses softly to her chest", "the hand comes back down and the hands clasp again"),
             "speak":  ("her hands clasped together", "one hand moves gently with her words", "the hands clasp again")},
 "dayo":    {"listen": ("his fingers fiddling with his bag strap", "he scratches the back of his head", "his hands drop to his sides"),
             "speak":  ("his hands at his sides", "his hands wave as he talks", "his hands drop back to his sides")},
 "ronke":   {"listen": ("her hands folded neatly at her waist", "she smooths the front of her dress", "her hands fold again at her waist"),
             "speak":  ("her hands folded at her waist", "one finger lifts slightly to make her point", "the finger comes down and her hands fold again")},
 "audu":    {"listen": ("his hands resting together in front of him", "one hand strokes his grey beard slowly", "the hand comes down and rests with the other"),
             "speak":  ("his hands resting together in front of him", "one hand lifts gently, palm open, as he speaks", "the hand comes back down and rests with the other")},
 "hassan":  {"listen": ("his hands clasped calmly in front of him", "one hand touches the stethoscope around his neck", "his hands clasp again"),
             "speak":  ("his hands clasped calmly", "one hand moves slowly to explain", "the hand comes down and clasps the other")},
 "lekan":   {"listen": ("he adjusts his gold watch", "one hand smooths the front of his agbada", "his hands rest at his sides"),
             "speak":  ("his hands at his sides", "his hands spread wide as he talks", "his hands come together in front of him")},
 "segun":   {"listen": ("one hand rubbing his forehead", "the hand comes down and rests on the desk", "the hand stays flat on the desk"),
             "speak":  ("he adjusts his tie", "one hand moves with his words", "the hand rests on the desk")},
 "kunle":   {"listen": ("his arms folded", "he pushes his glasses up his nose", "his arms fold again"),
             "speak":  ("tapping a pen on the desk", "the pen points as he talks", "he puts the pen down")},
 "lola":    {"listen": ("her arms wrapped around herself", "her fingers touch her earring", "her fingers press to her lips, then come down"),
             "speak":  ("her hands in her lap", "one hand rises to her chest as she speaks", "the hand comes back down to her lap")},
}
HOLD_RE = re.compile(r"\b(holds?|holding|held|carr(?:y|ies|ying)|grips?|gripping|clutch\w*|in (?:his|her) hands?|in both hands|over (?:his|her) head)\b", re.I)
DO_RE = re.compile(r"\b(holds?|holding|carr(?:y|ies|ying)|push(?:es|ing)?|pull(?:s|ing)?|grips?|gripping|picks? up|massag\w*|paints?|painting|writes?|writing|hugs?|hugging|claps?|clapping|lifts?|lifting|presses|pressing|wheels?|wheeling|opens?|closes?|knocks?|switch\w*|pours?|sets? (?:it |the \w+ )?down|puts? (?:it |the \w+ )?down|hands (?:him|her|it|over)|takes (?!a breath|in)|catches|strokes?|stroking|wipes?|wiping|shows?|showing|taps?|tapping|raises?|reaches)\b", re.I)

SETTLE = {"chief": "his hands settle back on the armrests", "chief_cane": "both hands settle back on top of the cane", "funmi": "her hands settle back together",
          "audu": "his hands settle back together in front of him", "segun": "his hands settle on the desk", "kunle": "his hands settle on the desk", "lola": "her hands settle in her lap"}

def _short(k):
    parts = [w for w in name(k).split() if w.lower().rstrip(".") not in ("dr", "aunty", "mallam", "mama", "commander", "uncle", "mr", "mrs")]
    return (parts[0] if parts else name(k).split()[-1]).lower()

def hands_busy_all_shot(scn, s, k):
    """True when the frame or the carried-over props already put something in this person's hands for the whole clip."""
    phone = s.get("split") or PHONE_RE.search(s["frame"])
    for cl in re.split(r"[;.]", (s["frame"] + ". " + (s.get("_state") or "")).lower()):
        m = re.search(r"\b" + re.escape(_short(k)) + r"\b", cl)
        if not m: continue
        if re.search(r"\beach hold", cl):
            return True
        rest = cl[m.end():]
        nxt = min([rest.find(" " + _short(x)) for x in s["who"] if x != k and rest.find(" " + _short(x)) >= 0] or [len(rest)])
        part = rest[:nxt]                                    # only the words about THIS person
        h = HOLD_RE.search(part)
        if h and not (phone and re.search(r"phone", part[h.start():h.start() + 40]) and not re.search(r"\band\b", part[h.start():h.start() + 60])):
            return True
    return False

def behaviour_cell(scn, s, k, phase, speaking, row_acts, prev):
    key = "chief_cane" if (k == "chief" and int(scn) >= 30) else k
    chain = BEHAVIOUR.get(key)
    if not chain:
        return None, prev
    prev = prev or {"last": None, "built": False, "peak": False, "holding": False}
    phone = s.get("split") or (PHONE_RE.search(s["frame"]) and len(s["who"]) == 1)
    mine = " ".join(a for a in row_acts if re.search(r"\b" + re.escape(_short(k)) + r"\b", a.lower()) or (k == s.get("_speaker") and re.match(r"\s*(he|she)\b", a.lower())) or len(s["who"]) == 1)
    if len(s["who"]) > 1:                                   # in a group, only the clauses about this person count
        mine = " ".join(cl for a in row_acts for cl in re.split(r"[;]", a) if re.search(r"\b" + re.escape(_short(k)) + r"\b", cl.lower())
                        or (k == s.get("_speaker") and re.match(r"\s*(he|she)\b", cl.lower())))
    busy_now = bool(mine and DO_RE.search(mine) and not (phone and re.search(r"\b(holds?|holding)\b[^.;]{0,20}phone", mine.lower()) and not re.search(r"(push|pick|wipe|press|reach|lift|clap)", mine.lower())))
    if mine and re.search(r"(put|set|lay|lays|puts|sets|hands? (it|him|her)|gives|drops)\b[^.;]{0,30}\b(down|over|on|to)\b|\bdrops\b", mine.lower()):
        prev["holding"] = False
    elif mine and re.search(r"\b(picks? up|carr|holds?|holding|takes (?!a breath|in)|lifts?|grabs?)\b", mine.lower()):
        prev["holding"] = True
    if mine and re.search(r"\b(hands?|fingers?|fist|arms?|palm)\b", mine.lower()) and not busy_now:
        return f"{name(k).upper()}: the hands do exactly what the ACTION in this row says, nothing more", prev
    if s.get("_busy", {}).get(k) or busy_now or prev["holding"]:
        return f"{name(k).upper()}: hands busy with what they are holding or doing (see ACTION), no extra gesture", prev
    if phase == "PEAK":
        prev["peak"] = True
        return f"{name(k).upper()}: hands follow the emotion at its strongest (see FACE & VOICE)", prev
    talks = any(parse_owner(o)[1] == k and parse_owner(o)[0] == "on" for _, o, _ in s["dialogue"])
    st, bd, af = chain["speak" if talks else "listen"]
    if phone:                                               # one hand is on the phone: only the free hand gestures
        pr = pro(k)
        st = f"the free hand resting at {pr} side"
        bd = bd if bd.startswith("one hand") else (f"the free hand moving gently with {pr} words" if talks else f"the free hand pressing softly to {pr} chest")
        af = f"the free hand settles back at {pr} side"
    if phase == "START":
        step = st
    elif phase == "BUILD":
        if prev["last"] != st and not prev["built"]:          # the start gesture was never shown: begin cleanly instead
            bd = re.sub(r"^the hand comes down from [^,]*? and ", f"{pro(k)} right hand ", bd)
            bd = re.sub(r"^the fingers stop and ", "", bd)
            bd = re.sub(r"^the hand comes down and ", "one hand ", bd)
        step = bd if not prev["peak"] else (af if phone else SETTLE.get(key, "the hands settle naturally and stay still"))
        prev["built"] = True
    else:   # AFTER: only finish a gesture that really started
        step = af if (phone or (prev["built"] and not prev["peak"])) else SETTLE.get(key, "the hands settle naturally and stay still")
    if prev["last"] != step:
        txt = step
    else:                                                   # carried on: describe the hand as it now is, not the move again
        if re.search(r"then comes back down|\b(tucks|scratches|pushes his glasses|adjusts|smooths|touches|presses softly)\b", step):
            txt = f"the hand now resting quietly, no new gesture"   # a one-off gesture is done once, never repeated
        else:
            CONT = [("trouser pocket", f"{pro(k)} hand stays calmly in {pro(k)} trouser pocket"), ("lifts a little with", "the hand keeps moving gently with his words"),
                    ("grips the armrest", f"{pro(k)} hand keeps gripping the armrest"), ("settle", "the hands stay settled and still"),
                    ("opens gently", f"the open hand keeps moving gently with {pro(k)} words"), ("tightening around the cane", "the fingers stay tight around the cane"),
                    ("spread wide", "the hands stay open as he talks"), ("palms open", "the palms stay open as he explains"), ("waves", "the hands keep moving as he talks")]
            txt = next((c for key_, c in CONT if key_ in step), "still: " + step)
    prev["last"] = step
    return f"{name(k).upper()}: {txt}" + (", the other hand holding the phone at the ear" if phone else "") + ", done smoothly", prev

def _ts(x):
    return f"{x // 60}:{x % 60:02d}"

def split_line(line, a, b):
    """Spread a line's sentences over its seconds by word count, so each sentence has its own exact time."""
    parts = [p for p in re.split(r"(?<=[.?!…])\s+", line.strip()) if p]
    span = b - a
    if len(parts) < 2 or span < len(parts):
        return [(a, b, line)]
    words = [max(1, len(p.split())) for p in parts]
    out, t, tot = [], a, sum(words)
    for i, p in enumerate(parts):
        e = b if i == len(parts) - 1 else max(t + 1, min(b - (len(parts) - 1 - i), round(a + span * sum(words[:i + 1]) / tot)))
        out.append((t, e, p)); t = e
    return out

DESOUND = [(r"\b(soft )?(hausa )?music plays from the radio\b", "the old radio sits quietly on the table"), (r"\bmusic plays\b", "the radio sits quietly"),
           (r"\broars\b", "raises his voice"), (r"\bshouts\b", "calls out"), (r"\b(a )?distant thunder\b;?\s*", "dark clouds move across the sky; "), (r"\bthunder (rumbles|rolls|cracks)( softly)?\b", "dark clouds roll across the sky"),
           (r"\bthunder\b", "dark clouds"), (r"\bfootsteps leave\b", "the others walk out"), (r"\b(soft )?footsteps\b", "someone walking"),
           (r"\bthe puppy barks( wildly)?\b", "the puppy jumps about"), (r"\bbarks?\b", "jumps"), (r"\b(phone|it) rings\b", "the phone screen lights up"),
           (r"\bringing\b", "lit up"), (r"\bknocks? (twice|softly)?\b", "taps lightly on the door"), (r"\bthe door creaks\b", "the door moves"),
           (r"\b(applause|clapping)\b", "people applauding"), (r"\bthe music\b", "the band playing")]
def desound(t):
    for a_, b_ in DESOUND:
        t = re.sub(a_, b_, t, flags=re.I)
    return re.sub(r";\s*;", ";", t).strip()

def short_tag(scn, k):
    """A few words that tell who is who: the name and the main clothing."""
    idt = ident(scn, k)
    wear = idt.split(", wearing ")[1] if ", wearing " in idt else idt
    wear = re.split(r" with | and |,", wear)[0].strip()
    return f"{name(k)} (in {wear})"

def second_by_second(scn, s, _sec, compact=False):
    """Section 4 from Scene 12: one ordered script of every second, with the actions AND the exact words said in them."""
    who = s["who"]
    say = []                                                   # (start, end, text)
    for t, o, line in s["dialogue"]:
        a, b = [_sec(x) for x in t.split("-")]
        kind, k, look = parse_owner(o)
        if kind == "on" and compact:
            nm = short_tag(scn, k); verb = f"says in {pro(k)} Nigerian accent"
        elif kind == "on":
            nm = f"{name(k).upper()} ({ident(scn, k)})"; verb = "IS THE ONLY ONE TALKING and SAYS"
        elif kind == "x":
            nm = k.upper(); verb = "SAYS"
        else:
            nm = (name(k).upper() if k in C else k.upper()); verb = {"phone": "(voice from the phone) SAYS", "screen": "(voice from the screen) SAYS", "tv": "(voice from the TV) SAYS",
                                                                      "pa": "(voice from the speakers) SAYS", "off": "(voice from off-screen) SAYS", "memory": "(remembered voice) SAYS"}[kind]
        for x, y, part in split_line(line, a, b):
            say.append((x, y, f'{nm} {verb}: "{part}"', k if kind == "on" else None))
    acts = [(_sec(t.split("-")[0]), _sec(t.split("-")[1]), a) for t, a in s["timeline"]]
    end = max([b for _, b, _ in acts] + [b for _, b, _, _ in say] + [s.get("dur", 10)])
    cuts = sorted({0, end} | {a for a, _, _ in acts} | {b for _, b, _ in acts} | {a for a, _, _, _ in say} | {b for _, b, _, _ in say})
    if compact:
        rows = []
    else:
      rows = ["4. SECOND-BY-SECOND SCRIPT (this is exactly what happens, what is said, and what every face, hand and voice does, second by second, in this order. "
            "Follow every row exactly. Nothing is said, no expression, no gesture and no movement happens that is not written in a row):"]
    if who and not compact:
        rows.append("   WHO IS WHO IN THIS FRAME (look at the clothes and the face to know who is who): " + "; ".join(f"{name(k).upper()} = {ident(scn, k)}" for k in who) + ".")
    if s["dialogue"] and not compact:
        rows.append("   TALKING RULE: only ONE person talks at a time. When a row says someone is talking, ONLY that person's lips move. Everyone else in the frame keeps their mouth completely shut, lips together, until that person stops talking. When nobody is talking, every mouth is shut.")
    last_word = max([b for _, b, _, _ in say] or [-1])
    first_word = min([a for a, _, _, _ in say] or [999])
    spans = [(a, b) for a, b in zip(cuts, cuts[1:]) if b > a]
    talk_rows = [i for i, (a, b) in enumerate(spans) if any(x <= a and y >= b for x, y, _, _ in say)]
    def peak_row(k):                                         # the strongest moment of this person's words
        mine = [i for i in talk_rows if any(x <= spans[i][0] and y >= spans[i][1] and kk == k for x, y, _, kk in say)]
        if not mine: return None
        loud = [i for i in mine if any(x <= spans[i][0] and y >= spans[i][1] and kk == k and re.search(r"[!?]|[A-Z]{3,}", t.split(":", 1)[1]) for x, y, t, kk in say)]
        return (loud or mine)[-1]
    peaks = {k: peak_row(k) for k in who}
    prev_doing = None
    prev_beh = {}
    said = set()
    s["_busy"] = {k: hands_busy_all_shot(scn, s, k) for k in who}
    for i, (a, b) in enumerate(spans):
        words = [txt for x, y, txt, _ in say if x <= a and y >= b]
        spk = [k for x, y, _, k in say if x <= a and y >= b and k]
        doing = [txt for x, y, txt in acts if x <= a and y >= b]
        if compact and int(scn) >= 14:
            doing = [desound(d_) for d_ in doing]
        cell = []
        if compact:
            cells = []
            if doing and doing != prev_doing:
                still = words and all(w_ in said for w_ in words)
                move = re.search(r"\b(walk|push|pick|lift|stand|sit|turn|hug|run|open|clos|kneel|nod|sip|throw|reach|take|give|put|place|step|lean|rise|wave|clap|point|grip|hold|press|pull|roll|drop|slide|answer|wipe|shake)", " ".join(doing).lower())
                cells.append("ACTION: " + ("after the last word, " if still and re.search(r"\b(sips?|drinks?|eats?)\b", " ".join(doing)) else "") + " ".join(doing).rstrip(".") + (", done smoothly" if move else ""))
            elif doing:
                d_ = " ".join(doing).rstrip(".")
                if re.match(r"(He|She|They|His|Her|The|A|An|Both|It|Everyone|Nobody)\b", d_): d_ = d_[0].lower() + d_[1:]
                cells.append("ACTION: still " + d_)
            if words:
                new_words = [w_ for w_ in words if w_ not in said]
                if new_words:
                    cells.append("TALKING: " + " ".join(new_words)); said.update(new_words)
                else:
                    cells.append("TALKING: still finishing the same line (do not repeat it)")
                quiet = [k for k in who if k not in spk]
                if quiet:
                    talker = " and ".join(name(k) for k in spk) if spk else "the voice"
                    cells.append("MOUTH SHUT: " + "; ".join(short_tag(scn, k) for k in quiet) + f" - lips together, not talking, until {talker} stops")
            else:
                cells.append("NO ONE TALKS: every mouth shut")
            for k in who:
                if not s["dialogue"]:
                    ph = "START" if i == 0 else ("PEAK" if s["id"].endswith("r") and i == len(spans) - 1 else ("AFTER" if i == len(spans) - 1 and len(spans) > 2 else "BUILD"))
                elif a < first_word: ph = "START"
                elif a >= last_word: ph = "AFTER"
                elif k in spk: ph = "PEAK" if peaks.get(k) == i else "BUILD"
                else: ph = "PEAK" if any(peaks.get(x) == i for x in spk) else "BUILD"
                nm_ = arc_name(s, k)
                v, body = EMOTION_ARC[nm_][ph]
                if ph != "PEAK" or s.get("_busy", {}).get(k):
                    body = ", ".join(x for x in body.split(", ") if not re.search(r"\bhands?\b|finger|fist|\barm\b|touch|clap", x)) or "the feeling held in the face"
                if True:                                       # the eyes follow the EYES rule and the ACTION, never the face text
                    body = ", ".join(x for x in body.split(", ") if not re.search(r"looking|lowering|\bglanc|darting|over the shoulder", x)) or "the feeling held in the face"
                body = ", ".join(body.split(", ")[:2])
                bc, prev_beh[k] = behaviour_cell(scn, s, k, ph, k in spk, doing, prev_beh.get(k))
                hands = ""
                if bc and not re.search(r"busy|follow the emotion|exactly what the ACTION", bc):
                    hands = bc.split(": ", 1)[1].replace(", done smoothly", "")
                elif bc and "busy" in bc:
                    hands = "hands stay on what they are holding or doing"
                cells.append(f"{name(k)} ({nm_.lower()}) - FACE: {body}" + (f"; VOICE: {v.split(',')[0]}" if k in spk and v else "") + (f"; BODY & HANDS: {hands}" if hands else ""))
            prev_doing = doing
            rows.append(f"{_ts(a)}-{_ts(b)} | " + " | ".join(cells))
            continue
        if words:
            cell.append(" ".join(words))
        if doing:
            cell.append(("ACTION (still going): " if doing == prev_doing else "ACTION: ") + " ".join(doing))
        prev_doing = doing
        if words:
            quiet = [k for k in who if k not in spk]
            if quiet:
                talker = " and ".join(name(k) for k in spk) if spk else "the voice"
                cell.append("MOUTHS SHUT: " + "; ".join(f"{name(k).upper()} ({ident(scn, k)})" for k in quiet)
                            + f" keep{'s' if len(quiet) == 1 else ''} {'his' if len(quiet) == 1 and quiet[0] not in FEM else 'her' if len(quiet) == 1 else 'their'} mouth shut, lips together, listening, until {talker} stops talking")
        else:
            cell.append("SILENCE: nobody speaks, every mouth closed" + (" (the dialogue is over)" if s["dialogue"] and a >= last_word else ""))
        faces, behs = [], []
        for k in who:
            if not s["dialogue"]:
                phase = "START" if i == 0 else ("PEAK" if s["id"].endswith("r") and i == len(spans) - 1 else ("AFTER" if i == len(spans) - 1 and len(spans) > 2 else "BUILD"))
            elif a < first_word:
                phase = "START"
            elif a >= last_word:
                phase = "AFTER"
            elif k in spk:
                phase = "PEAK" if peaks.get(k) == i else "BUILD"
            else:                                            # listening: the reaction peaks at the speaker's strongest words
                phase = "PEAK" if any(peaks.get(x) == i for x in spk) else "BUILD"
            faces.append(arc_cell(s, k, phase, k in spk))
            bc, prev_beh[k] = behaviour_cell(scn, s, k, phase, k in spk, doing, prev_beh.get(k))
            if bc: behs.append(bc)
        if faces:
            cell.append("FACE & VOICE (emotion box): " + "; ".join(faces))
        if behs:
            cell.append("BEHAVIOUR (hands, behaviour box): " + "; ".join(behs))
        rows.append(f"   {_ts(a)}-{_ts(b)} | " + " | ".join(cell))
    if not compact: rows.append("   OUTSIDE THESE ROWS NOTHING HAPPENS: no extra words, no extra gestures, no extra expressions, no extra movements, no extra people, no extra sounds. You must NOT do anything outside these rows.")
    return rows

# CLIP LENGTH (from Scene 12): Grok clips are 6 or 10 seconds. Each prompt is re-timed to the shortest length that lets
# every line be spoken fully at a natural pace (about 2.5 words a second), so no line is ever cut off.
WPS = 2.5
def fit_length(s):
    def _sec(x):
        m, sec = x.split(":"); return int(m) * 60 + int(sec)
    tl = [(_sec(t.split("-")[0]), _sec(t.split("-")[1]), a) for t, a in s["timeline"]]
    dl = [(_sec(t.split("-")[0]), _sec(t.split("-")[1]), o, l) for t, o, l in s["dialogue"]]
    old = max([b for _, b, _ in tl] + [b for _, b, _, _ in dl] + [1])
    for new in (6, 10, 12):
        f = new / old
        ok = all(((b - a) * f) >= len(l.split()) / WPS for a, b, _, l in dl) and \
             (not dl or max(b for _, b, _, _ in dl) * f <= new - 1)
        if ok or new == 12:
            break
    if new == 10:
        f = 1.0 if old <= 10 else 10 / old
    def sc(a, b):
        a2, b2 = round(a * f), round(b * f)
        if b2 <= a2: b2 = a2 + 1
        return f"{_ts(min(a2, new - 1))}-{_ts(min(b2, new))}"
    s2 = dict(s, timeline=[(sc(a, b), x) for a, b, x in tl], dialogue=[(sc(a, b), o, l) for a, b, o, l in dl], dur=new)
    # a line still too long for its window: give it more room, up to one second before the end
    fixed = []
    for t, o, l in s2["dialogue"]:
        a, b = [_sec(x) for x in t.split("-")]
        need = int(len(l.split()) / WPS + 0.999)
        if b - a < need: b = min(new - 1, a + need)
        fixed.append((f"{_ts(a)}-{_ts(b)}", o, l))
    s2["dialogue"] = fixed
    return s2

PERFORM = [
 (r"\b(answers?|picks? up|lifts?|grabs?)\b[^.;]{0,25}\bphone", "Picking up the phone: the hand reaches out, the fingers close around the phone, and it is lifted to the ear in one smooth, continuous movement."),
 (r"\bthrow|tosses|flings", "Throwing: the arm swings back and forward in one smooth motion; the object leaves the hand, flies through the air and lands; the arm finishes the swing."),
 (r"\bpush\w*[^.;]{0,25}wheelchair|wheels? (him|chief)|rolls? (out|down|up)", "Pushing the wheelchair: both hands on the handles, leaning in slightly, walking at a steady pace, the wheels turning smoothly."),
 (r"\b(stands?|rises|gets up)\b", "Standing up: the hands press down, the body leans forward, then rises smoothly to standing, steady on the feet."),
 (r"\b(sits?|sitting) down|\bsits\b", "Sitting down: the knees bend, the body lowers slowly and settles onto the seat."),
 (r"\bwalks?|walking|steps? (in|out|forward)|runs?\b|running", "Walking or running: natural steps, the arms swinging naturally, the body weight moving from foot to foot, the feet touching the ground properly."),
 (r"\bhugs?|hugging|embrace", "Hugging: arms open, a step in, the arms wrap around the other person, a real hold and a gentle squeeze."),
 (r"\bkneel|drops? to (his|her) knees|on (his|her) knees", "Kneeling: one knee goes down, then the other, slowly, the hands helping the balance."),
 (r"hand[^.;]{0,15}(to|over|on|flies to) (her|his) (mouth|head|chest|face)|covers (her|his) (mouth|face)", "Hand to the face or head: the hand rises slowly and rests there, then later comes back down smoothly."),
 (r"\bsips?|drinks?\b", "Drinking: the cup is lifted to the lips, a small sip, the cup is lowered again."),
 (r"\bdoor\b", "Doors: a hand on the handle, the door swings open, the person steps through, the door is closed behind them."),
 (r"\b(hands?|gives?|passes|presses)\b[^.;]{0,30}\b(to|into) (him|her|his|chief|ireti|the)", "Passing an object: it is held out, the other hand takes it, both hands visible; the object never appears or vanishes by itself."),
 (r"\bpicks? up|\blifts? (the|her|his)", "Picking something up: the person bends or reaches, grips it properly with the fingers, and lifts it smoothly."),
 (r"\bwipes?", "Wiping tears: the back of the hand or the fingers move gently across the cheek, then the hand comes down."),
 (r"\bnods?\b", "Nodding: a slow, small, natural nod."),
 (r"\bturns? (his|her) face away|turns away", "Turning away: the head turns slowly to the side and stays turned."),
 (r"\bclaps?", "Clapping: the hands meet and part naturally, in rhythm."),
]

def perform_notes(s):
    txt = " ".join(a for _, a in s["timeline"]).lower()
    out = [note for pat, note in PERFORM if re.search(pat, txt)]
    return out[:4]

def video_short(scn, s):
    """Scenes 12-32: a SHORT Grok prompt with the action first (Grok follows the start of a prompt best)."""
    s = fit_length(s)
    who = s["who"]
    def _sec(x):
        m, sec = x.split(":"); return int(m) * 60 + int(sec)
    dur = s.get("dur", 10)
    start_txt = (f"the image you ALREADY MADE for shot {s['id'].replace('-B', '')}" if s.get("_scn") in ("14", "15")
                 else f"the first picture of shot {s['id'].replace('-B', '')} (from the image file)")
    L = [f"SET GROK TO {dur} SECONDS. START IMAGE: {start_txt}.",
         "DO ONLY THIS, EXACTLY AS WRITTEN, WITH NO MISTAKES. One continuous shot from the start image, no cuts, no fades. Nothing that is not written here may appear: no extra words, faces, gestures, movements, people or sounds."]
    if who:
        L.append("WHO IS WHO (look at the clothes): " + "; ".join(f"{name(k)} = {ident(scn, k)}" for k in who) + ".")
    talkers0 = list(dict.fromkeys(parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on" and parse_owner(o)[1] in C))
    if talkers0:
        L.append("ACCENT (most important): " + " ".join(f"{name(k)} speaks English with {ACCENT.get(k, 'a Nigerian accent')}, exactly like a Nollywood actor from Nigeria; voice: {C[k][2].split(':', 1)[-1].strip().rstrip('.')}." for k in talkers0)
                 + " NOT an American accent, NOT a British accent. Every word sounds Nigerian, and each character's voice is their own, different from everyone else's.")
    prev = s.get("_prev")
    if who and prev and prev.get("timeline") and not s["id"].endswith("-B"):
        L.append(f"CONTINUES FROM THE LAST CLIP: at 0:00 everyone is exactly where the last clip ended ({desound(prev['timeline'][-1][1]).rstrip('.')}), with the same clothes, props, light and feelings. No reset, no fresh pose.")
    if len(who) >= 2 and not s.get("split"):
        L.append("EYES: " + " and ".join(name(k) for k in who) + " look straight into each other's eyes the whole time, while talking AND while listening. Nobody looks ahead, away or into the camera unless a row below says so.")
    elif len(who) == 1 and (s.get("_partner") or s.get("_speaker")):
        other = s.get("_partner") if s.get("_partner") and s.get("_partner") != who[0] else None
        L.append(f"EYES: {name(who[0])} looks straight at {name(other) if other else 'the person they are with'}, just off-camera, the whole time. Never into the camera.")
    if s["dialogue"]:
        L.append("DIALOGUE: every line below is spoken COMPLETELY, word for word, and finishes before the end of the clip. Nothing is cut off and nothing is added.")
    if s.get("ref"):
        L.append("REFERENCES: image 1 is the first frame. " + " ".join(f"Image {i+2} is {name(k)}'s face: keep it exactly." for i, k in enumerate(s["ref"])))
    L.append("SECOND BY SECOND (dialogue, faces, body language and hands, exactly at these times):")
    L += second_by_second(scn, s, _sec, compact=True)
    notes = perform_notes(s)
    L.append("HOW TO PERFORM THE MOVEMENTS (real, smooth, no glitches): every movement has a clear start, middle and finish, at a natural human speed, with real weight; hands have five fingers and hold things properly; nothing appears or vanishes by itself."
             + (" " + " ".join(notes) if notes else ""))
    if s["dialogue"]:
        talk = "TALKING: only one person talks at a time, and only their lips move; everyone else keeps their mouth shut until they finish. Only the words in quotes are spoken, nothing added."
        if any(parse_owner(o)[0] in ("phone", "screen") for _, o, _ in s["dialogue"]):
            talk += " A phone or screen voice sounds thin and compressed, like a real phone line; the person listening in the room keeps their mouth shut."
        L.append(talk)
    if s.get("split") and len(who) >= 2:
        L.append(f"SPLIT SCREEN: LEFT half = {name(who[0])}, RIGHT half = {name(who[1])}, two different places, each holding a phone. Each speaks only in their own half. The halves never swap or merge. {name(who[1])}'s voice sounds like it comes through a phone.")
    if s.get("_block"):
        L.append(f"POSITIONS: {_positions_only(s['_block'])} Nobody swaps sides; nobody looks into the camera.")
    if s.get("_state"):
        L.append(f"KEEP FROM EARLIER CLIPS: {s['_state']}")
    talkers = list(dict.fromkeys(parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on" and parse_owner(o)[1] in C))
    if talkers:
        L.append("VOICES: each character keeps exactly the same Nigerian voice and accent in every clip.")
    cam = s["camera"]
    moving = bool(re.search(r"dolly|track|pan|crane|push|follow|move", cam.lower()))
    if s.get("_cover") == "WIDE": cam = "Locked-off still camera, wide two-shot. The camera does not move."
    elif s.get("_cover") == "CLOSE": cam = "Locked-off still camera, medium close-up on the speaker. The camera does not move."
    elif s.get("_cover") == "OTS": cam = "Locked-off still camera, over-the-shoulder shot. The camera does not move."
    elif s.get("_cover") == "PUSH":
        if arc_name(s, s["_speaker"]) in ("SAD", "CRYING", "ANGRY", "DESPERATE", "TENDER", "SHOCKED", "AFRAID"):
            cam = f"Starts as a still two-shot; slowly moves in to {name(s['_speaker'])}'s face while {she(s['_speaker'])} speaks, then slowly back out to the two-shot after the last word. Smooth and steady."
        else:
            cam = "Locked-off still camera, two-shot. The camera does not move."
    elif not moving:
        cam = cam.rstrip(".") + ". Locked-off: the camera does not move."
    L.append(f"CAMERA: {cam}")
    L.append("SOUND (strict): the ONLY sound in this clip is the spoken words in quotes. Absolutely NO other sound: no music, no ambience, no rain, no wind, no thunder, no footsteps, no doors, no birds, no traffic, no breathing noise, no sound effects. Between the words: total silence."
             if s["dialogue"] else "SOUND (strict): this clip is COMPLETELY SILENT. No voices, no music, no ambience, no rain, no wind, no thunder, no footsteps, no doors, no sound effects at all. Total silence from the first frame to the last.")
    L.append(f"MOOD & LIGHT: {s.get('mood') or MOODS[scn]}")
    L.append("FACE LOCK: every person keeps EXACTLY the face in the start image in every frame: the same face shape, eyes, nose, lips, skin tone, hairline, hair, beard and age. No face morphing, no new or different people, no face changing when they turn, talk or move.")
    L.append("EYE LOCK: real, natural human eyes: both eyes the same size and shape, pupils centred and aligned, both eyes looking in the same direction, the same eye colour in every frame, natural blinking every few seconds. No crossed eyes, no wandering or drifting pupils, no bulging, staring, glassy or glowing eyes, no rolling eyes.")
    L.append("LOOK: photorealistic 35mm feature film, muted natural colour, soft film grain, matte natural skin, no shine. No flicker, no ghosting, no warping. No text on screen.")
    nxt = s.get("_next")
    flow = f" The last moment leads straight into the next clip ({desound(nxt['timeline'][0][1]).rstrip('.')})." if nxt and nxt.get("timeline") and who and not s["id"].endswith("-B") else ""
    L.append(f"END: everyone keeps moving and breathing naturally to the very last moment; no freeze, no still last frame. Exactly {dur} seconds; the last spoken word is finished before the end.{flow} It must look like one continuous film with the clips before and after it.")
    return "\n".join(L)

def video(scn, s):
    if int(scn) >= 12 and not voice_only(scn, s):
        return video_short(scn, s)
    if voice_only(scn, s):
        return video_listen(scn, s)
    who = s["who"]; L = []
    if s.get("ref"):
        refs = " ".join(f"IMAGE {i+2} is the face of {name(k).upper()} ({ident(scn, k)}): {name(k)}'s face MUST be exactly the face in image {i+2} in every frame, the same person, not a lookalike, especially when the camera shows the face." for i, k in enumerate(s["ref"]))
        L.append(f"0. REFERENCE IMAGES: IMAGE 1 is the first frame of the video. {refs}")
    if int(scn) >= 12:
        L.append("ORDER TO GROK (read every line before you start): you are filming ONE shot of a real Nigerian feature film with real actors. Generate ONLY what is written below, exactly as it is written: the exact dialogue and nothing more, every mandatory action, the staging, the eye contact, the accents, the emotions and the sounds. Anything that is not written here must NOT appear: no extra people, no extra words, no music, no on-screen text except the exact words given, no extra objects, no extra actions, no extra camera moves. Do not leave anything out, do not add anything, do not change anything, do not improvise. Do NOT invent any word, face, gesture, movement or sound that is not written in this prompt: the faces come ONLY from the emotion box rows, the hands come ONLY from the behaviour box rows. ZERO MISTAKES: this clip must be perfect. Before you finish, check every row of section 4 second by second: the right person says the right words at the right second, every action happens at its second, faces stay the same people, and nothing else appears.")
    elif int(scn) >= 7:
        L.append("ORDER TO GROK: generate this video ONLY with every item below in it: the exact dialogue and nothing more, every mandatory action clearly shown, everyone in their staging positions, the eye contact and the emotions. Do not leave anything out, do not add anything, do not change anything.")
    L.append(f"1. SCENE: {s['scene']}")
    focus = s.get("focus")
    if not focus:
        on = [parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on"]
        focus = (f"{name(on[0])}'s face, centre frame." if on and on[0] in C else
                 f"{name(who[0])}'s face and body, centre frame." if who else "The place itself, centre frame.")
    if s.get("_cover") == "WIDE":
        focus = f"Both {name(s['_speaker'])} and {name(s['_partner'])} in a wide two-shot; {name(s['_speaker'])} is the one speaking."
    elif s.get("_cover") == "CLOSE":
        focus = f"{name(s['_speaker'])}'s face in a medium close-up while {she(s['_speaker'])} speaks."
    elif s.get("_cover") == "PUSH":
        focus = f"Starts on both {name(s['_speaker'])} and {name(s['_partner'])} in a two-shot; while {name(s['_speaker'])} pours out {pro(s['_speaker'])} feelings, the camera moves in to {name(s['_speaker'])}'s face; when {she(s['_speaker'])} finishes, it moves back out to show both of them."
    elif s.get("_cover") == "OTS":
        focus = f"{name(s['_speaker'])}'s face, seen over {name(s['_partner'])}'s shoulder."
    L.append(f"2. STAR & FOCUS: {focus}")
    prev = s.get("_prev")
    if prev and who:
        pend = prev["timeline"][-1][1] if prev.get("timeline") else ""
        if s["start"].lower().startswith("last frame"):
            L.append(f"2A. CONTINUITY IN: this clip begins on the exact last frame of the previous clip ({pend}) and carries straight on: same positions, same eyelines, same emotion, same things in their hands.")
        else:
            L.append(f"2A. CONTINUITY IN: this is the next angle of the SAME moment, straight after: {pend} At 0:00 everyone is already in that position, with that eyeline and that emotion. No reset, no fresh pose, nobody turns to the camera first.")
    ey = eyeline(scn, s)
    if ey:
        L.append(f"2B. EYE CONTACT: {ey}")
    if who:
        L.append(f"2C. EMOTION: faces and bodies show exactly what this moment means: {s['scene']} Bad news brings worry, shock or grief; anger brings tension; nobody smiles or laughs unless the timestamps say so. Strong, truthful facial expression and body language.")
    if s.get("_block"):
        L.append(f"2D. STAGING (exactly the same as the previous shot unless the timestamps say someone moves): {s['_block']} Sitting people stay sitting, standing people stay standing, and nobody changes side of the frame. The camera stays on the same side of the action, so left stays left and right stays right in every shot.")
    if who and int(scn) >= 6:
        L.append("2E. REACTIONS: every listener reacts with their whole body to what they hear, as real people do. Bad news: shoulders drop, faces fall, eyes fill, breathing catches, hands go to the mouth or chest. Insults: the body stiffens, the jaw tightens, the eyes flash. Good news: the face opens, eyes shine, breath rushes out. Never a neutral face, never a smile at bad news.")
    if int(scn) >= 11 and who:
        L.append(f"2F. ACTING: {acting(scn, s)}")
        L.append(f"2G. SMOOTH HUMAN MOVEMENT: {SMOOTH}")
        L.append(f"2H. HANDS & SMALL DETAILS: {DETAILS}")
    if int(scn) >= 12 and who:
        if s.get("_state"):
            L.append(f"2J. CARRIED-OVER LOOK & PROPS (from the earlier clips; keep exactly, do not undo): {s['_state']} Whatever was changed earlier stays changed: a removed jacket stays off, a stain stays, wet clothes stay wet, objects stay in the same hands or places.")
        L.append("2K. ONE CONTINUOUS FILM: this clip must look like it was filmed in the same take as the clips before and after it: same lens, same colour, same light direction, same time of day, same clothes, hair, sweat, tears and props; any movement already happening keeps going at the same speed. Nobody should be able to tell where one clip ends and the next begins.")
        listeners = [w for w in who if w != s.get("_speaker")]
        if s.get("_speaker") and listeners and not s.get("split"):
            L.append(f"2L. LISTENER REACTION: while {name(s['_speaker'])} speaks, " + " and ".join(name(w) for w in listeners) + (" react" if len(listeners) > 1 else " reacts") + " visibly to the words, mouths closed: the eyes change, the breath catches or slows, the head moves slightly, the hands tighten or relax. By the end of the clip, their reaction to what was said is clear on their face, and they keep moving naturally.")
    if int(scn) >= 12 and who:
        talkers = [parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on" and parse_owner(o)[1] in C]
        talkers = list(dict.fromkeys(talkers))
        if talkers:
            L.append("2M. ACCENT LOCK (each character has their OWN accent, different from everyone else in the film): " + " ".join(f"{accent_lock(k)} Voice: {C[k][2].split(':', 1)[-1].strip()}." for k in talkers)
                     + " Every voice is genuinely Nigerian: never an American, British or neutral accent, never the same accent as another character. Each character keeps exactly this same voice and accent in every clip of the film.")
        L.append("2N. EMOTION LOCK (the feeling must be seen and heard; a real human being, not an AI; section 4 says exactly WHEN each face, hand and voice change happens): " + " ".join(emotion_lock(s, k, k in talkers) for k in who)
                 + " Every word is spoken WITH the feeling, never flat. The feeling shows before the words, during the words and after the words.")
        prev = s.get("_prev")
        if s.get("_speaker") and prev and prev.get("_speaker") and prev["_speaker"] != s["_speaker"] and prev.get("dialogue"):
            L.append(f"2P. REACT FIRST, THEN SPEAK: in the first second, before saying a word, {name(s['_speaker']).upper()} visibly takes in what {name(prev['_speaker'])} just said: the eyes change, a breath in, a small movement of the head. Only then does {she(s['_speaker'])} answer.")
        L.append("2O. BEHAVIOUR BOX: what every person's hands do is written second by second in the BEHAVIOUR rows of section 4. Do ONLY those gestures, at exactly those seconds, smoothly, and always finish them: a hand that goes into a pocket comes back out or stays there calmly, a hand on the chin comes down smoothly. No other gestures.")
    if s.get("split") and len(who) >= 2:
        L.append(f"2I. SPLIT SCREEN PHONE CALL: the frame is split down the middle into two halves, two different places at the same moment. LEFT half = {name(who[0]).upper()} ({ident(scn, who[0])}). RIGHT half = {name(who[1]).upper()} ({ident(scn, who[1])}). Each person stays in their own half, in their own place, holding their phone. Each person speaks ONLY their own line in their own half; while one talks, the other listens with mouth closed. The two halves never swap, merge or move."
              + (f" PHONE SOUND: {name(who[0]).upper()}'s voice is natural and close. {name(who[1]).upper()}'s voice is heard as it comes out of {name(who[0])}'s phone: slightly thin and compressed, like a real phone line, with a faint hiss." if int(scn) >= 12 else ""))
    if s["dialogue"]:
        d = ["3. DIALOGUE (exact words, word for word, nothing added, nothing changed, nothing left out):"]
        voiced, speakers_on, voices_off = set(), set(), set()
        for t, o, line in s["dialogue"]:
            kind, k, look = parse_owner(o)
            if kind == "on":
                if int(scn) >= 6:
                    d.append(f'   {t} - {name(k).upper()} ({ident(scn, k)}) says EXACTLY these words and NOTHING else: "{line}" Then {she(k)} stops talking.' + (delivery(s, k) if int(scn) >= 12 else ""))
                else:
                    d.append(f'   {t} - {name(k).upper()} ({ident(scn, k)}) says: "{line}"')
                if k not in voiced:
                    d.append(f"   {name(k)}'s voice: {C[k][2].split(':',1)[-1].strip()}. These words come ONLY from {name(k)}'s mouth.")
                voiced.add(k); speakers_on.add(k)
            elif kind == "x":
                d.append(f'   {t} - {k.upper()} ({look}) says: "{line}"')
                if k not in voiced:
                    d.append(f"   {k}'s voice: a natural Nigerian voice, clearly different from every main character. These words come ONLY from {k}'s mouth.")
                voiced.add(k); speakers_on.add("x:" + k)
            else:
                label = name(k).upper() if k in C else k.upper()
                where = {"phone": "VOICE FROM THE PHONE", "tv": "VOICE FROM THE TV", "screen": "VOICE FROM THE SCREEN", "pa": "VOICE FROM THE STAGE SPEAKERS",
                         "off": "VOICE FROM OFF-SCREEN", "memory": "REMEMBERED VOICE"}[kind]
                d.append(f'   {t} - {where} ({label}): "{line}"')
                if k not in voiced:
                    vd = C[k][2].split(':', 1)[-1].strip() if k in C else "a clear, professional Nigerian voice"
                    d.append(f"   This voice comes {SRC[kind]}. {label.title()}'s voice: {vd}.")
                    if k in who and kind in ("phone", "screen"):
                        d.append(f"   Only {name(k)}'s face on the screen may move its lips. Nobody in the room talks.")
                voiced.add(k); voices_off.add(k)
        onscreen_people = [w for w in who if w not in speakers_on and not (w in voices_off and any(parse_owner(o)[0] in ('phone','screen') for _, o, _ in s['dialogue']))]
        for w in onscreen_people:
            if voices_off and not speakers_on:
                d.append(f"   {name(w).upper()} ({ident(scn, w)}) must NOT open {pro(w)} mouth at any moment: lips pressed together for all 10 seconds, no talking, no mouthing, no lip movement; {she(w)} only listens.")
            else:
                d.append(f"   {name(w).upper()} ({ident(scn, w)}) does NOT talk: mouth closed the whole time, only reacting.")
        if int(scn) >= 7 and s.get("_block"):
            shown = set(who) | speakers_on | voices_off
            for k in C:
                nm = name(k).split()[-1].lower()
                if k not in shown and re.search(r"\b" + re.escape(nm) + r"\b", s["_block"].lower()):
                    d.append(f"   {name(k).upper()} ({ident(scn, k)}), if anywhere in the frame, does NOT talk: mouth closed the whole time.")
        if speakers_on and voices_off:
            order = []
            for t, o, line in s["dialogue"]:
                kind, k, _ = parse_owner(o)
                who_txt = f"the voice from the {'phone' if kind == 'phone' else 'screen' if kind == 'screen' else 'TV' if kind == 'tv' else 'off-screen'} ({name(k) if k in C else k})" if kind not in ("on", "x") else f"{name(k)} ({ident(scn, k)})"
                order.append(f"{t} {who_txt}")
            d.append("   TURN-TAKING (this is a real conversation with sound, NOT a silent video): " + "; then ".join(order) + ". Only one voice at a time.")
            for k in speakers_on:
                if k in C:
                    d.append(f"   While the phone voice is speaking, {name(k).upper()} keeps {pro(k)} mouth closed and listens; {name(k).upper()} opens {pro(k)} mouth ONLY at {pro(k)} own time above. While {name(k).upper()} speaks, the phone is silent.")
        if speakers_on and not voices_off:
            d.append("   No phone, TV or off-screen voice is heard. Nobody else says these lines.")
        if int(scn) >= 6:
            d.append("   STRICT SCRIPT: these are the ONLY words spoken in this whole clip. Not one extra word before, between or after them: no goodbyes, no thank-yous, no 'take care', no added sentences, no humming or mumbling. Outside the times above, every mouth is closed. Any action in the timestamps after the last line (standing, leaving, paying, turning) happens in complete silence.")
        L += d
    else:
        L.append("3. DIALOGUE: NONE. Nobody speaks. Every mouth stays closed. No voices at all.")
    def _sec(x): 
        m, sec = x.split(":"); return int(m) * 60 + int(sec)
    if int(scn) >= 12:
        L += second_by_second(scn, s, _sec)
    else:
        L.append("4. TIMESTAMPS:")
    last_line = max([_sec(t.split("-")[1]) for t, _, _ in s["dialogue"]] or [-1])
    for t, a in (s["timeline"] if int(scn) < 12 else []):
        silent = int(scn) >= 6 and s["dialogue"] and _sec(t.split("-")[0]) >= last_line
        L.append(f"   {t} - {a}" + (" (in complete silence, no words)" if silent else ""))
    if who:
        if int(scn) >= 12:
            L.append(f"4A. ENDING: the clip ends while this is still happening: {s['timeline'][-1][1]} Everyone keeps moving, breathing and acting naturally right up to the very last moment. Do NOT freeze, do NOT pause, do NOT hold a still pose, do NOT slow down or stop at the end. No still last frame.")
        else:
            L.append(f"4A. CONTINUITY OUT: end on: {s['timeline'][-1][1]} Hold that exact position, eyeline and emotion in the final second, so the next clip continues from it.")
        L.append("4B. DETAILS: finish every physical action fully and naturally. Anyone who leaves a room walks out and closes the door behind them, unless told otherwise. When a phone call ends, the phone is lowered or put down. Objects are set down properly and never vanish. Hands always hold things naturally.")
    if int(scn) >= 7 and who:
        acts = [(t, a) for t, a in s["timeline"] if ACTION_RE.search(a)]
        if acts:
            L.append("4C. MANDATORY ACTIONS: these MUST happen on screen, fully and clearly, at exactly these times. Show each whole movement from start to finish: a thrown or flicked object really flies through the air and lands on the floor, a door really swings and shuts, a hand really passes an object to another hand, a push really moves the other person. Never skip, shorten, hide or only suggest them:")
            for t, a in acts:
                L.append(f"   {t} - {a}")
    cam = s['camera']
    if s.get("_cover") == "WIDE": cam = "Static wide two-shot showing both people, with a very slow, gentle push-in."
    elif s.get("_cover") == "CLOSE": cam = "Static medium close-up on the speaker, with a very slow push-in."
    elif s.get("_cover") == "PUSH":
        S_, P_ = name(s['_speaker']), name(s['_partner'])
        cam = (f"Two-shot to close-up and back: it opens as a two-shot of {S_} and {P_}. As {S_} starts to speak, the camera slowly and smoothly moves in until {S_}'s face fills the frame in a close-up "
               f"for the heart of the line. After {S_}'s last word, the camera slowly and smoothly moves back out to the two-shot, so we see {P_}'s reaction. One continuous, gentle move, like a dolly on rails.")
    elif s.get("_cover") == "OTS": cam = "Static over-the-shoulder shot."
    L.append(f"5. CAMERA: {cam} Smooth and steady, no shake, no sudden zoom.")
    L.append(f"6. MOOD & LIGHTING: {s.get('mood') or MOODS[scn]}")
    L.append(f"7. LOOK / EFFECT: {LOOK}" + (f" {s['extra_look']}" if s.get('extra_look') else ""))
    on_talk = any(parse_owner(o)[0] in ("on", "x") for _, o, _ in s["dialogue"])
    if on_talk:
        L.append(("8. LIP-SYNC & BODY: the speaker's lips move ONLY during the written words and match every word exactly; before and after them the mouth stays closed." if int(scn) >= 6 else "8. LIP-SYNC & BODY: the speaker's lips match every word exactly, with natural breaths and pauses.") + " Powerful, truthful acting: real emotion in the eyes, natural head and hand movements, body language that matches the words. Everyone else reacts with their faces and bodies, mouths closed.")
    else:
        L.append("8. LIP-SYNC & BODY: no lip movement from anyone in the room. Powerful, truthful acting through the eyes, face, breathing and body only.")
    snd = s.get("sound") or build.AMBIENCE.get(scn, "quiet room tone")
    if int(scn) >= 12:
        snd = snd.strip().rstrip(".")
        snd = snd[0].lower() + snd[1:] if snd[:2] != snd[:2].upper() else snd
    fx = action_sounds(s) if int(scn) >= 12 else []
    L.append(f"9. SOUND: {'the dialogue above, clean and clear, over ' if s['dialogue'] else 'no voices, only '}{snd}."
             + (" Real sounds for the actions, exactly in sync with what we see: " + "; ".join(fx) + "." if fx else "") + (" No music, no other sounds." if int(scn) >= 12 else " No music, no extra sounds."))
    L.append(f"10. DURATION: exactly {s.get('dur', 10)} seconds, one continuous shot, no cuts, no transitions. Start from the uploaded image. Highest quality.")
    if int(scn) >= 7:
        call = any(parse_owner(o)[0] in ("phone", "screen", "tv", "pa", "off", "memory") for _, o, _ in s["dialogue"])
        eyes_chk = "eyes are where section 2B says, never the camera" if call else "eyes are on the other person, never the camera"
        voice_chk = ("the voice comes only from where section 3 says and every mouth in the room stays closed while it plays" if call
                     else "each line comes only from the character named for it, and nobody else speaks")
        extra = ("; every accent is the character's own Nigerian accent; every feeling is clearly seen in the face and body and heard in the voice; the clip keeps moving to the very end with no freeze; nothing appears that this prompt does not ask for; every row of the second-by-second script happened exactly at its time. No mistakes" if int(scn) >= 12 else "")
        L.append(f"FINAL CHECK BEFORE GENERATING: the words spoken are exactly the dialogue above and nothing else; {voice_chk}; every mandatory action is clearly visible; nobody changes position, side or posture unless the timestamps say so; {eyes_chk}; faces stay the same people; the light and mood stay exactly as in the image{extra}.")
    return "\n".join(L)

def video_listen(scn, s):
    """A listening clip: Grok makes NO voice at all; the off-screen voice is added in CapCut."""
    who = s["who"]; L = []
    src = {"phone": "a phone call", "screen": "a video call on the screen", "tv": "the TV", "pa": "the stage speakers", "off": "someone off-screen", "memory": "a memory"}
    kind = parse_owner(s["dialogue"][0][1])[0]
    L.append("THIS CLIP IS SILENT. NOBODY TALKS. NO VOICES AT ALL. Only the background sounds below. Do not make anyone speak.")
    L.append(f"1. SCENE: {s['scene']}")
    L.append(f"2. STAR & FOCUS: {s.get('focus') or (name(who[0]) + chr(39) + 's face, listening') if who else 'the place'}")
    for w in who:
        L.append(f"   {name(w).upper()} = {ident(scn, w)}. {name(w).upper()} does NOT talk: lips pressed together for the whole clip, no mouth movement at all.")
    L.append(f"3. WHAT IS HAPPENING: {', '.join(name(w) for w in who) or 'Everyone'} {'is' if len(who) < 2 else 'are'} listening to {src[kind]} in silence. The voice they hear is NOT in this video. Nobody on screen speaks, whispers or mouths words.")
    if s.get("_block"):
        L.append(f"4. STAGING: {s['_block']} Nobody changes position, side or posture.")
    L.append("5. TIMESTAMPS:")
    for t, a in s["timeline"]:
        L.append(f"   {t} - {a} (mouth closed, silent)")
    L.append("6. EYES: eyes on the phone or screen, or looking down in thought. Nobody looks into the camera lens.")
    L.append(f"7. EMOTION: {s['scene']} Show it only through the eyes, the jaw, the breathing and the body.")
    L.append(f"8. CAMERA: {s['camera']} No shake, no zoom.")
    L.append(f"9. MOOD & LIGHTING: {s.get('mood') or MOODS[scn]}")
    L.append("10. LOOK: Photorealistic 35mm feature film, highest resolution, sharp, soft film grain, matte natural skin. Faces stay exactly the same people as in the image.")
    L.append(f"11. SOUND: only {s.get('sound') or build.AMBIENCE.get(scn, 'quiet room tone')}. NO VOICES. No music.")
    end = max(int(t.split("-")[1].split(":")[1]) for t, _ in s["timeline"])
    dur = s.get("dur") or max(5, min(10, end))
    L.append(f"12. DURATION: exactly {dur} seconds, one continuous shot.")
    L.append("FINAL CHECK: nobody on screen talks or moves their lips at any moment; this is a silent listening shot.")
    return "\n".join(L)

def capcut_voice(scn, s):
    FX = {"phone": "Telephone", "screen": "Telephone (lighter)", "tv": "Radio or Telephone", "pa": "Megaphone, or Hall reverb", "off": "no effect; lower the volume a little", "memory": "Echo"}
    out = []
    for t, o, line in s["dialogue"]:
        kind, k, _ = parse_owner(o)
        who = name(k).upper() if k in C else k.upper()
        out.append(f"VOICE TO ADD IN CAPCUT at {t}: {who}: \"{line}\"")
        if k in C:
            out.append(f"  Step 1 - make the voice in Grok: upload {who}'s approved image and paste: \"Static close-up. {VIS[k][0].upper() + VIS[k][1:]} speaks, facing slightly off-camera: '{line}' Voice: {C[k][2].split(':', 1)[-1].strip()}. Only these words. Sound: clear voice only, no music. 10 seconds.\" Keep only the audio.")
        else:
            out.append("  Step 1 - make the voice with CapCut text-to-speech (a clear Nigerian news voice) or record it.")
        out.append(f"  Step 2 - in CapCut: Extract audio, place it under this clip at {t}, then Audio > Voice effects > {FX[kind]}.")
    return "\n".join(out)

FRAMING_RE = re.compile(r"^(?:same\s+)?(?:(?:medium|wide|close|low|extreme|low-angle|high|cold)[ -])*(?:close-up|close shot|shot|two-shot|over-the-shoulder shot|view)(?:\s+(?:of|at|from|on|over))?[:,]?\s*", re.I)
LENS_RE = re.compile(r",?\s*face turned three-quarters toward the camera, [^,]*, never looking into the lens", re.I)

def flow_look(k, scn):
    """Neutral, Flow-friendly description of a character (no ages, no body or skin rules)."""
    base = {"ireti": "an adult woman with long black box braids tied back in a low ponytail and small silver stud earrings",
            "chief": "an elderly man with short snow-white hair and a full white beard",
            "femi": "an adult man with a short low-cut fade, a neat short black beard and rimless gold glasses",
            "gabriel": "an adult man with short curly hair, a full beard and clear aviator glasses",
            "funmi": "a middle-aged woman with a wine-coloured head wrap",
            "dayo": "a slim young man with a low haircut",
            "ronke": "a middle-aged woman with a tight black head wrap and neat make-up",
            "audu": "an older man with a grey-white beard and a white embroidered cap",
            "hassan": "a middle-aged doctor with short greying hair and a salt-and-pepper beard",
            "lekan": "a heavy-set older man with gold-rimmed glasses and a thin moustache",
            "grace": "an adult woman with her hair in cornrows pulled into a low bun",
            "okoro": "a big older doctor with greying curly hair and a full grey beard",
            "jide": "a short, heavy man with a short beard",
            "chioma": "an adult woman with curly hair pulled up, gold sunglasses on her head and big gold hoop earrings",
            "segun": "a middle-aged man with short hair and a full beard with some grey",
            "kunle": "a big man with a clean bald head, dark rectangular glasses and a neat goatee",
            "lola": "a middle-aged woman with big, voluminous dark wavy hair and gold drop earrings",
            "ajala": "an elderly man with a white beard, round dark sunglasses and a cream fedora"}[k]
    wear = SCENES[scn]["wear"].get(k, "")
    return f"{name(k).upper()}: {base}" + (f", wearing {wear}" if wear else "")

def image_flow(scn, s):
    """Image prompt written for Google Flow: calm, neutral wording, one clear framing."""
    sc = SCENES[scn]; who = s["who"]
    detail = LENS_RE.sub("", s["frame"])
    detail = re.sub(r",?\s*facing the camera(?: at three-quarters)?", "", detail)
    if s.get("_cover"):
        S, P, cov = s["_speaker"], s["_partner"], s["_cover"]
        framing = {"WIDE": f"A wide two-shot showing both {name(S)} and {name(P)} in their places, both faces clearly visible in three-quarter view, looking at each other; {name(S)} is speaking.",
                   "CLOSE": f"A medium close-up of {name(S)} speaking, face clearly visible in three-quarter view, looking at {name(P)} just out of frame.",
                   "OTS": f"An over-the-shoulder shot: over {name(P)}'s shoulder onto {name(S)}'s face; the back of {name(P)}'s head soft in the foreground; {name(S)} in sharp focus, looking at {name(P)}."}[cov]
        detail = FRAMING_RE.sub("", detail)
        frame = f"{framing} Details of the moment: {detail}"
    else:
        frame = detail
    L = ["A photorealistic still frame from a Nigerian drama film, wide 16:9, shot on a 35mm cinema lens with shallow depth of field."]
    if who:
        L.append("Use my uploaded character images for the people in this shot and keep their faces, hairstyles and builds the same as in those images." + (" The framed photo uses my uploaded photo of the father." if s.get("photo") else ""))
    L.append(f"SCENE: {sc['set']}")
    L.append(f"FRAMING: {frame}")
    if s.get("_block"):
        L.append(f"POSITIONS (keep these exactly): {s['_block']}")
    prev = s.get("_prev")
    if prev and who and prev.get("timeline"):
        L.append(f"CONTINUITY: this frame comes straight after: {prev['timeline'][-1][1]} Same positions, clothes, props and light as that moment.")
    if who:
        L.append("PEOPLE: " + " | ".join(flow_look(k, scn) for k in who) + ".")
        L.append("Nobody looks into the camera; people look at each other or at what they are doing.")
    L.append("LOOK: natural light from real sources only, a soft, slightly muted film colour grade, gentle film grain, natural skin texture with no glossy or airbrushed look, realistic hands and posture. All people shown are adults. No text, logos or watermarks anywhere.")
    out = "\n".join(L)
    for a, b in FLOW_SOFTEN:
        out = re.sub(a, b, out, flags=re.I)
    return out

FLOW_SOFTEN = [
    (r"burnt at the edges", "frayed and darkened at the edges"), (r"\bburnt\b", "scorched"), (r"\bburn scar\b", "healed scar"),
    (r"there is fire in them", "there is new determination in them"), (r"opening with fire", "opening with new determination"), (r"fire in (his|her) eyes", r"determination in \1 eyes"), (r"cold fire", "cold determination"),
    (r"with flames rising from its far side", "with a soft orange glow behind it"), (r"flames flicker behind them", "a soft orange glow behind them"),
    (r"\s*No blood, no injuries (shown|visible)\.?", ""), (r",?\s*no injuries visible", ""),
    (r"Aunty Ronke in handcuffs", "Aunty Ronke escorted by two police officers"), (r"Ronke in handcuffs", "Ronke escorted by two police officers"), (r"in handcuffs", "escorted by police"),
    (r"\bslapping\b", "brushing"), (r"\bslaps\b", "brushes"), (r"\bpoisonous\b", "cold"),
]

def policy_safe(scn, txt):
    """From Scene 11: same picture and look, but wording that suits ChatGPT and Google Flow policies."""
    if int(scn) < 11:
        return txt
    txt = re.sub(r"\s*\((\d{2})\)", "", txt)                                   # no ages
    txt = txt.replace("Never slimmer, lighter, younger or more glamorous. ", "")
    txt = txt.replace("DIRECTOR'S LOCK — FOLLOW EVERY RULE, NO EXCEPTIONS.", "Please follow these rules:")
    txt = txt.replace("NO gloss, NO shine, NO glow, NO HDR, NO airbrushing, NO plastic skin, NO bloom.", "Natural matte skin, no glossy or airbrushed look.")
    for a, b in FLOW_SOFTEN:
        txt = re.sub(a, b, txt, flags=re.I)
    return txt

def image(scn, s):
    sc = SCENES[scn]; who = s["who"]
    names = ", ".join([C[k][0] for k in who] + ([s["photo"]] if s.get("photo") else []))
    head = (f"CHARACTERS IN THIS IMAGE: {names}. I have uploaded their approved images and character sheets; they must be the same people with the same faces and body builds, not lookalikes."
            if names else "CHARACTERS IN THIS IMAGE: none (scenery only, no main characters in focus).")
    look = " ".join(f"{C[k][0]}: {C[k][1]}; wearing {sc['wear'].get(k, 'the outfit in the reference')}." for k in who)
    speak = [parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on"]
    speak = list(dict.fromkeys(speak))
    face = (" The face of " + " and ".join(name(k) for k in speak) + " is clearly visible in three-quarter view with the mouth in view." if speak else "")
    ey = eyeline(scn, s)
    frame = s["frame"]
    if s.get("_cover"):
        frame = cover_frame(s) + f" MOMENT DETAILS (use these details, but the framing above decides the camera): {FRAMING_RE.sub('', frame) if int(scn) >= 12 else frame}"
    P = s.get("_partner")
    look_at = f"eyes on {name(P)}" if P else "eyes on the other person or the action"
    frame = re.sub(r"facing the camera(?: at three-quarters)?", f"face turned three-quarters toward the camera, {look_at}, never looking into the lens", frame)
    prev = s.get("_prev")
    cont = (f"\nCONTINUITY: this frame comes straight after: {prev['timeline'][-1][1]} Same positions, same eyelines, same props in their hands, same wardrobe and light." if prev and who and prev.get("timeline") else "")
    eyes = f"\nEYES: {ey}" if ey else ""
    if s.get("_block"):
        eyes += f"\nSTAGING (keep exactly; this wins over anything above if different): {s['_block']} The camera is on the same side of the action as the other shots of this scene, so everyone stays on the same side of the frame."
    if s.get("_state"):
        eyes += f"\nCARRIED-OVER LOOK & PROPS (keep exactly from the earlier shots): {s['_state']}"
    if int(scn) >= 12 and who:
        fx = []
        for k in who:
            found, feel = emotions_of(s, k)
            ch = s.get("_change")
            if ch and ch["who"] == k:
                fx.append(f"{name(k)} at the very start of the moment, BEFORE {she(k)} changes (the change comes later, in image 2): " + EMOTION_ARC[arc_name(s, k)]["START"][1])
            elif found:
                fx.append(f"{name(k)} ({feel or found[0][0].lower()}): {found[0][3]}")
            if s.get("_red_eyes") == k:
                fx.append(f"{name(k)}'s eyes are still red and wet, with tear tracks on the cheeks, from crying a moment ago")
        if fx:
            eyes += "\nFACES (real human expression in this exact frame): " + "; ".join(fx) + "."
    if int(scn) >= 12 and who and s.get("timeline"):
        s["_busy"] = {k: hands_busy_all_shot(scn, s, k) for k in who}
        first = [a for t, a in s["timeline"] if t.split("-")[0].strip() in ("0:00",)]
        phase0 = "START" if not s["dialogue"] or min(int(t.split("-")[0].split(":")[1]) for t, _, _ in s["dialogue"]) > 0 else "BUILD"
        hands = []
        for k in who:
            bc, _ = behaviour_cell(scn, s, k, phase0, False, first, None)
            if bc and "busy" not in bc and "ACTION" not in bc and "emotion" not in bc:
                hands.append(bc.replace(", done smoothly", "").replace(f"{name(k).upper()}: ", f"{name(k)}: "))
        if hands:
            eyes += "\nHANDS IN THIS FIRST FRAME: " + "; ".join(hands) + "."
    if int(scn) >= 12 and not who:
        eyes += "\nSCENERY SHOT: an establishing view of the place, full of real life and detail, cinematic and atmospheric; any people are small, unnamed background figures with no faces in focus."
    if s.get("split"):
        frame = ("SPLIT SCREEN for a phone call: the 16:9 frame is divided down the middle by a thin, clean vertical line into two halves, two different places at the same moment, each half lit by its own real light. " + frame)
    return (f"{head}\nCreate one image, highest resolution, sharp and clear.\nFRAME: {frame}{face}{cont}{eyes}\nSETTING (identical in every shot of this scene): {sc['set']}"
            + (f"\nCHARACTERS: {look}" if look else "") + f"\n{build.IMAGE_LOCK}")

def parse_dsl(text):
    out, scn, cur = {}, None, None
    for raw in text.splitlines():
        l = raw.strip()
        if not l: continue
        if l.startswith("## "):
            scn = l[3:].split("|")[0].strip(); out[scn] = {"mood": "", "shots": []}; cur = None
        elif l.startswith("MOOD:") and cur is None:
            out[scn]["mood"] = l[5:].strip()
        elif l.startswith("# "):
            parts = [p.strip() for p in l[2:].split("|")]
            cur = {"id": parts[0], "title": parts[1], "who": [], "start": "New image", "dialogue": [], "timeline": [], "camera": "Static.", "scene": "", "frame": ""}
            for p in parts[2:]:
                if p.startswith("who:"): cur["who"] = [w.strip() for w in p[4:].split(",") if w.strip()]
                elif p.startswith("start:"): cur["start"] = p[6:].strip()
                elif p.startswith("photo:"): cur["photo"] = p[6:].strip()
                elif p.strip() == "split": cur["split"] = True
            out[scn]["shots"].append(cur)
        elif cur is not None and l.startswith("start:"):
            cur["start"] = l[6:].strip()
        elif cur is not None:
            key, val = l[:2], l[2:].strip()
            if key == "F:": cur["frame"] = val
            elif key == "S:": cur["scene"] = val
            elif key == "X:": cur["focus"] = val
            elif key == "C:": cur["camera"] = val
            elif key == "M:": cur["mood"] = val
            elif key == "N:": cur["sound"] = val
            elif key == "B:": cur["block"] = val
            elif key == "P:": cur["props"] = val
            elif key == "D:":
                t, o, line = [x.strip() for x in val.split("|", 2)]; cur["dialogue"].append((t, o, line.strip('"')))
            elif key == "T:":
                t, a = [x.strip() for x in val.split("|", 1)]; cur["timeline"].append((t, a))
    return out

MOODS = dict(S12.MOOD)
ALL = {"1": S12.S["1"], "2": S12.S["2"]}
for f in sorted((HERE / "directed").glob("*.txt")):
    for scn, v in parse_dsl(f.read_text()).items():
        MOODS[scn] = v["mood"]; ALL[scn] = v["shots"]

# Entrances and exits (scene 12+): each "@after X" block is a full shot inserted straight after shot X.
for _chunk in re.split(r"(?m)^@(?=after |before )", (HERE / "entrances.txt").read_text())[1:]:
    _head, _body = _chunk.split("\n", 1)
    _mode, _anchor = _head.split(None, 1)
    _anchor = _anchor.strip(); _scn = _anchor.split(".")[0]
    _new = parse_dsl(f"## {_scn}\n" + _body)[_scn]["shots"][0]
    if _new["who"] and not _new.get("focus"):
        _new["block"] = ("ENTRANCE / EXIT SHOT: the character is seen walking in or walking out completely, smoothly, at a normal human pace, exactly as the timestamps say. "
                         + _new.get("block", ""))
    _ids = [x["id"] for x in ALL[_scn]]
    assert _anchor in _ids, ("entrance anchor not found", _anchor)
    ALL[_scn].insert(_ids.index(_anchor) + (1 if _mode == "after" else 0), _new)

def check(scn, s):
    keys = set(C)
    for w in s["who"]:
        assert w in keys, (s["id"], w)
    for _, o, _ in s["dialogue"]:
        kind, k, _ = parse_owner(o)
        if kind == "on": assert k in s["who"], (s["id"], "speaker not in who", k)
        if kind not in ("x",): assert k in keys or kind in ("tv",), (s["id"], k)
    assert s["frame"] and s["scene"] and s["timeline"], (s["id"], "missing field")

# Scenes 12-14: images were already generated, so their image prompts stay exactly as they were (frozen_images/).
# Only the video prompts of 12-14 get the newer corrections. From scene 15 on, both are updated.
FROZEN = {}
for _n in ():                                   # unlocked again: from Scene 12 the images change too
    _txt = (HERE / "frozen_images" / f"Scene_{_n}.txt").read_text()
    FROZEN[_n] = dict(re.findall(r"\nSHOT (\S+) \|.*?\[IMAGE PROMPT[^\]]*\]\n(.*?)\n\n\[VIDEO PROMPT", _txt, re.S))

# CHANGE OF REACTION (from Scene 12): when a face changes during a clip (calm -> crying with red eyes, quiet -> roaring with
# neck veins, still -> shocked), the shot gets a second image of the changed face and a short part-B clip from that second.
CHANGE_KINDS = [
 ("CRYING", r"\btears?\b|\bcr(y|ies|ying)\b|\bsob|eyes? (fill|well|wet|red|glisten|shin)|wet-eyed|eyes filling|voice (crack|break)|breaks down",
  "eyes now red and wet, tears running down the cheeks, the lips trembling, the chin quivering, the face starting to crumple"),
 ("ANGRY", r"\broar|explod|\bveins\b|\bslams?\b|snaps at|furious|shouts? (angrily|in anger|at (him|her))",
  "the face now hard with anger: the veins on the neck and temples standing out, nostrils flared, jaw clenched, eyes blazing, brows pulled down, the mouth open mid-shout"),
 ("SHOCKED", r"\bgasp|\bfreez|eyes widen|goes? pale|goes? white|face falls|jaw drops|hand (flies|flying|goes) to (her|his) mouth",
  "the face now frozen in shock: eyes wide open, the mouth slightly open, the colour gone from the face, a hand at the mouth or chest"),
 ("HAPPY", r"\blaugh|smile (breaks|spreads|returns)|breaks into a smile|beams|grins|overjoyed",
  "the face now open with joy: a full smile that reaches the eyes, eyes crinkling and shining, cheeks lifted"),
]

def _secs(x):
    m, sec = x.split(":"); return int(m) * 60 + int(sec)

def find_change(scn, s):
    if int(scn) < 12 or not s["who"] or s.get("split") or voice_only(scn, s) or s["id"].endswith("r") or s.get("dur", 10) <= 5:
        return None
    start_txt = (s["frame"] + " " + (s["timeline"][0][1] if s["timeline"] else "")).lower()
    def short(k):
        return name(k).split()[-1].lower() if k in ("ronke", "audu", "hassan", "okoro", "jide", "lekan", "grace") else name(k).split()[0].lower()
    for t, a in s["timeline"]:
        st = _secs(t.split("-")[0])
        if st < 2: continue
        for clause in re.split(r"[;:]", a):
            cl = clause.lower()
            for kind, pat, face in CHANGE_KINDS:
                m = re.search(pat, cl)
                if not m or re.search(pat, start_txt): continue
                if re.search(r"\b(behind (her|him)|the crowd|the twins|the table|the family|the board|a young cook|people)\b", cl[:m.start()]): continue
                before = cl[:m.start()]
                named = [(before.rfind(short(k)), k) for k in s["who"] if re.search(r"\b" + re.escape(short(k)) + r"\b", before)]
                if named:
                    k = max(named)[1]
                else:
                    pr = re.findall(r"\b(he|his|him|she|her)\b", before)
                    if not pr: continue
                    fem = pr[-1] in ("she", "her")
                    cand = [x for x in s["who"] if (x in FEM) == fem]
                    if len(cand) != 1: continue
                    k = cand[0]
                if kind == "CRYING" and re.search(r"laugh|smil|joy", cl):
                    face = "eyes red and wet with happy tears, tears shining on the cheeks, a smile breaking through the tears"
                elif kind == "CRYING" and not re.search(r"\bcr(y|ies|ying)\b|\bsob|tears? (run|roll|fall|stream)|through (her|his) tears|collapses", cl):
                    face = "the eyes turning red and glistening, tears gathering on the lower lids but not yet falling, the lips pressed together, the chin starting to tremble"
                cp = st
                for dt, _, _ in s["dialogue"]:                 # never cut inside a spoken line
                    a0, b0 = [_secs(x) for x in dt.split("-")]
                    if a0 < cp < b0: cp = a0
                end = max([_secs(x.split("-")[1]) for x, _ in s["timeline"]] + [10])
                if cp < 2 or end - cp < 3: return None
                return {"at": cp, "who": k, "kind": kind, "face": face, "action": a, "end": end}
    return None

def change_image(scn, s, ch):
    k = ch["who"]
    return (f"(Make this straight after the image for shot {s['id']}, in the same ChatGPT chat.)\n"
            f"Edit the image you just made for shot {s['id']}. Keep EVERYTHING exactly the same: the same people with the same faces, the same place, the same positions, "
            f"the same clothes, props, light, colour and camera angle. Change ONLY {name(k).upper()}'s face and body to show this moment ({_ts(ch['at'])} in the clip: {ch['action']}): "
            f"{ch['face']}. {name(k)} still looks at the same person or thing as before, never into the lens. Nothing else in the image changes. "
            "Photorealistic film still, natural matte skin, muted cinematic grade, same as the first image.")

def change_video(scn, s, ch):
    """Part B: the same shot from the change second to the end, re-timed to start at 0:00, starting from the changed image."""
    cp = ch["at"]
    def shift(t):
        a, b = [_secs(x) for x in t.split("-")]
        a, b = max(a, cp) - cp, b - cp
        return f"{_ts(a)}-{_ts(b)}" if b > a else None
    tl = [(shift(t), a) for t, a in s["timeline"] if _secs(t.split("-")[1]) > cp]
    dl = [(shift(t), o, l) for t, o, l in s["dialogue"] if _secs(t.split("-")[0]) >= cp]
    b = dict(s, id=s["id"] + "-B", timeline=[x for x in tl if x[0]], dialogue=[x for x in dl if x[0]], dur=ch["end"] - cp,
             scene=s["scene"] + f" (PART B: from the moment {name(ch['who'])}'s face changes; the change has ALREADY happened in the first frame and continues.)")
    b.pop("_change", None)
    b["_prev"] = {"timeline": [("", f"part A of this same shot {s['id']}, at the exact second {name(ch['who'])}'s face changes ({ch['action']})")], "dialogue": [], "_speaker": None}
    return video(scn, b)

# GOOGLE FLOW image prompts (Scenes 15-24): short, calm, neutral wording that Flow accepts.
FLOW_FACE = {
 "ANGRY": "stern and angry, jaw tight, eyes hard", "COLD": "cold and distant, a very still face, eyes narrowed",
 "SAD": "sad, eyes glistening, brows drawn together", "CRYING": "crying softly, tears on the cheeks, eyes red",
 "SHOCKED": "shocked, eyes wide, lips slightly parted", "AFRAID": "worried and uneasy, brows drawn together, lips pressed tight",
 "DESPERATE": "pleading, eyes searching the other person's face", "HAPPY": "smiling warmly, eyes bright",
 "TENDER": "gentle and warm, soft eyes", "DETERMINED": "calm and determined, steady eyes, chin lifted",
 "CURIOUS": "curious, head slightly tilted", "CALM": "calm and natural",
}
FLOW_WORDS = [(r"\bnightmare\b", "bad dream"), (r"\bterrified\b", "frightened"), (r"\bterror\b", "fear"), (r"\b\d+-year-old\s*", ""),
              (r"\bhospital gown\b", "light hospital gown"), (r"\bwhite vest\b", "white sleeveless sports top"),
              (r",?\s*the veins on the neck and temples standing out", ""), (r"\bveins?\b[^,;.]*", "")]

def _flow_clean(t):
    t = LENS_RE.sub("", t)
    t = re.sub(r",?\s*facing the camera(?: at three-quarters)?", "", t)
    t = re.sub(r"face turned three-quarters toward the camera, [^,]*, never looking into the lens", "face in three-quarter view", t)
    for a, b in FLOW_SOFTEN + FLOW_WORDS:
        t = re.sub(a, b, t, flags=re.I)
    return re.sub(r"\s{2,}", " ", t).strip()

def _flow_face(s, k):
    if (s.get("_oid", s["id"]), k) in FACES:
        return FACES[(s.get("_oid", s["id"]), k)]
    mine = " ".join(cl for cl in re.split(r"[;:.]", s["frame"].lower()) if re.search(r"\b" + re.escape(_short(k)) + r"\b", cl))
    if re.search(r"\b(asleep|sleeping)\b", mine):
        return "asleep, eyes closed, a troubled frown" + (", restless" if re.search(r"twist|toss|dream", mine) else "")
    for word, face in (("grave", "grave and serious, steady eyes"), ("uneasy", "uneasy, brows drawn together"), ("gentle", "gentle and warm, soft eyes"),
                       ("cold", "cold and distant, a very still face"), ("stunned", "stunned, eyes wide"), ("smiling", "smiling"), ("laughing", "laughing"),
                       ("crying", "crying softly, tears on the cheeks"), ("worried", "worried, brows drawn together"), ("rushing", "worried, brows drawn together"), ("grave", "grave and serious"), ("furious", "stern and angry, jaw tight")):
        if re.search(r"\b" + word + r"\b", mine):
            return face
    found, feel = emotions_of(s, k)
    acts = " ".join(a for _, a in s["timeline"]).lower()
    if re.search(r"half[- ]smil", acts) and k == s.get("_speaker"):
        return "a small half-smile, " + (FLOW_FACE[found[0][0]].split(",")[0] if found and found[0][0] not in ("HAPPY",) else "a little surprised")
    if s.get("_change") and s["_change"]["who"] == k:
        return "at the start of the moment, the feeling just beginning: " + FLOW_FACE.get(arc_name(s, k), "calm and natural").split(",")[0]
    return FLOW_FACE.get(found[0][0], "calm and natural") if found else "calm and natural"

def _flow_state(s, k):
    st = s.get("_state") or ""
    out = []
    for cl in re.split(r"[;]", st):
        if re.search(r"\b" + re.escape(_short(k)) + r"\b", cl.lower()):
            out.append(cl.strip().rstrip("."))
    return "; ".join(out)

def image_flow2(scn, s):
    sc = SCENES[scn]; who = list(s["who"])
    # people named in the staging with a place in the frame are in the picture too (softer focus)
    extra = []
    if s.get("_block") and s.get("_cover") in ("WIDE", "PUSH"):
        for k in C:
            if k not in who and re.search(r"\b" + re.escape(_short(k)) + r"\b[^.;]{0,60}\b(LEFT|RIGHT|CENTRE|beside|behind)\b", s["_block"]):
                extra.append(k)
    people = who + extra
    L = ["A photorealistic still frame from a Nigerian drama film, wide 16:9, shot on a 35mm cinema lens with shallow depth of field."]
    if people:
        L.append(f"Use my uploaded character images for the {'person' if len(people) == 1 else 'people'} in this shot ({', '.join(name(k) for k in people)}) and keep their faces, hairstyles and builds the same as in those images."
                 + (" The framed photo uses my uploaded photo of the father." if s.get("photo") else ""))
    L.append(f"SETTING: {_flow_clean(sc['set'])}")
    if s.get("split"):
        L.append("FORMAT: a split-screen image for a phone call: the frame is divided down the middle by a thin clean vertical line into two halves, two different places at the same moment, each with its own natural light.")
    if s.get("_cover"):
        S, P, cov = s["_speaker"], s["_partner"], s["_cover"]
        framing = {"WIDE": f"A wide two-shot showing {name(S)} and {name(P)} in their places, both faces clearly visible in three-quarter view, looking at each other; {name(S)} is speaking.",
                   "PUSH": f"A two-shot of {name(S)} and {name(P)}, both faces clearly visible in three-quarter view, looking at each other; {name(S)} is about to speak.",
                   "CLOSE": f"A medium close-up of {name(S)} speaking, face clearly visible in three-quarter view, looking at {name(P)} just out of frame.",
                   "OTS": f"An over-the-shoulder shot: the back of {name(P)}'s head and shoulder soft in the foreground; {name(S)} in sharp focus facing {name(P)}, face in three-quarter view."}[cov]
        L.append(f"FRAMING: {framing} Moment: {_flow_clean(FRAMING_RE.sub('', s['frame']))}")
    else:
        L.append(f"FRAMING: {_flow_clean(s['frame'])}")
    if s.get("_block"):
        blk = re.sub(r"^ENTRANCE / EXIT SHOT:[^.]*\.\s*", "", s["_block"])
        blk = re.split(r"(?<=\.)\s+(?=[A-Z][a-z]+ [a-z]+(?: and| but|,|;|$))", blk)[0] if re.search(r"\.\s+[A-Z][a-z]+ [a-z]+[^.]*;", blk) else blk
        L.append(f"POSITIONS: {_flow_clean(blk)}")
    if people:
        rows = []
        for k in people:
            d = re.sub(r"\s*\(voice only\)", "", flow_look(k, scn).split(": ", 1)[1])
            st = _flow_state(s, k)
            dw = set(re.findall(r"[a-z]+", d.lower()))
            st = "; ".join(c for c in st.split("; ") if c and len(set(re.findall(r"[a-z]{4,}", c.lower())) - dw) > 2 and not re.search(r"\bwears?\b", c.lower()))
            st = st[:1].upper() + st[1:]
            face = _flow_face(s, k)
            if s.get("_red_eyes") == k:
                face += ", eyes still red and wet from crying a moment ago"
            role = " (in the background, softer focus)" if k in extra else ""
            rows.append(f"- {name(k).upper()}{role}: {d}." + (f" {_flow_clean(st)}." if st else "") + f" Expression: {face}.")
        L.append("PEOPLE:\n" + "\n".join(rows))
        L.append("Nobody looks into the camera; people look at each other or at what they are doing.")
    else:
        L.append("A scenery shot of the place itself, full of real detail and atmosphere; any people are small background figures.")
    L.append("LOOK: natural light from real sources only, a soft, slightly muted film colour grade, gentle film grain, natural skin texture with no glossy or airbrushed look, realistic hands and posture. All people shown are adults. No text, logos or watermarks anywhere"
             + (" except the exact words written in this prompt." if re.search(r'"[^"]+"', s["frame"]) else "."))
    out = "\n".join(L)
    for a, b in FLOW_SOFTEN + FLOW_WORDS:
        out = re.sub(a, b, out, flags=re.I)
    return out

def change_image_flow(scn, s, ch):
    k = ch["who"]
    face = {"CRYING": "eyes now red and glistening with tears", "ANGRY": "now stern and angry, jaw tight", "SHOCKED": "now shocked, eyes wide, lips parted",
            "HAPPY": "now smiling warmly"}[ch["kind"]]
    if "happy tears" in ch["face"]: face = "eyes red and wet with happy tears, smiling through them"
    elif "not yet falling" in ch["face"]: face = "eyes turning red and glistening, tears gathering but not falling"
    return (f"The same image as shot {s['id']}, with everything exactly the same (the same people, place, positions, clothes, light and camera angle), "
            f"except {name(k)}'s expression: {face}. {name(k)} still looks at the same person or thing as before. Photorealistic film still, soft muted film colour, natural skin texture.")

# CHATGPT MASTER-IMAGE METHOD (Scenes 12-32): the first shot at each place is the MASTER (full prompt);
# every later shot at the same place is an EDIT of that master, so the set, light and layout never change.
def loc_key(s):
    if not s["who"] or re.search(r"phone screen|screen:|extreme close-up of .*phone|is calling|caller name|close-up of .{0,20}phone (in|on)", (s["title"] + " " + s["frame"]).lower()):
        return None                                         # scenery and phone-screen inserts stand alone
    if s.get("split"):
        return "split:" + ",".join(sorted(s["who"]))
    blk = re.sub(r"^ENTRANCE / EXIT SHOT:[^.]*\.\s*", "", s.get("_block") or "")
    if s["id"].endswith("x") or not blk:
        return None                                         # walking in / out: its own picture
    low = blk.lower()
    if low.startswith("cut to") or low.startswith("only "):
        return "alone:" + ",".join(sorted(s["who"]))       # a cut-away to someone in their own place
    m = re.match(r"\s*([^:;.]{3,45}):", blk)
    if not m:
        return "INHERIT"                                    # same place, the staging just moved on
    key = m.group(1).strip().lower()
    key = re.sub(r"^(back in |the )", "", key); key = re.sub(r"\s+again$", "", key)
    return key

def _positions_only(blk):
    blk = re.sub(r"^ENTRANCE / EXIT SHOT:[^.]*\.\s*", "", blk or "")
    sents = re.split(r"(?<=\.)\s+", blk.strip())
    sents = [x for x in sents if re.search(r"LEFT|RIGHT|CENTRE|stand|sit|kneel|behind|beside|door|bench|wheelchair|desk|bed|walk|table|stair|window|frame|bars|car|half", x) or len(x.split()) > 8]
    keep = [x for x in sents if not (";" in x and not re.search(r"LEFT|RIGHT|CENTRE|stand|sit|kneel|behind|beside|door|bench|wheelchair|desk|bed", x)) and not re.fullmatch(r"[A-Z][^.;]*\b(tense|warm|happy|sad|scared|hurt|steady|joy|breathless)\b[^.;]*\.", x)]
    return " ".join(keep)

def _setting_for(scn, s):
    st = SCENES[scn]["set"]
    key = (s.get("_block") or "").split(":")[0].lower()
    words = [w for w in re.findall(r"[a-z']{4,}", key) if w not in ("chief's", "night", "evening", "morning")]
    sents = re.split(r"(?<=\.)\s+", st)
    pick = [x for x in sents[1:] if any(w in x.lower() for w in words)]
    return (sents[0] + " " + " ".join(pick)).strip() if pick else st

def chatgpt_master(scn, s):
    txt = image_flow2(scn, s)
    txt = txt.replace("Use my uploaded character images", "Use my uploaded character images and character sheets", 1)
    txt = re.sub(r"(?m)^SETTING: .*$", "SETTING: " + _flow_clean(_setting_for(scn, s)).replace("\\", ""), txt, count=1)
    txt = re.sub(r"(?m)^POSITIONS: .*$", lambda m_: "POSITIONS: " + _flow_clean(_positions_only(s.get("_block"))), txt, count=1)
    return ("MASTER IMAGE FOR THIS PLACE: make this one first. Every other shot here will be an edit of it.\n" + txt
            + "\nKeep everyone's face, hair, clothes and body build exactly as in my uploaded character images.")

def chatgpt_edit(scn, s, master):
    who = s["who"]
    if s.get("_cover"):
        S, P, cov = s["_speaker"], s["_partner"], s["_cover"]
        framing = {"WIDE": f"the same wide two-shot, {name(S)} and {name(P)} both fully visible, faces in three-quarter view, looking at each other",
                   "PUSH": f"a two-shot of {name(S)} and {name(P)}, both faces in three-quarter view, looking at each other",
                   "CLOSE": f"a closer camera on {name(S)}'s face and shoulders (medium close-up), face in three-quarter view, looking at {name(P)} just out of frame; the background stays the same, just softer",
                   "OTS": f"the camera moved behind {name(P)}'s shoulder: the back of {name(P)}'s head and shoulder soft in the foreground, {name(S)} in sharp focus facing {name(P)}, face in three-quarter view"}[cov]
    else:
        framing = _flow_clean(s["frame"])
    rows, used = [], set()
    for k in who:
        st = _flow_state(s, k)
        st = "; ".join(c for c in st.split("; ") if c and c not in used and not re.search(r"\bwears?\b", c.lower()))
        used.update(st.split("; "))
        face = _flow_face(s, k)
        if s.get("_red_eyes") == k:
            face += ", eyes still red and wet from crying a moment ago"
        rows.append(f"- {name(k)}: {face}." + (f" {st[:1].upper() + st[1:]}." if st else ""))
    blk = _positions_only(s.get("_block"))
    if blk == _positions_only(master.get("_block")):
        blk = ""                                            # nobody has moved since the master
    return (f"(Upload the image you made for shot {master['id']}, then paste this.)\n"
            f"Edit this image. Keep EVERYTHING the same: the same people with the same faces and clothes, the same place, "
            f"the same background, the same props, the same light and colours, and the same side of the frame for each person.\n"
            f"Change only:\n- CAMERA: {framing}.\n"
            + (f"- POSITIONS: {_flow_clean(blk)}\n" if blk else "")
            + (f"- PEOPLE IN THE IMAGE: only {', '.join(name(k) for k in who)}.\n" if set(who) != set(master['who']) else "")
            + "- EXPRESSIONS AND HANDS:\n" + "\n".join("  " + r for r in rows) + "\n"
            + "Nobody looks into the camera. Do not change, add or remove anything else. Photorealistic film still, same muted film colour and grain as the original.")

# IMAGE-ONLY FILES (Scenes 12-32): the start image of every shot + one EDIT image for each real change inside the shot
# (the reaction / strongest moment, and the "after" moment), so every change of face, body or hands has its own picture.
PHASE_WORD = {"START": "at the start", "BUILD": "as the feeling grows", "PEAK": "at the strongest moment", "AFTER": "just after"}

def keyframes(scn, s):
    """Pick the moments inside a shot where faces, bodies or hands really change: (start, end, phase per person, actions)."""
    who = s["who"]
    if not who or not s.get("timeline"):
        return []
    def _sec(x):
        m, sec = x.split(":"); return int(m) * 60 + int(sec)
    say = []
    for t, o, line in s["dialogue"]:
        a, b = [_sec(x) for x in t.split("-")]
        kind, k, _ = parse_owner(o)
        for x, y, part in split_line(line, a, b):
            say.append((x, y, part, k if kind == "on" else None))
    acts = [(_sec(t.split("-")[0]), _sec(t.split("-")[1]), a) for t, a in s["timeline"]]
    end = max([b for _, b, _ in acts] + [b for _, b, _, _ in say] + [s.get("dur", 10)])
    cuts = sorted({0, end} | {a for a, _, _ in acts} | {b for _, b, _ in acts} | {a for a, _, _, _ in say} | {b for _, b, _, _ in say})
    spans = [(a, b) for a, b in zip(cuts, cuts[1:]) if b > a]
    if len(spans) < 2:
        return []
    first_word = min([a for a, _, _, _ in say] or [999]); last_word = max([b for _, b, _, _ in say] or [-1])
    talk = [i for i, (a, b) in enumerate(spans) if any(x <= a and y >= b for x, y, _, _ in say)]
    def peak(k):
        mine = [i for i in talk if any(x <= spans[i][0] and y >= spans[i][1] and kk == k for x, y, _, kk in say)]
        loud = [i for i in mine if any(x <= spans[i][0] and y >= spans[i][1] and kk == k and re.search(r"[!?]|[A-Z]{3,}", t) for x, y, t, kk in say)]
        return (loud or mine or [None])[-1]
    peaks = {k: peak(k) for k in who}
    out = []
    def phases(i):
        a, b = spans[i]; spk = [k for x, y, _, k in say if x <= a and y >= b and k]; ph = {}
        for k in who:
            if not s["dialogue"]:
                ph[k] = "START" if i == 0 else ("AFTER" if i == len(spans) - 1 and len(spans) > 2 else "PEAK")
            elif a < first_word: ph[k] = "START"
            elif a >= last_word: ph[k] = "AFTER"
            elif k in spk: ph[k] = "PEAK" if peaks.get(k) == i else "BUILD"
            else: ph[k] = "PEAK" if any(peaks.get(x) == i for x in spk) else "BUILD"
        return ph, spk
    # 1) the strongest moment (a reaction or the peak of a line), if it is not the very first second
    pk = next((i for i in range(1, len(spans)) if "PEAK" in phases(i)[0].values()), None)
    if pk is not None:
        out.append(pk)
    # 2) the after moment, when the words are done or the action has finished
    if len(spans) - 1 not in out and spans[-1][0] >= 2:
        out.append(len(spans) - 1)
    res = []
    for i in out:
        a, b = spans[i]
        ph, spk = phases(i)
        doing = " ".join(x_ for x, y, x_ in acts if x <= a and y >= b)
        words = " ".join(f'"{p}"' for x, y, p, k in say if x <= a and y >= b)
        res.append((a, b, ph, spk, doing, words))
    return res

def keyframe_edit(scn, s, a, b, ph, spk, doing, words, first_label):
    rows = []
    for k in s["who"]:
        nm = arc_name(s, k)
        body = _flow_clean(EMOTION_ARC[nm][ph[k]][1])
        body = re.sub(r",?\s*(the )?veins?[^,;.]*", "", body).strip(" ,")
        shot_txt = " ".join([s["frame"], s["scene"]] + [x for _, x in s["timeline"]]).lower()
        parts = [p_ for p_ in body.split(", ") if p_]
        holding = s.get("_busy", {}).get(k) or bool(re.search(r"\b" + re.escape(_short(k)) + r"\b[^.;]{0,40}\b(hold|holds|holding|carr)", ((s.get("_state") or "") + " " + s["frame"]).lower())) \
                  or bool(re.search(r"each hold", (s.get("_state") or "").lower()) and re.search(r"\b" + re.escape(_short(k)) + r"\b", (s.get("_state") or "").lower()))
        if len(s["who"]) == 1:                               # alone in the frame: nobody to touch
            parts = [p_ for p_ in parts if not re.search(r"other person|touch", p_)]
        if holding:                                          # a hand that holds something does nothing else
            parts = [p_ for p_ in parts if not re.search(r"\bhands?\b|finger|fist|\barm\b|touch|wiping|claps?", p_)]
        if doing and re.search(r"\blook|\bturn|\bstare|\bglanc", doing.lower()):
            parts = [p_ for p_ in parts if not re.search(r"looking|lowering|\bglanc|head tipping", p_)]
        if not re.search(r"tears? (fall|roll|run|stream)|\bcr(y|ies|ying)\b|\bsob", shot_txt):
            parts = [p_.replace("a tear falling down the cheek", "eyes glistening with tears").replace("tears running down", "eyes filling with tears") for p_ in parts]
        body = ", ".join(parts) or "the feeling clear in the eyes"
        face = (_flow_face(s, k).split(",")[0] if ph[k] == "START" else f"{nm.lower()}, {PHASE_WORD[ph[k]]}")
        hands = ""
        bc, _ = behaviour_cell(scn, s, k, ph[k], k in spk, [doing] if doing else [], None)
        if holding:
            hands = " HANDS: still holding what they were holding."
        elif bc and not re.search(r"busy|follow the emotion|exactly what the ACTION", bc):
            hands = " HANDS: " + bc.split(": ", 1)[1].replace(", done smoothly", "") + "."
        talking = " Mouth open mid-word, speaking." if k in spk else " Mouth closed."
        rows.append(f"  - {name(k)}: {face}. FACE AND BODY: {body}.{hands}{talking}")
    return (f"(Upload {first_label} of this shot, then paste this.)\n"
            f"Edit this image. Keep EVERYTHING the same: the same people with the same faces and clothes, the same place, background, props, light, colours and camera angle, and the same side of the frame for each person.\n"
            f"Change only how they look at {_ts(a)}-{_ts(b)} in this moment" + (f" ({_flow_clean(doing).rstrip('.')})" if doing else "") + (", while one of them is speaking" if words else "") + ":\n"
            + "\n".join(rows) + "\n"
            "Nobody looks into the camera. Do not change, add or remove anything else. Photorealistic film still, same muted film colour and grain.")

def _safe(t):
    for a_, b_ in FLOW_SOFTEN + FLOW_WORDS + [(r"\bpoisonously\b", "coldly"), (r"\bdrugging\b", "harming"), (r"\bsedatives?\b", "medicine"),
                                             (r"\bdrugs?\b", "medicine"), (r"\bblood\b", "family"), (r"\bburning\b", "glowing"), (r"\bkill\b", "hurt"), (r"\.\.(?!\.)", ".")]:
        t = re.sub(a_, b_, t, flags=re.I)
    return t

def write_image_files(out_dir, scn, shots, start_images):
    lines = [f"SCENE {scn}: {SCENES[scn]['title']} - IMAGE PROMPTS ONLY (ChatGPT)",
             "No video prompts in this file. Use one ChatGPT chat for the whole scene. Upload the character sheets first, and again every 10 pictures.",
             "For each shot: make IMAGE 1 (the start picture of the clip). IMAGE 2, when there is one, is the single most important change in that clip.",
             "Each image can be the first frame of its own clip in Grok later. Save each with its name, e.g. '16.8 image 2'.\n"]
    for s in shots:
        lines.append("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70)
        lines.append(f"[IMAGE 1 - start picture]\n{start_images[s['id']]}\n")
        ch = s.get("_change")
        if ch:                                              # only ONE extra picture per clip: the most important change
            lines.append(f"[IMAGE 2 - {_ts(ch['at'])}: change of reaction, {name(ch['who'])} becomes {ch['kind'].lower()}]\n(Upload IMAGE 1 of this shot, then paste this.)\n{change_image_flow(scn, s, ch)}\n")
        else:
            kfs = keyframes(scn, s)
            pick = next((k_ for k_ in kfs if any(v == "PEAK" for kk, v in k_[2].items() if kk not in k_[3])), None) or (kfs[0] if kfs else None)
            if pick:
                a, b, ph, spk, doing, words = pick
                lab = "a reaction" if any(v == "PEAK" for k, v in ph.items() if k not in spk) else ("the strongest moment" if "PEAK" in ph.values() else "just after")
                lines.append(f"[IMAGE 2 - {_ts(a)}-{_ts(b)}: {lab}]\n{keyframe_edit(scn, s, a, b, ph, spk, doing, words, 'IMAGE 1')}\n")
    (out_dir / f"Scene_{int(scn):02d}_IMAGES.txt").write_text(_kids_ok(_safe("\n".join(lines))))

# IMAGE FILES v2 (Scenes 17-32): a LOCK block from each place's master is repeated in EVERY picture of that place,
# and every kind of shot gets its own labelled picture (wide talk, close talk, reaction, post-action reaction,
# emotion change, body change, phone detail, entering, leaving).
LOOK_V2 = ("LOOK: a photorealistic still from a high-budget cinematic Nigerian feature film, wide 16:9, 35mm cinema lens, shallow depth of field. "
           "Faces bright, clearly lit and well exposed, every face sharp, accurate and exactly like my character sheets. Eyes natural and human: both eyes the same size and shape, clear irises, pupils centred and aligned, both looking the same way, with a natural catchlight. Natural light from real sources, "
           "softly muted film colour, gentle film grain, natural skin texture, no glossy or airbrushed look, realistic hands with five fingers. "
           "All people shown are adults. No text, logos or watermarks unless this prompt gives the exact words. Nobody looks into the camera.")
BODY_RE = re.compile(r"\b(stands? up|rises|rising|jumps?|slams?|hands? (?:on|to) (?:his|her) head|drops? to (?:his|her) knees|falls? to (?:his|her) knees|kneels|collapses|recoils|steps? back|punch\w*|throws?|hugs?|hugging|turns? away|spins?|storms?|lunges?|grabs?|clutch\w*|covers? (?:his|her) (?:mouth|face)|hand flies|hands fly|buries (?:his|her) face|walks? out|walks? in|walks? away)\b", re.I)

def _lock_block(scn, group, master):
    people = []
    for x in group:
        for k in x["who"]:
            if k not in people: people.append(k)
    rows = []
    for k in people:
        d = re.sub(r"\s*\(voice only\)", "", flow_look(k, scn).split(": ", 1)[1])
        rows.append(f"  - {name(k)}: {d}")
    pos = _positions_only(master.get("_block"))
    props = _flow_clean(master.get("_state") or "")
    return ("THE SAME SCENE - copy this exactly in every picture of this place, never change it:\n"
            f"  - PLACE: {_flow_clean(_setting_for(scn, master))}\n"
            f"  - LIGHT: {_flow_clean(master.get('mood') or MOODS[scn])} The faces are always bright and clearly lit.\n"
            "  - PEOPLE (the same faces as my character sheets, the same clothes in every picture):\n" + "\n".join(rows) + "\n"
            + (f"  - WHERE EVERYONE IS (left stays left, right stays right): {_flow_clean(pos)}\n" if pos else "")
            + (f"  - PROPS AND LOOK CARRIED OVER: {props}\n" if props else ""))

def _shot_kind(s):
    t = (s["title"] + " " + s["scene"] + " " + s["frame"]).lower()
    if not s["who"]: return "ESTABLISHING SHOT - the place before the action"
    if re.search(r"phone screen|screen:|caller name|\bflyer\b|recording|photo on the phone|is calling", t): return "DETAIL SHOT - the phone, filling the frame, every letter readable"
    if s["id"].endswith("x") or s["id"].endswith("w"):
        if re.search(r"leav|walks out|exit|out through|back down|goes|drives off|pulls away", t): return "LEAVING THE SCENE"
        return "ENTERING THE SCENE"
    if s["id"].endswith("r"): return "REACTION SHOT - close on the listener"
    if s.get("split"): return "PHONE CALL - split screen"
    cov = s.get("_cover")
    if cov in ("WIDE", "PUSH"): return "WIDE SHOT - both in the conversation"
    if cov == "CLOSE": return "CLOSE SHOT - the speaker"
    if cov == "OTS": return "OVER-THE-SHOULDER SHOT - the speaker"
    if len(s["who"]) == 1:
        return f"CLOSE SHOT - {name(s['who'][0])}" + (" speaking" if s["dialogue"] else "")
    return "GROUP SHOT - everyone in the moment"

def _people_rows(scn, s, who, phase=None, spk=(), doing=""):
    rows, used = [], set()
    for k in who:
        if phase and globals().get("SUBTLE"):            # natural, never exaggerated (new Scenes 18-27)
            ph_ = phase.get(k, "BUILD")
            face = _flow_face(s, k) + {"START": "", "BUILD": ", the feeling growing a little", "PEAK": ", the feeling at its clearest but still subtle and natural",
                                       "AFTER": ", settling, a quiet breath"}[ph_]
        elif phase:
            nm = arc_name(s, k)
            parts = [p_ for p_ in _flow_clean(EMOTION_ARC[nm][phase.get(k, 'BUILD')][1]).split(", ") if p_ and not re.search(r"veins?", p_)]
            if len(who) == 1: parts = [p_ for p_ in parts if not re.search(r"other person|touch", p_)]
            holding = bool(re.search(r"\b" + re.escape(_short(k)) + r"\b[^.;]{0,40}\b(hold|holds|holding|carr)|each hold", ((s.get("_state") or "") + " " + s["frame"]).lower()))
            if holding: parts = [p_ for p_ in parts if not re.search(r"\bhands?\b|finger|fist|\barm\b|touch|wiping|claps?", p_)]
            shot_txt = " ".join([s["frame"], s["scene"]] + [x for _, x in s["timeline"]]).lower()
            if not re.search(r"tears? (fall|roll|run|stream)|\bcr(y|ies|ying)\b|\bsob", shot_txt):
                parts = [p_.replace("a tear falling down the cheek", "eyes glistening with tears") for p_ in parts]
            face = f"{nm.lower()}, {PHASE_WORD[phase.get(k, 'BUILD')]}: " + (", ".join(parts) or "the feeling clear in the eyes")
        else:
            face = _flow_face(s, k)
        st = _flow_state(s, k)
        st = "; ".join(c for c in st.split("; ") if c and c not in used and not re.search(r"\bwears?\b", c.lower())); used.update(st.split("; "))
        mouth = " Mouth open mid-word, speaking." if k in spk else (" Mouth closed." if phase else "")
        rows.append(f"  - {name(k)}: {face}." + (f" {st[:1].upper() + st[1:]}." if st else "") + mouth)
    return "\n".join(rows)

def _picture(scn, s, lock, master, camera, who, rows, label, upload_master=True):
    head = (f"(Upload the master picture of this place - shot {master['id']} - and the character sheets, then paste this.)\nEdit the master picture into this new picture. "
            if upload_master else "Create one picture. ")
    return (f"[{label}]\n{head}\n{lock}"
            f"THIS PICTURE:\n  - CAMERA: {camera}\n  - IN THE PICTURE: {', '.join(name(k) for k in who) if who else 'the place only'}.\n"
            f"  - FACES, BODIES AND HANDS:\n{rows}\n"
            "Keep everything from THE SAME SCENE exactly as it is. Change only the camera, faces, bodies and hands written under THIS PICTURE.\n" + LOOK_V2 + "\n")

def _kids_ok(txt):
    """Pictures with the grandchildren: no 'all adults' line, a respectful family scene instead."""
    out = []
    for blk in txt.split("\n[PICTURE "):
        if re.search(r"twin|grandchildren|children|young boys|two sons", blk, re.I):
            blk = blk.replace("All people shown are adults.", "A warm, respectful family scene; the children are fully and normally dressed.")
        out.append(blk)
    return "\n[PICTURE ".join(out)

def write_image_files_v2(out_dir, scn, shots, start_images):
    lines = [f"SCENE {scn}: {SCENES[scn]['title']} - IMAGE PROMPTS ONLY (ChatGPT)",
             "No video prompts in this file. One ChatGPT chat for the whole scene. Upload the character sheets first, and again every 10 pictures.",
             "The MASTER of each place is made first. Every other picture of that place repeats THE SAME SCENE block from the master, so nothing changes.",
             "Each clip has at most TWO pictures: PICTURE 1 = the start picture of the clip; PICTURE 2 (when there is one) = the single most important change (an emotion change, a big body movement, the listener's reaction or the close-up).\n"]
    masters, groups, last_key, key_of = {}, {}, None, {}
    for s in shots:                                          # group shots by place
        key = loc_key(s)
        if key == "INHERIT": key = last_key
        if s["id"].endswith("r") and last_key: key = last_key
        key_of[s["id"]] = key
        if key:
            groups.setdefault(key, []).append(s); masters.setdefault(key, s)
        last_key = key or last_key
    locks = {k: _lock_block(scn, g, masters[k]) for k, g in groups.items()}
    ORDER = ["EMOTION CHANGE", "BODY CHANGE", "REACTION DURING", "CLOSE SHOT", "WIDE SHOT", "STRONGEST", "POST-ACTION"]
    pending = {"head": None, "pics": []}
    def flush():
        if pending["head"] is None: return
        lines.append(pending["head"])
        pics = pending["pics"]
        keep = pics[:1]
        if pics[1:]:                                        # only ONE extra picture per clip: the most important one
            rank = lambda t: next((i for i, k in enumerate(ORDER) if t.startswith("[" + k)), len(ORDER))
            keep.append(sorted(pics[1:], key=rank)[0])
        for i, t in enumerate(keep, 1):
            lines.append(t.replace("[", f"[PICTURE {i} - ", 1))
        pending["head"], pending["pics"] = None, []
    for s in shots:
        key = key_of[s["id"]]
        flush()
        pending["head"] = "=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70
        kind = _shot_kind(s)
        def add(txt):
            pending["pics"].append(txt)
        if not key:                                          # a picture on its own
            body = start_images[s["id"]]
            if kind.startswith("DETAIL"):
                body += ("\nThe phone screen fills most of the frame, straight on and perfectly sharp; the name and every word on the screen are clearly readable, spelled exactly as written. "
                         "The hand holding it is natural with five fingers.")
            add(f"[{kind}]\n{body}\n" + LOOK_V2 + "\n")
            continue
        master = masters[key]; lock = locks[key]
        is_master = master is s
        who = s["who"]
        # 1) the shot itself (wide / close / OTS / reaction / call ...)
        if s.get("_cover"):
            S, P, cov = s["_speaker"], s["_partner"], s["_cover"]
            cam = {"WIDE": f"wide two-shot: {name(S)} and {name(P)} both fully visible, faces in three-quarter view, looking at each other; {name(S)} is speaking.",
                   "PUSH": f"two-shot: {name(S)} and {name(P)} both visible, faces in three-quarter view, looking at each other; {name(S)} is about to speak.",
                   "CLOSE": f"close shot on {name(S)}'s face and shoulders while {she(S)} speaks, face in three-quarter view, eyes on {name(P)} just out of frame; the background is the same, just softer.",
                   "OTS": f"over {name(P)}'s shoulder onto {name(S)}: the back of {name(P)}'s head soft in the foreground, {name(S)}'s face sharp in three-quarter view."}[cov]
        else:
            cam = _flow_clean(FRAMING_RE.sub("", s["frame"])) if not is_master else _flow_clean(s["frame"])
        spk0 = [parse_owner(o)[1] for _, o, _ in s["dialogue"] if parse_owner(o)[0] == "on"][:1]
        add(_picture(scn, s, lock, master, cam, who, _people_rows(scn, s, who, spk=spk0 if s.get('_cover') in ('CLOSE', 'OTS') else ()),
                     f"{'MASTER - make this first. ' if is_master else ''}{kind}", upload_master=not is_master))
        # 2) the other coverage of a conversation: the wide AND the close
        S, P = s.get("_speaker"), s.get("_partner")
        if S and P and P in who and s.get("_cover"):
            if s["_cover"] in ("WIDE", "PUSH", "OTS"):
                add(_picture(scn, s, lock, master, f"close shot on {name(S)}'s face and shoulders while {she(S)} speaks, face in three-quarter view, eyes on {name(P)} just out of frame; the background is the same, just softer.",
                             [S], _people_rows(scn, s, [S], spk=[S]), f"CLOSE SHOT - {name(S)} speaking (for the close-up clip)"))
            else:
                add(_picture(scn, s, lock, master, f"wide two-shot: {name(S)} and {name(P)} both fully visible, faces in three-quarter view, looking at each other; {name(S)} is speaking.",
                             [S, P], _people_rows(scn, s, [S, P], spk=[S]), "WIDE SHOT - both in the conversation (for the wide clip)"))
        # 3) reactions and the post-action reaction, 4) body changes
        seen = set()
        for a, b, ph, spk, doing, words in keyframes(scn, s):
            listeners = [k for k in who if k not in spk]
            if spk and listeners and any(ph.get(k) == "PEAK" for k in listeners):
                L_ = listeners[0]
                add(_picture(scn, s, lock, master, f"close shot on {name(L_)}'s face and shoulders, three-quarter view, reacting while {name(spk[0])} speaks; the background is the same, just softer.",
                             [L_], _people_rows(scn, s, [L_], ph, (), doing), f"REACTION DURING THE LINE - {name(L_)} at {_ts(a)}"))
            elif ph and all(v == "AFTER" for v in ph.values()):
                add(_picture(scn, s, lock, master, "the same framing as the shot, a moment later, everyone still in place.",
                             who, _people_rows(scn, s, who, ph, (), doing), f"POST-ACTION REACTION - after the words, {_ts(a)}-{_ts(b)}"))
            elif "PEAK" in ph.values():
                add(_picture(scn, s, lock, master, "the same framing as the shot, at its strongest moment.",
                             who, _people_rows(scn, s, who, ph, spk, doing), f"STRONGEST MOMENT - {_ts(a)}-{_ts(b)}"))
            seen.add(a)
        for t, act in s["timeline"]:
            m = BODY_RE.search(act)
            st_ = int(t.split("-")[0].split(":")[1])
            if m and st_ >= 1 and kind not in ("ENTERING THE SCENE", "LEAVING THE SCENE", "DETAIL SHOT - the phone, filling the frame, every letter readable"):
                add(_picture(scn, s, lock, master, f"wide enough to show the whole body movement clearly ({_flow_clean(act).rstrip('.')}).",
                             who, _people_rows(scn, s, who), f"BODY CHANGE - {_ts(st_)}: {_flow_clean(act).rstrip('.')}"))
                seen.add(st_)
        # 5) a drastic change of emotion (eyes turning red, tears, shock, a laugh)
        ch = s.get("_change")
        if ch:
            k = ch["who"]
            face = change_image_flow(scn, s, ch).split("expression: ", 1)[-1].split(".")[0]
            add(_picture(scn, s, lock, master, f"close shot on {name(k)}'s face and shoulders, three-quarter view; the background is the same, just softer.",
                         [k], f"  - {name(k)}: {face}. The change is clearly visible in the eyes and face.", f"EMOTION CHANGE - {_ts(ch['at'])}: {name(k)} becomes {ch['kind'].lower()}"))
    flush()
    (out_dir / f"Scene_{int(scn):02d}_IMAGES.txt").write_text(_kids_ok(_safe("\n".join(lines))))

def main():
    out = HERE / "final"; out.mkdir(exist_ok=True)
    total = 0
    for scn in sorted(ALL, key=int):
        sc = SCENES[scn]
        shots = plan_continuity([dict(x, who=list(x["who"])) for x in ALL[scn]], scn)
        if int(scn) >= 12:
            shots = plan_continuity([dict(x, who=list(x["who"])) for x in add_reactions(shots, scn)], scn)
        for _id, _t in STATE.get(scn, []):
            assert any(x["id"] == _id for x in shots), ("state id not found", scn, _id)
        for i, s in enumerate(shots):
            s["_next"] = shots[i + 1] if i + 1 < len(shots) else None
            s["_change"] = find_change(scn, s)
            if s["_change"] and s["_change"]["kind"] == "CRYING" and i + 1 < len(shots) and s["_change"]["who"] in shots[i + 1]["who"]:
                shots[i + 1]["_red_eyes"] = s["_change"]["who"]      # the next shot still shows the red, wet eyes
        ups = []
        for s in shots:
            check(scn, s)
            for k in s["who"]:
                if k not in ups: ups.append(k)
            for _, o, _ in s["dialogue"]:
                kind, k, _ = parse_owner(o)
                if kind in ("phone", "screen") and k in C and k not in ups: ups.append(k)
        extra = " + KEHINDE photo" if any(s.get("photo") for s in shots) else ""
        txt = [f"SCENE {scn}: {sc['title']}\nUPLOAD THESE CHARACTER SHEETS: {', '.join(C[k][0] for k in ups) or 'none'}{extra}\n"
               f"PASTE THE CHATGPT SETUP MESSAGE FIRST. In Grok: highest quality, 10 seconds, paste the whole video prompt.\n"]
        frozen = FROZEN.get(scn)
        if frozen is not None:
            ids = [x["id"] for x in shots]
            missing = [i for i in ids if i not in frozen and "NO NEW IMAGE" not in next(x for x in shots if x["id"] == i)["start"]]
            assert not missing, ("scene with locked images got a shot that needs a new image", scn, missing)
            print("   locked images; old shots no longer used:", [i for i in frozen if i not in ids])
        masters, last_key = {}, None
        start_images = {}
        for s in shots:
            if frozen is not None:
                img = (f"\n[IMAGE PROMPT - LOCKED: same as before, do NOT make a new image if you already have it]\n{frozen[s['id']]}\n"
                       if s["id"] in frozen else
                       f"\n[IMAGE - NO NEW IMAGE FOR THIS SHOT]\n{s['start']}. Upload that frame/image to Grok as the start image.\n")
            elif int(scn) >= 12:
                if s["who"] and s.get("timeline"):
                    image(scn, s)                                  # sets the hand/busy flags used below
                key = loc_key(s)
                if key == "INHERIT":
                    key = last_key
                if s["id"].endswith("r") and last_key:
                    key = last_key                                 # a reaction shot happens where the line was said
                if key and key in masters:
                    img = f"\n[IMAGE PROMPT - ChatGPT: EDIT of master shot {masters[key]['id']}]\n{chatgpt_edit(scn, s, masters[key])}\n"
                else:
                    if key: masters[key] = s
                    img = f"\n[IMAGE PROMPT - ChatGPT{': MASTER' if key else ''}]\n{chatgpt_master(scn, s) if key else image_flow2(scn, s)}\n"
                last_key = key or last_key
            else:
                img = f"\n[IMAGE PROMPT - ChatGPT or Google Flow]\n{policy_safe(scn, image(scn, s))}\n"
            start_images[s["id"]] = img.strip().split("\n", 1)[1] if int(scn) >= 12 else ""
            ch = s.get("_change")
            txt.append(f"\n{'='*70}\nSHOT {s['id']} | {s['title']} | Start: {s['start']}\n{'='*70}\n"
                       + img
                       + f"\n[VIDEO PROMPT - Grok]\n{video(scn, s)}\n")
            if ch:
                txt.append(f"\n[IMAGE PROMPT 2 - THE CHANGE OF REACTION at {_ts(ch['at'])}: {name(ch['who']).upper()} becomes {ch['kind'].lower()}]\n{change_image_flow(scn, s, ch) if int(scn) >= 12 else policy_safe(scn, change_image(scn, s, ch))}\n"
                           f"\nHOW TO USE IMAGE 2: first make the clip above from image 1. If the change at {_ts(ch['at'])} shows clearly ({ch['face'].split(':')[0].split(',')[0]}), keep it and skip part B. "
                           f"If it does not, keep the clip above only up to {_ts(ch['at'])}, then make PART B below from image 2 and put it straight after in CapCut. The cut lands exactly on the change.\n"
                           f"\n[VIDEO PROMPT - Grok - PART B, from image 2 ({ch['end'] - ch['at']} seconds)]\n{change_video(scn, s, ch)}\n")
            if voice_only(scn, s):
                txt.append("\n" + capcut_voice(scn, s) + "\n")
            elif any(parse_owner(o)[0] in ("phone", "screen", "tv") for _, o, _ in s["dialogue"]):
                txt.append("\nBACKUP if Grok still moves the listener's mouth: regenerate once. If it happens again, make this clip with DIALOGUE: NONE and add the line in CapCut (Audio > Voice effects > Telephone).\n")
        (out / f"Scene_{int(scn):02d}.txt").write_text("".join(txt))
        if int(scn) >= 14:
            viddir = HERE / "final_videos"; viddir.mkdir(exist_ok=True)
            vl = [f"SCENE {scn}: {sc['title']} - VIDEO PROMPTS ONLY (Grok)",
                  "No image prompts in this file. For each shot: upload its start picture (from Scene_XX_IMAGES.txt), set the length written at the top, paste the whole prompt.\n"]
            for s in shots:
                vl.append("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n" + video(scn, s) + "\n")
                if voice_only(scn, s): vl.append(capcut_voice(scn, s) + "\n")
            (viddir / f"Scene_{int(scn):02d}_VIDEO.txt").write_text("\n".join(vl))
        if int(scn) >= 12:
            imgdir = HERE / "final_images"; imgdir.mkdir(exist_ok=True)
            (write_image_files_v2 if int(scn) >= 17 else write_image_files)(imgdir, scn, shots, start_images)
        total += len(shots)
        print(f"scene {scn}: {len(shots)} shots")
    # scenes the user has already generated stay exactly as they were (frozen copies win over new output)
    import shutil
    for f in (HERE / "frozen").rglob("*.txt"):
        dest = HERE / f.relative_to(HERE / "frozen")
        dest.parent.mkdir(exist_ok=True); shutil.copyfile(f, dest)
    print("TOTAL", total)

if __name__ == "__main__":
    main()
