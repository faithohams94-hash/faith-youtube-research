"""LEAN version for a 1-hour film: per clip, ONE clip on the master image as it is (no new image) carrying the
dialogue, plus at most ONE extra shot only for the glitch-prone moment (object hand-off, screen detail, walking out)."""
import re
from pathlib import Path
from clips import CLIPS, NAME
import build_pdf as B
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = Path(__file__).parent
RISKY = re.compile(r"HANDS SHOT|DETAIL|LEAVING|ENTERING", re.I)
PRIORITY = ["HANDS SHOT", "DETAIL", "LEAVING", "ENTERING"]

NEEDS_EDIT_MAIN = {"SCENE 38 - CLIP 3"}          # the master shows people who must not be in the clip

def lean(clip):
    if clip.get("new_pictures"):
        return [("still", s) for s in clip["shots"]]
    shots = clip["shots"]
    to_cam = any(s.get("to_camera") for s in shots)
    risky = [s for s in shots if RISKY.search(s["kind"])]
    pick = sorted(risky, key=lambda s: next(i for i, p in enumerate(PRIORITY) if p in s["kind"].upper()))[0] if risky else None
    if pick and len(shots) == len(risky) and pick is shots[0] and len(shots) > 1:
        pick = shots[1]                                  # keep the story's first shot in the master clip
    who = ["sienna"] if to_cam else list(dict.fromkeys(k for k in clip["people"] if any(k in s["who"] for s in shots)))
    faces, hands = {}, {}
    for s in shots:
        if s is pick: continue
        for k, v in s["faces"].items(): faces.setdefault(k, v)
        for k, v in s["hands"].items(): hands.setdefault(k, v)
    edit_main = to_cam or clip["id"] in NEEDS_EDIT_MAIN
    cam = shots[0]["cam"] if edit_main else "the master framing exactly as it is, everyone in their places"
    res, seg = [], []
    def flush():
        chunk, t = [], 1
        for b in seg:
            d = B.secs(b)
            if chunk and t + d + 1 > 15:
                res.append(("master", chunk)); chunk, t = [], 1
            chunk.append(b); t += d
        if chunk: res.append(("master", chunk))
        seg.clear()
    for s in shots:
        seg.extend(s["beats"])                           # the master clip carries the whole scene
    flush()
    if pick:
        res.append(("extra", pick))                      # an OPTIONAL cut-away, only if the master clip glitches
    out, first_master = [], True
    for kind, x in res:
        if kind == "extra":
            out.append(("optional", x)); continue
        mode = ("edit" if edit_main else "master") if first_master else "continue"
        first_master = False if not edit_main else first_master
        out.append((mode, dict(kind=("CLOSE SHOT - to camera" if to_cam else ("TWO-SHOT - the back seat" if edit_main else "MASTER SHOT - the scene as it is")),
                               who=who, cam=cam, faces=faces, hands=hands, beats=x, to_camera=to_cam)))
    return out

def build():
    for f, p in (("DV", "DejaVuSans.ttf"), ("DVB", "DejaVuSans-Bold.ttf"), ("DVM", "DejaVuSansMono.ttf")):
        pdfmetrics.registerFont(TTFont(f, "/usr/share/fonts/truetype/dejavu/" + p))
    H1 = ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=21, spaceAfter=6)
    H2 = ParagraphStyle("h2", fontName="DVB", fontSize=12, leading=15, spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#7a1f1f"))
    LAB = ParagraphStyle("lab", fontName="DVB", fontSize=8.5, leading=11, spaceBefore=4, textColor=colors.HexColor("#333333"))
    TXT = ParagraphStyle("t", fontName="DV", fontSize=9.5, leading=13)
    MONO = ParagraphStyle("m", fontName="DVM", fontSize=7.2, leading=9.4)
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    def box(text):
        t = Table([[Paragraph(esc(text).replace("\n", "<br/>"), MONO)]], colWidths=[17.4 * cm])
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.5, colors.grey), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f6f6f4")),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        return t
    story = [Paragraph("GLITCH FIX - LEAN VERSION (for a 1-hour film)", H1),
             Paragraph("Fewer pictures and fewer clips. For each glitched clip: the MASTER image from the report is used AS IT IS for the main clip "
                       "(no new picture), and at most ONE extra shot is added, only for the moment that glitched (an object changing hands, "
                       "a phone or tablet screen, someone walking out). The montage is made from still pictures with a slow zoom in CapCut "
                       "(no video credits).", TXT), PageBreak()]
    txt, n_img, n_vid = [], 0, 0
    for clip in CLIPS:
        plan_ = lean(clip)
        story += [Paragraph(esc(clip["id"]), H1), Paragraph("<b>What happens:</b> " + esc(clip["what"]), TXT), Spacer(1, 4),
                  Image(str(HERE / "masters" / clip["master"]), width=17.4 * cm, height=9.79 * cm, kind="proportional"), Paragraph("MASTER IMAGE", LAB)]
        txt.append("=" * 70 + f"\n{clip['id']}\n" + "=" * 70 + f"\nWHAT HAPPENS: {clip['what']}\nMASTER IMAGE: masters/{clip['master']}\n")
        for i, (mode, shot) in enumerate(plan_, 1):
            nxt = plan_[i][1] if i < len(plan_) else None
            if mode == "still":
                img = B.image_prompt(clip, shot, i); n_img += 1
                vp, dur = "NO VIDEO: use this still picture in CapCut for 2-3 seconds with a slow zoom in (Keyframe: scale 100% to 108%).", 0
            else:
                vp, dur = B.video_prompt(clip, shot, i, nxt); n_vid += 1
                if mode == "optional":
                    img = "OPTIONAL - only if the moment glitches in the main clip; then cut to this shot in CapCut.\n" + B.image_prompt(clip, shot, i); n_img += 1
                elif mode == "master":
                    img = "NO NEW PICTURE: use the MASTER image above exactly as it is."
                elif mode == "continue":
                    img = "NO NEW PICTURE: start from the last clean frame of the clip just before (or use Grok's Extend on it)."
                else:
                    img = B.image_prompt(clip, shot, i); n_img += 1
            title = ("OPTIONAL CUT-AWAY - " if mode == "optional" else f"CLIP {i} - ") + shot["kind"] + (f"  ({dur} s)" if dur else "")
            story += [KeepTogether([Paragraph(esc(title), H2), Paragraph("IMAGE", LAB), box(img)]),
                      KeepTogether([Paragraph("VIDEO PROMPT (Grok)" if dur else "VIDEO", LAB), box(vp)])]
            txt.append(f"--- {'OPTIONAL CUT-AWAY' if mode == 'optional' else 'CLIP ' + str(i)}: {shot['kind']}" + (f" ({dur} s)" if dur else "") + f" ---\n[IMAGE]\n{img}\n\n[VIDEO]\n{vp}\n")
        story.append(PageBreak())
    SimpleDocTemplate(str(HERE / "GLITCH_FIX_LEAN.pdf"), pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.6 * cm,
                      bottomMargin=1.6 * cm, title="Glitch Fix Lean").build(story)
    (HERE / "GLITCH_FIX_LEAN.txt").write_text("\n".join(txt))
    print(f"clips: {len(CLIPS)}  videos incl. optional: {n_vid}  new pictures incl. optional: {n_img}")

if __name__ == "__main__":
    build()
