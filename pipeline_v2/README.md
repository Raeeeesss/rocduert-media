# pipeline_v2 — realistic dialogue films (from Part 1 of "Mac ഇല്ലാതെ", 9 Dec 2026)

- Story, characters, shot lists: series bible doc (Claude Docs) id 5844aaa0-1ccf-4c2e-8dfc-ffe9b86282d5.
- Clips: Google Flow, Gemini Omni 1.2 Flash, 9:16, 8 s, sound on, Flow Characters with assigned voices (24 credits per clip).
- `inserts.html`: phone/laptop screens and the end card, rendered with Playwright at 24 fps:
  `render(mode, t)` with mode notes | chat | chatdel | feed | end. Edit the text constants per part. Fonts in `fonts/`.
- `assemble.py`: EDL of (shot, source, in, out, grade, loudness target, kind) -> graded 1080x1920 24 fps segments -> concat.
  Paths at the top (R raw clips, I insert frames, S segments). `ONLY=01,17 python3 assemble.py` re-renders chosen shots.
  Then mix bed (rain/room + typing + soft music) and two-pass loudnorm -14 LUFS, x264 crf 19 maxrate 8M.
- `thumb.html`: thumbnail layout (frame + title in Anek Malayalam, brand colours). Keep the watermark corner visible.
- Never crop, blur, cover or remove the Flow watermark.
