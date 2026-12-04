"""The new ending: old scenes 21-32 merged into scenes 21, 22 and 23 (25 shots each).

Reads ending3/ending_21_23.txt (same director format as directed/*.txt, plus TITLE / SET / WEAR per scene),
and writes into final_ending/:
  Scene_21_IMAGES.txt                       image prompts (ChatGPT), PICTURE 1 / PICTURE 2 layout like Scenes 17-20
  Scene_21_VIDEO.txt                        video prompts (Grok), one per shot, PRO v4 style
  Scene_21_VIDEO_one_clip_per_picture.txt   video prompts (Grok), one clip per picture of the image file
Run:  python3 ending3.py
"""
import re
from pathlib import Path
import render_all as r
import pro2
import pro4
import multiclip
import merge27

HERE = Path(__file__).parent
SRC = HERE / "ending3" / "ending_21_23.txt"
OUT = HERE / "final_ending"
NEW = ("21", "22", "23")


def load():
    text = SRC.read_text()
    body, _, faces = text.partition("\n## FACES")
    for key in [k for k in r.FACES if k[0].split(".")[0] in NEW]:
        del r.FACES[key]                      # old Scene 21-23 faces must not leak into the new scenes
    for line in faces.splitlines():
        if line.strip() and not line.startswith("#") and line.count("|") == 2:
            i, k, e = [x.strip() for x in line.split("|")]
            r.FACES[(i, k)] = e
    text = body
    for block in re.split(r"(?m)^(?=## )", text):
        m = re.match(r"## (\d+) \|", block)
        if not m:
            continue
        scn = m.group(1)
        title = re.search(r"^TITLE: (.+)$", block, re.M).group(1).strip()
        setting = re.search(r"^SET: (.+)$", block, re.M).group(1).strip()
        wear = {}
        for part in re.search(r"^WEAR: (.+)$", block, re.M).group(1).split(";"):
            if "=" in part:
                k, v = part.split("=", 1)
                wear[k.strip()] = v.strip()
        dsl = r.parse_dsl(block)[scn]
        r.SCENES[scn] = {"num": scn, "title": title, "set": setting, "wear": wear, "shots": []}
        r.MOODS[scn] = dsl["mood"]
        r.ALL[scn] = dsl["shots"]
        r.BLOCK[scn] = []
        r.STATE[scn] = []
        r.FROZEN.pop(scn, None)


# One place per picture: (words to look for, the place, its light). First match wins.
PLACES = {
    "21": [
        (r"gazebo", "Behind a vine-covered wooden gazebo in the garden of the Adenuga mansion: thick green vines, palm trees and the lawn behind.",
         "Hot bright afternoon sun, sharp shadows under the vines."),
        (r"lawn|microphone|crowd|two hundred", "The big green lawn of the Adenuga mansion near the black iron gate: rows of white plastic chairs, a microphone stand at the front, palm trees around.",
         "Bright warm morning sun, clear blue sky, happy colours."),
        (r"driveway|by his car", "The paved driveway of the white Adenuga mansion, with palm trees and the lawn beside it.",
         "Bright warm morning sun, clear blue sky."),
        (r"upstairs window", "An upstairs window inside the Adenuga mansion: heavy cream curtains, the garden seen below through the glass.",
         "Soft indoor shade at the curtain, bright sun outside the glass."),
        (r"garden|fountain", "The green garden of the Adenuga mansion: palm trees, trimmed hedges and a stone fountain with water flowing.",
         "Bright sunny morning, warm gold light, water sparkling."),
        (r"grand hall|easel", "The grand hall of the Adenuga mansion: polished marble floor, a curved staircase, tall windows with the curtains open, a covered easel.",
         "Bright sunny day pouring in through the tall windows, warm and golden."),
        (r"rehab|standing frame", "A sunny rehab room in the Adenuga mansion: a metal standing frame, exercise mats, tall windows.",
         "Bright morning sun through the windows, fresh and hopeful."),
        (r"mansion|façade|curtains sliding", "The white Adenuga mansion from outside: a white façade with tall windows, palm trees and a green lawn.",
         "Bright morning sun, clear blue sky, colour coming back."),
        (r"recovery|hospital bed|doorway", "A bright private-hospital recovery room: a hospital bed with white sheets, a heart monitor, window blinds.",
         "Soft early sunrise through the blinds, gentle and warm."),
        (r"corridor|theatre", "A quiet private-hospital corridor: a red light above the closed operating theatre door, a row of chairs.",
         "Grey-blue dawn turning gold at the windows."),
    ],
    "22": [
        (r"ward|ikeja|car park|public hospital", "A long female ward in a public hospital in Ikeja: rows of iron beds, a ceiling fan, the last bed by the window.",
         "Dim, tired fluorescent tubes at night, but every face clearly lit."),
        (r"bedroom|en-suite|tablet", "Chief's big bedroom in the Adenuga mansion at night: curtains closed, one bedside lamp, a tall mirror, a side door to the en-suite.",
         "Night, one warm lamp, cold blue shadows in the corners."),
        (r"driveway|iron gate|side gate", "The long paved driveway of the Adenuga mansion down to a black iron gate, palm trees on both sides.",
         "Hard bright afternoon daylight."),
        (r"front steps", "The front steps of the white Adenuga mansion, the driveway below.",
         "Hard bright afternoon daylight."),
        (r"curtains sliding|mansion at night", "The white Adenuga mansion from outside at night.",
         "Night: the lit windows going dark one by one."),
        (r"grand hall|lift|portrait", "The grand hall of the Adenuga mansion: polished marble floor, a curved staircase, a lift door, a huge portrait of a smiling woman in a gold gele.",
         "Hard bright daylight from the tall windows."),
    ],
    "23": [
        (r"corridor", "A public-hospital corridor outside the ward door: pale green walls, a bench, a notice board.",
         "Tired fluorescent light at night, faces clearly lit."),
        (r"ward", "A long female ward in a public hospital in Ikeja: rows of iron beds, a ceiling fan, the last bed by the window.",
         "Dim fluorescent light at night, warmed by a bedside lamp, faces clearly lit."),
        (r"rehab|parallel bars|rain", "The rehab room of the Adenuga mansion at night: long parallel bars, exercise mats, rain running down the tall windows.",
         "Warm lamps inside, dark rainy night outside the glass."),
        (r"tower|reporters", "Outside the gold glass Adenuga Crest Tower in Lagos: reporters with cameras by the entrance.",
         "Fresh bright morning sun on the glass."),
        (r"boardroom", "A 40th-floor boardroom: a long dark table, twelve leather chairs, tall windows over Lagos, heavy wooden double doors.",
         "Cool bright morning daylight through the glass."),
        (r"bedroom|window", "Chief's bedroom in the Adenuga mansion: a big window looking down on the driveway and the black iron gate.",
         "Rich golden-hour sunlight through the window."),
        (r"staircase|stairs", "The grand staircase of the Adenuga mansion: twenty-two marble steps, a polished banister, a big portrait at its foot.",
         "Warm golden-hour light, every lamp on."),
        (r"dining", "The dining hall of the Adenuga mansion: a long table with a white cloth, full of food and candles.",
         "Warm candlelight and golden evening light."),
        (r"garden|fountain|bench", "The garden of the Adenuga mansion: a stone fountain with water flowing, a stone bench, palm trees.",
         "The last warm orange sunset, long soft shadows."),
    ],
}


def _place(scn, s):
    blk = re.sub(r"^ENTRANCE / EXIT SHOT:[^.]*\.\s*", "", s.get("_block") or s.get("block") or "")
    key = blk.split(":")[0] if ":" in blk[:45] else blk
    for txt in (key, blk + " " + s["frame"] + " " + s["title"]):
        for pat, place, light in PLACES.get(scn, []):
            if re.search(pat, txt, re.I):
                return place, light
    return None


_old_setting_for = r._setting_for
def _setting_for(scn, s):
    p = _place(scn, s)
    return p[0] if p else _old_setting_for(scn, s)
r._setting_for = _setting_for

_old_flow2 = r.image_flow2
def _image_flow2(scn, s, *a, **k):
    CUR["s"] = s
    txt = _old_flow2(scn, s, *a, **k)
    if scn in PLACES:
        txt = re.sub(r"(?m)^SETTING: .*$", lambda m_: "SETTING: " + r._flow_clean(_setting_for(scn, s)), txt, count=1)
    return txt
r.image_flow2 = _image_flow2


# Clothes follow the place: (words in the place sentence, outfit). First match wins; no match = the WEAR line.
HOSP = r"hospital|ward|corridor"
WEAR_AT = {
    "21": {"chief": [(HOSP, "a light-blue patient gown"), (r".", "an orange-and-green ankara shirt and dark trousers")],
           "femi": [(HOSP, "a dark green polo shirt and beige chinos"), (r".", "a tailored black suit with a light blue shirt")],
           "ireti": [(r".", "a light-blue scrubs top and white trousers")]},
    "22": {"chief": [(HOSP, "a royal-blue agbada with a matching fila"), (r".", "a red-and-black ankara shirt and dark trousers")],
           "ireti": [(r"grand hall", "a light-blue scrubs top and white trousers, brown slippers"),
                     (r".", "a light-blue scrubs top and white trousers, barefoot")],
           "femi": [(r"grand hall|driveway|front steps", "a tailored black suit with a light blue shirt and a dark blue tie"),
                    (r".", "a tailored black suit with a light blue shirt, the dark blue tie pulled loose")]},
    "23": {"chief": [(r"rehab", "a white vest and grey track trousers"), (r"boardroom|tower", "a cream agbada, holding an ivory-handled cane"),
                     (r".", "a royal-blue agbada with a matching fila")],
           "ireti": [(r"boardroom|tower", "a simple neat navy dress"), (HOSP + r"|rehab", "a light-blue scrubs top and white trousers"),
                     (r".", "an elegant peach lace blouse and wrapper")],
           "femi": [(r"boardroom|tower", "a navy three-piece suit"), (r".", "a tailored black suit with a light blue shirt, the tie pulled loose")],
           "segun": [(HOSP, "a charcoal suit"), (r".", "a sky-blue senator kaftan")]},
}
CUR = {"s": None}


def _wear(scn, k):
    s = CUR["s"]
    if s is None or k not in WEAR_AT.get(scn, {}):
        return None
    place = _setting_for(scn, s) + " " + (s.get("_block") or "")
    for pat, outfit in WEAR_AT[scn][k]:
        if re.search(pat, place, re.I):
            return outfit


def _with_wear(fn):
    def wrapped(k, scn, *a, **kw):
        w = _wear(scn, k)
        if w is None:
            return fn(k, scn, *a, **kw)
        old = r.SCENES[scn]["wear"].get(k)
        r.SCENES[scn]["wear"][k] = w
        try:
            return fn(k, scn, *a, **kw)
        finally:
            r.SCENES[scn]["wear"][k] = old
    return wrapped
r.flow_look = _with_wear(r.flow_look)
r.ident = _with_wear(r.ident)

_old_lock = r._lock_block
def _lock_block(scn, group, master):
    CUR["s"] = master
    return _old_lock(scn, group, master)
r._lock_block = _lock_block


# Chief and Mallam Audu are both older bearded men: ChatGPT keeps giving Audu Chief's face.
# Describe them as clearly different men, and say it out loud in every picture that has both.
AUDU_OLD = "an older man with a grey-white beard and a white embroidered cap"
AUDU_NEW = ("a lean, thin-faced northern man in his early sixties, a narrow face with high cheekbones, a SHORT neat grey-white beard "
            "trimmed close to the jaw, bright kind eyes, a white embroidered cap")
CHIEF_OLD = "an elderly man with short snow-white hair and a full white beard"
CHIEF_NEW = ("a very old, broad-framed man of seventy-five, a wide heavy face with deep wrinkles, heavy-lidded tired eyes, "
             "short snow-white hair (no cap), a FULL thick snow-white beard")
TWO_MEN = ("TWO DIFFERENT MEN - NEVER THE SAME FACE: CHIEF ADENUGA and MALLAM AUDU are two different people with two different faces. "
           "Copy CHIEF ADENUGA's face ONLY from Chief's character sheet and MALLAM AUDU's face ONLY from Mallam Audu's character sheet. "
           "Chief: wide heavy face, deep wrinkles, heavy-lidded eyes, bare snow-white hair, full thick white beard. "
           "Mallam Audu: lean narrow face, high cheekbones, short trimmed grey-white beard, bright eyes, a white embroidered cap (on his head or in his hand). "
           "Do not copy Chief's face onto Mallam Audu.")


def _two_men(txt, who=("chief", "audu")):
    txt = txt.replace(AUDU_OLD, AUDU_NEW)                 # Audu always gets his own, clearly different face
    if "chief" in who and "audu" in who and "MALLAM AUDU" in txt and "CHIEF ADENUGA" in txt:
        txt = txt.replace(AUDU_OLD, AUDU_NEW).replace(CHIEF_OLD, CHIEF_NEW)
        if TWO_MEN not in txt:
            txt = re.sub(r"(?m)^(THIS PICTURE:)", TWO_MEN + "\n\\1", txt, count=1) if "THIS PICTURE:" in txt else txt + "\n" + TWO_MEN
    return txt


def shots_of(scn):
    shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in r.ALL[scn]], scn)
    shots = r.plan_continuity([dict(x, who=list(x["who"])) for x in shots], scn)
    for i, s in enumerate(shots):
        s["_next"] = shots[i + 1] if i + 1 < len(shots) else None
        s["_change"] = r.find_change(scn, s)
        if s["_change"] and s["_change"]["kind"] == "CRYING" and i + 1 < len(shots) and s["_change"]["who"] in shots[i + 1]["who"]:
            shots[i + 1]["_red_eyes"] = s["_change"]["who"]
    for s in shots:
        p = _place(scn, s)
        if p and not s.get("mood"):
            s["mood"] = p[1]
        r.check(scn, s)
    return shots


def start_images(scn, shots):
    masters, last_key, out = {}, None, {}
    for s in shots:
        if s["who"] and s.get("timeline"):
            r.image(scn, s)
        key = r.loc_key(s)
        if key == "INHERIT":
            key = last_key
        if key and key in masters:
            img = r.chatgpt_edit(scn, s, masters[key])
        else:
            if key:
                masters[key] = s
            img = r.chatgpt_master(scn, s) if key else r.image_flow2(scn, s)
        out[s["id"]] = img.strip()
        last_key = key or last_key
    return out


def main():
    load()
    OUT.mkdir(exist_ok=True)
    multiclip.IMG_DIR = OUT
    def tag(sc, s_, k):
        CUR["s"] = s_
        w = _wear(sc, k)
        if w:                                  # the clothes of THIS place, never ones carried over from another place
            base = merge27.who_tag(sc, k).partition(" in ")[0]
            return f"{base} in {re.split(r' with |, ', r._flow_clean(w))[0]}"
        return pro2.shot_tag(sc, s_, k, merge27.who_tag)
    for scn in NEW:
        shots = shots_of(scn)
        r.write_image_files_v2(OUT, scn, shots, start_images(scn, shots))
        f = OUT / f"Scene_{scn}_IMAGES.txt"
        f.write_text("".join(_two_men(part) for part in re.split(r"(?m)(?=^\[PICTURE )", f.read_text())))
        title = r.SCENES[scn]["title"].split("|")[0].strip()
        pics = merge27.pic_info(scn)
        blocks = []
        for s in shots:
            CUR["s"] = s
            s["_pic"] = pics.get(s["id"])
            merge27.timed_from_images(scn, s)
            b = ("=" * 70 + f"\nSHOT {s['id']} | {s['title']}\n" + "=" * 70 + "\n"
                 + pro4.video_pro4(scn, s, f"PICTURE 1 of shot {s['id']}", tag, merge27.clean_action) + "\n")
            blocks.append(b)
        (OUT / f"Scene_{scn}_VIDEO.txt").write_text(
            f"SCENE {scn}: {title} - VIDEO PROMPTS (Grok) - ONE PROMPT PER SHOT\n"
            "Upload PICTURE 1 of the shot, set Grok to the length and quality on the first line, paste the whole prompt.\n\n"
            + "\n".join(blocks))
        clips = multiclip.build(scn, shots, tag, merge27.clean_action)
        (OUT / f"Scene_{scn}_VIDEO_one_clip_per_picture.txt").write_text(
            f"SCENE {scn}: {title} - VIDEO PROMPTS (Grok) - ONE CLIP PER PICTURE\n"
            "Every shot has its pictures (PICTURE 1, PICTURE 2) as in the Scene image file. Each picture is the start of its own clip.\n"
            "For each clip: upload the picture named on its first line, set the seconds, sound ON, paste the prompt.\n"
            "In CapCut put the clips of a shot one after another and trim as the IN CAPCUT line says.\n\n"
            + "\n".join(clips))
        npics = len(re.findall(r"^\[PICTURE", (OUT / f"Scene_{scn}_IMAGES.txt").read_text(), re.M))
        print(f"Scene {scn}: {len(shots)} shots, {npics} pictures, {len(clips)} clips")


if __name__ == "__main__":
    main()
