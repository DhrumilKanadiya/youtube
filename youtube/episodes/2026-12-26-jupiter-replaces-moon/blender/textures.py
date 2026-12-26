"""Procedural planet textures for the Jupiter Short (numpy only, no downloaded images except Earth).

Usage: python3 textures.py <out_dir> [path/to/bmng.jpg]
Jupiter and Io are artist's illustrations, not real maps. Earth is NASA Blue Marble (public domain).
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


def warp(img, dx, dy):
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32)
    c = [np.clip(yy + dy, 0, img.shape[0] - 1), (xx + dx) % img.shape[1]]
    if img.ndim == 2:
        return map_coordinates(img, c, order=1, mode="grid-wrap")
    return np.stack([map_coordinates(img[..., i], c, order=1, mode="grid-wrap") for i in range(3)], -1)


def save(a, name):
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/{name}", quality=95)


def jupiter():
    # latitude (deg) -> colour, roughly following the real order of belts and zones
    prof = [(-90, "7d7670"), (-65, "8f857b"), (-55, "a89a8a"), (-48, "9b8873"), (-42, "c9baa2"), (-37, "a98e73"),
            (-33, "dccfb8"), (-26, "e9dfcc"), (-21, "c39a74"), (-17, "a3653f"), (-12, "96593a"), (-8, "b98a62"),
            (-6, "e8dcc4"), (0, "f0e7d4"), (5, "e6d6b8"), (7, "a96f48"), (12, "8f4f30"), (17, "a96b45"),
            (20, "dcc8a8"), (25, "e8dcc6"), (29, "b9997a"), (33, "d8c8ae"), (40, "a8967f"), (46, "bcab95"),
            (55, "958a7e"), (70, "857d76"), (90, "77716c")]
    lat = np.linspace(90, -90, H)
    cols = np.array([[int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)] for _, c in prof])
    band = np.stack([np.interp(lat, [p[0] for p in prof], cols[:, i]) for i in range(3)], -1)
    band = gaussian_filter(band, (9, 0))
    img = np.repeat(band[:, None, :], W, 1).astype(np.float32)
    detail = fnoise(1, 6, 500, 1.1, 5)
    img *= (1 + 0.055 * detail)[..., None]
    streak = fnoise(9, 4, 300, 0.9, 14)
    img = img * (1 + 0.05 * streak[..., None] * np.array([0.6, 1.0, 1.4]))
    # turbulence: advect with a curl field, strongest at the belt edges
    edge = np.abs(np.gradient(band.mean(-1)))
    edge = gaussian_filter(edge / edge.max(), 14)
    edge = (0.45 + 0.75 * edge / edge.max())[:, None] * np.clip(np.cos(np.radians(lat)), 0.15, 1)[:, None]
    # the storm: spin the clouds around it, then tint it
    gx, gy, rx, ry = int(W * 0.40), int((90 + 22) / 180 * H), 175, 88
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ex, ey = (xx - gx) / rx, (yy - gy) / ry
    rr = np.hypot(ex, ey)
    for k in range(7):
        psi = fnoise(20 + k, 5 + 4 * k, 90 + 45 * k, 2.4, 2.0)
        dy, dx = np.gradient(psi)
        s = (15.0 - 1.7 * k) / (np.hypot(dx, dy).std() + 1e-9)
        img = warp(img, dy * s * edge, -dx * s * edge * 0.6)
    spot = np.exp(-np.clip(rr - 0.55, 0, None) ** 2 * 14)
    ring = np.exp(-((rr - 1.22) / 0.16) ** 2)
    a = np.arctan2(ey, ex)
    swirl = 0.5 + 0.5 * np.sin(2 * a + rr * 11)
    red = np.array([0.70, 0.38, 0.26]) * (0.9 + 0.16 * swirl[..., None])
    img = img * (1 - 0.88 * spot[..., None]) + red * 0.88 * spot[..., None]
    img = img * (1 - 0.55 * ring[..., None]) + np.array([0.93, 0.87, 0.76]) * 0.55 * ring[..., None]
    # string of white ovals further south
    rng = np.random.default_rng(3)
    for i in range(9):
        cx, cy = (i + rng.random() * 0.6) / 9 * W, (90 + 40 + rng.random() * 2) / 180 * H
        d = np.hypot((((xx - cx + W / 2) % W) - W / 2) / (30 + 12 * rng.random()), (yy - cy) / 17)
        o = np.exp(-d ** 4)[..., None] * 0.7
        img = img * (1 - o) + np.array([0.95, 0.92, 0.86]) * o
    fine = fnoise(40, 60, 900, 0.8, 3)
    img *= (1 + 0.025 * fine)[..., None]
    save(img, "jupiter.jpg")


def io():
    n1, n2, n3 = fnoise(51, 1, 60, 1.8, 2), fnoise(52, 5, 300, 1.2, 2), fnoise(53, 2, 40, 1.5, 2)
    img = np.array([0.86, 0.74, 0.36]) * np.ones((H, W, 3), np.float32)

    def mix(mask, col):
        nonlocal img
        m = np.clip(mask, 0, 1)[..., None]
        img = img * (1 - m) + np.array(col) * m
    mix((n1 - 0.3) * 0.8, [0.93, 0.89, 0.72])
    mix((-n1 - 0.6) * 0.7, [0.72, 0.50, 0.20])
    mix((n3 - 1.0) * 0.8, [0.62, 0.60, 0.33])
    lat = np.linspace(90, -90, H)[:, None]
    mix((np.abs(lat) - 48) / 40 * np.ones((1, W)), [0.50, 0.33, 0.20])
    rng = np.random.default_rng(5)
    img = np.tile(img, (1, 2, 1)).astype(np.float32)[:, :W + 700]  # margin so spots can cross the seam
    jag = 1 + 0.17 * np.tile(n2, (1, 2))[:, :W + 700]

    def blend(win, mask, col):
        m = mask[..., None]
        img[win] = img[win] * (1 - m) + np.array(col, np.float32) * m
    for i in range(120):
        la = np.degrees(np.arcsin(rng.uniform(-0.9, 0.9)))
        r = min(5 + rng.pareto(2.2) * 7, 46)
        c, cy, sq = np.cos(np.radians(la)), int((90 - la) / 180 * H), rng.uniform(0.8, 1.5)
        hx, hy = int(6 * r / c), int(7 * r)
        cx = int(rng.integers(hx, W + 700 - hx))
        win = (slice(max(0, cy - hy), min(H, cy + hy)), slice(cx - hx, cx + hx))
        yy, xx = np.mgrid[win].astype(np.float32)
        d = np.hypot((xx - cx) * c, (yy - cy) * sq) / r * jag[win]
        if i % 9 == 0:
            blend(win, np.exp(-((d - 3.2) / 0.9) ** 2) * 0.55, [0.72, 0.27, 0.12])
        blend(win, np.exp(-(d / 2.0) ** 2) * 0.35, [0.45, 0.30, 0.13])
        blend(win, np.exp(-d ** 4) * 0.92, [0.09, 0.06, 0.05])
    img[:, :350] = img[:, W:W + 350]
    img = img[:, :W]
    img *= (1 + 0.06 * n2)[..., None]
    save(img, "io.jpg")


def clouds():
    a = fnoise(71, 3, 700, 1.45, 1.6)
    psi = fnoise(72, 4, 60, 2.4, 1.4)
    dy, dx = np.gradient(psi)
    s = 15 / np.hypot(dx, dy).std()
    for _ in range(3):
        a = warp(a, dy * s, -dx * s)
    a = gaussian_filter(a, 1.6) + 0.12 * fnoise(73, 60, 800, 0.8, 1.6)
    lat = np.linspace(90, -90, H)[:, None]
    belt = 0.35 * np.exp(-((lat - 5) / 8) ** 2) + 0.45 * np.exp(-((np.abs(lat) - 55) / 16) ** 2) \
        - 0.35 * np.exp(-((np.abs(lat) - 24) / 9) ** 2)
    save(np.clip((a * 0.5 + belt - 0.12) * 0.95, 0, 1) ** 0.9, "clouds.jpg")


def moon():
    n = fnoise(81, 1, 200, 1.7, 2, 1024, 512)
    g = 0.62 + 0.10 * n
    save(np.repeat(g[..., None], 3, 2), "moon.jpg")


if __name__ == "__main__":
    from multiprocessing import Process
    ps = [Process(target=f) for f in (jupiter, io, clouds, moon)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    if len(sys.argv) > 2:
        Image.open(sys.argv[2]).convert("RGB").resize((W, H), Image.LANCZOS).save(f"{OUT}/earth.jpg", quality=95)
