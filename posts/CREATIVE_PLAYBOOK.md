# Rocduert daily post — creative playbook

Read this before making any Rocduert image post. The goal: a post a human creative director would be proud of — one clever idea, drawn beautifully, instantly understood, actually useful.

## 1. How a human creative thinks (do these in order, in your head)

1. **Find the human truth first, not the product.** Start from something people already feel but rarely say
   (e.g. "customers google you before they walk in", "nobody reads the terms", "the app you deleted after 1 use").
   An idea without a human truth is decoration.
2. **Find the tension.** What's the gap between what people believe and what's really happening?
   ("My shop is better" vs "the other shop is easier to find".)
3. **Write many bad ideas fast.** Before choosing, list 15–20 rough angles in one go, including silly ones.
   The first 5 are always the obvious ones — throw them away. Good ideas sit in the second half of the list.
4. **Collide two unrelated things.** New ideas = two unconnected thoughts joined.
   Tech idea × everyday Kerala object (chai glass, auto-rickshaw meter, lottery ticket, tiffin box, umbrella, temple queue, wedding album, ration card, fish market scale…).
5. **Twist / reversal.** Flip the expected: the website as the shop's night-watchman, the bug as a guest who never leaves, the old ledger book that crashes.
6. **One visual metaphor, one message.** If it needs two sentences to explain, it's not done. The picture should land in 2 seconds; the headline adds the smile.
7. **Simplest execution wins.** Remove every element that doesn't help the idea. Empty space is a design element.
8. **Incubate & judge cold.** After choosing, step away (do another task), then judge: Would I stop scrolling? Would I share it? Is it true? Is it useful? Is it ours (could only Rocduert say this)? If any answer is no — go back to step 3.

## 2. Content buckets (rotate — never the same bucket two days running)

| Bucket | What it is | Example |
|---|---|---|
| NEWS | Something launched in tech in the last 48 h, explained in one picture + what it means for businesses/devs | "iPhone apps without a Mac now exist" |
| TRUTH | A business/human truth about digital presence | "Your competitor isn't better. They're just easier to find." |
| MYTH vs REAL | Busting a common belief | "A website is a one-time cost" |
| HOW-TO carousel | 2–3 slides of genuinely useful steps/tips | "3 signs your website is losing customers" |
| DEV insight | For developers/testers: one clever tip, tool, or habit | "AI writes the code. You still own the bugs." |
| BEHIND THE CODE | Humour/truth about building software | "Estimated: 2 days. Actual: …" |

**News rule:** every day first check what launched in the last 24–48 h (AI models, dev tools, Apple/Google/Meta/OpenAI/Anthropic/Expo/Vercel/GitHub releases, Indian digital/UPI/ONDC news). If something notable and useful launched, the post is about that. Verify facts from the official source before writing.

**Format mix:** about 4 single images and 3 carousels (2–3 slides) per week. Carousel when the insight needs steps; single when one metaphor says it all. Carousel slide 1 = hook, last slide = takeaway + soft CTA.

## 3. Look — Rocduert premium dark poster (Mohammed's choice, Dec 9 — replaces everything earlier)

Brand language taken from rocduert.com: dark forest-green sections with a felt/paper texture, cream text, mint/soft-lime accents (see section 4 — section 4 overrides any colour named elsewhere) — plus 3D objects in forest green, brass, travertine, ceramic, leather.

**Quality bar = his reference posts** (dark agency posters): what makes them good —
1. ONE big hero character or object, photoreal 3D, filling 55–70 % of the frame (statue-like characters, astronauts, robots, hands, iconic objects). Here: invent ORIGINAL characters/objects in cream marble, crumpled paper, deep-green glass or ceramic — never their statues/astronaut/chess/VR compositions.
2. Depth layering: a giant outlined "ghost" word BEHIND the subject (cut the subject out and put it on top), headline in front at the bottom over a dark fade.
3. Typography mix: huge heavy grotesque (Archivo 900, tight -0.045em) or condensed (Anton) + an elegant Playfair Display italic line in mint #CAF0CE with underline + small Plus Jakarta Sans copy; one soft-lime #B7D386 highlighted word with glow; soft-lime pill kicker.
4. One accent colour with real light: mint/soft-lime glow lights the subject.
5. Thin meta bar at top: R-mark + Rocduert | "Coded to innovate" | "Web · Apps · AI", hairline rule under it; cream CTA pill bottom-left; ROCDUERT.COM tracked bottom-right.
6. Paper grain over everything (soft-light), vignette.

Workflow: generate the hero in ChatGPT on a plain dark-green background (no text) → download → cut the subject out with a colour/luminance key (numpy+scipy: keep the largest bright component, blur edge 1.5px) → HTML layers: bg image, ghost word, cutout, bottom fade, grain, type.

## 4. Colour — ONLY these (sampled pixel-by-pixel from Rocduert's own Instagram posts, Dec 9 — Mohammed's rule)

| Role | Hex |
|---|---|
| Dark background greens (bottle green, with crumpled-paper texture) | #0C241C, #113226, #1A4032, #081D17 |
| Deep green (torn paper, highlight boxes, pills, headline green) | #1B3920, #1C3D32, #1E3C2F, #2C482F, #094C2F |
| Cream paper (crumpled paper texture) | #E9E0D7, #F0E8E0, #E2DED3 |
| Mint (glow, light accent text) | #CAF0CE |
| Soft lime (highlight word, pill, ring/glow core) | #B7D386 |
| Muted sage (waves, small details) | #3D5B4C, #4E6948 |
| Ink text | #141B12, #141617 |

NOT allowed: brass/gold, neon yellow-lime #D9EE3A, emerald #35A86A, purple, blue, red. Paper texture (crumpled cream paper or crumpled dark-green paper) is part of the brand — always use it. Both light (cream crumpled paper + torn deep-green edges) and dark (crumpled bottle-green) posters are on-brand; rotate them.

## 5. Copy

- Captions in **English only** (no Malayalam).
- Caption shape: hook line → 2–4 short lines of value → soft CTA → rocduert.com and work.rocduert.com → 8–15 relevant hashtags.
- No hard selling inside the image. One soft line max ("Let's build yours →").

## 6. Hard rules

- Never post or schedule without Mohammed's explicit approval of the finished image + caption.
- Never upload anything with a generator watermark; never remove/cover watermarks — regenerate watermark-free instead (ChatGPT images have none; Google Flow images do — don't use Flow for posts).
- Free plans only. Never pay or upgrade.
- References he shares are for quality only — never copy them.
- Every day a different idea, bucket and composition. Check `posts/state.json` history to avoid repeats.
