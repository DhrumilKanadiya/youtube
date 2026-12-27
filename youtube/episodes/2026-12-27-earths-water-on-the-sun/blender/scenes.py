"""3D scenes for the water-on-the-Sun Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <tex_dir> <out_dir> [first last | frame]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
Shots 2 and 3 use real sizes (1 unit = 1000 km). The others are illustrations, labelled "not to scale".
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Euler, Vector

FPS = 30
W, H = 720, 1280
DUR = {"s1": 3.55, "s2": 3.3, "s3": 3.3, "s4": 3.8, "s5": 3.4, "s6": 5.9, "s7": 4.75, "s8": 5.0, "cover": 0.1}
SAMPLES = {"s1": 16, "s2": 16, "s3": 16, "s4": 12, "s5": 16, "s6": 8, "s7": 10, "s8": 10, "cover": 64}
R_W, R_E, R_S = 0.6925, 6.371, 695.7  # water ball (USGS, 1,385 km wide), Earth, Sun
HFOV = math.radians(40)
shot, TEX, OUT = sys.argv[1:4]
N = round(DUR[shot] * FPS)


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES[shot]
    s.cycles.use_denoising = False  # every material is emission or clear glass, so there is little noise
    s.cycles.max_bounces = 6
    s.cycles.transmission_bounces = 6
    s.cycles.transparent_max_bounces = 12
    s.cycles.use_adaptive_sampling = False
    s.cycles.sampling_pattern = "BLUE_NOISE"
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1)))
    s.render.fps = FPS
    s.frame_start, s.frame_end = 0, N - 1
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 15
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Punchy"
    s.view_settings.exposure = 0.75
    w = bpy.data.worlds.new("W")
    s.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.0016, 0.0014, 0.0045, 1)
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

    def ramp(self, fac, stops, interp="LINEAR"):
        x = self.n("ValToRGB")
        r = x.color_ramp
        r.interpolation = interp
        while len(r.elements) < len(stops):
            r.elements.new(0.5)
        for e, (p, c) in zip(r.elements, stops):
            e.position, e.color = p, (*c, 1)
        self.put(x.inputs[0], fac)
        return x.outputs[0]

    def noise(self, vec, scale, detail=2.0, w=None, rough=0.5):
        x = self.n("TexNoise", noise_dimensions="4D")
        self.put(x.inputs["Vector"], vec)
        x.inputs["Scale"].default_value = scale
        x.inputs["Detail"].default_value = detail
        x.inputs["Roughness"].default_value = rough
        if w is not None:
            self.put(x.inputs["W"], w)
        return x.outputs[0]

    def value(self, fn):
        """A number that changes every frame."""
        x = self.n("Value")
        for f in range(N):
            x.outputs[0].default_value = fn(f / (N - 1), f / FPS)
            x.outputs[0].keyframe_insert("default_value", frame=f)
        return x.outputs[0]

    def emit(self, col, strength=1.0):
        em = self.n("Emission")
        self.put(em.inputs["Color"], col)
        self.put(em.inputs["Strength"], strength)
        return em.outputs[0]

    def glow(self, col, strength):
        """Adds light on top of whatever is behind."""
        ad = self.n("AddShader")
        self.put(ad.inputs[0], self.emit(col, strength))
        self.put(ad.inputs[1], self.n("BsdfTransparent").outputs[0])
        return self.finish(ad.outputs[0])

    def finish(self, shader):
        self.t.links.new(shader, self.out.inputs["Surface"])
        return self.m


def sphere(name, r, loc, m, seg=192):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc)
    o = bpy.context.object
    o.name, o.scale = name, (r, r, r)
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.append(m)
    return o


def mesh(name, verts, faces, m):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    me.materials.append(m)
    return o


def stars(n, dist, size, seed=3):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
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
    g = Nodes("star")
    return mesh("stars", verts, faces, g.finish(g.emit((0.85, 0.9, 1.0, 1), 1.5)))


def camera(loc, hfov=HFOV):
    c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(c)
    bpy.context.scene.camera = c
    c.data.sensor_fit = "HORIZONTAL"
    c.data.angle = hfov
    c.data.clip_end, c.data.clip_start = 1e6, 0.02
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


# ------------------------------------------------------------------ objects
SUN_RAMP = [(0.0, (0.10, 0.006, 0.0)), (0.32, (0.42, 0.045, 0.001)), (0.60, (0.95, 0.20, 0.006)),
            (0.82, (1.0, 0.42, 0.03)), (1.0, (1.0, 0.75, 0.22))]


def churn(g, uv, name, reach, period, scale=(1, 1, 1)):
    """Sample a brightness map while pushing it along a flow map; two overlapping phases hide the resets."""
    fl = g.n("TexImage")
    fl.image = image("flow.png")
    g.put(fl.inputs[0], uv)
    push = g.vmath("SUBTRACT", fl.outputs[0], (0.5, 0.5, 0.0))
    uv = g.vmath("MULTIPLY", uv, scale)
    out = []
    for off in (0.0, 0.5):
        ph = g.value(lambda t, s, off=off: (s / period + off) % 1 - 0.5)
        x = g.n("TexImage")
        x.image = image(name)
        g.put(x.inputs[0], g.vmath("ADD", uv, g.scale(push, g.math("MULTIPLY", ph, reach))))
        out.append(x.outputs[0])
    mx = g.n("Mix", data_type="FLOAT")
    g.put(mx.inputs[0], g.value(lambda t, s: abs((s / period) % 1 - 0.5) * 2))
    g.put(mx.inputs[2], out[0])
    g.put(mx.inputs[3], out[1])
    return mx.outputs[0]


def image(name):
    im = bpy.data.images.load(os.path.join(TEX, name), check_existing=True)
    im.colorspace_settings.name = "Non-Color"
    return im


def sun_surface(g, strength=1.9, ring=None, micro=0, grain=lambda t: 1.0):
    """Churning golden surface with a darker edge. ring = (direction, radius_fn, brightness_fn) adds a wave.
    micro repeats a fine grain that many times around the Sun, for close-ups."""
    geo, tc = g.n("NewGeometry"), g.n("TexCoord")
    f = churn(g, tc.outputs["UV"], "sun.png", 0.030, 4.0)
    if micro:
        m = churn(g, tc.outputs["UV"], "tile.png", 0.05 * micro / 40, 2.0, (2 * micro, micro, 1))
        f = g.math("ADD", f, g.math("MULTIPLY", g.math("SUBTRACT", m, 0.5), g.value(lambda t, s: 0.42 * grain(t))))
    fine = f
    f = g.math("ADD", g.math("MULTIPLY", g.math("SUBTRACT", f, 0.42), 1.35), 0.50)
    face = g.math("ABSOLUTE", g.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1))
    limb = g.math("ADD", 0.45, g.math("MULTIPLY", 0.62, g.math("POWER", face, 0.55)))
    f = g.math("MULTIPLY", f, limb, True)
    st = g.math("MULTIPLY", limb, strength)
    if ring:
        d, rad, bright = ring
        ang = g.math("ARCCOSINE", g.vmath("DOT_PRODUCT", geo.outputs["Normal"], Vector(d).normalized(), 1))
        ang = g.math("ADD", ang, g.math("MULTIPLY", g.math("SUBTRACT", fine, 0.5), 0.05))
        rr, bb = g.value(rad), g.value(bright)
        x = g.math("DIVIDE", g.math("SUBTRACT", ang, rr), 0.022)
        wave = g.math("EXPONENT", g.math("MULTIPLY", g.math("MULTIPLY", x, x), -1.0))
        core = g.math("EXPONENT", g.math("MULTIPLY", g.math("DIVIDE", ang, 0.05), -1.0))
        add = g.math("MULTIPLY", g.math("ADD", wave, g.math("MULTIPLY", core, 1.4)), bb)
        f = g.math("ADD", f, g.math("MULTIPLY", add, 0.5), True)
        st = g.math("ADD", st, g.math("MULTIPLY", add, 1.6))
    return g.ramp(f, SUN_RAMP), st


def sun(r, loc, strength=1.9, ring=None, glow=1.0, rot=(0, 0, 0), micro=0, grain=lambda t: 1.0,
        face_camera=True, dim=lambda t: 1.0):
    g = Nodes("sun")
    col, st = sun_surface(g, strength * 0.72, ring, micro, grain)
    o = sphere("sun", r, loc, g.finish(g.emit(col, st)), 256)
    o.rotation_euler = rot
    if glow:
        k = Nodes("corona")
        tx = k.n("TexImage")
        tx.image = bpy.data.images.load(os.path.join(TEX, "corona.png"))
        tx.image.colorspace_settings.name = "Non-Color"
        a = k.math("POWER", tx.outputs[0], 2.0)
        m = k.glow((1.0, 0.36, 0.06, 1), k.math("MULTIPLY", a, k.value(lambda t, s: 2.2 * glow * dim(t))))
        e = r / 0.4
        c = mesh("corona", [(-e, -e, 0), (e, -e, 0), (e, e, 0), (-e, e, 0)], [(0, 1, 2, 3)], m)
        uv = c.data.uv_layers.new()
        for i, x in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
            uv.data[i].uv = x
        c.location, c.name = loc, "corona"
        if face_camera:
            t = c.constraints.new("TRACK_TO")
            t.target, t.track_axis, t.up_axis = bpy.context.scene.camera, "TRACK_Z", "UP_Y"
        else:
            c.rotation_euler = (math.pi / 2, 0, 0)
    return o


def water(r, loc, light, ripple=1.0, body=0.45):
    """Glassy ball: real refraction and reflection mixed with a lit blue body."""
    g = Nodes("water")
    geo, tc = g.n("NewGeometry"), g.n("TexCoord")
    w = g.value(lambda t, s: 0.9 * s)
    h = g.noise(tc.outputs["Object"], 2.6, 3.0, w, 0.45)
    bp = g.n("Bump")
    bp.inputs["Strength"].default_value = 0.20 * ripple
    bp.inputs["Distance"].default_value = 0.16
    g.put(bp.inputs["Height"], h)
    nrm = bp.outputs[0]
    gl = g.n("BsdfGlass")
    gl.inputs["IOR"].default_value = 1.33
    gl.inputs["Roughness"].default_value = 0.0
    gl.inputs["Color"].default_value = (0.42, 0.78, 1.0, 1)
    inc = geo.outputs["Incoming"]
    face = g.vmath("DOT_PRODUCT", nrm, inc, 1)
    L = Vector(light).normalized()
    lit = g.math("ADD", g.math("MULTIPLY", g.vmath("DOT_PRODUCT", nrm, L, 1), 0.5), 0.5, True)
    # light entering one side gathers on the far side, as in a real drop
    far = g.math("POWER", g.math("MAXIMUM", g.vmath("DOT_PRODUCT", nrm, -L, 1), 0.0), 2.5)
    col = g.ramp(g.math("ADD", g.math("MULTIPLY", lit, 0.55), g.math("MULTIPLY", far, 0.55)),
                 [(0.0, (0.002, 0.016, 0.075)), (0.45, (0.006, 0.085, 0.30)), (1.0, (0.08, 0.50, 0.80))])
    rim = g.math("POWER", g.math("SUBTRACT", 1.0, face, True), 3.0)
    refl = g.vmath("REFLECT", g.scale(inc, -1.0), nrm)
    spec = g.math("POWER", g.math("MAXIMUM", g.vmath("DOT_PRODUCT", refl, L, 1), 0.0), 45.0)
    b = g.n("AddShader")
    g.put(b.inputs[0], g.emit(col, 1.0))
    top = g.n("AddShader")
    g.put(top.inputs[0], g.emit((0.35, 0.68, 1.0, 1), g.math("MULTIPLY", rim, 0.8)))
    g.put(top.inputs[1], g.emit((1.0, 0.93, 0.82, 1), g.math("MULTIPLY", spec, 2.2)))
    g.put(b.inputs[1], top.outputs[0])
    mx = g.n("MixShader")
    mx.inputs[0].default_value = body
    g.put(mx.inputs[1], gl.outputs[0])
    g.put(mx.inputs[2], b.outputs[0])
    return sphere("water", r, loc, g.finish(mx.outputs[0]))


def dry_earth(r, loc, light, rot=(0, 0.41, 0), strength=2.0, ambient=0.03):
    g = Nodes("dry")
    geo = g.n("NewGeometry")
    tx = g.n("TexImage")
    tx.image = bpy.data.images.load(os.path.join(TEX, "dry.jpg"))
    bw = g.n("RGBToBW")
    g.put(bw.inputs[0], tx.outputs[0])
    bp = g.n("Bump")
    bp.inputs["Strength"].default_value = 0.55
    bp.inputs["Distance"].default_value = 0.02 * r
    g.put(bp.inputs["Height"], bw.outputs[0])
    lit = g.vmath("DOT_PRODUCT", bp.outputs[0], Vector(light).normalized(), 1)
    lam = g.math("ADD", g.math("POWER", g.math("MAXIMUM", lit, 0.0), 0.85), ambient)
    face = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1)
    rim = g.math("MULTIPLY", g.math("POWER", g.math("SUBTRACT", 1.0, face, True), 3.5), lam)
    ad = g.n("AddShader")
    g.put(ad.inputs[0], g.emit(tx.outputs[0], g.math("MULTIPLY", lam, strength)))
    g.put(ad.inputs[1], g.emit((0.75, 0.62, 0.5, 1), g.math("MULTIPLY", rim, 0.5 * strength)))
    o = sphere("earth", r, loc, g.finish(ad.outputs[0]), 256)
    o.rotation_euler = rot
    return o


# -------------------------------------------------------------------- shots
def shot1():
    """The ball drops away from us towards a huge Sun."""
    cam = camera((0, -9, 3.2))
    sun(60, (0, 40, -62), 1.7, rot=(0, math.pi / 2, 0), micro=24)
    b = water(1.0, (0, 0, 0), (0, 0.5, -0.9), 1.2)
    stars(900, 3000, 0.0007)

    def fn(t, s):
        k = t ** 1.35
        b.location = (0.35 * math.sin(1.2 + 1.4 * t) - 0.3, 14.0 * k, 0.75 - 7.2 * k)
        b.rotation_euler = (1.2 * t, 0.3 * t, 0)
        cam.location = (0, -7.2 + 5.0 * k, 1.6 - 1.4 * k)
        aim(cam, Vector((0, 14, -4.8 - 1.2 * k)))
        return [(b, "location"), (b, "rotation_euler"), (cam, "location"), (cam, "rotation_quaternion")]
    animate(fn)


def shot2():
    """True sizes: the water ball beside an Earth with no water."""
    L = (-0.62, -0.62, 0.48)
    cam = camera((0, -20, 5))
    e = dry_earth(R_E, (0, 0, 0), L)
    b = water(R_W, (0, 0, 0), L, 0.8, 0.62)
    stars(1200, 3000, 0.0006)

    def fn(t, s):
        k = ease(t / 0.85)
        b.location = (0.5, 0.0, 7.6)  # level with Earth's centre, so perspective keeps the size ratio true
        a = math.radians(-16 + 20 * t)
        d = 3.1 * (6.9 ** k)
        tgt = Vector(b.location).lerp(Vector((0, 0, 0.9)), k ** 1.4)
        cam.location = tgt + Vector((math.sin(a) * d, -math.cos(a) * d, d * (0.16 - 0.11 * k)))
        aim(cam, tgt)
        e.rotation_euler = (0, 0.41, 3.2 + 0.22 * t)
        b.rotation_euler[2] = 0.5 * t
        return [(b, "location"), (b, "rotation_euler"), (cam, "location"), (cam, "rotation_quaternion"),
                (e, "rotation_euler")]
    animate(fn)


def shot3():
    """True sizes: pull back from the ball until the whole Sun fits. Ball and Sun's edge are equally far away."""
    ang = math.radians(118)
    up = Vector((math.cos(ang), 0, math.sin(ang)))
    pos = up * (R_S + 3.0)
    cam = camera((0, -9, 0))
    d0, d1 = 6.5, 2250.0

    def dist(t):
        return d0 * (d1 / d0) ** ease((t - 0.10) / 0.74)
    # the glow is turned down close to the edge (like a shorter exposure), and the fine grain fades with distance
    sun(R_S, (0, 0, 0), 1.8, rot=(math.pi / 2, 0, 0), face_camera=False, micro=60,
        dim=lambda t: 0.035 + 0.965 * ease(math.log(dist(t) / 40) / math.log(1500 / 40)),
        grain=lambda t: 1 - 0.9 * ease(math.log(dist(t) / 60) / math.log(1200 / 60)))
    halo = bpy.data.objects["corona"]
    b = water(R_W, pos, -up + Vector((0, -0.5, 0)), 0.8, 0.62)
    stars(3000, 60000, 0.00045)
    g = Nodes("ring")
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.07, major_segments=96, minor_segments=10)
    ring = bpy.context.object
    ring.data.materials.append(g.finish(g.emit((1, 1, 1, 1), 3.0)))

    def fn(t, s):
        k = ease((t - 0.10) / 0.74)
        d = dist(t)
        f = (d - d0) / (d1 - d0)

        end = Vector((0, 0, 40))
        # leave upwards as well as backwards, so the camera never dips into the Sun's curve
        tilt = math.radians(24) * (1 - f) ** 3
        away = Vector((0, -1, 0)) * math.cos(tilt) + up * math.sin(tilt)
        cam.location = pos.lerp(end, f * f) + away * d
        aim(cam, pos.lerp(end, f))
        # keep the glow just behind the visible horizon, resized so it still lines up with the Sun's edge
        far, cy = cam.location.length, -cam.location.y
        u = cam.location.y / far
        y = max(0.02 * R_S, 6 + u * R_S ** 2 / far + R_S * math.sqrt((1 - (R_S / far) ** 2) * (1 - u * u)))
        q = (cy + y) / cy
        halo.scale = (q, q, q)
        halo.location = (cam.location.x * (1 - q), y, cam.location.z * (1 - q))
        ring.location = pos.lerp(cam.location, 0.3)
        ring.rotation_euler = cam.rotation_quaternion.to_euler()
        show = ease((k - 0.30) / 0.15)
        x = max(1e-4, d * 0.0147 * show)
        ring.scale = (x, x, x)
        return [(cam, "location"), (cam, "rotation_quaternion"), (ring, "location"), (ring, "scale"),
                (ring, "rotation_euler"), (halo, "location"), (halo, "scale")]
    animate(fn)


def fall_curve(n=2000):
    """Distance left (1 = Earth's distance) against time for a body dropped from rest at the Sun."""
    x = np.linspace(0, math.pi * 0.985, n)
    r = (1 + np.cos(x)) / 2
    t = (x + np.sin(x)) / math.pi
    return t / t[-1], r


def shot4():
    """Earth to Sun, not to scale; the ball follows the real free-fall curve against the day counter."""
    L = (0.35, 0.30, 0.75)
    cam = camera((0, -20, 2))
    S = Vector((5.5, 60, 14.5))
    sun(7.4, S, 2.2, glow=1.3)
    e = dry_earth(3.1, (-1.5, 0.5, -3.9), (0.55, -0.62, 0.62), (0, 0.41, 4.3), 2.4)
    b = water(0.42, (0, 0, 0), L, 1.0, 0.6)
    stars(1100, 3000, 0.0007)
    A = Vector((0.9, -1.6, -1.3))
    tt, rr = fall_curve()
    c = bpy.data.curves.new("path", "CURVE")
    c.dimensions, c.bevel_depth = "3D", 0.022
    sp = c.splines.new("POLY")
    sp.points.add(200)
    for i, p in enumerate(sp.points):
        p.co = (*A.lerp(S, i / 200), 1)
    o = bpy.data.objects.new("path", c)
    bpy.context.collection.objects.link(o)
    g = Nodes("path")
    c.materials.append(g.glow((0.35, 0.7, 1.0, 1), 0.7))

    def fn(t, s):
        k = min(1.0, t / 0.95)
        f = 1 - float(np.interp(k, tt, rr))
        b.location = A.lerp(S, f)
        b.rotation_euler = (0.8 * t, 0, 0.5 * t)
        q = 0.42 * (1 + 3.2 * f)  # drawn larger as it recedes, so it stays visible
        b.scale = (q, q, q)
        c.bevel_factor_end = max(0.0005, f)
        cam.location = (-0.6 + 1.2 * t, -17.0 + 1.5 * t, 1.0)
        aim(cam, (0.7, 10, 1.55))
        e.rotation_euler[2] = 4.3 + 0.25 * t
        return [(b, "location"), (b, "rotation_euler"), (b, "scale"), (c, "bevel_factor_end"), (cam, "location"),
                (cam, "rotation_quaternion"), (e, "rotation_euler")]
    animate(fn)


def shot5():
    """Riding behind the ball as the surface rushes up."""
    R = 400.0
    cam = camera((0, 0, 8))
    S = sun(R, (0, 0, -900), 1.75, glow=0.8, rot=(0, math.pi / 2, 0), micro=50, grain=lambda t: 0.3 + 0.7 * t)
    b = water(1.0, (0, 0, 0), (0.2, 0.25, -1), 1.5, 0.5)
    stars(900, 5000, 0.0006)
    # streaks: thin bright needles passing the camera
    rng = np.random.default_rng(6)
    v, f = [], []
    for _ in range(800):
        a, r, z = rng.random() * 6.28, rng.uniform(2.2, 9), rng.uniform(-40, 620)
        w, ln = rng.uniform(0.004, 0.014), rng.uniform(3, 9)
        x, y, px, py = r * math.cos(a), r * math.sin(a), -math.sin(a) * w, math.cos(a) * w
        n = len(v)
        v += [(x - px, y - py, z), (x + px, y + py, z), (x, y, z + ln)]
        f.append((n, n + 1, n + 2))
    g = Nodes("streak")
    st = mesh("streaks", v, f, g.glow((1.0, 0.55, 0.22, 1), 0.35))
    rng = np.random.default_rng(4)
    jit = np.stack([np.convolve(rng.normal(size=N), [.25, .5, .25], "same") for _ in range(3)], 1)

    def fn(t, s):
        j = jit[min(N - 1, round(s * FPS))] * (0.006 + 0.05 * t ** 3)
        gap = 330 * (1 - t) ** 1.7 + 1.2
        S.location = (0, 120 * (1 - t), -R - gap)
        b.location = (0.10 * math.sin(3 * s), 0.10 * math.cos(2.3 * s), -1.2 * ease(t))
        b.rotation_euler = (2.0 * t, 0.6 * t, 0)
        st.location = (0, 0, -40 + 500 * t ** 1.4 - 520)
        cam.location = Vector((0.0, -4.6, 5.6)) + Vector(j)
        aim(cam, (j[1], 1.1, -1.4), 0.05 * math.sin(2 * s))
        return [(S, "location"), (b, "location"), (b, "rotation_euler"), (st, "location"), (cam, "location"),
                (cam, "rotation_quaternion")]
    animate(fn)


def shot6():
    """One local flash and a fading ring; the rest of the Sun doesn't change."""
    d = Vector((-0.30, -0.86, 0.34)).normalized()
    cam = camera((0, -40, 0))
    t0 = 0.25

    def rad(t, s):
        return 0.015 + 0.36 * (1 - math.exp(-max(0, s - t0) / 1.6))

    def bright(t, s):
        x = s - t0
        return 0.0 if x < 0 else min(1, x / 0.08) * (1.5 * math.exp(-x / 1.1) + 0.12 * math.exp(-x / 3))
    sun(10, (0, 0, 0), 1.7, (d, rad, bright))
    stars(1100, 3000, 0.0007)
    # soft flash card facing the camera
    g = Nodes("flash")
    tc = g.n("TexCoord")
    r = g.vmath("LENGTH", tc.outputs["Object"], (0, 0, 0), 1)
    a = g.math("EXPONENT", g.math("MULTIPLY", g.math("POWER", g.math("MULTIPLY", r, 3.2), 1.2), -1.0))
    a = g.math("MULTIPLY", a, g.math("SUBTRACT", 1.0, r, True))
    k = g.value(lambda t, s: 0.0 if s < t0 else min(1, (s - t0) / 0.07) * 5.0 * math.exp(-(s - t0) / 0.55))
    m = g.glow((1.0, 0.74, 0.42, 1), g.math("MULTIPLY", a, k))
    c = mesh("flash", [(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [(0, 1, 2, 3)], m)
    c.scale = (3.6, 3.6, 3.6)
    q = c.constraints.new("TRACK_TO")
    q.target, q.track_axis, q.up_axis = cam, "TRACK_Z", "UP_Y"

    def fn(t, s):
        k = ease(t)
        cam.location = (-1.0 + 1.6 * t, -28 - 8 * k, 1.0)
        aim(cam, Vector((-1.6, 0, 1.4)).lerp(Vector((0, 0, 0.2)), k))
        c.location = (d * 10.0).lerp(cam.location, 0.3)  # in front of the surface, lined up with the impact point
        return [(cam, "location"), (cam, "rotation_quaternion"), (c, "location")]
    animate(fn)


def shot7():
    """Cutaway: one eighth of the ball removed, layers coloured by depth, glowing core."""
    R = 10.0
    cam = camera((0, -40, 10))
    g = Nodes("shell")
    col, st = sun_surface(g, 1.15)
    tc = g.n("TexCoord")
    xyz = g.n("SeparateXYZ")
    g.put(xyz.inputs[0], tc.outputs["Object"])
    cut = g.math("MULTIPLY", g.math("MULTIPLY", g.math("GREATER_THAN", xyz.outputs[0], 0.0),
                                    g.math("LESS_THAN", xyz.outputs[1], 0.0)),
                 g.math("GREATER_THAN", xyz.outputs[2], 0.0))
    mx = g.n("MixShader")
    g.put(mx.inputs[0], cut)
    g.put(mx.inputs[1], g.emit(col, st))
    g.put(mx.inputs[2], g.n("BsdfTransparent").outputs[0])
    body = sphere("shell", R, (0, 0, 0), g.finish(mx.outputs[0]), 256)
    # cut faces
    k = Nodes("layers")
    tc = k.n("TexCoord")
    p = tc.outputs["Object"]
    rn = k.math("DIVIDE", k.vmath("LENGTH", p, (0, 0, 0), 1), R)
    n1 = churn(k, tc.outputs["UV"], "tile.png", 0.10, 3.0, (1.6, 1.6, 1))
    n2 = churn(k, tc.outputs["UV"], "tile.png", 0.05, 4.0, (0.5, 0.5, 1))
    outer = k.math("GREATER_THAN", rn, 0.71)
    wob = k.math("ADD", k.math("MULTIPLY", k.math("MULTIPLY", k.math("SUBTRACT", n1, 0.5), 0.42), outer),
                 k.math("MULTIPLY", k.math("SUBTRACT", n2, 0.5), 0.05))
    base = k.ramp(rn, [(0.0, (1.0, 0.95, 0.80)), (0.24, (1.0, 0.72, 0.22)), (0.36, (1.0, 0.48, 0.05)),
                       (0.70, (0.95, 0.21, 0.008)), (0.72, (0.55, 0.07, 0.003)), (1.0, (0.36, 0.03, 0.001))])
    stg = k.ramp(rn, [(0.0, (1, 1, 1)), (0.25, (0.72,) * 3), (0.35, (0.42,) * 3), (0.70, (0.30,) * 3),
                      (1.0, (0.26,) * 3)])
    stv = k.math("MULTIPLY", k.math("MULTIPLY", stg, k.math("ADD", 1.0, k.math("MULTIPLY", wob, 3.2))), 1.7)
    face = k.finish(k.emit(base, stv))
    M = 96
    for ax in range(3):
        v, f = [(0, 0, 0)], []
        for i in range(M + 1):
            a = math.pi / 2 * i / M
            c, s = math.cos(a) * R * 0.999, math.sin(a) * R * 0.999
            v.append([(0, -c, s), (c, 0, s), (c, -s, 0)][ax])
        f = [(0, i + 1, i + 2) for i in range(M)]
        q = mesh("face", v, f, face)
        uv = q.data.uv_layers.new()
        for lp in q.data.loops:
            c = v[lp.vertex_index]
            uv.data[lp.index].uv = [x / R for x in [(c[1], c[2]), (c[0] + 3, c[2]), (c[0], c[1] + 5)][ax]]
        q.parent = body
        q.matrix_parent_inverse.identity()
        q.scale = (1 / R,) * 3
    # core
    c = Nodes("core")
    geo, tc = c.n("NewGeometry"), c.n("TexCoord")
    fc = c.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1)
    nz = c.noise(tc.outputs["Object"], 3.0, 4.0, c.value(lambda t, s: 1.2 * s), 0.6)
    fac = c.math("ADD", c.math("MULTIPLY", fc, 0.55), c.math("MULTIPLY", nz, 0.6), True)
    cc = c.ramp(fac, [(0.15, (1.0, 0.45, 0.08)), (0.5, (1.0, 0.78, 0.34)), (0.85, (1.0, 0.97, 0.88))])
    pulse = c.value(lambda t, s: 1.9 + 0.55 * math.sin(2 * math.pi * s / 1.15))
    core = sphere("core", R * 0.24, (0, 0, 0), c.finish(c.emit(cc, pulse)))
    g2 = Nodes("coreglow")
    tc = g2.n("TexCoord")
    r = g2.vmath("LENGTH", tc.outputs["Object"], (0, 0, 0), 1)
    a = g2.math("MULTIPLY", g2.math("EXPONENT", g2.math("MULTIPLY", r, -4.5)), g2.math("SUBTRACT", 1.0, r, True))
    m = g2.glow((1.0, 0.72, 0.32, 1), g2.math("MULTIPLY", a, g2.value(
        lambda t, s: 0.75 + 0.35 * math.sin(2 * math.pi * s / 1.15))))
    h = mesh("coreglow", [(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [(0, 1, 2, 3)], m)
    h.scale = (5.0,) * 3
    q = h.constraints.new("TRACK_TO")
    q.target, q.track_axis, q.up_axis = cam, "TRACK_Z", "UP_Y"
    stars(1100, 3000, 0.0007)

    def fn(t, s):
        k = ease(t)
        a, el = math.radians(30 + 14 * t), math.radians(27)
        d = 35 - 13 * k
        cam.location = (math.sin(a) * math.cos(el) * d, -math.cos(a) * math.cos(el) * d, math.sin(el) * d)
        aim(cam, Vector((0, 0, 0.4)).lerp(Vector((0.7, -0.7, 0.9)), k))
        toward = Vector(cam.location).normalized()
        h.location = toward * (R * 1.05)
        return [(cam, "location"), (cam, "rotation_quaternion"), (h, "location")]
    animate(fn)


def shot8():
    """Calm Sun behind a dry Earth; the ball falls past at the end so the Short loops."""
    cam = camera((0, -22, 0))
    sun(15, (9.5, 60, 14.5), 1.9, glow=1.2)
    e = dry_earth(4.6, (-0.8, 0, -1.9), (0.55, -0.66, 0.58), (0, 0.41, 4.6), 2.5, 0.035)
    b = water(1.0, (0, 0, 40), (0.2, 0.7, 0.4), 1.2)
    stars(1100, 3000, 0.0007)
    T0 = DUR[shot] - 0.62

    def fn(t, s):
        x = (s - T0) / 0.62
        b.location = (1.3 - 0.9 * max(0, x), -11.0, 6.2 - 7.4 * max(0, x) ** 1.2) if x > 0 else (0, 0, 400)
        b.rotation_euler = (3 * t, 0, 0)
        cam.location = (-0.6 + 1.2 * t, -20.5 - 1.5 * t, 0.2)
        aim(cam, (0.1, 0, 0.55))
        e.rotation_euler[2] = 4.6 + 0.35 * t
        return [(b, "location"), (b, "rotation_euler"), (cam, "location"), (cam, "rotation_quaternion"),
                (e, "rotation_euler")]
    animate(fn)


def cover():
    """Still for the cover: the ball just above the Sun's edge, dark sky above for the words."""
    camera((0, -10, 0)).rotation_quaternion = Euler((math.pi / 2, 0, 0)).to_quaternion()
    sun(60, (0, 39.8, -68.9), 1.9, glow=0.5, rot=(0, math.pi / 2, 0), micro=24)
    water(1.9, (0, 0, -1.21), (0, 0.5, -0.9), 0.8)
    stars(900, 3000, 0.0007)


scene = reset()
{"s1": shot1, "s2": shot2, "s3": shot3, "s4": shot4, "s5": shot5, "s6": shot6, "s7": shot7, "s8": shot8,
 "cover": cover}[shot]()
os.makedirs(OUT, exist_ok=True)
pick = [int(x) for x in sys.argv[4:]]
for f in (range(pick[0], min(N, pick[1] + 1)) if len(pick) == 2 else pick or range(N)):
    path = os.path.join(OUT, f"{f:04d}.png")
    if os.path.exists(path):
        continue
    scene.frame_set(f)
    scene.render.filepath = path[:-4] + ".tmp.png"
    bpy.ops.render.render(write_still=True)
    os.replace(path[:-4] + ".tmp.png", path)
