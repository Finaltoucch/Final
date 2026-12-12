# Production Workflow, Tools, and Costs for Solo-Creator AI Micro Dramas (as of Dec 2026)

> Method note: Research date 2026-12-12. Page fetching (WebFetch) was blocked in this session for several hosts (lollipop.im, invideo.io, freeaivideohub.com), so findings come from search-result extracts, not full-page reads. Most sources are vendor blogs, affiliate pricing sites or tool marketing. Pricing figures often conflict between sources and change monthly, so treat every price as approximate and check it against the official page before using it in a budget. No Reddit (r/aivideo, r/StableDiffusion) threads surfaced in searches.

## 1. Step-by-step pipeline (script to vertical 9:16 export)

### Takeaway
The pipeline that has become standard is "lock it in stills, then animate". LLM script and beat sheet, then a character pack and keyframes in an image model (Nano Banana / Flux / Midjourney), then image-to-video with reference "elements" (Kling, Seedance, Veo), then a separate voice and lip-sync pass where needed, then music/SFX, then editing and subtitles in CapCut or Premiere at 9:16. All-in-one "drama studios" that collapse these steps appeared in late 2026.

### Cited Findings
- **Character consistency is a pipeline step, not a prompt trick.** A two-stage workflow (build a character pack with Nano Banana, then animate with a video model) is the recommended pattern — [wmhub.io](https://wmhub.io/blog/how-to-maintain-character-consistency-in-ai-video); [astorie.ai, Nano Banana 2 workflows](https://astorie.ai/blog/nano-banana-2-workflows)
- **Nano Banana Pro + Kling is a creator-described "power couple" for storytelling:** keyframes and character in Nano Banana Pro, animation in Kling — [AI for Real Life newsletter](https://ai-for-real-life.beehiiv.com/p/the-power-couple-of-ai-storytelling-how-nano-banana-pro-and-kling-just-leveled-up-my-workflow)
- **Storyboarding:** Higgsfield Popcorn turns one prompt plus up to 4 reference images into up to 8 storyboard frames that keep the same character, light and setting. It costs 1.5 credits per image — [glbgpt Popcorn review](https://www.glbgpt.com/hub/higgsfield-popcorn-review/); [aliteq Popcorn](https://aliteq.com/higgsfield-popcorn)
- **Reference "elements":** Kling O1 Elements accepts up to 7 reference photos so the same people and props appear in every shot. Creators save each character as an element and tag it in prompts — [cinemadrop / aliteq guides via search](https://www.cinemadrop.com/blog/ai-short-drama); [aliteq micro drama guide](https://aliteq.com/how-to-make-an-ai-micro-drama)
- **Seedance 2.0** (ByteDance, via Dreamina/CapCut, BytePlus and third-party hosts) supports up to 9 reference images for character consistency and generates native audio in the same pass (vendor claims) — [Atlas Cloud](https://atlascloud.ai/blog/tips/seedance-2.0-animation-2d); [HeyGen Seedance 2 page](https://www.heygen.com/en-au/models/seedance-2)
- **Kling 3.0:** up to 15-second clips with native audio and multi-shot — [nanobanana.io Kling 3.0 page](https://nanobanana.io/models/kling-3-0); [Kling 3.0 credit cost guide](https://kling.ai/blog/kling-video-3-0-credit-cost-guide)
- **Voice:** ElevenLabs is the default for dialogue. Eleven v3 is its current flagship TTS model, at about 1 credit per character. Instant Voice Cloning is on Starter and up, Professional Voice Cloning on Creator and up — [DEV Community ElevenLabs pricing](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549); [bigvu](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/)
- **Lip sync as a separate pass:** a common pattern pairs a Nano Banana still (which holds the face) with a separate lip-sync/avatar model that handles mouth movement — [wmhub.io](https://wmhub.io/blog/how-to-maintain-character-consistency-in-ai-video); [socialyn guide](https://socialyn.ai/guides/how-to-make-ai-short-drama)
- **Editing:** CapCut's basic editor is free, and CapCut Pro is a paid upgrade priced by region — [openmicrodrama tools](https://openmicrodrama.com/tools); [aliteq](https://aliteq.com/how-to-make-an-ai-micro-drama)
- **Episode format benchmark:** invideo's documented series ran 1.5 to 2 minute episodes. A 3-person team made 10 episodes in 3 days (vendor case study) — [invideo how-to](https://invideo.io/blog/how-to-make-ai-micro-drama/)

### Inferences
- A practical solo pipeline, in order:
  1. LLM (Claude, ChatGPT, Gemini) for series bible, episode beats with a cliffhanger per episode, and shot list.
  2. Character sheets (front, 3/4 and profile, plus outfits) in Nano Banana Pro or Midjourney.
  3. Keyframes per shot in Nano Banana Pro / Flux / Popcorn using those references.
  4. Image-to-video in Kling 3.0 or Seedance 2.0 with elements or references (Veo 3.1 for hero shots).
  5. Dialogue in ElevenLabs, or native audio from Kling/Seedance/Veo.
  6. Lip-sync fixes with Kling Lip Sync, HeyGen, Hedra or OmniHuman.
  7. Music and SFX (native model audio, or a stock/AI music library).
  8. CapCut assembly with auto-captions, exported at 1080x1920.
- Native-audio models (Veo 3.1, Kling 3.0, Seedance 2.0) increasingly fold steps 5 and 6 into generation for short lines. A separate lip-sync pass remains the fallback for longer dialogue.

### Gaps
- Music/SFX tooling (Suno, Udio, ElevenLabs Music/SFX, Epidemic) and 2026 prices were not researched in this pass.
- Specific subtitle tooling beyond CapCut auto-captions was not verified.
- Kling 3.0 "Omni" voice-binding details could not be confirmed from Kling documentation.

## 2. Leading 2026 tools and pricing tiers

### Takeaway
For video, Kling 3.0 and Seedance 2.0 are the workhorses for drama: both have strong reference consistency and native audio. Veo 3.1 is the premium option. Sora is effectively out: the app was discontinued in April 2026 and the API in September 2026. Nano Banana Pro is the leading consistency-friendly image model. ElevenLabs dominates voice. Higgsfield is the leading aggregator and now has a dedicated Short Drama Studio.

### Cited Findings
**Video generation**
- **Kling (3.0):**
  - Free tier is about 66 credits a day — [HeyGen Kling pricing guide](https://www.heygen.com/blog/kling-ai-pricing)
  - Paid plans per Zemith (checked 12 Nov 2026): Standard $10/mo for 660 credits, Pro $37/mo for 3,000, Premier $92/mo for 8,000, Ultra+ $619/mo for 57,000 — [Zemith](https://www.zemith.com/learn/kling-pricing)
  - Photutorial gives Standard at $8.80 — [Photutorial](https://photutorial.com/kling-ai-review/)
  - Kling 3.0 credit rates: 12 credits/s at 1080p with audio, 8 without; 9 and 6 at 720p; 30 credits/s at native 4K — [Photutorial](https://photutorial.com/kling-ai-review/); [Kling blog](https://kling.ai/blog/kling-video-3-0-credit-cost-guide)
  - Credits do not roll over — [Flexprice](https://flexprice.io/pricing-index/kling-ai)
  - Official API is about $0.126/s for 720p with audio — [openmicrodrama cost breakdown](https://openmicrodrama.com/guides/cost-breakdown)
- **Seedance 2.0:**
  - Priced per token, and cost varies up to about 1:1.8 by resolution and input mode — [BytePlus](https://www.byteplus.com/en/product/seedance)
  - Third-party rate from about $0.09/s. A 60-second 720p anime short is estimated at about $11.61 — [Atlas Cloud](https://atlascloud.ai/blog/tips/seedance-2.0-animation-2d)
  - Dreamina advertises steep intro discounts ("98% OFF"), with prices varying by region — [Dreamina pricing](https://dreamina.capcut.com/seedance/seedance-2-0-pricing)
  - Dreamina also markets a "Seedance 2.5 for short drama". This is unverified — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-5-for-ai-short-drama)
- **Veo 3.1 (API, per second, audio included):**
  - Lite about $0.05–0.08, Fast about $0.10–0.30, Standard $0.40 (720p/1080p) to $0.60 (4K) — [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/); [convly](https://convly.ai/model/veo-3-1/)
  - Sources disagree slightly on Fast 1080p ($0.12 vs $0.15)
- **Sora 2:**
  - Was $0.10/s (720p) to $0.70/s (Pro, 1080p) — [convly](https://convly.ai/sora-2-vs-veo-3/)
  - The Sora app was discontinued 26 Apr 2026, and the API stopped accepting requests 24 Sep 2026 — [nihardaily](https://www.nihardaily.com/posts/sora-2s-api-is-gone-what-replaces-it). Flag: single secondary source. Verify, but treat Sora as unavailable for new pipelines.
- **Runway (Gen-4.5):**
  - Standard $12/user/mo (annual) for 625 credits; Pro $28 annual / $35 monthly for 2,250; Max $76 for 9,500 — [aitoolsbakery](https://aitoolsbakery.com/blog/ai-video-generator-pricing-compared/); [locitra](https://www.locitra.com/blog/ai-video-pricing-comparison/)
  - The Unlimited plan was retired in 2026, and the free tier is a one-time 125 credits — [Higgsfield unlimited roundup](https://higgsfield.ai/blog/best-unlimited-ai-video-generators)
- **Hailuo / MiniMax:**
  - Prices conflict: Standard is listed at $7.99 or $14.99/mo, Pro at $24.99 or $54.99, top tier around $184–199.99/mo — [costbench](https://costbench.com/software/ai-video-generators/hailuo-ai/)
  - MiniMax H3 is the newer model. Atlas Cloud advertises it from $0.02/s on promotion — [Atlas Cloud](https://atlascloud.ai/blog/tips/seedance-2.0-animation-2d)

**Aggregator: Higgsfield**
- Plans: Starter $19/mo for 270 credits; Plus $59/mo ($47 annual) for 1,200; Ultra $129/mo ($99 annual) for 3,000 — [Krea](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs); [Voyager](https://voyager.so/blog/higgsfield-pricing); [Scopeful](https://www.scopeful.org/tools/higgsfield)
- Older pages list Basic $9 / Pro $29 / Max $79, which is outdated
- "Access to characters" (Soul ID) is included on Plus and Ultra, not on Free or Starter — [Voyager](https://voyager.so/blog/higgsfield-pricing)

**Image generation**
- **Nano Banana Pro (Gemini API):** about $0.134 per 1K/2K image and $0.24 per 4K image, with Batch API at half price ($0.067 / $0.12). fal and Replicate charge about $0.15 / $0.30 — [modellix](https://www.modellix.ai/blog/nano-banana-pro-pricing); [benchlm](https://benchlm.ai/media-pricing/nano-banana)
- **Nano Banana 2:** about $0.08 per keyframe — [openmicrodrama](https://openmicrodrama.com/guides/cost-breakdown)
- **Midjourney:** Basic $10, Standard $30, Pro $60, Mega $120 per month, with 20% off annual — [dev.to](https://dev.to/_37bbf0c253c0b3edec531e/midjourney-v1-video-price-and-compare-to-competitors-2l35). Flag: possibly outdated source, but these tiers have been stable for years.

**Voice**
- **ElevenLabs:** Free $0 (10k credits, no commercial license); Starter $6 (30k); Creator $22 (121k); Pro $99 (600k); Scale $299 (1.8M); Business $990 (6M) — [DEV Community](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549); [eesel](https://eesel.ai/blog/elevenlabs-pricing); [openmicrodrama](https://openmicrodrama.com/tools)
- An older source lists Scale at $330 for 2M credits — [DEV Community](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549)

**Lip sync / avatars**
- **Hedra Character-3 API:** $0.025/s (540p), $0.05/s (720p), $0.0625/s (1080p). Plan prices are disputed ($8 Lite / $20 Basic) — [promer](https://promer.ai/blog/hedra-review); [morphed](https://morphed.app/blog/hedra-alternatives)
- **HeyGen:**
  - API: Avatar IV $0.05/s, Avatar V $0.0667/s — [teamday Nov 2026](https://www.teamday.ai/blog/best-ai-avatar-models-2026)
  - Plans: Creator $29/mo ($24 annual), Pro $49, Business $149 plus $20/seat, and a free plan with 3 watermarked videos — [teamday](https://www.teamday.ai/blog/best-ai-avatar-models-2026)
- **Kling:** Lip Sync is 5 credits per 5-second clip (about $0.014/s via gateways). Kling AI Avatar v2 is $0.056/s Standard and $0.115/s Pro on fal — [teamday](https://www.teamday.ai/blog/best-ai-avatar-models-2026); [agentpedia](https://agentpedia.codes/blog/best-ai-lip-sync-tools-2026)
- **One-minute talking-head cost (API list prices, 14 Nov 2026):** HeyGen Avatar IV about $3.00, Avatar V about $4.00, Kling Avatar v2 Std about $3.37, MiniMax H3 Max lip sync about $5.76, OmniHuman v2 about $6.30 — [teamday](https://www.teamday.ai/blog/best-ai-avatar-models-2026)

**Editing**
- **CapCut Pro:** about $19.99/mo per one third-party review, but regional pricing varies — [aitoolsbakery / locitra roundups](https://www.locitra.com/blog/ai-video-pricing-comparison/). Low confidence.

### Inferences
- A realistic solo subscription stack runs about $100–250/month: Kling Pro ($37) or Higgsfield Plus ($59), plus ElevenLabs Creator ($22), plus Nano Banana via API or Higgsfield (around $10–30), plus Midjourney Standard optional ($30), plus CapCut Pro ($20), plus an LLM subscription ($20). Heavy retake volume pushes video credits much higher.
- Pika was not cited in any 2026 drama workflow source found. It appears to have dropped out of the drama-specific conversation (inference, not confirmed).

### Gaps
- Official, first-party price pages could not be fetched. All prices are from secondary sources.
- Google consumer plans (AI Pro / Ultra, Flow credit allowances) for Veo were not confirmed.
- Flux pricing and use in drama workflows was not researched.

## 3. Typical cost and time per minute / episode / series

### Takeaway
Cash cost for a solo creator is dominated by video-generation retakes. Credible estimates cluster around $30–150 per finished minute on commercial tools, or roughly $20–150 per 1–2 minute episode for lean production, versus about $1,000/episode in invideo's polished team benchmark. A 30–60 episode series of 1–2 minute episodes therefore runs from under $1,000 (lean, Chinese-style efficiency) to $5,000–10,000+ (premium, high retakes). Labor is about 7–11 hours per episode solo.

### Cited Findings
- **Cost formula:** cost per finished minute = price per second × 60 × retake factor. With a 3:1 take ratio, plan on $8.40 to $85.14 per minute depending on the model — [openmicrodrama](https://openmicrodrama.com/guides/cost-breakdown)
- **Ranges by method:** under $5/min for model-only generation; $30–100/min once regenerations and a 1080p final are counted — [sincosphere](https://sincosphere.com/learn/ai-short-drama-cost/)
- **Western vs Chinese producers:** Western producers on commercial APIs spend an estimated $50–150 per finished minute. About $30/min is cited for heavily optimized Chinese operations — [lollipop AI production cost](https://www.lollipop.im/blog/ai-production-cost/); [minionarts](https://www.minionarts.com/blogs/ai-microdrama-cost-breakdown-season)
- **Higgsfield's launch figure for a premium series:** $60–100 per finished minute (vendor claim) — [aliteq Higgsfield Short Drama](https://aliteq.com/higgsfield-short-drama)
- **aliteq's credit estimate:** Kling 3.0 takes an episode to 378–630 credits. At 3 takes per keeper it comes to about 675 credits (about $33), excluding lip sync, voice, references, music and editing — [aliteq](https://aliteq.com/how-to-make-an-ai-micro-drama)
- **invideo benchmark:** about $1,000 all-in per 1.5–2 minute episode with a 3-person team (10 episodes in 3 days). Its modeling says storyboard-first generation could cut this to about $600 — [invideo](https://invideo.io/blog/how-to-make-ai-micro-drama/); [invideo profitability](https://invideo.io/blog/ai-micro-drama-solo-creator-profitability/)
- **Lollipop (vendor) solo benchmark:** 7–11 hours of work per episode, with cash spend near zero if you stack free tiers. It claims $50–500 per episode — [lollipop cost breakdown](https://www.lollipop.im/blog/creator-story-cost-breakdown/); [lollipop what is micro drama](https://www.lollipop.im/blog/what-is-micro-drama/)
- **One reported solo creator (via TVBS):** about $280 per finished minute, about $28,000 for twelve 8-minute episodes. This is a single creator's account — [aidramareviews](https://aidramareviews.com/guides/cost-to-make-an-ai-drama.html)
- **Season models:** one models 10 episodes of 90 seconds at $300–1,150, and 100 episodes at $3,000–11,500 — [sincosphere](https://sincosphere.com/learn/ai-short-drama-cost/). A 90-minute season at $30/min is about $2,250 — [minionarts](https://www.minionarts.com/blogs/ai-microdrama-cost-breakdown-season)
- **Live-action comparison:** live-action vertical drama costs about $2,500–3,300 per finished minute, or $15K–300K per US series — [sincosphere](https://sincosphere.com/learn/ai-short-drama-cost/); [lmtds-studio](https://www.lmtds-studio.com/blog/ai-short-drama-cost-tiers)
- **Fliki's estimator:** about 39 credits for a 1-minute episode. Budget about one third above the estimate for a first episode — [Fliki](https://fliki.ai/blog/how-to-make-ai-micro-drama)

### Inferences
- **Worked example, solo, 1.5-min episodes, Kling 3.0 at 1080p with audio, 3x retakes:**
  - 90s × 12 credits × 3 = about 3,240 credits, roughly one Kling Pro month ($37), per episode.
  - Plus voice, keyframes and lip sync of about $5–15.
  - So about $40–60 cash per episode, or $1,200–3,600 for a 30–60 episode series, plus subscriptions.
  - Time is about 8–10 hours per episode, so 250–600 hours per series.
- A 720p draft followed by an upscale of the keepers, and storyboard-first planning (approving stills before animating), are the main levers for cutting the retake factor.

### Gaps
- No independent time-tracking data beyond vendor-reported hours.
- Per-series totals for 20–60 episode runs come from models, not documented completed solo series.

## 4. Biggest problems and creator workarounds

### Takeaway
The top failure points are face and outfit drift across shots and episodes, lip sync breaking in multi-character dialogue, uncanny or flat emotional acting, and continuity errors (props, lighting, wardrobe). The workarounds are structural: locked reference packs and elements, single-subject dialogue framing, separate lip-sync passes, short clips stitched in the edit, and heavy cherry-picking.

### Cited Findings
- **Drift:** most AI image tools historically "fail spectacularly" at keeping the same character identical across images — [AI for Beginners Substack, Aug 2025](https://aiforbeginners.substack.com/p/making-ai-characters-that-actually) (older)
- **Face drift fix:** when a face drifts, ask Nano Banana to swap the subject in a new image back to the reference character — [beehiiv creator post](https://ai-for-real-life.beehiiv.com/p/the-power-couple-of-ai-storytelling-how-nano-banana-pro-and-kling-just-leveled-up-my-workflow)
- **Outfit-change caveat:** re-prompting Nano Banana 2 for an outfit change tends to subtly drift the face, so generate wardrobe variants from the locked reference — [astorie.ai](https://astorie.ai/blog/nano-banana-2-workflows)
- **Lip sync limits:** two talking faces in one shot is where lip sync and consistency are most likely to break. Use single-shot (one speaker) framing for dialogue — [wmhub.io](https://wmhub.io/blog/how-to-maintain-character-consistency-in-ai-video); [socialyn](https://socialyn.ai/guides/how-to-make-ai-short-drama)
- **Kling lip-sync progress:** Kling 2.6 improved lip sync, and 3.0/4.0 claim further gains (the 4.0 claim is unmeasured by the reviewer) — [search extract, stackshare / cinemadrop](https://www.cinemadrop.com/blog/ai-short-drama)
- **Solo QC risk:** solo or agent-driven workflows show more character drift and continuity errors when quality control is thin — [freeaivideohub](https://www.freeaivideohub.com/blog/how-to-make-an-ai-drama-series)
- **Retakes are the main cost driver,** and some sources assume 1–5 takes per kept clip — [aliteq](https://aliteq.com/how-to-make-an-ai-micro-drama); [openmicrodrama](https://openmicrodrama.com/guides/cost-breakdown)
- **Consistency claims are vendor-reported:** DramaPixel claims 93% cross-episode consistency (vendor) — [DramaPixel review / GlobePRWire](https://www.financialcontent.com/article/globeprwire-2026-10-22-dramapixel-review-2026-a-deep-look-at-the-short-drama-ai-platform). Seedance's character-consistency lead is also claimed by sellers (HeyGen, PixVerse) without independent benchmarks — [PixVerse review](https://pixverse.ai/en/blog/seedance-2-0-review-prompts-and-use-cases)

### Inferences
- **Common workaround set:**
  - Master character sheet and element per character.
  - Location reference plates for continuity.
  - Fixed seed and style prompt.
  - Shot-reverse-shot coverage instead of two-shots for dialogue.
  - Keep clips at 3–8 seconds so drift has no time to accumulate.
  - Hide hard emotions with reaction close-ups, music and SFX.
  - Let captions and voice performance carry the emotion: ElevenLabs v3 audio tags help with delivery.
  - Fix residual mouths with a dedicated lip-sync model.
- Emotional acting and uncanny valley remain the least-solved issues. No source offered a reliable technical fix beyond model choice and selection.

### Gaps
- No Reddit or community threads were retrieved, so practitioner-level workaround detail is thin.
- No independent benchmark compares character consistency across Kling / Seedance / Veo.

## 5. All-in-one "AI drama" tools and templates

### Takeaway
A wave of script-to-episode "drama studios" launched in 2026. The most notable are Higgsfield Short Drama Studio (launched 16 Nov 2026, early preview, desktop only), ImagineArt AI Drama Studio, ByteDance's Jimeng/Dreamina short-drama tools, Topview, Genspark, invideo Agent One, and many smaller apps. All capability claims are vendor-reported.

### Cited Findings
- **Higgsfield Short Drama Studio:** launched about 16 Nov 2026. It turns one script into a full season with the same cast across episodes. It is desktop only and in early preview/beta, and launch dates differ across sources — [Higgsfield blog](https://higgsfield.ai/blog/higgsfield-short-drama-studio); [X launch post](https://x.com/frankyecom/status/2122485101095256513); [aliteq](https://aliteq.com/higgsfield-short-drama). Higgsfield also offers "Drama Ads" — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/higgsfield-drama-ads)
- **ImagineArt AI Drama Studio:** called the most complete all-in-one in one comparison. It saves each character's appearance and voice as a reusable element, with lip-synced dialogue, multi-language dubbing and 1–3 minute episodes — [screenweaver comparison](https://www.screenweaver.ai/blog/ai-short-drama-generator)
- **Other tools:**
  - Anijam: script to vertical episode with a cast-designing agent and 30+ voices — [Anijam](https://www.anijam.ai/tools/ai-short-drama-generator/)
  - Aniv — [Aniv](https://aniv.ai/)
  - SceneMixer: locked reference art and storyboard per episode, credit packs from $1.49 — [SceneMixer](https://scenemixer.com/ai-short-drama-generator/)
  - FrameYan: up to 48 shots per episode, exports at 720p/30fps up to 3 minutes — [FrameYan](https://frameyan.com/ai-drama)
  - aishortdrama.org: $9.99 per 30-second episode — [aishortdrama.org](https://aishortdrama.org/)
  - DramaPixel — [GlobePRWire](https://www.financialcontent.com/article/globeprwire-2026-10-22-dramapixel-review-2026-a-deep-look-at-the-short-drama-ai-platform)
  - Lollipop — [lollipop](https://www.lollipop.im/blog/what-is-micro-drama/)
- **Roundups** also name ByteDance Jimeng short-drama studio, Genspark Media Studio, Topview Drama Studio, Alici AI and invideo Agent One. Episode length and cross-episode continuity need verification — [Alici roundup](https://alici.ai/blog/best-ai-short-drama-generators)
- **Fliki** publishes a micro-drama guide and credit estimator — [Fliki](https://fliki.ai/blog/how-to-make-ai-micro-drama)

### Inferences
- All-in-one tools trade control for speed. They suit testing many concepts cheaply, while serious series still use a modular stack (Nano Banana + Kling/Seedance + ElevenLabs + CapCut) for quality control. Many of these tools are wrappers around the same underlying models (Kling, Seedance, Veo).

### Gaps
- No independent quality reviews of Higgsfield Short Drama Studio or ImagineArt Drama Studio. Per-episode pricing for most studios is unpublished.
