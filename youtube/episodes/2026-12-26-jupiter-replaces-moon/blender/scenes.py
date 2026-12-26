"""3D scenes for the Jupiter-replaces-Moon Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <tex_dir> <out_dir> [frame ...]
  shot: s1 .. s8. With frame numbers, only those are rendered (previews).
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
Real geometry: 1 unit = 1000 km in the space shots; in the ground shots Jupiter is 21.4 degrees wide.
"""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Euler, Vector

FPS = 24
W, H = 720, 1280
DUR = {"s1": 4.1, "s2": 5.1, "s3": 3.95, "s4": 3.5, "s5": 4.75, "s6": 4.5, "s7": 5.0, "s8": 4.7}
SAMPLES = {"s1": 12, "s2": 14, "s3": 14, "s4": 10, "s5": 10, "s6": 12, "s7": 24, "s8": 12}
R_J, R_JP, R_E, DIST = 71.492, 66.854, 6.371, 384.4  # Jupiter equatorial/polar, Earth, Moon distance
HFOV = math.radians(40)
shot, TEX, OUT = sys.argv[1:4]
N = round(DUR[shot] * FPS)


def ease(t):
    return t * t * (3 - 2 * t)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES[shot]
    s.cycles.use_denoising = shot not in ("s4", "s5", "s6")  # pure emission: nothing to denoise
    s.cycles.denoising_quality = s.cycles.denoising_prefilter = "FAST"
    s.cycles.max_bounces = 2
    s.cycles.adaptive_threshold = 0.05
    s.cycles.transparent_max_bounces = 8
    s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1)))
    s.render.fps = FPS
    s.frame_start, s.frame_end = 0, N - 1
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 15
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    w = bpy.data.worlds.new("W")
    s.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.0016, 0.0014, 0.004, 1)
    random.seed(7)
    return s


class Nodes:
    """Small helper for building shader graphs."""

    def __init__(self, name):
        self.m = bpy.data.materials.new(name)
        self.m.use_nodes = True
        self.t = self.m.node_tree
        self.t.nodes.clear()
        self.out = self.t.nodes.new("ShaderNodeOutputMaterial")

    def n(self, kind, **kw):
        x = self.t.nodes.new("ShaderNode" + kind)
        for k, v in kw.items():
            setattr(x, k, v)
        return x

    def put(self, sock, v):
        if hasattr(v, "is_output"):
            self.t.links.new(v, sock)
        else:
            sock.default_value = v

    def math(self, op, a, b=0.0, clamp=False):
        x = self.n("Math", operation=op, use_clamp=clamp)
        self.put(x.inputs[0], a)
        self.put(x.inputs[1], b)
        return x.outputs[0]

    def vmath(self, op, a, b, out=0):
        x = self.n("VectorMath", operation=op)
        self.put(x.inputs[0], a)
        self.put(x.inputs[1], b)
        return x.outputs[out]

    def scale(self, col, f):
        x = self.n("VectorMath", operation="SCALE")
        self.put(x.inputs[0], col)
        self.put(x.inputs["Scale"], f)
        return x.outputs[0]

    def img(self, path, colour=True):
        x = self.n("TexImage")
        x.image = bpy.data.images.load(os.path.join(TEX, path))
        if not colour:
            x.image.colorspace_settings.name = "Non-Color"
        return x.outputs[0]

    def finish(self, shader):
        self.t.links.new(shader, self.out.inputs["Surface"])
        return self.m


def planet(name, tex, radius, polar, loc, rot, sun, strength=1.0, clouds=None, air=None, power=0.85, terminator=0.0):
    """Self-shaded sphere: emission = map x sunlight, so space shots are noise-free and need no lamps."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (radius, radius, polar)
    o.rotation_euler = rot
    for p in o.data.polygons:
        p.use_smooth = True
    g = Nodes(name)
    geo = g.n("NewGeometry")
    lit = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], Vector(sun).normalized(), 1)
    lam = g.math("ADD", g.math("MULTIPLY", lit, 1 - terminator), terminator, True)
    lam = g.math("POWER", lam, power)
    col = g.img(tex)
    if clouds:
        c = g.img(clouds, False)
        mx = g.n("Mix", data_type="RGBA")
        g.put(mx.inputs["Factor"], c)
        g.put(mx.inputs["A"], col)
        g.put(mx.inputs["B"], (0.95, 0.96, 1.0, 1))
        col = mx.outputs["Result"]
        # sunlight glinting on water
    col = g.scale(col, g.math("MULTIPLY", lam, strength))
    if air:
        face = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1)
        rim = g.math("POWER", g.math("SUBTRACT", 1.0, face, True), 2.6)
        rim = g.math("MULTIPLY", rim, g.math("MULTIPLY", lam, 1.5 * strength))
        col = g.vmath("ADD", col, g.scale((*air,), rim))
    em = g.n("Emission")
    g.put(em.inputs["Color"], col)
    o.data.materials.append(g.finish(em.outputs[0]))
    o.visible_shadow = False
    return o


def halo(o, radius, colour, sun, strength):
    """Thin glowing shell for an atmosphere."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=radius, location=o.location)
    h = bpy.context.object
    for p in h.data.polygons:
        p.use_smooth = True
    g = Nodes("air")
    geo = g.n("NewGeometry")
    face = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1)
    # bright just inside the shell edge, fading to nothing at the edge
    f = g.math("MULTIPLY", g.math("POWER", g.math("ABSOLUTE", face), 1.5), 5.0)
    lit = g.math("ADD", g.vmath("DOT_PRODUCT", geo.outputs["Normal"], -Vector(sun).normalized(), 1), 0.12, True)  # back faces flip normals
    em = g.n("Emission")
    g.put(em.inputs["Color"], (*colour, 1))
    g.put(em.inputs["Strength"], g.math("MULTIPLY", g.math("MULTIPLY", g.math("MULTIPLY", f, lit), strength),
                                          geo.outputs["Backfacing"]))  # far half only, so it never veils the planet
    tr = g.n("BsdfTransparent")
    ad = g.n("AddShader")
    g.put(ad.inputs[0], em.outputs[0])
    g.put(ad.inputs[1], tr.outputs[0])
    h.data.materials.append(g.finish(ad.outputs[0]))
    h.visible_shadow = False
    return h


def emission(name, col, strength):
    g = Nodes(name)
    em = g.n("Emission")
    em.inputs["Color"].default_value = (*col, 1)
    em.inputs["Strength"].default_value = strength
    return g.finish(em.outputs[0]), em


def stars(n, dist, size, min_z=-1.0, seed=3):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n * 3, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > min_z][:n]
    verts, faces = [], []
    for p in v:
        a = np.cross(p, [0.3, 0.5, 0.81])
        a /= np.linalg.norm(a)
        b = np.cross(p, a)
        s = size * dist * (0.35 + min(rng.pareto(2.5), 2.2))
        k = len(verts)
        for an in range(6):
            t = an * math.pi / 3
            verts.append(tuple(p * dist + (a * math.cos(t) + b * math.sin(t)) * s))
        faces.append(tuple(range(k, k + 6)))
    me = bpy.data.meshes.new("stars")
    me.from_pydata(verts, [], faces)
    o = bpy.data.objects.new("stars", me)
    bpy.context.collection.objects.link(o)
    me.materials.append(emission("star", (0.85, 0.9, 1.0), 1.6)[0])
    o.visible_diffuse = o.visible_glossy = False
    return o


def camera(loc, hfov=HFOV):
    c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(c)
    bpy.context.scene.camera = c
    c.data.sensor_fit = "HORIZONTAL"
    c.data.angle = hfov
    c.data.clip_end = 1e6
    c.data.clip_start = 0.05
    c.location = loc
    c.rotation_mode = "QUATERNION"
    return c


def aim(c, target, roll=0.0):
    q = (Vector(target) - c.location).to_track_quat("-Z", "Y")
    c.rotation_quaternion = q @ Euler((0, 0, roll)).to_quaternion()


def animate(fn):
    """Key every frame from a function of (time 0..1, seconds)."""
    for f in range(N):
        for obj, path in fn(f / (N - 1), f / FPS):
            obj.keyframe_insert(path, frame=f)


# ------------------------------------------------------------- ground shots
PITCH = math.radians(11.7)
SKY = 3000.0


def sky_jupiter(cam_loc, az=0.0, el=20.9, strength=1.0):
    """Jupiter at its true angular size: 21.4 degrees across, seen from Earth at the Moon's distance."""
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    r = SKY * math.sin(math.asin(R_J / DIST))
    loc = Vector(cam_loc) + d * SKY
    sun = -d + Vector((-0.30, 0.0, 0.14))
    o = planet("jup", "jupiter.jpg", r, r * R_JP / R_J, loc, (0, math.radians(9), math.radians(-52)), sun, strength,
               power=0.6, terminator=0.06)
    L = bpy.data.objects.new("jl", bpy.data.lights.new("jl", "SUN"))
    bpy.context.collection.objects.link(L)
    L.data.energy = 1.5
    L.data.angle = math.radians(21.4)
    L.data.color = (1.0, 0.86, 0.68)
    L.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    F = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN"))  # soft fill so the near side reads
    bpy.context.collection.objects.link(F)
    F.data.energy, F.data.angle, F.data.color = 1.1, 1.5, (0.62, 0.72, 1.0)
    F.rotation_euler = Vector((0.7, 1.0, -0.8)).to_track_quat("-Z", "Y").to_euler()
    return o, L


def night_sky(z, h, strength):
    """Soft glow near the horizon."""
    w = bpy.context.scene.world.node_tree
    bg = w.nodes["Background"]
    tc = w.nodes.new("ShaderNodeTexCoord")
    sp = w.nodes.new("ShaderNodeSeparateXYZ")
    rp = w.nodes.new("ShaderNodeValToRGB")
    w.links.new(tc.outputs["Generated"], sp.inputs[0])
    w.links.new(sp.outputs[2], rp.inputs[0])
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (*z, 1)
    e[1].position, e[1].color = 0.75, (*h, 1)
    m = e.new(0.22)
    m.color = tuple((a * 0.35 + b * 0.65) for a, b in zip(z, h)) + (1,)
    w.links.new(rp.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength


def principled(name, c1, c2, scale, rough=0.9, bump=0.4, stretch=(1, 1, 1), dist=0.05):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    p = t.nodes["Principled BSDF"]
    tc = t.nodes.new("ShaderNodeTexCoord")
    mp = t.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = stretch
    nz = t.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 7
    rp = t.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.32, 0.68
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*c1, 1), (*c2, 1)
    bp = t.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.inputs["Distance"].default_value = dist
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], nz.inputs["Vector"])
    t.links.new(nz.outputs[0], rp.inputs[0])
    t.links.new(nz.outputs[0], bp.inputs["Height"])
    t.links.new(rp.outputs[0], p.inputs["Base Color"])
    t.links.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = rough
    p.inputs["Specular IOR Level"].default_value = 0.2
    return m


def box(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = size
    o.data.materials.append(m)
    return o


def mesh(name, verts, faces, m):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    me.materials.append(m)
    return o


def ground_h(x, y):
    return (0.16 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.07 * math.sin(x * 0.63 + y * 0.41)) \
        * min(1, max(0, (math.hypot(x, y - 30) - 5) / 6))


def plain(hills=True):
    n, verts, faces = 170, [], []
    xs = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.2 * 260
    ys = np.linspace(0, 1, n) ** 2.4 * 520 - 4
    for y in ys:
        for x in xs:
            z = ground_h(x, y)
            if hills and y > 150:
                k = min(1, (y - 150) / 200)
                z += k * (3.2 + 3.6 * math.sin(x * 0.021 + 0.6) + 1.8 * math.sin(x * 0.057 + 2))
            verts.append((x, y, z))
    for j in range(n - 1):
        for i in range(n - 1):
            a = j * n + i
            faces.append((a, a + 1, a + n + 1, a + n))
    o = mesh("plain", verts, faces, principled("soil", (0.020, 0.022, 0.012), (0.075, 0.066, 0.036), 0.9, 0.95, 0.6,
                                               dist=0.15))
    for p in o.data.polygons:
        p.use_smooth = True


def grass(count=5200):
    rng = random.Random(11)
    mats = [principled(f"g{i}", c, tuple(x * 1.7 for x in c), 3, 0.7, 0.0)
            for i, c in enumerate([(0.05, 0.055, 0.022), (0.10, 0.085, 0.04), (0.035, 0.045, 0.02)])]
    tufts = []
    for k in range(6):
        v, f = [], []
        for _ in range(26):
            a, r = rng.random() * 6.28, rng.random() * 0.16
            x, y, h, lean = r * math.cos(a), r * math.sin(a), rng.uniform(0.16, 0.42), rng.uniform(0.02, 0.2)
            px, py, b = -math.sin(a) * 0.008, math.cos(a) * 0.008, len(v)
            mx, my = x + math.cos(a) * lean * 0.35, y + math.sin(a) * lean * 0.35
            v += [(x - px, y - py, 0), (x + px, y + py, 0), (mx - px * .7, my - py * .7, h * .6),
                  (mx + px * .7, my + py * .7, h * .6), (x + math.cos(a) * lean, y + math.sin(a) * lean, h)]
            f += [(b, b + 1, b + 3, b + 2), (b + 2, b + 3, b + 4)]
        tufts.append((np.array(v), f))
    # one joined mesh per colour: thousands of separate objects make every frame slow to prepare
    parts = [([], [], 0) for _ in mats]
    for _ in range(count):
        y = 2.5 + rng.random() ** 1.7 * 50
        x = rng.uniform(-1, 1) * (1.5 + y * 0.42)
        if abs(x) < 3.9 and 26.5 < y < 34.5 or (abs(x - 0.55) < 0.55 and y < 27):
            continue
        k = rng.randrange(6)
        v, f = tufts[k]
        s, a = rng.uniform(0.7, 1.5), rng.random() * 6.28
        ca, sa = math.cos(a) * s, math.sin(a) * s
        w = np.stack([v[:, 0] * ca - v[:, 1] * sa + x, v[:, 0] * sa + v[:, 1] * ca + y,
                      v[:, 2] * s * rng.uniform(0.7, 1.2) + ground_h(x, y) - 0.02], 1)
        vs, fs, n = parts[k % 3]
        vs.append(w)
        fs += [tuple(q + n for q in face) for face in f]
        parts[k % 3] = (vs, fs, n + len(w))
    for m, (vs, fs, _) in zip(mats, parts):
        mesh("grass", np.concatenate(vs).tolist(), fs, m)


def house():
    """One-storey timber house, two lit windows on the left, chimney on the right."""
    wood = principled("wood", (0.055, 0.035, 0.022), (0.13, 0.085, 0.052), 2.2, 0.75, 0.5, (0.6, 0.6, 9), 0.03)
    trim = principled("trim", (0.20, 0.17, 0.13), (0.30, 0.26, 0.20), 4, 0.7, 0.2)
    roof = principled("roof", (0.030, 0.030, 0.036), (0.075, 0.072, 0.080), 5, 0.6, 0.7, (1, 5, 5), 0.05)
    stone = principled("stone", (0.09, 0.08, 0.075), (0.2, 0.18, 0.16), 3.5, 0.9, 0.9, dist=0.08)
    y0, y1, w, h, rh = 28, 33, 3.3, 2.45, 1.75
    box((0, (y0 + y1) / 2, h / 2), (w * 2, y1 - y0, h), wood)
    for i in range(11):  # horizontal boards on the front
        box((0, y0 - 0.02, 0.12 + i * 0.222), (w * 2 + 0.05, 0.05, 0.19), wood, (0.10, 0, 0))
    ov, ym = 0.45, (y0 + y1) / 2
    a, b, z0, zr = -w - ov, w + ov, h - 0.12, h + rh
    verts = [(a, y0 - ov, z0), (b, y0 - ov, z0), (b, ym, zr), (a, ym, zr), (b, y1 + ov, z0), (a, y1 + ov, z0)]
    r = mesh("roof", verts, [(0, 1, 2, 3), (3, 2, 4, 5)], roof)
    r.modifiers.new("s", "SOLIDIFY").thickness = 0.16
    mesh("gables", [(-w, y0, h), (-w, y1, h), (-w, ym, zr), (w, y0, h), (w, y1, h), (w, ym, zr)],
         [(0, 1, 2), (3, 4, 5)], wood)
    for i in range(7):  # roof battens
        t = (i + 0.5) / 7
        box((0, y0 - ov + t * (ym - y0 + ov), z0 + t * (zr - z0) + 0.05), (b - a, 0.05, 0.035), roof,
            (math.atan2(zr - z0, ym - y0 + ov), 0, 0))
    box((2.0, ym + 0.2, h + 1.5), (0.75, 0.75, 1.9), stone)
    box((2.0, ym + 0.2, h + 2.48), (0.92, 0.92, 0.14), stone)
    glow, em = emission("window", (1.0, 0.50, 0.14), 5.0)
    lamps = []
    for x in (-2.25, -0.75):
        box((x, y0 - 0.06, 1.42), (0.86, 0.04, 0.98), glow)
        for dx, dz, sx, sz in ((0, .53, 1.1, .1), (0, -.53, 1.16, .12), (-.48, 0, .1, 1.1), (.48, 0, .1, 1.1),
                               (0, 0, .045, 1), (0, .08, .9, .045)):
            box((x + dx, y0 - 0.1, 1.42 + dz), (sx, 0.09, sz), trim)
        L = bpy.data.objects.new("wl", bpy.data.lights.new("wl", "AREA"))
        bpy.context.collection.objects.link(L)
        L.data.size, L.data.energy, L.data.color = 0.8, 42, (1.0, 0.52, 0.18)
        L.location = (x, y0 - 0.2, 1.4)
        L.rotation_euler = (math.radians(62), 0, 0)
        L.visible_camera = False
        lamps.append(L.data)
    box((0.95, y0 - 0.07, 1.02), (0.95, 0.06, 2.0), principled("door", (.05, .03, .02), (.09, .05, .03), 3, .5, .3))
    for dx in (-0.53, 0.53):
        box((0.95 + dx, y0 - 0.1, 1.05), (0.1, 0.1, 2.1), trim)
    box((0.95, y0 - 0.1, 2.1), (1.16, 0.1, 0.1), trim)
    box((0.95, y0 - 0.5, 0.08), (1.5, 0.9, 0.16), stone)
    # fence posts leading in
    for i in range(7):
        y = 9 + i * 3.1
        for s in (-1, 1):
            box((0.55 + s * (1.9 + 0.01 * i), y, ground_h(s * 2.4, y) + 0.4), (0.09, 0.09, 0.95), wood, (0, .03 * s, .2))
    return em, lamps


def ground_shot(end=False):
    night_sky((0.075, 0.060, 0.080), (0.007, 0.007, 0.022), 1.0)
    cam = camera((0, 0, 1.5))
    sky_jupiter(cam.location, strength=1.25)
    plain()
    grass()
    em, lamps = house()
    stars(420, SKY * 1.8, 0.00075, 0.06)
    rng = np.random.default_rng(4)
    jit = rng.normal(size=(N, 3))
    jit = np.stack([np.convolve(jit[:, i], [.25, .5, .25], "same") for i in range(3)], 1)

    def fn(t, s):
        push = (1 - ease(t)) * 2.6 if end else ease(t) * 0.4 + t * 2.2
        # the ground trembles for about a second and a half
        q = math.exp(-((s - 1.1) / 0.55) ** 2) if end else 0.0
        j = jit[min(N - 1, int(s * FPS))]
        cam.location = (0.0, push, 1.5 + q * 0.022 * j[0])
        cam.rotation_quaternion = Euler((math.pi / 2 + PITCH + q * 0.0035 * j[1], q * 0.005 * j[2], 0)).to_quaternion()
        fl = 1 - q * (0.55 + 0.45 * math.sin(s * 31) * math.cos(s * 17))
        em.inputs["Strength"].default_value = 5.0 * fl
        em.inputs["Strength"].keyframe_insert("default_value", frame=int(round(s * FPS)))
        for L in lamps:
            L.energy = 42 * fl
            L.keyframe_insert("energy", frame=int(round(s * FPS)))
        return [(cam, "location"), (cam, "rotation_quaternion")]
    animate(fn)


def water(size_x, size_y, wave, rough, bump_scale, bump_strength, swell=None):
    nx, ny = 200, 420
    ys = 0.5 + np.linspace(0, 1, ny) ** 2.6 * size_y
    verts, faces = [], []
    for y in ys:
        half = 4 + y * 0.6
        for x in np.linspace(-half, half, nx):
            verts.append((x, y, 0))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            faces.append((a, a + 1, a + nx + 1, a + nx))
    m = bpy.data.materials.new("water")
    m.use_nodes = True
    t = m.node_tree
    p = t.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.004, 0.010, 0.016, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["IOR"].default_value = 1.33
    p.inputs["Specular IOR Level"].default_value = 0.6
    tc = t.nodes.new("ShaderNodeTexCoord")
    mp = t.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.55, 1.0, 1)
    nz = t.nodes.new("ShaderNodeTexNoise")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = bump_scale
    nz.inputs["Detail"].default_value = 5
    bp = t.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump_strength
    bp.inputs["Distance"].default_value = 0.1
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], nz.inputs["Vector"])
    t.links.new(nz.outputs[0], bp.inputs["Height"])
    t.links.new(bp.outputs[0], p.inputs["Normal"])
    for f, v in ((0, 0.0), (N, N / FPS * 0.35)):
        nz.inputs["W"].default_value = v
        nz.inputs["W"].keyframe_insert("default_value", frame=f)
    for f, v in ((0, 0.0), (N, -N / FPS * 0.5)):
        mp.inputs["Location"].default_value = (0, v, 0)
        mp.inputs["Location"].keyframe_insert("default_value", frame=f)
    for fc in curves(t):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    o = mesh("water", verts, faces, m)
    for q in o.data.polygons:
        q.use_smooth = True
    if swell:
        base = np.array(verts)

        def handler(sc, _=None):
            s = sc.frame_current / FPS
            z = swell(base[:, 0], base[:, 1], s)
            co = base.copy()
            co[:, 2] = z
            o.data.vertices.foreach_set("co", co.ravel())
            o.data.update()
        bpy.app.handlers.frame_change_pre.append(handler)
    return o


def curves(idblock):
    act = idblock.animation_data.action
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                yield from bag.fcurves


def shot2():
    night_sky((0.075, 0.060, 0.080), (0.007, 0.007, 0.022), 1.0)
    cam = camera((0, 0, 2.0))
    az = -4.4
    sky_jupiter(cam.location, az=az, strength=1.25)
    # the Moon at its own true size (0.518 degrees) for scale, fading in beside Jupiter
    a, e = math.radians(13.2), math.radians(20.5)
    d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    r = SKY * math.sin(math.asin(1.7374 / DIST))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r, location=cam.location + d * SKY)
    moon = bpy.context.object
    g = Nodes("moon")
    em, tr, mx = g.n("Emission"), g.n("BsdfTransparent"), g.n("MixShader")
    g.put(em.inputs["Color"], g.img("moon.jpg"))
    em.inputs["Strength"].default_value = 1.7
    g.put(mx.inputs[1], tr.outputs[0])
    g.put(mx.inputs[2], em.outputs[0])
    for f, v in ((0, 0.0), (14, 0.0), (26, 1.0)):
        mx.inputs[0].default_value = v
        mx.inputs[0].keyframe_insert("default_value", frame=f)
    moon.data.materials.append(g.finish(mx.outputs[0]))
    water(300, 900, 0.1, 0.07, 1.1, 0.35)
    # low far shore
    n, v, f = 160, [], []
    for i in range(n):
        x = (i / (n - 1) - .5) * 800
        z = 5 + 4.5 * math.sin(x * .02 + 1) + 2.6 * math.sin(x * .071) + 1.2 * math.sin(x * .19 + 2)
        v += [(x, 820, -1), (x, 860, max(1.5, z))]
        if i:
            f.append((2 * i - 2, 2 * i, 2 * i + 1, 2 * i - 1))
    mesh("shore", v, f, principled("shore", (.006, .006, .010), (.016, .015, .018), .05))
    stars(420, SKY * 1.8, 0.00075, 0.06, 8)

    def fn(t, s):
        cam.location = (0, t * 1.6, 2.0)
        cam.rotation_quaternion = Euler((math.pi / 2 + PITCH, 0, 0)).to_quaternion()
        return [(cam, "location"), (cam, "rotation_quaternion")]
    animate(fn)


def shot3():
    night_sky((0.085, 0.075, 0.105), (0.007, 0.008, 0.026), 1.1)
    cam = camera((0, 0, 3.2))
    sky_jupiter((0, 0, 3.2), az=3.0, el=17.5, strength=1.25)

    def swell(x, y, s):
        c = 52 - s * 5.0  # one long smooth swell rolling in
        z = 2.3 * np.exp(-((y - c + 0.03 * x) / 10.0) ** 2)
        far = np.clip(y / 40, 0, 1)
        z += 0.20 * np.sin(0.42 * y + 0.11 * x + 1.6 * s) + 0.12 * np.sin(0.8 * y - 0.36 * x + 2.2 * s + 1)
        z += 0.06 * np.sin(1.7 * y + 0.9 * x + 3.1 * s) + 0.35 * far * np.sin(0.13 * y - 0.05 * x + 0.8 * s)
        return z
    water(300, 900, 0.1, 0.09, 1.6, 0.5, swell)
    stars(420, SKY * 1.8, 0.00075, 0.06, 12)

    def fn(t, s):
        cam.location = (0, 0, 3.2 + 0.5 * ease(t))
        cam.rotation_quaternion = Euler((math.pi / 2 + math.radians(4.0), 0.012 * math.sin(s * 1.1), 0)).to_quaternion()
        return [(cam, "location"), (cam, "rotation_quaternion")]
    animate(fn)


# -------------------------------------------------------------- space shots
def earth(loc, sun, rot=(0.0, 0.41, 0.0), strength=1.5):
    e = planet("earth", "earth.jpg", R_E, R_E, loc, rot, sun, strength, "clouds.jpg", (0.25, 0.5, 1.0), 0.8, 0.02)
    return e, halo(e, R_E * 1.045, (0.25, 0.52, 1.0), sun, 0.55 * strength)


def shot4():
    """True sizes and distance: Earth in front, Jupiter 384,400 km behind it."""
    sun = (-0.66, -0.74, 0.32)
    e, h = earth((0, 0, 0), sun, (0.2, 0.41, 2.6))
    j = planet("jup", "jupiter.jpg", R_J, R_JP, (0, DIST, 0), (0, math.radians(4), math.radians(-60)), sun, 1.25,
               power=0.75)
    stars(1500, 5000, 0.0006)
    cam = camera((0, -30, 0))

    def fn(t, s):
        k = ease(min(1, max(0, (t - 0.06) / 0.80)))
        az, el = math.radians(1.0 + 13.0 * k), math.radians(1.0 + 14.0 * k)
        d = 26 + 11 * k
        cam.location = (math.sin(az) * math.cos(el) * d, -math.cos(az) * math.cos(el) * d, math.sin(el) * d)
        aim(cam, Vector((0, 0, 0)).lerp(Vector((4.4, 0, 4.6)), k))
        e.rotation_euler[2] = 2.6 + 0.10 * t
        j.rotation_euler[2] = math.radians(-60) + 0.08 * t
        return [(cam, "location"), (cam, "rotation_quaternion"), (e, "rotation_euler"), (j, "rotation_euler")]
    animate(fn)


def shot5():
    """Side-by-side sizes: Earth passes at the same distance as Jupiter's near side."""
    sun = (-0.42, -0.90, 0.25)
    j = planet("jup", "jupiter.jpg", R_J, R_JP, (0, 0, 0), (0, math.radians(3), 0), sun, 1.3, power=0.75)
    e, h = earth((0, -R_J * 1.15, 0), sun)
    stars(6000, 9000, 0.00012)
    cam = camera((0, -1500, 0), math.radians(6.1))

    def fn(t, s):
        d = 1560 - 90 * t
        cam.location = (0, -d, 0)
        aim(cam, (0, 0, -9))
        x = -88 + 150 * t
        e.location = h.location = (x, -R_J * 1.15, 26 - 0.10 * x)
        e.rotation_euler = (0.0, 0.41, 1.0 + 0.5 * t)
        j.rotation_euler[2] = math.radians(-62) + 0.16 * t
        return [(cam, "location"), (cam, "rotation_quaternion"), (e, "location"), (h, "location"),
                (e, "rotation_euler"), (j, "rotation_euler")]
    animate(fn)


def shot6():
    """The orbit to scale: radius 384,400 km, about 5.4 Jupiter radii."""
    sun = (-0.50, -0.70, 0.60)
    j = planet("jup", "jupiter.jpg", R_J, R_JP, (0, 0, 0), (0, 0, 0), sun, 1.35, power=0.75)
    e, h = earth((DIST, 0, 0), sun, strength=2.0)
    stars(1600, 9000, 0.00045)
    # orbit line: a faint full circle, and a bright part that Earth has already covered
    cv = {}
    for name, bev, col, st in (("faint", 0.8, (0.35, 0.45, 0.9), 0.25), ("trail", 1.7, (0.35, 0.7, 1.0), 3.2)):
        c = bpy.data.curves.new(name, "CURVE")
        c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", bev, 3
        sp = c.splines.new("POLY")
        sp.points.add(720)
        for i, p in enumerate(sp.points):
            a = -math.pi / 2 - 0.55 + 2 * math.pi * i / 720
            p.co = (DIST * math.cos(a), DIST * math.sin(a), 0, 1)
        o = bpy.data.objects.new(name, c)
        bpy.context.collection.objects.link(o)
        c.materials.append(emission(name, col, st)[0])
        cv[name] = c
    cam = camera((0, -1500, 1100))

    def fn(t, s):
        k = min(1.0, max(0.0, (s - 0.25) / 3.75))
        a = -math.pi / 2 - 0.55 + 2 * math.pi * k
        e.location = h.location = (DIST * math.cos(a), DIST * math.sin(a), 0)
        cv["trail"].bevel_factor_end = max(0.0005, k)
        el, az, d = math.radians(40 + 12 * t), math.radians(-8 + 16 * t), 1330
        cam.location = (d * math.cos(el) * math.sin(az), -d * math.cos(el) * math.cos(az), d * math.sin(el))
        aim(cam, (0, 0, -30))
        j.rotation_euler[2] = 5.6 * t  # Jupiter turns 3.7 times per lap in reality; slowed to stay readable
        return [(e, "location"), (h, "location"), (cv["trail"], "bevel_factor_end"), (cam, "location"),
                (cam, "rotation_quaternion"), (j, "rotation_euler")]
    animate(fn)


def shot7():
    """Io (radius 1,822 km) with one faint plume on its edge; Jupiter 421,700 km behind, out of focus."""
    r = 1.8216
    sun = (-0.60, -0.80, 0.35)
    o = planet("io", "io.jpg", r, r, (0, 0, 0), (0.15, 0.1, 0.6), sun, 1.35, power=0.8)
    j = planet("jup", "jupiter.jpg", R_J, R_JP, (118, 405, 88), (0, math.radians(8), 0.4), sun, 0.8, power=0.8)
    stars(700, 4000, 0.0005)
    cam = camera((0, -7.4, 0))
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = 6.5
    cam.data.dof.aperture_fstop = 0.14
    # plume: soft umbrella on a camera-facing card at the limb, about 300 km high
    n = 256
    yy, xx = np.mgrid[0:n, 0:n] / (n - 1)
    x, y = (xx - .5) * 2, yy
    dome = np.exp(-np.hypot(x / 0.50, y / 0.50) ** 3) * (0.30 + 0.45 * y)  # faint umbrella, brighter at the top
    jet = np.exp(-(x / 0.10) ** 2) * np.exp(-y / 0.25) * 0.25
    fade = np.clip((1 - np.abs(x)) / 0.3, 0, 1) * np.clip((1 - y) / 0.3, 0, 1)
    al = np.clip(jet + dome, 0, 1) * fade
    im = bpy.data.images.new("plume", n, n, alpha=True, float_buffer=True)
    px = np.ones((n, n, 4), np.float32)
    px[..., 0] = px[..., 1] = px[..., 2] = al
    im.pixels.foreach_set(px.ravel())
    im.update()
    g = Nodes("plume")
    tx = g.n("TexImage")
    tx.image = im
    em, tr, ad = g.n("Emission"), g.n("BsdfTransparent"), g.n("AddShader")
    em.inputs["Color"].default_value = (0.80, 0.86, 1.0, 1)
    st = g.math("MULTIPLY", tx.outputs[0], 0.75)
    g.put(em.inputs["Strength"], st)
    g.put(ad.inputs[0], em.outputs[0])
    g.put(ad.inputs[1], tr.outputs[0])
    a, hgt, wid = math.radians(128), 0.42, 0.36
    up, side = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
    base = up * (r * 0.955) + Vector((0, -0.36, 0))
    q = mesh("plume", [tuple(base - side * wid), tuple(base + side * wid), tuple(base + side * wid + up * hgt),
                       tuple(base - side * wid + up * hgt)], [(0, 1, 2, 3)], g.finish(ad.outputs[0]))
    uv = q.data.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c

    def fn(t, s):
        # Io's shape change is exaggerated a lot: the real bulge moves by up to 100 m
        b = 0.010 * math.sin(2 * math.pi * s / 2.4)
        o.scale = (r * (1 + b), r * (1 - b * .5), r * (1 - b))
        o.rotation_euler = (0.15, 0.1, 0.6 + 0.10 * t)
        cam.location = (-0.35 + 0.7 * t, -7.5 + 0.5 * t, 0.0)
        aim(cam, (0.05, 0, -0.12))
        return [(o, "scale"), (o, "rotation_euler"), (cam, "location"), (cam, "rotation_quaternion")]
    animate(fn)


scene = reset()
{"s1": ground_shot, "s2": shot2, "s3": shot3, "s4": shot4, "s5": shot5, "s6": shot6, "s7": shot7,
 "s8": lambda: ground_shot(True)}[shot]()
os.makedirs(OUT, exist_ok=True)
for f in ([int(x) for x in sys.argv[4:]] or range(N)):
    path = os.path.join(OUT, f"{f:04d}.png")
    if os.path.exists(path):
        continue
    scene.frame_set(f)
    scene.render.filepath = path[:-4] + ".tmp.png"
    bpy.ops.render.render(write_still=True)
    os.replace(path[:-4] + ".tmp.png", path)
