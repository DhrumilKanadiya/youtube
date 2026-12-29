"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav>     Event times match blender/scenes.py.
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
DUR = [3.3, 8.0, 3.2, 2.9, 2.4, 3.7, 3.9, 6.9]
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


def fold(at, ln, g=0.35, low=1500):
    """Paper rustle that swells as the sheet turns, then a soft pat as it lands."""
    x = noise(ln, low, 9000) * np.repeat(rng.uniform(0.25, 1, int(ln * 90) + 1), SR // 90 + 1)[:int(ln * SR)]
    add(at, x * np.sin(np.pi * np.linspace(0, 1, len(x))) ** 2, g)
    t = np.arange(int(0.16 * SR)) / SR
    add(at + ln * 0.93, np.sin(2 * np.pi * 120 * t) * np.exp(-t / 0.03) + 0.5 * noise(0.16, 400, 4000) * np.exp(-t / 0.012), g * 1.2)


def whoosh(at, ln, g=0.45, lo=200, hi=3500):
    x = noise(ln, lo, hi)
    u = np.linspace(0, 1, len(x))
    add(at, x * u ** 1.5 * np.minimum(1, (1 - u) / 0.25), g)


def boing(at, f=150, g=0.55):
    """Low rising thump each time the stack doubles."""
    t = np.arange(int(0.45 * SR)) / SR
    add(at, np.sin(2 * np.pi * (f * t + 60 * t ** 2)) * np.minimum(1, t / 0.004) * np.exp(-t / 0.11), g)
    whoosh(at, 0.25, g * 0.4, 500, 5000)


def shimmer(at, g=0.18):
    t = np.arange(int(1.2 * SR)) / SR
    add(at, sum(np.sin(2 * np.pi * f * t) for f in (1568, 2093, 3136)) / 3 * np.minimum(1, t / 0.02) * np.exp(-t / 0.3), g)


for a, l in ((0.0, 0.40), (0.44, 0.42), (0.90, 0.32), (1.24, 0.2), (1.46, 0.16)):
    fold(a, l)
whoosh(1.62, 0.95, 0.6)
shimmer(2.5)
for i, (a, l) in enumerate(((0.15, 0.70), (0.90, 0.60), (1.55, 0.50), (2.10, 0.42), (2.56, 0.36), (2.96, 0.32), (3.32, 0.32))):
    fold(T[1] + a, l, 0.3 + 0.02 * i, 1500 - 150 * i)
for a in (5.05, 5.75, 6.5):  # strained creak while fold eight fails
    t = np.arange(int(0.6 * SR)) / SR
    add(T[1] + a, np.sign(np.sin(2 * np.pi * (38 * t + 14 * t ** 2))) * noise(0.6, 300, 1600) * np.sin(np.pi * t / 0.6), 0.22)
for j, st, f0 in ((2, (0.75, 1.15, 1.55), 130), (3, (0.12, 0.52, 0.95), 100), (4, (0.05, 0.5, 0.95), 90)):
    for i, s in enumerate(st):
        boing(T[j] + s, f0 * 1.19 ** i)
whoosh(T[5], 1.1, 0.4)
boing(T[6] + 0.30, 70, 0.9)
whoosh(T[6] + 0.30, 0.8, 0.6)
shimmer(T[6] + 1.05, 0.22)
shimmer(T[7] + 0.45, 0.16)
for a, l in ((1.65, 0.50), (2.18, 0.42), (2.62, 0.36), (3.0, 0.32), (3.34, 0.30)):
    fold(T[7] + a, l, 0.28, 900)
fold(T[8] - 0.24, 0.24, 0.2)
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
