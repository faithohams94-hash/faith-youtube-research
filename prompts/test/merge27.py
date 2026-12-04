"""Merges old Scenes 18-32 into new Scenes 18-27 (27 scenes in total) and writes, for the new scenes only:
   final27/images/Scene_NN_IMAGES.txt  (ChatGPT, master + edits, at most 2 pictures per clip)
   final27/videos/Scene_NN_VIDEO.txt   (compact Grok Imagine 1.5 prompts: action first, short, Sound block, subtle acting)
Scenes 1-17 are untouched."""
import re, shutil, sys
from pathlib import Path
ARGS = sys.argv[1:]
sys.argv = ["x"]
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import render_all as r
import pro, pro2, pro3, pro4

MERGE = [
 ("18", "The blue tablet", [("18", "18.1x 18.2 18.3 18.4 18.5 18.6 18.7 18.8 18.9 18.9x 18.10 18.10x 18.11 18.12")]),
 ("19", "\"You can walk again.\"", [("19", "19.1x 19.2 19.3 19.5 19.6 19.7 19.8 19.9 19.11 19.13 19.14 19.15 19.17 19.17x 19.19 19.20 19.21")]),
 ("20", "The night he chose to live", [("20", "20.1x 20.2 20.3 20.4 20.6 20.7 20.9 20.10 20.11 20.12 20.14 20.16 20.17 20.18 20.19 20.20 20.21 20.22 20.23"),
                                     ("21", "21.0w 21.1x 21.2 21.3 21.4 21.5")]),
 ("21", "The house wakes up", [("22", "22.1 22.2 22.5 22.6 22.7 22.8 22.9 22.10 22.12 22.13 22.14 22.15"),
                               ("23", "23.3 23.4 23.5 23.6 23.7 23.8 23.10 23.11 23.12 23.13 23.14 23.15 23.16")]),
 ("22", "The trap", [("24", "24.2 24.2b 24.3 24.4 24.5 24.6 24.7 24.8"),
                     ("25", "25.2 25.3 25.4 25.5 25.6 25.7 25.9 25.10 25.11 25.12 25.13 25.15 25.16 25.17 25.18 25.18b 25.19 25.20")]),
 ("23", "\"Swallow it.\"", [("26", "26.2 26.3 26.4 26.6 26.7 26.8 26.9 26.10 26.11 26.12 26.14 26.15 26.16 26.17 26.18 26.19 26.20 26.22 26.24 26.25")]),
 ("24", "Twice from the fire", [("27", "27.1 27.2 27.3 27.4 27.5 27.6 27.7 27.8 27.9 27.10 27.11 27.12 27.14 27.15 27.16 27.17 27.18 27.19 27.21 27.22 27.23 27.24 27.25 27.26 27.27")]),
 ("25", "Every Sunday, and seven steps", [("28", "28.1x 28.2 28.3 28.4 28.6 28.7 28.8 28.9 28.11 28.12 28.14 28.15 28.17 28.18 28.20"),
                                          ("29", "29.2 29.3 29.4 29.5 29.8 29.9 29.10 29.11 29.12 29.14 29.15 29.15b 29.16")]),
 ("26", "The AGM", [("30", "30.1 30.2 30.3 30.4 30.5 30.7 30.9 30.10 30.11 30.12 30.13 30.14 30.15 30.16 30.17 30.18 30.19 30.20 30.21 30.22 30.24 30.25")]),
 ("27", "Hope is a person", [("31", "31.2 31.4 31.5 31.6 31.7 31.8 31.11 31.12 31.13 31.15 31.16 31.17 31.18 31.19"),
                             ("32", "32.2 32.4 32.5 32.12 32.13 32.14 32.15 32.16 32.17")]),
]

# ---------------------------------------------------------------- subtle acting (no over-acting)
TONE = {"ANGRY": "firm, the voice raised but controlled, not shouting", "COLD": "quiet and flat", "SAD": "softly, the voice a little unsteady",
        "CRYING": "softly through tears", "SHOCKED": "barely above a whisper", "AFRAID": "quietly, a little shaky",
        "DESPERATE": "urgently but quietly", "HAPPY": "warmly, with a light smile in the voice", "TENDER": "gently",
        "DETERMINED": "steady and calm", "CURIOUS": "curiously", "CALM": "naturally"}
SHORT_ACCENT = {"ireti": "a young Yoruba-Nigerian accent", "chief": "a deep, slow elderly Yoruba-Nigerian accent",
                "femi": "an educated Lagos Nigerian accent", "gabriel": "an Igbo-Nigerian accent", "funmi": "a soft Yoruba-Nigerian accent",
                "dayo": "a young Lagos Nigerian accent", "ronke": "a crisp Yoruba-Nigerian accent", "audu": "a gentle Hausa-Nigerian accent",
                "hassan": "a calm northern Hausa-Nigerian accent", "lekan": "a smooth, deep Yoruba-Nigerian accent",
                "segun": "a polished Yoruba-Nigerian accent", "kunle": "a gruff Yoruba-Nigerian accent", "lola": "a Nigerian accent softened by London",
                "ajala": "a big, warm Yoruba-Nigerian accent"}

def sec(x):
    m, s_ = x.split(":"); return int(m) * 60 + int(s_)

def wear_of(scn, k):
    idt = r.ident(scn, k)
    w = idt.split(", wearing ")[1] if ", wearing " in idt else idt
    return re.split(r" with | and |,", w)[0].strip()

def who_tag(scn, k):
    base = {"ireti": "the young woman", "chief": "the old man with the white beard", "femi": "the man with gold glasses",
            "ronke": "the woman in the black head wrap", "audu": "the old man with the white cap", "hassan": "the doctor",
            "lekan": "the heavy-set man with gold glasses", "funmi": "the older woman", "dayo": "the young man",
            "segun": "the man with the greying beard", "kunle": "the bald man with glasses", "lola": "the woman with big wavy hair",
            "gabriel": "the man with aviator glasses", "ajala": "the old musician"}.get(k, r.name(k))
    return f"{base} in {wear_of(scn, k)}"

SPEECHY = re.compile(r"^\s*(he|she|they|\w+)\s+(says?|asks?|whispers?|roars?|shouts?|explains?|pleads?|answers?|speaks?|teases?|jokes?|grumbles?|exclaims?|admits?|orders?|protests?|calls? out|calls? to|croaks?|murmurs?|stammers?|begs?|confesses?|replies|repeats?|continues|mutters?|snaps?|sobs? the words|spits the insult|says it)\b", re.I)
def clean_action(a):
    a = re.sub(r"\bterrified\b", "nervous", a); a = re.sub(r"\bstops dead\b", "stops still", a)
    parts = [p.strip() for p in re.split(r";", a)]
    parts = [re.sub(r"\bSlow fade\.?", "", p).strip() for p in parts]
    parts = [p for p in parts if p and not SPEECHY.match(p)]
    return "; ".join(parts)

def cap(t):
    return t[:1].upper() + t[1:] if t else t

def video_v15(scn, s, made=False):
    """Compact Grok Imagine 1.5 prompt: timeline first, one camera move, explicit Sound block, subtle acting."""
    s = r.fit_length(s)
    dur = s.get("dur", 10)
    who = s["who"]
    lines = [f"SET GROK TO {dur} SECONDS. Start image: " + (f"the image you already made for shot {s['id']}." if made else f"picture 1 of shot {s['id']}.")]
    events = []
    for t, a in s["timeline"]:
        a2 = clean_action(r.desound(a))
        if a2:
            events.append((sec(t.split("-")[0]), 1, t, "act", a2))
    for t, o, l in s["dialogue"]:
        events.append((sec(t.split("-")[0]), 0, t, "say", (o, l)))
    spans_ = [(sec(t.split("-")[0]), sec(t.split("-")[1])) for _, _, t, kd, _ in events if kd == "say"]
    fixed = []
    for st, pr, t, kind, val in events:                     # an action that starts mid-line waits for the line to finish
        if kind == "act":
            a0, b0 = sec(t.split("-")[0]), sec(t.split("-")[1])
            for x, y in spans_:
                if x < a0 < y and b0 > y:
                    a0 = y
            t = f"{a0 // 60}:{a0 % 60:02d}-{b0 // 60}:{b0 % 60:02d}"; st = a0
        fixed.append((st, pr, t, kind, val))
    events = fixed
    beats = []
    for st, _, t, kind, val in sorted(events):
        t2 = t.replace(":", "")[1:].replace("-", "-")
        span = f"{sec(t.split('-')[0])}-{sec(t.split('-')[1])}s"
        if kind == "act":
            beats.append(f"{span}: {cap(val.rstrip('.'))}.")
        else:
            o, l = val
            kd, k, look = r.parse_owner(o)
            if kd == "on" and k in r.C:
                tone = TONE.get(r.arc_name(s, k), "naturally")
                quiet = [x for x in who if x != k]
                b = f"{span}: {cap(who_tag(scn, k))} says, \"{l}\" - {tone}."
                if quiet:
                    b += " " + cap(" and ".join(who_tag(scn, x) for x in quiet)) + (" listens" if len(quiet) == 1 else " listen") + " with lips closed."
                beats.append(b)
            elif kd == "x":
                beats.append(f"{span}: {k} ({look}) says, \"{l}\".")
            else:
                src = {"phone": "from the phone", "screen": "from the screen", "tv": "from the TV", "pa": "from the speakers",
                       "off": "from off-camera", "memory": "as a soft remembered voice"}.get(kd, "off-camera")
                beats.append(f"{span}: a voice {src} says, \"{l}\"; everyone in the frame keeps their lips closed.")
    lines.append(" ".join(beats))
    ch = s.get("_change")
    if ch:
        lines.append(f"At {ch['at']}s {r.name(ch['who']).title()}'s face changes slowly and naturally: {r.change_image_flow(scn, s, ch).split('expression: ', 1)[-1].split('.')[0]}.")
    faces = []
    for k in who:
        f = r._flow_face(s, k)
        for x_, y_ in ((r"\broaring\b", "firm"), (r"\bshouting\b", "firm"), (r"\bsobbing\b", "crying softly"), (r"\bscreaming\b", "upset"), (r"\bpanicking\b", "frightened")):
            f = re.sub(x_, y_, f)
        faces.append(f"{r.name(k).title()} {f}")
    if faces:
        lines.append("Acting: " + "; ".join(faces) + ". Every expression and movement is subtle, natural and realistic, never exaggerated.")
    if not s["dialogue"] and who:
        lines.append("Eyes: a natural gaze that follows the action; both eyes natural and human, the same size and shape, pupils centred and aligned, both looking the same way, a steady gaze with soft natural blinks every few seconds.")
    elif len(who) >= 2 and not s.get("split"):
        lines.append("Eyes: they look at each other while talking and listening; both eyes natural and human, the same size and shape, pupils centred and aligned, both looking the same way, a steady gaze with soft natural blinks every few seconds.")
    elif len(who) == 1:
        lines.append("Eyes: the gaze stays on the other person just off-camera or on the action; both eyes natural and human, the same size and shape, pupils centred and aligned, both looking the same way, a steady gaze with soft natural blinks every few seconds.")
    if s.get("split") and len(who) >= 2:
        lines.append(f"Split screen: {r.name(who[0]).title()} stays in the left half and {r.name(who[1]).title()} in the right half, each holding a phone; each speaks only in their own half.")
    cam = "Camera: locked, static."
    if s.get("_cover") == "PUSH" and r.arc_name(s, s["_speaker"]) in ("SAD", "CRYING", "ANGRY", "DESPERATE", "TENDER", "SHOCKED", "AFRAID"):
        cam = f"Camera: slow push-in toward {r.name(s['_speaker']).title()}'s face."
    elif re.search(r"dolly|track|crane|pan", s["camera"].lower()) and not s.get("_cover"):
        cam = "Camera: " + s["camera"].rstrip(".") + ", slow and smooth."
    lines.append(cam)
    talkers = list(dict.fromkeys(r.parse_owner(o)[1] for _, o, _ in s["dialogue"] if r.parse_owner(o)[0] == "on" and r.parse_owner(o)[1] in r.C))
    if s["dialogue"]:
        acc = "; ".join(f"{r.name(k).title()} in {SHORT_ACCENT.get(k, 'a Nigerian accent')}" for k in talkers)
        lines.append("Sound: only the spoken words, clear and close, in natural Nigerian voices" + (f" ({acc})" if acc else "")
                     + ". Near-total silence between the words. No background music, no sound effects.")
    else:
        lines.append("Sound: near-total silence. No dialogue, no background music, no sound effects.")
    keep = "Keep every face, hairstyle, outfit and prop exactly as in the start image; realistic hands with five fingers. Quality: highest quality, 1080p, 16:9, sharp focus on the faces and eyes."
    if s.get("_state"):
        keep += " " + r._flow_clean(s["_state"])
    lines.append(keep)
    return "\n".join(lines)

PRO = {}
def write_pro(new, title, blocks):
    out = HERE / "final_pro_v4"; out.mkdir(exist_ok=True)
    (out / f"Scene_{new}_VIDEO.txt").write_text(f"SCENE {new}: {title} - VIDEO PROMPTS (Grok) - PRO v4\n"
        "Upload the shot's start image, set Grok to the length and quality on the first line, paste the whole prompt.\n\n" + "\n".join(blocks))

def build():
    old = {}
    for scn in sorted({o for _, _, parts in MERGE for o, _ in parts}, key=int):
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.ALL[scn]], scn)
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.add_reactions(shots, scn)], scn)
        for i, s in enumerate(shots):
            s["_change"] = r.find_change(scn, s)
            if s["_change"] and s["_change"]["kind"] == "CRYING" and i + 1 < len(shots) and s["_change"]["who"] in shots[i + 1]["who"]:
                shots[i + 1]["_red_eyes"] = s["_change"]["who"]
        old[scn] = {s["id"]: s for s in shots}
    out = HERE / "final27"
    if out.exists(): shutil.rmtree(out)
    (out / "images").mkdir(parents=True); (out / "videos").mkdir(parents=True)
    tmp = out / "_tmp"; tmp.mkdir()
    summary = []
    for new, title, parts in MERGE:
        img_txt = [f"SCENE {new}: {title} - IMAGE PROMPTS ONLY (ChatGPT)",
                   "One ChatGPT chat for this scene. Upload the character sheets first, and again every 10 pictures.",
                   "The MASTER of each place is made first; every other picture of that place is an edit of it (upload the master, then paste).",
                   "Each clip has at most TWO pictures: PICTURE 1 = the start picture; PICTURE 2 (if any) = the most important change.\n"]
        vid_txt = [f"SCENE {new}: {title} - VIDEO PROMPTS ONLY (Grok Imagine 1.5)",
                   "For each shot: upload its picture 1, set the length on the first line, paste the prompt.\n"]
        n = 0
        for oscn, ids in parts:
            seg = []
            for oid in ids.split():
                s = dict(old[oscn][oid]); n += 1
                suffix = re.sub(r"^\d+\.\d+", "", oid)
                s["_oid"] = oid; s["id"] = f"{new}.{n}{suffix}"
                seg.append(s)
            for i, s in enumerate(seg):                     # continuity only between shots that follow each other
                p_ = seg[i - 1] if i else None
                s["_prev"] = p_ if p_ and list(old[oscn]).index(p_["_oid"]) == list(old[oscn]).index(s["_oid"]) - 1 else None
                nx = seg[i + 1] if i + 1 < len(seg) else None
                s["_next"] = nx if nx and list(old[oscn]).index(nx["_oid"]) == list(old[oscn]).index(s["_oid"]) + 1 else None
            starts = {}
            for s in seg:
                if s["who"] and s.get("timeline"): r.image(oscn, s)
                starts[s["id"]] = r.image_flow2(oscn, s)
            r.SUBTLE = True
            r.write_image_files_v2(tmp, oscn, seg, starts)
            body = (tmp / f"Scene_{int(oscn):02d}_IMAGES.txt").read_text().split("\n", 4)[4]
            img_txt.append(f"----- PART: {r.SCENES[oscn]['title'].split('|')[0].strip()} -----\n" + body)
            for s in seg:
                vid_txt.append("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n" + video_v15(oscn, s) + "\n")
                if new in ("18", "19", "20"):
                    PRO.setdefault(new, []).append("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n"
                                                   + pro4.video_pro4(oscn, s, f"picture 1 of shot {s['id']} (from Scene_{new}_IMAGES.txt)", lambda sc, s_, k: pro2.shot_tag(sc, s_, k, who_tag), clean_action) + "\n")
        (out / "images" / f"Scene_{new}_IMAGES.txt").write_text("\n".join(img_txt))
        (out / "videos" / f"Scene_{new}_VIDEO.txt").write_text("\n".join(vid_txt))
        summary.append((new, title, n))
    shutil.rmtree(tmp)
    for new, title, _ in MERGE:
        if new in PRO: write_pro(new, title, PRO[new])
    for new, title, n in summary:
        print(f"Scene {new}: {title} - {n} shots")
    print("TOTAL new shots:", sum(n for _, _, n in summary))

def pic_info(scn):
    """What the start picture shows, read from the (frozen) image file the user already used."""
    f = HERE / "frozen" / "final_images" / f"Scene_{scn}_IMAGES.txt"
    if not f.exists():
        return {}
    out = {}
    parts = re.split(r"={70}\nSHOT (\S+) \|[^\n]*\n={70}\n", f.read_text())
    for i in range(1, len(parts), 2):
        img1 = parts[i + 1].split("[IMAGE 2")[0]
        fr = re.search(r"^(?:- CAMERA|FRAMING): (.+)$", img1, re.M)
        po = re.search(r"^-? ?POSITIONS: (.+)$", img1, re.M)
        if fr or po:
            out[parts[i]] = {"frame": (fr or po).group(1).strip(), "pos": po.group(1).strip() if po else None}
    return out

TIMED_FROM_IMAGES = ("16",)


def _short_expr(nm, e):
    e = re.sub(r",? (at the strongest moment|just after)\.?", "", e)
    e = re.sub(r"HANDS: still holding what they were holding\.?|FACE AND BODY: ", "", e)
    e = re.sub(r"HANDS: ", "", e)
    e = re.sub(r"^(\w+)\s+", r"\1, ", e.strip(), count=1) if "," not in e.split(" ")[0] and e.split(" ")[0] not in ("now", "still") else e
    return f"{nm} is {re.sub(r'[. ]+$', '', re.sub(r'\.\s*', ', ', e)).strip(', ')}"


def timed_from_images(scn, s):
    """List IMAGE 2/3/4 as moments the video passes through, on the same clock and length as the Scene 16 video file."""
    import multiclip
    imgs = multiclip.parse_images(scn).get(s["id"], [])
    sec_ = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1])
    old = max([sec_(t.split("-")[1]) for t, _ in s["timeline"]] + [sec_(t.split("-")[1]) for t, _, _ in s["dialogue"]] + [1])
    new = r.fit_length(s)["dur"]
    f = (1.0 if old <= 10 else 10 / old) if new == 10 else new / old
    ts = lambda x: f"0:{min(round(x * f), new):02d}"
    mom = []
    for im in imgs[1:]:
        m = re.match(r"(\d+:\d+)(?:-(\d+:\d+))?", im["head"])
        t = ts(sec_(m.group(1))) + (f"-{ts(sec_(m.group(2)))}" if m.group(2) else "")
        bits = [_short_expr(nm, e) + (", talking" if nm in im["speaking"] else "") for nm, e in im["expr"]]
        if bits:
            mom.append(f"at {t} (IMAGE {im['n']}): " + " and ".join(bits))
    if s.get("_pic") is not None and mom:
        s["_pic"] = dict(s["_pic"], moments=mom)


def build_existing(scenes=("14", "15", "16", "17")):
    """New Grok 1.5 video prompts for scenes whose images are already made (same shots, same ids)."""
    out = HERE / "final_v15"
    out.mkdir(exist_ok=True)
    for scn in scenes:
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.ALL[scn]], scn)
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.add_reactions(shots, scn)], scn)
        pics = pic_info(scn)
        for i, s in enumerate(shots):
            s["_next"] = shots[i + 1] if i + 1 < len(shots) else None
            s["_change"] = r.find_change(scn, s)
            if s["_change"] and s["_change"]["kind"] == "CRYING" and i + 1 < len(shots) and s["_change"]["who"] in shots[i + 1]["who"]:
                shots[i + 1]["_red_eyes"] = s["_change"]["who"]
        txt = [f"SCENE {scn}: {r.SCENES[scn]['title']} - VIDEO PROMPTS ONLY (Grok Imagine 1.5)",
               "For each shot: upload the image you ALREADY MADE for it, set the length on the first line, paste the prompt.\n"]
        for s in shots:
            txt.append("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n" + video_v15(scn, s, made=True) + "\n")
            if r.voice_only(scn, s):
                txt.append("(The voice in this shot is added in CapCut:)\n" + r.capcut_voice(scn, s) + "\n")
        (out / f"Scene_{scn}_VIDEO.txt").write_text("\n".join(txt))
        blocks = []
        for s in shots:
            s["_pic"] = pics.get(s["id"])
            if scn in TIMED_FROM_IMAGES:
                timed_from_images(scn, s)
            b = "=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n" + pro4.video_pro4(scn, s, f"the image you already made for shot {s['id']}", lambda sc, s_, k: pro2.shot_tag(sc, s_, k, who_tag), clean_action) + "\n"
            if r.voice_only(scn, s):
                b += "(The voice in this shot is added in CapCut:)\n" + r.capcut_voice(scn, s) + "\n"
            blocks.append(b)
        write_pro(scn, r.SCENES[scn]["title"].split("|")[0].strip(), blocks)
        print(f"Scene {scn}: {len(shots)} shots")

def build_v3(scenes):
    """PRO v3 (short, action-first Grok prompts). Same shots, ids, order and lengths as before."""
    out = HERE / "final_pro_v3"; out.mkdir(exist_ok=True)
    for scn in scenes:
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.ALL[scn]], scn)
        shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.add_reactions(shots, scn)], scn)
        for i, s in enumerate(shots):
            s["_next"] = shots[i + 1] if i + 1 < len(shots) else None
            s["_change"] = r.find_change(scn, s)
        blocks = []
        for s in shots:
            b = "=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n" + pro3.video_pro3(
                scn, s, f"the image you already made for shot {s['id']}", lambda sc, s_, k: pro2.shot_tag(sc, s_, k, who_tag), clean_action) + "\n"
            if r.voice_only(scn, s):
                b += "(The voice in this shot is added in CapCut:)\n" + r.capcut_voice(scn, s) + "\n"
            blocks.append(b)
        (out / f"Scene_{scn}_VIDEO.txt").write_text(f"SCENE {scn}: {r.SCENES[scn]['title'].split('|')[0].strip()} - VIDEO PROMPTS (Grok) - PRO v3\n"
            "For each shot: upload the image you already made, set the length on the first line, paste the prompt.\n\n" + "\n".join(blocks))
        print(f"Scene {scn}: {len(shots)} shots")

def build_per_picture(scn):
    """One Grok clip per picture (IMAGE 1, 2, 3...) for scenes made from the frozen image files."""
    import multiclip
    shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.ALL[scn]], scn)
    shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.add_reactions(shots, scn)], scn)
    blocks = multiclip.build(scn, shots, lambda sc, s_, k: pro2.shot_tag(sc, s_, k, who_tag), clean_action)
    title = r.SCENES[scn]["title"].split("|")[0].strip()
    (HERE / "final_pro_v4" / f"Scene_{scn}_VIDEO_one_clip_per_picture.txt").write_text(
        f"SCENE {scn}: {title} - VIDEO PROMPTS (Grok) - ONE CLIP PER PICTURE\n"
        "Every shot has IMAGE 1, IMAGE 2, IMAGE 3 (as in your image file). Each picture is the start of its own clip.\n"
        "For each clip: upload the picture named on its first line, set the seconds, sound ON, paste the prompt.\n"
        "In CapCut put the clips of a shot one after another (clip 1, clip 2, clip 3) and trim as the IN CAPCUT line says.\n\n"
        + "\n".join(blocks))
    print(f"Scene {scn}: {len(blocks)} clips")

if __name__ == "__main__":
    if ARGS and ARGS[0] == "perpic":
        for x in ARGS[1:] or ["16"]:
            build_per_picture(x)
        sys.exit()
    if ARGS and ARGS[0] == "v3":
        build_v3(ARGS[1:] or ["14"]); sys.exit()
    if ARGS and ARGS[0] == "existing":
        build_existing(); sys.exit()
    build()
