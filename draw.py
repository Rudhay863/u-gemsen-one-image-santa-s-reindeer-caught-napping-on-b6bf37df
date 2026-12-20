#!/usr/bin/env python3
"""Wordless gag: Santa's reindeer caught napping on Christmas Eve.

Bold flat vector-style illustration drawn with Pillow at 2048x2048
(supersampled) and downscaled to 1024x1024 for smooth edges.
No text, letters or numbers anywhere in the image.
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2            # supersample factor; all coords below are in 1024-space
W = 1024
img = Image.new("RGB", (W * S, W * S), (22, 38, 79))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(1225)

# ---------- palette ----------
INK = (58, 36, 21)
MOON = (255, 233, 176)
SNOW = (234, 244, 255)
SNOW_SH = (178, 205, 238)
PINE_D = (18, 52, 44)
PINE = (27, 84, 64)
BODY = (166, 106, 63)
BODY_D = (140, 86, 48)
BELLY = (238, 205, 164)
MUZZLE = (219, 158, 104)
ANTLER = (107, 68, 35)
NOSE = (226, 59, 59)
RED = (193, 39, 45)
RED_D = (150, 27, 34)
GOLD = (242, 179, 61)
LEATHER = (90, 52, 32)
CREAM = (255, 248, 235)
SKIN = (242, 185, 138)
TEAL = (31, 138, 140)
PURPLE = (122, 82, 168)
GREEN = (58, 150, 84)
PINK = (244, 150, 170)
ICE = (165, 216, 245)


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(p):
    return [(sc(x), sc(y)) for x, y in p]


def ell(cx, cy, rx, ry, fill, outline=INK, width=7):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def circ(cx, cy, r, fill, outline=INK, width=7):
    ell(cx, cy, r, r, fill, outline, width)


def poly(p, fill, outline=INK, width=7):
    d.polygon(pts(p), fill=fill)
    if outline:
        d.line(pts(p + [p[0]]), fill=outline, width=sc(width), joint="curve")


def line(p, fill, width=10):
    d.line(pts(p), fill=fill, width=sc(width), joint="curve")
    for x, y in (p[0], p[-1]):
        r = width / 2
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=fill)


def arc(cx, cy, rx, ry, a0, a1, fill, width=8):
    d.arc(box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1,
          fill=fill, width=sc(width))


def rrect(x0, y0, x1, y1, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def rot_ell(cx, cy, rx, ry, deg, fill, outline=INK, width=7):
    a = math.radians(deg)
    p = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        x, y = rx * math.cos(t), ry * math.sin(t)
        p.append((cx + x * math.cos(a) - y * math.sin(a),
                  cy + x * math.sin(a) + y * math.cos(a)))
    poly(p, fill, outline, width)
    return p


def bez(p0, p1, p2, n=28):
    out = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        out.append((x, y))
    return out


def lerp(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


# ---------- sky ----------
for y in range(0, 720, 4):
    t = y / 720
    col = lerp((16, 28, 66), (74, 112, 164), t)
    d.rectangle(box(0, y, W, y + 5), fill=col)

# stars (four-point sparkles + dots)
for _ in range(90):
    x, y = rng.uniform(10, 1014), rng.uniform(10, 520)
    r = rng.uniform(1.5, 3.5)
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 255, 240, 210))
for _ in range(16):
    x, y = rng.uniform(30, 990), rng.uniform(30, 420)
    r = rng.uniform(7, 13)
    poly([(x, y - r), (x + r * .22, y - r * .22), (x + r, y),
          (x + r * .22, y + r * .22), (x, y + r), (x - r * .22, y + r * .22),
          (x - r, y), (x - r * .22, y - r * .22)],
         (255, 246, 205, 235), outline=None)

def glow(cx, cy, rmax, col, amax=70):
    steps = 44
    for i in range(steps, 0, -1):
        r = rmax * i / steps
        a = int(amax * (1 - i / steps) ** 1.6) + 2
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=col + (a,))


# moon + glow, top right
glow(852, 148, 185, (255, 233, 176), 52)
circ(852, 148, 82, MOON, outline=(214, 180, 110), width=6)
for cx, cy, r in ((822, 118, 15), (880, 176, 20), (858, 104, 10), (818, 182, 11)):
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(240, 210, 145))

# distant snowy hills
poly(bez((-20, 700), (220, 590), (520, 690)) + [(1044, 760), (1044, 1044),
     (-20, 1044)], (196, 219, 245), outline=None)
poly(bez((420, 710), (760, 600), (1044, 690)) + [(1044, 1044), (420, 1044)],
     (210, 229, 250), outline=None)


def pine(x, base, h, col=PINE_D):
    w = h * 0.42
    rrect(x - h * .045, base - h * .14, x + h * .045, base, 6, (80, 52, 32),
          outline=None)
    for i, (fy, fw) in enumerate(((0.0, 1.0), (0.30, 0.78), (0.58, 0.52))):
        top = base - h * (0.34 + 0.33 * i)
        bot = base - h * fy - h * 0.06
        poly([(x, top), (x + w * fw / 2, bot), (x - w * fw / 2, bot)],
             col, outline=None)
        # snow dusting on the tier
        line([(x - w * fw * .30, bot - h * .045), (x, bot - h * .115),
              (x + w * fw * .30, bot - h * .045)], SNOW, width=max(4, h * .03))


# background pines
for x, b, h in ((52, 712, 300), (140, 726, 215), (952, 716, 320),
                (1006, 730, 230), (300, 700, 150), (700, 694, 140)):
    pine(x, b, h)
# a few warm dots = distant village lights, left
for x, y in ((210, 648), (252, 662), (178, 668)):
    circ(x, y, 5, (255, 205, 110), outline=None)

# ---------- snow ground ----------
ground = (bez((-20, 742), (260, 692), (560, 736)) +
          bez((560, 736), (820, 700), (1044, 744)) +
          [(1044, 1044), (-20, 1044)])
poly(ground, SNOW, outline=None)
# soft blue shadow drifts
for cx, cy, rx, ry in ((240, 958, 300, 46), (800, 920, 280, 42),
                        (560, 1010, 420, 50)):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=(205, 226, 250))
# sparkles on snow
for _ in range(60):
    x, y = rng.uniform(10, 1014), rng.uniform(760, 1010)
    r = rng.uniform(1.5, 3)
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 255, 255))

# ============================================================
# SLEIGH (background, right) — loaded and waiting
# ============================================================
# warm lantern glow spilling over the sleigh front
glow(700, 610, 215, (255, 186, 92), 58)

# shadow under sleigh
d.ellipse(box(560, 676, 990, 726), fill=SNOW_SH)

# gift pile in sleigh (behind body)
def gift(cx, cy, w, h, deg, col, ribbon=GOLD):
    a = math.radians(deg)
    corners = []
    for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)):
        corners.append((cx + dx * math.cos(a) - dy * math.sin(a),
                        cy + dx * math.sin(a) + dy * math.cos(a)))
    poly(corners, col, width=6)
    # ribbon cross
    for p0, p1 in (((0, -h/2), (0, h/2)), ((-w/2, 0), (w/2, 0))):
        q = []
        for dx, dy in (p0, p1):
            q.append((cx + dx * math.cos(a) - dy * math.sin(a),
                      cy + dx * math.sin(a) + dy * math.cos(a)))
        line(q, ribbon, width=9)
    # bow
    for sgn in (-1, 1):
        bx = cx + sgn * 16 * math.cos(a)
        by = cy - h / 2 - 6 + sgn * 16 * math.sin(a)
        ell(bx, by, 17, 10, ribbon, width=5)

gift(742, 452, 120, 92, -8, TEAL)
gift(856, 438, 128, 100, 7, PURPLE)
gift(800, 372, 104, 84, -4, GREEN)
gift(918, 492, 92, 76, 12, PINK)
gift(668, 492, 84, 70, -14, GOLD, ribbon=RED)
# candy cane poking out of the pile
line(bez((884, 430), (884, 356), (922, 350)) + bez((922, 350), (950, 346),
     (946, 382))[1:], CREAM, width=17)
for t in range(6):
    x, y = 884, 420 - t * 15
    line([(x - 8, y + 6), (x + 8, y - 6)], RED, width=7)

# sleigh body: curved boat shape with curled back (right) and prow (left)
body = (bez((596, 512), (640, 622), (760, 636)) +
        bez((760, 636), (900, 640), (946, 540)) +
        [(952, 500), (596, 496)])
poly(body, RED, width=8)
# gold trim band + side panel
line(bez((604, 528), (700, 616), (800, 620)) + bez((800, 620), (906, 616),
     (938, 536))[1:], GOLD, width=10)
ell(778, 568, 74, 34, RED_D, outline=GOLD, width=6)
# snowflake medallion on the panel (shapes only)
for ang in (0, 60, 120):
    a = math.radians(ang)
    line([(778 - 24 * math.cos(a), 568 - 24 * math.sin(a)),
          (778 + 24 * math.cos(a), 568 + 24 * math.sin(a))], CREAM, width=6)
circ(778, 568, 7, CREAM, outline=None)
# curled scroll at back of sleigh
arc(946, 486, 40, 40, -90, 200, GOLD, width=13)
arc(946, 486, 19, 19, -90, 230, GOLD, width=11)
# prow curl at front
arc(600, 500, 30, 30, 60, 330, GOLD, width=12)
# seat back hint
rrect(884, 452, 946, 512, 18, RED_D, width=7)

# runners + struts
line(bez((566, 664), (700, 700), (880, 694)) + bez((880, 694), (962, 690),
     (972, 640))[1:], (120, 74, 40), width=13)
line(bez((566, 664), (700, 700), (880, 694)) + bez((880, 694), (962, 690),
     (972, 640))[1:], GOLD, width=5)
for x in (648, 770, 892):
    line([(x, 632), (x - 6, 686)], (120, 74, 40), width=11)

# lantern hanging on the sleigh's front corner, warm against the night
line(bez((648, 552), (694, 574), (716, 600)), INK, width=6)
rrect(690, 600, 744, 668, 10, (70, 48, 30), width=6)
rrect(701, 612, 733, 656, 8, (255, 214, 120), outline=None)
circ(717, 634, 12, (255, 242, 196), outline=None)
poly([(684, 604), (717, 580), (750, 604)], RED_D, width=6)

# slack reins drooping from sleigh front down to the snow (nobody pulling!)
line(bez((606, 548), (540, 640), (470, 700)), LEATHER, width=8)
line(bez((606, 562), (556, 668), (500, 722)), LEATHER, width=8)

# ============================================================
# SANTA — standing by the sleigh, caught him: watch out, foot tapping
# ============================================================
sx = 618          # centre x
# shadow
d.ellipse(box(sx - 78, 700, sx + 88, 736), fill=SNOW_SH)
# boots (one planted, one mid-tap raised at heel)
rrect(sx - 58, 684, sx - 6, 714, 12, (40, 32, 30), width=6)
poly([(sx + 14, 688), (sx + 66, 676), (sx + 74, 700), (sx + 22, 712)],
     (40, 32, 30), width=6)
# tapping motion arcs by the raised boot
arc(sx + 84, 692, 22, 16, -60, 60, (90, 120, 170), width=6)
arc(sx + 96, 692, 34, 25, -55, 55, (90, 120, 170), width=6)
# legs
rrect(sx - 52, 620, sx - 8, 692, 14, RED_D, width=6)
rrect(sx + 10, 620, sx + 54, 688, 14, RED_D, width=6)
# round coat / belly
rot_ell(sx, 548, 76, 92, 0, RED, width=8)
# white centre trim + belt + buckle
line([(sx, 472), (sx, 632)], CREAM, width=20)
rrect(sx - 74, 566, sx + 74, 600, 10, (52, 36, 26), width=6)
rrect(sx - 22, 570, sx + 22, 596, 6, None, outline=GOLD, width=8)
# coat hem fur
arc(sx, 612, 72, 34, 15, 165, CREAM, width=18)
# left arm crossed over belly (impatient), hand tucked
line(bez((sx - 66, 500), (sx - 30, 566), (sx + 44, 556)), RED, width=40)
line(bez((sx - 66, 500), (sx - 30, 566), (sx + 44, 556)), INK, width=44)
# redraw arm over its outline trick: simpler—draw outlined thick line again
line(bez((sx - 66, 500), (sx - 30, 566), (sx + 44, 556)), RED, width=34)
circ(sx + 48, 555, 17, SKIN, width=6)          # hand
arc(sx - 62, 512, 20, 20, 200, 340, CREAM, width=14)   # cuff
# right arm raised holding pocket watch up, checking the time
line(bez((sx + 64, 498), (sx + 108, 470), (sx + 116, 428)), RED, width=38)
line(bez((sx + 64, 498), (sx + 108, 470), (sx + 116, 428)), RED, width=32)
arc(sx + 112, 446, 19, 19, 120, 300, CREAM, width=13)  # cuff
circ(sx + 118, 424, 16, SKIN, width=6)         # hand gripping chain
# watch chain (dotted) + pocket watch dangling, no numerals
for i in range(7):
    t = i / 6
    x = sx + 118 + 16 * math.sin(t * 2.4)
    y = 424 + 44 * t
    circ(x, y, 4, GOLD, outline=None)
circ(sx + 128, 504, 32, GOLD, width=6)
circ(sx + 128, 504, 24, CREAM, outline=None)
line([(sx + 128, 504), (sx + 128, 487)], INK, width=5)   # minute hand up
line([(sx + 128, 504), (sx + 142, 511)], INK, width=5)   # hour hand
circ(sx + 128, 504, 4, RED, outline=None)
circ(sx + 128, 468, 8, GOLD, width=5)          # watch crown ring
# head
circ(sx, 420, 52, SKIN, width=8)
# beard: big white blob lower half
poly(bez((sx - 52, 428), (sx - 58, 512), (sx, 528)) +
     bez((sx, 528), (sx + 58, 512), (sx + 52, 428)) +
     bez((sx + 30, 462), (sx, 474), (sx - 30, 462)), CREAM, width=7)
# moustache + flat unimpressed mouth peeking through
ell(sx - 20, 458, 24, 11, CREAM, width=5)
ell(sx + 20, 458, 24, 11, CREAM, width=5)
line([(sx - 13, 474), (sx + 13, 474)], (150, 80, 70), width=6)
# nose, cheeks
circ(sx, 442, 13, (238, 150, 120), width=5)
d.ellipse(box(sx - 48, 434, sx - 22, 454), fill=(244, 160, 150, 160))
d.ellipse(box(sx + 22, 434, sx + 48, 454), fill=(244, 160, 150, 160))
# eyes glancing down-left at the reindeer, one brow raised
for ex in (sx - 24, sx + 24):
    circ(ex, 420, 11, (255, 255, 255), width=5)
    circ(ex - 5, 424, 5.5, INK, outline=None)
line([(sx - 38, 398), (sx - 12, 404)], CREAM, width=9)   # brow low
line([(sx + 12, 392), (sx + 38, 388)], CREAM, width=9)   # brow raised
# hat: floppy, drooping to his left, fur band + pompom
poly(bez((sx - 56, 392), (sx - 40, 322), (sx + 26, 318)) +
     bez((sx + 26, 318), (sx + 74, 322), (sx + 82, 366)) +
     [(sx + 56, 392)], RED, width=8)
rrect(sx - 58, 380, sx + 58, 410, 15, CREAM, width=7)
circ(sx + 86, 378, 19, CREAM, width=6)

# ============================================================
# REINDEER — hero, sprawled asleep foreground, harness half on
# ============================================================
# hay nest under him
d.ellipse(box(46, 836, 692, 988), fill=(232, 192, 110))
d.ellipse(box(46, 836, 692, 988), outline=(196, 152, 74), width=sc(6))
for _ in range(46):
    x, y = rng.uniform(110, 620), rng.uniform(852, 940)
    a = rng.uniform(-0.5, 0.5)
    line([(x, y), (x + 44 * math.cos(a), y + 44 * math.sin(a))],
         rng.choice([(245, 214, 140), (214, 168, 88)]), width=6)
# shadow
d.ellipse(box(60, 900, 680, 972), fill=(190, 214, 242, 170))

# gift sack used as a pillow (head rests on it, left)
poly(bez((78, 902), (44, 752), (128, 696)) + bez((128, 696), (238, 664),
     (292, 740)) + bez((292, 740), (324, 848), (258, 908)) +
     [(116, 922)], TEAL, width=8)
# sack neck tie flopped to the left of his head + a gift peeking out
poly([(118, 712), (104, 648), (152, 682), (150, 716), (130, 724)], TEAL,
     width=7)
line([(106, 700), (156, 700)], GOLD, width=10)
gift(66, 612, 50, 42, -18, RED, ribbon=CREAM)
# patch on the sack, low where it shows under his cheek
rrect(176, 856, 242, 904, 10, (24, 110, 112), outline=CREAM, width=4)

# far-side legs sticking up in the air (behind body) — deep sleep sprawl
def leg(points, w=44, col=BODY_D):
    line(points, INK, width=w + 12)
    line(points, col, width=w)

def hoof(x, y, deg=0):
    rot_ell(x, y, 30, 21, deg, (64, 44, 34), width=6)
    line([(x - 4, y - 16), (x - 4, y + 16)], (40, 28, 22), width=6)

leg(bez((470, 742), (520, 640), (492, 556)))       # hind leg up, bent
hoof(490, 544, -20)
leg(bez((372, 724), (386, 622), (440, 566)))       # front leg up
hoof(450, 556, 24)
# tail: little cream puff at rear (right end of body)
circ(628, 800, 34, CREAM, width=7)

# body: big tilted oval, belly toward viewer
rot_ell(392, 800, 252, 138, -7, BODY, width=9)
# belly patch
rot_ell(400, 826, 178, 96, -7, BELLY, outline=None)
# spots on flank
for cx, cy, r in ((540, 742, 15), (584, 782, 11), (506, 716, 10)):
    d.ellipse(box(cx - r, cy - r * .7, cx + r, cy + r * .7), fill=BELLY)

# near legs sprawled: one flopped forward, one tangled in harness loop
leg(bez((300, 884), (352, 946), (452, 950)), col=BODY)
hoof(470, 950, 8)
leg(bez((540, 884), (616, 916), (688, 892)), col=BODY)
hoof(704, 888, -14)

# ---- harness: HALF on ----
# buckled strap around the belly (diagonal band)
strap = [(330, 700), (392, 692), (452, 916), (386, 928)]
poly(strap, LEATHER, width=7)
for t in (0.18, 0.42, 0.66, 0.88):   # bells down the fitted strap
    x = 361 + (419 - 361) * t
    y = 696 + (922 - 696) * t
    circ(x, y, 15, GOLD, width=5)
    line([(x - 10, y + 7), (x + 10, y + 7)], (170, 120, 30), width=5)
    circ(x, y + 11, 3.5, INK, outline=None)
rrect(372, 792, 424, 840, 8, None, outline=GOLD, width=10)  # buckle
# loose second strap trailing off across the snow toward the sleigh,
# looped around the sprawled hind leg, bells scattered along it
trail = bez((452, 862), (612, 958), (792, 940)) + bez((792, 940), (856, 930),
        (884, 894))[1:]
line(trail, INK, width=30)
line(trail, LEATHER, width=20)
rrect(856, 862, 904, 906, 8, None, outline=GOLD, width=10)  # unbuckled end
for x, y in ((548, 924), (652, 944), (756, 938), (836, 920)):
    circ(x, y, 15, GOLD, width=5)
    line([(x - 10, y + 7), (x + 10, y + 7)], (170, 120, 30), width=5)
    circ(x, y + 11, 3.5, INK, outline=None)
# strap loop tangled round the hind leg
arc(640, 902, 42, 30, 0, 360, LEATHER, width=15)
arc(640, 902, 42, 30, 0, 360, INK, width=3)
# dangling unbuckled strap end flopped on his belly
line(bez((392, 700), (470, 760), (520, 838)), INK, width=28)
line(bez((392, 700), (470, 760), (520, 838)), LEATHER, width=18)
rrect(498, 824, 546, 866, 8, None, outline=GOLD, width=9)  # loose buckle

# ---- head resting sideways on the sack ----
# far antler (behind head)
def antler(base, lean, scale=1.0, col=ANTLER):
    bx, by = base
    main = [(bx, by), (bx + lean * 26 * scale, by - 74 * scale),
            (bx + lean * 66 * scale, by - 138 * scale),
            (bx + lean * 118 * scale, by - 176 * scale)]
    for i in range(3):
        line([main[i], main[i + 1]], col, width=(19 - 4 * i) * scale)
    tines = [((bx + lean * 22 * scale, by - 62 * scale),
              (bx + lean * 74 * scale, by - 96 * scale)),
             ((bx + lean * 58 * scale, by - 126 * scale),
              (bx + lean * 116 * scale, by - 146 * scale)),
             ((bx + lean * 40 * scale, by - 96 * scale),
              (bx + lean * 30 * scale, by - 158 * scale))]
    for p0, p1 in tines:
        line([p0, p1], col, width=12 * scale)
    return main[-1]

antler((268, 668), 1, 0.92, col=(88, 56, 30))
# ears: one flopped over the sack, one sticking out
rot_ell(150, 706, 52, 24, 38, BODY_D, width=7)
rot_ell(150, 706, 34, 13, 38, PINK, outline=None)
rot_ell(316, 700, 50, 23, -32, BODY, width=7)
rot_ell(316, 700, 32, 12, -32, PINK, outline=None)
# head blob tilted, cheek squished on pillow
rot_ell(232, 748, 118, 96, -14, BODY, width=9)
# muzzle pointing left-down
rot_ell(142, 792, 66, 50, -18, MUZZLE, width=8)
# big red nose with shine
circ(96, 768, 34, NOSE, width=7)
d.ellipse(box(78, 744, 98, 762), fill=(255, 170, 160))
# closed sleeping eye: happy downward curve + lashes
arc(216, 736, 34, 26, 15, 165, INK, width=10)
for dx in (-26, 0, 26):
    line([(216 + dx, 758), (216 + dx * 1.25, 772)], INK, width=7)
# raised sleepy brow
arc(216, 700, 36, 24, 200, 335, BODY_D, width=10)
# open snoring mouth, tongue lolling out onto the sack
poly(bez((128, 826), (168, 856), (214, 846)) + bez((214, 846), (196, 812),
     (156, 808)), (120, 52, 52), width=7)
rot_ell(150, 856, 34, 17, 24, (240, 120, 140), width=6)   # tongue
line([(126, 848), (168, 868)], (205, 90, 110), width=5)
# drool: strand + puddle on the sack
line(bez((138, 862), (132, 892), (140, 910)), ICE, width=9)
d.ellipse(box(104, 904, 196, 934), fill=(165, 216, 245, 200))
d.ellipse(box(104, 904, 196, 934), outline=(120, 180, 225), width=sc(4))
# rosy cheek
d.ellipse(box(238, 776, 292, 812), fill=(240, 150, 130, 150))
# near antler with a bauble dangling off a tine (festive, asleep anyway)
tip = antler((216, 672), -1, 1.05)
line([(338, 534), (338, 568)], GOLD, width=5)
circ(338, 592, 24, RED, width=6)
d.ellipse(box(323, 575, 338, 590), fill=(255, 170, 160))
rrect(328, 562, 348, 574, 4, GOLD, width=4)
# slipped collar: red band slid down around neck/shoulder, bells askew
arc(330, 772, 58, 92, -70, 130, INK, width=40)
arc(330, 772, 58, 92, -70, 130, RED, width=30)
for ang in (-40, 5, 50, 95):
    a = math.radians(ang)
    x, y = 330 + 58 * math.cos(a), 772 + 92 * math.sin(a)
    circ(x, y, 14, GOLD, width=5)
    circ(x, y + 9, 3, INK, outline=None)

# sleep bubbles rising from the nose (wordless snore) + swirl
for cx, cy, r in ((104, 702, 11), (112, 644, 17), (142, 576, 24), (196, 496, 32)):
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r),
              fill=(200, 230, 255, 90), outline=(255, 255, 255, 220),
              width=sc(5))
    d.ellipse(box(cx - r * .55, cy - r * .6, cx - r * .1, cy - r * .15),
              fill=(255, 255, 255, 200))

for _ in range(26):
    x, y = rng.uniform(90, 640), rng.uniform(936, 976)
    a = rng.uniform(-0.35, 0.35)
    line([(x, y), (x + 52 * math.cos(a), y + 52 * math.sin(a))],
         rng.choice([(245, 214, 140), (214, 168, 88)]), width=6)

# hoof prints wandering to the sleigh then stopping (he gave up here)
for x, y, a in ((720, 806, 10), (772, 782, -8), (826, 800, 12)):
    rot_ell(x, y, 17, 11, a, SNOW_SH, outline=None)
    line([(x, y - 9), (x, y + 9)], SNOW, width=5)

# foreground pine framing, left edge + right corner drift
pine(6, 1010, 420, col=PINE)
d.ellipse(box(760, 946, 1080, 1060), fill=SNOW)
d.ellipse(box(-160, 962, 240, 1070), fill=SNOW)

# falling snow over everything
for _ in range(150):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
    r = rng.uniform(2.5, 6.5)
    d.ellipse(box(x - r, y - r, x + r, y + r),
              fill=(255, 255, 255, rng.randint(140, 235)))


out = img.resize((W, W), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(path, out.size, os.path.getsize(path))
