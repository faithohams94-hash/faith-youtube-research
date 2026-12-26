"""python3 build.py -> script.md, image-prompts.md, video-prompts.md, script.pdf, Busy-Bisi-Film-Book.pdf, index.html"""
import json, html, subprocess, pathlib
import film as f
H = pathlib.Path(__file__).parent
empty = lambda l: " Bisi and her family are not in this picture." if l.get("people") else " No people or characters."
clock = lambda t: f"{t//60}:{t%60:02d}"
shots = [(s, h) for s in f.SCENES for h in s["shots"]]
names = lambda h: ", ".join(f.CHARS[c]["name"] for c in h["cast"])
for l in f.SETTINGS: l["scenes"] = ", ".join(str(s["n"]) for s in f.SCENES if any(h["loc"] == l["id"] for h in s["shots"]))
loc = lambda h: next(l for l in f.SETTINGS if l["id"] == h["loc"])
refs = lambda h: h["attach"] if h.get("attach") else "Start with " + h["loc"] + " (" + loc(h)["name"] + "), then " + h["refs"]

desc = f"""No time to exercise? Same. So I use the kettle.

Meet Bisi: working mum of two, full-time job, cold tea, and never a matching pair of socks. She doesn't have an hour for the gym, so she steals minutes while the kettle boils.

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
m += ["\n### Your workout timer (top right corner)\n"] + [f"- **{a}:** {b}" for a, b in f.TIMER]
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
for l in f.SETTINGS: m.append(f"### {l['id']} · {l['name']}\n\nUsed in scenes {l['scenes']}. {l['use']}\n\n```\n{l['p']}{empty(l)}\n\n{f.SET_STYLE}\n```\n")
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
 sets=[dict(id=l["id"], name=l["name"], scenes=l["scenes"], use=l["use"], p=l["p"]+empty(l)+"\n\n"+f.SET_STYLE) for l in f.SETTINGS],
 scenes=[dict(n=s["n"], t=s["title"], why=s["why"], a=s["start"], b=s["end"], shots=[dict(id=h["id"], t=h["t"], d=h["d"], a=h["start"], cast=h["cast"], loc=loc(h)["name"], refs=refs(h),
   voice=h["voice"], screen=h["screen"], sound=h["sound"], act=h["act"], note=h.get("note",""), rep=(h["rnd"]+", "+h["reps"].lower()) if h.get("rnd") else "", img=f.img_prompt(h), vid=f.vid_prompt(h)) for h in s["shots"]]) for s in f.SCENES],
 voices=[[w, ls] for w, ls in voices.items()], dec=f.DECISIONS, fast=f.FASTCUT, timer=f.TIMER, steps=f.STEPS, thumb=f.THUMB, desc=desc)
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

# Full book PDF: everything on the page, prompts printed in full
pr = lambda label, t: f"<div class=p><b>{label}</b><pre>{e(t)}</pre></div>"
k = [f"<header><h1>Busy Bisi film book</h1><p>{e(f.TITLE)}</p><p>6 minutes · 9 scenes · {len(shots)} shots · every image and video prompt</p></header>"]
toc = [("check","Check first"),("steps","How to make it"),("cast","Characters"),("sets","Settings")] + [(f"s{s['n']}", f"Scene {s['n']}: {s['title']}") for s in f.SCENES] + [("voice","Voice lines"),("upload","Upload")]
k.append("<div class=toc>" + "".join(f"<a href='#{i}'>{e(t)}</a>" for i, t in toc) + "</div>")
k.append("<h2 id=check>Check first</h2>" + "".join(f"<article><h3>{e(a)}</h3><p>{e(x)}</p></article>" for a, x in f.DECISIONS))
k.append("<article><h3>The fast cut: she shouts at 0:04</h3>" + "".join(f"<p><b>{e(a)}</b> {e(x)}</p>" for a, x in f.FASTCUT) + "</article>")
k.append("<article><h3>Your workout timer (top right corner)</h3>" + "".join(f"<p><b>{e(a)}</b> {e(x)}</p>" for a, x in f.TIMER) + "</article>")
k.append("<h2 id=steps>How to make it</h2><ol>" + "".join(f"<li><b>{e(a)}.</b> {e(x)}</li>" for a, x in f.STEPS) + "</ol>")
k.append("<h2 id=cast class=n>Characters</h2>" + "".join(f"<article><h3><b>{c['id']}</b> {e(c['name'])}</h3><p class=m>Attach: {e(c['attach'])}</p>{pr('Image prompt', c['p'])}</article>" for c in D["sheets"]))
k.append("<h2 id=sets class=n>Settings</h2>" + "".join(f"<article><h3><b>{c['id']}</b> {e(c['name'])}</h3><p class=m>Used in scenes {c['scenes']}. {e(c['use'])}</p>{pr('Image prompt', c['p'])}</article>" for c in D["sets"]))
for s in f.SCENES:
    k.append(f"<h2 id=s{s['n']} class=n>Scene {s['n']}: {e(s['title'])}<small>{clock(s['start'])} to {clock(s['end'])}</small></h2><p class=w>{e(s['why'])}</p>")
    for h in s["shots"]:
        rows = [("Characters", names(h)), ("Setting", loc(h)["name"]), ("Attach", refs(h)), ("Workout", f"{h['rnd']}, {h['reps'].lower()}" if h.get("rnd") else ""), ("On screen", h["screen"]), ("Sound", h["sound"]), ("Note", h.get("note", ""))]
        k.append(f"<section class=shot><article><h3><b>{h['id']}</b> {e(h['t'])}<small>{clock(h['start'])} · {h['d']}s</small></h3><p>{e(h['act'])}</p>"
          + "".join(f"<blockquote><b>{e(w)}</b> {e(l)}</blockquote>" for w, l in h["voice"])
          + "".join(f"<p class=m><b>{a}:</b> {e(x)}</p>" for a, x in rows if x) + "</article>" + pr("Image prompt", f.img_prompt(h)) + pr("Video prompt", f.vid_prompt(h)) + "</section>")
k.append("<h2 id=voice class=n>Voice lines</h2>" + "".join(f"<h3>{e(w)}</h3>" + "".join(f"<p><b>{i}</b> {e(l)}</p>" for i, l in ls) for w, ls in voices.items()))
k.append("<h2 id=upload class=n>Upload</h2><h3>Thumbnail</h3><p class=m>Attach: C1, C3, C4</p>" + pr("Image prompt", f.THUMB) + "<h3>YouTube description</h3>" + pr("Description", desc))
css2 = css + """.n{break-before:page;margin-top:0}h3{break-after:avoid;margin-top:12px}.toc{columns:2;margin:0 0 10px}.toc a{display:block;color:#0c6f66;font-weight:600;padding:3px 0}.shot{break-inside:avoid;border-top:1px solid #d9dce6;margin-bottom:16px}article{margin-bottom:8px}.p{break-inside:avoid;background:#e8f5f2;border-radius:8px;padding:9px 13px;margin:7px 0}.p>b{color:#0c6f66;font-size:9.5pt}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:9pt/1.45 Inter,sans-serif;margin:3px 0 0}li{margin-bottom:7px}"""
tmp.write_text(f"<!DOCTYPE html><html lang=en><meta charset=utf-8><title>Busy Bisi film book</title><style>{css2}</style>" + "".join(k))
foot = "<div style='font:8px sans-serif;width:100%;text-align:center;color:#555'><span class=pageNumber></span></div>"
subprocess.run(["node", "-e", f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.pdf({{path:'{H}/Busy-Bisi-Film-Book.pdf',printBackground:true,preferCSSPageSize:true,outline:true,tagged:true,displayHeaderFooter:true,headerTemplate:'<i></i>',footerTemplate:{json.dumps(foot)}}});await b.close()}})()"], check=True)
