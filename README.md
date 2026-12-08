# rocduert-media

Public media host and video pipeline for Rocduert's Malayalam story series.

- `pipeline/` - storyboard-driven assembly scripts (ffmpeg + PIL): `python3 pipeline/N_name.py WORKDIR`
- `series/` - `RUNBOOK.md` (exact daily procedure), `plan.md` (topics for parts 1-20), `state.json` (next part), `partNN/storyboard.json`
- Videos and thumbnails are only added on temporary `reel-<date>-<topic>` branches after approval and are deleted afterwards.
