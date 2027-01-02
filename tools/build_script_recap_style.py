#!/usr/bin/env python3
"""Render a dialogue script (scenes.json + script.md) in the plain Somber Journal
"movie recap" PDF look: dark title card, how-to box, time badges, plain paragraphs,
gold ON SCREEN boxes.

Usage: build_script_recap_style.py script.md scenes.json out.html "Title" "Kicker" "Subtitle" [characters.md]
"""
import sys, re, json, html

script, scenes_p, out, title, kicker, sub = sys.argv[1:7]
chars_p = sys.argv[7] if len(sys.argv) > 7 else None
scenes = json.load(open(scenes_p, encoding='utf-8'))
md = open(script, encoding='utf-8').read()

# act headings before each scene
acts = {}
cur = None
for ln in md.split('\n'):
    m = re.match(r'^## (ACT [^\n]+)$', ln)
    if m:
        cur = m.group(1)
        continue
    m = re.match(r'^## SCENE (\d+)', ln)
    if m and cur:
        acts[int(m.group(1))] = cur
        cur = None

E = html.escape

def inline(t):
    t = E(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
    return t

def chips(t):
    return '<div class="os"><span class="lab">ON SCREEN</span><span class="chip">' + E(t) + '</span></div>'

spoken = 0
body = []
toc = []
for sc in scenes:
    n = sc['n']
    if n in acts:
        a = acts[n]
        body.append(f'<div class="act">{E(a)}</div>')
        toc.append(f'<li class="ta">{E(a)}</li>')
    tm = sc.get('time', '').replace('–', ' – ')
    toc.append(f'<li><a href="#sc{n}"><span class="tt">{E(sc.get("time","").split("–")[0].split(" ")[0])}</span>Scene {n}: {E(sc["title"].title())}</a></li>')
    h = [f'<section id="sc{n}"><h2><span class="badge">{E(tm)}</span>SCENE {n}: {E(sc["title"])}</h2>']
    if sc.get('slug'):
        h.append(f'<div class="slug">{E(sc["slug"])}</div>')
    for it in sc['items']:
        k = it['k']
        if k == 'act':
            t = it['t']
            if t.startswith('CONTEXT'):
                h.append('<div class="box ctx"><span class="lab">CONTEXT FOR THE EDITOR</span>' + inline(re.sub(r'^CONTEXT\s*[—-]\s*', '', t)) + '</div>')
            elif t.startswith('MEMORY'):
                m2 = re.match(r'^(MEMORY[^—]*?)\s*[—-]\s*(.*)$', t)
                lab, rest = (m2.group(1), m2.group(2)) if m2 else ('MEMORY', t)
                h.append('<div class="box mem"><span class="lab">' + E(lab.upper()) + '</span>' + inline(rest) + '</div>')
            elif t.startswith('POST-ACTION'):
                h.append('<div class="box post"><span class="lab">POST-ACTION</span>' + inline(re.sub(r'^POST-ACTION\s*[—-]\s*', '', t)) + '</div>')
            elif t.startswith('TRANSITION'):
                h.append('<div class="box trans"><span class="lab">TRANSITION · NEXT SCENE</span>' + inline(re.sub(r'^TRANSITION\s*→\s*', '', t)) + '</div>')
            else:
                h.append(f'<p class="action">{inline(t)}</p>')
        elif k == 'line':
            txt = ''
            for s in it['segs']:
                if 's' in s:
                    txt += E(s['s']) + ' '
                    spoken += len(re.findall(r"[A-Za-z0-9']+", s['s']))
                else:
                    txt += f'<span class="dir">({E(s["d"])})</span> '
            tag = f' <span class="tag">({E(it["tag"])})</span>' if it.get('tag') else ''
            h.append(f'<p class="ln"><b class="who">{E(it["who"])}{tag}:</b> {txt.strip()}</p>')
        elif k == 'aa':
            t = re.sub(r'^After action\.\s*', '', it['t'])
            t = E(t).replace('Lip-sync:', '<b>Lip-sync:</b>').replace('Body', '<b>Body</b>', 1)
            h.append(f'<div class="aa">↳ {t}</div>')
        elif k in ('title',):
            h.append(chips('TITLE: ' + it['t']))
        elif k == 'card':
            h.append(chips(it['t']))
        elif k == 'end':
            h.append('<div class="end">THE END</div>')
    h.append('</section>')
    body.append(''.join(h))

chars_html = ''
if chars_p:
    cm = open(chars_p, encoding='utf-8').read()
    out_c = ['<section class="chars"><h2><span class="badge">CAST</span>CHARACTERS &amp; IMAGE PROMPTS</h2>']
    for ln in cm.split('\n'):
        s = ln.strip()
        if not s or s == '---' or s.startswith('# '):
            continue
        if s.startswith('## '):
            out_c.append(f'<h3>{E(s[3:])}</h3>')
        elif s.startswith('### '):
            out_c.append(f'<h4>{E(s[4:])}</h4>')
        elif s.startswith('**Image prompt'):
            m = re.match(r'\*\*(Image prompt[^*]*?):\*\*\s*(.*)', s)
            out_c.append(f'<div class="os ip"><span class="lab">{E(m.group(1).upper())}</span><div>{E(m.group(2))}</div></div>')
        elif s.startswith('- '):
            out_c.append(f'<p class="li">• {inline(s[2:])}</p>')
        else:
            out_c.append(f'<p>{inline(s)}</p>')
    out_c.append('</section>')
    chars_html = ''.join(out_c)

css = """
@page{size:A4;margin:16mm 17mm 18mm}
body{font-family:'DejaVu Serif',Georgia,serif;color:#1c1f1e;font-size:10.4pt;line-height:1.55;background:#fff;margin:0}
.card{background:#0f1513;color:#f3efe6;border-radius:3mm;padding:7mm 8mm 6mm;margin-bottom:5mm}
.card .k{font-family:'DejaVu Sans',sans-serif;color:#e0b13a;font-size:7.4pt;font-weight:700;letter-spacing:.25em;text-transform:uppercase}
.card h1{font-size:21pt;line-height:1.15;margin:3mm 0 3mm;color:#fff}
.card .sub{font-family:'DejaVu Sans',sans-serif;font-size:7.8pt;color:#a9b0ab}
.how{border:1px solid #ddd8cc;border-radius:2mm;padding:3mm 4mm;font-family:'DejaVu Sans',sans-serif;font-size:7.8pt;color:#444;line-height:1.6;margin-bottom:5mm}
h3.ct{font-family:'DejaVu Sans',sans-serif;font-size:9pt;letter-spacing:.12em;border-bottom:1.4px solid #e0b13a;padding-bottom:1.5mm;margin:2mm 0 3mm}
.toc{font-family:'DejaVu Sans',sans-serif;font-size:8.2pt;margin:0 0 4mm;padding:0;list-style:none}
.toc li{margin:0 0 1.1mm}
.toc li.ta{font-weight:800;color:#a07a1c;letter-spacing:.08em;font-size:7.4pt;margin-top:2.5mm}
.toc a{color:#1c1f1e;text-decoration:none}
.toc .tt{display:inline-block;width:12mm;color:#8a6d2c;font-weight:700}
section{margin-top:7mm}
.act{background:#0f1513;color:#e0b13a;font-family:'DejaVu Sans',sans-serif;font-weight:800;letter-spacing:.14em;font-size:8.6pt;padding:3mm 4mm;border-radius:2mm;margin:9mm 0 2mm;page-break-after:avoid}
h2{font-family:'DejaVu Sans',sans-serif;font-size:10.5pt;font-weight:800;border-bottom:1.4px solid #e0b13a;padding-bottom:2mm;margin:0 0 2mm;page-break-after:avoid}
.badge{background:#0f1513;color:#e0b13a;font-size:7.6pt;padding:.8mm 2mm;border-radius:1.2mm;margin-right:2.5mm;font-weight:700;vertical-align:1px}
.slug{font-family:'DejaVu Sans',sans-serif;font-size:7.6pt;color:#7a736a;letter-spacing:.04em;margin:0 0 3.5mm;page-break-after:avoid}
p{margin:0 0 2.4mm}
p.action{font-style:italic;color:#3a3a36}
p.ln .who{font-family:'DejaVu Sans',sans-serif;font-size:8.6pt;letter-spacing:.03em}
p.ln{margin-bottom:.8mm}
.tag{font-weight:400;color:#7a736a}
.dir{font-style:italic;color:#7a736a}
.aa{font-family:'DejaVu Sans',sans-serif;font-size:7.4pt;color:#6b6560;margin:0 0 2.6mm 3mm;line-height:1.45}
.aa b{color:#4b4540}
.os{background:#fff7dc;border:1px solid #e8c766;border-radius:2mm;padding:2.4mm 3.5mm;margin:1mm 0 3.6mm;font-family:'DejaVu Sans',sans-serif;page-break-inside:avoid}
.os .lab{color:#a07a1c;font-size:6.6pt;font-weight:800;letter-spacing:.2em;margin-right:2.5mm}
.os .chip{display:inline-block;background:#fff;border:1px solid #e2d6b0;border-radius:1mm;padding:.4mm 1.8mm;margin:.6mm 1.5mm .6mm 0;font-size:7.8pt;font-weight:700;color:#1c1f1e}
.box{border-radius:2mm;padding:2.6mm 3.6mm;margin:2mm 0 3.4mm;font-size:9.6pt;page-break-inside:avoid}
.box .lab{display:block;font-family:'DejaVu Sans',sans-serif;font-size:6.6pt;font-weight:800;letter-spacing:.2em;margin-bottom:1mm}
.box.ctx{background:#fff7dc;border:1px solid #e8c766;font-style:normal;font-size:9.2pt}
.box.ctx .lab{color:#a07a1c}
.box.mem{background:#f3f0fa;border-left:3px solid #8a7cc2;font-style:italic;color:#3a3550}
.box.mem .lab{color:#6a5aa8;font-style:normal}
.box.post{border:1.2px solid #e0b13a;background:#fffdf5}
.box.post .lab{color:#a07a1c}
.box.trans{background:#0f1513;color:#f3efe6;font-style:italic}
.box.trans .lab{color:#e0b13a;font-style:normal}
.end{font-family:'DejaVu Sans',sans-serif;font-weight:800;letter-spacing:.3em;text-align:center;margin:6mm 0;color:#0f1513}
.chars{page-break-before:always}
.chars h3{font-family:'DejaVu Sans',sans-serif;font-size:9pt;letter-spacing:.12em;color:#a07a1c;margin:5mm 0 2mm}
.chars h4{font-family:'DejaVu Sans',sans-serif;font-size:9.4pt;margin:4mm 0 1mm;page-break-after:avoid}
.chars p{font-size:9.4pt}
.os.ip div{font-family:'DejaVu Serif',serif;font-size:8.8pt;margin-top:1mm;line-height:1.5}
p.li{margin:0 0 1.4mm;font-size:9.2pt}
"""
doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>{E(title)}</title><style>{css}</style></head><body>
<div class="card"><div class="k">{E(kicker)}</div><h1>{E(title)}</h1><div class="sub">{E(sub)}</div></div>
<div class="how"><b>How to read this script:</b> <b>NAME:</b> lines are the dialogue (the only part the voices read). Italic paragraphs are what the camera sees. The small <b>↳</b> notes under each line give lip-sync and body language for that shot. Gold <b>ON SCREEN</b> boxes are text to show; they are not read aloud. Cream <b>Context</b> boxes explain each scene for the editor. Lilac <b>Memory</b> boxes are short visual memories. <b>Post-action</b> boxes show what happens after each conversation; dark <b>Transition</b> boxes lead into the next scene. Timestamps are estimated running times.</div>
<h3 class="ct">SCENES</h3><ul class="toc">{''.join(toc)}</ul>
{''.join(body)}
{chars_html}
</body></html>"""
open(out, 'w', encoding='utf-8').write(doc)
print('scenes', len(scenes), 'spoken words', spoken)
