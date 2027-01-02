"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav>     Event times match blender/scenes.py.
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
DUR = [3.3, 4.6, 2.9, 3.7, 5.6, 3.1, 4.85, 4.1]
T = np.concatenate([[0], np.cumsum(DUR)])
rng = np.random.default_rng(7)
out = np.zeros(int(T[-1] * SR))


def noise(dur, lo, hi):
    n = int(dur * SR)
    f = np.fft.rfft(rng.normal(size=n))
    k = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(f * ((k > lo) & (k < hi)), n)
    return x / np.abs(x).max()


def add(at, x, g):
    i = int(at * SR)
    x = x[:max(0, len(out) - i)]
    out[i:i + len(x)] += g * x


def whoosh(at, ln, g=0.45, lo=200, hi=3500):
    x = noise(ln, lo, hi)
    u = np.linspace(0, 1, len(x))
    add(at, x * u ** 1.5 * np.minimum(1, (1 - u) / 0.25), g)


def shimmer(at, g=0.18):
    t = np.arange(int(1.2 * SR)) / SR
    add(at, sum(np.sin(2 * np.pi * f * t) for f in (1568, 2093, 3136)) / 3 * np.minimum(1, t / 0.02) * np.exp(-t / 0.3), g)


def thump(at, g=0.5, f=85):
    """Soft knock."""
    t = np.arange(int(0.3 * SR)) / SR
    add(at, np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.004) * np.exp(-t / 0.07), g)


def hum(at, ln, f0, f1, g=0.10):
    """Low drone that slides from f0 to f1."""
    n = int(ln * SR)
    u = np.linspace(0, 1, n)
    ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u) / SR
    w = np.minimum(1, np.minimum(u, 1 - u) / 0.08)
    add(at, (np.sin(ph) + 0.5 * np.sin(1.503 * ph) + 0.3 * np.sin(2.01 * ph)) * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * u * ln)) * w, g)


def wind(at, ln, lo, hi, g):
    x = noise(ln, lo, hi)
    u = np.linspace(0, 1, len(x))
    add(at, x * np.minimum(1, np.minimum(u, 1 - u) / 0.1) * (0.75 + 0.25 * np.sin(9 * u)), g)


def creak(at, ln=0.55, f=150, g=0.25):
    """Rope under tension: a run of tiny slips that speeds up and slows down."""
    t = np.arange(int(ln * SR)) / SR
    u = t / ln
    ph = np.cumsum(26 + 46 * np.sin(np.pi * u)) / SR
    k = np.exp(-(ph % 1) * 9)
    body = np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 2.31 * t) + 0.3 * np.sin(2 * np.pi * f * 4.1 * t)
    add(at, k * body * np.sin(np.pi * u) ** 0.7, g)


def ping(at, f=2400, g=0.15):
    """Small coin ring."""
    t = np.arange(int(1.1 * SR)) / SR
    add(at, sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 5), (1.52, 0.6, 7), (2.43, 0.4, 11))), g)


def click(at, g=0.4, f=1900):
    """Small metal tick: a pin dropping into place."""
    t = np.arange(int(0.09 * SR)) / SR
    x = noise(0.09, 1500, 9000) * np.exp(-t / 0.004) + 0.5 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.014)
    add(at, x, g)


def clunk(at, g=0.55):
    """Lock turning over."""
    thump(at, g, 120)
    click(at, g * 0.7, 900)
    click(at + 0.05, g * 0.4, 1300)


def scrape(at, ln, g=0.12):
    x = noise(ln, 2500, 9000)
    u = np.linspace(0, 1, len(x))
    add(at, x * np.sin(np.pi * u) ** 0.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * u * ln)), g)


hum(0, DUR[0], 48, 52, 0.10)
scrape(0.1, 1.35, 0.14)
for q in range(5):
    click(0.55 + 0.15 * q, 0.30, 1700 + 120 * q)
clunk(2.45, 0.7)
whoosh(T[1] - 0.25, 0.6, 0.30)
hum(T[1], DUR[1], 62, 70, 0.08)
for q in range(5):
    ping(T[1] + 1.05 + 0.30 * q, 1500 + 130 * q, 0.07)
    click(T[1] + 1.30 + 0.30 * q, 0.25, 1700 + 120 * q)
whoosh(T[2] - 0.2, 0.5, 0.22)
scrape(T[2], 1.35, 0.14)
for q in range(8):
    click(T[2] + 0.25 + 0.13 * q, 0.26, 1600 + 90 * (q % 5))
shimmer(T[2] + 1.4, 0.18)
clunk(T[3] + 0.75, 0.7)
s4 = T[3] + 1.05
for q in range(3):
    thump(s4 + 0.55 + 0.75 * q, 0.55, 70)
    click(s4 + 0.57 + 0.75 * q, 0.4, 700)
whoosh(T[4] + 0.2, 4.6, 0.38, 200, 3000)
for q in range(26):
    ping(T[4] + 0.8 + 0.17 * q, 1900 + 1500 * rng.random(), 0.035 + 0.03 * rng.random())
whoosh(T[5] - 0.1, 2.6, 0.30, 120, 1400)
wind(T[5], DUR[5], 200, 900, 0.09)
wind(T[6], DUR[6], 200, 900, 0.07)
shimmer(T[6] + 0.95, 0.20)
shimmer(T[6] + 2.2, 0.20)
hum(T[6], DUR[6], 52, 58, 0.09)
wind(T[7], 1.7, 200, 900, 0.08)
whoosh(T[7] + 1.2, 0.6, 0.30)
hum(T[7] + 1.7, 2.4, 50, 48, 0.10)
shimmer(T[7] + 1.9, 0.10)
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
