"""Busy Bisi: single source for the script, prompts, PDF and page. Edit here, then run build.py."""

TITLE = "I Have No Time to Exercise... So I Use the Kettle (Meet Busy Bisi)"

IMG_STYLE = ("Style: a finished frame from a high-end 3D animated family feature film. Appealing stylised proportions, big expressive eyes, "
 "soft light glowing through skin, touchable fabric, wood and enamel textures, rich global illumination, shallow depth of field. "
 "It looks handcrafted by an animation team: natural poses with real weight, small imperfections, matte skin and worn fabric, soft believable light. Never plastic, waxy, glossy or over-sharpened. "
 "Palette of coral, teal and marigold with warm navy shadows. 16:9 landscape. No captions, logos, watermark or extra text.")
VID_STYLE = ("High-end 3D animated family feature film, expressive character animation with clear anticipation, squash and stretch and follow-through, "
 "rich cinematic lighting, coral, teal and marigold palette.")
VID_KEEP = ("Keep faces, outfits, headwrap, proportions and room layout exactly as in the reference images. One continuous shot. "
 "Hands and feet stay natural. No captions, no new text, no extra characters.")

OUTFIT = {
 "pj": "an oversized teal sleep T-shirt, marigold pyjama bottoms with tiny white stars, one striped sock and one spotty sock, no shoes",
 "gym": "a marigold T-shirt, teal leggings, cream socks that do not match, teal stripes on her right foot and teal spots on her left foot, pulled up so both show, and white trainers with coral laces",
 "pjslip": "an oversized teal sleep T-shirt, marigold pyjama bottoms with tiny white stars, one striped sock, one spotty sock and fluffy pink slippers",
 "gymsock": "a marigold T-shirt and teal leggings, a white trainer with coral laces over the striped sock on her standing foot, and only a spotty sock on the lifted foot",
 "gymslip": "a marigold T-shirt, teal leggings, cream socks that do not match, teal stripes on her right foot and teal spots on her left foot, pulled up so both show, and fluffy pink slippers",
}
WRAP = {
 1: "her coral and teal headwrap has completely collapsed and flops over one eye",
 2: "her coral and teal headwrap droops to one side",
 3: "her coral and teal headwrap sits half up, with a hopeful wobble",
 4: "her coral and teal headwrap stands nearly tall",
 5: "her coral and teal headwrap stands gloriously tall, like a crown",
}
CHARS = {
 "B": dict(name="Bisi", ref="C1 Bisi", role="The hero. Working mum, warm and dramatic, British-Nigerian voice.",
   lock="Bisi, matching the attached Bisi picture exactly (the picture wins over any words here): a warm British-Nigerian mum in her late thirties with rich deep brown skin, round cheeks, big round dark brown eyes, thick dark eyebrows, a wide bright smile, a soft, strong, curvy build, a big coral headwrap with teal swirls tied in a large bow at the front, and short dark locs with gold and teal beads peeking out behind"),
 "K": dict(name="Mr Kettle", ref="C4 Mr Kettle", role="Her coach and butler. Deep, bossy, a bit posh.",
   lock="Mr Kettle, a chubby polished-silver electric kettle with two kind eyes, heavy eyebrows, a grand curled dark moustache under his short spout, and a teal glass window in his belly that shows the water level"),
 "S": dict(name="Sofa Voice", ref="C5 Sofa Voice", role="The enemy, but a cuddly one. Slow, sleepy, whispery.",
   lock="Sofa Voice, a small grey droopy cloud with half-shut sleepy eyes, a pouty mouth and wispy trailing arms, made of cushion stuffing and mist"),
 "T": dict(name="Tobi", ref="C6 Tobi", role="Three years old. High, giggly, copies everything.",
   lock="Tobi, a round-cheeked three-year-old British-Nigerian boy with short curly hair, in green dinosaur pyjamas with a hood of soft spikes and a stubby tail"),
 "A": dict(name="Ada", ref="C7 Ada", role="Eleven. Flat, unimpressed, secretly loves this.",
   lock="Ada, a tall slim eleven-year-old British-Nigerian girl with long box braids, one raised eyebrow, an oversized lilac hoodie, school trousers and a phone in her hand"),
}

WARDROBE = ("a tall, chunky, old honey-coloured oak wardrobe with two doors, a gently curved top with a small carved sun in the centre, "
 "two round brass knobs and short rounded feet. One striped sock hangs from the left knob and one spotty sock hangs from the right knob")

SETTINGS = [
 dict(id="L1", name="Bisi's bedroom, 6:45am", scenes="1, 2",
  use="Where she wakes and the foam words land.",
  p="An empty, lived-in bedroom in a London terraced house at 6:45 in the morning. A big soft bed with a rumpled marigold duvet sits centre-left, facing camera. Teal walls, a coral throw, a wooden bedside table with a round coral twin-bell alarm clock showing quarter to seven, a cold cup of tea and one child's shoe. Family drawings are taped to the wall. Thin blue dawn light comes through half-open curtains on the right, with one warm gold sunbeam crossing the floor. There is clear open space above the bed for giant 3D words. On the right side of the room, angled slightly towards us and fully visible from top to feet, stands "+WARDROBE+". Its doors are shut but bulging, clearly overstuffed, with a coral scarf and one teal legging leg trapped in the gap between them. A round coral rug lies on the wooden floor in front of it. A small gap in the bedroom door shows a dim hallway. Camera: wide shot at bed height, 24mm lens. Mood: sleepy, tender, a little messy."),
 dict(id="L2", name="The wardrobe", scenes="2",
  use="The clothes explosion. Attach your finished L1 so it is the same wardrobe.",
  p="Using the attached bedroom picture exactly, move the camera closer to the same wardrobe. Do not redesign it. It is "+WARDROBE+". Now both doors are flung wide open. Inside, it is packed to bursting with colourful clothes: school shirts, scarves, a sequin dress, leggings and T-shirts spilling from the shelves and rail, with teal leggings and a marigold T-shirt easy to spot in the middle. A warm golden light glows from inside. A few clothes have already tumbled onto the same round coral rug. Same teal walls, same wooden floor, same dawn light, with a corner of the marigold bed at the left edge. Clear floor in front of the wardrobe for a person to stand. Camera: straight on, slightly low, 28mm lens, whole wardrobe in frame. Mood: comic, magical, about to explode."),
 dict(id="L3", name="The kitchen, main view", scenes="3, 4, 6, 9",
  use="The home of the film. Make this one perfect first; L4, L5 and L10 are built from it.",
  p="An empty family kitchen in a London terraced house, early morning. Teal shaker cupboards, warm wooden worktops, cream tiles, terracotta floor. A sturdy wooden counter runs across the back at hip height, with a large open area of floor in front of it where a person can exercise. On the counter, far right and well back from the edge, is an empty round marigold mat where a kettle belongs. A window over the sink on the left pours in golden sunrise light. A coral fridge covered in children's drawings stands on the right beside a doorway to a dim living room. A blank wall calendar hangs between window and fridge. School bags, lunchboxes and one lost shoe sit on the floor at the edges. Camera: wide, eye level, straight on, 28mm lens, floor visible so feet can always be seen. Mood: warm, busy, loved."),
 dict(id="L4", name="Kitchen counter close-up", scenes="3, 4, 7",
  use="Mr Kettle's stage and the Fruit Bowl. Attach L3 so it matches.",
  p="Using the attached kitchen exactly, a close view along the warm wooden kitchen worktop. An empty round marigold mat sits centre frame like a tiny stage, lit by a golden sunbeam from the left. Behind it, cream tiles and hanging mugs fall softly out of focus. A teal mug with the hand-painted words MAMA FUEL stands to the left. Camera: counter height, 50mm lens, very shallow focus. Mood: a small theatre before the star walks on."),
 dict(id="L5", name="Kitchen doorway", scenes="4, 9",
  use="Where Ada leans, Tobi runs past and Sofa Voice creeps in. Attach L3.",
  p="Using the attached kitchen exactly, the view from the kitchen counter towards the open doorway. The kitchen side is warm and golden, with the coral fridge on the right. Through the doorway is a dim blue-grey living room with a huge soft grey sofa sagging invitingly, cushions dented, blanket half on the floor. The line between gold light and grey light falls exactly at the door frame. Camera: medium wide, 35mm lens. Mood: cosy temptation."),
 dict(id="L6", name="Title stage: Bisi + Kettle", scenes="2",
  use="The Bisi + Kettle = Workout card.",
  p="An empty stylised studio stage for an animated title card. A seamless coral backdrop curves into a coral floor, with a big marigold sunburst rising behind the centre. Two round teal pedestals stand left and right with a clear gap between them, and open space on the far right third. Soft theatrical spotlights, a few floating sparkles, gentle floor reflections. Camera: straight on, symmetrical, 35mm lens. Mood: bold, playful, showbiz."),
 dict(id="L7", name="Form studio, split in two", scenes="5",
  use="Stop on the left, Do This on the right. Attach L11 so the purple matches.",
  p="An empty stylised studio split exactly down the middle by a clean vertical line. The left half is a dusty red room with dim, slightly crooked lighting and a scuffed floor. The right half is the bright violet purple of the attached workout stage, with clean light and a polished floor. Both halves have the same simple wooden counter at the back and the same round floor mat in the centre, seen from the same angle. Camera: straight on, eye level, 35mm lens, full floor visible. Mood: clear, graphic, easy to read at a glance."),
 dict(id="L8", name="Hallway and stairs", scenes="6",
  use="Day 1 giraffe legs and Week 1 laundry.",
  p="An empty narrow hallway in a London terraced house, looking up a wooden staircase with a coral runner and white banister. Marigold walls covered in mismatched family photo frames, coats piled on hooks, small wellies in a row, one lonely shoe on the third step. Soft morning light falls from a window at the top of the stairs. Camera: low angle from the bottom step, 24mm lens, every step visible. Mood: homely, slightly heroic, like a mountain."),
 dict(id="L9", name="Street and bus stop", scenes="6",
  use="Week 4 victory run.",
  people=True,
  p="A busy, bustling London high street on a bright morning after rain, full of life. Both sides of the pavement are packed with friendly background people of many ages and backgrounds: commuters with coffees and umbrellas, a parent with a pushchair, school children with backpacks, an older couple with a shopping trolley, a cyclist, a dog walker with a scruffy little dog. A cheerful stallholder serves a small queue at a fruit and veg stall piled with plantain, yams and oranges. A row of small colourful shopfronts with open doors, striped awnings and pavement cafe tables. The road is busy with a black cab, a delivery van and bicycles. A red double-decker bus waits at the stop in the distance with a queue of people getting on. A plane tree drops golden leaves, pigeons flutter up, steam rises from coffee cups, and wet pavement reflects coral and gold. One clear, open strip of pavement runs down the centre from the foreground to the bus, with nobody standing in it. The background people are smaller, slightly soft in focus, and busy with their own morning; nobody looks at the camera. All shop signs, the bus and the van are blank. Camera: low angle, 24mm lens, deep perspective towards the bus. Mood: triumphant, fresh, noisy, alive."),
 dict(id="L10", name="The Oya stage: kitchen after the beat drops", scenes="9",
  use="The final dance. Attach L3 so people recognise the kitchen.",
  p="The attached kitchen magically transformed into a concert stage, same layout and same camera. Cupboards glow from inside in coral, teal and marigold, saucepan lids hang above like stage lights, the terracotta floor has become a glowing chequered dance floor, steam rolls along the ground like stage smoke, and odd socks hang overhead like carnival bunting. The window shows a huge golden sunrise. A clear dance area fills the left two thirds; the right third stays calm and uncluttered. Camera: wide, slightly low, 24mm lens. Mood: pure joy."),
 dict(id="L11", name="The purple workout stage", scenes="4",
  use="Where the whole workout happens. Make this one early, straight after the kitchen.",
  p="An empty, stylised 3D workout stage in rich violet purple. A seamless purple backdrop curves smoothly into a purple floor, slightly lighter in the centre like a soft spotlight, deeper purple at the edges. One sturdy waist-high wooden counter block stands at the back left, safe to hold for balance. A small round teal pedestal with a marigold mat stands at the back right, well away from it, where a kettle belongs. Large clear floor in the middle for exercising. A few soft lilac bubbles float in the air. The top right corner is plain purple and completely empty. Camera: wide, eye level, straight on, 28mm lens, whole floor visible so feet can always be seen. Mood: energetic, clean, playful, nothing to distract from the exercise."),
]

SET_STYLE = IMG_STYLE.replace("Appealing stylised proportions, big expressive eyes, soft light glowing through skin, touchable", "Appealing stylised shapes, touchable")

SHEETS = [
 dict(id="C1", name="Bisi: turnaround", attach="Mary's saved Bisi picture",
  p="Character model sheet of the woman in the attached picture. Keep her face, skin tone, body shape and headwrap exactly the same. Four full-body views side by side on a plain warm-white background: front, three-quarter, side and back. Relaxed standing pose, arms slightly away from the body, both feet flat and fully visible. She wears "+OUTFIT["gym"]+". Even soft studio light, same height and scale in every view."),
 dict(id="C2", name="Bisi: pyjamas and faces", attach="C1",
  p="Character sheet of the same woman as in the attached sheet, identical face and build. Left side: one full-body front view wearing "+OUTFIT["pj"]+". Right side: a grid of six head-and-shoulders expressions: exhausted with one eye open, suspicious side-eye, outraged \"who?!\", determined grin, out-of-breath laugh, joyful singing. Plain warm-white background, even soft light."),
 dict(id="C3", name="Bisi: the five headwrap levels", attach="C1",
  p="Five head-and-shoulders portraits of the same woman as in the attached sheet, in a row from left to right on a plain warm-white background. Only the coral headwrap and her energy change. One: collapsed over one eye, exhausted. Two: drooping to one side, awake. Three: half up and wobbling, smiling. Four: nearly tall, glowing. Five: gloriously tall like a crown, radiant. Same framing, scale and light in all five."),
 dict(id="C4", name="Mr Kettle", attach="Nothing",
  p="Character sheet of "+CHARS["K"]["lock"]+". Plain warm-white background. Top row: front, side and back views. Bottom row: five expressions: one eye opening, polite bow, bossy pointing with his handle, straining as he starts to boil, proud with steam rising straight up. The belly window shows water still, lightly bubbling, half full of bubbles and completely full of bubbles. Polished metal with small warm reflections, a little scuffed and loved."),
 dict(id="C5", name="Sofa Voice", attach="Nothing",
  p="Character sheet of "+CHARS["S"]["lock"]+". Plain pale background. Front and side views, then five poses: whispering in someone's ear, sprawled like a melted cushion, tugging with wispy arms, startled and blown sideways, sulking with a tiny rain drip. Cuddly and funny, never frightening."),
 dict(id="C6", name="Tobi", attach="C1, for family likeness",
  p="Character sheet of "+CHARS["T"]["lock"]+". He clearly belongs to the family of the woman in the attached sheet. Plain warm-white background. Front, side and back views, then four poses: arms up shouting, wobbly toddler squat with his bottom out, giggling on the floor, reaching up with grabby hands. Barefoot, chubby, full of energy."),
 dict(id="C7", name="Ada", attach="C1, for family likeness",
  p="Character sheet of "+CHARS["A"]["lock"]+". She clearly belongs to the family of the woman in the attached sheet. Plain warm-white background. Front, side and back views, then four expressions: giant eye-roll, flat stare over her phone, caught in the act, trying not to smile."),
 dict(id="C8", name="Family height line-up", attach="C1, C4, C5, C6, C7",
  p="Line-up of every attached character standing together on one ground line against a plain warm-white background, for scale. Left to right: Ada, Bisi, Tobi, then Mr Kettle on a hip-high wooden stool and Sofa Voice floating at Bisi's shoulder height. Ada reaches Bisi's chin, Tobi reaches Bisi's hip. Keep every character exactly as in their own sheet. Even soft light."),
]

# Shots: id, seconds, title, cast, outfit, headwrap level, setting, extra refs, voice, screen text, sound, start frame, camera, action, note
SCENES = [
 dict(n=1, title="The foam wall", why="We meet a tired mum. The world hands her an excuse, and she breaks it with her fist.", shots=[
  dict(d=5, t="Ping ping! The alarm wakes her", cast="B", fit="pj", wrap=1, loc="L1", refs="C2",
   look="wearing an oversized teal sleep T-shirt slipping off one shoulder; her coral and teal headwrap has slipped sideways, and both eyes are visible",
   keep="Her face, headwrap, beaded locs, T-shirt and the bedroom stay exactly as in the reference image. One continuous shot, no text, no extra characters.",
   voice=[], screen="", sound="One soft snore, then a loud old-fashioned alarm bell, bed creak, tired groan",
   img="Close shot of Bisi fast asleep on her back in bed, seen from the front and slightly above. Her head is sunk into a big marigold pillow, eyes closed, mouth hanging open, a tiny drop of drool at the corner. The marigold duvet is pulled up to her chest. Behind her on the right, slightly out of focus, the warm bedside lamp glows over a red twin-bell alarm clock showing 6:45 on the wooden bedside table. Warm, cosy light. No motion lines around the clock. Camera: close, 40mm lens, her face sharp.",
   cam="Starts on her face from the front, then glides smoothly round to her side as she rises, with the clock still visible behind her",
   act="0 to 1 second: she sleeps, chest rising and falling, one soft snore, the clock still. 1 to 3 seconds: the red alarm clock in the background rings, rattling and hopping from side to side, without the camera zooming in on it. Her eyebrows twitch, her mouth snaps shut and her eyes open slowly, heavy and confused. 3 to 5 seconds: she groans and lifts her head and shoulders, pushing up on her elbows as the duvet slides down, while the camera glides round to her side. The video ends while she is only halfway up, still rising.",
   note="Cut while she is still moving up. 1B then starts with her flopped back down on the duvet, which is the joke: she nearly made it."),
  dict(d=7, t="The sofa is calling my name", cast="B", fit="pj", wrap=1, loc="L1", refs="C2 and your finished frame 1A",
   look="wearing an oversized teal sleep T-shirt slipping off one shoulder; her coral and teal headwrap has slipped sideways, and both eyes are visible",
   keep="Her face, headwrap, beaded locs, T-shirt and the bedroom stay exactly as in the reference image. One continuous shot, no text, no extra characters.",
   voice=[("Bisi","Oh, I'm tired. The children are still sleeping, and the sofa is calling my name.")], screen="", sound="Huge yawn, quiet sleepy room. The alarm has stopped",
   img="Extreme close-up of Bisi flopped down on her marigold duvet, her cheek almost resting on it, head tilted. Heavy eyelids, red tired half-crossed eyes with a little sleep crust in the corners, pillow crease on her cheek, mouth hanging open at the start of a yawn, a small drop of drool. Behind her, soft and blurred, the warm lamp and the red twin-bell alarm clock. No motion lines around the clock. Camera: very close, 50mm lens, her face sharp.",
   cam="Locked extreme close-up with a very slow push-in",
   act="0 to 1.5 seconds: her mouth stretches into one huge slow yawn, eyes squeezing shut, nose scrunching. 1.5 to 2.5 seconds: the yawn melts into her first sentence. 2.5 to 4.5 seconds: she says the children are sleeping, eyelids drooping. 4.5 to 6.5 seconds: she says the sofa is calling her name, eyes sliding dreamily to one side. 6.5 to 7 seconds: a tiny lazy smile, eyelids sinking.",
   note="The smile at the end is where the sofa wins. Cut from there to the foam words in 1C."),
  dict(d=3, t="The words land", cast="B", fit="pj", wrap=1, loc="L1", refs="C2 and your finished frame 1B",
   look="wearing an oversized teal sleep T-shirt slipping off one shoulder; her coral and teal headwrap has slipped sideways and collapsed messily over her forehead, and both eyes are visible",
   voice=[("Bisi","I don't even have time to work out!")], screen="I DON'T EVEN HAVE TIME TO WORK OUT (white cloud foam letters, inside the picture)", sound="Three soft airy puffs, one for each line, then silence",
   keep="Bisi's face, headwrap and T-shirt and the bedroom stay exactly as in the reference images. The letters keep the same spelling, order and shape and stay readable. One continuous shot, natural hands, no other text.",
   img="Close shot from directly in front of Bisi, who is sitting up in bed facing the camera. Big, puffy, pure white letters made of soft cloud foam, like thick sky clouds mixed with shaving foam, float in the air between her and the camera, right in front of her chest and chin. They are stacked in three centred lines that read exactly: \"I DON'T EVEN\" / \"HAVE TIME\" / \"TO WORK OUT\". The letters are chunky, rounded and fluffy, with soft pale blue shadows in their folds and little wisps of foam drifting off the edges, and every letter is complete and easy to read. They fill the lower two thirds of the frame. Above them, in the top third, Bisi's face peeks over the words, close and large: tired puffy eyes looking down at the letters, eyebrows raised, deeply unimpressed. A tiny blob of white foam sits on the tip of her nose. The bedroom behind her is dark, blue and softly blurred so the white letters stand out brightly. One warm gold sunbeam glows along the edges of the foam. Camera: close shot, straight on at her eye level, 40mm lens, the letters and her eyes both sharp.",
   cam="Locked close shot from directly in front of her, 40mm, very slow push-in",
   act="The white cloud foam letters have just puffed into place in front of her and are still bouncing softly, like whipped cream. She groans her line, leans back a little in surprise, then reads the words and her eyes slowly narrow.",
   note="Generate 5 seconds and keep the best 3. If the letters go wobbly, hold the still picture and add three quick puffs in CapCut."),
  dict(d=2, t="The slap: \"WHO?!\"", cast="B", fit="pj", wrap=2, loc="L1", refs="C2 and your finished frame 1C",
   look="wearing an oversized teal sleep T-shirt slipping off one shoulder; her coral and teal headwrap has slipped sideways but is starting to lift, and both eyes are visible",
   voice=[("Bisi","WHO?!")], screen="", sound="Quick whoosh, big soft foam POOF, tiny pattering blobs",
   keep="Bisi's face, headwrap, T-shirt and the bedroom stay exactly as in the reference images. Her hand stays natural with five fingers. The foam letters break apart and never form new words. One continuous shot, no other text.",
   img="Close shot from directly in front of Bisi, sitting up in bed, a split second before she slaps the words away. The same big, puffy white cloud foam letters float in front of her chest, still whole, in three centred lines that read exactly: \"I DON'T EVEN\" / \"HAVE TIME\" / \"TO WORK OUT\". Bisi has raised one arm high beside her head, elbow bent and pulled back, palm open and fingers spread, wound up like she is about to swat an annoying fly. Her open hand is large and clear in the upper right of the frame. Her shoulders are twisted with the wind-up and she leans forward over the letters. Her face is close and fully visible above the words: eyebrows crashed down, eyes suddenly wide awake and locked on the letters, nostrils flared, lips pressed tight, offended and very funny. The letters nearest her hand are already bending away and squashing together, as if they are scared of her, with little wisps of foam blowing off. The bedroom behind is soft, blue and blurred, and a warm gold sunbeam lights her raised hand. Camera: close shot, straight on at her eye level, 35mm lens, her face, her hand and the letters all sharp.",
   cam="Close shot, straight on, 35mm, held still for the wind-up, then a fast push-in to her face on the slap",
   act="Her raised hand pulls back a tiny bit further and holds for one beat while the foam letters tremble. Then she slaps hard across the front of her, right to left, sweeping straight through all three lines. The white cloud letters burst into fluffy puffs and soft blobs that fly sideways and past the lens, with a flash of slow motion on the impact. Her hand follows through out of frame. The air clears, gold sunlight pours in, and her outraged face fills the gap with a streak of foam on her cheek. She shouts one word: \"Who?!\"",
   note="This is the trailer moment. Generate 5 seconds, make five or six takes, and cut to the best 2, starting just before the hand moves."),
 ]),
 dict(n=2, title="Oya, Mama, Move!", why="The excuse is gone, so the whole room wakes up with her. By the end she is dressed and in her trainers.", shots=[
  dict(d=3, t="She turns to leave the bed: Oya, Mama, Move!", cast="B", fit="pj", wrap=3, loc="L1", refs="C2 and your finished frame 1D",
   voice=[("Bisi","Oya, Mama, Move!")], screen="OYA, MAMA, MOVE!", sound="Duvet whoosh, mattress creak, jingle hits on \"Oya\", sharp whip whoosh as the camera snaps right",
   keep="Bisi's face, pyjamas, headwrap and socks and the bedroom stay exactly as in the reference images. Natural hands and feet. Her face stays serious. One continuous shot, no text, no extra characters.",
   img="Medium close shot of Bisi in the middle of turning to get out of bed, caught at the exact moment before she stands up. She is still sitting on the edge of the mattress. Her body is twisting quickly towards the right side of the frame: her head and shoulders have already turned, and her hips and legs are following. Her legs are swinging over the side of the bed, one striped-sock foot just about to touch the floor, the spotty-sock foot still coming off the mattress. One hand pushes down hard on the mattress to lift herself, and the other is throwing the marigold duvet off behind her. She leans forward, weight already shifting onto her front foot, about to rise. Her face is turned three-quarters to the right, large and clear: completely serious and focused, eyebrows low, eyes locked on something off to the right, jaw set, mouth firmly closed, like someone with urgent business. She is not smiling. Her fluffy pink slippers wait on the floor right beneath her feet. The last white puffs of cloud foam drift in the air behind her. Strong gold sunrise light comes from the right and catches her face; the rest of the room is soft blue. Camera: at her eye level beside the bed, 35mm lens, Bisi on the left half of the frame from her head to her feet, with clear space on the right where she is looking, her face sharp, slight motion blur on the duvet and her swinging legs.",
   cam="Eye level beside the bed, 35mm, still for a beat, then one violent whip pan to the right",
   act="She finishes the turn fast: duvet flying off, both feet landing in her slippers, hand pushing off the mattress. She looks hard to the right, completely serious, and growls her line like an order. The moment she starts to rise off the bed, the camera whips hard to the right ahead of her, the whole room smearing into fast horizontal blur, and stops dead on the honey-oak wardrobe.",
   note="The joke is how serious she is, so no smile. Cut to 2B in the middle of the blur and it will feel like one move. We never need to see her walk to the wardrobe."),
  dict(d=3, t="Her hand opens the wardrobe", cast="B", fit="pjslip", wrap=3, loc="L2", refs="L1 and C1, for her skin tone and hand",
   who="Only Bisi's hand and bare forearm are in the picture: a soft, strong woman's hand with deep brown skin, short neat natural nails and no jewellery, matching the skin tone in the attached Bisi picture. Do not show her face, hair, headwrap, body or reflection.",
   keep="Only one hand and forearm are ever visible, with five natural fingers. Her face and body never enter the picture. The wardrobe stays exactly as in the reference images. One continuous shot, no text.",
   voice=[], screen="", sound="Song drops to just the drum, brass knob click, long old wooden creak, soft flump of fabric",
   img="Extreme close shot of a hand opening an old wardrobe. Only the hand and part of the bare forearm are visible, reaching in from the left edge of the frame. The fingers are wrapped firmly around the round brass knob of the right-hand door of the honey-oak wardrobe, pulling it open. A spotty sock hangs from the knob and swings with the movement. The door is already halfway open, and through the wide gap we can clearly see the inside, crammed from top to bottom with old clothes: faded T-shirts, creased school shirts, stretched cardigans, worn jeans, a forgotten sequin party dress, tangled scarves and odd socks, squashed together on the rail and stuffed onto the shelves, bulging outwards as if they might fall. A sleeve is already flopping out through the gap. Warm golden light glows from deep inside, lighting the fingers and the brass, with tiny specks of dust floating in it. Worn wood grain and scratches are visible on the door. The rest of the room is dark, soft and blurred. Camera: extreme close shot at the height of the knob, 60mm lens, the hand and knob sharp in the foreground, the old clothes clear just behind.",
   cam="Extreme close shot at knob height, 60mm, still at first, then a slow push past the hand towards the clothes",
   act="The hand grips the brass knob, tightens, and pulls the door wide open with one strong tug. The spotty sock swings. Golden light spills out across the fingers and dust floats up. The packed old clothes bulge forward, a sleeve flops out, and one old T-shirt slides off the shelf and falls. The hand lets go of the knob and plunges in among the clothes.",
   note="Cut in from the whip pan at the end of 2A, and cut out as the hand plunges in, straight to 2C where she pulls out her gym clothes."),
  dict(d=4, t="Behind the door: shirt, then trousers", cast="B", fit="pjslip", wrap=3, loc="L1", attach="1. The picture of Bisi behind the open door, stepping back on the rug. 2. The picture of Bisi from behind, for her natural arms, back and headwrap",
   who="Bisi, as in Picture 1.",
   keep="The door stays still and always hides her face. She throws one piece at a time: right hand first with the yellow T-shirt, then left hand with the blue-green leggings. Each throw goes backwards over her shoulder, elbow folded, wrist bent back. Exactly two arms, the same length and thickness, with natural hands that never change shape. She stays in her pyjamas. The wardrobe and room stay exactly as in the reference image. One continuous shot, no text, no extra characters.",
   voice=[], screen="", sound="Song kicks back in, a fabric whoosh on each throw, one on each beat",
   img="""STRICT EDIT of Picture 1. Family-friendly 3D animated film. Change only Bisi's pose and the clothes in her hands. Keep everything else the same.

PICTURE 1 is the base image. PICTURE 2 shows how Bisi's back, shoulders, arms, hands and headwrap should look. Use it for natural anatomy only, not for its camera angle or background.

DO NOT CHANGE: the honey-oak wardrobe, the open door, its brass knob and hanging spotty sock, the closed wood beside it, the bed, rug, lamp, clock, drawings, window, curtains, laundry basket, lighting, colours, camera angle and framing. No shelves and no clothes are visible inside the wardrobe.

THE MOMENT: Bisi is in a hurry, looking into the wardrobe and throwing clothes backwards over her shoulders, one hand after the other. This picture is the start of the first throw. Her right hand is about to throw the T-shirt. Her left hand is waiting with the trousers.

HER POSITION: she stands on the rug beside the open door, facing the wardrobe, turned away from us so we see her back at a three-quarter angle. Her head leans in behind the door, so the door completely hides her face. The back of her coral and teal headwrap and a few beaded locs show past the edge of the door, joined naturally to her neck and shoulders. Both of her shoulders are clear of the door. Same teal pyjama top, starry marigold bottoms, odd socks and pink slippers, with one foot stepping back.

RIGHT ARM, throwing now: raised and folded. Her elbow is bent sharply and points up and forward, towards the wardrobe. Her hand is just above and behind her right shoulder, with the wrist bent back and the palm facing the ceiling, the way a person tosses something over their shoulder without looking. Her fingers hold the collar of the plain yellow T-shirt, which streams out behind her towards the left of the picture.

LEFT ARM, waiting its turn: lowered and relaxed at her left side, elbow slightly bent, a little away from her body. Her hand holds the blue-green leggings by the waistband, and both legs of the leggings hang straight down.

The two arms are clearly separate, with empty space between them. Each hand holds one piece of clothing only. No hand is on the doorknob.

QUALITY: believable human proportions, both arms equal in length and thickness and joined naturally at the shoulders, two hands with four fingers and a thumb each, soft natural fabric folds. No speed lines, no extra limbs, no floating clothes, no text.""",
   cam="Locked medium-wide view, 35mm, very slight push-in",
   act="On the first beat, Bisi's right hand flicks the yellow T-shirt swiftly back over her right shoulder, wrist snapping back, and it flies away to the left and drops onto the bed. Her right arm comes down and reaches into the wardrobe behind the door. On the second beat, her left arm lifts, the elbow folds, the wrist bends back, and she flicks the blue-green leggings over her left shoulder in the same way. The leggings twirl through the gold light towards the camera until they cover the whole lens. Her body rocks naturally from side to side with each throw.",
   note="If the video tool throws both at once, make two short clips. For the second picture, edit the finished first one: Bisi has already thrown the yellow T-shirt and it lies on the bed. Her right arm is lowered and reaches behind the door. Her left arm is now raised and folded, wrist bent back over her left shoulder, holding the blue-green leggings, about to throw them. Keep everything else the same. Cut to 2D while the leggings cover the lens, where she is wearing both."),
  dict(d=3, t="The spin change", cast="B", fit="gymslip", wrap=3, loc="L1", refs="C1",
   voice=[], screen="", sound="Spin whoosh, two sock snaps on the beat",
   img="Full-length shot of Bisi mid-spin on the round coral rug, fully dressed in her exercise clothes. A swirl of gold sparkles spirals around her. Her arms are out and one foot is lifted, showing a spotty sock and a fluffy pink slipper.",
   cam="Full shot, 35mm, half-circle orbit around her",
   act="The ring of gold sparkles whirls around her like a carousel and then drops away. She lands the spin in a proud hands-on-hips pose. She looks down, sees one striped sock and one spotty sock and shrugs happily. Then she notices she is still in her fluffy pink slippers, and gives us a look.",
   note="She is already dressed at the start. The change happens while the clothes cover the lens at the end of 2C, so nobody is ever undressed on screen."),
  dict(d=3, t="The Slipper Switch", keep="Only the shoes transform. The bedroom, clothes and socks stay exactly as in the reference images. One continuous shot, natural feet, no text.", cast="B", fit="gymslip", wrap=3, loc="L1", refs="C1",
   voice=[], screen="", sound="Foot stamp, sparkle whoosh, two trainer squeaks",
   img="Very low close-up at floor level in the bedroom. Bisi's two feet in fluffy pink slippers, one striped sock and one spotty sock, one foot raised to stamp on the round coral rug. Gold sparkles are beginning to gather around the raised slipper.",
   cam="Floor-level close-up, 35mm, locked",
   act="The foot stamps down on the rug. A ring of gold sparkles bursts outward. The pink slippers spin like tops and become white trainers with coral laces. She bounces twice on her toes, ready to go.",
   note="Best as a first-and-last-frame clip. The end frame is the same bedroom shot with trainers on."),
 ]),
 dict(n=3, title="Bisi + Kettle", why="She meets her kettle, tells us from her kitchen to join in, and his steam whisks us to the purple workout stage.", shots=[
  dict(d=4, t="Bisi + Kettle", cast="BK", fit="gym", wrap=3, loc="L6", refs="C1, C4",
   voice=[("Bisi","Not a kettlebell... my KETTLE."),("Mr Kettle","Good morning, madam.")], screen="BISI + KETTLE = WORKOUT, then: No gym. No time. Just a kettle.", sound="Ding on the plus sign, ding on the equals, little cup clink",
   img="Symmetrical title-card shot. Bisi stands on the left round pedestal in a proud pose. Mr Kettle stands on the right pedestal, small but very dignified. An ordinary black iron kettlebell sits on the floor between them, being ignored. The space between and to the right of them is clear for graphics.",
   cam="Locked symmetrical wide shot, 35mm, slow push-in",
   act="Bisi looks at the kettlebell, shakes her head and rolls it out of frame with her foot. She presents Mr Kettle with both hands. He opens one eye, twirls his moustache with a puff of steam and gives a small formal bow.",
   note="Add the + and = signs and the words in CapCut so they stay sharp."),
  dict(d=3, t="The backdrop becomes the kitchen", keep="Bisi and Mr Kettle stay exactly as in the reference images while the set around them changes into the attached kitchen. One continuous shot, natural hands and feet, no text.", cast="BK", fit="gym", wrap=3, loc="L6", refs="C1, C4, L3",
   voice=[], screen="", sound="Big paper-fold whoosh, birds, sunshine chord",
   img="Bisi and Mr Kettle on their two teal pedestals in front of the coral backdrop and marigold sunburst. Bisi has just clicked her fingers. The coral backdrop is starting to split down the middle, and golden kitchen light pours through the gap.",
   cam="Locked wide shot, 28mm, slow pull-back",
   act="The coral backdrop folds open like a giant pop-up book. Behind it her real kitchen unfolds: cupboards, window, fridge. The sunburst becomes the sunrise in the window. Mr Kettle's pedestal turns into the kitchen counter under him, and Bisi hops down onto the kitchen floor.",
   note="Best as a first-and-last-frame clip. The end frame is your finished frame 3C."),
  dict(d=7, t="You as well!", cast="BK", fit="gym", wrap=3, loc="L3", refs="C1, C4",
   voice=[("Bisi","I'm going to exercise with the kettle. And you as well! When he whistles, we're done.")], screen="Exercise with me!", sound="Upbeat track kicks in, kettle switch click",
   img="Wide shot of the sunny kitchen. Bisi stands centre on the open floor in her exercise clothes with both feet visible, pointing straight at us with a big inviting grin. Mr Kettle sits on his marigold mat at the back right of the counter.",
   cam="Wide to medium, 28mm, smooth dolly-in",
   act="She points a thumb at Mr Kettle, then points right down the lens at us on \"you as well\" and beckons us up off our sofas. She reaches back, clicks his switch with one finger and bounces into position, ready to start."),
  dict(d=4, t="Purple steam: Kettle Clock is ON", keep="Mr Kettle stays exactly as in the reference images. The only change is the purple steam filling the frame. One continuous shot, no text, no extra characters.", cast="K", fit="", wrap=0, loc="L4", refs="C4, L11",
   voice=[("Mr Kettle","Kettle Clock is ON. Begin, madam.")], screen="KETTLE CLOCK: ON", sound="Ding, big steam whoosh, low bubbling starts",
   img="Heroic close-up of Mr Kettle on his round marigold mat, chin up like a drill sergeant, sunbeam catching his silver side, a few bubbles rising in his teal belly window.",
   cam="Low close-up, 50mm, fast push-in then hold",
   act="His eyebrows drop, his moustache stiffens and he gives the order. The belly window lights up and the bubbles start to climb. Then he puffs out one huge cloud of glittering purple steam that rolls towards the lens until the whole frame is purple.",
   note="This is the transition. Cut on the fully purple frame, then fade up on 4A, so the steam seems to clear and she is on the purple stage."),
 ]),
 dict(n=4, title="The Kettle Clock workout", why="Three real rounds on the purple stage, clean enough to follow along. Round 1 is Bisi, Round 2 is the children, Round 3 is the fight with the sofa.", shots=[
  dict(d=8, t="Round 1: the first squat", cast="B", fit="gym", wrap=3, loc="L11", refs="C1", rnd="Round 1", reps="Squat 1",
   voice=[("Bisi","Round one! Feet hip-width. Bottom back, like there's a chair. Knees follow your toes. And up!"),("Mr Kettle","One.")], screen="ROUND 1 · Feet hip-width · Bottom back · Knees follow toes · counter 1", sound="Beat starts, soft tick for each tip",
   img="Three-quarter full-body shot of Bisi standing tall in the centre of the purple stage, about to squat: feet hip-width, arms forward for balance, the wooden counter block within easy reach beside her. Both feet and knees are fully visible.",
   cam="Locked full-body three-quarter view, 40mm",
   act="She lowers slowly into one careful squat, showing each step: feet planted, hips back, knees in line with her toes, heels flat, chest proud. She pauses at the bottom, then pushes up to standing with a grin."),
  dict(d=9, t="Hi, I'm Bisi", cast="BK", fit="gym", wrap=3, loc="L11", refs="C1, C4", rnd="Round 1", reps="Squats 2–4",
   voice=[("Bisi","Hi, I'm Bisi! Working mum of two. Full-time job, part-time referee, and full-time finder of lost shoes.")], screen="Bisi, working mum · counter 2, 3, 4 · Tired? Half squats count.", sound="Steady beat locked to the squats, quiet bubbling",
   img="Wide full-body front view of Bisi standing in the centre of the purple stage, feet hip-width, facing us, smiling. Mr Kettle watches from his round pedestal at the back right. Lots of floor visible.",
   cam="Locked wide shot, 28mm, whole body in frame",
   act="She does three slow, even squats at about three seconds each while introducing herself. Heels flat, knees over toes, chest up, standing fully tall each time. Mr Kettle nods on every rep.",
   note="This is your master squat clip. Get it perfect, because you can reuse it whenever a later take breaks."),
  dict(d=9, t="Cold tea, odd socks", cast="B", fit="gym", wrap=3, loc="L11", refs="C1", rnd="Round 1", reps="Squats 5–7",
   voice=[("Bisi","My socks never match. My tea is always cold. An hour at the gym? I can't finish a cup of tea in an hour!"),("Mr Kettle","Five.")], screen="counter 5, 6, 7", sound="Beat, a sad little tea \"plop\"",
   img="Side-on full-body view of Bisi halfway down a squat with excellent form, talking to us over her shoulder. Beside her on the wooden counter block sits her teal MAMA FUEL mug with an ice-cold skin on the tea. Her striped and spotty socks are clearly visible.",
   cam="Side view, 35mm, slow sideways track",
   act="She squats three times at an even pace while chatting to us. Each time she rises she looks at the cold tea with more disappointment."),
  dict(d=9, t="The deal", cast="B", fit="gym", wrap=3, loc="L11", refs="C1", rnd="Round 1", reps="Squats 8–10",
   voice=[("Bisi","So I made a deal with myself. If I can't find an hour, I'll steal minutes. And... ten!"),("Mr Kettle","Ten.")], screen="counter 8, 9, 10 · Stolen minutes > no minutes", sound="Music lifts, ding on ten",
   img="Medium front shot of Bisi from the knees up, rising out of a squat towards camera with a mischievous look, a violet spotlight behind her making a bright rim of light.",
   cam="Medium shot, 50mm, camera rises and falls with her",
   act="She keeps squatting to the beat and tells us her secret plan. On \"steal\" she glances left and right like a thief. On the last rep she pops up tall with both arms high."),
  dict(d=8, t="Tiptoes", cast="B", fit="gym", wrap=3, loc="L11", refs="C1", rnd="Round 1", reps="Calf raises 1–5",
   voice=[("Bisi","Now hold the counter. Up on your tiptoes... and slowly down. Ten of these.")], screen="CALF RAISES · counter 1 to 5", sound="Plucky strings going up and down",
   img="Low three-quarter view. Bisi holds the wooden counter block with both hands, rising on her tiptoes, heels high, body tall and straight. Her trainers and odd socks are large in the foreground.",
   cam="Low angle, 35mm, slow tilt from heels up to her face",
   act="She rises smoothly onto her toes and lowers her heels slowly, again and again in an even rhythm, both hands resting on the counter."),
  dict(d=7, t="Spirit in Lagos", cast="B", fit="gym", wrap=2, loc="L11", refs="C1", rnd="Round 1", reps="Calf raises 6–10",
   voice=[("Bisi","Ooh. My body is here, but my spirit has gone to Lagos.")], screen="counter 6 to 10", sound="Wobbly violin, tiny ghostly highlife trumpet",
   img="Medium shot of Bisi holding the counter, knees wobbling, eyes crossed. A small see-through golden spirit version of her, wearing sunglasses and pulling a tiny suitcase, floats up out of the top of her headwrap.",
   cam="Medium shot, 50mm, gentle sway",
   act="She wobbles dramatically but keeps both hands on the counter. Her tiny golden spirit waves goodbye and floats up and away with its suitcase. She looks up, grabs it by the ankle and stuffs it back in."),

  dict(d=8, t="Round 2: Tobi arrives", cast="BT", fit="gym", wrap=3, loc="L11", refs="C1, C6", rnd="Round 2", reps="Squats 1–3",
   voice=[("Tobi","Me too! Me too!"),("Bisi","Round two! And look who's joining. This is Tobi. He's three.")], screen="ROUND 2 · counter 1, 2, 3 · Tobi, 3", sound="Toddler giggle, bouncy bass joins in",
   img="Wide full-body front view. Bisi is standing ready on the left. Tobi waddles into the space on the right, arms up, dinosaur tail swinging. Both have plenty of open purple floor around them, well away from Mr Kettle.",
   cam="Locked wide shot, 28mm",
   act="Tobi waddles in and plants himself beside her. Bisi squats properly. He copies her with his bottom stuck out much too far, half a beat late, and is delighted with himself."),
  dict(d=8, t="Small power station", cast="BT", fit="gym", wrap=3, loc="L11", refs="C1, C6", rnd="Round 2", reps="Squats 4–6",
   voice=[("Bisi","He has the energy of a small power station."),("Tobi","Mummy! Again!"),("Mr Kettle","Five.")], screen="counter 4, 5, 6", sound="Electric fizz, giggle",
   img="Medium-wide shot at toddler height. Tobi bounces in a squat in the foreground with tiny cartoon sparks of energy around his dinosaur spikes. Bisi squats behind him, amused and slightly afraid of him.",
   cam="Toddler-height medium wide, 28mm, slow push-in",
   act="Tobi squats four times for every one of hers, faster and faster, tail thumping the floor. Little gold sparks pop off his hood. Bisi keeps her own slow, steady squat and raises her eyebrows at us."),
  dict(d=7, t="Ada is not impressed", cast="BA", fit="gym", wrap=3, loc="L11", refs="C1, C7", rnd="Round 2", reps="Squats 7–8",
   voice=[("Bisi","That's Ada. Eleven. She thinks I'm embarrassing."),("Ada","Because you are, Mum.")], screen="counter 7, 8 · Ada, 11", sound="Record scratch on Ada's line, then the beat comes back",
   img="Ada leans on the wooden counter block in the foreground left, looking at her phone, one eyebrow raised. Behind her, softly out of focus, Bisi is squatting cheerfully under the violet spotlight.",
   cam="Medium shot on Ada, 50mm, focus pulls from Ada to Bisi and back",
   act="Without looking up from her phone Ada delivers her line. Behind her Bisi sinks out of view in a squat and rises again, beaming. Ada rolls her eyes with her whole head."),
  dict(d=7, t="Three shoes", cast="BT", fit="gym", wrap=3, loc="L11", refs="C1, C6", rnd="Round 2", reps="Squats 9–10",
   voice=[("Bisi","Two children. Four shoes. On a good day, we can find three."),("Mr Kettle","Ten.")], screen="counter 9, 10", sound="Tiny running feet, one shoe squeak",
   img="Bisi squats in the centre of the purple stage facing us, perfectly calm. Tobi is running in from the left behind her, blurred with speed, waving one small school shoe high above his head like treasure.",
   cam="Locked medium wide, 35mm",
   act="Tobi sprints behind Bisi from left to right, waving the shoe. She lowers into her squat, calmly picks up a second small shoe from the floor, looks at it, looks at us, and stands up with a shrug. The two shoes do not match."),
  dict(d=8, t="Family tiptoes", cast="BT", fit="gym", wrap=4, loc="L11", refs="C1, C6", rnd="Round 2", reps="Calf raises 1–5",
   voice=[("Bisi","Calf raises! Up... and down. Tobi, that's just jumping. Carry on.")], screen="CALF RAISES · counter 1 to 5", sound="Plucky strings, little thumps",
   img="Side view of Bisi holding the counter on tiptoes, tall and strong. Beside her on open floor, Tobi is mid-jump with both feet off the ground, cheeks puffed with effort.",
   cam="Side medium-wide, 35mm, locked",
   act="Bisi rises and lowers slowly on her toes. Tobi tries to do the same but simply jumps on the spot, landing with a proud thump each time."),
  dict(d=7, t="Bubbling nicely", cast="K", fit="", wrap=0, loc="L11", refs="C4", rnd="Round 2", reps="Calf raises 6–10",
   voice=[("Mr Kettle","Bubbling nicely, madam. One more round.")], screen="counter 6 to 10", sound="Bubbling much louder",
   img="Close-up of Mr Kettle on his round pedestal against the purple backdrop, belly window two thirds full of glowing bubbles, cheeks flushed, a thin curl of steam rising straight up.",
   cam="Close-up, 60mm, slow push-in on the belly window",
   act="The bubbles climb and jostle. His lid rattles and he holds it down with dignity. He gives his line with a wobble in his moustache.",
   note="Bisi's reps continue on the counter. If you want to see her, put clip 4E in a small round window in the corner."),

  dict(d=8, t="Round 3: the sofa calls", cast="BS", fit="gym", wrap=3, loc="L11", refs="C1, C5", rnd="Round 3", reps="Squats 1–3",
   voice=[("Sofa Voice","Bisiii... that's enough now... come and sit...")], screen="ROUND 3 · counter 1, 2, 3", sound="Music goes underwater, sleepy sigh",
   img="Bisi squats on the bright purple stage in the foreground. Behind her, grey mist rolls in from the dark edge of the stage, and Sofa Voice floats out of it with arms stretched towards her.",
   cam="Medium wide, 35mm, slow creeping push-in",
   act="Sofa Voice drifts up behind Bisi's ear and whispers. The bright purple around her fades to dull grey. She keeps squatting but gets slower, and her eyelids grow heavy."),
  dict(d=7, t="Every tired parent has one", cast="BS", fit="gym", wrap=1, loc="L11", refs="C1, C5", rnd="Round 3", reps="Squats 4–5",
   voice=[("Bisi","You see this one? This is Sofa Voice. Every tired parent has one."),("Mr Kettle","Five.")], screen="counter 4, 5 · Sofa Voice", sound="Heavy cushion flump",
   img="Medium shot of Bisi in a half squat with Sofa Voice sitting on top of her head like a huge heavy hat, squashing her headwrap flat. She looks at us from underneath with a completely straight face.",
   cam="Locked medium shot, 50mm",
   act="She pushes up slowly with the cloud on her head, legs shaking a little, and points up at it with one thumb. The cloud yawns and gets comfortable."),
  dict(d=8, t="Yes, I am tired", cast="BS", fit="gym", wrap=2, loc="L11", refs="C1, C5", rnd="Round 3", reps="Squats 6–8",
   voice=[("Bisi","And yes, I am tired. But most days, moving a little gives me some energy back.")], screen="counter 6, 7, 8", sound="Music drops to one soft guitar",
   img="Close-up of Bisi's face, honest and tender, eyes shining, a little out of breath. Sofa Voice hovers softly out of focus at her shoulder, listening. Bright violet and gold light is beginning to return on one side of her face.",
   cam="Close-up, 85mm, very slow push-in",
   act="She speaks quietly and honestly to us while still moving gently up and down. Gold light creeps back across her face and the grey around the cloud begins to thin.",
   note="This is the heart of the film. No jokes on this shot. Let Mary say it like she means it."),
  dict(d=7, t="Not today, Sofa", cast="BS", fit="gym", wrap=4, loc="L11", refs="C1, C5", rnd="Round 3", reps="Squats 9–10",
   voice=[("Bisi","Ah ahn. Not today, Sofa. Not today!"),("Mr Kettle","Ten!")], screen="NOT TODAY, SOFA · counter 9, 10", sound="Towel crack, wind whoosh, full band returns",
   img="Action shot. Bisi rises out of a squat, spinning a striped tea towel over her head like a champion. Sofa Voice is bending sideways in the wind it makes, eyes wide.",
   cam="Low angle, 24mm, fast half-circle orbit",
   act="She cracks the tea towel once. The gust folds Sofa Voice in half and blows it tumbling off the edge of the stage, sulking. Bright purple floods back over everything and her headwrap springs up."),
  dict(d=8, t="Everybody up", cast="BTA", fit="gym", wrap=4, loc="L11", refs="C1, C6, C7", rnd="Round 3", reps="Calf raises 1–7",
   voice=[("Bisi","Last ten! Everybody up! Keep going, keep going...")], screen="CALF RAISES · counter 1 to 7", sound="Claps on the beat, whistle building underneath",
   img="Wide full-body shot. Bisi holds the counter on her tiptoes in the centre. Tobi is on tiptoes on her right with clear floor around him, concentrating very hard. Ada leans on the wooden counter block on the left, eyes on her phone, and her heels are secretly lifted too.",
   cam="Wide shot, 28mm, slow push-in",
   act="Bisi and Tobi rise and lower on their toes together, Tobi stretching his arms up to be taller. Over by the block Ada never looks up from her phone, but her heels are going up and down in time. Bisi notices and hides a smile."),
  dict(d=7, t="The whistle", cast="BK", fit="gym", wrap=4, loc="L11", refs="C1, C4", rnd="Round 3", reps="Calf raises 8–10",
   voice=[("Bisi","Three, two, one!"),("Mr Kettle","Time, madam. Well done.")], screen="counter 8, 9, 10 · DONE!", sound="Full kettle whistle, crowd cheer",
   img="Mr Kettle on his pedestal close in the foreground, purple backdrop behind him, belly window completely full of glowing bubbles, straining with joy, steam starting to shoot straight up. Behind him, a safe distance back, Bisi is on her tiptoes counting down.",
   cam="Counter height, 35mm, quick push-in on Mr Kettle, then tilt up with the steam",
   act="His lid pops and he whistles, sending a tall column of steam straight up where it bursts into gold confetti. Bisi drops her heels, throws both arms up and laughs, out of breath.",
   note="Nobody touches or leans over Mr Kettle once he is hot, and no child is in this shot. Parents will notice."),
 ]),
 dict(n=5, title="Did your knees do this?", why="The useful part people save and share.", shots=[
  dict(d=6, t="Quick check", cast="B", fit="gym", wrap=4, loc="L11", refs="C1",
   voice=[("Bisi","Quick check. What were your knees doing just now? Let me show you my old mistake.")], screen="Did your knees do this?", sound="Beat pauses, curious pizzicato",
   img="Medium close-up of Bisi leaning towards the camera, one finger up, one eyebrow raised, catching her breath with a towel round her neck.",
   cam="Medium close-up, 50mm, quick push-in",
   act="She leans right into the lens as if checking on us, looks down at where our knees would be, then beckons us to follow her."),
  dict(d=8, t="STOP", cast="B", fit="gym", wrap=2, loc="L7", refs="C1",
   voice=[("Bisi","This was me. Knees falling in, heels coming up, wobbling like jelly. Not good.")], screen="STOP! with a red cross on the left half", sound="Buzzer, jelly wobble",
   img="Split-screen studio. On the red left half, Bisi squats badly: knees collapsing inwards towards each other, heels lifted, back rounded, arms flailing. The right purple half is empty. Full body and feet visible.",
   cam="Locked straight-on full-body shot, 35mm",
   act="On the left half only, she wobbles in the bad squat, knees knocking together like jelly, heels bouncing off the floor. She pulls an \"oh dear\" face at us. The right half stays still.",
   note="AI video likes to correct bad posture. If it does, animate from the still in short 4-second takes."),
  dict(d=10, t="DO THIS", cast="B", fit="gym", wrap=4, loc="L7", refs="C1",
   voice=[("Bisi","This is better. Feet hip-width. Bottom back. Knees the same way as your toes. Chest proud.")], screen="DO THIS, then ticks: Feet hip-width ✔ Bottom back ✔ Knees over toes ✔ Chest proud ✔", sound="Happy ding, then one tick per tip",
   img="Split-screen studio. On the bright purple right half, Bisi holds a strong squat at a slight three-quarter angle: heels flat, hips back, knees in line with toes, chest lifted, arms forward. The red left half is empty and dim. Full body and feet visible.",
   cam="Locked straight-on full-body shot, 35mm",
   act="On the right half only, she stands, then lowers slowly and evenly into a strong squat, pauses, and rises. Knees stay over toes and heels stay flat. She is calm and proud."),
  dict(d=9, t="See this glow?", cast="B", fit="gym", wrap=4, loc="L7", refs="C1",
   voice=[("Bisi","Push through your heels and stand tall. See this glow? That's your thighs and your bum doing the work.")], screen="Thighs + bum = working", sound="Warm hum that swells",
   img="Bright purple stage, full frame. Side view of Bisi in a strong squat. A soft warm orange glow shines through her leggings along the thighs and hips like gentle lantern light, showing which muscles are working. Tasteful, clear and educational.",
   cam="Side view, 40mm, slow quarter-circle move",
   act="As she pushes up through her heels the orange glow brightens along her thighs and hips, then softens when she stands tall. She looks at it, impressed with herself."),
  dict(d=7, t="Half squats count", cast="B", fit="gym", wrap=4, loc="L7", refs="C1",
   voice=[("Bisi","Tired today? Do half squats. Just go down a little bit. It still counts.")], screen="Tired-day version: half squats", sound="Gentle ding",
   img="Bright purple stage, full frame. Front three-quarter view of Bisi doing a small shallow squat with one hand resting on the wooden counter, relaxed and smiling kindly.",
   cam="Locked full-body shot, 40mm",
   act="She does two easy half squats, bending only a little, one hand on the counter. On \"still counts\" she winks."),
 ]),
 dict(n=6, title="Day 1, Week 1, Week 4", why="The payoff. We watch small small add up.", shots=[
  dict(d=6, t="Story time", cast="BT", fit="gym", wrap=4, loc="L3", refs="C1, C6",
   voice=[("Bisi","So what happens if you steal these minutes every day? Here's what happened to me.")], screen="", sound="Soft version of the track",
   img="Cosy medium shot. Bisi sits on a kitchen stool away from the counter with Tobi curled in her lap, sleepy and happy. Behind them the wall calendar catches the light.",
   cam="Medium shot, 50mm, slow push past them towards the calendar",
   act="She strokes Tobi's hood as she talks. The camera drifts past them to the calendar, whose top page starts to lift by itself.",
   note="This brings us back to the kitchen. Cut from 5E with another puff of purple steam. Put DAY 1, WEEK 1 and WEEK 4 on the calendar in CapCut, with a page-flip each time."),
  dict(d=9, t="Day 1: baby giraffe", cast="B", fit="gym", wrap=2, loc="L8", refs="C1",
   voice=[("Bisi","Day one. My legs were jelly. I came down the stairs like a baby giraffe. Totally normal.")], screen="DAY 1: wobbly legs (normal!)", sound="Page flip, rubbery bassoon steps",
   img="Low shot up the staircase. Bisi comes down gripping the banister with both hands, legs long and wobbly like a newborn giraffe, knees pointing in different directions, face fixed in a brave smile. Her shadow on the wall is the shape of a baby giraffe.",
   cam="Low angle from the bottom step, 24mm, locked",
   act="She comes down three steps, one wobbly leg at a time, holding on tightly. Her giraffe shadow wobbles along the wall beside her. She reaches the bottom and pats the banister in thanks."),
  dict(d=10, t="Week 1: it's just what I do", cast="B", fit="gym", wrap=3, loc="L8", refs="C1",
   voice=[("Bisi","Week one. The squats felt easier. And I stopped arguing with myself. Kettle goes on, I squat. That's just what I do now.")], screen="WEEK 1: easier, becoming a habit", sound="Page flip, steady finger clicks",
   img="Same staircase, brighter light. Bisi walks up with a full laundry basket on her hip, humming. A single odd sock is falling from the basket behind her.",
   cam="Tracking shot rising beside her, 35mm",
   act="She climbs the stairs at an easy, bouncy pace with the laundry. A sock drops. Without stopping she dips into a neat squat, scoops it up and carries on."),
  dict(d=10, t="Week 4: the bus", keep="Bisi and Tobi stay exactly as in the reference images and in sharp focus. The background crowd stays soft, small and natural, and never crosses in front of them. One continuous shot, natural hands and feet, no captions, no new text.", cast="BT", fit="gym", wrap=5, loc="L9", refs="C1, C6",
   voice=[("Bisi","Week four. Stairs, shopping, a three-year-old who refuses to walk... my legs feel stronger. I feel more like ME.")], screen="WEEK 4: stronger for everyday life", sound="Page flip, full brass, bus bell",
   img="Heroic low-angle shot of Bisi striding along the pavement towards the camera, shopping bags full of plantain on one arm, Tobi riding happily on her hip on the other side. The busy high street bustles softly out of focus on both sides, leaving her path clear. Sunlight behind her tall headwrap, golden leaves in the air, red bus behind.",
   cam="Low tracking shot moving backwards in front of her, 24mm, a touch of slow motion",
   act="She powers along the pavement with a big smile. Tobi points ahead like a captain. Commuters, shoppers and cyclists bustle past on both sides, and pigeons flutter up as she passes. She gives the stallholder a queenly nod without slowing down."),
  dict(d=10, t="Small small", cast="BT", fit="gym", wrap=4, loc="L3", refs="C1, C6",
   voice=[("Bisi","Everyone's body is different, so go at your own pace. But small small is still something.")], screen="Small small is still something.", sound="Music almost stops, one warm chord",
   img="Close, warm two-shot back on the kitchen stool. Bisi rests her cheek on Tobi's hood and looks at us kindly. Golden light, dust sparkling in the air, everything soft behind them.",
   cam="Close two-shot, 85mm, very slow push-in",
   act="She speaks softly to us. Tobi holds up his finger and thumb to show \"small\". She copies him and they touch fingertips."),
 ]),
 dict(n=7, title="Bisi's Fruit Bowl", why="A quick, bright breath, and a segment that can return in every video.", shots=[
  dict(d=4, t="The bowl pops up", cast="B", fit="gym", wrap=4, loc="L4", refs="C1",
   voice=[("Bisi","Bisi's Fruit Bowl!")], screen="BISI'S FRUIT BOWL", sound="Ding",
   img="Counter close-up. A round coral bowl piled with shiny mangoes, oranges and bananas sits on the wooden worktop in a spotlight of sun. Bisi's face rises into frame behind it, wide-eyed, like a sunrise.",
   cam="Counter height, 50mm, small bounce on landing",
   act="The bowl drops into place and bounces once, fruit hopping and settling. Bisi pops up behind it with a delighted grin."),
  dict(d=8, t="The banana", cast="BT", fit="gym", wrap=4, loc="L4", refs="C1, C6",
   voice=[("Bisi","Today: the banana. Comes in its own wrapper, fits in any bag. One with my tea, one for work."),("Tobi","Nana! Nana!")], screen="The banana. Grab & go.", sound="Tiny trophy fanfare, giggle",
   img="Medium shot. Bisi lifts a banana high like a golden trophy with light rays behind it. At the bottom of the frame two small green dinosaur sleeves reach up with grabby hands.",
   cam="Medium shot, 40mm, tilt from the banana down to Tobi",
   act="She shows off the banana like a prize. Tobi's hands grab from below. She drops a second banana into her work bag, turns back, and the trophy banana has gone. Happy munching from below."),
 ]),
 dict(n=8, title="Bisi's Safety Note", why="Short, clear and kind. People should trust her.", shots=[
  dict(d=4, t="Slap!", cast="B", fit="gym", wrap=4, loc="L3", refs="C1",
   voice=[("Bisi","Bisi's Safety Note.")], screen="", sound="Soft paper slap",
   img="Close shot of the coral fridge door covered in children's drawings. Bisi's hand is pressing a large blank yellow sticky note onto the middle. A small doodle of one striped sock and one spotty sock is in its corner.",
   cam="Close-up, 50mm, tiny shake on impact",
   act="Her hand slaps the yellow note onto the fridge. The drawings flutter. She leans into frame and taps the note twice."),
  dict(d=6, t="Listen to your body", cast="B", fit="gym", wrap=4, loc="L3", refs="C1",
   voice=[("Bisi","Knees follow your toes. Hold the counter if you wobble. If anything hurts, stop.")], screen="On the note: Knees follow toes · Hold the counter · Pain = stop", sound="Pencil scribble for each line",
   img="Medium shot of Bisi standing beside the coral fridge with the large blank yellow sticky note, pointing to it like a friendly teacher. The note fills the right side of the frame and is empty.",
   cam="Locked medium shot, 40mm",
   act="She points to the note three times, once for each tip. On \"stop\" she holds up a flat palm, kind but firm."),
  dict(d=6, t="Check with your GP", cast="B", fit="gym", wrap=4, loc="L3", refs="C1",
   voice=[("Bisi","Knee pain, a health condition, or a new baby? Check with your GP first.")], screen="On the note: Health condition or recent baby? Check with your GP first.", sound="Soft chord",
   img="Medium close-up of Bisi beside the yellow note on the fridge, one hand on her heart, warm and sincere, looking straight at us.",
   cam="Medium close-up, 60mm, gentle push-in",
   act="She speaks directly and kindly, hand on heart, gives a small nod, then smooths down the corner of the note."),
 ]),
 dict(n=9, title="Odd socks up, and the dance", why="She wins, we join her club, then the kitchen turns into a party.", shots=[
  dict(d=5, t="Stolen minutes, saved", cast="B", fit="gym", wrap=5, loc="L3", refs="C1, C3",
   voice=[("Bisi","Mmm. It's HOT! Stolen minutes, saved!")], screen="STOLEN MINUTES, SAVED!", sound="Sip, sparkle, crowd cheer",
   img="Medium close-up of Bisi holding her teal MAMA FUEL mug with both hands, eyes closed in bliss, gentle steam curling from the tea. Golden window light. Her headwrap is rising with a trail of sparkles.",
   cam="Medium close-up, 60mm, slow rise",
   act="She takes a small sip. Her eyes fly open: it is finally hot. Her headwrap springs up to its full height with a burst of sparkles.",
   note="Pays off the cold tea from Round 1."),
  dict(d=6, t="I saw that squat", cast="BA", fit="gym", wrap=5, loc="L5", refs="C1, C7",
   voice=[("Ada","Mum. Please. Stop."),("Bisi","I saw that squat, Ada!")], screen="", sound="Music dips, cheeky \"boing\"",
   img="Bisi in the foreground left, back to the doorway, enjoying her tea. Behind her in the doorway Ada checks nobody is looking, starting to bend her knees.",
   cam="Medium wide, 35mm, focus pulls from Bisi back to Ada",
   act="Ada looks left, looks right, then does one quick perfect squat behind her mum's back. Bisi, without turning round, smiles into her tea and speaks. Ada freezes halfway up."),
  dict(d=9, t="The Odd Socks Club", cast="B", fit="gym", wrap=5, loc="L3", refs="C1",
   voice=[("Bisi","If your socks don't match either, you're one of us. Welcome to the Odd Socks Club! Subscribe, and tell me: what's YOUR kettle?")], screen="Welcome to the Odd Socks Club · Subscribe · What's YOUR kettle?", sound="Track builds, subscribe click",
   img="Medium shot of Bisi centre-left, open and radiant, pointing right at us. Odd socks are strung like bunting across the kitchen behind her. The right third of the frame is clear.",
   cam="Medium shot, 35mm, slow push-in",
   act="She talks to us like a best friend. On \"one of us\" she points at the lens. On \"your kettle\" she cups a hand to her ear, waiting for our answer."),
  dict(d=4, t="Odd socks up!", cast="B", fit="gymsock", wrap=5, loc="L3", refs="C1",
   voice=[("Bisi","Odd socks up!")], screen="ODD SOCKS UP!", sound="Drum fill, half a beat of silence",
   img="Fun low wide-angle shot. Bisi balances with one hand on the counter and lifts one foot towards the camera, trainer off, spotty sock huge in the foreground, laughing face behind it.",
   cam="Low angle, 20mm, snap push-in then freeze",
   act="She kicks her spotty-socked foot up towards the lens and shouts her line. Everything freezes on the pose, sparkles hanging in the air."),
  dict(d=8, t="The beat drops", keep="Bisi's face, outfit and headwrap stay exactly as in the reference images while the lights change. One continuous shot, natural hands and feet, no text.", cast="B", fit="gym", wrap=5, loc="L10", refs="C1, L3",
   voice=[], screen="", sound="Mary's song, full volume, first chorus",
   img="Wide shot of Bisi in the left half of the glowing Oya stage kitchen, foot just landing, lights bursting outward from where she stamps, arms opening to dance.",
   cam="Wide, slightly low, 24mm, slow crane down",
   act="Her foot lands on the beat and a wave of light rolls out from it, turning the kitchen into a stage. She breaks into a joyful Afrobeats groove: shoulders rolling, hips swaying, light quick steps side to side.",
   note="Attach Mary's song clip as the audio reference if your model accepts one, or match the beat in the edit."),
  dict(d=8, t="Bisi's solo", cast="BK", fit="gym", wrap=5, loc="L10", refs="C1, C4",
   voice=[], screen="YouTube end screen can start here (right third is clear)", sound="Song continues",
   img="Medium full shot of Bisi dancing in the left half of the frame, eyes closed, singing along, one arm high. Mr Kettle sits far behind on the counter puffing steam like a stage machine. The right third is clear and softly lit.",
   cam="Medium full, 35mm, slow arc to the left",
   act="She dances with total freedom, headwrap bouncing on every beat, spins once and points to the sky. Mr Kettle bobs and puffs in time."),
  dict(d=8, t="The whole house", cast="BTAS", fit="gym", wrap=5, loc="L10", refs="C1, C8",
   voice=[], screen="", sound="Song continues, claps and cheers",
   img="Wide shot of the family dancing together in the left two thirds of the stage. Bisi is in the middle, Tobi stomps like a dinosaur at the front, and Ada dances at the edge pretending not to. Sofa Voice floats above them wearing one odd sock, swaying shyly. The right third is clear.",
   cam="Wide, 24mm, gentle push-in",
   act="Everyone moves to the same beat with their own style. Ada gives up pretending and dances properly. Sofa Voice does a tiny shy wiggle.",
   note="Four characters is hard for AI video. Keep the camera calm, or build it from two clips."),
  dict(d=8, t="Fade", cast="B", fit="gym", wrap=5, loc="L10", refs="C1",
   voice=[], screen="OYA, MAMA, MOVE! then fade to black", sound="Song fades, last sound is one soft kettle click",
   img="View from outside the house through the glowing kitchen window at sunrise. Bisi is a small happy dancing silhouette inside, coral and gold light spilling on a quiet garden with odd socks on the washing line.",
   cam="Slow pull-back and rise away from the window, 35mm",
   act="Bisi keeps dancing inside the bright window as we float gently backwards. The socks on the washing line sway in time. The light dims slowly to black."),
 ]),
]
# ids and clock
_t = 0
for s in SCENES:
    s["start"] = _t
    for i, h in enumerate(s["shots"]):
        h["id"] = f"{s['n']}{chr(65+i)}"; h["start"] = _t; _t += h["d"]
    s["end"] = _t
TOTAL = _t

PURPLE = "Rich violet purple background, with coral, teal and marigold only on the characters and props so they pop."

def img_prompt(h):
    if h["img"].startswith("STRICT EDIT"): return h["img"] + "\n\n16:9 landscape."
    p = [h["img"]]
    who = []
    for c in h["cast"]:
        l = CHARS[c]["lock"]
        if c == "B" and h.get("who"): who.append(h["who"]); continue
        if c == "B": l += ", " + h.get("look", f"wearing {OUTFIT[h['fit']]}; {WRAP[h['wrap']]}")
        who.append(l + ".")
    loc = next(l for l in SETTINGS if l["id"] == h["loc"])
    p.append("Characters: " + " ".join(who))
    p.append(f"Setting: use the attached setting picture ({loc['name']}) for the room, layout, colours and light.")
    if h["id"][0] == "4": p.append("Leave the top right corner of the picture plain and empty for a timer, and the top left corner plain for a rep counter. Keep faces, hands and feet out of both.")
    p.append(IMG_STYLE.replace("Palette of coral, teal and marigold with warm navy shadows.", PURPLE) if h["loc"] == "L11" else SET_STYLE.replace("touchable fabric", "soft light glowing through skin, touchable fabric") if h.get("who") else IMG_STYLE)
    return "\n\n".join(p)

def vid_prompt(h):
    say = " ".join(f"{w} says: \"{l}\"" for w, l in h["voice"] if any(CHARS[c]["name"] == w for c in h["cast"]))
    p = ["Style: " + (VID_STYLE.replace("coral, teal and marigold palette", "rich violet purple background with coral, teal and marigold characters") if h["loc"] == "L11" else VID_STYLE), f"Camera: {h['cam']}.", f"Scene: @Image1 is the first frame. {h['act']}"]
    if say: p.append("Dialogue: " + say)
    p.append("Keep: " + h.get("keep", VID_KEEP))
    return "\n".join(p)

THUMB = ("YouTube thumbnail, 16:9. Teal background with a soft marigold glow in the centre. Left: exhausted Bisi slumped on a wooden counter, coral headwrap collapsed over one eye, cold mug beside her, slightly desaturated. "
 "Right: the same Bisi, bright and powerful, in a strong squat with heels flat, coral headwrap standing tall, thighs softly glowing orange, with Mr Kettle beside her steaming proudly with his curled moustache. "
 "Huge chunky coral foam letters with a white edge across the top read exactly: \"NO GYM?\" Clear silhouettes, strong contrast, readable at phone size.\n\nCharacters: "
 + CHARS["B"]["lock"] + ". " + CHARS["K"]["lock"] + ".\n\n" + IMG_STYLE.replace(" No captions, logos, watermark or extra text."," No other text."))

TIMER = [
 ("0:51 to 1:41", "Round 1, 50 seconds: squats 0:51 to 1:26, calf raises 1:26 to 1:41"),
 ("1:41 to 2:26", "Round 2, 45 seconds: squats 1:41 to 2:11, calf raises 2:11 to 2:26"),
 ("2:26 to 3:11", "Round 3, 45 seconds: squats 2:26 to 2:56, calf raises 2:56 to 3:11"),
 ("One countdown", "If you prefer a single timer, start it at 2:20 when Round 1 begins. It reaches 0:00 as Mr Kettle whistles."),
]
DECISIONS = [
 ("\"Oya, Mama, Move!\" by 4 seconds", "The wake-up story needs room, so in the main cut she shouts it at 0:13, about five seconds after the foam words start to land. If the note meant four seconds from the start, use the fast cut below. It is made from the same clips."),
 ("Ten calf raises, not fifteen", "Three full rounds have to fit in 2:20, so each round is 10 squats and 10 calf raises. The original had 15 calf raises over two rounds."),
]
FASTCUT = [
 ("0:00 to 0:03", "1B, line said quickly: \"Kids are sleeping. And the sofa is calling my name.\""),
 ("0:03 to 0:03.6", "1C, foam words slam in"),
 ("0:03.6 to 0:04", "1D, the punch, with no \"WHO?!\""),
 ("0:04", "2A, \"Oya, Mama, Move!\" and straight on"),
]
STEPS = [
 ("Lock the cast", "In ChatGPT, upload Mary's Bisi picture and make C1. Then make C2 to C8. Do not move on until C1 is really her."),
 ("Build the settings", "Make L1, the bedroom, and attach it when you make L2 so the wardrobe matches. Make L3, the kitchen, and attach it when you make L4, L5 and L10. Then make L11, the purple stage, and attach it when you make L7. Choose one winner per setting and save it with its code."),
 ("Make the start frames", "For each shot, attach the pictures listed, paste the image prompt and save the result as 1A.png, 1B.png and so on."),
 ("Animate", "In Dreamina or Higgsfield, upload the start frame first so it becomes @Image1, add the character sheet as a second reference, then paste the video prompt. If your tool will not make a clip this short, generate its minimum length and trim."),
 ("Add Mary", "Mute the voice the video tool makes. Lay in Mary's recording, then lip-sync the close-ups. Wide shots rarely need it."),
 ("Finish in CapCut", "Add words, the timer (top right), the rep counter (top left), sounds and music. Only the foam words in 1C and the MAMA FUEL mug have writing inside the picture."),
]
