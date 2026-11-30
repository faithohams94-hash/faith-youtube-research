"""Builds GLITCH_FIX_SHOT_PLAN.pdf: for every glitched clip, the master image + one EDIT image prompt and one
VIDEO prompt per shot (the clip is broken into short single-action shots so Grok has fewer chances to glitch)."""
import math, re
from pathlib import Path
from clips import CLIPS, ACCENT, NAME, FEM
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = Path(__file__).parent
WPS = 2.5
LOOK = ("Photorealistic still from a high-budget cinematic Nollywood film, 16:9, 35mm cinema lens, shallow depth of field. "
        "Faces bright, clearly lit, sharp and exactly the same people as in the master picture: same faces, eyes, hair, skin and body build. "
        "Natural light from real sources, natural skin texture, realistic hands with five fingers. No text, logos or watermarks unless this prompt gives the exact words.")
PERFORM = [
 (r"\b(takes?|passes|passing|holds? out|hands?)\b.*\b(tablet|phone|mug|cup)\b|\btakes it\b", "Passing an object: it is held out, the other hand takes it by the edge, both hands visible, then the first hand lets go. Exactly one object; it never appears, doubles or vanishes."),
 (r"\bwalks?|walking|walk out|walks in|follows\b", "Walking: natural steps, the feet touching the floor properly, arms swinging naturally, no sliding; the camera does not follow."),
 (r"\bstands? up|stand\b|\bsits?\b|sits down", "Standing up or sitting down: the body leans, the knees bend, and the move is smooth and steady with real weight."),
 (r"\bcrush|crumple|ball\b", "Crumpling paper: both hands squeeze the same single page into one ball; no extra paper appears."),
 (r"\bshake|handshake\b", "Handshake: the right hands meet once, a firm one-second shake, then both let go."),
 (r"\bclink|touch once\b|mugs touch", "Clinking mugs: the two mugs move toward each other, touch once gently, and come back; each person keeps their own mug."),
 (r"\bpicks? up|picks the|keys\b", "Picking something up: the fingers close around it properly and lift it in one smooth movement."),
 (r"\bputs? (the|both|her|his)|sets? (both|the)|lays|places|down on\b", "Putting something down: it is lowered and placed gently, and stays exactly there afterwards."),
 (r"\bslides?\b", "Sliding the tablet: one hand pushes it flat across the glass in one smooth movement."),
 (r"\btyp", "Typing: the fingers press the keys naturally; the laptop never turns or moves."),
 (r"\bfeet|lowers her feet\b", "Feet off the desk: one foot comes down, then the other, smoothly; the shoes stay on."),
 (r"\bopens? (the )?folder|into the folder|slides the photo", "Folder: it opens a little, the one photo slides inside, the folder closes; the photo is then gone from view."),
 (r"\bsqueez", "Squeezing a hand: one gentle squeeze, the fingers staying linked."),
 (r"\bpoint", "Pointing: the hand lifts, one finger points, then the hand comes back down."),
]

def short(desc):
    return desc.split(";")[0].split(",")[0].strip()

def side(desc):
    return desc.split(";")[1].strip() if ";" in desc else ""

def secs(beat):
    if beat[0] == "say":
        return max(1, math.ceil(len(beat[2].split()) / WPS))
    t = beat[1].lower()
    return 3 if re.search(r"walks?|stands?|leaves|sits|follows|turns and", t) else 2

def plan(shot):
    """Time every beat; add a 1-second start and end so nobody talks at the first or last second."""
    rows, t = [], 0
    if shot["beats"] and shot["beats"][0][0] == "say":
        rows.append((0, 1, ("act", "everyone is still for a breath, eyes where they should be"))); t = 1
    for b in shot["beats"]:
        d = secs(b); rows.append((t, t + d, b)); t += d
    t += 1
    dur = next(x for x in (6, 10, 12, 15) if x >= t)
    rows.append((rows[-1][1], dur, ("act", "everyone keeps breathing and moving naturally, mouths shut")))
    return rows, dur

def ts(x):
    return f"0:{x:02d}"

def image_prompt(clip, shot, n):
    if clip.get("new_pictures"):
        return ("Create one picture.\n" + f"THIS PICTURE ({shot['kind']}): {shot['cam']}. The people are ordinary Nigerian staff, small in the frame, faces not the focus.\n" + LOOK)
    lock = ["Edit this picture. Keep THE SAME SCENE exactly as it is in the master:",
            f"- PLACE AND LIGHT: {clip['place']}",
            "- PEOPLE (same faces, same clothes, same side of the frame): " + "; ".join(f"{NAME[k]}: {v}" for k, v in clip["people"].items()),
            f"- PROPS (exact number, never more, never fewer): {clip['props']}" if clip["props"] else ""]
    who = shot["who"]
    face = "; ".join(f"{NAME[k]}: {v.split(', then')[0]}" for k, v in shot["faces"].items())
    hands = "; ".join(f"{NAME[k]}: {v}" for k, v in shot["hands"].items())
    gaze = ("Sienna looks straight into the lens (she is speaking to the TV audience)." if shot.get("to_camera")
            else "Nobody looks into the camera; people look at each other or at what they are doing.")
    body = [f"THIS PICTURE - SHOT {n} ({shot['kind']}):",
            f"- CAMERA: {shot['cam']}.",
            f"- IN THE PICTURE: {', '.join(NAME[k] for k in who) if who else 'the object only'}" + ("; everyone else is out of frame." if who and len(who) < len(clip['people']) else "."),
            f"- FACES: {face}." if face else "",
            f"- HANDS: {hands}." if hands else "",
            "- Any screen or paper text is spelled exactly as written here, sharp and readable." if '"' in shot["cam"] else "",
            gaze,
            "Do not change, add or remove anything else.",
            LOOK]
    return "(Upload the MASTER picture of this clip, then paste.)\n" + "\n".join(x for x in lock + body if x)

def video_prompt(clip, shot, n, nxt):
    rows, dur = plan(shot)
    who = shot["who"]
    talkers = list(dict.fromkeys(b[1] for _, _, b in rows if b[0] == "say"))
    L = [f"SET GROK TO {dur} SECONDS. START IMAGE: the picture for SHOT {n}.",
         "DO ONLY THIS, EXACTLY AS WRITTEN, WITH NO MISTAKES. One continuous shot from the start image, no cuts, no fades. Nothing that is not written here may appear: no extra words, faces, gestures, movements, objects, people or sounds."]
    if who:
        L.append("WHO IS WHO (look at the clothes): " + "; ".join(f"{NAME[k]} = {clip['people'][k].split(';')[0]}" for k in who) + ".")
    if talkers:
        L.append("ACCENT (most important): " + " ".join(f"{NAME[k]} speaks English with {ACCENT[k]}, like a Nollywood actor from Nigeria." for k in talkers)
                 + " NOT American, NOT British. Each voice is different from the others and stays the same in every clip.")
    if shot.get("to_camera"):
        L.append("EYES: SIENNA looks straight into the camera lens the whole time; she is speaking to the TV audience.")
    elif len(who) >= 2:
        L.append("EYES: " + " and ".join(NAME[k] for k in who) + " look at each other while talking and listening, unless a row says otherwise. Nobody looks into the camera.")
    elif len(who) == 1 and shot["faces"]:
        L.append(f"EYES: {NAME[who[0]]} looks at the other person just off-camera (or at what {('she' if who[0] in FEM else 'he')} is doing). Never into the camera.")
    if talkers:
        L.append("DIALOGUE: every line is spoken COMPLETELY, word for word, and finishes before the end. Only the words in quotes are spoken.")
    L.append("SECOND BY SECOND:")
    first = True
    for a, b, beat in rows:
        cells = []
        if beat[0] == "say":
            k, line, how, during = beat[1], beat[2], beat[3], beat[4]
            if k in who:
                cells.append(f"TALKING: {NAME[k]} (in {short(clip['people'][k])}) says in {'her' if k in FEM else 'his'} Nigerian accent: \"{line}\" - {how}")
            else:
                cells.append(f"VOICE FROM JUST OFF-CAMERA: {NAME[k]} says in {'her' if k in FEM else 'his'} Nigerian accent: \"{line}\" - {how}")
            quiet = [x for x in who if x != k]
            if quiet:
                cells.append("MOUTH SHUT: " + "; ".join(f"{NAME[x]} (in {short(clip['people'][x])})" for x in quiet) + f" - lips together, not talking, until {NAME[k]} stops")
            if during:
                cells.append(f"ACTION: {during}, done smoothly")
        else:
            cells.append(f"ACTION: {beat[1]}")
            cells.append("NO ONE TALKS: every mouth shut")
        if who and shot["faces"]:
            def fz(x, v):
                parts = v.split(", then ")
                if len(parts) == 1: return parts[0]
                own = [r0 for r0, _, bb in rows if bb[0] == "say" and bb[1] == x]
                switch = own[-1] if own else dur / 2          # the feeling turns when they speak (or half-way)
                return parts[0] if a < switch else parts[1]
            cells.append("FACES: " + "; ".join(f"{NAME[x]} {fz(x, shot['faces'][x])}" for x in who if x in shot["faces"]))
        if first and shot["hands"]:
            cells.append("BODY & HANDS: " + "; ".join(f"{NAME[x]} {v}" for x, v in shot["hands"].items()))
        first = False
        L.append(f"{ts(a)}-{ts(b)} | " + " | ".join(cells))
    txt = " ".join((b[1] if b[0] == "act" else (b[4] or "")) for _, _, b in rows).lower()
    notes = [note for pat, note in PERFORM if re.search(pat, txt)][:4]
    L.append("HOW TO PERFORM THE MOVEMENTS (real, smooth, no glitches): every movement has a clear start, middle and finish at a natural human speed; hands have five fingers and hold things properly; nothing appears, doubles or vanishes." + (" " + " ".join(notes) if notes else ""))
    if who:
        pos = "; ".join(f"{NAME[k]} {side(clip['people'][k])}" for k in who if side(clip['people'][k]))
        if pos: L.append(f"POSITIONS: {pos}. Nobody swaps sides.")
    if clip["props"]:
        L.append(f"PROPS (exact number the whole time): {clip['props']}")
    moving = re.search(r"walks|follows|leaves|out of|walk out", txt)
    L.append("CAMERA: locked-off still camera, exactly the framing of the start image. No zoom, pan, tilt, shake or reframing" + ("; the camera does not follow anyone who walks." if moving else "."))
    L.append("SOUND: ONLY the spoken words, clear and close. No background sound, no music, no effects." if talkers else "SOUND: complete silence (add sound later in CapCut).")
    L.append("LOOK: photorealistic cinematic film, natural colour, soft film grain, natural skin; faces stay exactly the same people as in the start image; correct eyes and hands; no flicker, morphing or ghosting. No text on screen.")
    end = f" The last moment leads straight into the next shot ({nxt['beats'][0][1] if nxt['beats'][0][0]=='act' else NAME[nxt['beats'][0][1]] + ' speaks next'})." if nxt else ""
    L.append(f"END: everyone keeps moving and breathing naturally to the last moment; no freeze. Exactly {dur} seconds.{end}")
    return "\n".join(L), dur

def build():
    pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("DVM", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))
    H1 = ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=21, spaceAfter=6, textColor=colors.HexColor("#1b1b1b"))
    H2 = ParagraphStyle("h2", fontName="DVB", fontSize=12, leading=15, spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#7a1f1f"))
    LAB = ParagraphStyle("lab", fontName="DVB", fontSize=8.5, leading=11, spaceBefore=4, textColor=colors.HexColor("#333333"))
    TXT = ParagraphStyle("t", fontName="DV", fontSize=9.5, leading=13)
    MONO = ParagraphStyle("m", fontName="DVM", fontSize=7.2, leading=9.4)
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    def box(text):
        t = Table([[Paragraph(esc(text).replace("\n", "<br/>"), MONO)]], colWidths=[17.4 * cm])
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f6f6f4")),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        return t
    story = [Paragraph("GLITCH FIX - SHOT PLAN", H1),
             Paragraph("Every glitched clip from the report, rebuilt as short single-action shots. For each clip: the MASTER image (from the report), "
                       "then for each shot one EDIT image prompt and its VIDEO prompt, joined together.", TXT), Spacer(1, 6),
             Paragraph("<b>HOW TO USE</b>", LAB),
             Paragraph("1. IMAGE: open ChatGPT, upload the clip's MASTER image (shown in this PDF) and the character sheets, paste the shot's EDIT IMAGE PROMPT. "
                       "Always edit from the MASTER, never from an edit of an edit, so the faces, clothes and room never change.<br/>"
                       "2. VIDEO: in Grok, upload that shot's new picture, set the length written on the first line, paste the VIDEO PROMPT.<br/>"
                       "3. EDIT: put the shots in order in CapCut. Short shots of one action each are what stop the glitches "
                       "(doubled mugs, vanishing phones, wrong speaker, frozen faces).<br/>"
                       "4. SOUND: the video prompts ask for the spoken words only. Add room sound and music in CapCut.", TXT),
             PageBreak()]
    total = 0
    for clip in CLIPS:
        story.append(Paragraph(esc(clip["id"]), H1))
        story.append(Paragraph("<b>What happens:</b> " + esc(clip["what"]), TXT))
        story.append(Spacer(1, 4))
        story.append(Image(str(HERE / "masters" / clip["master"]), width=17.4 * cm, height=9.79 * cm, kind="proportional"))
        story.append(Paragraph("MASTER IMAGE" + (" (reference only - see note above)" if clip.get("new_pictures") else ""), LAB))
        story.append(Paragraph("<b>Shots:</b> " + " · ".join(f"{i}. {esc(s['kind'])}" for i, s in enumerate(clip["shots"], 1)), TXT))
        for i, shot in enumerate(clip["shots"], 1):
            nxt = clip["shots"][i] if i < len(clip["shots"]) else None
            vp, dur = video_prompt(clip, shot, i, nxt)
            story.append(KeepTogether([Paragraph(f"SHOT {i} - {esc(shot['kind'])}  ({dur} s)", H2), Paragraph("EDIT IMAGE PROMPT (ChatGPT)", LAB), box(image_prompt(clip, shot, i))]))
            story.append(KeepTogether([Paragraph("VIDEO PROMPT (Grok)", LAB), box(vp)]))
            total += 1
        story.append(PageBreak())
    out = HERE / "GLITCH_FIX_SHOT_PLAN.pdf"
    SimpleDocTemplate(str(out), pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.6 * cm, bottomMargin=1.6 * cm,
                      title="Glitch Fix Shot Plan").build(story)
    # also a plain-text copy for easy copy-paste
    txt = []
    for clip in CLIPS:
        txt.append("=" * 70 + f"\n{clip['id']}\n" + "=" * 70 + f"\nWHAT HAPPENS: {clip['what']}\nMASTER IMAGE: masters/{clip['master']}\n")
        for i, shot in enumerate(clip["shots"], 1):
            nxt = clip["shots"][i] if i < len(clip["shots"]) else None
            vp, dur = video_prompt(clip, shot, i, nxt)
            txt.append(f"--- SHOT {i}: {shot['kind']} ({dur} s) ---\n[EDIT IMAGE PROMPT - ChatGPT]\n{image_prompt(clip, shot, i)}\n\n[VIDEO PROMPT - Grok]\n{vp}\n")
    (HERE / "GLITCH_FIX_SHOT_PLAN.txt").write_text("\n".join(txt))
    print("clips:", len(CLIPS), "shots:", total, "->", out)

if __name__ == "__main__":
    build()
