#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Draws one editorial cartoon with PIL: a golden retriever sitting proudly
in the crater of an exploded coral sofa cushion, one paw raised in oath,
fluff stuck in its beard, insisting the cushion started it.
Writes /output/entry.png (1024x1024), falling back to ./output/entry.png
when /output is not writable (local runs).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 3                 # supersampling factor, downscaled at the end
W = H = 1024

INK = (51, 35, 26)
CREAM = (247, 234, 210)
ARCH = (242, 216, 167)
FLOOR = (232, 186, 138)
RUG = (217, 111, 78)
RUG_D = (190, 88, 60)
TEAL = (23, 97, 107)
TEAL_L = (33, 122, 133)
TEAL_D = (16, 74, 84)
CORAL = (224, 120, 86)
CORAL_D = (192, 90, 60)
GOLD = (238, 174, 76)
GOLD_D = (212, 140, 54)
GOLD_L = (246, 196, 110)
MUZZLE = (252, 231, 196)
WHITE = (255, 253, 248)
FLUFF_SH = (214, 226, 232)
RED = (198, 52, 52)
PINK = (240, 160, 140)

img = Image.new("RGB", (W * SS, H * SS), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def s(v):
    return v * SS


def box(b):
    return [s(b[0]), s(b[1]), s(b[2]), s(b[3])]


def pts(p):
    return [(s(x), s(y)) for x, y in p]


def ellipse(b, fill, outline=INK, width=7):
    d.ellipse(box(b), fill=fill, outline=outline, width=s(width) if outline else 1)


def rrect(b, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(b), radius=s(r), fill=fill,
                        outline=outline, width=s(width) if outline else 1)


def smooth(p, closed=True, samples=10):
    """Catmull-Rom spline through points p."""
    p = list(p)
    if closed:
        ext = [p[-1]] + p + [p[0], p[1]]
    else:
        ext = [p[0]] + p + [p[-1]]
    out = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i:i + 4]
        for j in range(samples):
            t = j / samples
            t2, t3 = t * t, t * t * t
            out.append((
                0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
            ))
    if not closed:
        out.append(p[-1])
    return out


def blob(p, fill, outline=INK, width=7):
    sp = smooth(p, closed=True)
    d.polygon(pts(sp), fill=fill)
    if outline:
        d.line(pts(sp + [sp[0]]), fill=outline, width=s(width), joint="curve")


def line(p, fill=INK, width=7, closed=False):
    sp = smooth(p, closed=closed)
    if closed:
        sp = sp + [sp[0]]
    d.line(pts(sp), fill=fill, width=s(width), joint="curve")
    for x, y in (sp[0], sp[-1]):
        r = width / 2
        d.ellipse(box([x - r, y - r, x + r, y + r]), fill=fill)


def puff(cx, cy, r, seed=0, shadow=True):
    """One scalloped fluff puff: lobed circles, internal arcs erased."""
    rng = random.Random(seed)
    lobes = []
    n = 7
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-0.15, 0.15)
        lr = r * rng.uniform(0.42, 0.58)
        lobes.append((cx + math.cos(a) * r * 0.55,
                      cy + math.sin(a) * r * 0.42, lr))
    lobes.append((cx, cy, r * 0.62))
    if shadow:
        for x, y, lr in lobes:
            d.ellipse(box([x - lr, y - lr + r * 0.16, x + lr, y + lr + r * 0.16]),
                      fill=FLUFF_SH)
    for x, y, lr in lobes:
        d.ellipse(box([x - lr, y - lr, x + lr, y + lr]),
                  fill=WHITE, outline=INK, width=s(5))
    for x, y, lr in lobes:  # erase internal outline arcs
        k = lr - 5
        d.ellipse(box([x - k, y - k, x + k, y + k]), fill=WHITE)
    for fx, fy in [(-0.3, -0.1), (0.25, 0.15)]:  # stuffing fibres, not cloud
        d.arc(box([cx + fx * r - r * 0.22, cy + fy * r - r * 0.16,
                   cx + fx * r + r * 0.22, cy + fy * r + r * 0.16]),
              20, 160, fill=FLUFF_SH, width=s(4))


def paw_print(cx, cy, r, angle, fill):
    for dx, dy, rr in [(0, 0.25, 0.62), (-0.75, -0.45, 0.34),
                       (-0.25, -0.75, 0.36), (0.3, -0.75, 0.36),
                       (0.8, -0.4, 0.34)]:
        ca, sa = math.cos(angle), math.sin(angle)
        x = cx + (dx * ca - dy * sa) * r
        y = cy + (dx * sa + dy * ca) * r
        ellipse([x - rr * r, y - rr * r * 1.25, x + rr * r, y + rr * r * 1.25],
                fill, outline=None)


def load_font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                 "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, s(size))
    return ImageFont.load_default(size=s(size))


# ---------------------------------------------------------------- backdrop
ellipse([92, 30, 932, 870], ARCH, outline=None)
d.rectangle(box([0, 838, W, H]), fill=FLOOR)
line([(0, 838), (W, 838)], width=6)
ellipse([70, 812, 954, 990], RUG, width=7)
ellipse([150, 842, 874, 962], None, outline=RUG_D, width=5)

# crooked picture frame, knocked askew by the incident
fx, fy, fw, fh, tilt = 88, 92, 168, 132, -0.14
corners = []
for dx, dy in [(-fw/2, -fh/2), (fw/2, -fh/2), (fw/2, fh/2), (-fw/2, fh/2)]:
    corners.append((fx + dx * math.cos(tilt) - dy * math.sin(tilt),
                    fy + dx * math.sin(tilt) + dy * math.cos(tilt)))
d.polygon(pts(corners), fill=MUZZLE, outline=INK, width=s(7))
inner = [(fx + (x - fx) * 0.78, fy + (y - fy) * 0.74) for x, y in corners]
d.polygon(pts(inner), fill=(168, 205, 214), outline=INK, width=s(5))
# little bone portrait inside the frame
bx, by = fx, fy + 4
line([(bx - 34, by + 16), (bx + 34, by - 16)], fill=WHITE, width=17)
line([(bx - 34, by + 16), (bx + 34, by - 16)], fill=INK, width=3)
for dx, dy in [(-42, 8), (-30, 26), (30, -26), (42, -8)]:
    ellipse([bx + dx - 13, by + dy - 13, bx + dx + 13, by + dy + 13], WHITE, width=5)

# ---------------------------------------------------------------- sofa
rrect([118, 318, 906, 712], 64, TEAL)                       # backrest
rrect([150, 350, 492, 668], 44, TEAL_L, width=6)            # back cushions
rrect([532, 350, 874, 668], 44, TEAL_L, width=6)
for cx in (321, 703):                                       # cushion buttons
    ellipse([cx - 11, 498, cx + 11, 520], TEAL_D, width=4)
rrect([118, 690, 906, 848], 40, TEAL_D)                     # base front
for lx in (168, 812):                                       # legs
    d.polygon(pts([(lx, 842), (lx + 44, 842), (lx + 36, 892), (lx + 8, 892)]),
              fill=INK)

# seat cushion: intact coral ends, exploded middle
rrect([196, 644, 828, 772], 42, CORAL)
line([(226, 676), (330, 668), (420, 676)], fill=CORAL_D, width=5)
line([(604, 676), (700, 668), (798, 676)], fill=CORAL_D, width=5)
for cx in (300, 724):
    ellipse([cx - 10, 702, cx + 10, 722], CORAL_D, width=4)

# torn fabric flaps curling out of the crater, jagged burst edges
blob([(404, 660), (322, 588), (272, 636), (314, 672), (268, 714),
      (352, 738), (416, 734)], CORAL_D)
blob([(620, 660), (702, 588), (752, 636), (710, 672), (756, 714),
      (672, 738), (608, 734)], CORAL_D)
blob([(406, 684), (340, 628), (316, 668), (362, 702), (412, 714)], MUZZLE, width=5)
blob([(618, 684), (684, 628), (708, 668), (662, 702), (612, 714)], MUZZLE, width=5)
for x, y, dx, dy in [(330, 596, -26, -30), (694, 596, 26, -30),
                     (282, 660, -38, -6), (742, 660, 38, -6)]:
    line([(x, y), (x + dx, y + dy)], width=7)               # burst ticks

# sofa arms in front of the seat ends
for ax in (56, 816):
    rrect([ax, 560, ax + 152, 848], 52, TEAL)
    rrect([ax - 6, 512, ax + 158, 596], 42, TEAL_L)         # rolled top
    line([(ax + 26, 640), (ax + 26, 790)], fill=TEAL_D, width=5)

# ---------------------------------------------------------------- dog: tail
blob([(402, 730), (312, 764), (232, 742), (208, 680), (238, 640),
      (292, 664), (372, 678), (414, 700)], GOLD)
line([(252, 692), (320, 720), (382, 710)], fill=GOLD_D, width=6)
line([(240, 664), (306, 694)], fill=GOLD_D, width=5)
for r, a0, a1 in [(52, 190, 310), (80, 195, 305)]:           # wag arcs
    d.arc(box([214 - r, 690 - r, 214 + r, 690 + r]), a0, a1,
          fill=INK, width=s(6))

# dog: body, haunches, chest
blob([(512, 452), (626, 512), (668, 656), (640, 786), (512, 812),
      (384, 786), (356, 656), (398, 512)], GOLD)
ellipse([330, 668, 486, 812], GOLD)                         # haunches
ellipse([538, 668, 694, 812], GOLD)
blob([(512, 520), (584, 590), (580, 730), (512, 786), (444, 730),
      (440, 590)], MUZZLE, outline=None)                    # cream chest bib
line([(452, 640), (512, 676), (572, 640)], fill=GOLD_L, width=8)

# planted front leg (viewer left)
blob([(424, 596), (486, 596), (490, 768), (420, 768)], GOLD)
ellipse([404, 748, 506, 806], GOLD_L)                       # paw
for tx in (438, 468):
    line([(tx, 768), (tx, 792)], width=5)

# raised oath paw (viewer right): arm up, pad facing viewer
blob([(600, 624), (690, 556), (744, 492), (796, 532), (734, 618),
      (656, 676)], GOLD)
ellipse([698, 404, 848, 562], GOLD_L)                       # raised paw
ellipse([748, 474, 810, 540], PINK, width=5)                # main pad
for tx, ty in [(728, 442), (770, 426), (810, 444)]:
    ellipse([tx - 17, ty - 22, tx + 17, ty + 22], PINK, width=5)

# collar peeking out at the side of the beard
line([(420, 520), (470, 552), (512, 560)], fill=RED, width=22)
ellipse([438, 540, 478, 580], (244, 197, 66), width=5)      # tag

# dog: ears, then head
blob([(412, 252), (316, 292), (296, 440), (330, 534), (392, 500),
      (420, 540), (442, 420), (438, 316)], GOLD_D)          # left ear
blob([(612, 252), (708, 292), (728, 440), (694, 534), (632, 500),
      (604, 540), (582, 420), (586, 316)], GOLD_D)          # right ear
line([(362, 348), (348, 452), (382, 500)], fill=GOLD, width=7)
line([(662, 348), (676, 452), (642, 500)], fill=GOLD, width=7)
ellipse([344, 200, 680, 544], GOLD)                         # head
ellipse([386, 452, 486, 536], GOLD_L, outline=None)         # cheek light
ellipse([538, 452, 638, 536], GOLD_L, outline=None)

# muzzle, nose, smug mouth
ellipse([424, 402, 600, 536], MUZZLE)
ellipse([472, 398, 552, 456], INK, outline=None)            # nose
ellipse([490, 406, 522, 424], (255, 255, 255), outline=None)
line([(512, 452), (512, 478)], width=6)
line([(512, 480), (484, 492), (458, 488)], width=7)         # mouth, flat left
line([(512, 478), (548, 490), (576, 464)], width=8)         # smirk lifts right

# half-lidded side-glance eyes, looking away from the evidence
for ex, brow_y in [(446, 296), (578, 288)]:
    ellipse([ex - 34, 336, ex + 34, 392], WHITE, width=6)
    ellipse([ex - 30, 348, ex + 2, 390], INK, outline=None)  # pupil glances left
    ellipse([ex - 24, 354, ex - 12, 366], WHITE, outline=None)
    line([(ex - 38, 342), (ex, 334), (ex + 38, 342)], width=9)    # heavy lid
    line([(ex - 36, brow_y + 12), (ex, brow_y), (ex + 36, brow_y + 12)],
         width=8)                                            # raised brow
for cx in (404, 620):                                       # guilty blush
    ellipse([cx - 26, 434, cx + 26, 462], (244, 150, 110, 90), outline=None)

# evidence: fluff tuft on head, fluff beard under the chin
puff(512, 196, 52, seed=11)
puff(452, 540, 40, seed=12)
puff(512, 562, 48, seed=13)
puff(572, 540, 40, seed=14)

for sx, flip in [(322, 1), (702, -1)]:                      # burst fabric shards
    blob([(sx, 742), (sx - 34 * flip, 676), (sx - 6 * flip, 700),
          (sx + 16 * flip, 652), (sx + 34 * flip, 706), (sx + 40 * flip, 742)],
         CORAL)
line([(300, 668), (268, 640), (282, 612), (312, 624), (306, 652)],
     fill=CORAL_D, width=5)                                  # loose thread curl

# ---------------------------------------------------------------- fluff field
# crater mound the dog sits in, overlapping body base and paws
for i, (cx, cy, r) in enumerate([
        (306, 772, 54), (400, 794, 60), (512, 806, 64), (624, 794, 60),
        (718, 772, 54), (356, 744, 42), (668, 744, 42), (458, 758, 46),
        (566, 758, 46)]):
    puff(cx, cy, r, seed=20 + i)
puff(132, 516, 42, seed=31)                                 # on the armrests
puff(892, 516, 42, seed=32)
puff(238, 612, 36, seed=33)                                 # on intact cushion
puff(788, 612, 36, seed=34)
for i, (cx, cy, r) in enumerate([                           # floor drifts
        (168, 896, 56), (330, 928, 64), (700, 928, 64), (862, 896, 56),
        (512, 944, 58)]):
    puff(cx, cy, r, seed=40 + i)
for i, (cx, cy, r) in enumerate([                           # still airborne
        (262, 470, 34), (762, 330, 30), (318, 330, 26), (706, 640, 28),
        (206, 640, 26)]):
    puff(cx, cy, r, seed=50 + i)
    line([(cx - r - 26, cy + 8), (cx - r - 6, cy + 2)], width=5)
blob([(404, 776), (410, 738), (438, 724), (452, 742), (474, 724),
      (496, 740), (500, 776)], GOLD_L)                      # paw planted in fluff
for tx in (440, 468):
    line([(tx, 744), (tx, 766)], width=5)
puff(232, 648, 30, seed=61)                                 # fluff on tail tip

# ---------------------------------------------------------------- speech
d.polygon(pts([(650, 208), (606, 302), (716, 226)]),
          fill=WHITE, outline=INK, width=s(7))
rrect([556, 46, 990, 240], 52, WHITE, width=8)
# erase the bubble-tail seam inside the bubble
d.polygon(pts([(646, 196), (714, 214), (716, 226), (650, 208)]), fill=WHITE)
size = 58
while size > 30:
    font = load_font(size)
    if max(d.textlength(t, font=font) for t in ("THE CUSHION", "STARTED IT.")) <= s(384):
        break
    size -= 2
for i, text in enumerate(["THE CUSHION", "STARTED IT."]):
    d.text((s(773), s(102 + i * 74)), text, font=font, fill=INK, anchor="mm")

# ---------------------------------------------------------------- save
out = img.resize((W, H), Image.LANCZOS)
for path in ("/output/entry.png", os.path.join("output", "entry.png")):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        out.save(path, optimize=True)
        print("wrote", path, os.path.getsize(path), "bytes")
        break
    except OSError:
        continue
