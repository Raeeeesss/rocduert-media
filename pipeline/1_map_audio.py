"""Find which silences in the voice file are sentence boundaries (monotone DP on expected sentence durations)."""
import subprocess, re, json, unicodedata
import numpy as np
from common import *
S = SB["narration"]
V = wp("voice.mp3")
out = subprocess.run(["ffmpeg", "-i", V, "-af", "silencedetect=noise=-35dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
gaps = list(zip(st, en)); G = len(gaps); D = dur(V)
n = lambda s: sum(1 for ch in s if unicodedata.category(ch)[0] in "LM")
w = np.array([n(s) for s in S], float); K = len(S) - 1
pp = np.array([sum(s.count(c) for c in ",:?") + (1 if s.count(".") > 1 else 0) for s in S], float)
def seg_bounds(sel):
    segs = []; prev = 0.0
    for g in sel:
        s, e = gaps[g]; segs.append((prev, s)); prev = e
    segs.append((prev, D)); return segs
a, b, c = 0.075, 0.1, 0.35
INF = 1e18
for it in range(6):
    exp = a * w + b + c * pp
    dp = np.full((K + 1, G), INF); bk = np.zeros((K + 1, G), int)
    for g in range(G): dp[0][g] = ((gaps[g][0] - exp[0]) / exp[0]) ** 2
    for k in range(1, K + 1):
        for g in range(G):
            best = INF; bi = 0
            for gp in range(g):
                if dp[k - 1][gp] >= INF: continue
                d = gaps[g][0] - gaps[gp][1]
                if d < 0.2: continue
                cst = dp[k - 1][gp] + ((d - exp[k]) / exp[k]) ** 2
                if cst < best: best = cst; bi = gp
            dp[k][g] = best; bk[k][g] = bi
    best = INF; bg = 0
    for g in range(G):
        if dp[K - 1][g] >= INF: continue
        cst = dp[K - 1][g] + ((D - gaps[g][1] - exp[K]) / exp[K]) ** 2
        if cst < best: best = cst; bg = g
    sel = [bg]
    for k in range(K - 1, 0, -1): sel.append(bk[k][sel[-1]])
    sel = sel[::-1]; segs = seg_bounds(sel)
    d = np.array([y - x for x, y in segs])
    sol, *_ = np.linalg.lstsq(np.vstack([w, np.ones_like(w), pp]).T, d, rcond=None); a, b, c = sol
print(f"fit a={a:.4f} b={b:.2f} c={c:.2f} cost={best:.2f}")
for k, (x, y) in enumerate(segs):
    print(f"S{k+1:02d} {x:6.2f}-{y:6.2f} ({y-x:4.1f}s exp {a*w[k]+b+c*pp[k]:4.1f}) {S[k][:34]}")
json.dump({"segs": segs, "gaps": [gaps[i] for i in sel], "dur": D}, open(bp("map.json"), "w"))
