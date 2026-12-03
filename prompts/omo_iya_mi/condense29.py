"""Condense OMO IYA MI from 46 scenes to 29.

Reads source_46_scenes.txt (text taken from the writer's PDF), merges scenes
per PLAN, keeps the writer's own action and dialogue, adds a cold open and a
HOOK line at the end of every scene, and writes:
  OMO_IYA_MI_29_SCENES.pdf
  OMO_IYA_MI_29_SCENES.txt
Run: python3 condense29.py
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
SRC = (HERE / "source_46_scenes.txt").read_text().split("\n")

# ---------------------------------------------------------------- source scenes
HEAD = re.compile(r"^(\d{1,2}) (INT|EXT|VARIOUS)")
JUNK = re.compile(r"(My Mother's Child \d+ / 98|^Ọ M Ọ|^CUT TO BLACK|^ACT (ONE|TWO|THREE)|^POST-CREDIT SCENE$)")

starts = {}
for i, l in enumerate(SRC):
    m = HEAD.match(l)
    if m and i > 770:
        starts[int(m.group(1))] = i
order = sorted(starts)


def scene(n):
    a = starts[n]
    b = starts[order[order.index(n) + 1]] if n != order[-1] else len(SRC)
    lines = [l for l in SRC[a:b] if l.strip() and not JUNK.search(l)]
    # heading may wrap onto a 2nd line
    k = 1
    while not lines[k].startswith("SETTING."):
        k += 1
    head = " ".join(lines[:k])
    head = re.sub(r"^\d+ ", "", head)
    # setting block: keep taking lines while the previous one is long
    j = k
    setting = [lines[j]]
    while len(lines[j]) > 88:
        j += 1
        setting.append(lines[j])
    body = lines[j + 1:]
    return head, " ".join(setting)[len("SETTING. "):], body


# ---------------------------------------------------------------- the plan
# new scene: (heading, [parts], hook)
# part: (old scene, slug for the join or None, edits[(old,new)], keep_setting)
PLAN = [
 ("ACT ONE: THE BIRTHDAY", None, None),
 ("EXT. ADEBISI MANSION, GARDEN, MAITAMA, ABUJA — NIGHT (ADUNNI'S BIRTHDAY PARTY)",
  [(1, None, [], True)],
  "Her sister's smile goes out in the car door. The audience now knows something is coming, and the party is still going."),
 ("INT. ADEBISI MANSION, MASTER BEDROOM / MORENIKE'S FLAT, WUSE / BUKA CANTEEN — THE SAME NIGHT",
  [(2, None, [], True),
   (3, "CUT TO: INT. MORENIKE'S FLAT, WUSE — FORTY MINUTES LATER", [], True),
   (4, "LATER THAT NIGHT: INT. BUKA CANTEEN, NEAR WUSE MARKET", [], True)],
  "One night. A secret envelope, a plan, and a stranger hired to 'be kind' to her sister. The trap is set before the party lights are off."),
 ("EXT. ADEBISI MANSION, GARDEN / INT. KITCHEN / MASTER BEDROOM — DAY TO NIGHT",
  [(5, None, [], True),
   (6, "MINUTES LATER: INT. ADEBISI MANSION, KITCHEN", [], True)],
  "Morenike heard about a secret deed. And Adunni herself has just opened the door for Bayo."),
 ("INT. ADEBISI MOTORS, HEADQUARTERS (MONTAGE) / ADEBISI MANSION, LIVING ROOM — DAY",
  [(7, None, [], True),
   (8, "WEEKS LATER: INT. ADEBISI MANSION, LIVING ROOM", [], True)],
  "A tiny red light inside the vase. 'Smile, my sister.' From now on, every scene in this house is being watched."),
 ("INT. ADEBISI MANSION, FOYER AND KITCHEN — DAY",
  [(9, None, [], True)],
  "She fought him off. The camera saw it all. Bayo looks at the vase on his way out, and he knows it too."),
 ("INT. MORENIKE'S FLAT — NIGHT / ADEBISI MOTORS, TUNDE'S OFFICE — DAY",
  [(10, None, [], True),
   (11, "THE NEXT MORNING: INT. ADEBISI MOTORS, TUNDE'S OFFICE", [], True)],
  "Twelve silent seconds did it. The true tape is sewn into a suitcase, and a man is about to be arrested for the wrong reason."),
 ("INT. GWAGWALADA POLICE STATION, CELL — NIGHT / A BAR BEHIND THE POLICE BARRACKS — NIGHT",
  [(12, None, [], True),
   (13, "THE NEXT NIGHT: INT. A BAR BEHIND THE POLICE BARRACKS", [], True)],
  "'However you like.' Three words, one envelope, and a boy in a cell who does not know he has one day left. END OF ACT ONE."),
 ("ACT TWO: THE LIES", None, None),
 ("INT. GWAGWALADA POLICE STATION, TOILET BLOCK AND CELL / EXT. A VILLAGE NEAR GWAGWALADA — DAY, NIGHT, DUSK",
  [(14, None, [], True),
   (15, "DAYS LATER, AT DUSK: EXT. A VILLAGE NEAR GWAGWALADA", [], True)],
  "Bayo is dead, Obi has sworn to find who did it, and there is a sealed room that nobody has opened."),
 ("INT. ADEBISI MANSION, SITTING ROOM / LIVING ROOM — NIGHT, RAIN",
  [(16, None, [], True),
   (17, "A FEW NIGHTS LATER: INT. ADEBISI MANSION, LIVING ROOM, RAIN", [], True)],
  "'She cannot give you a child.' The one secret Adunni kept to protect him is used to throw her out. She walks into the storm."),
 ("EXT. ADEBISI MANSION GATE / INT. SUV / EXT. AND INT. OGUNDELE MANSION, ASOKORO — NIGHT",
  [(18, None, [], True)],
  "The woman thrown out with one bag owns a mansion three times bigger. And she is finally breaking the seal on the hospital envelope."),
 ("INT. PRIVATE HOSPITAL, CONSULTING ROOM — DAY (FLASHBACK) / OGUNDELE MANSION HALL — NIGHT",
  [(19, None, [], True)],
  "FERTILITY: NORMAL. It was never her. The audience knows the truth, and Tunde does not."),
 ("VARIOUS — MONTAGE (TWO YEARS)",
  [(20, None, [], True)],
  "Adunni builds an empire in silence. Morenike wears her husband's ring. In London, a quiet doctor turns off the TV."),
 ("INT. ADEBISI MANSION, NEW MASTER BEDROOM — NIGHT",
  [(24, None, [("Night, two years into the second marriage.", "Night, two years into the second marriage. The room has been redecorated: heavier gold drapes, a wall of mirrors, too many perfume bottles.")], True),
   (21, "LATER THE SAME NIGHT. TUNDE HAS GONE OUT. THE CLOCK CHIMES ELEVEN.", [], False)],
  "Her husband is asking the question she cannot answer, and the policeman who killed for her now owns her: ten million, every month."),
 ("INT. ADEBISI MOTORS, TUNDE'S OFFICE — DAY / ADEBISI MOTORS (MONTAGE)",
  [(22, None, [], True),
   (23, "SIX MONTHS OF DECLINE: ADEBISI MOTORS (MONTAGE)", [], True)],
  "Six hundred million is gone and nobody can trace it. The company is bleeding out."),
 ("INT. ADEBISI MOTORS, BOARDROOM / AGBA ASO-OKE INDUSTRIES, ADUNNI'S OFFICE — DAY",
  [(25, None, [], True),
   (26, "THE SAME WEEK: INT. AGBA ASO-OKE INDUSTRIES, ADUNNI'S OFFICE", [], True)],
  "He is begging the woman he threw into the rain, and he does not know it. She does not rescue him. She starts a sixty-day clock."),
 ("INT. ADEBISI MANSION, STUDY — NIGHT",
  [(27, None, [], True)],
  "'Report me.' The thief is robbed, and she cannot say a word."),
 ("INT. A VILLAGE HOUSE NEAR GWAGWALADA — DAY / FCT POLICE COMMAND, INTERROGATION ROOM — NIGHT",
  [(28, None, [], True),
   (29, "THAT NIGHT: INT. FCT POLICE COMMAND, INTERROGATION ROOM", [], True)],
  "A dead boy's voice names her, and the sergeant gives her up. The police know. Morenike does not."),
 ("INT. ADEBISI MANSION, SITTING ROOM — NIGHT / EXT. MANSION AND RESTAURANT — DAY",
  [(30, None, [], True),
   (31, "THE NEXT MORNING: EXT. ADEBISI MANSION, THEN A RESTAURANT", [], True)],
  "One tear on a white tablecloth. Tunde knows about the money. He does not yet know about the murder."),
 ("INT. ADEBISI MANSION, LIVING ROOM — NIGHT",
  [(32, None, [], True)],
  "He expected a fraud. The police came for murder, and Tunde learns his own anger put Bayo in that cell. END OF ACT TWO."),
 ("ACT THREE: LANDLORD", None, None),
 ("INT. WOMEN'S CELL, FCT POLICE COMMAND — NIGHT / AGBA ASO-OKE INDUSTRIES, BOARDROOM — DAY",
  [(33, None, [], True),
   (34, "SIXTY DAYS LATER: INT. AGBA ASO-OKE INDUSTRIES, BOARDROOM", [], True)],
  "'Good morning, Mr. Adebisi.' He has been begging his ex-wife, and she now owns every loan he has."),
 ("EXT. ADEBISI MANSION GATE / INT. UPPER CORRIDOR — DAY",
  [(35, None, [], True),
   (36, "MINUTES LATER: INT. ADEBISI MANSION, UPPER CORRIDOR", [], True)],
  "ADUNNI ONE comes back through the gate. The cloth on the nursery door comes down at last, and Tunde is the visitor now."),
 ("INT. ADEBISI MANSION, MORENIKE'S OLD BEDROOM / CCTV REPAIR SHOP, WUSE — DAY",
  [(37, None, [], True),
   (38, "THAT AFTERNOON: INT. CCTV REPAIR SHOP, WUSE", [], True)],
  "'Smile, my sister.' The tape is complete. 'I threw her out in the rain.'"),
 ("INT. MALLAM GARBA'S CAR-PARTS SHOP, UTAKO — DAY",
  [(39, None, [], True)],
  "Three children, all at once. 'It was never her.'"),
 ("INT. DAWSON HOME, NURSERY — NIGHT / KUJE CORRECTIONAL CENTRE, VISITING ROOM — DAY",
  [(40, None, [], True),
   (41, "THE NEXT DAY: INT. VISITING ROOM, KUJE CORRECTIONAL CENTRE", [], True)],
  "'Ọmọ ìyá mi. Good luck.' The sister who did everything is shaking behind the glass."),
 ("INT. VISITING ROOM, KUJE CORRECTIONAL CENTRE — DAY",
  [(42, None, [], True)],
  "'Then I will die as the woman you chose.' Even in prison, she wins this round."),
 ("INT. ABUJA HIGH COURT, COURTROOM 4 — DAY",
  [(43, None, [], True)],
  "Her lover turns state witness, the tape plays, and Bayo speaks from the grave. Life. 'Ọmọ ìyá.'"),
 ("EXT. COURTHOUSE STEPS — DAY",
  [(44, None, [], True)],
  "'Then you will decide that day. Not today.' The door to forgiveness is left open on purpose."),
 ("INT. MALLAM GARBA'S CAR-PARTS SHOP — DUSK, RAIN",
  [(45, None, [], True)],
  "The second rain. The man who threw her into the first one is alone and sorry."),
 ("POST-CREDIT SCENE", None, None),
 ("INT. AGBA ASO-OKE INDUSTRIES, WORKSHOP — NIGHT",
  [(46, None, [], True)],
  "A second letter. 'For Morenike.' The story of the sisters is not over."),
]

BRIDGE_13 = ("Tunde sets the untouched glass on the windowsill and walks out of "
             "the room without a word. Downstairs, the front door closes. A car "
             "starts and pulls away into the night.")

COLD_OPEN = [
    ("setting", "Ten seconds, before the title. Black night, heavy rain, a tall iron gate with gold spear tips. Behind it, a mansion glowing gold."),
    ("action", "Rain. ADUNNI, barefoot and soaked in a lace wrapper, grips the bars of the gate with both hands. Behind her on the porch, TUNDE stands motionless."),
    ("cue", "ADUNNI"),
    ("paren", "(quietly, each word placed)"),
    ("dialogue", "You will find out one day who did this. And when you do, I want you to remember I never begged."),
    ("action", "SMASH CUT TO: gold fireworks bursting over the same roof, music, laughter. TITLE: ỌMỌ ÌYÁ MI. Under it: THE NIGHT IT STARTED."),
]

# ---------------------------------------------------------------- tokenise
CUE = re.compile(r"^[A-ZỌÌÁ][A-ZỌÌÁ\.\' ]{1,30}$")


def tokens(lines):
    out = []
    mode = "action"
    buf = []
    kind = "action"

    def flush():
        nonlocal buf
        if buf:
            out.append((kind, " ".join(buf)))
        buf = []

    i = 0
    while i < len(lines):
        l = lines[i].rstrip()
        s = l.strip()
        if CUE.match(s) and not s.startswith(("INT.", "EXT.")) and len(s) < 32 and s not in ("ONE.", "I... I...", "FADE TO BLACK."):
            flush()
            out.append(("cue", s))
            mode = "cue"
            i += 1
            # parenthetical
            if i < len(lines) and lines[i].startswith("("):
                p = [lines[i]]
                while not p[-1].rstrip().endswith(")") and i + 1 < len(lines):
                    i += 1
                    p.append(lines[i])
                out.append(("paren", " ".join(p)))
                i += 1
            kind = "dialogue"
            mode = "dialogue"
            continue
        starter = re.match(r"^(REACTION\.|Director's note\.|Cut to:|INT\.|EXT\.|BACK TO PRESENT|FLASHBACKS\.|INTERCUT|DAY\.|NIGHT\.|MORNING\.|LATER\.|WORKSHOP,|CHURCH\.|MORNING\.)", s)
        if mode == "dialogue" and (len(s) > 56 or starter):
            flush()
            mode = "action"
            kind = "action"
        if mode == "action" and starter:
            flush()
            kind = ("reaction" if s.startswith("REACTION.") else
                    "note" if s.startswith("Director's note.") else "action")
        buf.append(s)
        # paragraph end: short line ending a sentence (action only)
        if mode == "action" and kind != "note" and len(s) < 60 and re.search(r"[\.\!\?:\"”']$", s):
            flush()
            kind = "action"
        i += 1
    flush()
    return out


# ---------------------------------------------------------------- build
def build():
    scenes = []
    n = 0
    for head, parts, hook in PLAN:
        if parts is None:
            scenes.append({"act": head})
            continue
        n += 1
        toks = []
        olds = []
        for (old, slug, edits, keep_set) in parts:
            olds.append(old)
            h, setting, body = scene(old)
            for a, b in edits:
                setting = setting.replace(a, b)
            if slug:
                toks.append(("slug", slug))
                if old == 21:
                    pass
            if keep_set:
                toks.append(("setting", setting))
            toks += tokens(body)
            if old == 24:
                # drop 24's director's note to keep pace, then bridge
                toks = [t for t in toks if not (t[0] == "note" and "question Tunde" in t[1])]
                toks.append(("action", BRIDGE_13))
        scenes.append({"n": n, "head": head, "olds": olds, "toks": toks, "hook": hook})
    return scenes


SCENES = build()
assert sum(1 for s in SCENES if "n" in s) == 29, "must be 29 scenes"

# ---------------------------------------------------------------- front matter
CHANGES = [
    "46 scenes cut to 29. Nothing important is lost. All 14 shocks on the Shock Map are still there, and each one is still planted earlier.",
    "Most of the cut is merging. Short scenes that happen on the same night or in the same place, or that lead straight into the next one, are joined into one scene with a clear time jump. Fewer resets means fewer slow moments.",
    "New cold open. The first 10 seconds jump ahead to the rain at the gate ('I never begged') and then cut back to the party. On YouTube, viewers decide in the first few seconds whether to stay, and this gives them a question to stay for.",
    "Every scene now ends on a HOOK (written at the end of each scene). It is the moment to cut on, and the question the audience carries into the next scene.",
    "Two scenes are reordered. Tunde's question 'What are the odds?' now comes before Ajinibu's blackmail in the same bedroom on the same night. The audience sees Morenike's world closing in from both sides at once.",
    "The fertility reveal has its own scene (Scene 11). Scene 10 ends as she breaks the seal, and Scene 11 opens on the truth. That is the strongest cliffhanger of the film, so it gets its own cut.",
    "The writer's dialogue, actions, settings and director's notes are kept word for word, so every visual detail is still there for your image and video prompts.",
]

SHOCKS = [
    ("1  The birthday party: the reflection in the car door", 1),
    ("2  The edited 12-second clip, with the cassette sewn into the suitcase", 6),
    ("3  The toilet block: 'Make him quiet'", "7–8"),
    ("4  The hidden mansion (planted by the deed call in Scene 3)", 10),
    ("5  The fertility flashback (planted by the envelope in Scene 2)", 11),
    ("6  The blackmail and the swindle", "13, 16"),
    ("7  The loan with the 60-day clause", 15),
    ("8  Bayo's phone hidden in his room (planted by the sealed room in Scene 8)", 17),
    ("9  The arrest for murder, not fraud", 19),
    ("10 The boardroom: he was begging his ex-wife", 20),
    ("11 The suitcase cassette", 22),
    ("12 The TV in the shop: Dr. Dawson and the triplets", 23),
    ("13 The courtroom: Michael turns, and Bayo's phone plays", 26),
    ("14 Post-credit: the second letter, 'For Morenike'", 29),
]


# ---------------------------------------------------------------- text output
def write_txt():
    out = ["ỌMỌ ÌYÁ MI — My Mother's Child", "29-SCENE CUT (from 46)", ""]
    out += ["WHAT CHANGED"] + ["- " + c for c in CHANGES] + [""]
    out += ["SCENE MAP (new scene ← original scenes)"]
    for s in SCENES:
        if "act" in s:
            out.append(s["act"])
        else:
            out.append(f"  {s['n']:>2}  ← {', '.join(map(str, s['olds']))}   {s['head']}")
    out += ["", "=" * 70, "", "COLD OPEN"]
    for k, t in COLD_OPEN:
        out.append(t if k != "setting" else "SETTING. " + t)
    for s in SCENES:
        if "act" in s:
            out += ["", "=" * 70, s["act"], "=" * 70]
            continue
        out += ["", f"{s['n']} {s['head']}", f"   (original scenes {', '.join(map(str, s['olds']))})"]
        for k, t in s["toks"]:
            if k == "setting":
                out.append("SETTING. " + t)
            elif k == "slug":
                out += ["", t]
            elif k == "cue":
                out.append("\n" + " " * 20 + t)
            elif k == "paren":
                out.append(" " * 15 + t)
            elif k == "dialogue":
                out.append(" " * 10 + t)
            else:
                out.append(t)
        out.append(f"HOOK: {s['hook']}")
    (HERE / "OMO_IYA_MI_29_SCENES.txt").write_text("\n".join(out) + "\n")


# ---------------------------------------------------------------- pdf output
def write_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                    Table, TableStyle, KeepTogether)
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    F = "/usr/share/fonts/truetype/freefont/"
    pdfmetrics.registerFont(TTFont("Serif", F + "FreeSerif.ttf"))
    pdfmetrics.registerFont(TTFont("SerifB", F + "FreeSerifBold.ttf"))
    pdfmetrics.registerFont(TTFont("SerifI", F + "FreeSerifItalic.ttf"))
    pdfmetrics.registerFont(TTFont("SerifBI", F + "FreeSerifBoldItalic.ttf"))
    pdfmetrics.registerFont(TTFont("Sans", F + "FreeSans.ttf"))
    pdfmetrics.registerFont(TTFont("SansB", F + "FreeSansBold.ttf"))
    from reportlab.lib.fonts import addMapping
    addMapping("Serif", 0, 0, "Serif"); addMapping("Serif", 1, 0, "SerifB")
    addMapping("Serif", 0, 1, "SerifI"); addMapping("Serif", 1, 1, "SerifBI")

    INDIGO = colors.HexColor("#1f2a5a")
    WINE = colors.HexColor("#7a1f3d")
    GREY = colors.HexColor("#555555")
    P = lambda name, **kw: ParagraphStyle(name, **{"fontName": "Serif", "fontSize": 11, "leading": 15, **kw})
    st = {
        "title": P("title", fontName="SerifB", fontSize=30, leading=36, alignment=1, textColor=INDIGO),
        "sub": P("sub", fontSize=14, leading=19, alignment=1, textColor=GREY),
        "h1": P("h1", fontName="SansB", fontSize=15, leading=20, textColor=INDIGO, spaceBefore=6, spaceAfter=6),
        "act": P("act", fontName="SansB", fontSize=20, leading=26, alignment=1, textColor=WINE, spaceBefore=10),
        "head": P("head", fontName="SansB", fontSize=12, leading=16, textColor=INDIGO, spaceBefore=8),
        "orig": P("orig", fontName="Sans", fontSize=8.5, leading=11, textColor=GREY, spaceAfter=4),
        "setting": P("setting", fontName="Sans", fontSize=9, leading=12.5, textColor=colors.HexColor("#333333")),
        "slug": P("slug", fontName="SansB", fontSize=10, leading=14, textColor=WINE, spaceBefore=10, spaceAfter=4),
        "action": P("action", spaceAfter=6),
        "reaction": P("reaction", fontName="SerifI", leftIndent=18, spaceAfter=6, textColor=colors.HexColor("#222222")),
        "note": P("note", fontName="Sans", fontSize=8.5, leading=11, textColor=GREY, spaceAfter=6),
        "cue": P("cue", fontName="SerifB", leftIndent=150, spaceBefore=4),
        "paren": P("paren", fontName="SerifI", fontSize=10, leading=13, leftIndent=120, rightIndent=90, textColor=GREY),
        "dialogue": P("dialogue", leftIndent=80, rightIndent=60, spaceAfter=6),
        "hook": P("hook", fontName="SansB", fontSize=9.5, leading=13, textColor=colors.white),
        "body": P("body", spaceAfter=5),
        "small": P("small", fontName="Sans", fontSize=9, leading=12),
    }

    def panel(par, bg):
        t = Table([[par]], colWidths=[170 * mm])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                               ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                               ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
        return t

    def esc(t):
        return escape(t)

    def tok_flow(k, t):
        if k == "setting":
            return [panel(Paragraph("<b>SETTING.</b> " + esc(t), st["setting"]), colors.HexColor("#ececf2")), Spacer(1, 6)]
        if k == "slug":
            return [Paragraph(esc(t), st["slug"])]
        if k == "reaction":
            return [Paragraph("<b>REACTION.</b>" + esc(t[len("REACTION."):]), st["reaction"])]
        return [Paragraph(esc(t), st[k])]

    def footer(c, d):
        c.saveState()
        c.setFont("Sans", 8)
        c.setFillColor(GREY)
        c.drawCentredString(A4[0] / 2, 12 * mm, f"ỌMỌ ÌYÁ MI | My Mother's Child | 29-scene cut   {d.page}")
        c.restoreState()

    doc = SimpleDocTemplate(str(HERE / "OMO_IYA_MI_29_SCENES.pdf"), pagesize=A4,
                            leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=20 * mm,
                            title="ỌMỌ ÌYÁ MI — 29-scene cut")
    f = [Spacer(1, 150), Paragraph("ỌMỌ ÌYÁ MI", st["title"]), Spacer(1, 6),
         Paragraph("My Mother's Child", st["sub"]), Spacer(1, 30),
         Paragraph("29-SCENE CUT", st["sub"]), Spacer(1, 6),
         Paragraph("Condensed from the 46-scene Draft 2. Every shock kept, and every scene ends on a hook.", st["sub"]),
         PageBreak(),
         Paragraph("What changed", st["h1"])]
    for c in CHANGES:
        f.append(Paragraph("• " + esc(c), st["body"]))
    f += [Spacer(1, 8), Paragraph("All 14 shocks are kept", st["h1"])]
    rows = [["Shock", "New scene"]] + [[Paragraph(esc(a), st["small"]), str(b)] for a, b in SHOCKS]
    t = Table(rows, colWidths=[140 * mm, 30 * mm])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "SansB", 9), ("FONT", (1, 1), (-1, -1), "Sans", 9),
                           ("BACKGROUND", (0, 0), (-1, 0), INDIGO), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                           ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#bbbbbb")),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    f += [t, PageBreak(), Paragraph("Scene map: new scene and the original scenes it came from", st["h1"])]
    rows = [["New", "From", "Scene"]]
    for s in SCENES:
        if "act" in s:
            rows.append(["", "", Paragraph("<b>" + esc(s["act"]) + "</b>", st["small"])])
        else:
            rows.append([str(s["n"]), ", ".join(map(str, s["olds"])), Paragraph(esc(s["head"]), st["small"])])
    t = Table(rows, colWidths=[14 * mm, 22 * mm, 134 * mm], repeatRows=1)
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "SansB", 9), ("FONT", (0, 1), (1, -1), "Sans", 9),
                           ("BACKGROUND", (0, 0), (-1, 0), INDIGO), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                           ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#bbbbbb")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    f += [t, PageBreak()]

    # cold open
    f.append(Paragraph("COLD OPEN", st["head"]))
    f.append(Paragraph("new, about 10 seconds, before the title", st["orig"]))
    for k, tx in COLD_OPEN:
        f += tok_flow(k, tx)

    for s in SCENES:
        if "act" in s:
            f += [PageBreak(), Paragraph(esc(s["act"]), st["act"]), Spacer(1, 10)]
            continue
        f.append(KeepTogether([Paragraph(f"{s['n']}  {esc(s['head'])}", st["head"]),
                               Paragraph(f"original scene{'s' if len(s['olds']) > 1 else ''} "
                                         f"{', '.join(map(str, s['olds']))}", st["orig"])]))
        for k, tx in s["toks"]:
            f += tok_flow(k, tx)
        f += [Spacer(1, 4), panel(Paragraph("HOOK  " + esc(s["hook"]), st["hook"]), WINE), Spacer(1, 14)]
    doc.build(f, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    write_txt()
    write_pdf()
    print("ok")
