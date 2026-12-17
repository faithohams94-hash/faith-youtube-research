#!/usr/bin/env python3
"""Build a Somber Journal narration-script (movie recap) HTML from narration.md.

Usage: build_narration.py narration.md out.html "Kicker" "Subtitle prefix" [wps]
Markdown: '# Title', '## SECTION', plain paragraphs (narration), '**ON SCREEN:** A · B'.
"""
import sys, re, html

src, out, kicker, subprefix = sys.argv[1:5]
wps = float(sys.argv[5]) if len(sys.argv) > 5 else 2.6
lines = open(src, encoding='utf-8').read().split('\n')

title = ''
sections = []  # [name, [items]]
for ln in lines:
    s = ln.strip()
    if not s:
        continue
    if s.startswith('# '):
        title = s[2:].strip()
    elif s.startswith('## '):
        sections.append([s[3:].strip(), []])
    elif s.startswith('**ON SCREEN:**'):
        sections[-1][1].append(('os', s[len('**ON SCREEN:**'):].strip()))
    else:
        sections[-1][1].append(('p', s))

def words(t):
    return len(re.findall(r"[A-Za-z0-9']+", t))

def mmss(sec):
    sec = int(round(sec))
    return f"{sec // 60}:{sec % 60:02d}"

total_words = sum(words(t) for _, items in sections for k, t in items if k == 'p')
t = 0.0
body = []
toc = []
for i, (name, items) in enumerate(sections):
    w = sum(words(x) for k, x in items if k == 'p')
    start, end = t, t + w / wps
    t = end
    sid = f"s{i+1}"
    toc.append(f'<li><a href="#{sid}"><span class="tt">{mmss(start)}</span>{html.escape(name.title() if name.isupper() else name)}</a></li>')
    parts = [f'<section id="{sid}" class="sec{" first" if i == 0 else ""}"><h2><span class="badge">{mmss(start)} – {mmss(end)}</span>{html.escape(name)}</h2>']
    for k, x in items:
        if k == 'p':
            parts.append(f'<p>{html.escape(x)}</p>')
        else:
            chips = [x] if x.startswith('"') else [c.strip() for c in x.split(' · ')]
            parts.append('<div class="os"><span class="lab">ON SCREEN</span>' +
                         ''.join(f'<span class="chip">{html.escape(c)}</span>' for c in chips) + '</div>')
    parts.append('</section>')
    body.append(''.join(parts))

minutes = round(t / 60)
css = """
@page{size:A4;margin:16mm 17mm 18mm}
body{font-family:'DejaVu Serif',Georgia,serif;color:#1c1f1e;font-size:10.6pt;line-height:1.55;background:#fff;margin:0}
.card{background:#0f1513;color:#f3efe6;border-radius:3mm;padding:7mm 8mm 6mm;margin-bottom:5mm}
.card .k{font-family:'DejaVu Sans',sans-serif;color:#e0b13a;font-size:7.4pt;font-weight:700;letter-spacing:.25em;text-transform:uppercase}
.card h1{font-size:21pt;line-height:1.15;margin:3mm 0 3mm;color:#fff}
.card .sub{font-family:'DejaVu Sans',sans-serif;font-size:7.8pt;color:#a9b0ab}
.how{border:1px solid #ddd8cc;border-radius:2mm;padding:3mm 4mm;font-family:'DejaVu Sans',sans-serif;font-size:7.8pt;color:#444;line-height:1.6;margin-bottom:5mm}
.toc{font-family:'DejaVu Sans',sans-serif;font-size:8.4pt;columns:2;column-gap:8mm;margin:0 0 4mm;padding:0;list-style:none}
.toc li{margin:0 0 1.2mm;break-inside:avoid}
.toc a{color:#1c1f1e;text-decoration:none}
.toc .tt{display:inline-block;width:11mm;color:#8a6d2c;font-weight:700}
h3.ct{font-family:'DejaVu Sans',sans-serif;font-size:9pt;letter-spacing:.12em;border-bottom:1.4px solid #e0b13a;padding-bottom:1.5mm;margin:2mm 0 3mm}
.sec{margin-top:7mm}
.sec.first{margin-top:4mm}
h2{font-family:'DejaVu Sans',sans-serif;font-size:10.5pt;font-weight:800;border-bottom:1.4px solid #e0b13a;padding-bottom:2mm;margin:0 0 4mm;page-break-after:avoid}
.badge{background:#0f1513;color:#e0b13a;font-size:7.6pt;padding:.8mm 2mm;border-radius:1.2mm;margin-right:2.5mm;font-weight:700;vertical-align:1px}
p{margin:0 0 2.6mm}
.os{background:#fff7dc;border:1px solid #e8c766;border-radius:2mm;padding:2.4mm 3.5mm;margin:1mm 0 3.6mm;font-family:'DejaVu Sans',sans-serif;page-break-inside:avoid}
.os .lab{color:#a07a1c;font-size:6.6pt;font-weight:800;letter-spacing:.2em;margin-right:2.5mm}
.os .chip{display:inline-block;background:#fff;border:1px solid #e2d6b0;border-radius:1mm;padding:.4mm 1.8mm;margin:.6mm 1.5mm .6mm 0;font-size:7.6pt;font-weight:700;color:#1c1f1e}
"""
doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>
<div class="card"><div class="k">{html.escape(kicker)}</div><h1>{html.escape(title)}</h1>
<div class="sub">{html.escape(subprefix)} · about {minutes} minutes ({total_words:,} narration words)</div></div>
<div class="how"><b>How to read this script:</b> plain paragraphs are the narration (the only part the voice reads). Gold <b>ON SCREEN</b> boxes are text or graphics to show at that moment; they are not read aloud. Timestamps assume about {wps} words per second.</div>
<h3 class="ct">PARTS</h3><ul class="toc">{''.join(toc)}</ul>
{''.join(body)}
</body></html>"""
open(out, 'w', encoding='utf-8').write(doc)
print(f"sections {len(sections)}; words {total_words}; minutes {t/60:.1f}")
