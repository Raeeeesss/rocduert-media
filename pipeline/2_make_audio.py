"""Rebuild the voice with longer pauses + slight slow-down; write sentence times (video timeline) to build/timeline.json."""
import json, subprocess
from common import *
m = json.load(open(bp("map.json"))); segs = m["segs"]; gaps = m["gaps"]
TEMPO = SB.get("tempo", 0.95); V0 = SB.get("v0", 6.0); PAD = 0.06
EXTRA = {int(k): v for k, v in SB.get("extra_pauses", {}).items()}; DEF = SB.get("default_extra", 0.3)
fc = []; labels = []; T = 0.0; times = []
for k, (a, b) in enumerate(segs):
    a2 = max(0, a - PAD) if k > 0 else 0.0
    b2 = b + PAD if k < len(segs) - 1 else b
    d = b2 - a2
    fc.append(f"[0:a]atrim={a2:.3f}:{b2:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(d-0.03,0):.3f}:d=0.03[s{k}]")
    labels.append(f"[s{k}]"); times.append((T, T + d)); T += d
    if k < len(segs) - 1:
        g = gaps[k][1] - gaps[k][0]
        sil = max(0.05, g - 2 * PAD) + EXTRA.get(k + 1, DEF)
        fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{sil:.3f}[z{k}]"); labels.append(f"[z{k}]"); T += sil
fc.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample=44100,atempo={TEMPO},highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wp("voice.mp3"), "-filter_complex", ";".join(fc), "-map", "[v]", "-ar", "44100", "-ac", "1", bp("voice_final.wav")], check=True)
vd = dur(bp("voice_final.wav"))
tl = [(V0 + s / TEMPO, V0 + e / TEMPO) for s, e in times]
json.dump({"V0": V0, "voice_dur": vd, "sent": tl, "tempo": TEMPO}, open(bp("timeline.json"), "w"))
tail = SB.get("tail", 5.2)
print(f"voice ends at {V0+vd:.2f}s; video length with tail {tail}s = {V0+vd+tail:.2f}s (must be >= 90)")
for k, (s, e) in enumerate(tl): print(f"S{k+1:02d} {s:6.2f}-{e:6.2f}  {SB['narration'][k][:34]}")
