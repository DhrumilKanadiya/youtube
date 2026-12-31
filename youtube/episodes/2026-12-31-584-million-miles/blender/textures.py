"""Textures for the 584-million-miles Short (numpy only).

Usage: python3 textures.py <out_dir> <path/to/bmng.jpg>
earth.jpg is NASA Blue Marble (public domain), the copy shipped in the basemap-data Python package.
clouds.jpg and the spiral galaxy are procedural illustrations, not real images.
"""
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

OUT = sys.argv[1]
W, H = 4096, 2048


def fnoise(seed, lo, hi, slope=1.6, stretch=1.0, w=W, h=H):
    """Seamless noise: random phases band-passed in frequency. stretch > 1 elongates it along longitude."""
    rng = np.random.default_rng(seed)
    fy = np.fft.fftfreq(h)[:, None] * h
    fx = np.fft.rfftfreq(w)[None, :] * w
    r = np.hypot(fx * stretch / 2, fy) + 1e-6
    amp = r ** -slope * (r > lo) * np.exp(-(r / hi) ** 2)
    n = np.fft.irfft2(amp * np.exp(2j * np.pi * rng.random(amp.shape)), s=(h, w))
    return (n / n.std()).astype(np.float32)


def clouds():
    a = fnoise(71, 3, 700, 1.45, 1.6)
    psi = fnoise(72, 4, 60, 2.4, 1.4)
    dy, dx = np.gradient(psi)
    s = 15 / np.hypot(dx, dy).std()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for _ in range(3):
        a = map_coordinates(a, [np.clip(yy - dx * s, 0, H - 1), (xx + dy * s) % W], order=1, mode="grid-wrap")
    a = gaussian_filter(a, 1.6) + 0.12 * fnoise(73, 60, 800, 0.8, 1.6)
    lat = np.linspace(90, -90, H)[:, None]
    belt = 0.35 * np.exp(-((lat - 5) / 8) ** 2) + 0.45 * np.exp(-((np.abs(lat) - 55) / 16) ** 2) \
        - 0.35 * np.exp(-((np.abs(lat) - 24) / 9) ** 2)
    c = np.clip((a * 0.5 + belt - 0.12) * 0.95, 0, 1) ** 0.9
    Image.fromarray((c * 255).astype(np.uint8)).save(f"{OUT}/clouds.jpg", quality=95)


ARMS, PITCH = 4, 0.23


def arm(r, th):
    """0..1 closeness to a trailing spiral arm (two strong arms, two weaker). The Sun's orbit runs clockwise."""
    ph = th - np.log(np.maximum(r, 1e-3)) / PITCH
    strong = np.exp((np.cos(2 * ph) - 1) / 0.28)
    weak = 0.55 * np.exp((np.cos(2 * ph + np.pi) - 1) / 0.20)
    return strong + weak


def galaxy():
    n = 2048
    y, x = np.mgrid[1:-1:n * 1j, -1:1:n * 1j].astype(np.float32) * 3
    n1, n2, n3 = (fnoise(s, lo, hi, sl, 2, n, n) for s, lo, hi, sl in ((5, 4, 300, 1.3), (6, 8, 500, 1.1), (7, 3, 60, 1.6)))
    r = np.hypot(x, y) * (1 + 0.035 * n3)
    th = np.arctan2(y, x) + 0.07 * n3
    a = arm(r, th)
    disc = np.exp(-r / 0.95) * np.clip((2.95 - r) / 0.7, 0, 1)
    dust = np.clip(arm(r * 1.07, th) * (0.65 + 0.35 * n2), 0, 1) * np.clip((r - 0.35) / 0.5, 0, 1)
    gas = np.clip(0.75 + 0.35 * n1, 0.05, None)
    # central bar
    c, s = np.cos(0.7), np.sin(0.7)
    bar = np.exp(-((x * c + y * s) / 0.50) ** 2 - ((-x * s + y * c) / 0.17) ** 2)
    col = np.zeros((n, n, 3), np.float32)
    col += (disc * 0.55)[..., None] * np.array([0.85, 0.62, 0.50])
    col += (disc ** 0.75 * a * gas * 0.85)[..., None] * np.array([0.36, 0.50, 1.0])
    hii = np.clip(n2 - 1.5, 0, 1) * a * disc ** 0.7 * np.clip((r - 0.5) / 0.4, 0, 1)
    col += (hii * 1.5)[..., None] * np.array([1.0, 0.25, 0.42])
    col += (bar * 0.9 + np.exp(-(r / 0.26) ** 2) * 0.9)[..., None] * np.array([1.0, 0.74, 0.45])
    col *= (1 - 0.72 * dust)[..., None]
    col = col / (1 + 0.35 * col)
    Image.fromarray((np.clip(col, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).save(f"{OUT}/galaxy.png")
    # separate stars, denser on the arms
    rng = np.random.default_rng(4)
    m = 60000
    r, th = rng.exponential(0.95, m), rng.uniform(0, 2 * np.pi, m)
    keep = (r < 2.95) & (r > 0.25) & (rng.random(m) < 0.10 + 0.9 * arm(r, th))
    r, th = r[keep][:15000], th[keep][:15000]
    k = rng.choice(3, len(r), p=[0.62, 0.30, 0.08])
    s = 0.0030 * (0.5 + np.minimum(rng.pareto(2.5, len(r)), 2.5))
    np.save(f"{OUT}/stars.npy", np.stack([r * np.cos(th), r * np.sin(th), rng.normal(0, 0.035, len(r)), s, k], 1))


if __name__ == "__main__":
    clouds()
    galaxy()
    Image.open(sys.argv[2]).convert("RGB").save(f"{OUT}/earth.jpg", quality=95)
