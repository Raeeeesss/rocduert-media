# Daily run - exact procedure (written 2026-12-08 after producing Part 1)

HARD RULES
- Never post, schedule, upload to Drive/Metricool/Buffer, or push VIDEO or THUMBNAIL files anywhere in a scheduled run. Mohammed must approve in chat first.
- Never remove, crop, blur, cover or hide the Google Flow / Veo watermark, and never ask a tool to. Never remove the AI label when posting.
- Free plans only. Never click Upgrade / Buy credits / Get more. Never use 4K or upscale-with-credits options.
- ElevenLabs: always `generations_count: 1`; never repeat a generation call; never retry a speech generation.
- Reply language for Mohammed: Malayalam script with English technical terms, direct, no hedging.

## 0. Setup (every fresh session)
1. `git clone --depth 1 --branch main https://github.com/Raeeeesss/rocduert-media /home/claude/rocduert-media` (call add_repo with access push first; run `find . -maxdepth 1 -name '*:*'` before the clone as the tool tells you). Read series/state.json and series/plan.md. `pip install pillow` is not needed (PIL with raqm is present); ffmpeg 6 is present.
2. Today's part = state.json `next_part`. Take its topic from plan.md.

## 1. Guards (decide the mode, silently)
- ElevenLabs: `account_get_usage`; remaining = character_limit - character_count. Voiced mode needs remaining >= (narration letters + 150). Otherwise use CAPTION-ONLY mode (narration <= ~800 letters, no speech generated). Free quota 10,000 chars per month, resets about 2026-12-22.
- Flow credits: read the balance in the Flow UI (account/credit indicator, top right). Need >= 160 (12 clips x 10 credits + retries). If less or unreadable: do not generate; write the script + storyboard, tell Mohammed credits are short and when they reset (it was 2026-12-11 23:08 on 2026-12-08), and end.
- Browser/device: the run needs the laptop on with the Claude desktop app and Chrome extension. If device tools or Chrome are unreachable, write the script + storyboard and say what could not run.

## 2. Write the part
- Narration: Malayalam, 26-28 short sentences, third-person story like Part 1 (series/part01/storyboard.json is the model: read it). Exact sentence list goes into storyboard["narration"]; the same text is what is sent to ElevenLabs (join with a space; keep ". ? , :" punctuation; quotes as plain "...").
- Build the storyboard.json for the part (copy part01, change narration, cards, shots, overlays, title). Cards: title (0.6-5.9 s), formula panel (the 3-step takeaway, ~5 s, before the teaser), teaser (next part, 5.5 s), brand end card (rest). Last narration sentence = Rocduert line, shown by the end card (last caption is skipped).
- 12 clips of 8 s. Each clip prompt = scene + the character descriptions copied word for word from the Part 1 prompts in the Flow project (open it and read them; keeps Anu/Hari consistent) + "no text, no subtitles, no logos". Vertical 9:16.

## 3. Generate the clips in Google Flow (flow.google.com, signed in as Raeeesss, PRO)
- Project "Dec 08 - 21:38" (id e28caba1-2c7d-49e0-80d9-2f985a6931ce) or a new project named with the date. Model Veo 3.1 Lite, 720p, 9:16, 8 s, 1 output per prompt.
- Settings (gear, top right of the grid): "Return silent videos" must be ON, so clips are not lost to "Audio generation failed". Failed tiles are refunded; use the tile's retry once, then replace the shot.
- If the Flow agent asks "Confirm before generating", click Approve only.
- Download each clip: open the tile FROM THE VIDEOS GRID (not from the filmstrip: it shifts and mixes images in), download icon (about x1250,y37 in a 1.0 zoom viewport) -> 720p (about x1275,y130). Wait 9 s between downloads: the toast covers the menu. Files land in C:\Users\Izzath\Downloads as UUID-named .tmp (they are valid mp4, 24 fps). Do not use 1080p upscale/4K.
- `device_stage_files` the new files (list the Downloads folder first, pick files newer than the run start), copy to workdir/raw/ as d1.mp4 ... d12.mp4 in the order of the storyboard `clips` map. Verify each with ffprobe (duration about 8 s, 24 fps).

## 4. Voice (voiced mode only)
- `creative_create_flow`, then `creative_generate_speech` with voice_id JIvJh3EXj64IfmuvX7gI, model eleven_v4, generations_count 1, text = the narration.
- Connector downloads are blocked: open the flow URL in Chrome (https://elevenlabs.io/app/flows/<id>) and click the download icon on the audio node. It is a valid mp3 with a .tmp or UUID name; copy to workdir/voice.mp3 and check with ffprobe. If an upsell modal appears, close it with X; never Upgrade.
- Never spend a second generation. If the voice is unusable, switch to caption-only mode.

## 5. Assemble (cloud workspace, ffmpeg + PIL raqm)
Workdir contains storyboard.json, raw/, voice.mp3 (voiced). Then run, in order, `python3 pipeline/N_x.py WORKDIR`:
- voiced: 1_map_audio.py (check that every sentence's measured length is close to expected; the printout shows it), 2_make_audio.py (prints voice end + total length; total must be >= 90 s: if short, add extra_pauses or raise default_extra in the storyboard and re-run)
- caption-only: 2s_silent_timeline.py (writes a silent track and estimated timings; warns if narration is too long)
- then 3_cards.py, 4_scenes.py (about 2 min), 5_captions.py, 6_final.py (about 2 min) -> WORKDIR/build/final.mp4 (1080x1920, 24 fps, crf 18, maxrate 6M, about 55 MB per 90 s).
- Captions are PIL PNGs on purpose: libass/ffmpeg `subtitles` breaks Malayalam conjuncts. Never use them.
- Thumbnail: `python3 pipeline/make_thumb.py FINAL.mp4 thumb.jpg "LINE1\nLINE2" "TAG" 3.0` (2 title lines, at most 24 characters each, no emoji). Open the JPEG and look at it. The bottom strip with the source watermark stays visible.

## 6. Check before sending (look, do not assume)
- ffprobe: 1080x1920, 24 fps, duration >= 90 s, loudness about -16 LUFS (`ffmpeg -nostats -i f -af ebur128 -f null - 2>&1 | grep -A8 Summary`).
- Extract frames at 8-10 moments (card moments, caption moments, last frame) with ffmpeg and view them: captions readable and inside the safe area, Malayalam shaped correctly, cards not cut, no black frames.
- Voiced: spot-check 3 sentence boundaries by waveform/silence, not by assuming.
- Report honest caveats (continuity glitches, clips with odd hands/laptops, voice single take, caption-only mode).

## 7. Deliver and wait for approval
- SendUserFile: the video (display attach) and the thumbnail. SendUserMessage (Malayalam): part number and title, mode (voiced / caption-only and why), length, the Instagram/Facebook caption (hook line, 2-3 short lines, "ഭാഗം N", "Part N-1 കണ്ടില്ലെങ്കിൽ profile-ൽ ഉണ്ട്", "🌐 rocduert.com", "Animated short film - visuals AI generated", at most 5 hashtags), YouTube Shorts title (+#Shorts), LinkedIn caption in English, suggested posting time, caveats, remaining ElevenLabs characters and Flow credits.
- End with: "ഇത് approve ചെയ്താൽ 'Part N approve' എന്ന് പറയൂ. അപ്പോൾ മാത്രമേ ഞാൻ schedule ചെയ്യൂ. (Flow-യുടെ watermark മാറ്റില്ല; AI label ഉണ്ടാകും.)"
- Update series/state.json (next_part + parts[N] = status "delivered_awaiting_approval", mode, title, storyboard path) and push the storyboard + state (text only) to branch main: `git -c push.negotiate=true push origin main`. Commit message ends with the two attribution lines the session gives. If the push fails, put the new state in the message so it is not lost.

## 8. Posting phase (ONLY in an interactive chat after Mohammed says approve; never in a scheduled run)
- Posting order: parts are posted in numeric order; if an earlier part is still unposted say so and ask.
- Original quality kept: if the file is > 50 MB it is already near-lossless x264 (crf 18, maxrate 6M); do not re-encode further.
- Put video + thumbnail on a temp branch `reel-<YYYYMMDD>-partNN` of the public repo, raw.githubusercontent.com URLs, verify HTTP 200 and the byte size. Never delete branches or force-push (deleting is blocked; Mohammed deletes the branch after posting).
- Metricool (blogId 8617276, Asia/Kolkata) createScheduledPost: Instagram REEL (showReelOnFeed true, isAiGenerated true, info.videoThumbnailUrl = raw thumb URL; if rejected fall back to videoCoverMilliseconds 1000) at 20:00 IST (or the best time from getBestTimeToPostByNetwork); YouTube Short only if Mohammed wants it; never Facebook/Threads by default (Free plan: 20 published posts per month per network - count them first). Never retry a whole post twice with the same arguments.
- LinkedIn via Buffer (organization 6b1522b5ce16925a772a975c, channel 6b1523cd5ead0a865d2f74ee) at 18:30 IST with the static.metricool.com video URL from Metricool's response.
- Report what was scheduled, size/bitrate of the delivered file, and per network whether the custom thumbnail was attached. Then update state.json (status "scheduled", posted true).

## Known limits (be honest about them)
- ElevenLabs free = 10,000 chars/month: about 9 voiced parts per month. Beyond that use caption-only mode, or a free voice route if Mohammed's studio-mcp is ready.
- Flow credits are limited; about 120-160 credits per part.
- Quality caveats seen in Part 1: daylight clip graded to look like night, two-shot of Hari and Anu during a phone call, a glitchy laptop clip, one-take voice slowed 5%.
