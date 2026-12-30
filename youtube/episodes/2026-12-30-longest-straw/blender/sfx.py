"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav>     Event times match blender/scenes.py.
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
DUR = [3.5, 3.9, 3.0, 3.1, 2.8, 2.7, 7.4, 3.0]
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


def bubbles(at, ln, rate, g=0.16, lo=350, hi=1100):
    """Water glugs: short sine blips that slide up in pitch."""
    for t0 in np.sort(rng.uniform(0, ln, int(rate * ln))):
        d = rng.uniform(0.04, 0.10)
        t = np.arange(int(d * SR)) / SR
        f0 = rng.uniform(lo, hi)
        add(at + t0, np.sin(2 * np.pi * (f0 * t + f0 * 3.0 * t ** 2)) * np.sin(np.pi * t / d) ** 2, g * rng.uniform(0.4, 1))


def rise(at, ln, f0, f1, g=0.10):
    """Water climbing a tube: a narrow gurgling tone that rises, plus soft flow noise."""
    n = int(ln * SR)
    u = np.linspace(0, 1, n)
    ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u) / SR
    w = np.minimum(1, np.minimum(u, 1 - u) / 0.08)
    add(at, np.sin(ph) * (0.7 + 0.3 * np.sin(2 * np.pi * 13 * u * ln)) * w, g)
    add(at, noise(ln, 500, 2600) * w, g * 0.8)
    bubbles(at, ln, 9, g)


def thump(at, g=0.5, f=85):
    """Soft knock when the water stops."""
    t = np.arange(int(0.3 * SR)) / SR
    add(at, np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.004) * np.exp(-t / 0.07), g)


def pump(at, ln, g=0.12):
    n = int(ln * SR)
    t = np.arange(n) / SR
    w = np.minimum(1, np.minimum(t, ln - t) / 0.12)
    add(at, (np.sin(2 * np.pi * 63 * t) + 0.5 * np.sin(2 * np.pi * 126 * t) + 0.4 * noise(ln, 200, 1500)) * w, g)


rise(0.0, 1.1, 260, 420)
whoosh(0.25, 1.6, 0.5)
shimmer(1.9, 0.14)
whoosh(T[1] + 1.6, 0.5, 0.4)
thump(T[1] + 2.08, 0.4)
rise(T[1] + 2.1, 1.6, 240, 620)
rise(T[2], 1.6, 240, 520)
thump(T[2] + 1.58)
pump(T[3] + 0.05, 2.6)
rise(T[3] + 0.15, 1.4, 520, 700, 0.07)
thump(T[3] + 1.55, 0.6)
bubbles(T[4], 2.8, 34, 0.22, 250, 1300)
add(T[4], noise(2.8, 300, 3000) * np.minimum(1, np.linspace(0.2, 4, int(2.8 * SR))), 0.05)
add(T[5], noise(2.7, 250, 900) * (0.6 + 0.4 * np.sin(np.linspace(0, 9, int(2.7 * SR)))), 0.16)  # wind
rise(T[5], 1.35, 240, 380, 0.07)
thump(T[5] + 1.32)
whoosh(T[6], 2.6, 0.45, 150, 2500)
rise(T[6] + 0.3, 2.5, 220, 900, 0.07)
shimmer(T[6] + 2.8, 0.22)
bubbles(T[6] + 3.6, 3.4, 5, 0.06, 900, 1900)
add(T[6] + 3.4, noise(4.0, 300, 1100) * np.sin(np.linspace(0, np.pi, 4 * SR)), 0.08)
whoosh(T[7] + 0.1, 2.0, 0.35)
rise(T[7] + 0.2, 2.2, 700, 240, 0.06)
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
