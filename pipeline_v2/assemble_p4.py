import subprocess, os, json
W, H, FPS = 1080, 1920, 24
R = "/home/claude/p4/raw"; I = "/home/claude/p4/ins"; S = "/home/claude/p4/seg"; os.makedirs(S, exist_ok=True)

# graded looks
G_DAWN  = "eq=brightness=-0.01:contrast=1.03:saturation=0.84,colorbalance=bs=0.06:bm=0.04,vignette=PI/6"
G_SOFTNIGHT = "eq=brightness=-0.02:contrast=1.04:saturation=0.82:gamma=1.06,colorbalance=rs=-0.03:bs=0.08:bm=0.04,vignette=PI/6"
G_DUSK  = "eq=brightness=-0.06:contrast=1.05:saturation=0.82:gamma=0.95,colorbalance=bs=0.10:bm=0.06:rh=-0.02,vignette=PI/5"
G_NIGHT = "eq=brightness=-0.08:contrast=1.07:saturation=0.76:gamma=0.93,colorbalance=rs=-0.04:bs=0.12:bm=0.07,vignette=PI/4.5"
G_WARM  = "eq=brightness=0.015:gamma=1.12:contrast=1.03:saturation=0.90,vignette=PI/6.5"
G_DAY   = "eq=contrast=1.03:saturation=0.92,vignette=PI/6"
GRAIN   = "noise=alls=5:allf=t"

# (name, source, in, out, grade, audio_target_LUFS or None for silent, kind)
EDL = [  # Part 4; in/out from silencedetect + studio transcription (13 Dec).
 ("01",  "p03_sh14b",1.1, 3.0, G_DAY,   -17, "clip"),   # recap: "Launch നാളെ തന്നെ"
 ("02",  "p04_sh02", 1.3, 5.8, G_SOFTNIGHT, -17, "clip"),
 ("03",  "build",    0.0, 5.0, "",      None, "ins"),
 ("04",  "review",   0.0, 3.5, "",      None, "ins"),
 ("05",  "p04_sh05", 2.0, 6.5, G_DAY,   -27, "clip"),
 ("06",  "p04_sh06", 0.6, 7.3, G_DAY,   -17, "clip"),
 ("07",  "apporder", 0.0, 3.0, "",      None, "ins"),
 ("08",  "p04_sh08", 0.0, 6.0, G_DAY,   -17, "clip"),
 ("09",  "p04_sh09", 1.9, 4.2, G_DAY,   -29, "clip"),
 ("10",  "about",    0.0, 4.2, "",      None, "ins"),
 ("11",  "p04_sh11", 2.0, 8.0, G_DAY,   -32, "clip"),
 ("12",  "p04_sh12", 1.2, 7.8, G_WARM,  -27, "clip"),
 ("13",  "p04_sh13", 4.2, 7.6, G_WARM,  -30, "clip"),
 ("14",  "p04_sh14", 2.3, 5.9, G_WARM,  -17, "clip"),
 ("15",  "p04_sh15", 1.2, 7.1, G_WARM,  -17, "clip"),
 ("16",  "p04_sh16", 2.6, 8.0, G_WARM,  -17, "clip"),
 ("17",  "end4",     0.0, 4.0, "",      None, "ins"),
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
    subprocess.run(cmd, check=True); os.rename(tmp, fin)
    if name == "05":  # "a few days later" card
        subprocess.run(["ffmpeg","-v","error","-y","-i",fin,"-loop","1","-t","3","-i",f"{I}/card.png","-filter_complex",
          "[1:v]format=rgba,fade=t=in:st=0.1:d=0.4:alpha=1,fade=t=out:st=2.4:d=0.4:alpha=1[c];[0:v][c]overlay=0:0:eof_action=pass,format=yuv420p[v]",
          "-map","[v]","-map","0:a","-c:v","libx264","-preset","medium","-crf","17","-r",str(FPS),"-c:a","copy",tmp],check=True); os.rename(tmp, fin)
    names.append(fin)
    timeline.append((name, round(t, 3), round(t + d, 3))); t += d
    print(name, f"{timeline[-1][1]:.2f}-{timeline[-1][2]:.2f}")

open(f"{S}/list.txt", "w").write("".join(f"file '{n}'\n" for n in names))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/list.txt", "-c", "copy", f"{S}/base.mp4"], check=True)
json.dump(timeline, open(f"{S}/timeline.json", "w"))
print("total", t)

# ---- sound bed (rain / drizzle / room tone + soft music) and two-pass loudnorm ----
import numpy as np, wave
SR=48000
T={n:(a,b) for n,a,b in timeline}; N=int(t*SR)+SR
rng=np.random.default_rng(7)
def noise(lo,hi):
    x=rng.standard_normal(N); f=np.fft.rfftfreq(N,1/SR); X=np.fft.rfft(x)
    X*= (f/(f+lo))**2 / (1+(f/hi)**2) / np.sqrt(1+f/400)
    y=np.fft.irfft(X,N); return y/np.sqrt(np.mean(y**2))
def env(spans,fade=0.6):
    e=np.zeros(N)
    for a,b,g in spans:
        i,j=int(a*SR),int(b*SR); k=int(fade*SR); seg=np.ones(j-i)*g
        k=min(k,(j-i)//2); seg[:k]*=np.linspace(0,1,k); seg[-k:]*=np.linspace(1,0,k)
        e[i:j]=np.maximum(e[i:j],seg)
    return e
def db(x): return 10**(x/20)
bed = noise(300,6000)*env([(T["02"][0],T["02"][1],db(-40)),(T["05"][0],T["09"][1],db(-43)),(T["09"][1],T["11"][1],db(-46))])
bed+= noise(60,900)*env([(T["12"][0],T["16"][1],db(-52))])
mus=np.zeros(N)
def note(at,f,dur=3.2,g=1.0):
    i=int(at*SR); n=min(int(dur*SR),N-i)
    if n<=0: return
    u=np.arange(n)/SR
    w=sum(a*np.sin(2*np.pi*f*h*u)*np.exp(-u*d) for h,a,d in ((1,1.0,1.1),(2,0.32,1.9),(3,0.12,2.8)))
    w*=np.minimum(1,u/0.015)*np.minimum(1,(dur-u)/0.4); mus[i:i+n]+=g*w
CH=[[220.0,261.63,329.63,440.0],[174.61,220.0,261.63,349.23],[261.63,329.63,392.0,523.25],[196.0,246.94,293.66,392.0]]
def phrase(a,b,step=0.82):
    x=a; k=0
    while x<b-0.8:
        c=CH[(k//4)%4]; note(x,c[k%4])
        if k%4==0: note(x,c[0]/2,4.0,0.7)
        x+=step; k+=1
phrase(T["02"][0]+0.3,T["04"][1])          # build, submit, approval
phrase(T["12"][0]+0.3,T["15"][1])          # the book goes back
phrase(T["16"][0]+3.0,t-0.6)               # after the father's line, into the wordmark
mus*=db(-30)
mus*=1-0.5*env([(T["02"][0],T["02"][1],1),(T["14"][0],T["15"][1],1)],0.3)  # duck under dialogue
k=int(2.0*SR); e=int(t*SR); mus[e-k:e]*=np.linspace(1,0,k)
mix=(bed+mus)[:int(t*SR)]
st=np.stack([mix,mix],1); pcm=(np.clip(st,-1,1)*32767).astype("<i2")
with wave.open(f"{S}/bed.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
MIX="[0:a][1:a]amix=inputs=2:duration=first:normalize=0"
r=subprocess.run(["ffmpeg","-nostats","-i",f"{S}/base.mp4","-i",f"{S}/bed.wav","-filter_complex",MIX+",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{S}/base.mp4","-i",f"{S}/bed.wav","-filter_complex",MIX+","+ln+",aresample=48000[a]","-map","0:v","-map","[a]",
  "-c:v","libx264","-preset","medium","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","/home/claude/p4/pre.mp4"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","/home/claude/p4/pre.mp4","-c:v","copy","-af","volume=1.7dB,alimiter=limit=0.80:level=false:attack=3:release=60,aresample=48000","-c:a","aac","-b:a","192k","-movflags","+faststart","/home/claude/p4/Mac Illathe - Chayakkadayile iPhone.mp4"],check=True)
print("DONE")
