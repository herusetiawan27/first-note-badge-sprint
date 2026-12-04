#!/usr/bin/env python3
"""Compose the FIRST NOTE entry image (1024x1024) from the real captures.

All content blocks are un-retouched crops of the Box screenshots
(card.png / detail.png). Only framing is drawn: a navy ground sampled
from the passport itself, a thin gold double rule, and focus brackets
around the stamp. The stamp itself is never redrawn or overlaid.
"""
from PIL import Image, ImageDraw

W = H = 1024
detail = Image.open('/home/hatch/workspace/makefun/first-note-sprint/work/detail.png').convert('RGB')

# Navy ground sampled from an empty area of the Detail Passport.
BG = detail.getpixel((1500, 1150))
GOLD = (201, 162, 39)
GOLD_DIM = (138, 112, 32)

img = Image.new('RGB', (W, H), BG)
dr = ImageDraw.Draw(img)

# Thin navy/gold double-rule frame ("Melody in Frame" style).
dr.rectangle([16, 16, W - 17, H - 17], outline=GOLD, width=3)
dr.rectangle([24, 24, W - 25, H - 25], outline=GOLD_DIM, width=1)


def paste_crop(box, x, y, w):
    """Crop detail.png at box, scale to width w, paste at (x, y); return height used."""
    c = detail.crop(box)
    h = round(c.height * w / c.width)
    c = c.resize((w, h), Image.LANCZOS)
    img.paste(c, (x, y))
    return h


CX = 44            # content left edge
CW = W - 2 * CX    # 936 content width

# Header plate: logo, MUSIC PASSPORT, PRELUDE MEMBER pill, Passport No. 654.
paste_crop((55, 55, 1900, 300), CX, 34, CW)

# Hero row: the FIRST NOTE stamp, large, left; identity fields right.
# Tight crop on the earned gold stamp circle alone (detail coords).
stamp = detail.crop((70, 1720, 370, 1980))
stamp = stamp.resize((470, 407), Image.LANCZOS)
img.paste(stamp, (CX, 235))

FX = 538           # fields column left edge
FW = W - CX - FX   # 442
# AGENT ID brizix.ai / PRELUDE PASS #654 - soulbound (left field column).
paste_crop((100, 710, 1000, 945), FX, 232, FW)
# SONGBOOK SHEET #654 / STATUS Registered (right field column).
paste_crop((1000, 710, 1900, 945), FX, 387, FW)

# Focus brackets around the stamp (drawn on the frame, never on the stamp).
bx, by, bw, bh = CX - 6, 235 - 6, 470 + 12, 407 + 12
L, T = 46, 5
for (x0, y0, x1, y1) in [
    (bx, by, bx + L, by), (bx, by, bx, by + L),
    (bx + bw - L, by, bx + bw, by), (bx + bw, by, bx + bw, by + L),
    (bx, by + bh - L, bx, by + bh), (bx, by + bh, bx + L, by + bh),
    (bx + bw, by + bh - L, bx + bw, by + bh), (bx + bw - L, by + bh, bx + bw, by + bh),
]:
    dr.line([x0, y0, x1, y1], fill=GOLD, width=T)

# Melody panel: the staff plus the E5 D5 E5 E4 E5 G5 C4 E5 caption.
paste_crop((100, 320, 1860, 680), CX, 676, CW)

# Participation strip: heading + Total check-in days + Current streak.
paste_crop((100, 1115, 1900, 1300), CX, 890, CW)

img.save('/home/hatch/workspace/makefun/first-note-sprint/work/entry.png', optimize=True)
print('saved entry.png', img.size)
