#!/usr/bin/env python3
"""World's worst alarm clock vs an orange cat.

No text anywhere: the joke is pure escalation.
The clock has rung, jumped, sprouted arms, blown
a trumpet and tipped a bucket of water, and the
cat -- one eye cracked open -- has moved exactly
one ear. Everything the clock tried is drawn
around it like evidence at a trial it is losing.
Flat shapes, thick outlines, thumbnail-readable.
"""

import os

# Revision pass: wording tightened, output unchanged.
from PIL import Image, ImageDraw

W = H = 1024


def ellipse(d, box, fill, outline="#20242e", width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw():
    img = Image.new("RGB", (W, H), "#1d2b53")
    d = ImageDraw.Draw(img)
    # dawn window glow behind the bed
    d.rectangle([0, 0, W, 620], fill="#2a3a6e")
    d.ellipse([640, 60, 980, 400], fill="#f7d774")
    d.ellipse([680, 100, 940, 360], fill="#ffe9a3")
    for x, y in [(90, 90), (200, 160), (120, 300), (330, 80), (470, 140)]:
        d.polygon([(x, y - 16), (x + 5, y - 5), (x + 16, y), (x + 5, y + 5),
                   (x, y + 16), (x - 5, y + 5), (x - 16, y), (x - 5, y - 5)],
                  fill="#ffffff")
    # bed
    d.rectangle([0, 640, W, H], fill="#7a4a6e")
    d.rectangle([0, 640, W, 700], fill="#96618a")
    ellipse(d, [60, 600, 620, 780], "#f2e7d5")          # pillow
    # the cat: a loaf of total indifference
    ellipse(d, [180, 620, 760, 920], "#f59b3c")          # body
    for x in range(300, 700, 90):                        # stripes
        d.arc([x, 640, x + 70, 800], 300, 60, fill="#d97706", width=16)
    ellipse(d, [560, 560, 860, 860], "#f7a94b")          # head
    d.polygon([(600, 600), (640, 470), (700, 580)], fill="#f59b3c", outline="#20242e")
    d.polygon([(760, 580), (830, 470), (850, 620)], fill="#f59b3c", outline="#20242e")
    d.polygon([(622, 585), (643, 512), (678, 575)], fill="#f7b1a1")
    d.polygon([(782, 575), (824, 512), (838, 600)], fill="#f7b1a1")
    d.arc([620, 680, 700, 730], 20, 160, fill="#20242e", width=9)   # closed eye
    d.line([(740, 705), (800, 705)], fill="#20242e", width=9)       # one eye cracked
    d.polygon([(700, 740), (730, 740), (715, 762)], fill="#e56b7a") # nose
    d.arc([680, 745, 715, 785], 0, 120, fill="#20242e", width=6)
    d.arc([715, 745, 750, 785], 60, 180, fill="#20242e", width=6)
    for dy in (-18, 0, 18):                              # whiskers
        d.line([(640, 745 + dy), (540, 735 + dy * 2)], fill="#ffffff", width=5)
        d.line([(790, 745 + dy), (890, 735 + dy * 2)], fill="#ffffff", width=5)
    ellipse(d, [250, 850, 430, 940], "#f7a94b")          # paw over ear side
    d.arc([760, 820, 980, 1000], 200, 340, fill="#d97706", width=34)  # tail curl
    # Zzz drifting up, unhurried
    for i, (x, y, s) in enumerate([(880, 470, 26), (920, 400, 36), (965, 315, 48)]):
        d.line([(x, y), (x + s, y), (x, y + s), (x + s, y + s)],
               fill="#cfe4ff", width=9)
    # the clock: small, furious, out of ideas
    cx, cy = 300, 430
    d.line([(cx - 90, cy + 130), (cx - 150, cy + 220)], fill="#20242e", width=16)
    d.line([(cx + 90, cy + 130), (cx + 160, cy + 210)], fill="#20242e", width=16)
    ellipse(d, [cx - 170, cy - 210, cx - 40, cy - 110], "#ffd166")   # bells
    ellipse(d, [cx + 40, cy - 210, cx + 170, cy - 110], "#ffd166")
    d.line([(cx - 60, cy - 120), (cx - 105, cy - 165)], fill="#20242e", width=14)
    d.line([(cx + 60, cy - 120), (cx + 105, cy - 165)], fill="#20242e", width=14)
    ellipse(d, [cx - 150, cy - 150, cx + 150, cy + 150], "#e63946")
    ellipse(d, [cx - 118, cy - 118, cx + 118, cy + 118], "#fff8e7")
    for ang in range(0, 360, 30):                        # hour ticks
        import math
        x1 = cx + 96 * math.cos(math.radians(ang)); y1 = cy + 96 * math.sin(math.radians(ang))
        x2 = cx + 110 * math.cos(math.radians(ang)); y2 = cy + 110 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill="#20242e", width=7)
    d.line([(cx, cy), (cx + 8, cy - 88)], fill="#20242e", width=13)  # minute hand up
    d.line([(cx, cy), (cx + 62, cy + 40)], fill="#20242e", width=13) # hour hand
    ellipse(d, [cx - 14, cy - 14, cx + 14, cy + 14], "#20242e", outline=None)
    # angry brows over the dial
    d.line([(cx - 95, cy - 95), (cx - 25, cy - 62)], fill="#20242e", width=15)
    d.line([(cx + 95, cy - 95), (cx + 25, cy - 62)], fill="#20242e", width=15)
    # arms: one with a trumpet, one with a bucket
    d.line([(cx + 140, cy + 30), (cx + 260, cy - 40)], fill="#20242e", width=16)
    d.polygon([(cx + 250, cy - 70), (cx + 390, cy - 130), (cx + 390, cy - 10),
               (cx + 250, cy - 25)], fill="#ffd166", outline="#20242e")
    ellipse(d, [cx + 370, cy - 135, cx + 415, cy + 5], "#f4a261")
    for r in (60, 105, 150):                             # sound arcs
        d.arc([cx + 400, cy - 70 - r, cx + 400 + r, cy - 70 + r], -50, 50,
              fill="#ffffff", width=8)
    d.line([(cx - 140, cy + 40), (cx - 240, cy - 60)], fill="#20242e", width=16)
    d.polygon([(cx - 320, cy - 150), (cx - 190, cy - 150), (cx - 215, cy - 40),
               (cx - 295, cy - 40)], fill="#4cc9f0", outline="#20242e")
    ellipse(d, [cx - 320, cy - 170, cx - 190, cy - 130], "#bde0fe")
    for dx, dy in [(-300, -190), (-255, -215), (-210, -190)]:  # spilled drops
        ellipse(d, [cx + dx, cy + dy, cx + dx + 26, cy + dy + 40], "#4cc9f0", outline=None)
    # motion shakes around the clock
    for x, y in [(90, 300), (520, 280), (110, 560), (530, 540)]:
        d.line([(x, y), (x + 34, y - 22)], fill="#ffffff", width=8)
        d.line([(x, y + 36), (x + 34, y + 14)], fill="#ffffff", width=8)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    draw().save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
