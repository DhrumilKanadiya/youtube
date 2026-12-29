"""Textures for the space shots. Usage: python3 textures.py <out_dir> <path/to/bmng.jpg>
Earth is NASA Blue Marble (public domain, from the basemap-data package). Clouds and the Moon's surface are
generated here as illustrations: they are not real maps."""
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

OUT, SRC = sys.argv[1:3]
W, H = 4096, 2048


def fnoise(seed, lo, hi, slope, w=W, h=H):
    """Seamless band-limited noise with unit spread."""
    rng = np.random.default_rng(seed)
    r = np.hypot(np.fft.rfftfreq(w)[None] * w / 2, np.fft.fftfreq(h)[:, None] * h) + 1e-6
    a = r ** -slope * (r > lo) * np.exp(-(r / hi) ** 2)
    n = np.fft.irfft2(a * np.exp(2j * np.pi * rng.random(a.shape)), s=(h, w))
    return (n / n.std()).astype(np.float32)


def save(a, name):
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/{name}", quality=95)


def clouds():
    a = fnoise(71, 3, 700, 1.45)
    dy, dx = np.gradient(fnoise(72, 4, 60, 2.4))
    s = 15 / np.hypot(dx, dy).std()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for _ in range(3):
        a = map_coordinates(a, [np.clip(yy - dx * s, 0, H - 1), (xx + dy * s) % W], order=1, mode="grid-wrap")
    a = gaussian_filter(a, 1.6) + 0.12 * fnoise(73, 60, 800, 0.8)
    lat = np.linspace(90, -90, H)[:, None]
    belt = 0.35 * np.exp(-((lat - 5) / 8) ** 2) + 0.45 * np.exp(-((np.abs(lat) - 55) / 16) ** 2) \
        - 0.35 * np.exp(-((np.abs(lat) - 24) / 9) ** 2)
    save(np.clip((a * 0.5 + belt - 0.12) * 0.95, 0, 1) ** 0.9, "clouds.jpg")


def moon():
    """Grey highlands, darker seas and craters with bright rims."""
    sea = gaussian_filter(1 / (1 + np.exp(-4 * (fnoise(81, 1, 12, 1.6) + 0.15 * fnoise(82, 12, 120, 1.2) - 0.35))), 2)
    g = 0.66 - 0.30 * sea + 0.035 * fnoise(83, 8, 500, 0.9)
    rng = np.random.default_rng(9)
    for i in range(2600):
        la = np.degrees(np.arcsin(rng.uniform(-0.97, 0.97)))
        r = min(3 + rng.pareto(1.7) * 5, 75)
        c, cy, cx = np.cos(np.radians(la)), int((90 - la) / 180 * H), int(rng.integers(0, W))
        hx, hy = int(1.7 * r / c) + 2, int(1.7 * r) + 2
        ys = np.arange(max(0, cy - hy), min(H, cy + hy))
        xs = np.arange(cx - hx, cx + hx)
        dx, dy = (xs[None] - cx) * c / r, (ys[:, None] - cy) / r
        d = np.hypot(dx, dy)
        floor = -0.10 * np.exp(-(d / 0.8) ** 6)
        rim = 0.15 * np.exp(-((d - 1) / 0.16) ** 2) * (1 - 0.7 * (dx + dy) / (d + 1e-3) * 0.7)
        wall = 0.10 * np.exp(-((d - 0.75) / 0.18) ** 2) * (dx + dy) / (d + 1e-3)
        g[np.ix_(ys, xs % W)] += (floor + rim + wall) * rng.uniform(0.5, 1.0)
    for la, lo in ((-43, 0.47), (10, 0.61), (28, 0.36)):  # three young craters with bright rays
        cy, cx, c = (90 - la) / 180 * H, lo * W, np.cos(np.radians(la))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = (xx - cx) * c, yy - cy
        d, a = np.hypot(dx, dy), np.arctan2(dy, dx)
        ray = np.clip(np.sin(9 * a + 2 * np.sin(5 * a)) * 0.6 + 0.3, 0, 1)
        g += 0.26 * ray * np.exp(-d / 130) + 0.22 * np.exp(-(d / 24) ** 2)
    save(np.repeat(g[..., None], 3, 2) * np.array([1.0, 0.985, 0.96]), "moon.jpg")


clouds()
moon()
Image.open(SRC).convert("RGB").resize((W, H), Image.LANCZOS).save(f"{OUT}/earth.jpg", quality=95)
