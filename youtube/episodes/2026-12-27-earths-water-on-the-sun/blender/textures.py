"""Textures for the water-on-the-Sun Short (numpy only).

Usage: python3 textures.py <out_dir> <dir with bmng.jpg and etopo1.jpg>
Dry Earth is an illustration: NASA Blue Marble land recoloured without plants or ice, and a sea floor shaded
from NOAA ETOPO1 relief (both public domain, copies from the basemap-data Python package).
The Sun's corona is a procedural illustration.
"""
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree

OUT, SRC = sys.argv[1:3]
W, H = 4096, 2048


def fnoise(seed, lo, hi, slope, w=W, h=H):
    """Seamless noise: random phases band-passed in frequency."""
    rng = np.random.default_rng(seed)
    r = np.hypot(np.fft.rfftfreq(w)[None, :] * w / 2, np.fft.fftfreq(h)[:, None] * h) + 1e-6
    amp = r ** -slope * (r > lo) * np.exp(-(r / hi) ** 2)
    n = np.fft.irfft2(amp * np.exp(2j * np.pi * rng.random(amp.shape)), s=(h, w))
    return (n / n.std()).astype(np.float32)


def load(name):
    im = Image.open(f"{SRC}/{name}").convert("RGB").resize((W, H), Image.LANCZOS)
    return np.asarray(im, np.float32) / 255


def dry_earth():
    blue, topo = load("bmng.jpg"), load("etopo1.jpg")
    lum = blue.mean(-1)
    lat = np.abs(np.linspace(90, -90, H))[:, None]
    # ETOPO1 is coloured by height: water is blue, so depth follows how much blue leads red
    sea = gaussian_filter(np.clip((topo[..., 2] - topo[..., 0] - 0.02) * 9, 0, 1), 1.2)
    depth = gaussian_filter(topo.mean(-1), 1.0)
    relief = topo.mean(-1) - gaussian_filter(topo.mean(-1), 9)
    grain, big = fnoise(1, 30, 1400, 0.9), fnoise(2, 2, 60, 1.6)
    ice = np.clip((lum - 0.62) * 5, 0, 1) * (lat > 55)
    tone = np.clip(0.42 + 0.55 * (lum * (1 - ice) + 0.35 * ice) + 0.05 * big, 0, 1)
    land = tone[..., None] * np.array([0.80, 0.56, 0.35])
    floor = (0.16 + 0.42 * depth)[..., None] * np.array([0.66, 0.47, 0.34]) * (1 + 0.07 * big)[..., None]
    img = land * (1 - sea[..., None]) + floor * sea[..., None]
    img *= (1 + 2.0 * relief + 0.05 * grain)[..., None]
    # pale salt left along the old shorelines
    shore = np.clip(gaussian_filter(sea, 7) * sea * (1 - gaussian_filter(sea, 7)) * 4, 0, 1)
    img += 0.13 * (shore * np.clip(0.6 + 0.4 * fnoise(3, 20, 300, 1.0), 0, 1))[..., None]
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/dry.jpg", quality=95)


def corona():
    """Square glow map: the Sun's disc has radius 0.4 of the half-width; brightness only."""
    n = 1536
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1
    r, a = np.hypot(xx, yy) / 0.4, np.arctan2(yy, xx)
    rng = np.random.default_rng(5)
    ray = sum(np.cos(k * a + rng.random() * 6.28 + 0.6 * np.sin(3 * r + k)) * rng.random() / k ** 0.7
              for k in range(2, 60))
    ray = np.clip(1 + 0.30 * ray, 0.2, 2.5)
    x = np.clip(r - 1, 0, None)
    glow = 0.75 * np.exp(-x / 0.045) + 0.30 * np.exp(-x / 0.20) * ray + 0.05 * np.exp(-x / 0.6) * ray
    glow *= np.clip((2.45 - r) / 0.9, 0, 1) ** 1.5
    glow[r < 0.97] = 0
    Image.fromarray((np.clip(glow, 0, 1) ** 0.5 * 65535).astype(np.uint16)).save(f"{OUT}/corona.png")


def save(a, name):
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{OUT}/{name}")


def on_sphere(w, h):
    lat = (np.linspace(90, -90, h) * np.pi / 180).astype(np.float32)[:, None]
    lon = (np.linspace(-np.pi, np.pi, w, endpoint=False)).astype(np.float32)[None, :]
    return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat) * np.ones_like(lon)], 0)


def noise3(p, scale, seed, octaves=4, rough=0.55):
    """Value noise sampled in 3D, so the map has no pinched poles or seam. Roughly -1..1."""
    g = np.random.default_rng(seed).random((48, 48, 48)).astype(np.float32) * 2 - 1
    out, amp = 0, 1.0
    for o in range(octaves):
        c = (p * scale * 2 ** o + 7.3 * o).reshape(3, -1)
        out = out + amp * map_coordinates(g, c, order=1, mode="grid-wrap").reshape(p.shape[1:])
        amp *= rough
    return out


def sun():
    """Granules (cells around random points), larger patches and fine grain, as one brightness map."""
    w, h = 6144, 3072
    p = on_sphere(w, h)
    warp = np.stack([noise3(p, 9, 10 + i, 3) for i in range(3)])
    q = p + 0.045 * warp

    def cells(n, seed):
        c = np.random.default_rng(seed).normal(size=(n, 3))
        c /= np.linalg.norm(c, axis=1)[:, None]
        d, _ = cKDTree(c.astype(np.float32)).query(q.reshape(3, -1).T, workers=-1)
        return 1 - np.clip(d.reshape(h, w) / (2.6 / np.sqrt(n)), 0, 1)
    small, large = cells(26000, 2), cells(3500, 3)
    big, mid, fine = noise3(p, 2.6, 4, 4), noise3(q, 24, 5, 3), noise3(q, 95, 6, 3)
    f = 0.40 + 0.17 * big + 0.10 * mid + 0.075 * fine + 0.24 * (small - 0.55) + 0.20 * (large - 0.55)
    save(f, "sun.png")


def flow():
    """Red and green push the surface around so it appears to churn."""
    a, b = fnoise(31, 3, 40, 1.6, 1024, 512), fnoise(32, 3, 40, 1.6, 1024, 512)
    save(np.stack([0.5 + 0.17 * a, 0.5 + 0.17 * b, 0 * a], -1), "flow.png")


def tile():
    n = fnoise(41, 3, 420, 1.15, 1024, 1024)
    save(0.5 + 0.17 * n, "tile.png")


if __name__ == "__main__":
    from multiprocessing import Process
    ps = [Process(target=f) for f in (dry_earth, corona, sun, flow, tile)]
    [x.start() for x in ps]
    [x.join() for x in ps]
