"""Final pass: card overlays + caption layer + voice (delayed v0) + low rain bed; one libx264 encode. Output: build/final.mp4"""
from common import *
tl = timeline(); V0 = tl["V0"]; BASE = bp("scenes", "base.mp4"); D = dur(BASE)
OV = SB["overlays"]            # [png, start, end, fade, "keep"?]  ("keep" = no fade-out, opaque end card)
inputs = ["-i", BASE]; fc = []; last = "[0:v]"
for i, o in enumerate(OV):
    png, s, e, f = o[:4]; keep = len(o) > 4 and o[4] == "keep"; e = D if e is None else e
    inputs += ["-loop", "1", "-framerate", "24", "-t", f"{e-s:.3f}", "-i", bp(png)]; n = i + 1
    fo = "" if keep else f",fade=t=out:st={e-s-f:.3f}:d={f}:alpha=1"
    fc.append(f"[{n}:v]format=rgba,fade=t=in:st=0:d={f}:alpha=1{fo},setpts=PTS+{s}/TB[o{n}]")
    fc.append(f"{last}[o{n}]overlay=0:0:eof_action=pass[v{n}]"); last = f"[v{n}]"
inputs += ["-i", bp("caps", "layer.mov")]; cn = len(OV) + 1
fc.append(f"[{cn}:v]format=rgba[cap]"); fc.append(f"{last}[cap]overlay=0:1120:eof_action=pass,format=yuv420p[vout]")
inputs += ["-i", bp("voice_final.wav")]; ai = len(OV) + 2
bed = SB.get("bed_volume", 0.28)
fc.append(f"[{ai}:a]adelay={int(V0*1000)}:all=1,apad=whole_dur={D:.3f}[va]")
fc.append(f"anoisesrc=color=pink:amplitude=0.5:r=44100:duration={D:.3f},highpass=f=450,lowpass=f=6500,volume={bed},afade=t=in:d=2.5,afade=t=out:st={D-4:.3f}:d=4[bed]")
fc.append("[va][bed]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,aformat=channel_layouts=stereo[aout]")
tmp = bp("final.tmp.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{D:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-r", "24", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp], check=True)
os.rename(tmp, bp("final.mp4")); print("final", dur(bp("final.mp4")), os.path.getsize(bp("final.mp4")))
