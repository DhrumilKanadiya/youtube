"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav>     Event times match blender/scenes.py.
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
DUR = [4.3, 3.25, 2.85, 2.8, 5.35, 4.4, 5.8, 2.1]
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


hum(0, DUR[0], 48, 52, 0.12)
thump(0.05, 0.7, 60)
creak(0.15, 0.7, 120, 0.30)
creak(1.9, 0.6, 140, 0.24)
creak(3.2, 0.7, 110, 0.24)
whoosh(T[1] - 0.25, 0.7, 0.35)
hum(T[1], DUR[1], 72, 60, 0.08)
shimmer(T[1] + 0.7, 0.14)
whoosh(T[2] - 0.2, 0.5, 0.25)
ping(T[2] + 0.12)
ping(T[2] + 1.35, 2650, 0.09)
whoosh(T[3] + 0.1, 2.0, 0.45, 300, 5000)
hum(T[3], 2.4, 60, 150, 0.12)
thump(T[3] + 2.2, 0.6)
shimmer(T[3] + 2.2, 0.15)
whoosh(T[4] + 0.0, 1.2, 0.25, 200, 2200)
thump(T[4] + 0.5, 0.45, 110)
thump(T[4] + 3.55, 0.45, 95)
hum(T[5], DUR[5], 62, 40, 0.14)
creak(T[5] + 0.9, 1.0, 130, 0.30)
creak(T[5] + 2.1, 1.1, 110, 0.32)
creak(T[5] + 3.3, 0.7, 95, 0.22)
wind(T[6], 1.5, 300, 1200, 0.08)
whoosh(T[6] + 1.3, 2.1, 0.40, 150, 2500)
thump(T[6] + 3.45, 0.4, 70)
shimmer(T[6] + 3.45, 0.14)
wind(T[6] + 3.3, 2.5, 200, 900, 0.10)
creak(T[7] + 0.05, 0.7, 105, 0.34)
whoosh(T[7] + 0.5, 1.4, 0.30, 150, 2200)
hum(T[7], DUR[7], 56, 48, 0.12)
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
