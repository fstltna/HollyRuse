#!/usr/bin/env python3
"""Synthesises every sound used by HollyRuse.  Needs: pip install numpy"""
import os, wave
import numpy as np

R = 22050
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sfx")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(12)


def T(s): return np.arange(int(round(R * s))) / R
def noise(s, k=1): return np.convolve(rng.uniform(-1, 1, len(T(s))), np.ones(k) / k ** .5, "same")
def tone(f, s, d, h=(1,)): return sum(a * np.sin(2 * np.pi * f * (i + 1) * T(s)) for i, a in enumerate(h)) * np.exp(-T(s) * d)
def sweep(a, b, s, d=0): return np.sin(2 * np.pi * np.cumsum(a * (b / a) ** (T(s) / s)) / R) * np.exp(-T(s) * d)
def tine(f, s=.9): return tone(f, s, 5, (1, .12, .3, .05)) + .25 * tone(f * 5.4, s, 22)   # music box


def mix(*parts):
    y = np.zeros(max(int(o * R) + len(x) for o, x in parts))
    for o, x in parts:
        i = int(o * R)
        y[i:i + len(x)] += x
    return y


def save(name, y, volume):
    y = y / np.abs(y).max() * volume
    n = min(200, len(y))
    y[-n:] *= np.linspace(1, 0, n)
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
        w.writeframes((y * 32767).astype("<i2").tobytes())


hit = lambda s, k, d: noise(s, k) * np.exp(-T(s) * d)
save("step", mix((0, hit(.07, 14, 70)), (.11, hit(.07, 18, 70) * .7)), .28)
save("leap", mix((0, sweep(260, 820, .26, 3)), (.34, hit(.08, 16, 50) * .8)), .4)
save("place", mix((0, tone(240, .12, 34, (1, .4))), (0, hit(.03, 6, 200))), .45)
save("click", tone(940, .05, 60), .22)
save("drum", mix(*[(i * .042, hit(.09, 3, 48) * (.3 + i * .05)) for i in range(14)]), .4)
save("reveal", mix((0, noise(.35, 3) * np.sin(np.linspace(0, np.pi, len(T(.35)))) ** 2 * .5), (.12, tone(784, .6, 6, (1, .5, .3))), (.12, tone(1175, .6, 6, (1, .4)))), .5)
save("beaten", mix((0, sweep(420, 90, .45, 4)), (.02, hit(.3, 10, 14) * .6)), .55)
save("trap", mix((0, sweep(170, 300, .22, 1) * np.sign(np.sin(2 * np.pi * 31 * T(.22))) * .35), (.22, sweep(900, 110, .5, 2) * .5), (.7, hit(.35, 26, 12)), (.7, sweep(110, 45, .35, 9))), .6)
save("peek", mix(*[(i * .09, tine(f, .5)) for i, f in enumerate((1319, 1245, 1480))]), .35)
save("fox", mix(*[(i * .07, tone(f, .18, 16, (1, .5, .3))) for i, f in enumerate((587, 740, 698, 880, 831, 1175))]), .45)
save("win", mix(*[(o * .17, tine(f, 1.3)) for o, f in ((0, 698), (1, 880), (2, 1047), (3, 932), (4, 1175), (5, 1047), (6, 1397), (6, 880), (6, 698))]), .6)
save("draw", mix((0, tine(880, .9)), (.3, tine(784, .9)), (.65, tine(659, 1.3))), .45)
