"""Render overlay cards from storyboard['cards'] (PIL + raqm so Malayalam conjuncts are shaped correctly).
card types: text (transparent, dark band behind), panel (rounded navy panel with numbered rows), end (opaque brand end card)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from common import *
RAQM = ImageFont.Layout.RAQM
def F(sz, lat=False): return ImageFont.truetype(LAT if lat else SANS, sz, layout_engine=RAQM)
COL = {"white": WHITE, "yellow": YELLOW, "teal": TEAL, "soft": (190, 215, 235), "navy": NAVY}
def ctext(d, y, text, font, fill, shadow=True):
    w = d.textlength(text, font=font); x = (W - w) / 2
    if shadow: d.text((x + 3, y + 4), text, font=font, fill=(0, 0, 0, 170))
    d.text((x, y), text, font=font, fill=fill)
def line(d, l, shadow=True):
    ctext(d, l["y"], l["text"], F(l.get("size", 60), l.get("lat", False)), COL[l.get("color", "white")], shadow)
for name, c in SB["cards"].items():
    t = c["type"]
    if t == "text":
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, c["band"][0], W, c["band"][1]), fill=(0, 0, 0, 125))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(60)))
        d = ImageDraw.Draw(im)
        for l in c["lines"]: line(d, l)
    elif t == "panel":
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle(tuple(c["box"]), radius=44, fill=NAVY + (225,), outline=TEAL + (255,), width=4)
        ctext(d, c["heading_y"], c["heading"], F(56), TEAL, shadow=False)
        y = c["rows_y"]
        for n, a, b in c["rows"]:
            d.ellipse((120, y + 6, 220, y + 106), fill=YELLOW)
            nf = F(70, True); nw = d.textlength(n, font=nf); d.text((170 - nw / 2, y + 14), n, font=nf, fill=NAVY)
            d.text((260, y - 6), a, font=F(70), fill=WHITE); d.text((262, y + 82), b, font=F(44), fill=COL["soft"]); y += 190
    elif t == "end":
        im = Image.new("RGB", (W, H), NAVY); px = ImageDraw.Draw(im)
        for y in range(H):
            a = y / H; px.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] * (1 - a) + (12, 48, 70)[i] * a) for i in range(3)))
        d = ImageDraw.Draw(im)
        d.rectangle((W / 2 - 110, 850, W / 2 + 110, 856), fill=TEAL)
        for l in c["lines"]: line(d, l, shadow=False)
    im.save(bp(name + ".png")); print("card", name)
