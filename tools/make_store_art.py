#!/usr/bin/env python3
"""Draws the snap icon and the banner of HollyRuse.  Needs: pip install cairocffi"""
import math, os
import cairocffi as cairo
from make_art import HOUSES, blank, drape, figure, glow, grad, paint, sheet, star, rgb

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# icon: one mask, half Saffron and half Juniper
s, c = sheet(256, 256)
c.new_path()
for x, y, a in ((208, 48, -1), (208, 208, 0), (48, 208, 1), (48, 48, 2)):
    c.arc(x, y, 40, a * math.pi / 2, (a + 1) * math.pi / 2)
c.close_path(); paint(c, grad(8, 248, "#5c2450", "#2a1238"), "#e6c15c", 7)
for house, x in ((0, 0), (1, 128)):
    c.save(); c.rectangle(x, 0, 128, 256); c.clip()
    glow(c, 128, 122, 116, HOUSES[house]["cloak"], .75)
    c.translate(128, 120); c.scale(2.35, 2.35); blank(c, HOUSES[house]); c.restore()
s.write_to_png(os.path.join(ROOT, "snap", "gui", "hollyruse.png"))
s.write_to_png(os.path.join(ROOT, "gfx", "icon.png"))

# banner
W, H = 1920, 640
s, c = sheet(W, H, True)
c.set_source(grad(0, H, "#2a1238", "#5c2450")); c.paint()
c.rectangle(0, 500, W, 140); paint(c, grad(500, 640, "#a5683a", "#5a2f1a"), None)
for x in (300, 560, 1360, 1620):
    c.new_path(); c.move_to(x - 40, 0); c.line_to(x + 40, 0); c.line_to(x + 170, 560); c.line_to(x - 170, 560); c.close_path()
    paint(c, "#fff2b0", None, a=.09)
drape(c, 0, 260, H, False); drape(c, W, 260, H, True)
for house, k, x, f in ((0, 8, 210, 1.7), (0, 1, 440, 1.5), (1, 0, 1210, 1.5), (1, 5, 1440, 1.7)):
    c.save(); c.translate(x, 590 - 206 * f); c.scale(f, f); figure(c, house, k); c.restore()
c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
for txt, size, y, col in (("HollyRuse", 150, 170, "#f0cf86"), ("A masked ball of bluff and nerve", 42, 235, "#f6eee2")):
    c.set_font_size(size); e = c.text_extents(txt); c.move_to(W / 2 - e[2] / 2 - e[0], y)
    c.text_path(txt); paint(c, col, "#1c0e22", 7 if size > 99 else 0.1)
    c.move_to(W / 2 - e[2] / 2 - e[0], y); c.set_source_rgb(*rgb(col)); c.show_text(txt)
for x, y, r in ((820, 330, 20), (960, 300, 28), (1090, 345, 18), (905, 420, 14), (1020, 430, 18)):
    star(c, x, y, r, 4, .3); paint(c, "#ffe07a", None, a=.9)
s.write_to_png(os.path.join(ROOT, "hollyruse-banner.png"))
