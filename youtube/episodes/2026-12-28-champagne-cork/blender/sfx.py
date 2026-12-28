"""Original sound effects made from filtered noise and sine waves (no samples, no music).

Usage: python3 sfx.py <out.wav> <start time of each scene, s1..s8 and loop>
"""
import sys

import numpy as np
import soundfile as sf

SR = 48000
T = [float(x) for x in sys.argv[2:]]
rng = np.random.default_rng(7)
out = np.zeros(int((T[-1] + 0.4) * SR))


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


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / attack) * np.exp(-t / decay)


def pop(at, g=0.9):
    t = np.arange(int(0.25 * SR)) / SR
    add(at, np.sin(2 * np.pi * (190 * t + 9 * np.exp(-t / 0.018))) * env(len(t), 0.001, 0.045), g)
    x = noise(0.12, 500, 5000)
    add(at, x * env(len(x), 0.0005, 0.012), g * 0.8)


def hiss(at, dur, g, lo=2500, hi=11000, attack=0.05):
    x = noise(dur, lo, hi)
    fade = np.minimum(1, (len(x) - np.arange(len(x))) / (0.25 * SR))
    add(at, x * np.minimum(1, np.arange(len(x)) / (attack * SR)) * fade, g)


pop(T[0])
hiss(T[0] + 0.02, T[1] - T[0], 0.16)
hiss(T[2], T[3] - T[2], 0.16, 300, 2200, 1.4)        # rushing air
hiss(T[3] + 0.5, T[4] - T[3] - 0.5, 0.24, 1200, 9000, 0.9)
t = np.arange(int(0.9 * SR)) / SR                    # low thump for the shock wave
add(T[4] + 0.35, np.sin(2 * np.pi * (52 * t + 3 * np.exp(-t / 0.05))) * env(len(t), 0.004, 0.22), 0.8)
hiss(T[4], T[5] - T[4], 0.13)
hiss(T[5], T[6] - T[5], 0.13, 4000, 14000)
x = noise(0.42, 400, 4000)
add(T[6], x * np.linspace(0, 1, len(x)) ** 2, 0.45)  # cork streaks in and stops
pop(T[6] + 0.42, 0.35)
hiss(T[7] + 3.6, 1.6, 0.20, 3000, 12000, 0.3)        # soft sigh of a safe opening
sf.write(sys.argv[1], np.clip(out, -1, 1), SR)
