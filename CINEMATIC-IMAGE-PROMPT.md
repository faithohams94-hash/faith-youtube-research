# Cinematic Image Prompt (realistic film look, for ChatGPT images)

Use this when you want photoreal, movie-style stills. The stills become the FIRST FRAME of each Grok video clip, so they must already carry the emotion, the pose, the hands and the lighting.

- PART 0: build your "bible" once per film.
- PART A: paste into ChatGPT with your script to get a shot list + image prompts.
- PART B: fill-in template for one shot.

Work in ONE ChatGPT thread per film. Re-attach the reference images every 10–15 images because the look drifts.

---

## PART 0: The bible (do this before any scene)

Generate and save these, then attach them as references to every later prompt.

1. CHARACTER SHEET (one per character): front, three-quarter and profile view, neutral light, plain background. Fixed text description: age, face shape, skin texture, hair, wardrobe.
2. EXPRESSION SET (one per main character): neutral, angry, hurt, shocked, relieved, guilty, cold fury, holding back tears. These become your starting frames for dialogue shots.
3. LOCATION PLATES: one wide establishing image per location, same lighting every time.
4. LOOK LINE (paste into every prompt): e.g. "shot on ARRI Alexa, 35mm anamorphic lens, shallow depth of field, subtle film grain, natural skin texture with visible pores, motivated practical lighting, teal shadows and warm highlights, 2.39:1 cinematic frame".

---

## PART A: Script → shot list + image prompts

```
You are the director and cinematographer for a realistic cinematic AI film. Turn the script below into a shot list with an image prompt for every shot.

COVERAGE RULES
- Break every scene into separate shots: wide establishing, medium two-shot, close-ups, and inserts (hands, objects). Never put everything in one frame.
- Dialogue scenes use SHOT / REVERSE SHOT: one close-up per speaker, plus separate LISTENER reaction shots. Never show two people talking in the same frame.
- Every shot is ONE moment: one character, one emotion, one action.
- Vary shot size from shot to shot. Never repeat the same framing twice in a row.

PERFORMANCE RULES (put them in every prompt with a person)
- The still must already show the emotion mid-moment, not a neutral face.
- Describe the face: eyes (direction, wetness, narrowing), brows, mouth, jaw.
- Describe the body: posture, shoulders, weight, head angle.
- Give the HANDS a job and show them in position: gripping a table edge, twisting a ring, holding a crumpled letter. Hands out of frame if they are not important.
- Natural skin texture, visible pores, flyaway hair, slight imperfections. No plastic skin.

LOCKED LOOK (put it in every prompt)
[PASTE YOUR LOOK LINE FROM THE BIBLE]

CHARACTERS (describe fully in every prompt they appear in)
[PASTE FIXED CHARACTER DESCRIPTIONS]

LIGHTING
Name the light source in every prompt (window, lamp, neon, overcast sky), its direction, and its color. Use one palette per scene.

STANDALONE RULE
Every prompt fully describes subject, emotion, pose, hands, environment, camera, lens, lighting and mood. Never write "same as before".

OUTPUT FORMAT (for each shot)
Shot [#] | Scene [#] | [Wide / Medium / Close-up / Insert / Reaction]
Script line: "<exact words, or SILENT>"
Speaker: [name or NONE (listener / silent shot)]
Emotion + physical tells: ...
Image Prompt: <one standalone paragraph>
End state of the shot: <where the character and hands are at the end, for continuity into the next shot>

SCRIPT:
[PASTE FULL SCRIPT HERE]
```

---

## PART B: Single shot template

```
[SHOT SIZE + ANGLE] of [CHARACTER, fixed description] in [LOCATION].
Emotion: [EMOTION and why]. Face: [eyes, brows, mouth, jaw]. Body: [posture, shoulders, head angle].
Hands: [what they hold or grip, and how].
Light: [source, direction, color]. 
Look: [LOOK LINE]. 
Natural skin texture, visible pores, no plastic skin, 2.39:1.
```

Example:

```
Close-up, slightly low angle, of a woman in her 40s with short dark hair and a grey wool coat, in a dim kitchen at night.
Emotion: betrayed, holding back tears. Face: eyes glistening and fixed on camera, brows pulled together, lower lip pressed tight, jaw tense. Body: shoulders raised, chin slightly down.
Hands: both hands gripping the edge of the table, knuckles white.
Light: single warm lamp from camera left, cold blue street light through the window behind her.
Look: shot on ARRI Alexa, 35mm anamorphic, shallow depth of field, subtle film grain, natural skin texture with visible pores, teal shadows and warm highlights, 2.39:1.
```
