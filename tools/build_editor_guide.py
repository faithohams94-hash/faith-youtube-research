#!/usr/bin/env python3
"""Render an editor's shot-by-shot workflow markdown into Somber Journal HTML.

Usage: build_editor_guide.py guide.md out.html "Kicker" "Subtitle"
Markdown conventions:
  # Heading            -> title (first) / chapter heading
  ## SCENE N — TITLE   -> scene heading (time badge from @runtime)
  @key value           -> scene card row
  ### id | size | move | duration -> shot card
  Field: text          -> row inside a shot card (Frame, Action, Face, Line, Sound, Cut, Continuity, Note)
  - item / 1. item     -> lists
"""
import sys, re, html

src, out, kicker, sub = sys.argv[1:5]
E = html.escape
lines = open(src, encoding='utf-8').read().split('\n')

def inline(t):
    t = E(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    return t

FIELDS = ['Frame', 'Action', 'Face', 'Line', 'Sound', 'Cut', 'Continuity', 'Note']
CARD_LABELS = {'runtime': 'Runtime', 'location': 'Location', 'time': 'Time of day', 'light': 'Light',
               'mood': 'Mood', 'emotion': 'Emotional arc', 'grade': 'Colour grade', 'sound': 'Sound & music',
               'wardrobe': 'Wardrobe', 'props': 'Props', 'enters': 'Enters from', 'exits': 'Exits to'}

title = None
body = []
toc = []
mode = None          # 'card' | 'shot' | 'ul' | 'ol'
buf = []
scene_n = 0
shot_count = 0

def close():
    global mode, buf
    if mode == 'card':
        rows = ''.join(f'<tr><th>{E(CARD_LABELS.get(k, k.title()))}</th><td>{inline(v)}</td></tr>' for k, v in buf)
        body.append(f'<table class="scard">{rows}</table>')
    elif mode == 'shot':
        head, rows = buf[0], buf[1:]
        parts = [p.strip() for p in head.split('|')]
        sid = parts[0]
        meta = parts[1:]
        h = f'<div class="shot"><div class="sh"><span class="sid">{E(sid)}</span>' + ''.join(
            f'<span class="m">{E(m)}</span>' for m in meta) + '</div>'
        for k, v in rows:
            cls = 'r ' + k.lower()
            if k == 'Line':
                v2 = inline(v)
                v2 = re.sub(r'\b([A-Z][A-Z .]{1,20}[A-Z])(?= ?(?:\([^)]*\))?:)', r'<span class="who">\1</span>', v2)
                h += f'<div class="{cls}"><span class="k">{k}</span><span class="v">{v2}</span></div>'
            else:
                h += f'<div class="{cls}"><span class="k">{k}</span><span class="v">{inline(v)}</span></div>'
        h += '</div>'
        body.append(h)
    elif mode == 'ul':
        body.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in buf) + '</ul>')
    elif mode == 'ol':
        body.append('<ol>' + ''.join(f'<li>{inline(x)}</li>' for x in buf) + '</ol>')
    mode, buf = None, []

for ln in lines:
    s = ln.rstrip()
    st = s.strip()
    if not st:
        if mode in ('ul', 'ol'):
            close()
        continue
    if st.startswith('# '):
        close()
        if title is None:
            title = st[2:]
        else:
            name = st[2:]
            cid = 'c' + str(len(toc))
            toc.append(('ch', cid, name, ''))
            body.append(f'<h1 class="ch" id="{cid}">{E(name)}</h1>')
        continue
    if st.startswith('## '):
        close()
        scene_n += 1
        name = st[3:]
        sid = f'scene{scene_n}'
        body.append(f'<h2 class="scene" id="{sid}"><span class="badge" data-n="{scene_n}"></span>{E(name)}</h2>')
        toc.append(('sc', sid, name, ''))
        mode, buf = 'card', []
        continue
    if st.startswith('@'):
        k, _, v = st[1:].partition(' ')
        if mode != 'card':
            close(); mode = 'card'
        buf.append((k, v))
        if k == 'runtime':
            rt = v.split('·')[0].strip()
            body[-1 if not buf[:-1] else -1]  # no-op
            # patch the badge of the latest scene heading
            for i in range(len(body) - 1, -1, -1):
                if 'class="scene"' in body[i]:
                    body[i] = body[i].replace(f'data-n="{scene_n}"></span>', f'data-n="{scene_n}">{E(rt)}</span>')
                    toc[-1] = ('sc', toc[-1][1], toc[-1][2], rt)
                    break
        continue
    if st.startswith('### '):
        close()
        shot_count += 1
        mode, buf = 'shot', [st[4:]]
        continue
    m = re.match(r'^(' + '|'.join(FIELDS) + r'): (.*)$', st)
    if m and mode == 'shot':
        buf.append((m.group(1), m.group(2)))
        continue
    if st.startswith('- '):
        if mode != 'ul':
            close(); mode = 'ul'
        buf.append(st[2:]); continue
    m = re.match(r'^\d+\. (.*)$', st)
    if m:
        if mode != 'ol':
            close(); mode = 'ol'
        buf.append(m.group(1)); continue
    close()
    body.append(f'<p>{inline(st)}</p>')
close()

toc_html = []
for kind, i, name, rt in toc:
    if kind == 'ch':
        toc_html.append(f'<li class="tch"><a href="#{i}">{E(name)}</a></li>')
    else:
        toc_html.append(f'<li class="tsc"><a href="#{i}"><span class="tt">{E(rt.split("–")[0])}</span>{E(name.title())}</a></li>')

css = """
@page{size:A4;margin:15mm 15mm 17mm}
body{font-family:'DejaVu Serif',Georgia,serif;color:#1c1f1e;font-size:9.8pt;line-height:1.5;background:#fff;margin:0}
.card{background:#0f1513;color:#f3efe6;border-radius:3mm;padding:7mm 8mm 6mm;margin-bottom:5mm}
.card .k{font-family:'DejaVu Sans',sans-serif;color:#e0b13a;font-size:7.4pt;font-weight:700;letter-spacing:.25em;text-transform:uppercase}
.card h1{font-size:22pt;line-height:1.15;margin:3mm 0 3mm;color:#fff}
.card .sub{font-family:'DejaVu Sans',sans-serif;font-size:7.8pt;color:#a9b0ab}
h3.ct{font-family:'DejaVu Sans',sans-serif;font-size:9pt;letter-spacing:.12em;border-bottom:1.4px solid #e0b13a;padding-bottom:1.5mm;margin:2mm 0 3mm}
.toc{font-family:'DejaVu Sans',sans-serif;font-size:8.2pt;margin:0;padding:0;list-style:none;columns:2;column-gap:8mm}
.toc li{margin:0 0 1.1mm;break-inside:avoid}
.toc li.tch{font-weight:800;color:#a07a1c;font-size:7.6pt;letter-spacing:.05em;margin-top:2mm}
.toc li.tch a{color:#a07a1c}
.toc a{color:#1c1f1e;text-decoration:none}
.toc .tt{display:inline-block;width:11mm;color:#8a6d2c;font-weight:700}
h1.ch{font-family:'DejaVu Sans',sans-serif;font-size:12pt;font-weight:800;background:#0f1513;color:#e0b13a;padding:3mm 4mm;border-radius:2mm;letter-spacing:.06em;margin:8mm 0 4mm;page-break-after:avoid}
h2.scene{font-family:'DejaVu Sans',sans-serif;font-size:11pt;font-weight:800;border-bottom:1.6px solid #e0b13a;padding-bottom:2mm;margin:9mm 0 3mm;page-break-before:always;page-break-after:avoid}
.badge{background:#0f1513;color:#e0b13a;font-size:7.6pt;padding:.8mm 2mm;border-radius:1.2mm;margin-right:2.5mm;font-weight:700;vertical-align:1px}
p{margin:0 0 2.4mm}
ul,ol{margin:0 0 3mm;padding-left:6mm}
li{margin:0 0 1.4mm}
table.scard{width:100%;border-collapse:collapse;font-size:8.4pt;margin:0 0 5mm;background:#fff7dc;border:1px solid #e8c766;border-radius:2mm}
table.scard th{font-family:'DejaVu Sans',sans-serif;text-align:left;vertical-align:top;color:#a07a1c;font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;width:27mm;padding:1.6mm 2mm 1.6mm 3mm;border-bottom:1px solid #f1e2b4}
table.scard td{padding:1.6mm 3mm 1.6mm 1mm;border-bottom:1px solid #f1e2b4;line-height:1.45}
.shot{border:1px solid #ddd8cc;border-left:3px solid #e0b13a;border-radius:1.6mm;padding:2.2mm 3mm 1.6mm;margin:0 0 2.6mm;page-break-inside:avoid;font-size:8.8pt;line-height:1.45}
.sh{font-family:'DejaVu Sans',sans-serif;margin-bottom:1.4mm}
.sid{background:#0f1513;color:#e0b13a;font-weight:800;font-size:7.6pt;padding:.5mm 1.8mm;border-radius:1mm;margin-right:2mm}
.m{display:inline-block;font-size:7.2pt;font-weight:700;color:#3a3a36;background:#f4f1ea;border-radius:1mm;padding:.3mm 1.6mm;margin-right:1.4mm}
.r{display:flex;gap:2mm;margin:.5mm 0}
.r .k{font-family:'DejaVu Sans',sans-serif;flex:0 0 19mm;font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#8a8378;padding-top:.5mm}
.r .v{flex:1}
.r.line .v{background:#fff7dc;border-radius:1mm;padding:.6mm 1.6mm;font-weight:600}
.r.line .k{color:#a07a1c}
.who{font-family:'DejaVu Sans',sans-serif;font-weight:800;font-size:8pt;letter-spacing:.03em}
.r.face .k{color:#b8325a}
.r.action .k{color:#13806c}
.r.cut .k,.r.continuity .k{color:#2f4f8f}
.r.continuity .v{color:#2f4f8f}
.r.note .v{font-style:italic;color:#6b6260}
"""
doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>{E(title)}</title><style>{css}</style></head><body>
<div class="card"><div class="k">{E(kicker)}</div><h1>{E(title)}</h1><div class="sub">{E(sub)} · {shot_count} shots</div></div>
<h3 class="ct">CONTENTS</h3><ul class="toc">{''.join(toc_html)}</ul>
{''.join(body)}
</body></html>"""
open(out, 'w', encoding='utf-8').write(doc)
print('scenes', scene_n, 'shots', shot_count)
