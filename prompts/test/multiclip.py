"""Multi-picture video prompts (Scenes 14-16, whose images come from the frozen image files).

In those image files each shot has IMAGE 1 (start picture) plus IMAGE 2, IMAGE 3 and sometimes IMAGE 4
for later moments (for example 'IMAGE 2 - 0:04-0:05: a reaction'). Each picture is the first frame of its own
Grok clip. This module splits every shot into one clip per picture:
  - clip k covers the shot's time from its picture's start to the next picture's start;
  - a spoken line goes to the clip whose picture shows the speaker talking ('Mouth open mid-word'),
    otherwise to the clip where the line starts, and it is always kept whole (lip-sync never breaks mid-line);
  - each clip prompt is written by pro4 (voice, accent, emotion, timed face and body, locks) and describes
    exactly what that picture shows at 0:00.
The shots, ids and order are unchanged.
"""
import re
from pathlib import Path
import render_all as r
import pro4

HERE = Path(__file__).parent
IMG_DIR = HERE / "frozen" / "final_images"   # where the image files the user used are read from


def _s(m, s_):
    return int(m) * 60 + int(s_)


def parse_images(scn):
    """Read IMAGE n (Scenes 12-16 layout) or PICTURE n (Scene 17+ layout) blocks for every shot."""
    f = IMG_DIR / f"Scene_{scn}_IMAGES.txt"
    if not f.exists():
        return {}
    out = {}
    parts = re.split(r"={70}\nSHOT (\S+) \|[^\n]*\n={70}\n", f.read_text())
    for i in range(1, len(parts), 2):
        sid, body = parts[i], parts[i + 1]
        blocks = re.split(r"^\[(IMAGE|PICTURE) (\d+) - ([^\]]*)\]\n", body, flags=re.M)
        imgs = []
        for j in range(1, len(blocks), 4):
            word, n, head, txt = blocks[j], int(blocks[j + 1]), blocks[j + 2], blocks[j + 3]
            m = re.search(r"(\d+):(\d+)", head)
            start = _s(m.group(1), m.group(2)) if (m and n > 1) else 0
            fr = re.search(r"^\s*(?:- CAMERA|FRAMING): (.+)$", txt, re.M)
            po = re.search(r"^\s*-? ?(?:POSITIONS|WHERE EVERYONE IS[^:]*): (.+)$", txt, re.M)
            mom = re.search(r"in this moment \(([^)]*)\)", txt)
            inpic = re.search(r"IN THE PICTURE: (.+)$", txt, re.M)
            ftxt = txt.split("FACES, BODIES AND HANDS:")[1] if "FACES, BODIES AND HANDS:" in txt else txt
            ftxt = ftxt.split("Keep everything from THE SAME SCENE")[0]
            expr = re.findall(r"^\s+- ([A-Z][A-Z .']+): (.+)$", ftxt, re.M)
            expr = [(nm, e) for nm, e in expr if not e.startswith("an adult") and not e.startswith("an elderly") and nm.strip() not in ("PLACE", "LIGHT", "CAMERA", "IN THE PICTURE")]
            alt = re.search(r"except ([A-Z][A-Z .']+)'s expression: ([^.]+)\.", txt)
            if alt:
                expr = [(alt.group(1), alt.group(2))]
            speaking = [nm.strip() for nm, e in expr if "Mouth open" in e]
            hs = re.search(r"- ([A-Z][A-Z .']+?) speaking", head)   # e.g. 'CLOSE SHOT - IRETI speaking'
            if hs and hs.group(1).strip() not in speaking:
                speaking.append(hs.group(1).strip())
            imgs.append({"n": n, "word": word, "start": start, "head": head, "frame": fr.group(1).strip() if fr else None,
                         "pos": po.group(1).strip() if po else None, "moment": mom.group(1) if mom else None,
                         "inpic": [x.strip() for x in inpic.group(1).rstrip(".").split(",")] if inpic else None,
                         "expr": [(nm.strip(), re.sub(r"\s*Mouth (closed|open mid-word, speaking)\.?", "", e).strip()) for nm, e in expr],
                         "speaking": speaking})
        out[sid] = imgs
    return out


def _ts(x):
    return f"{x // 60}:{x % 60:02d}"


def clips_for(scn, s, imgs):
    """Split one shot into one sub-shot per picture."""
    base = imgs[0]
    # pictures at the same second: keep the first, mention the other as an alternative
    uniq, alts, other_angles = [], {}, []
    for im in sorted(imgs, key=lambda x: (x["start"], x["n"])):
        if uniq and im["start"] == uniq[-1]["start"] and not (im["frame"] and im["frame"] != uniq[-1]["frame"]
                                                            and not im["frame"].lower().startswith("the same framing")):
            alts.setdefault(uniq[-1]["n"], []).append(im["n"])
            continue
        if uniq and im["start"] == uniq[-1]["start"]:
            im = dict(im, other_angle=uniq[-1]["n"], start=uniq[-1]["start"])
            other_angles.append(im)
            continue
        uniq.append(im)
    end = max([_s(*t.split("-")[1].split(":")) for t, _ in s["timeline"]] + [10])
    wins = [(im, im["start"], (uniq[i + 1]["start"] if i + 1 < len(uniq) else end)) for i, im in enumerate(uniq)]
    sec = lambda t: _s(*t.split(":"))
    lines = [(sec(t.split("-")[0]), sec(t.split("-")[1]), o, l) for t, o, l in s["dialogue"]]
    owner = {}
    for x, y, o, l in lines:
        k = r.parse_owner(o)[1]
        lab = pro4.label(k) if k in r.C else None
        home = next((i for i, (im, a, b) in enumerate(wins) if a <= x < b), 0)
        talk = [i for i, (im, a, b) in enumerate(wins) if lab and lab in im["speaking"] and a < y and b > x]
        shows = [i for i, (im, a, b) in enumerate(wins) if lab and (not im["inpic"] or lab in im["inpic"]) and a < y and b > x]
        shows_any = [i for i, (im, a, b) in enumerate(wins) if lab and im["inpic"] and lab in im["inpic"]]
        talk_any = [i for i, (im, a, b) in enumerate(wins) if lab and lab in im["speaking"]]
        if talk:
            owner[(x, l)] = talk[0]
        elif home in shows or not wins[home][0]["inpic"] or (lab and lab in (wins[home][0]["inpic"] or [])):
            owner[(x, l)] = home
        elif shows:
            owner[(x, l)] = shows[0]
        elif talk_any:
            owner[(x, l)] = min(talk_any, key=lambda i: abs(i - home))
        elif shows_any:
            owner[(x, l)] = min(shows_any, key=lambda i: abs(i - home))
        else:
            owner[(x, l)] = home
    def make(im, a, b, my_lines):
        shift = min([a] + [x for x, _, _, _ in my_lines])
        tl = []
        for t, act in s["timeline"]:
            x, y = sec(t.split("-")[0]), sec(t.split("-")[1])
            if a <= x < b:
                tl.append((f"{_ts(x - a)}-{_ts(max(y, x + 1) - a if y <= b else b - a)}", act))
        dl = []
        for x, y, o, l in my_lines:
            dl.append((f"{_ts(max(0, x - a) if x >= a else 0)}-{_ts((y - x) + (max(0, x - a) if x >= a else 0))}", o, l))
        if not dl:  # nobody talks in this clip: 'listens' becomes a quiet look
            tl = [(t, re.sub(r"^(She|He) listens\.?$", lambda m: f"{m.group(1)} looks at {'him' if m.group(1) == 'She' else 'her'} quietly, thinking about what was said", act)) for t, act in tl]
        if not tl and not dl:
            tl = [("0:00-0:02", "Everyone holds the moment, breathing naturally.")]
        frame = (im["frame"] or base["frame"] or "") if im["n"] > 1 else (base["frame"] or "")
        if im["n"] > 1 and frame.lower().startswith("the same framing as the shot") and base["frame"]:
            frame = base["frame"].rstrip(".") + " (the same framing as the first picture, a moment later)."
        who2 = [k for k in s["who"] if not im["inpic"] or pro4.label(k) in im["inpic"]] or s["who"]
        if im["n"] > 1:
            ex = "; ".join(f"{nm}: {e.rstrip('. ')}" for nm, e in im["expr"])
            frame = (frame + " " if frame else "") + (f"In this picture: {ex}." if ex else "")
            if im["speaking"]:
                frame += f" ({', '.join(im['speaking'])} is caught mid-word, about to speak.)"
        ends = [_s(*t.split("-")[1].split(":")) for t, _ in tl] + [_s(*t.split("-")[1].split(":")) for t, _, _ in dl]
        need = max(ends + [1]) + (1 if dl else 0)
        dur = 6 if need <= 6 else 10 if need <= 10 else 12
        pos = base["pos"]
        if pos and im["inpic"] and not all(pro4.label(k) in pos.upper() or r.name(k).upper() in pos.upper() or r._short(k).upper() in pos.upper() for k in who2):
            pos = None   # the image file's place line talks about someone else
        s2 = dict(s, who=who2, _who_all=s["who"], timeline=tl, dialogue=dl, _change=None, _prev=None, _nofit=True, dur=dur,
                  _pic={"frame": frame.strip(), "pos": pos})
        return (im, alts.get(im["n"], []), b - a, s2)
    out = []
    for i, (im, a, b) in enumerate(wins):
        out.append(make(im, a, b, [(x, y, o, l) for x, y, o, l in lines if owner[(x, l)] == i]))
        for oa in [o for o in other_angles if o["other_angle"] == im["n"]]:
            mine = [(x, y, o, l) for x, y, o, l in lines if owner[(x, l)] == i]
            shown = [q for q in mine if not oa["inpic"] or (r.parse_owner(q[2])[1] in r.C and pro4.label(r.parse_owner(q[2])[1]) in oa["inpic"])]
            out.append(make(oa, a, b, shown))
    return out


def build(scn, shots, shot_tag, clean_action):
    imgs_all = parse_images(scn)
    blocks = []
    for s in shots:
        imgs = imgs_all.get(s["id"])
        if not imgs:
            continue
        parts = clips_for(scn, s, imgs)
        for (im, alts, keep, s2) in parts:
            hdr = (f"SHOT {s['id']} | {s['title']} | CLIP {parts.index((im, alts, keep, s2)) + 1} of {len(parts)}"
                   f" - from {im['word']} {im['n']}" + (f" (or {im['word']} {', '.join(map(str, alts))})" if alts else "")
                   + (f" - ANOTHER CAMERA ANGLE of the same moment as {im['word']} {im['other_angle']}: use one of the two" if im.get("other_angle") else ""))
            body = pro4.video_pro4(scn, s2, f"{im['word']} {im['n']} of shot {s['id']}" + (f" (or {im['word']} {alts[0]})" if alts else ""),
                                   shot_tag, clean_action)
            tip = f"IN CAPCUT: this moment is about {keep} second{'s' if keep != 1 else ''} of the shot; keep the best {max(keep, 2)}-{max(keep, 2) + 2} seconds."
            if im.get("other_angle"):
                tip = (f"IN CAPCUT: this is the same moment as {im['word']} {im['other_angle']}'s clip, from another camera angle. "
                       "Use whichever looks better, or cut between the two on the same line.")
            elif "REACTION DURING" in im["head"] and not s2["dialogue"]:
                tip = (f"IN CAPCUT: a reaction cutaway. Lay it over clip 1 at about {_ts(im['start'])}, while the other person is still talking; "
                       "keep clip 1's sound and mute this clip.")
            elif s2["dialogue"]:
                tip = "IN CAPCUT: keep the whole spoken line; trim the silent part after it."
            blocks.append("=" * 70 + f"\n{hdr}\n" + "=" * 70 + f"\n{tip}\n{body}\n")
    return blocks
