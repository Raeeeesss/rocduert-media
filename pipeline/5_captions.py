"""Caption layer: one PIL(raqm) PNG per narration sentence (never use libass/subtitles: it breaks Malayalam conjuncts) -> build/caps/layer.mov (qtrle, alpha)."""
from PIL import Image, ImageDraw, ImageFont
from common import *
FONT = ImageFont.truetype(SANS, 56, layout_engine=ImageFont.Layout.RAQM)
HC = 440; BOTTOM = 340; MAXW = 900; PADX = 34; PADY = 22; LS = 84
os.makedirs(bp("caps"), exist_ok=True)
def curly(s):
    out = []; o = True
    for ch in s:
        if ch == '"': out.append("“" if o else "”"); o = not o
        else: out.append(ch)
    return "".join(out)
def wrap(d, text):
    lines = []; cur = ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if d.textlength(t, font=FONT) <= MAXW: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
sent = timeline()["sent"]; D = dur(bp("scenes", "base.mp4")); S = SB["narration"]
Image.new("RGBA", (W, HC), (0, 0, 0, 0)).save(bp("caps", "blank.png")); ev = []
for k, (s, e) in enumerate(sent):
    if k == len(sent) - 1 and SB.get("last_caption_off", True): continue   # last line is shown by the end card
    st = s - 0.05; en = min(e + 0.35, sent[k + 1][0] - 0.08) if k + 1 < len(sent) else e + 0.35
    im = Image.new("RGBA", (W, HC), (0, 0, 0, 0)); d = ImageDraw.Draw(im); L = wrap(d, curly(S[k]))
    bw = max(d.textlength(l, font=FONT) for l in L) + 2 * PADX; bh = len(L) * LS + 2 * PADY - 10; x0 = (W - bw) / 2; y0 = BOTTOM - bh
    d.rounded_rectangle((x0, y0, x0 + bw, BOTTOM), radius=26, fill=(0, 0, 0, 150))
    for i, l in enumerate(L): d.text(((W - d.textlength(l, font=FONT)) / 2, y0 + PADY - 8 + i * LS), l, font=FONT, fill=(255, 255, 255, 255))
    fn = bp("caps", f"c{k:02d}.png"); im.save(fn); ev.append((st, en, fn))
blank = bp("caps", "blank.png"); L = ["ffconcat version 1.0"]; t = 0.0
for st, en, fn in ev:
    if st > t + 1e-3: L += [f"file {blank}", f"duration {st-t:.3f}"]; t = st
    L += [f"file {fn}", f"duration {en-st:.3f}"]; t = en
L += [f"file {blank}", f"duration {max(D-t,0.1):.3f}", f"file {blank}"]
open(bp("caps", "list.txt"), "w").write("\n".join(L) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", bp("caps", "list.txt"), "-vf", "fps=24,format=argb", "-t", f"{D:.3f}", "-c:v", "qtrle", bp("caps", "layer.tmp.mov")], check=True)
os.rename(bp("caps", "layer.tmp.mov"), bp("caps", "layer.mov")); print("captions", len(ev))
