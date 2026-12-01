"""Composite headline + source line onto the generated hero art over a gradient scrim (top field)."""
import glob
from PIL import Image, ImageDraw, ImageFont

ROOT = __file__.rsplit("/code/", 1)[0]
art = sorted(glob.glob(ROOT + "/hero_source/*.webp"))[0]
img = Image.open(art).convert("RGB")
W, H = img.size
scrim = Image.new("L", (1, H))
for y in range(H):
    scrim.putpixel((0, y), int(200 * max(0.0, 1 - y / (H * 0.52))))
scrim = scrim.resize((W, H))
black = Image.new("RGB", (W, H), (18, 18, 18))
img = Image.composite(black, img, scrim.point(lambda v: v // 3))
d = ImageDraw.Draw(img)
def font(sz, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)
sx = W / 1920.0
def S(v): return int(v * sx)
d.text((S(60), S(48)), "MACHINE READABLE  |  NASHVILLE", font=font(S(30)), fill=(232, 163, 61))
d.text((S(60), S(105)), "Nashville's FY2025 spending came in", font=font(S(66)), fill=(255, 255, 255))
d.text((S(60), S(190)), "$388.3M under budget (-11.35%)", font=font(S(66)), fill=(255, 255, 255))
d.text((S(60), S(285)), "Budgeted $3,423.0M - actual $3,034.7M, on 10,950 comparable expense lines (derived)", font=font(S(32), False), fill=(180, 220, 215))
d.text((S(60), S(338)), "Source: Metro Budget to Actual Expenses (FY2010-Present), pulled Dec 1, 2026 (34,050 lines)", font=font(S(25), False), fill=(170, 170, 170))
img.save(ROOT + "/hero.png")
open(ROOT + "/hero-headline.txt", "w").write("Nashville's FY2025 spending came in $388.3M under budget (-11.35%)\n")
print("hero saved", img.size)
