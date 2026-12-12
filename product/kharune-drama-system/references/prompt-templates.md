# Prompt templates

Tested on Higgsfield: GPT Image 2.6 for portraits, Seedance 2.5 for video. They also work in other image and video tools that accept reference images.

## 1. Character photo (portrait) prompt

```
Character reference portrait of [NAME], a [AGE]-year-old [ETHNICITY] American [man/woman], [HAIR], [EYES / EXPRESSION THAT SHOWS PERSONALITY], wearing [ONE SIGNATURE OUTFIT]. Photorealistic cinematic portrait, waist-up, facing camera, soft studio lighting, plain neutral grey background, sharp detailed face, vertical 9:16.
```

Example:
```
Character reference portrait of Diane, a 62-year-old white American woman, sleek silver bob haircut, cold judgmental eyes, tight polite smile, wearing a dark green velvet blazer and a pearl necklace. Photorealistic cinematic portrait, waist-up, facing camera, soft studio lighting, plain neutral grey background, sharp detailed face, vertical 9:16.
```

Rules:
- Every character gets a **different hair colour and a different signature colour** (red sweater, green blazer, navy suit). Viewers must never mix them up.
- Put the **personality in the face**: "smug half-smile", "nervous guilty eyes", "warm wise eyes". The video model copies it.
- **Plain grey background**, so the reference holds only the person.
- **Modest clothing**: high necklines, sleeves, coats. Revealing references can make the video tool block clips.
- One portrait per character. Keep the file (or its job ID) — you attach it to every clip that person is in.

## 2. Clip prompt (15 seconds, 3–4 shots)

```
[LOCATION + TIME + LIGHT, e.g. "Upscale New York restaurant at night, warm candle light."]
Shot 1, [SHOT TYPE]: [NAME], the [SHORT LOOK: hair + outfit], [ACTION], and says: "[LINE]"
Shot 2, [SHOT TYPE]: [NAME], the [SHORT LOOK], [REACTION].
Shot 3, over-the-shoulder from behind [NAME A] onto [NAME B], the [SHORT LOOK], who says: "[LINE]"
Photorealistic cinematic vertical micro drama, shallow depth of field, natural American English dialogue with accurate lip sync, one speaker per shot, [MUSIC / SOUND], no subtitles, no on-screen text.
```

For clips 2, 3 and 4, start with **"[same location], continuing scene."** so the set stays the same.

Settings: 15 seconds · 9:16 · audio on · 720p · attach the portraits of only the people in that clip (2–3).

### Shot types that make it look like a real film

| Shot | Use it for |
|---|---|
| **Close-up** | Every important line and every reaction. Most of your shots. |
| **Over-the-shoulder** | Conversations: the camera is behind one person's blurred shoulder, looking at the other's face. Then reverse it. |
| **Medium** | Someone walking in, handing something over, standing up. |
| **Wide** | The first shot of a new place, and the final shot. |
| **Insert** | Hands, an envelope, a ring box, a phone (keep any text blurred). |
| **Low angle** | The reveal entrance: the "nobody" walks in powerful. |

## 3. Name + look, every time

The model matches names to references through the description. Write it in full in every shot:
- Weak: "Maya says…"
- Strong: "Maya, the Black waitress with a curly low bun and black apron, says…"

If a character has a signature item (glasses, pearls, a beanie), write **"ALWAYS wearing [item]"** in every clip. Otherwise it disappears between clips.

## 4. The style tail (always last)

```
Photorealistic cinematic vertical micro drama, shallow depth of field, natural American English dialogue with accurate lip sync, one speaker per shot, dramatic sound effects, no subtitles, no on-screen text.
```

"No subtitles, no on-screen text" matters: AI-drawn text comes out garbled. Add the text later in the edit.
