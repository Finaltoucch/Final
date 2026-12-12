# Production notes (raw material for the digital product)

A running log of how the first 5 one-minute AI dramas were made. Turn this into course lessons later.

## Setup
- **Platform:** Higgsfield, Creator plan. Balance before starting: 6,064 credits.
- **Video model:** Seedance 2.5, used as Higgsfield's default ("auto").
  - Why: it generates the voices, sound effects and lip sync together with the video. It accepts up to 30 reference images, so characters stay consistent, and it can do multi-shot clips (several camera angles in one generation).
  - Alternative: Kling 4.0 is cheaper (~37.5 credits per 15 s at 720p), but no built-in audio is listed, so voices and lip sync would need a separate tool.
- **Image model:** GPT Image 2.6 (Higgsfield default), ~1 credit per image.

## Cost table (Higgsfield, December 2026)
| Item | Credits |
|---|---|
| Character portrait (1 image) | ~1 |
| 15 s clip, Seedance 2.5, 480p draft | 45 |
| 15 s clip, Seedance 2.5, 720p | 105 |
| 15 s clip, Seedance 2.5, 1080p | 240 |
| 1-minute video at 720p (4 × 15 s) | ~420 |

## Step 1: Character reference portraits
- One portrait per character, 15 characters across 5 dramas.
- Prompt formula: *"Character reference portrait of [Name], a [age]-year-old [ethnicity] [man/woman], [hair], [eyes / expression], wearing [signature outfit]. Photorealistic cinematic portrait, waist-up, facing camera, soft studio lighting, plain neutral grey background, sharp detailed face, vertical 9:16."*
- Tips:
  - Give every character a different hair colour and outfit, so viewers never mix them up.
  - Put the personality in the face ("smug half-smile", "nervous guilty eyes"). The video model picks it up.
  - Use a plain background so the reference shows only the person.
- **Gotcha:** Higgsfield allows **at most 8 jobs running at once**. Submit in groups of 8 or fewer, wait for them to finish, then send the next group.

**Character reference job IDs (Higgsfield).** Reuse these as references in every clip.
| Character | Story | Job ID |
|---|---|---|
| Maya (waitress / CEO) | The Waitress | f30f7458-5828-4b19-9780-8c3785b14d95 |
| Brooke | The Waitress | 43f82f0f-f4ee-4e67-b368-4793c6985669 |
| Jenna (bride) | The Vows | 23e64750-38c6-4b7a-bf29-2022386e1cc7 |
| Tyler (groom) | The Vows | 976e7e65-acd7-4409-a105-1c816e2a5ba6 |
| Lexi (bridesmaid) | The Vows | dffb07ef-18fe-4841-83cf-ad2c1a87aec5 |
| Richard (groom's father) | The Vows | ad648e33-f017-4f5f-b48b-5dcfe95c27e5 |
| Emily | Grandma's Will | f6f44a24-ab96-42bd-b8d0-b19eaa7fd80e |
| Derek | Grandma's Will | f81ab6c9-723e-45c2-b3c6-3abc5b0b95e2 |
| Grandma Rose | Grandma's Will | 6f993db9-6f07-412b-ab8a-13d4f78c68b2 |
| Grant | The Parking Spot | 1d6e1bab-b4c0-445b-b014-38ca1772b5ae |
| David (surgeon) | The Parking Spot | 8b86b69a-b143-4b0e-bf32-4348c28232df |
| Rachel | Thanksgiving | ea1b2bf4-9217-4697-bfff-041045650dc2 |
| Mark | Thanksgiving | 5755525c-19a2-4a15-9f83-f0611adbe8fc |
| Ashley | Thanksgiving | aeb0ebd1-5d9c-48e6-85f6-003805995ace |
| Josh | Thanksgiving | 66484fed-fe03-4d3f-8fda-f8a91c3f0157 |

## Step 2: Video clips (4 × 15 s per drama)
- **Settings:** Seedance 2.5 · mode `omni_reference` · 15 s · 720p · 9:16 · audio on. 105 credits per clip.
- **References:** only the portraits of the characters who appear in that clip (2–3 per clip).
- **Clip prompt formula:**
  1. Location and lighting: *"Upscale New York restaurant at night, warm candle light."*
  2. 3–4 numbered shots, each with a shot type: *"Shot 1, close-up: … Shot 2, over-the-shoulder from behind X onto Y …"*
  3. Name every character together with a short look description ("Maya, the Black waitress with a curly low bun"), so the model knows which reference is which.
  4. Dialogue in quotes after "says:".
  5. Style tail: *"Photorealistic cinematic vertical micro drama, shallow depth of field, natural American English dialogue with accurate lip sync, one speaker per shot, dramatic sound effects, no subtitles, no on-screen text."*
- **Why "no subtitles, no on-screen text":** AI-generated text comes out garbled. Add the hook text and captions afterwards, in the edit.
- **Continuity:** start clips 2–4 with *"continuing scene"* and repeat the same location line.
- **Gotcha: the content filter.** 2 of the first 8 clips came back "nsfw / sensitive content" even though nothing in them was explicit. It looks like the scene was read as aggressive (shock, a "power suit", someone being humiliated). **Blocked clips were refunded.** The balance went from 6,064 to 5,209: 15 portraits plus 8 charged clips. Fix: reword more softly ("elegant business suit", "her smile fades", "kindly but firmly"), then resubmit.

## Step 3: Check every clip before editing
- Pull a frame every 2–3 seconds into one contact sheet and look for face drift, wrong characters or broken shots.
- Results on this batch: faces stayed consistent across clips, and the over-the-shoulder and reverse shots came out exactly as prompted. One weak point: the red wine on Maya's face reads a bit like blood. Next time prompt "white wine" or "water".

## Step 4: Edit (join the clips and add the hook text)
- Join the 4 clips into one video of about 60 s, scaled to 720×1280 at 30 fps. Script: `drama/assemble.sh`.
- Burn the hook text into the first 3.5 seconds: white bold text with a black outline, two short lines of at most 30 characters each, placed near the top (about 16% down).
- Gotcha: put the hook text in a text file (ffmpeg `textfile=`). Apostrophes like "didn't" break the command when typed straight into it.
- In CapCut the same thing is done by dropping the 4 clips on the timeline and adding a text layer for the first 3 seconds.

## Hooks used
| Video | Hook text |
|---|---|
| The Waitress | "She humiliated a waitress... / then went to her job interview" |
| The Vows | "The bride didn't read her vows... / she read HIS texts" |
| The Parking Spot | "He insulted a stranger... / then needed him to save his child" |
| Grandma's Will | "They called her useless... / until Grandma's will was read" |
| Thanksgiving | "She announced her pregnancy... / and my husband choked" |

## Continuity slips to watch for
- Grandma's Will: Emily appears without her glasses in clip 1 and with them in clip 2. Fix: repeat the signature item in every prompt ("Emily, ALWAYS wearing round wire glasses").
- Hard-to-read props (phone screens, receipts): the AI draws garbled text. Keep them brief, out of focus, or replace them in the edit.

## Workflow timing (real numbers from this batch)
- 15 portraits: about 1 minute.
- Each 15 s clip at 720p: about 3–6 minutes to render. Running 8 at once, 20 clips took about 20 minutes.
- Joining each video and adding the hook text: under 1 minute.

## Final cost of the first 5 videos
- **Credits used: 2,115** (6,064 → 3,949): 20 clips × 105, plus 15 portraits at about 1 each. The 2 clips the filter blocked were refunded.
- **Per finished 1-minute video: about 423 credits.**
