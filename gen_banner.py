"""Generate banner.png for the GitHub profile README (works offline, no external service)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 300

# --- vertical gradient: deep navy -> teal ---
top = (11, 18, 32)      # #0B1220
mid = (13, 71, 96)      # #0D4760
bot = (14, 116, 144)    # #0E7490
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    t = y / (H - 1)
    if t < 0.5:
        u = t / 0.5
        c = tuple(round(top[i] + (mid[i] - top[i]) * u) for i in range(3))
    else:
        u = (t - 0.5) / 0.5
        c = tuple(round(mid[i] + (bot[i] - mid[i]) * u) for i in range(3))
    for x in range(W):
        px[x, y] = c

# --- ECG heartbeat line across the bottom ---
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(overlay)
y0 = 252
seg = [40, 60, 30, 70, 100, 40, 60, 60, 40, 60, 40, 60, 40]  # x-lengths of one beat
deltas = [0, 8, -14, 16, -52, 26, -18, 8, -8, 0, 0, 0, 0]     # y-deltas per segment
x, y = 30, y0
width = 4
color = (103, 232, 249, 90)  # cyan, semi-transparent
while x < W - 30:
    for length, dy in zip(seg, deltas):
        if x >= W - 30:
            break
        d.line([(x, y), (x + length, y + dy)], fill=color, width=width)
        x += length
        y += dy
img = Image.alpha_composite(img.convert("RGBA"), overlay)

# --- text ---
draw = ImageDraw.Draw(img)
font_dir = "C:/Windows/Fonts"
bold_candidates = ["segoeuib.ttf", "arialbd.ttf", "arial.ttf"]
reg_candidates = ["segoeuisl.ttf", "segoeui.ttf", "arial.ttf"]

def load_font(cands, size):
    for name in cands:
        p = os.path.join(font_dir, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

name_font = load_font(bold_candidates, 92)
sub_font = load_font(reg_candidates, 30)

def center_text(text, font, y, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    draw.text(((W - w) / 2, y), text, font=font, fill=fill)

center_text("Xianhua Zeng", name_font, 72, (248, 250, 252, 255))
center_text("Clinical Statistical Programmer   \u00b7   SAS   \u00b7   Python   \u00b7   R",
            sub_font, 182, (165, 243, 252, 255))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "banner.png")
img.convert("RGB").save(out, "PNG")
print("saved", out)
