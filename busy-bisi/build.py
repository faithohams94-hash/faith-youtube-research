"""python3 build.py -> script.md, image-prompts.md, video-prompts.md, script.pdf, index.html"""
import json, html, subprocess, pathlib
import film as f
H = pathlib.Path(__file__).parent
clock = lambda t: f"{t//60}:{t%60:02d}"
shots = [(s, h) for s in f.SCENES for h in s["shots"]]
names = lambda h: ", ".join(f.CHARS[c]["name"] for c in h["cast"])
loc = lambda h: next(l for l in f.SETTINGS if l["id"] == h["loc"])
refs = lambda h: "Start with " + h["loc"] + " (" + loc(h)["name"] + "), then " + h["refs"]

desc = f"""No time to exercise? Same. So I use the kettle.

Meet Bisi: working mum of four, full-time job, cold tea, and never a matching pair of socks. She doesn't have an hour for the gym, so she steals minutes while the kettle boils.

In this video: the kettle squat, how to do it properly, a 3-round follow-along workout, and what Bisi noticed on Day 1, Week 1 and Week 4.

No diets. No guilt. Just stolen minutes.

""" + "\n".join(f"{clock(s['start'])} {s['title']}" for s in f.SCENES) + """

This video is for general fitness information. If anything hurts, stop. If you have a health condition, an injury or have had a baby recently, check with your GP first.

Welcome to the Odd Socks Club. New videos every [your upload days].

Oya, Mama, Move!

#BusyBisi #BusyMomWorkout #KitchenWorkout #OddSocksClub"""

voices = {}
for s, h in shots:
    for w, l in h["voice"]: voices.setdefault(w, []).append((h["id"], l))

m = [f"# Busy Bisi: Opening Film Script\n\n**{f.TITLE}**\n\n6:00 · 16:9 · 9 scenes · {len(shots)} shots\n\n## Please check first\n"]
m += [f"- **{a}** {b}" for a, b in f.DECISIONS]
m += ["\n### Fast cut\n"] + [f"- {a}: {b}" for a, b in f.FASTCUT]
for s in f.SCENES:
    m.append(f"\n## Scene {s['n']}: {s['title']} ({clock(s['start'])} to {clock(s['end'])})\n\n*{s['why']}*")
    for h in s["shots"]:
        m.append(f"\n### {h['id']} · {h['t']} ({clock(h['start'])}, {h['d']}s)\n")
        if h.get("rnd"): m.append(f"- **Workout:** {h['rnd']}, {h['reps'].lower()}")
        m.append(f"- **Characters:** {names(h)}\n- **Setting:** {loc(h)['name']}\n- **Action:** {h['act']}")
        m += [f"- **{w}:** \"{l}\"" for w, l in h["voice"]]
        if h["screen"]: m.append(f"- **On screen:** {h['screen']}")
        m.append(f"- **Sound:** {h['sound']}")
        if h.get("note"): m.append(f"- **Note:** {h['note']}")
m.append("\n## Mary's recording list\n")
for w, ls in voices.items():
    m.append(f"\n### {w}\n"); m += [f"- [ ] {i}: \"{l}\"" for i, l in ls]
m.append("\n## YouTube description\n\n```\n" + desc + "\n```")
(H/"script.md").write_text("\n".join(m) + "\n")

m = ["# Busy Bisi: Image Prompts\n\nMake them in order: characters, settings, then start frames.\n\n## Characters\n"]
for c in f.SHEETS: m.append(f"### {c['id']} · {c['name']}\n\nAttach: {c['attach']}\n\n```\n{c['p']}\n\n{f.IMG_STYLE}\n```\n")
m.append("## Settings\n")
for l in f.SETTINGS: m.append(f"### {l['id']} · {l['name']}\n\nUsed in scenes {l['scenes']}. {l['use']}\n\n```\n{l['p']} No people or characters.\n\n{f.IMG_STYLE}\n```\n")
m.append("## Start frames\n")
for s, h in shots: m.append(f"### {h['id']} · {h['t']}\n\nCharacters: {names(h)}. Attach: {refs(h)}\n\n```\n{f.img_prompt(h)}\n```\n")
m.append("## Thumbnail\n\nAttach: C1, C3, C4\n\n```\n" + f.THUMB + "\n```\n")
(H/"image-prompts.md").write_text("\n".join(m))

m = ["# Busy Bisi: Video Prompts\n\nUpload the start frame first so it becomes @Image1.\n"]
for s, h in shots:
    m.append(f"## {h['id']} · {h['t']} ({h['d']}s in the edit)\n\nCharacters: {names(h)}\n\n```\n{f.vid_prompt(h)}\n```\n" + (f"\nNote: {h['note']}\n" if h.get("note") else ""))
(H/"video-prompts.md").write_text("\n".join(m))

D = dict(chars=[dict(k=k, name=c["name"], role=c["role"]) for k, c in f.CHARS.items()],
 sheets=[dict(id=c["id"], name=c["name"], attach=c["attach"], p=c["p"]+"\n\n"+f.IMG_STYLE) for c in f.SHEETS],
 sets=[dict(id=l["id"], name=l["name"], scenes=l["scenes"], use=l["use"], p=l["p"]+" No people or characters.\n\n"+f.IMG_STYLE) for l in f.SETTINGS],
 scenes=[dict(n=s["n"], t=s["title"], why=s["why"], a=s["start"], b=s["end"], shots=[dict(id=h["id"], t=h["t"], d=h["d"], a=h["start"], cast=h["cast"], loc=loc(h)["name"], refs=refs(h),
   voice=h["voice"], screen=h["screen"], sound=h["sound"], act=h["act"], note=h.get("note",""), rep=(h["rnd"]+", "+h["reps"].lower()) if h.get("rnd") else "", img=f.img_prompt(h), vid=f.vid_prompt(h)) for h in s["shots"]]) for s in f.SCENES],
 voices=[[w, ls] for w, ls in voices.items()], dec=f.DECISIONS, fast=f.FASTCUT, steps=f.STEPS, thumb=f.THUMB, desc=desc)
page = (H/"page.html").read_text().replace("/*DATA*/null", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))
(H/"index.html").write_text(page)

e = html.escape
b = [f"<header><h1>Busy Bisi</h1><p>{e(f.TITLE)}</p><p>Opening film script · 6 minutes · 9 scenes</p></header>"]
for s in f.SCENES:
    b.append(f"<section><h2>Scene {s['n']}: {e(s['title'])}<small>{clock(s['start'])} to {clock(s['end'])}</small></h2><p class=w>{e(s['why'])}</p>")
    for h in s["shots"]:
        b.append(f"<article><h3><b>{h['id']}</b> {e(h['t'])}<small>{clock(h['start'])} · {h['d']}s · {e(names(h))}</small></h3><p>{e(h['act'])}</p>"
          + "".join(f"<blockquote><b>{e(w)}</b> {e(l)}</blockquote>" for w, l in h["voice"])
          + (f"<p class=m><b>On screen</b> {e(h['screen'])}</p>" if h["screen"] else "") + f"<p class=m><b>Sound</b> {e(h['sound'])}</p></article>")
    b.append("</section>")
css = """@page{size:A4;margin:16mm 15mm}body{font:10.5pt/1.5 Inter,sans-serif;color:#23263d;margin:0;-webkit-print-color-adjust:exact}header{background:#ff6f59;color:#23263d;padding:22px 26px;border-radius:12px;margin-bottom:18px}h1{font-size:34pt;margin:0;line-height:1}header p{margin:8px 0 0}
h2{color:#0c6f66;font-size:17pt;margin:22px 0 4px;border-bottom:3px solid #f2b93b;padding-bottom:5px;break-after:avoid}small{font-size:9pt;font-weight:500;color:#565a75;margin-left:10px}.w{font-style:italic;margin:4px 0 8px;break-after:avoid}article{break-inside:avoid;margin:0 0 13px}h3{font-size:11.5pt;margin:0 0 2px}h3 b{color:#c23a25;margin-right:4px}p{margin:2px 0}blockquote{margin:5px 0;background:#fff0e2;padding:6px 12px;border-radius:6px}blockquote b{color:#0c6f66;margin-right:6px}.m{font-size:9pt;color:#565a75}"""
tmp = pathlib.Path("/tmp/claude-0/s/522348570174/scratchpad/print.html")
tmp.write_text(f"<!DOCTYPE html><meta charset=utf-8><style>{css}</style>" + "".join(b))
subprocess.run(["node", "-e", f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.pdf({{path:'{H}/script.pdf',printBackground:true,preferCSSPageSize:true}});await b.close()}})()"], check=True)
