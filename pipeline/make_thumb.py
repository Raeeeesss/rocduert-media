#!/usr/bin/env python3
"""Rocduert reel thumbnail maker (1080x1920 JPEG).

usage: make_thumb.py VIDEO OUT.jpg "TITLE LINE 1\nTITLE LINE 2" "TAG TEXT" [FRAME_SECONDS]
"""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SANS_B = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"   # has Malayalam, shaped by raqm
LAT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY = (8, 20, 42)
YELLOW = (255, 200, 40)
TEAL = (46, 230, 200)
WHITE = (255, 255, 255)
RAQM = ImageFont.Layout.RAQM


def font(path, size):
    return ImageFont.truetype(path, size, layout_engine=RAQM)


def fit(draw, text, path, max_w, start, minimum=56):
    size = start
    while size > minimum:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return font(path, minimum)


def main():
    video, out, title, tag = sys.argv[1:5]
    t = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    lines = title.replace("\\n", "\n").split("\n")[:2]

    tmp = tempfile.mkdtemp()
    fr = os.path.join(tmp, "f.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video,
                    "-frames:v", "1", fr], check=True)
    base = Image.open(fr).convert("RGB")
    # fill 1080x1920 (crop to 9:16 if needed)
    sc = max(W / base.width, H / base.height)
    base = base.resize((round(base.width * sc), round(base.height * sc)), Image.LANCZOS)
    x0, y0 = (base.width - W) // 2, (base.height - H) // 2
    base = base.crop((x0, y0, x0 + W, y0 + H))

    # gradient panel from the bottom (opaque by y=1090) so burned-in captions are hidden
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    top_fade, solid = 900, 985   # fully opaque from y=985: hides burned-in captions/name labels
    bottom_keep, bottom_fade = 1800, 1740   # leave the bottom strip of the frame untouched (source watermark stays visible)
    for y in range(top_fade, bottom_keep):
        a = min(1.0, (y - top_fade) / (solid - top_fade))
        if y > bottom_fade:
            a = min(a, (bottom_keep - y) / (bottom_keep - bottom_fade))
        od.line([(0, y), (W, y)], fill=NAVY + (int(255 * a),))
    img = Image.alpha_composite(base.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)

    margin = 70
    max_w = W - 2 * margin

    # optional tag pill (pass "" to skip, e.g. when the video already shows one)
    y = 1090
    if tag.strip():
        ft = font(LAT_B, 40)
        tw = d.textlength(tag, font=ft)
        px, py = margin, 1060
        d.rounded_rectangle([px, py, px + tw + 56, py + 74], radius=37, fill=YELLOW)
        d.text((px + 28, py + 17), tag, font=ft, fill=(20, 20, 20))
        y = 1170

    # title (auto-fit each line, line 1 white, line 2 yellow)
    for i, ln in enumerate(lines):
        f = fit(d, ln, SANS_B, max_w, 118)
        d.text((margin, y), ln, font=f, fill=WHITE if i == 0 else YELLOW,
               stroke_width=2, stroke_fill=(0, 0, 0))
        y += int(f.size * 1.5)

    # brand block (kept inside the 3:4 grid-safe area, above y=1680)
    d.text((margin, 1500), "Rocduert", font=font(LAT_B, 64), fill=WHITE)
    d.text((margin, 1580), "rocduert.com", font=font(LAT_B, 40), fill=TEAL)

    img.save(out, "JPEG", quality=90, optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
