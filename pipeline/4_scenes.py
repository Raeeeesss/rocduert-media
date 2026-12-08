"""Cut every shot to its own 24 fps 1080x1920 file (graded), then concat -c copy -> build/scenes/base.mp4.
shots: [clip_key, in_point, seconds, slow_factor|"hold"]; boundaries are scaled so the film is exactly t_end and frame-rounded."""
import os
from common import *
OUT = bp("scenes"); os.makedirs(OUT, exist_ok=True)
CLIP = SB["clips"]; GR = SB["grades"]; SH = SB["shots"]
b = [0.0]
for s in SH: b.append(b[-1] + s[2])
k = SB["t_end"] / b[-1]; b = [x * k for x in b]; fr = [round(x * FPS) for x in b]
names = []
for i, (c, inpt, sec, slow) in enumerate(SH):
    nfr = fr[i + 1] - fr[i]; d = nfr / FPS; src = wp("raw", CLIP[c]); g = GR.get(c, GR["default"])
    if slow == "hold": vf = ["fps=24", "tpad=stop_mode=clone:stop_duration=%.3f" % d]; cut = ["-ss", str(inpt), "-t", "0.3"]
    else: vf = [f"setpts={slow}*PTS", "fps=24"]; cut = ["-ss", str(inpt), "-t", f"{d/slow+0.1:.3f}"]
    vf += ["scale=1080:1920:flags=lanczos"] + ([g] if g else []) + ["format=yuv420p"]
    tmp = f"{OUT}/s{i:02d}.tmp.mp4"; fin = f"{OUT}/s{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + cut + ["-i", src, "-an", "-vf", ",".join(vf), "-frames:v", str(nfr), "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", tmp], check=True)
    os.rename(tmp, fin); names.append(fin); print(i, c, f"{b[i]:.2f}-{b[i+1]:.2f}", nfr, "fr")
open(f"{OUT}/list.txt", "w").write("".join(f"file '{n}'\n" for n in names))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/base.tmp.mp4"], check=True)
os.rename(f"{OUT}/base.tmp.mp4", f"{OUT}/base.mp4"); print("base", dur(f"{OUT}/base.mp4"))
