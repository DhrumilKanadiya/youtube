"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav>     Event times match blender/scenes.py.
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
DUR = [5.45, 4.6, 3.0, 3.1, 4.2, 3.3, 4.85, 4.6]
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
    """Soft knock when the water stops."""
    t = np.arange(int(0.3 * SR)) / SR
    add(at, np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.004) * np.exp(-t / 0.07), g)


def hum(at, ln, f0, f1, g=0.10):
    """Deep flying drone that slides from f0 to f1."""
    n = int(ln * SR)
    u = np.linspace(0, 1, n)
    ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u) / SR
    w = np.minimum(1, np.minimum(u, 1 - u) / 0.08)
    add(at, (np.sin(ph) + 0.5 * np.sin(1.503 * ph) + 0.3 * np.sin(2.01 * ph)) * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * u * ln)) * w, g)


def wind(at, ln, lo, hi, g):
    x = noise(ln, lo, hi)
    u = np.linspace(0, 1, len(x))
    add(at, x * np.minimum(1, np.minimum(u, 1 - u) / 0.1) * (0.75 + 0.25 * np.sin(9 * u)), g)


wind(0.0, DUR[0], 200, 1600, 0.20)
hum(0.0, DUR[0], 62, 74)
for k in range(5):
    whoosh(0.1 + k * 1.0, 0.8, 0.22, 500, 5000)
shimmer(3.95, 0.14)
hum(T[1], DUR[1], 55, 55, 0.08)
for k in range(4):
    whoosh(T[1] + 0.2 + k * 1.05, 0.9, 0.16, 300, 2200)
thump(T[1] + 3.0, 0.4)
whoosh(T[2], 2.6, 0.45, 150, 2500)
hum(T[2], DUR[2], 60, 110, 0.12)
whoosh(T[3] + 0.25, 1.9, 0.45, 400, 5000)
hum(T[3] + 0.25, 2.0, 110, 220, 0.08)
thump(T[3] + 2.15, 0.6)
shimmer(T[3] + 2.15, 0.16)
hum(T[4], DUR[4], 41, 49, 0.15)
shimmer(T[4] + 0.2, 0.12)
shimmer(T[4] + 2.6, 0.12)
whoosh(T[5], 3.0, 0.4, 200, 2600)
hum(T[5], DUR[5], 70, 52, 0.12)
wind(T[6], DUR[6], 250, 900, 0.17)
thump(T[6] + 0.12, 0.8, 52)
thump(T[6] + 1.6, 0.5, 48)
thump(T[6] + 3.0, 0.35, 46)
wind(T[7], DUR[7], 200, 1600, 0.20)
hum(T[7], DUR[7], 74, 62)
for k in range(4):
    whoosh(T[7] + 0.2 + k * 1.0, 0.8, 0.22, 500, 5000)
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
