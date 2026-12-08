"""CAPTION-ONLY MODE (no ElevenLabs characters needed): estimate on-screen time of every narration sentence from its length,
write build/timeline.json in the same format as 2_make_audio.py and a silent build/voice_final.wav (the rain bed still plays).
Use only when the ElevenLabs free quota cannot cover the narration. Steps 3-6 then run unchanged."""
import json, subprocess, unicodedata
from common import *
S = SB["narration"]; V0 = SB.get("v0", 6.0)
n = lambda s: sum(1 for ch in s if unicodedata.category(ch)[0] in "LM")
base = [max(2.0, 0.075 * n(s) + 1.0) for s in S]
GAP = 0.3
avail = SB["t_end"] - V0 - SB.get("tail", 5.2) - GAP * (len(S) - 1)
k = min(1.25, max(0.8, avail / sum(base)))            # stretch/shrink to fill the film, within sane reading speeds
if k < 0.95: print(f"WARNING: narration too long for caption-only reading speed (scale {k:.2f}); cut it to <= ~800 letters")
t = V0; tl = []
for b in base:
    d = b * k; tl.append((t, t + d)); t += d + GAP
vd = tl[-1][1] - V0
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{vd:.3f}", bp("voice_final.wav")], check=True)
json.dump({"V0": V0, "voice_dur": vd, "sent": tl, "tempo": 1.0, "mode": "caption-only"}, open(bp("timeline.json"), "w"))
print(f"caption-only: scale {k:.2f}, last sentence ends {tl[-1][1]:.1f}s of {SB['t_end']}s")
for i, (a, b) in enumerate(tl): print(f"S{i+1:02d} {a:6.2f}-{b:6.2f}")
