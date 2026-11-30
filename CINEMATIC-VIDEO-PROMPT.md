# Cinematic Video Prompt (Grok Imagine, image-to-video, realistic)

Built from the FRAME framework plus performance direction. Sources are third-party Grok guides, so treat limits as starting points and test them (reported: 1–15 s clips, Extend adds 2–10 s, prompt limit 4096 characters).

How Grok behaves (why the prompts look like this):
- Picture and audio are generated in one pass. It has no acting step, so the performance must be written out.
- In image-to-video the image is the FIRST FRAME. Describe only what CHANGES.
- It renders in order, so put the action FIRST. Late actions arrive weakly.
- One subject and one action beat per clip. More causes glitches and identity breaks.
- Without a last-frame instruction the character may stand up, look at camera, or the clip may fade to black.
- Without "no cuts" it may cut, fade or dissolve by itself.

---

## The FRAME prompt (every clip)

```
FOCUS: [who, one subject, short fixed description].
REGION: [where].
ACTION + CAMERA: One continuous shot, no cuts, no fades. [Camera: shot size, framing, move, e.g. "slow push-in, medium close-up, mid-chest to above head"].
0–[x]s: [action beat or silence].
[x]–[y]s: [action beat, with the face and hands described].
Last [z]s: [final pose]. Hold the last frame, no fade to black, he/she does not look at camera.
MOOD + LIGHTING: [light source, direction, color, mood].
EFFECT + STYLE: Photorealistic live-action, 35mm anamorphic, natural skin texture, subtle film grain.
SOUND: [dialogue in quotes with delivery / "no speech"], [room tone, effects], no background music.
```

Do not restate the composition of the starting image. Write what moves.

---

## Performance templates

### A. Speaker (close-up, one line, 4–6 s)

```
FOCUS: the woman from the image, front-facing, mouth in frame.
ACTION + CAMERA: One continuous shot, no cuts. Locked close-up, very slow push-in.
0–1s: she holds his gaze in silence, lower lip trembling.
1–4s: she says, quietly, voice cracking, "You betrayed me." Eyes glistening, brows pulled together.
Last 1s: a slow swallow, mouth closed, eyes still on him. Hold the last frame.
MOOD + LIGHTING: warm lamp from the left, cold blue window light behind, hurt and quiet.
EFFECT + STYLE: Photorealistic live-action, natural skin texture, subtle film grain.
SOUND: clear close dialogue, her tone is broken and hurt, soft room tone, no music.
```

Change only the delivery to change the emotion:
- Cold fury: "low and flat, every word clipped", jaw clenched, nostrils flaring, no blinking, push-in.
- Numb: "almost to herself, hollow", eyes drop to the floor, small head shake, shoulders sink on the exhale.
- Explosive: "shouting, voice breaking", steps toward camera, chest heaving, hand slams the table.

Keep lines under about 8 words. Front-facing or three-quarter face. Name the delivery (whisper, clipped, cracking).

### B. Listener (silent reaction, 3–4 s)

This is the answer to "the other person keeps talking too". The listener is its own clip with no dialogue.

```
FOCUS: the man from the image, listening.
ACTION + CAMERA: One continuous shot, no cuts. Locked medium close-up.
0–2s: he listens in silence, mouth closed, eyes fixed on her, a muscle tightens in his jaw.
2–3s: he swallows and his eyes drop for a moment.
Last 1s: eyes come back up, mouth closed. Hold the last frame.
MOOD + LIGHTING: [same as the scene].
EFFECT + STYLE: Photorealistic live-action, natural skin texture, subtle film grain.
SOUND: no speech, no one speaks, soft room tone only.
```

### C. Hands insert (2–3 s)

```
FOCUS: a close-up of her hands on the table edge.
ACTION + CAMERA: One continuous shot, no cuts. Static close-up.
0–2s: her fingers tighten on the table edge, knuckles whitening.
Last 1s: the grip holds. Hold the last frame.
SOUND: creak of wood, soft room tone, no speech.
```

Hands rules: give them an object or an edge to hold, one hand action per clip, show them in position in the starting image, and put them in their own insert shot, not in a wide shot with talking.

### D. Action beat (one action per clip)

```
0–3s: [strong verb + intensity, e.g. "slams the folder hard onto the desk"].
Last 2s: [end state, e.g. "his hand stays flat on the folder, chest rising"]. Hold the last frame.
```

One beat per clip. Chain the next beat from this clip's last frame.

---

## Dialogue scenes: shot / reverse shot

Never ask for two people talking in one clip. Grok handles one subject far better, and in a two-face shot the lip-sync can land on the wrong mouth or both.

Per scene:
1. Wide establishing, silent, 3 s.
2. Two-shot, both still, silent, 3 s.
3. Speaker A close-up, line 1.
4. Listener B reaction, silent.
5. Hands insert on B, silent.
6. Speaker B close-up, line 2.
7. A reaction, silent.
8. Final wide or pull-back.

Edit rules: lay the dialogue audio over the cuts, cut to the listener before the line ends (J-cut / L-cut), and keep the same room tone running under every shot.

If a line will not lip-sync cleanly, generate the clip with "no speech", record the line in ElevenLabs with the emotion you want, and keep the shot tight on the face (or cut away on the line).

---

## Flowing from shot to shot

- Use the LAST FRAME of the previous clip as the FIRST FRAME of the next one (or Extend) whenever the action continues.
- Write the end state of every clip and make the next clip start from it.
- Cut on movement: end a clip mid-action (a head turning, a door opening), start the next on the completion.
- Repeat the fixed details in every prompt: clothing, lighting direction, location.
- Treat chained clips as chapters, not one long take.
- Generate 3 takes per shot and keep the best face.

---

## Post checklist (this is the film look)

- [ ] Upscale and smooth (Topaz or similar)
- [ ] One color grade over all clips, fix shot-to-shot differences first
- [ ] Film grain overlay 15–25%, light halation on highlights, subtle vignette
- [ ] 2.39:1 letterbox
- [ ] Foley on every shot (footsteps, cloth, breath, doors, phone buzz)
- [ ] Continuous room tone under each scene
- [ ] Score under the voice, hits or risers at emotional turns
- [ ] J-cuts and L-cuts on every dialogue exchange
- [ ] Reject any clip with morphing faces, extra fingers or sliding mouths

---

## 20-minute test before a full film

1. Make one expression-set still in ChatGPT (hurt, mid-sentence).
2. Generate "You betrayed me" three times with the three deliveries above.
3. Generate the listener clip and a hands insert.
4. Cut them together as shot / reverse shot with the dialogue over the top.
5. Note which wording gave the clearest performance and update this file.
