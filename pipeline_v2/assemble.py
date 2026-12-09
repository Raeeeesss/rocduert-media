import subprocess, os, json
W, H, FPS = 1080, 1920, 24
R = "/home/claude/p1v2/raw"; I = "/home/claude/p1v2/ins"; S = "/home/claude/p1v2/seg"; os.makedirs(S, exist_ok=True)

# graded looks
G_DUSK  = "eq=brightness=-0.06:contrast=1.05:saturation=0.82:gamma=0.95,colorbalance=bs=0.10:bm=0.06:rh=-0.02,vignette=PI/5"
G_NIGHT = "eq=brightness=-0.08:contrast=1.07:saturation=0.76:gamma=0.93,colorbalance=rs=-0.04:bs=0.12:bm=0.07,vignette=PI/4.5"
G_WARM  = "eq=brightness=-0.02:contrast=1.04:saturation=0.90,vignette=PI/5"
G_DAY   = "eq=contrast=1.03:saturation=0.92,vignette=PI/6"
GRAIN   = "noise=alls=5:allf=t"

# (name, source, in, out, grade, audio_target_LUFS or None for silent, kind)
EDL = [
 ("01", "p1_sh01", 0.5, 4.5, G_NIGHT, -28, "clip"),
 ("02", "p1_sh02", 1.5, 7.0, G_DUSK,  -26, "clip"),
 ("03", "p1_sh03", 0.7, 5.0, G_DAY,   -17, "clip"),
 ("04", "p1_sh04", 1.1, 6.0, G_DAY,   -17, "clip"),
 ("05", "p1_sh05", 0.5, 6.0, G_DUSK,  -28, "clip"),
 ("06", "p1_sh06", 3.0, 7.6, G_DUSK,  -19, "clip"),
 ("07", "notes",   0.0, 4.0, "",      None, "ins"),
 ("08", "p1_sh08", 0.5, 5.0, G_WARM,  -30, "clip"),
 ("09", "p1_sh09", 1.4, 6.6, G_WARM,  -17, "clip"),
 ("10", "p1_sh10", 1.8, 5.8, G_WARM,  -17, "clip"),
 ("11", "p1_sh11", 0.9, 7.4, G_WARM,  -17, "clip"),
 ("12", "p1_sh12", 1.4, 5.4, G_WARM,  -17, "clip"),
 ("13", "p1_sh13", 0.4, 4.4, G_WARM,  -17, "clip"),
 ("14", "p1_sh14", 0.5, 7.8, G_WARM,  -27, "clip"),
 ("15", "p1_sh15", 0.4, 7.0, G_WARM,  -17, "clip"),
 ("16", "p1_sh16", 0.5, 7.8, G_WARM,  -30, "clip"),
 ("17", "p1_sh17", 0.5, 5.5, G_NIGHT, -26, "clip"),
 ("18", "chat",    0.0, 4.0, "",      None, "ins"),
 ("19", "feed",    0.0, 4.0, "",      None, "ins"),
 ("19b","chatdel", 0.0, 3.0, "",      None, "ins"),
 ("20", "p1_sh20", 0.5, 7.4, G_NIGHT, -19, "clip"),
 ("21", "end",     0.0, 4.5, "",      None, "ins"),
]

def loud(path, a, b):
    out = subprocess.run(["ffmpeg", "-nostats", "-ss", str(a), "-t", str(b - a), "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    for ln in out.splitlines()[::-1]:
        if ln.strip().startswith("I:"):
            try: return float(ln.split()[1])
            except: pass
    return -30.0

timeline = []; t = 0.0; names = []
ONLY=set(os.environ.get("ONLY","").split(",")) - {""}
for name, src, a, b, grade, target, kind in EDL:
    d = b - a; nfr = round(d * FPS); d = nfr / FPS
    tmp = f"{S}/s{name}.tmp.mp4"; fin = f"{S}/s{name}.mp4"
    if ONLY and name not in ONLY and os.path.exists(fin):
        nfr=round(d*FPS); d=nfr/FPS; names.append(fin); timeline.append((name, round(t,3), round(t+d,3))); t+=d; continue
    if kind == "clip":
        p = f"{R}/{src}.mp4"
        L = loud(p, a, b); gain = max(-20, min(20, target - L)) if L > -60 else 0
        vf = f"scale={W}:{H}:flags=lanczos,fps={FPS},{grade},{GRAIN},format=yuv420p"
        af = f"volume={gain:.2f}dB,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d-0.08:.3f}:d=0.08"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", f"{d+0.2:.3f}", "-i", p,
               "-vf", vf, "-af", af, "-frames:v", str(nfr), "-t", f"{d:.3f}",
               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", tmp]
    else:
        vf = f"scale={W}:{H},fps={FPS},noise=alls=3:allf=t,vignette=PI/7,format=yuv420p"
        cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{I}/fr_{src}/f%04d.jpg",
               "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", vf, "-frames:v", str(nfr), "-t", f"{d:.3f}",
               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", tmp]
    subprocess.run(cmd, check=True); os.rename(tmp, fin); names.append(fin)
    timeline.append((name, round(t, 3), round(t + d, 3))); t += d
    print(name, f"{timeline[-1][1]:.2f}-{timeline[-1][2]:.2f}")

open(f"{S}/list.txt", "w").write("".join(f"file '{n}'\n" for n in names))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/list.txt", "-c", "copy", f"{S}/base.mp4"], check=True)
json.dump(timeline, open(f"{S}/timeline.json", "w"))
print("total", t)
