#!/usr/bin/env python3
"""Draws every picture used by HollyRuse.  Needs: pip install cairocffi"""
import math, os, random
import cairocffi as cairo

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gfx")
os.makedirs(OUT, exist_ok=True)
TAU = math.tau
INK = "#2a1626"
HOUSES = [
    dict(cloak="#f0a030", dark="#b8601c", light="#ffd27a", trim="#fff0cf", gem="#c8372d"),
    dict(cloak="#1f8a70", dark="#0f5148", light="#63cfa8", trim="#dff5e4", gem="#7a4fc0"),
]


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def sheet(w, h, opaque=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24 if opaque else cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    return s, c


def save(s, name):
    s.write_to_png(os.path.join(OUT, name + ".png"))


def paint(c, fill=None, line=INK, lw=3.4, a=1):
    if fill is not None:
        if isinstance(fill, str):
            c.set_source_rgba(*rgb(fill), a)
        else:
            c.set_source(fill)
        c.fill_preserve() if line else c.fill()
    if line:
        c.set_source_rgba(*rgb(line), a)
        c.set_line_width(lw)
        c.stroke()


def ell(c, x, y, rx, ry, rot=0):
    c.new_path()
    c.save()
    c.translate(x, y); c.rotate(rot); c.scale(rx, ry)
    c.arc(0, 0, 1, 0, TAU)
    c.restore()


def poly(c, pts, close=True):
    c.new_path()
    for p in pts:
        c.line_to(*p)
    if close:
        c.close_path()


def curve(c, start, *segs, close=True):
    c.new_path()
    c.move_to(*start)
    for s in segs:
        c.curve_to(*s) if len(s) == 6 else c.line_to(*s)
    if close:
        c.close_path()


def mirror(c, draw):
    """Draw something twice: as it is and mirrored around x = 0"""
    draw()
    c.save(); c.scale(-1, 1); draw(); c.restore()


def grad(y0, y1, *cols):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for i, k in enumerate(cols):
        g.add_color_stop_rgb(i / (len(cols) - 1), *rgb(k))
    return g


def glow(c, x, y, r, col, a=.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb(col), a)
    g.add_color_stop_rgba(1, *rgb(col), 0)
    c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()


# ---------------------------------------------------------------- masks, drawn around (0, 0), about 80 wide

def eyes(c, dx=15, y=0, r=6, col=INK, slant=.25):
    def one():
        ell(c, dx, y, r * 1.35, r, -slant); paint(c, "#fff7e6", INK, 2.4)
        ell(c, dx - 1, y, r * .62, r * .8); paint(c, col, None)
    mirror(c, one)


def blank(c, h):
    curve(c, (0, -36), (30, -36, 34, -8, 28, 12), (22, 32, 10, 42, 0, 42), (-10, 42, -22, 32, -28, 12), (-34, -8, -30, -36, 0, -36))
    paint(c, "#fbf5ea")
    def half():
        curve(c, (4, -4), (10, -20, 27, -18, 31, -10), (28, 6, 12, 10, 4, -4)); paint(c, h["cloak"], None)
        curve(c, (8, -5), (13, -11, 21, -11, 25, -7), (20, 0, 12, 1, 8, -5)); paint(c, INK, None)
    mirror(c, half)
    poly(c, [(0, -34), (5, -25), (0, -16), (-5, -25)]); paint(c, h["gem"], None)
    curve(c, (-8, 25), (-3, 21, 3, 21, 8, 25), (4, 31, -4, 31, -8, 25)); paint(c, h["dark"], None)


def fox(c):
    def ear():
        poly(c, [(8, -22), (30, -50), (34, -12)]); paint(c, "#e8702c")
        poly(c, [(18, -24), (28, -40), (29, -18)]); paint(c, "#3a2030", None)
    mirror(c, ear)
    curve(c, (0, -28), (24, -28, 42, -14, 40, 0), (28, 8, 14, 28, 0, 42), (-14, 28, -28, 8, -40, 0), (-42, -14, -24, -28, 0, -28)); paint(c, "#ee7a32")
    def cheek():
        curve(c, (38, 2), (26, 10, 14, 28, 0, 40), (2, 20), (10, 8, 24, 4, 38, 2)); paint(c, "#fff3e0", None)
    mirror(c, cheek)
    eyes(c, 17, -5, 5.5, slant=.5)
    ell(c, 0, 37, 6, 5); paint(c, INK, None)


def hare(c):
    def ear():
        ell(c, 15, -46, 10, 32, .16); paint(c, "#cdb9a6")
        ell(c, 15, -44, 4.5, 23, .16); paint(c, "#f0a9a6", None)
    mirror(c, ear)
    ell(c, 0, 4, 33, 34); paint(c, "#dccbb8")
    ell(c, 0, 20, 18, 15); paint(c, "#fbf3e8", None)
    eyes(c, 17, -2, 7.5, "#6b2f1c", 0)
    curve(c, (-6, 11), (-3, 8, 3, 8, 6, 11), (3, 18, -3, 18, -6, 11)); paint(c, "#e07f86", INK, 2)
    c.rectangle(-5, 24, 10, 9); paint(c, "#ffffff", INK, 2)


def owl(c):
    def tuft():
        poly(c, [(6, -26), (36, -46), (34, -8)]); paint(c, "#7c5a44")
    mirror(c, tuft)
    ell(c, 0, 4, 37, 36); paint(c, "#8f6a50")
    def disc():
        ell(c, 16, -1, 18, 19); paint(c, "#efdcb8", INK, 2.6)
        ell(c, 15, -1, 10, 10); paint(c, "#ffc531", INK, 2.4)
        ell(c, 14, -1, 5, 5); paint(c, INK, None)
    mirror(c, disc)
    poly(c, [(-6, 9), (6, 9), (0, 25)]); paint(c, "#e98b2a", INK, 2.6)


def ram(c):
    def horn():
        c.new_path(); c.arc_negative(34, 0, 18, -2.2, -5.9); c.set_source_rgb(*rgb(INK)); c.set_line_width(19); c.stroke()
        c.new_path(); c.arc_negative(34, 0, 18, -2.2, -5.9); c.set_source_rgb(*rgb("#c9a262")); c.set_line_width(13); c.stroke()
        for a in (-2.8, -3.4, -4.0, -4.6, -5.2):
            c.move_to(34 + 13 * math.cos(a), 13 * math.sin(a)); c.line_to(34 + 23 * math.cos(a), 23 * math.sin(a))
        c.set_source_rgb(*rgb("#8a6636")); c.set_line_width(2); c.stroke()
    mirror(c, horn)
    curve(c, (0, -28), (20, -28, 27, -14, 24, 4), (20, 28, 12, 40, 0, 40), (-12, 40, -20, 28, -24, 4), (-27, -14, -20, -28, 0, -28)); paint(c, "#f2e6d4")
    for x, y in ((-14, -26), (0, -31), (14, -26), (-7, -20), (7, -20)):
        ell(c, x, y, 9, 8); paint(c, "#fffaf0", INK, 2.2)
    eyes(c, 12, 0, 5, slant=-.2)
    curve(c, (-8, 27), (0, 33), (8, 27), close=False); paint(c, None, INK, 3)


def wolf(c):
    def ear():
        poly(c, [(8, -20), (26, -50), (36, -8)]); paint(c, "#66708a")
        poly(c, [(17, -22), (25, -38), (30, -14)]); paint(c, "#2e3348", None)
    mirror(c, ear)
    poly(c, [(0, -28), (22, -26), (42, 2), (32, 8), (35, 18), (22, 18), (12, 40), (-12, 40), (-22, 18), (-35, 18), (-32, 8), (-42, 2), (-22, -26)]); paint(c, "#7d88a4")
    poly(c, [(0, -14), (11, 14), (10, 38), (-10, 38), (-11, 14)]); paint(c, "#dfe4ee", None)
    eyes(c, 18, -4, 5, "#c07a12", .6)
    ell(c, 0, 23, 8, 6); paint(c, INK, None)
    def fang():
        poly(c, [(3, 36), (10, 36), (6.5, 46)]); paint(c, "#ffffff", INK, 1.8)
    mirror(c, fang)


def stag(c):
    def antler():
        for w, k in ((11, INK), (6, "#e4c48c")):
            c.new_path()
            c.move_to(10, -24); c.curve_to(16, -40, 34, -40, 40, -64)
            c.move_to(23, -41); c.line_to(18, -62)
            c.move_to(33, -48); c.line_to(50, -48)
            c.set_source_rgb(*rgb(k)); c.set_line_width(w); c.stroke()
        ell(c, 33, -14, 13, 6.5, -.35); paint(c, "#a2623a")
    mirror(c, antler)
    curve(c, (0, -30), (24, -30, 27, -8, 19, 12), (15, 34, 10, 42, 0, 42), (-10, 42, -15, 34, -19, 12), (-27, -8, -24, -30, 0, -30)); paint(c, "#b87444")
    curve(c, (0, 14), (12, 14, 13, 40, 0, 40), (-13, 40, -12, 14, 0, 14)); paint(c, "#f3dfc2", None)
    for x, y in ((-6, -19), (6, -19), (0, -12)):
        ell(c, x, y, 2.6, 2.6); paint(c, "#f3dfc2", None)
    eyes(c, 13, -3, 5.5, slant=-.1)
    ell(c, 0, 25, 7.5, 5.5); paint(c, INK, None)


def bear(c):
    def ear():
        ell(c, 27, -26, 13, 13); paint(c, "#6e4229")
        ell(c, 27, -25, 6, 6); paint(c, "#c48a5e", None)
    mirror(c, ear)
    ell(c, 0, 4, 42, 38); paint(c, "#7f4d30")
    ell(c, 0, 19, 20, 17); paint(c, "#dcae80", INK, 2.6)
    eyes(c, 18, -7, 5.5, slant=0)
    ell(c, 0, 11, 9, 6.5); paint(c, INK, None)
    curve(c, (-9, 25), (-4, 31, 4, 31, 9, 25), close=False); paint(c, None, INK, 3)


def lion(c):
    for i in range(14):
        a = i * TAU / 14
        ell(c, 37 * math.cos(a), 2 + 36 * math.sin(a), 14, 14); paint(c, "#a4461f" if i % 2 else "#c95d26")
    ell(c, 0, 4, 33, 32); paint(c, "#f3bd55")
    def cheek():
        ell(c, 9, 20, 11, 9); paint(c, "#fff0cc", INK, 2.2)
    mirror(c, cheek)
    eyes(c, 15, -4, 6, "#7a3b10", .2)
    poly(c, [(-8, 9), (8, 9), (0, 18)]); paint(c, INK, None)
    poly(c, [(-17, -32), (-19, -53), (-8, -43), (0, -58), (8, -43), (19, -53), (17, -32)]); paint(c, "#ffe07a", INK, 3)
    ell(c, 0, -39, 3.5, 3.5); paint(c, "#c8372d", None)


MASKS = [None, fox, hare, owl, ram, wolf, stag, bear, lion]


# ---------------------------------------------------------------- figures in a 180 x 220 picture

def number(c, n, x, y, r, h):
    ell(c, x, y, r, r); paint(c, h["trim"], INK, 3)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(r * 1.5)
    e = c.text_extents(str(n))
    c.move_to(x - e[2] / 2 - e[0], y - e[3] / 2 - e[1])
    c.set_source_rgb(*rgb(INK)); c.show_text(str(n))


def cloak(c, h, house, lean, hood):
    c.save(); c.translate(90, 0)
    x = lean * 3
    curve(c, (x - 24, 108), (-44, 140, -58, 180, -60, 200), (-40, 210, 40, 210, 60, 200), (58, 180, 44, 140, x + 24, 108))
    paint(c, grad(105, 205, h["cloak"], h["cloak"], h["dark"]))
    # folds
    for s in (-1, 1):
        curve(c, (x + s * 14, 128), (s * 24, 150, s * 30, 180, s * 32, 202), close=False); paint(c, None, h["dark"], 3)
    # the hem: scallops for Saffron, leaves for Juniper
    for i in range(-3, 4):
        px, py = i * 17, 203 - abs(i) * .8
        if house == 0:
            c.new_path(); c.arc(px, py - 3, 8.5, 0, math.pi); c.close_path()
        else:
            poly(c, [(px - 8, py - 3), (px, py - 11), (px + 8, py - 3), (px, py + 5)])
        paint(c, h["light"], INK, 2)
    if hood:
        curve(c, (x, 12), (46, 14, 56, 66, 40, 116), (20, 128, -20, 128, -40, 116), (-56, 66, -46, 14, x, 12))
        paint(c, grad(10, 125, h["light"], h["cloak"], h["dark"]))
        ell(c, x, 74, 36, 45); paint(c, h["dark"], None)
    # collar
    for i in range(-3, 4):
        px, py = x + i * 11, 122 - abs(i) * 2.4
        if house == 0:
            ell(c, px, py, 8.5, 9)
        else:
            poly(c, [(px - 8, py - 7), (px + 8, py - 7), (px, py + 12)])
        paint(c, h["trim"], INK, 2.2)
    c.restore()


def figure(c, house, k, lean=0, beaten=False, badge=(164, 20)):
    h = HOUSES[house]
    ell(c, 90, 204, 66, 12); paint(c, "#000000", None, a=.3)
    if k == 9:
        return hatch(c, h, beaten)
    if k == 10:
        return musicbox(c, h, beaten, lean)
    c.save()
    if beaten:
        c.translate(90, 206); c.rotate(-.12); c.scale(1.08, .78); c.translate(-90, -206)
    cloak(c, h, house, lean, k == 0)
    c.save()
    c.translate(90 + lean * 4, 74 + (12 if beaten else 0))
    c.rotate(lean * .05 + (.38 if beaten else 0))
    if k == 0:
        blank(c, h)
    else:
        if k in (2, 6):   # long ears and antlers need headroom
            c.translate(0, 8); c.scale(.92, .92)
        else:
            c.scale(1.12, 1.12)
        MASKS[k](c)
    c.restore()
    if k:
        number(c, k, 90, badge[0], badge[1], h)
    c.restore()
    if beaten:
        for i in range(3):
            a = -math.pi / 2 + (i - 1) * .7
            x, y = 90 + 66 * math.cos(a), 84 + 66 * math.sin(a)
            star(c, x, y, 9); paint(c, "#ffe07a", INK, 2)


def star(c, x, y, r, n=5, inner=.45, rot=-math.pi / 2):
    poly(c, [(x + r * (1 if i % 2 == 0 else inner) * math.cos(rot + i * math.pi / n), y + r * (1 if i % 2 == 0 else inner) * math.sin(rot + i * math.pi / n)) for i in range(2 * n)])


def hatch(c, h, shut):
    ell(c, 90, 176, 66, 30); paint(c, h["dark"])
    ell(c, 90, 173, 54, 22); paint(c, "#150a18", INK, 3)
    if shut:
        ell(c, 90, 171, 55, 23); paint(c, "#a8703e")
        for x in (-28, 0, 28):
            c.move_to(90 + x, 171 - 23 * math.sqrt(1 - (x / 55) ** 2)); c.line_to(90 + x, 171 + 23 * math.sqrt(1 - (x / 55) ** 2))
        paint(c, None, INK, 2.4)
        return
    # the lid stands open behind the hole
    ell(c, 90, 96, 56, 62); paint(c, "#a8703e")
    c.save(); ell(c, 90, 96, 56, 62); c.clip()
    for x in (-34, -11, 12, 35):
        c.move_to(90 + x, 30); c.line_to(90 + x, 160)
    paint(c, None, "#6d4322", 3)
    c.rectangle(30, 66, 120, 13); paint(c, h["cloak"], INK, 3)
    c.rectangle(30, 114, 120, 13); paint(c, h["cloak"], INK, 3)
    c.restore()
    ell(c, 90, 96, 56, 62); paint(c, None)
    c.new_path(); c.arc(90, 98, 12, 0, TAU); paint(c, None, INK, 9)
    c.new_path(); c.arc(90, 98, 12, 0, TAU); paint(c, None, "#e6c15c", 4.5)
    ell(c, 90, 176, 48, 16); paint(c, "#150a18", None)


def musicbox(c, h, shut, lean):
    poly(c, [(38, 90), (142, 90), (134, 26), (46, 26)]); paint(c, h["dark"])
    poly(c, [(48, 84), (132, 84), (126, 34), (54, 34)]); paint(c, h["light"], INK, 2.4)
    # a tiny dancer turns inside
    c.save(); c.translate(90, 100); c.scale(1 - abs(lean) * .25, 1)
    ell(c, 0, -50, 8, 9); paint(c, "#fbe3cd", INK, 2.6)
    poly(c, [(0, -42), (24, -14), (-24, -14)]); paint(c, h["gem"], INK, 2.6)
    curve(c, (-7, -36), (-26, -44, -20, -66, 0, -72), (20, -66, 26, -44, 7, -36), close=False); paint(c, None, INK, 3)
    c.move_to(0, -14); c.line_to(0, 6); paint(c, None, INK, 4)
    c.restore()
    c.rectangle(34, 104, 112, 92); paint(c, grad(104, 196, h["cloak"], h["dark"]))
    c.rectangle(28, 96, 124, 16); paint(c, "#e6c15c")
    c.rectangle(28, 188, 124, 14); paint(c, "#e6c15c")
    poly(c, [(90, 124), (108, 150), (90, 176), (72, 150)]); paint(c, h["trim"], INK, 3)
    note(c, 88, 156, 1); paint(c, INK, None)
    c.move_to(150, 150); c.line_to(163, 150); c.line_to(163, 128); paint(c, None, INK, 9)
    c.move_to(150, 150); c.line_to(163, 150); c.line_to(163, 128); paint(c, None, "#e6c15c", 4.5)
    ell(c, 163, 124, 6.5, 6.5); paint(c, h["gem"], INK, 2.6)


def note(c, x, y, s):
    ell(c, x - 3 * s, y + 6 * s, 5.5 * s, 4.2 * s, -.3)
    c.new_sub_path(); c.rectangle(x + .6 * s, y - 14 * s, 2.6 * s, 20 * s)
    c.new_sub_path(); c.move_to(x + 1 * s, y - 14 * s); c.curve_to(x + 5 * s, y - 9 * s, x + 11 * s, y - 9 * s, x + 9 * s, y - 1 * s); c.curve_to(x + 8 * s, y - 5 * s, x + 4 * s, y - 6 * s, x + 1 * s, y - 7 * s); c.close_path()


def figures():
    for house, name in enumerate(("saffron", "juniper")):
        s, c = sheet(80 * 11, 100 * 4)
        for k in range(11):
            for f, lean in enumerate((0, 1, 0, -1)):
                c.save(); c.rectangle(k * 80, f * 100, 80, 100); c.clip()
                c.translate(k * 80 + 40, f * 100 + 97); c.scale(.43, .43); c.translate(-90, -206)
                # the number sits high, or the row in front would hide it
                figure(c, house, k, lean, badge=(150, 21)); c.restore()
        save(s, name)
        s, c = sheet(180 * 11, 220 * 2)
        for k in range(11):
            for r in range(2):
                c.save(); c.rectangle(k * 180, r * 220, 180, 220); c.clip(); c.translate(k * 180, r * 220)
                figure(c, house, k, 0, r == 1); c.restore()
        save(s, name + "_big")


# ---------------------------------------------------------------- small things

def minis():
    s, c = sheet(30 * 12, 90)
    for house in (0, 1):
        c.save(); c.translate(15, house * 30 + 14); c.scale(.34, .34); blank(c, HOUSES[house]); c.restore()
    for k in range(1, 9):
        c.save(); c.rectangle(k * 30, 60, 30, 30); c.clip()
        c.translate(k * 30 + 15, 60 + (20 if k in (2, 6) else 17 if k in (5, 8) else 15)); f = {2: .25, 6: .25, 4: .23, 5: .29}.get(k, .27)
        c.scale(f, f); MASKS[k](c); c.restore()
    grey = dict(cloak="#a58ab0", dark="#5b4168", light="#d9c6e0", trim="#f6eee2", gem="#c8372d")
    for k, d in ((9, lambda: hatch(c, grey, False)), (10, lambda: musicbox(c, grey, False, 0))):
        c.save(); c.translate(k * 30 + 15, 75); c.scale(.145, .145); c.translate(-90, -115); d(); c.restore()
    # the eye that marks a known mask
    c.save(); c.translate(11 * 30 + 15, 15)
    ell(c, 0, 0, 12, 12); paint(c, "#2c1833", "#f0cf86", 1.6)
    curve(c, (-9, 0), (-4, -7, 4, -7, 9, 0), (4, 7, -4, 7, -9, 0)); paint(c, "#fff7e6", None)
    ell(c, 0, 0, 3.4, 3.4); paint(c, INK, None)
    c.restore()
    save(s, "mini")


def marks():
    s, c = sheet(80 * 6, 68)
    def frame(i, col, a, line):
        c.rectangle(i * 80 + 3, 3, 74, 62); paint(c, col, None, a=a)
        c.rectangle(i * 80 + 3, 3, 74, 62); paint(c, None, line, 3)
    frame(0, "#ffe07a", .35, "#fff3c0")
    ell(c, 120, 36, 17, 11); paint(c, "#fff3c0", None, a=.45)
    ell(c, 120, 36, 10, 6.5); paint(c, "#fff3c0", "#6b3a1c", 2, a=.95)
    c.rectangle(163, 3, 74, 62); paint(c, None, "#2a0c10", 6)
    c.rectangle(163, 3, 74, 62); paint(c, None, "#ff5a4a", 3.4)
    c.rectangle(240, 0, 80, 68); paint(c, "#ffe9b0", None, a=.20)
    frame(4, "#7fd7ff", .35, "#c8f0ff")
    x = 400
    ell(c, x + 62, 15, 14, 14); paint(c, "#2c1833", "#f0cf86", 2)
    curve(c, (x + 52, 15), (x + 57, 7, x + 67, 7, x + 72, 15), (x + 67, 23, x + 57, 23, x + 52, 15)); paint(c, "#fff7e6", None)
    ell(c, x + 62, 15, 3.8, 3.8); paint(c, INK, None)
    save(s, "marks")


def effects():
    s, c = sheet(128, 160)
    for f in range(4):
        for house in (0, 1):
            h = HOUSES[house]
            c.save(); c.translate(f * 32 + 16, house * 32 + 16); c.rotate(f * .8); c.scale(1, (1, .55, .2, .6)[f])
            c.rectangle(-6, -4, 12, 8); paint(c, (h["cloak"], h["light"], h["trim"], h["gem"])[f], None); c.restore()
        star(c, f * 32 + 16, 80, 12 - f % 2 * 3, 4, .3, f * .4); paint(c, "#fff0a8", None)
        for dx, dy, r in ((-4, 2, 6), (4, 3, 5), (0, -4, 6)):
            ell(c, f * 32 + 16 + dx * (1 + f * .3), 112 + dy * (1 + f * .3), r + f * .8, r + f * .8); paint(c, "#efe2f2", None, a=.75 - f * .19)
        c.save(); c.translate(f * 32 + 14, 146); c.rotate((-.2, 0, .2, 0)[f]); note(c, 0, 0, .85); c.restore(); paint(c, "#ffe07a", None)
    save(s, "fx")
    s, c = sheet(640, 160)
    for house in (0, 1):
        for f in range(8):
            c.save(); c.translate(f * 80 + 40, house * 80 + 40); c.rotate(f * TAU / 8); c.scale(.8, .8); c.translate(0, -3); blank(c, HOUSES[house]); c.restore()
    save(s, "flying")


# ---------------------------------------------------------------- the ballroom

def drape(c, x, w, h, flip):
    c.save(); c.translate(x, 0); c.scale(-1 if flip else 1, 1)
    curve(c, (0, 0), (w, 0), (w * .9, h * .4, w * .4, h * .55, w * .28, h * .7), (w * .34, h * .85, w * .4, h * .95, w * .42, h), (0, h))
    paint(c, grad(0, h, "#8c2f4e", "#5b1a3a"), None)
    for i in range(1, 4):
        curve(c, (w * i / 4, 0), (w * i / 4.6, h * .4, w * i / 11, h * .55, w * i / 13, h * .7), close=False); paint(c, None, "#4a1230", 2.4)
    c.move_to(0, h * .69); c.line_to(w * .29, h * .69); paint(c, None, "#e6c15c", 4)
    c.restore()


def room():
    random.seed(12)
    s, c = sheet(1024, 768, True)
    c.set_source(grad(0, 768, "#2a1238", "#3a1a3f", "#1d0e26")); c.paint()
    # tall windows with the night behind them
    for i in range(7):
        x = 62 + i * 107
        c.new_path(); c.arc(x, 44, 32, math.pi, TAU); c.line_to(x + 32, 92); c.line_to(x - 32, 92); c.close_path()
        paint(c, grad(8, 92, "#14234f", "#3c5a94"), "#c99a4b", 3)
        for _ in range(6):
            ell(c, x + random.uniform(-26, 26), random.uniform(22, 70), .9, .9); paint(c, "#fff7d8", None)
        c.move_to(x, 13); c.line_to(x, 92); c.move_to(x - 32, 54); c.line_to(x + 32, 54); paint(c, None, "#c99a4b", 2)
    ell(c, 598, 36, 10, 10); paint(c, "#fff4cf", None); glow(c, 598, 36, 34, "#fff4cf", .4)
    # lamps between the windows
    for i in range(6):
        x = 115.5 + i * 107
        c.rectangle(x - 2, 46, 4, 26); paint(c, "#c99a4b", None)
        glow(c, x, 40, 40, "#ffcf70", .5); ell(c, x, 40, 5, 8); paint(c, "#fff3c0", None)
    # frame and floor
    c.rectangle(8, 78, 748, 640); paint(c, grad(78, 718, "#6d3b22", "#3c1c14"), INK, 3)
    c.rectangle(17, 87, 730, 622); paint(c, None, "#e0b45a", 3)
    for r in range(9):
        for q in range(9):
            x, y = 22 + q * 80, 92 + r * 68
            light = (q + r) % 2 == 0
            base = "#8d6a8c" if light else "#6c4a70"
            c.rectangle(x, y, 80, 68); paint(c, base, None)
            poly(c, [(x + 40, y + 5), (x + 75, y + 34), (x + 40, y + 63), (x + 5, y + 34)]); paint(c, "#9b799a" if light else "#775379", None)
            c.rectangle(x + .5, y + .5, 79, 67); paint(c, None, "#4d3152", 1)
    # home rows get a warm and a cool edge
    for y, k in ((92 + 6 * 68, "#f0a030"), (92 + 3 * 68, "#1f8a70")):
        c.rectangle(22, y - 1.5, 720, 3); paint(c, k, None, a=.8)
    # spotlights
    for q in (0, 4, 8):
        x, y = 22 + q * 80 + 40, 92 + 4 * 68 + 34
        c.save(); c.rectangle(x - 40, y - 34, 80, 68); c.clip()
        glow(c, x, y, 62, "#fff2b0", .75); c.restore()
        ell(c, x, y, 36, 29); paint(c, "#fff6cc", "#ffe07a", 2.5, a=.7)
        star(c, x, y, 13, 4, .4); paint(c, "#d99a2c", None, a=.8)
    # fountains
    for q in (2, 6):
        x, y = 22 + q * 80 + 40, 92 + 4 * 68 + 34
        ell(c, x, y + 13, 37, 18); paint(c, "#d8cfe2")
        ell(c, x, y + 9, 31, 13); paint(c, "#5fb7d8", INK, 2.4)
        c.rectangle(x - 5, y - 22, 10, 32); paint(c, "#d8cfe2", INK, 2.6)
        ell(c, x, y - 20, 19, 7); paint(c, "#d8cfe2", INK, 2.6)
        for sx in (-1, 1):
            for w in (15, 23):
                curve(c, (x, y - 34), (x + sx * w * .8, y - 46, x + sx * w, y - 20, x + sx * w, y + 7), close=False); paint(c, None, "#c8f0ff", 2.4, a=.9)
        ell(c, x, y - 35, 4, 4); paint(c, "#ffffff", None)
    # panel
    def rounded(x, y, w, h, r):
        c.new_path()
        for ax, ay, a in ((x + w - r, y + r, -1), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2)):
            c.arc(ax, ay, r, a * math.pi / 2, (a + 1) * math.pi / 2)
        c.close_path()
    rounded(762, 10, 252, 748, 12); paint(c, "#2c1833", "#c99a4b", 2.5)
    rounded(772, 86, 232, 332, 8); paint(c, "#1c0e22", None)
    save(s, "back")


def stage():
    s, c = sheet(560, 336, True)
    c.set_source(grad(0, 336, "#3a1540", "#5c2450")); c.paint()
    for i in range(9):
        x = 40 + i * 60
        poly(c, [(x, 0), (x + 30, 0), (x + 30, 240), (x, 240)]); paint(c, "#45194a", None, a=.6)
    c.rectangle(0, 238, 560, 98); paint(c, grad(238, 336, "#a5683a", "#6b3a20"), None)
    for x in range(-10, 12):
        c.move_to(280 + x * 34, 238); c.line_to(280 + x * 62, 336)
    paint(c, None, "#5a2f1a", 2)
    for x in (137, 423):
        poly(c, [(x - 16, 0), (x + 16, 0), (x + 92, 262), (x - 92, 262)]); paint(c, "#fff2b0", None, a=.13)
        ell(c, x, 262, 92, 19); paint(c, "#fff2b0", None, a=.35)
    drape(c, 0, 120, 300, False); drape(c, 560, 120, 300, True)
    for i in range(8):
        c.new_path(); c.arc(35 + i * 70, 0, 35, 0, math.pi); c.close_path(); paint(c, grad(0, 36, "#8c2f4e", "#a83a5c"), "#e6c15c", 3)
    c.rectangle(0, 290, 560, 46); paint(c, "#1c0e22", None, a=.82)
    save(s, "stage")


if __name__ == "__main__":
    figures(); minis(); marks(); effects(); room(); stage()
