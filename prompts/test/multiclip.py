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


def _s(m, s_):
    return int(m) * 60 + int(s_)


def parse_images(scn):
    f = HERE / "frozen" / "final_images" / f"Scene_{scn}_IMAGES.txt"
    out = {}
    parts = re.split(r"={70}\nSHOT (\S+) \|[^\n]*\n={70}\n", f.read_text())
    for i in range(1, len(parts), 2):
        sid, body = parts[i], parts[i + 1]
        blocks = re.split(r"^\[IMAGE (\d+) - ([^\]]*)\]\n", body, flags=re.M)
        imgs = []
        for j in range(1, len(blocks), 3):
            n, head, txt = int(blocks[j]), blocks[j + 1], blocks[j + 2]
            m = re.match(r"(\d+):(\d+)(?:-(\d+):(\d+))?", head)
            start = _s(m.group(1), m.group(2)) if m else 0
            fr = re.search(r"^(?:- CAMERA|FRAMING): (.+)$", txt, re.M)
            po = re.search(r"^-? ?POSITIONS: (.+)$", txt, re.M)
            mom = re.search(r"in this moment \(([^)]*)\)", txt)
            expr = re.findall(r"^\s+- ([A-Z][A-Z .']+): (.+)$", txt, re.M)
            alt = re.search(r"except ([A-Z][A-Z .']+)'s expression: ([^.]+)\.", txt)
            if alt:
                expr = [(alt.group(1), alt.group(2))]
            speaking = [nm.strip() for nm, e in expr if "Mouth open" in e]
            imgs.append({"n": n, "start": start, "head": head, "frame": fr.group(1).strip() if fr else None,
                         "pos": po.group(1).strip() if po else None, "moment": mom.group(1) if mom else None,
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
    uniq, alts = [], {}
    for im in sorted(imgs, key=lambda x: (x["start"], x["n"])):
        if uniq and im["start"] == uniq[-1]["start"]:
            alts.setdefault(uniq[-1]["n"], []).append(im["n"])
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
        owner[(x, l)] = talk[0] if talk else home
    out = []
    for i, (im, a, b) in enumerate(wins):
        my_lines = [(x, y, o, l) for x, y, o, l in lines if owner[(x, l)] == i]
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
        frame = base["frame"] or ""
        if im["n"] > 1:
            ex = "; ".join(f"{nm}: {e.rstrip('. ')}" for nm, e in im["expr"])
            frame = (frame + " " if frame else "") + (f"In this picture: {ex}." if ex else "")
            if im["speaking"]:
                frame += f" ({', '.join(im['speaking'])} is caught mid-word, about to speak.)"
        ends = [_s(*t.split("-")[1].split(":")) for t, _ in tl] + [_s(*t.split("-")[1].split(":")) for t, _, _ in dl]
        need = max(ends + [1]) + (1 if dl else 0)
        dur = 6 if need <= 6 else 10 if need <= 10 else 12
        s2 = dict(s, timeline=tl, dialogue=dl, _change=None, _prev=None, _nofit=True, dur=dur,
                  _pic={"frame": frame.strip(), "pos": base["pos"]})
        out.append((im, alts.get(im["n"], []), b - a, s2))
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
                   f" - from IMAGE {im['n']}" + (f" (or IMAGE {', '.join(map(str, alts))})" if alts else ""))
            body = pro4.video_pro4(scn, s2, f"IMAGE {im['n']} of shot {s['id']}" + (f" (or IMAGE {alts[0]})" if alts else ""),
                                   shot_tag, clean_action)
            tip = f"IN CAPCUT: this moment is about {keep} second{'s' if keep != 1 else ''} of the shot; keep the best {max(keep, 2)}-{max(keep, 2) + 2} seconds."
            if s2["dialogue"]:
                tip = "IN CAPCUT: keep the whole spoken line; trim the silent part after it."
            blocks.append("=" * 70 + f"\n{hdr}\n" + "=" * 70 + f"\n{tip}\n{body}\n")
    return blocks
