#!/usr/bin/env python3
"""Build a professionally formatted screenplay PDF (US Letter, Courier Prime 12pt,
industry margins) from script.md + scenes.json.

Usage:
  build_screenplay.py script.md scenes.json characters.md out.pdf "TITLE" "subtitle line" "draft line"

Steps: writes front matter HTML and body HTML, renders both with Chromium
(tools/render_screenplay.js), stamps page numbers ("2.") on body pages 2+,
and merges everything into one PDF.
"""
import sys, os, re, json, html, subprocess, tempfile

script, scenes_p, chars_p, out_pdf, TITLE, SUBTITLE, DRAFT = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
E = html.escape
scenes = json.load(open(scenes_p, encoding='utf-8'))
md = open(script, encoding='utf-8').read()

# Act headings before each scene number
acts = {}
cur = None
for ln in md.split('\n'):
    m = re.match(r'^## (ACT [A-Z]+)\b', ln)
    if m:
        cur = m.group(1)
        continue
    m = re.match(r'^## SCENE (\d+)', ln)
    if m and cur:
        acts[int(m.group(1))] = cur
        cur = None

def clean(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = t.replace('*', '')
    return t.strip()

def slug(t):
    return clean(t).replace(' — ', ' - ').replace('—', '-')

def name_of(who, tag):
    if who == 'VOICE ON PHONE':
        return 'REPAIR-SHOP OWNER (V.O.)'
    if who in ('MRS KEMI', 'MRS LAWAL'):
        return 'MRS. LAWAL'
    if who == 'MANAGER':
        return 'CENTRE MANAGER'
    return who

def lipsync(aa):
    m = re.search(r'Lip-sync:\s*(.*?)(?:\.\s*Body|\s*$)', aa)
    if not m:
        return ''
    p = m.group(1).strip().rstrip('.')
    p = re.sub(r'^on the phone,\s*', '', p)
    return p[:1].lower() + p[1:] if p else ''

MARK = re.compile(r'(?:(?<=^)|(?<=\. ))((?:LATER(?: THAT [A-Z]+)?|THAT (?:AFTERNOON|EVENING|NIGHT)|THREE WEEKS LATER|ONE EVENING|NIGHT)\.)\s')

def action_blocks(t):
    """Split an action paragraph into (kind, text) blocks, pulling out sub-headings."""
    t = clean(t)
    out = []
    m = re.match(r'^((?:INT\.|EXT\.)[^.]*?(?:—[^.]*)?)\.\s+(.*)$', t)
    if m and len(m.group(1)) < 90:
        out.append(('sub', slug(m.group(1))))
        t = m.group(2)
    pos = 0
    for mm in MARK.finditer(t):
        before = t[pos:mm.start()].strip()
        if before:
            out.append(('act', before))
        out.append(('sub', mm.group(1).rstrip('.')))
        pos = mm.end()
    rest = t[pos:].strip()
    if rest:
        out.append(('act', rest))
    final = []
    for kind, x in out:
        m2 = re.match(r'^((?:INT\.|EXT\.)[^.]*?)\.\s+(.*)$', x) if kind == 'act' else None
        if m2 and len(m2.group(1)) < 90:
            final += [('sub', slug(m2.group(1))), ('act', m2.group(2))]
        else:
            final.append((kind, x))
    return final

PAREN_MODE = os.environ.get('SP_PARENS', 'short')
KEEP = {'a whisper','barely audible','quiet','whispering','softly','sarcastic','bitter sarcasm','deadpan','shouting','cold','laughing','choked','crying','mumbled','quiet, final'}
DISSOLVE = re.compile(r'\b(later|week|weeks|month|months|years?|dawn|morning|seasons|the following)\b', re.I)

body = ['<p class="trans left">FADE IN:</p>']
for idx, sc in enumerate(scenes):
    n = sc['n']
    if n in acts:
        if body[-1:] and n != 1:
            pass
        body.append(f'<p class="act">{E(acts[n])}</p>')
    body.append(f'<p class="scene"><span class="num l">{n}</span>{E(slug(sc.get("slug", sc["title"])))}<span class="num r">{n}</span></p>')
    items = sc['items']
    last_scene = idx == len(scenes) - 1
    i = 0
    while i < len(items):
        it = items[i]
        k = it['k']
        if k == 'act':
            t = it['t']
            if t.startswith('POST-ACTION'):
                t = re.sub(r'^POST-ACTION\s*[—-]\s*', '', t)
                for kind, x in action_blocks(t):
                    body.append(f'<p class="{"sub" if kind == "sub" else "action"}">{E(x)}</p>')
            elif t.startswith('TRANSITION'):
                t = re.sub(r'^TRANSITION\s*→\s*', '', t)
                if os.environ.get('SP_TRANS_TEXT') == '1':
                    body.append(f'<p class="action">{E(clean(t))}</p>')
                body.append(f'<p class="trans">{"DISSOLVE TO:" if DISSOLVE.search(t) else "CUT TO:"}</p>')
            else:
                for kind, x in action_blocks(t):
                    body.append(f'<p class="{"sub" if kind == "sub" else "action"}">{E(x)}</p>')
        elif k == 'line':
            who = name_of(it['who'], it.get('tag', ''))
            paren = ''
            if i + 1 < len(items) and items[i + 1]['k'] == 'aa':
                paren = lipsync(items[i + 1]['t'])
                # professional format: keep only short, decisive delivery notes
                first = paren.split(',')[0].strip()
                paren = first if (PAREN_MODE == 'short' and len(first.split()) <= 2 and first.lower() in KEEP) else (paren if PAREN_MODE == 'all' else '')
            blk = [f'<p class="char">{E(who)}</p>']
            if paren:
                blk.append(f'<p class="paren">({E(paren)})</p>')
            for s in it['segs']:
                if 's' in s:
                    blk.append(f'<p class="dial">{E(clean(s["s"]))}</p>')
                else:
                    blk.append(f'<p class="paren">({E(clean(s["d"]).strip("()"))})</p>')
            body.append('<div class="dblock">' + ''.join(blk) + '</div>')
        elif k == 'title':
            body.append(f'<p class="super">TITLE CARD: {E(clean(it["t"]).upper())}</p>')
        elif k == 'card':
            body.append(f'<p class="super">SUPER: "{E(clean(it["t"]))}"</p>')
        elif k == 'end':
            body.append('<p class="trans">FADE OUT.</p>')
            body.append('<p class="theend">THE END</p>')
        i += 1

FONT_CSS = f"""
@font-face{{font-family:'Courier Prime';src:url('file://{FONTS}/CourierPrime-Regular.ttf');font-weight:400;font-style:normal}}
@font-face{{font-family:'Courier Prime';src:url('file://{FONTS}/CourierPrime-Bold.ttf');font-weight:700;font-style:normal}}
@font-face{{font-family:'Courier Prime';src:url('file://{FONTS}/CourierPrime-Italic.ttf');font-weight:400;font-style:italic}}
@font-face{{font-family:'Courier Prime';src:url('file://{FONTS}/CourierPrime-BoldItalic.ttf');font-weight:700;font-style:italic}}
html,body{{margin:0;padding:0;background:#fff;color:#000}}
body{{font-family:'Courier Prime','Courier New',monospace;font-size:12pt;line-height:12pt}}
p{{margin:0}}
"""

BODY_CSS = FONT_CSS + """
@page{size:8.5in 11in;margin:1in 0.4in 0.9in 0.75in}
body{padding:0 0.6in 0 0.75in}
.scene{position:relative;font-weight:700;margin:24pt 0 12pt;page-break-after:avoid;text-transform:uppercase}
.scene .num{position:absolute;top:0;font-weight:700}
.scene .num.l{left:-0.75in}
.scene .num.r{right:-0.6in}
.sub{font-weight:700;margin:12pt 0 12pt;page-break-after:avoid;text-transform:uppercase}
.action{margin:0 0 12pt;orphans:2;widows:2}
.dblock{margin:0 0 12pt;page-break-inside:avoid}
.char{margin-left:2.2in;text-transform:uppercase}
.paren{margin-left:1.6in;width:2.4in;text-indent:-0.08in;padding-left:0.08in}
.dial{margin-left:1.0in;width:3.5in}
.trans{text-align:right;margin:0 0 12pt;page-break-before:avoid}
.trans.left{text-align:left;margin-bottom:12pt}
.act{text-align:center;font-weight:700;text-decoration:underline;margin:30pt 0 6pt;page-break-after:avoid}
.super{margin:0 0 12pt;text-align:center;font-weight:700}
.theend{text-align:center;font-weight:700;text-decoration:underline;margin-top:24pt}
"""

# ---------- front matter: title page + cast page ----------
cast = []
cm = open(chars_p, encoding='utf-8').read()
for m in re.finditer(r'^### \d+\. (.+?)\n\*\*Who (?:he|she) is:\*\* (.+?)$', cm, re.M):
    name = re.sub(r'\s*\(.*?\)\s*$', '', m.group(1)).strip()
    age = re.search(r'\((.*?)\)', m.group(1))
    desc = m.group(2).split('. ')[0].rstrip('.') + '.'
    cast.append((name, age.group(1) if age else '', desc))

FRONT_CSS = FONT_CSS + """
@page{size:8.5in 11in;margin:1in 1in 1in 1.5in}
.tp{height:9in;position:relative;page-break-after:always}
.tp .t{position:absolute;top:2.6in;width:100%;text-align:center}
.tp h1{font-size:12pt;font-weight:700;margin:0;letter-spacing:.05em;text-decoration:underline}
.tp .s{margin-top:24pt}
.tp .bl{position:absolute;bottom:0;left:0}
.tp .br{position:absolute;bottom:0;right:0;text-align:right}
.cast h2{font-size:12pt;font-weight:700;text-align:center;text-decoration:underline;margin:0 0 24pt}
.cast .c{margin:0 0 12pt;page-break-inside:avoid}
.cast .c b{display:block}
"""
title_lines = ''.join(f'<p>{E(x)}</p>' for x in SUBTITLE.split(' | '))
front = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FRONT_CSS}</style></head><body>
<div class="tp"><div class="t"><h1>{E(TITLE.upper())}</h1><div class="s">{title_lines}</div></div>
<div class="bl"><p>{E(DRAFT)}</p></div></div>
<div class="cast"><h2>CAST OF CHARACTERS</h2>
{''.join(f'<div class="c"><b>{E(n.upper())}{(", " + E(a)) if a else ""}</b>{E(d)}</div>' for n, a, d in cast)}
</div></body></html>"""

doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>{E(TITLE)}</title><style>{BODY_CSS}</style></head><body>
{''.join(body)}
</body></html>"""

tmp = tempfile.mkdtemp(prefix='sp_', dir=os.environ.get('SP_TMP') or None)
fh, bh = os.path.join(tmp, 'front.html'), os.path.join(tmp, 'body.html')
open(fh, 'w', encoding='utf-8').write(front)
open(bh, 'w', encoding='utf-8').write(doc)
fp, bp = os.path.join(tmp, 'front.pdf'), os.path.join(tmp, 'body.pdf')
js = os.path.join(HERE, 'render_screenplay.js')
env = dict(os.environ)
for h, p in ((fh, fp), (bh, bp)):
    subprocess.run(['node', js, h, p], check=True, env=env)

# ---------- page numbers ----------
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('CourierPrime', os.path.join(FONTS, 'CourierPrime-Regular.ttf')))
body_r = PdfReader(bp)
n_pages = len(body_r.pages)
stamp = os.path.join(tmp, 'nums.pdf')
c = canvas.Canvas(stamp, pagesize=(612, 792))
for i in range(n_pages):
    if i > 0:
        c.setFont('CourierPrime', 12)
        c.drawRightString(612 - 72, 792 - 36 - 9, f'{i + 1}.')
    c.showPage()
c.save()
nums = PdfReader(stamp)
w = PdfWriter()
for pg in PdfReader(fp).pages:
    w.add_page(pg)
for i, pg in enumerate(body_r.pages):
    pg.merge_page(nums.pages[i])
    w.add_page(pg)
w.add_metadata({'/Title': TITLE, '/Subject': 'Screenplay'})
w.write(out_pdf)
print(f'screenplay pages {n_pages} (+{len(PdfReader(fp).pages)} front)', 'cast', len(cast))
