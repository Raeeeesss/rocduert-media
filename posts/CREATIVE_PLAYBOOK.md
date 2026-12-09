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

## 3. Look — brand QUALITY + COLOURS from his posts, LAYOUT different every day

Brand references (quality, colour, render style — NOT layout): posts/style_ref_master.png (ghost, light), posts/style_ref_dino.png (cream crumpled paper), posts/style_ref_plane.png (dark forest green). What they share: photoreal premium 3D hero, soft cinematic studio light, contact shadows, mint rim/glow, paper grain, Manrope ExtraBold headlines, the palette in section 4. What changes every post: background, layout, text placement.

The hero must ACT OUT the headline (ghost = ghosting, hamster in a wheel = hamster-powered website, snail with rockets = scale faster, puzzle pieces = brand tone, figure pulling another up = brand up, sloth = boring, half-rotten pomegranate = posting vs marketing). Learn the thinking from the agency references; never copy their subjects. More: https://in.pinterest.com/pin/1128785094134258316/ (open in his Chrome).

### Layout library (rotate — never the same layout or the same background two posts in a row; log layout id in state.json)
- L1 Light gradient + glass card: cream→sage glow, headline top-left with one boxed word + one lime-highlight word, side line, hero centre (ghost post).
- L2 Cream crumpled paper + labels: logo bar top, hero centre with two hand-written labels and arrows (before/after), big two-line headline bottom centre (dino post).
- L3 Dark forest-green + centred headline top: 3-line centred headline with a lime highlight box, hero lower middle with hand-written arrow labels, one-line takeaway bottom centre (hamster v2).
- L4 Dark green split: headline left column, hero right, thin glowing curve, service icons row along the bottom (paper-plane post).
- L5 Torn paper: cream paper with torn deep-green edges top-right/bottom, headline top-left with a deep-green highlight word, quote line with a green bar, hero bottom-right (giraffe post).
- L6 Huge stacked condensed headline on the left (4–5 lines, alternating lime/cream words), character on the right looking at it, dotted arrow, small swipe pill.
- L7 Diagonal bold headline on the right, hero object on the left at an angle, dark background with glow spill.
- L8 Big centred headline in the upper half + a pill sub-line, hero at the bottom on a dark floor with one soft glow side.
- L9 Split comparison: one object split in two (good half / bad half), labels both sides, question line in a pill at the bottom, light background.
- L10 Two hands / two objects entering from the bottom corners meeting in the middle, headline top-left with one highlighted line, thin grid.
- L11 Carousel slide: big number tab top-left (1, 2, 3), headline with one highlighted word, product/hero bottom-right, swipe pill bottom-left.

### Workflow (how his posts were made)
1. In his Chrome open chatgpt.com, attach the brand references (style_ref_master.png + style_ref_dino.png + style_ref_plane.png, copied under /home/claude) with the "Attach photos" input. If the palette is not already in that chat, first ask (no image): "give me the exact HEX palette, closest Google font and shared style rules of these 3 posts" and compare it with section 4.
2. Then ask for the WHOLE poster in one go: "use exactly that palette, Manrope ExtraBold and those style rules, but a DIFFERENT layout: <chosen layout description>", exact headline lines (which word in which box), labels, bottom line ending "with Rocduert.", the hero acting out the pun, "keep the top-left corner empty, no logos, no other text". Avoid typing # hex codes in the prompt (they turn into slow chips that freeze the page); use the colour NAMES ChatGPT listed.
3. Download at full size, check every word letter by letter, crop to 4:5, resize 1080x1350, overlay the real cream (dark bg) or ink (light bg) R-mark + "Rocduert" (Plus Jakarta Sans 700, 27px) in the empty top-left corner.

## 4. Colour — ONLY these (his posts; pixel-sampled and confirmed by ChatGPT's own analysis, Dec 9)

| Name | Hex | Use |
|---|---|---|
| Deep Forest Green | #103427 (≈#113226) | dark backgrounds |
| Dark Emerald | #062018 (≈#0C241C) | dark edges, shadows |
| Rocduert Green | #004020 (≈#094C2F) | green headline text on light |
| Deep green boxes | #1B3920 / #1C3D32 | highlight boxes, pills, torn paper |
| Muted Sage | #405C4F | transitions, soft shadows |
| Lime Sage | #B5D58A (≈#B7D386) | highlight box behind a word |
| Soft Mint | #D9F0DA / #CAF0CE | glows, outlines, light accent words |
| Pale Mint Green | #C5E8D3 | ambient glow |
| Green Wave | #A7C7B1 | dotted waves, particles |
| Emerald Glow | #477F69 | background glow on light posts |
| Warm Cream | #F2EEE8 | light backgrounds |
| Paper Ivory | #EAE5DE (≈#E9E0D7) | paper texture |
| Ink Black | #111714 | text |
| Soft White | #F5F5F0 | text/logo on dark |

NOT allowed: gold/brass, neon yellow-lime, saturated neon green, emerald #35A86A, purple, blue, red, orange. Font: Manrope ExtraBold 800 (headlines), SemiBold 600 / Medium 500 (small text).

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
