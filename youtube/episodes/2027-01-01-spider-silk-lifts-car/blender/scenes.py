"""3D scenes for the spider-silk Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <out_dir> [first last | frame ...]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
Car shots: 1 unit = 1 m; the cord is drawn about 5x too thick so it can be seen. Shot 2: hair and strand widths are
to scale (70 : 4.86 um). Shot 5: cord and pencil are to scale (4.7 : 7 mm). Shots 3, 4 and 7 are illustrations.
"""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Euler, Vector

FPS = 30
W, H = 720, 1280
DUR = {"s1": 4.3, "s2": 3.25, "s3": 2.85, "s4": 2.8, "s5": 5.35, "s6": 4.4, "s7": 5.8, "s8": 2.1, "cover": 0.04}
shot, OUT = sys.argv[1:3]
N = max(1, round(DUR[shot] * FPS))
updates = []  # functions of (seconds, 0..1) that pose the scene for one frame
GOLD = (1.0, 0.42, 0.05)


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return a + (b - a) * t


# ------------------------------------------------------------------ set-up
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    flat = False
    c.samples = int(os.environ.get("SAMPLES", 64 if shot == "cover" else 5))
    c.use_adaptive_sampling = False
    c.use_denoising = not flat
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_quality = os.environ.get("DQ", "BALANCED" if shot != "cover" else "HIGH")
    c.denoising_prefilter = os.environ.get("DP", "FAST")
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 2, 1, 1, 0
    c.transparent_max_bounces = 40
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    c.use_light_tree = False
    s.render.use_persistent_data = True
    if os.environ.get("THREADS"):
        s.render.threads_mode, s.render.threads = "FIXED", int(os.environ["THREADS"])
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1 if flat else 0.85 if shot != "cover" else 1)))
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 15
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Punchy"
    w = bpy.data.worlds.new("W")
    s.world = w
    w.use_nodes = True
    t = w.node_tree
    # indigo studio gradient, brighter near the horizon
    tc, sep = t.nodes.new("ShaderNodeTexCoord"), t.nodes.new("ShaderNodeSeparateXYZ")
    r = t.nodes.new("ShaderNodeValToRGB")
    e = r.color_ramp.elements
    e[0].position, e[0].color = 0.25, (0.006, 0.004, 0.022, 1)
    e[1].position, e[1].color = 0.85, (0.008, 0.005, 0.030, 1)
    m = e.new(0.52)
    m.color = (0.075, 0.028, 0.200, 1)
    ma = t.nodes.new("ShaderNodeMapRange")
    ma.inputs[1].default_value = -1
    t.links.new(tc.outputs["Generated"], sep.inputs[0])
    t.links.new(sep.outputs[2], ma.inputs[0])
    t.links.new(ma.outputs[0], r.inputs[0])
    t.links.new(r.outputs[0], t.nodes["Background"].inputs[0])


def pbr(name, color, rough=0.4, metal=0.0, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k, v in kw.items():
        b.inputs[k.replace("_", " ")].default_value = v
    return m


def bump(m, scale, strength, detail=3.0, colors=None, stretch=(1, 1, 1), lo=0.35, hi=0.65):
    """Noise bump, and optionally a two-colour noise pattern, in object space."""
    t = m.node_tree
    b = t.nodes["Principled BSDF"]
    tc, mp, n = (t.nodes.new("ShaderNode" + k) for k in ("TexCoord", "Mapping", "TexNoise"))
    mp.inputs["Scale"].default_value = stretch
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, detail
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], n.inputs["Vector"])
    bp = t.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = strength, 0.02
    t.links.new(n.outputs[0], bp.inputs["Height"])
    t.links.new(bp.outputs[0], b.inputs["Normal"])
    if colors:
        r = t.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = lo, (*colors[0], 1)
        r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = hi, (*colors[1], 1)
        t.links.new(n.outputs[0], r.inputs[0])
        t.links.new(r.outputs[0], b.inputs["Base Color"])
    return m


def emit(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    e, o = t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    e.inputs[0].default_value, e.inputs[1].default_value = (*color, 1), strength
    t.links.new(e.outputs[0], o.inputs[0])
    return m


def soft(name, power=2.0, noise=3.0, cut=(0.35, 0.7), rim=False, drift=1.0, card=False):
    """Gas-like shell: see-through, soft at the edge (or only at the edge when rim=True).
    Object colour sets tint and opacity. card=True shades a flat disc like a sphere: one hit per ray, not two."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()

    def nd(k, **kw):
        x = t.nodes.new("ShaderNode" + k)
        for a, v in kw.items():
            setattr(x, a, v)
        return x

    def ma(op, a, b=0.0):
        x = nd("Math", operation=op, use_clamp=True)
        for i, v in enumerate((a, b)):
            if hasattr(v, "is_output"):
                t.links.new(v, x.inputs[i])
            else:
                x.inputs[i].default_value = v
        return x.outputs[0]
    geo, info = nd("NewGeometry"), nd("ObjectInfo")
    if card:
        tc = nd("TexCoord")
        rr = nd("VectorMath", operation="DOT_PRODUCT")
        t.links.new(tc.outputs["Object"], rr.inputs[0])
        t.links.new(tc.outputs["Object"], rr.inputs[1])
        z = ma("SQRT", ma("SUBTRACT", 1.0, rr.outputs["Value"]))
        xyz, comb = nd("SeparateXYZ"), nd("CombineXYZ")
        t.links.new(tc.outputs["Object"], xyz.inputs[0])
        t.links.new(xyz.outputs[0], comb.inputs[0])
        t.links.new(xyz.outputs[1], comb.inputs[1])
        t.links.new(z, comb.inputs[2])
        wn = nd("VectorTransform", vector_type="NORMAL", convert_from="OBJECT", convert_to="WORLD")
        t.links.new(comb.outputs[0], wn.inputs[0])
        normal, facing = wn.outputs[0], z
    else:
        dot = nd("VectorMath", operation="DOT_PRODUCT")
        t.links.new(geo.outputs["Normal"], dot.inputs[0])
        t.links.new(geo.outputs["Incoming"], dot.inputs[1])
        normal, facing = geo.outputs["Normal"], ma("ABSOLUTE", dot.outputs["Value"])
    f = ma("SUBTRACT", 1.0, facing) if rim else facing
    a = ma("POWER", f, power)
    if noise:
        n = nd("TexNoise", noise_dimensions="4D")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = noise, 2.5
        t.links.new(geo.outputs["Position"], n.inputs["Vector"])
        mr = nd("MapRange", interpolation_type="SMOOTHSTEP")
        mr.inputs[1].default_value, mr.inputs[2].default_value = cut
        t.links.new(n.outputs[0], mr.inputs[0])
        a = ma("MULTIPLY", a, mr.outputs[0])
        updates.append(lambda s, u: setattr(n.inputs["W"], "default_value", s * drift))
    a = ma("MULTIPLY", a, info.outputs["Alpha"])
    # fake studio light from the upper left keeps the gas noise-free
    L = nd("VectorMath", operation="DOT_PRODUCT")
    t.links.new(normal, L.inputs[0])
    L.inputs[1].default_value = Vector((-0.6, -0.5, 0.62)).normalized()
    li = nd("MapRange")
    li.inputs[1].default_value, li.inputs[3].default_value, li.inputs[4].default_value = -1, 0.35, 1.25
    t.links.new(L.outputs["Value"], li.inputs[0])
    e, tr, mx, o = nd("Emission"), nd("BsdfTransparent"), nd("MixShader"), nd("OutputMaterial")
    t.links.new(info.outputs["Color"], e.inputs[0])
    t.links.new(li.outputs[0], e.inputs[1])
    t.links.new(a, mx.inputs[0])
    t.links.new(tr.outputs[0], mx.inputs[1])
    t.links.new(e.outputs[0], mx.inputs[2])
    t.links.new(mx.outputs[0], o.inputs[0])
    return m


def ghost(o):
    o.visible_shadow = o.visible_diffuse = False
    return o


def obj(name, verts, faces, m, smooth=True, parent=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    if smooth:
        me.shade_smooth()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    return o


def curve_pts(pts, steps=10):
    """Catmull-Rom through (r, z) points; repeat a point to make a hard corner."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        if p1 == p2:
            continue
        for k in range(steps):
            t = k / steps
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                             for a, b, c, d in zip(p0, p1, p2, p3)))
    return out + [pts[-1]]


def lathe(name, prof, m, seg=96, warp=None, parent=None):
    verts, faces = [], []
    for r, z in prof:
        for k in range(seg):
            a = 2 * math.pi * k / seg
            rr, zz = warp(max(r, 1e-4), z, a) if warp else (max(r, 1e-4), z)
            verts.append((rr * math.cos(a), rr * math.sin(a), zz))
    for i in range(len(prof) - 1):
        for k in range(seg):
            j = (k + 1) % seg
            faces.append((i * seg + k, i * seg + j, (i + 1) * seg + j, (i + 1) * seg + k))
    return obj(name, verts, faces, m, True, parent)


def empty(name="rig"):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    return e


def area(loc, target, energy, size=(1.0, 1.0), color=(1, 1, 1)):
    d = bpy.data.lights.new("area", "AREA")
    d.shape, d.size, d.size_y, d.energy, d.color = "RECTANGLE", size[0], size[1], energy, color
    o = bpy.data.objects.new("area", d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False
    return o


def studio(z, k=1.0, warm=1.0):
    """Tall softboxes: they show up as long clean highlights on the glass."""
    return [area((-2.6, -2.2, z + 0.6), (0, 0, z), 210 * k, (0.7, 4.0), (1, 0.93, 0.85)),
            area((2.7, -0.6, z + 0.3), (0, 0, z), 190 * k, (0.5, 4.0), (0.62, 0.55, 1.0)),
            area((1.5, 2.8, z + 1.2), (0, 0, z), 340 * k, (1.2, 3.0), (1, 0.62 * warm, 0.25 * warm)),
            area((0.5, -4.5, z + 2.5), (0, 0, z), 150 * k, (2.5, 1.5))]


def camera(fov=30):
    c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(c)
    bpy.context.scene.camera = c
    c.data.sensor_fit = "HORIZONTAL"
    c.data.angle = math.radians(fov)
    c.data.clip_start = 0.01
    c.rotation_mode = "QUATERNION"
    return c


def look(c, loc, target, roll=0.0):
    c.location = loc
    c.rotation_quaternion = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y") @ Euler((0, 0, roll)).to_quaternion()


def bokeh(n=26, y=9.0, z=2.0, spread=(5.0, 6.5), size=(0.16, 0.5), seed=5, k=1.0):
    """Out-of-focus party lights, drawn as soft discs so no slow lens blur is needed."""
    rng = random.Random(seed)
    m = soft("bokeh", 0.6, 0)
    for i in range(n):
        r = rng.uniform(*size)
        o = obj("b", [(r * math.cos(a * math.pi / 24), 0, r * math.sin(a * math.pi / 24)) for a in range(48)],
                [tuple(range(48))], m, False)
        o.location = (rng.uniform(-1, 1) * spread[0], y + rng.uniform(0, 1.5), z + rng.uniform(-1, 1) * spread[1])
        base = GOLD if rng.random() < 0.68 else (0.55, 0.32, 1.0)
        al, ph = rng.uniform(0.12, 0.55) * k, rng.uniform(0, 6.3)
        updates.append(lambda s, u, o=o, base=base, al=al, ph=ph:
                       setattr(o, "color", (*base, al * (0.85 + 0.15 * math.sin(1.7 * s + ph)))))
        ghost(o)


def floor(z=0.0):
    m = bump(pbr("floor", (0.022, 0.014, 0.05), 0.22), 1.5, 0.05)
    return obj("floor", [(-30, -30, z), (30, -30, z), (30, 14, z), (-30, 14, z)], [(0, 1, 2, 3)], m, False)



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

    def finish(self, shader):
        self.t.links.new(shader, self.out.inputs["Surface"])
        return self.m

def box(name, lo, hi, m):
    v = [(x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
    return obj(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, False)


def text(s, loc, size, m, align="LEFT"):
    cu = bpy.data.curves.new("t", "FONT")
    cu.body, cu.size, cu.align_x, cu.align_y = s, size, align, "CENTER"
    cu.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    cu.materials.append(m)
    o = bpy.data.objects.new("t", cu)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = loc, (math.pi / 2, 0, 0)
    return ghost(o)



# PROPS
SILK = (1.0, 0.50, 0.07)


def silk(name="silk", glow=0.10, rough=0.34):
    return pbr(name, SILK, rough, 0.35, Coat_Weight=0.3, Emission_Color=(*SILK, 1), Emission_Strength=glow)


def wire(pts, m, r=0.007, parent=None, closed=False):
    cu = bpy.data.curves.new("w", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", r, 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1)
    sp.use_cyclic_u = closed
    cu.materials.append(m)
    o = bpy.data.objects.new("w", cu)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    return o


def rope(name, R, length, m, turns, plies=3, fibres=14, per=90, seg=168, parent=None):
    """Twisted cord along +z. turns = twists per unit length; fibres = fine threads on each ply."""
    nz = max(2, int(length * per))
    z, a = np.linspace(0, length, nz + 1)[:, None], np.linspace(0, 2 * np.pi, seg, endpoint=False)[None, :]
    p = plies * (a - 2 * np.pi * turns * z) / 2
    ply = np.abs(np.cos(p))
    fine = np.cos(plies * fibres * (a - 2 * np.pi * turns * z * 0.55))
    r = R * (0.70 + 0.285 * ply ** 0.75 + 0.014 * fine)
    V = np.stack([r * np.cos(a), r * np.sin(a), np.broadcast_to(z, r.shape)], -1).reshape(-1, 3)
    i, k = np.meshgrid(np.arange(nz), np.arange(seg), indexing="ij")
    j = (k + 1) % seg
    F = np.stack([i * seg + k, i * seg + j, (i + 1) * seg + j, (i + 1) * seg + k], -1).reshape(-1, 4)
    return obj(name, V.tolist(), F.tolist(), m, True, parent)


def text(s, loc, size, m, align="CENTER", rot=(math.pi / 2, 0, 0), extrude=0.0, parent=None):
    cu = bpy.data.curves.new("t", "FONT")
    cu.body, cu.size, cu.align_x, cu.align_y, cu.extrude = s, size, align, "CENTER", extrude
    cu.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    cu.materials.append(m)
    o = bpy.data.objects.new("t", cu)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.parent = loc, rot, parent
    return o


def interp(x, pts):
    """Smooth curve through (x, value) points."""
    xs, ys = zip(*pts)
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator(xs, ys)(x)


def boolean(o, cutter):
    md = o.modifiers.new("cut", "BOOLEAN")
    md.operation, md.object, md.solver = "DIFFERENCE", cutter, "EXACT"
    cutter.hide_render = True


def car():
    """Our own made-up small car (no brand). Front points to +x, wheels at z = 0. Returns the parent empty."""
    E = empty("car")
    paint = pbr("paint", (0.80, 0.075, 0.012), 0.28, 0.25, Coat_Weight=1.0, Coat_Roughness=0.03)
    dark = pbr("dark", (0.012, 0.012, 0.016), 0.45)
    glass = pbr("carglass", (0.010, 0.012, 0.022), 0.04, 0.0, Coat_Weight=1.0, Specular_IOR_Level=0.9)
    chrome = pbr("chrome", (0.80, 0.80, 0.86), 0.16, 1.0)
    tyre = pbr("tyre", (0.016, 0.016, 0.018), 0.75)
    nx, na = 150, 72
    x = np.linspace(-2.1, 2.1, nx)
    top = interp(x, [(-2.1, 0.74), (-2.02, 0.90), (-1.8, 0.97), (-1.2, 0.985), (0.4, 0.94), (0.95, 0.91), (1.5, 0.83), (1.9, 0.70), (2.04, 0.60), (2.1, 0.50)])
    bot = interp(x, [(-2.1, 0.40), (-1.9, 0.27), (-1.5, 0.22), (1.6, 0.20), (1.95, 0.22), (2.1, 0.33)])
    wid = interp(x, [(-2.1, 0.66), (-2.0, 0.78), (-1.7, 0.865), (-1.0, 0.89), (0.8, 0.885), (1.5, 0.86), (1.9, 0.76), (2.04, 0.64), (2.1, 0.54)])
    a = np.linspace(0, 2 * np.pi, na, endpoint=False)
    ca, sa = np.cos(a), np.sin(a)
    sq = lambda v, p: np.sign(v) * np.abs(v) ** (2 / p)
    V = []
    for i in range(nx):
        mid, h = (top[i] + bot[i]) / 2, (top[i] - bot[i]) / 2
        zz = sq(sa, 4.2)
        yy = sq(ca, 4.2) * wid[i] * (1 - 0.10 * np.clip(zz, 0, 1) ** 2 - 0.06 * np.clip(-zz, 0, 1) ** 2)
        V += [(x[i], yy[k], mid + h * zz[k]) for k in range(na)]
    F = [(i * na + k, (i + 1) * na + k, (i + 1) * na + (k + 1) % na, i * na + (k + 1) % na) for i in range(nx - 1) for k in range(na)]
    F += [tuple(range(na)), tuple((nx - 1) * na + k for k in reversed(range(na)))]
    body = obj("body", V, F, paint, True, E)
    for wx in (-1.30, 1.32):
        c = cyl("arch", 0.385, 3.0, dark, E)
        c.location, c.rotation_euler = (wx, 1.5, 0.32), (math.pi / 2, 0, 0)
        boolean(body, c)
        box("well", (wx - 0.37, -0.66, 0.25), (wx + 0.37, 0.66, 0.70), dark).parent = E
    # cabin: dark glass shell with painted roof and pillars
    nx2 = 110
    x = np.linspace(-1.78, 1.02, nx2)
    roof = interp(x, [(-1.78, 0.93), (-1.55, 1.15), (-1.25, 1.345), (-0.8, 1.445), (-0.25, 1.47), (0.15, 1.43), (0.45, 1.30), (0.80, 1.05), (1.02, 0.88)])
    wb = interp(x, [(-1.78, 0.62), (-1.4, 0.76), (-0.5, 0.80), (0.5, 0.79), (1.02, 0.68)])
    V, n2 = [], 41
    b = np.linspace(0, np.pi, n2)
    for i in range(nx2):
        h = roof[i] - 0.86
        zz, yy = sq(np.sin(b), 3.4), sq(np.cos(b), 3.4)
        V += [(x[i], yy[k] * wb[i] * (1 - 0.24 * zz[k] * min(1, h / 0.5)), 0.86 + h * zz[k]) for k in range(n2)]
    F = [(i * n2 + k, (i + 1) * n2 + k, (i + 1) * n2 + k + 1, i * n2 + k + 1) for i in range(nx2 - 1) for k in range(n2 - 1)]
    cab = obj("cabin", V, F, glass, True, E)
    cab.data.materials.append(paint)
    cab.data.materials.append(dark)
    mi = []
    for i in range(nx2 - 1):
        for k in range(n2 - 1):
            side = min(k, n2 - 2 - k)          # 0 at the belt line, 19 on the centre line
            xi, zz = x[i], math.sin(b[k]) ** (2 / 3.4)
            c = 0
            if zz > 0.90 and -1.12 < xi < 0.22 and (side > 5):
                c = 1
            if 0.80 < zz <= 0.97 and side <= 9 and -1.5 < xi < 0.60:
                c = 1                          # roof rail
            if side <= 9 and zz <= 0.9 and (abs(xi + 0.32) < 0.035 or xi < -1.36 - 0.25 * (zz - 0.5) * 0):
                c = 1 if xi < -1 else 2        # rear and middle pillars
            if 0.72 < zz <= 0.90 and xi >= 0.22 and side <= 11:
                c = 1                          # windscreen pillars
            mi.append(c)
    cab.data.polygons.foreach_set("material_index", mi)
    # wheels
    for wx in (-1.30, 1.32):
        for sgn in (-1, 1):
            w = empty("wheel")
            w.parent, w.location, w.rotation_euler = E, (wx, sgn * 0.70, 0.32), (-sgn * math.pi / 2, 0, 0)
            lathe("tyre", curve_pts([(0.20, 0.0), (0.20, 0.17), (0.20, 0.17), (0.27, 0.185), (0.305, 0.165), (0.32, 0.12), (0.32, -0.05), (0.30, -0.08), (0.2, -0.08)], 5), tyre, 64, parent=w)
            lathe("rim", [(0.205, 0.05), (0.205, 0.178), (0.19, 0.178), (0.18, 0.10), (0.0, 0.08)], dark, 64, parent=w)
            lathe("hub", [(0.05, 0.10), (0.05, 0.165), (0.0, 0.17)], chrome, 32, parent=w)
            lathe("lip", [(0.190, 0.165), (0.205, 0.183), (0.212, 0.165)], chrome, 64, parent=w)
            for q in range(5):
                t = 2 * math.pi * q / 5
                sp = box("spoke", (0.03, -0.028, 0.125), (0.196, 0.028, 0.158), chrome)
                sp.parent, sp.rotation_euler = w, (0, 0, t)
    # lights, bumpers, seams
    lamp, tail = emit("lamp", (1.0, 0.92, 0.78), 5.0), emit("tail", (1.0, 0.03, 0.01), 4.0)
    for sgn in (-1, 1):
        for m, loc, sc in ((lamp, (1.955, sgn * 0.50, 0.60), (0.10, 0.145, 0.060)), (tail, (-2.035, sgn * 0.56, 0.74), (0.055, 0.155, 0.055))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
            o = bpy.context.object
            o.data.shade_smooth()
            o.data.materials.append(m)
            o.parent, o.location, o.scale = E, loc, sc
            o.rotation_euler = (0, 0, -sgn * 0.35 if loc[0] > 0 else sgn * 0.25)
        for xs in (-1.0, -0.32, 0.62):   # door seams
            pts = [(xs + 0.03 * math.sin(3 * t), sgn * (0.893 - 0.095 * max(0, (t - 0.6) / 0.35) ** 2), t) for t in np.linspace(0.30, 0.93, 14)]
            wire(pts, dark, 0.0065, E)
        for xs in (-0.80, 0.02):
            h = box("handle", (xs - 0.09, -0.012, 0.79), (xs + 0.09, 0.012, 0.815), chrome)
            h.parent, h.location = E, (0, sgn * 0.873, 0)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1)
        o = bpy.context.object
        o.data.shade_smooth()
        o.data.materials.append(paint)
        o.parent, o.location, o.scale = E, (0.60, sgn * 0.90, 1.0), (0.055, 0.10, 0.065)
    for lo, hi, m in (((1.99, -0.34, 0.47), (2.112, 0.34, 0.555), dark), ((1.99, -0.50, 0.29), (2.085, 0.50, 0.38), dark),
                      ((-2.115, -0.24, 0.52), (-2.05, 0.24, 0.63), pbr("plate", (0.75, 0.75, 0.78), 0.4)),
                      ((-2.09, -0.52, 0.30), (-2.0, 0.52, 0.40), dark), ((-1.9, -0.55, 0.19), (1.9, 0.55, 0.30), dark)):
        box("trim", lo, hi, m).parent = E
    for sgn in (-1, 1):
        p = cyl("pipe", 0.035, 0.16, chrome, E)
        p.location, p.rotation_euler = (-2.0, sgn * 0.40, 0.25), (0, -math.pi / 2, 0)
    for pts, rr in (([(-2.0, 0.40, 0.17), (-1.2, 0.36, 0.17), (-0.9, 0.12, 0.16), (1.2, 0.10, 0.16)], 0.032), ([(-1.3, -0.7, 0.17), (-1.3, 0.7, 0.17)], 0.05), ([(1.32, -0.7, 0.17), (1.32, 0.7, 0.17)], 0.05)):
        wire(pts, chrome, rr, E)
    for lo, hi in (((-1.95, -0.42, 0.10), (-1.50, 0.20, 0.20)), ((0.95, -0.38, 0.11), (1.85, 0.38, 0.20)), ((-0.85, -0.46, 0.14), (0.75, -0.16, 0.20)), ((-0.85, 0.24, 0.14), (0.75, 0.50, 0.20))):
        box("under", lo, hi, pbr("under", (0.05, 0.05, 0.065), 0.4, 0.6)).parent = E
    # tow eye at the front
    wire([(2.09 + 0.09 + 0.07 * math.cos(t), 0, 0.43 + 0.07 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)], chrome, 0.018, E, True)
    wire([(2.0, 0, 0.43), (2.12, 0, 0.43)], chrome, 0.022, E)
    return E


def cyl(name, r, h, m, parent=None):
    return lathe(name, [(0, 0), (r, 0), (r, 0), (r, h), (r, h), (0, h)], m, 64, parent=parent)


def hung_car(r=0.012):
    """Car hanging nose-up from one cord. Returns set(seconds-of-sway, drop in metres)."""
    sky((0.006, 0.004, 0.022), (0.050, 0.020, 0.140), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    floor()
    bokeh(30, 11, 4.2, (7, 6), seed=5, k=0.7)
    piv = empty("pivot")      # top of the car's tow eye
    car_ = car()
    hold = empty("hold")
    hold.parent = piv
    hold.rotation_euler = (0, -math.pi / 2, 0)   # front of the car now points up
    car_.parent = hold
    car_.location = (-2.25, 0, -0.43)            # tow eye sits under the cord
    steel = pbr("steel", (0.7, 0.7, 0.78), 0.2, 1.0)
    cm = silk("cord", 0.55)
    cord = cyl("cord", r, 1.0, cm)
    ghost(cord)
    knot = lathe("knot", curve_pts([(0, -0.10), (0.030, -0.085), (0.046, -0.03), (0.034, 0.03), (0.020, 0.09), (r, 0.13)], 6), bump(silk("knot", 0.3), 60, 0.5), 32, parent=piv)
    top = [24.0]
    for loc, tgt, e, size, col in (((-5.5, -4.5, 6.5), (0, 0, 4.2), 950, (1.2, 7), (1, 0.93, 0.86)), ((5.2, -3.0, 5.0), (0, 0, 4.0), 620, (0.9, 7), (0.60, 0.54, 1.0)),
                                   ((2.5, 5.0, 8.5), (0, 0, 4.5), 1300, (3, 5), (1, 0.60, 0.25)), ((0.5, -8.0, 9.5), (0, 0, 4), 500, (4, 3), (1, 1, 1)),
                                   ((-1.5, -3.0, 0.5), (0, 0, 2.5), 90, (3, 1), (0.6, 0.45, 1.0))):
        area(loc, tgt, e, size, col)

    def pose(yaw, z, sway=0.0):
        piv.location = (0.35 * sway, 0, z)
        piv.rotation_euler = (0, sway * 0.05, yaw)
        cord.location = (0.35 * sway, 0, z + 0.08)
        cord.scale = (1, 1, top[0] - z)
    pose.top = top
    return pose


NOSE = 6.35    # height of the tow eye
START = ((-1.0, -9.0, 3.5), (0, 0, 4.25), 1.05)   # camera, target and car turn on the first and last frame


def sky(low, mid, top, at=(0.48, 0.60, 0.85)):
    r = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp.elements
    for e, c, p in zip(r, (low, mid, top), at):
        e.position, e.color = p, (*c, 1)


# ------------------------------------------------------------------ shots
def s1():
    pose = hung_car()
    cam = camera(34)

    def up(s, u):
        pose(START[2] - 0.75 * u, NOSE, 0.25 * math.sin(1.3 * s))
        look(cam, Vector(START[0]).lerp(Vector((1.1, -7.9, 4.5)), ease(u)), Vector(START[1]).lerp(Vector((0, 0, 4.45)), ease(u)))
    updates.append(up)


def s6():
    """Cord stretches 27%: 2.6 m of cord under a fixed beam grows to 3.3 m. Slow sag, no bounce."""
    pose = hung_car()
    beam = pbr("beam", (0.20, 0.19, 0.26), 0.35, 0.9)
    pose.top[0] = 9.62
    zb, z0 = 9.6, 7.0          # beam 9.6, tow eye starts at 7.0: 2.6 m of cord -> 3.3 m
    for lo, hi in (((-6, -0.22, zb), (6, 0.22, zb + 0.06)), ((-6, -0.22, zb + 0.42), (6, 0.22, zb + 0.48)), ((-6, -0.03, zb), (6, 0.03, zb + 0.45))):
        box("beam", lo, hi, beam)
    m = emit("gold", (1.0, 0.40, 0.04), 2.2)
    for z in (z0, z0 - 0.27 * (zb - z0)):
        for i in range(7):
            ghost(box("dash", (-1.75 + i * 0.5, -0.02, z - 0.012), (-1.45 + i * 0.5, 0.0, z + 0.012), m))
    cam = camera(34)

    def up(s, u):
        q = ease((s - 1.0) / 2.9)
        pose(0.55 + 0.20 * u, z0 - 0.27 * (zb - z0) * q, 0.0)
        look(cam, (mix(0.6, -0.6, u), mix(-11.6, -10.9, ease(u)), 5.6), (0, 0, mix(5.75, 5.55, u)))
    updates.append(up)


def s8():
    pose = hung_car()
    cam = camera(34)
    A, At = Vector((0.75, -2.3, 0.45)), Vector((0.0, 0.1, 3.0))

    def up(s, u):
        q = ease((s - 0.55) / (DUR["s8"] - 0.60)) ** 1.1
        pose(mix(-0.25, START[2], ease(u)), NOSE, 0.25 * math.sin(1.3 * (s - DUR["s8"])))
        look(cam, A.lerp(Vector(START[0]), q), At.lerp(Vector(START[1]), min(1, q * 1.15)))
    updates.append(up)


def s2():
    """Hair and strand, true width ratio 70 : 4.86 um. 1 unit = 70 um (hair radius 0.5)."""
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    bokeh(24, 11, 0, (7, 9), seed=8, k=0.55)
    rng = np.random.default_rng(3)
    L, nz, na = 24, 2600, 200
    z = np.linspace(-L / 2, L / 2, nz)[:, None]
    a = np.linspace(0, 2 * np.pi, na, endpoint=False)[None]
    wob = sum(rng.uniform(0.02, 0.07) * np.sin(k * a + rng.uniform(0, 6.3) + rng.uniform(-1, 1) * z * 2.6) for k in range(1, 15))
    f = ((z * 3.3 + wob * 2.1) % 1.0)             # overlapping scales
    r = 0.5 * (1 + 0.030 * f - 0.030 * np.exp(-((1 - f) / 0.05) ** 2) + 0.006 * np.sin(7 * a + z))
    V = np.stack([r * np.cos(a), r * np.sin(a), np.broadcast_to(z, r.shape)], -1).reshape(-1, 3)
    i, k = np.meshgrid(np.arange(nz - 1), np.arange(na), indexing="ij")
    j = (k + 1) % na
    F = np.stack([i * na + k, i * na + j, (i + 1) * na + j, (i + 1) * na + k], -1).reshape(-1, 4)
    hm = bump(pbr("hair", (0.15, 0.055, 0.024), 0.48, Coat_Weight=0.15, Coat_Roughness=0.3), 2.0, 0.35, 8, stretch=(9, 9, 0.6))
    rig = empty("rig")
    rig.rotation_euler = (0, 0.20, 0)
    obj("hair", V.tolist(), F.tolist(), hm, True, rig)
    sr = 0.5 * 4.86 / 70
    wire([(0.92 + 0.02 * math.sin(0.8 * t), -0.25, t) for t in np.linspace(-L / 2, L / 2, 120)], silk("strand", 0.9), sr, rig)
    area((-4, -4, 2), (0, 0, 0), 420, (0.7, 7), (1, 0.93, 0.85))
    area((4.5, -2, 0), (0, 0, 0), 300, (0.6, 7), (0.60, 0.54, 1.0))
    area((1.5, 4, 2), (0, 0, 0), 520, (2, 6), (1, 0.6, 0.25))
    cam = camera(34)

    def up(s, u):
        zz = mix(-2.6, 2.2, u)
        look(cam, (mix(0.9, 0.35, u) + 0.2 * zz, mix(-4.4, -6.0, ease(u)), zz * 0.9), (0.30 + 0.2 * zz, 0, zz))
    updates.append(up)


def penny(parent):
    cu = bump(pbr("copper", (0.9, 0.34, 0.15), 0.36, 1.0), 9, 0.05, 6, ((0.72, 0.24, 0.10), (0.95, 0.40, 0.19)))
    hi = pbr("relief", (1.0, 0.52, 0.28), 0.30, 1.0)
    lathe("coin", curve_pts([(0, -0.06), (0.86, -0.06), (0.86, -0.06), (0.89, -0.085), (0.97, -0.085), (1.0, -0.06), (1.0, 0.06), (0.97, 0.085),
                             (0.89, 0.085), (0.86, 0.06), (0.86, 0.06), (0, 0.06)], 6), cu, 160, parent=parent)
    for sgn in (1, -1):
        side = empty("side")
        side.parent = parent
        side.rotation_euler = (0 if sgn > 0 else math.pi, 0, 0)
        text("1", (0, 0.10, 0.062), 0.95, hi, rot=(0, 0, 0), extrude=0.035, parent=side)
        text("CENT", (0, -0.40, 0.062), 0.34, hi, rot=(0, 0, 0), extrude=0.035, parent=side)
        for q in range(72):
            t = 2 * math.pi * q / 72
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.020)
            o = bpy.context.object
            o.data.materials.append(hi)
            o.parent, o.location = side, (0.80 * math.cos(t), 0.80 * math.sin(t), 0.062)


def s3():
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    floor(-3.4)
    bokeh(28, 9, 0.5, (5, 6), seed=12, k=0.8)
    top = empty("top")
    coin = empty("coin")
    coin.parent = top
    coin.rotation_euler = (math.pi / 2, 0, 0)
    penny(coin)
    m = silk("strand", 1.1)
    wire([(0, 0, 1.06), (0, 0, 14)], m, 0.009, top)
    loop = [(0.11 * math.cos(t) * 1.0, 0.0, 1.0 + 0.13 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    wire([(0, 0.13 * math.cos(t), 0.97 + 0.16 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)], m, 0.009, top, True)
    glint = lathe("glint", curve_pts([(0, -0.35), (0.014, -0.1), (0.018, 0), (0.014, 0.1), (0, 0.35)], 6), emit("gl", (1.0, 0.75, 0.35), 9), 16)
    ghost(glint)
    studio(0.3, 1.0)
    area((-1.5, -8.5, 2.5), (0, 0, 0), 420, (5, 5), (1, 0.9, 0.8))
    cam = camera(34)

    def up(s, u):
        top.rotation_euler = (0, 0, mix(-0.75, 0.55, u))
        top.location = (0.05 * math.sin(2.2 * s), 0, 0.10 * (1 - ease(s / 0.5)) - 0.02 * math.sin(5 * s) * math.exp(-1.5 * s))
        glint.location = (top.location.x, 0, 1.4 + ((s * 2.6) % 3.6))
        look(cam, (mix(0.5, -0.2, u), mix(-6.6, -5.6, ease(u)), mix(0.35, 0.7, u)), (0, 0, mix(0.60, 0.50, u)))
    updates.append(up)


def s4():
    """Loose strands zip together into one twisted cord."""
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    bokeh(24, 11, 0, (7, 9), seed=3, k=0.45)
    R, tw = 0.42, 0.34
    rng = np.random.default_rng(5)
    n, pts, seg = 520, 110, 5
    z = np.linspace(-5, 6, pts)
    rad = R * np.sqrt((np.arange(n) + 0.5) / n)
    ang = np.arange(n) * 2.399963
    far = rng.uniform(1.2, 4.2, n)
    fang = ang + rng.normal(0, 0.5, n)
    ph, fr = rng.uniform(0, 6.3, (2, n))
    i, k = np.meshgrid(np.arange(pts - 1), np.arange(seg), indexing="ij")
    j = (k + 1) % seg
    f1 = np.stack([i * seg + k, i * seg + j, (i + 1) * seg + j, (i + 1) * seg + k], -1).reshape(-1, 4)
    F = (f1[None] + (np.arange(n) * pts * seg)[:, None, None]).reshape(-1, 4)
    o = obj("strands", np.zeros((n * pts * seg, 3)).tolist(), F.tolist(), silk("s", 0.16), True)
    th = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    sr = 0.0135
    area((-4, -4, 2), (0, 0, 0), 330, (0.7, 7), (1, 0.93, 0.85))
    area((4.5, -2, 0), (0, 0, 0), 280, (0.6, 7), (0.60, 0.54, 1.0))
    area((1.5, 4, 2), (0, 0, 0), 420, (2, 6), (1, 0.75, 0.45))
    cam = camera(34)

    def up(s, u):
        front = mix(-3.4, 7.5, ease(s / 2.35))           # the zip point climbs
        w = np.clip((z[None] - front) / 3.6, 0, 1)
        w = w * w * (3 - 2 * w)
        tin = 2 * np.pi * tw * z[None] + ang[:, None] + 0.9 * s
        cx = rad[:, None] * np.cos(tin) * 1.0
        cy = rad[:, None] * np.sin(tin)
        wob = 0.25 * np.sin(1.1 * z[None] + ph[:, None] + 2.0 * s)
        ox = (far[:, None] + wob) * np.cos(fang[:, None] + 0.25 * z[None])
        oy = (far[:, None] + wob) * np.sin(fang[:, None] + 0.25 * z[None])
        X, Y = cx * (1 - w) + ox * w, cy * (1 - w) + oy * w
        V = np.stack([X[..., None] + sr * np.cos(th), Y[..., None] + sr * np.sin(th), np.broadcast_to(z[None, :, None], (n, pts, seg))], -1)
        o.data.vertices.foreach_set("co", V.reshape(-1).astype(np.float32))
        o.data.update()
        look(cam, (0.4 * math.sin(s), mix(-6.0, -4.6, ease(u)), mix(0.5, 0.0, u)), (0, 0, 0.1))
    updates.append(up)


def s5():
    """Cord (4.7) and pencil (7.0) lie side by side on a desk. 1 unit = 1 mm."""
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    dm = bump(pbr("desk", (0.030, 0.018, 0.070), 0.30), 0.12, 0.10)
    obj("desk", [(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)], [(0, 1, 2, 3)], dm, False)
    c = rope("cord", 2.35, 150, bump(silk("cs", 0.06), 3.0, 0.25, 4, stretch=(4, 4, 0.4)), 0.055, per=5)
    c.location, c.rotation_euler = (-6.2, -75, 2.35), (-math.pi / 2, 0, 0)
    # pencil: hexagonal, pointing up the frame
    p = empty("pencil")
    p.location, p.rotation_euler = (5.2, -75, 3.03), (-math.pi / 2, 0, 0)
    p.scale = (0.866, 0.866, 1)   # 7.0 mm is the full visible width, corner to corner
    ye, wood, lead = pbr("yellow", (0.95, 0.20, 0.015), 0.25, Coat_Weight=1.0), bump(pbr("wood", (0.62, 0.36, 0.16), 0.6), 0.9, 0.2, 4, ((0.50, 0.27, 0.11), (0.72, 0.45, 0.22)), (4, 4, 0.3)), pbr("lead", (0.03, 0.03, 0.035), 0.3, 0.4)
    hx = [(3.5 / math.cos(math.pi / 6) * math.cos(math.pi / 3 * q), 3.5 / math.cos(math.pi / 6) * math.sin(math.pi / 3 * q)) for q in range(6)]
    obj("shaft", [(x, y, 0) for x, y in hx] + [(x, y, 88) for x, y in hx], [(q, (q + 1) % 6, 6 + (q + 1) % 6, 6 + q) for q in range(6)], ye, False, p)

    def cone(r, zc, a):
        """Sharpened cone; its lower edge follows the hexagon."""
        h = 3.5 / math.cos((a + math.pi / 6) % (math.pi / 3) - math.pi / 6)
        h = 3.5 / math.cos(((a % (math.pi / 3)) - math.pi / 6))
        return (min(r, h * 1.002), zc) if r < 3.5 else (h * 1.002, 88.0 - 0.0 + (3.5 - h) * 5.2)
    lathe("cone", [(4.1, 86.0), (3.49, 88.2), (1.1, 100.6)], wood, 180, cone, p)
    lathe("tip", curve_pts([(1.1, 100.6), (0.6, 103.2), (0.25, 105.0), (0.0, 105.3)], 6), lead, 48, parent=p)
    g, pl = emit("mark", (1.0, 0.95, 0.88), 2.2), emit("plate", (0.012, 0.006, 0.035), 1.0)
    marks = []
    for x0, x1, s, t in ((-6.2 - 2.35, -6.2 + 2.35, "4.7 mm", 0.5), (5.2 - 3.5, 5.2 + 3.5, "7 mm", 3.55)):
        y, zt = -2.0, 7.4
        q = [ghost(box("m", (x0, y - 0.18, zt), (x1, y + 0.18, zt + 0.1), g)), ghost(box("m", (x0 - 0.17, y - 1.3, zt), (x0 + 0.17, y + 1.3, zt + 0.1), g)),
             ghost(box("m", (x1 - 0.17, y - 1.3, zt), (x1 + 0.17, y + 1.3, zt + 0.1), g)), ghost(text(s, ((x0 + x1) / 2, y - 3.6, zt + 0.12), 2.5, g, rot=(0, 0, 0))),
             ghost(box("plate", ((x0 + x1) / 2 - 0.74 * len(s), y - 5.2, zt), ((x0 + x1) / 2 + 0.74 * len(s), y - 2.0, zt + 0.1), pl))]
        marks.append((q, t))
    area((-28, -10, 34), (0, 0, 0), 42000, (10, 60), (1, 0.93, 0.85))
    area((34, 8, 22), (0, 0, 0), 24000, (8, 60), (0.60, 0.54, 1.0))
    area((0, 60, 34), (0, 10, 0), 34000, (40, 12), (1, 0.6, 0.25))
    cam = camera(34)

    def up(s, u):
        for q, t in marks:
            for o in q:
                o.hide_render = s < t
        z = ease((s - 0.1) / 1.6)
        w = ease((s - 2.2) / 3.0)
        look(cam, (mix(-9, 0, z) + 2.0 * w, mix(-26, -19, z) - 7 * w, mix(20, 43, z) - 3 * w), (mix(-5.0, -0.7, z), mix(-2, -0.5, z) + 1.5 * w, 1.5))
    updates.append(up)


def s7():
    """A nearly empty spool, then a golden cloth of our own plain design rolls down behind it."""
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    floor()
    bokeh(22, 10, 3, (6, 6), seed=21, k=0.5)
    wood = bump(pbr("wood", (0.30, 0.13, 0.05), 0.42, Coat_Weight=0.4), 2.2, 0.15, 5, ((0.20, 0.075, 0.03), (0.40, 0.19, 0.08)), (3, 3, 0.4))
    sp = empty("spool")
    sp.location = (0.0, -1.9, 0)
    for z in (0.0, 0.92):
        lathe("flange", curve_pts([(0, z), (0.36, z), (0.36, z), (0.40, z + 0.03), (0.40, z + 0.07), (0.36, z + 0.10), (0.36, z + 0.10), (0.07, z + 0.10), (0.07, z + 0.10), (0.07, z + 0.05)], 5), wood, 96, parent=sp)
    lathe("core", [(0.17, 0.08), (0.17, 0.94)], wood, 64, parent=sp)
    m = silk("th", 0.25)
    pts = [(0.177 * math.cos(t), 0.177 * math.sin(t), 0.40 + 0.0026 * t) for t in np.arange(0, 2 * math.pi * 12, 0.15)]
    wire(pts, m, 0.0075, sp)
    tail = [(0.185 + 0.20 * q + 0.02, -0.06 - 0.25 * q, 0.60 * (1 - q) ** 1.5 + 0.012) for q in np.linspace(0, 1, 30)]
    wire(curve_pts([(0.17, 0.59), (0.17, 0.59)], 2) and [(0.177, 0.0, 0.59)] + tail, m, 0.0075, sp)
    # cloth on a rod
    rod = cyl("rod", 0.05, 5.0, wood)
    rod.location, rod.rotation_euler = (-2.5, 0.55, 5.0), (0, math.pi / 2, 0)
    cm = pbr("cloth", (0.95, 0.47, 0.055), 0.40, 0.45, Sheen_Weight=0.6, Sheen_Roughness=0.35, Emission_Color=(*SILK, 1), Emission_Strength=0.03)
    t = cm.node_tree
    uv, mp, wa, wb = t.nodes.new("ShaderNodeUVMap"), t.nodes.new("ShaderNodeMapping"), t.nodes.new("ShaderNodeTexWave"), t.nodes.new("ShaderNodeTexWave")
    t.links.new(uv.outputs[0], mp.inputs[0])
    mp.inputs["Scale"].default_value = (34, 46, 1)
    wa.bands_direction, wb.bands_direction = "X", "Y"
    ad, bp = t.nodes.new("ShaderNodeMath"), t.nodes.new("ShaderNodeBump")
    for w_, q in ((wa, 0), (wb, 1)):
        w_.inputs["Scale"].default_value = 1.0
        t.links.new(mp.outputs[0], w_.inputs[0])
        t.links.new(w_.outputs[1], ad.inputs[q])
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.35, 0.01
    t.links.new(ad.outputs[0], bp.inputs["Height"])
    t.links.new(bp.outputs[0], t.nodes["Principled BSDF"].inputs["Normal"])
    # woven diamond pattern, a little darker than the ground
    ck = t.nodes.new("ShaderNodeTexChecker")
    mp2 = t.nodes.new("ShaderNodeMapping")
    mp2.inputs["Rotation"].default_value, mp2.inputs["Scale"].default_value = (0, 0, math.pi / 4), (5.5, 7.5, 1)
    t.links.new(uv.outputs[0], mp2.inputs[0])
    t.links.new(mp2.outputs[0], ck.inputs["Vector"])
    ck.inputs["Scale"].default_value = 1.0
    ck.inputs["Color1"].default_value, ck.inputs["Color2"].default_value = (0.98, 0.50, 0.06, 1), (0.86, 0.38, 0.04, 1)
    t.links.new(ck.outputs[0], t.nodes["Principled BSDF"].inputs["Base Color"])
    nx, nz = 180, 240
    U, Vv = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, nz))
    ids = np.arange(nx * nz).reshape(nz, nx)
    F = np.stack([ids[:-1, :-1], ids[1:, :-1], ids[1:, 1:], ids[:-1, 1:]], -1).reshape(-1, 4)
    cl = obj("cloth", np.zeros((nx * nz, 3)).tolist(), F.tolist(), cm, True)
    lay = cl.data.uv_layers.new()
    lay.data.foreach_set("uv", np.stack([U, Vv], -1).reshape(-1, 2)[F.reshape(-1)].reshape(-1))
    roll = cyl("roll", 1.0, 3.7, cm)
    area((-5.5, -2.0, 4), (0, 0, 2.5), 760, (1.0, 6), (1, 0.93, 0.85))
    area((4.5, -2.5, 3), (0, 0, 2.5), 360, (0.8, 6), (0.60, 0.54, 1.0))
    area((0.5, 4, 5), (0, 0, 2), 380, (3, 3), (1, 0.6, 0.25))
    area((0.5, -6, 6.5), (0, 0, 2.4), 120, (3, 2))
    cam = camera(34)

    def up(s, u):
        q = ease((s - 1.35) / 2.1)
        ln = mix(0.25, 4.55, q)
        amp = 0.30 * (0.15 + 0.75 * Vv) * (0.5 + 0.5 * q)
        y = 0.38 - amp * (np.sin(15 * U + 1.6 * np.sin(2.2 * Vv + 1.3 * s) + 0.5 * s) + 0.35 * np.sin(33 * U + 3 * Vv - 1.1 * s)) \
            - 0.10 * Vv * np.sin(5 * Vv - 3.0 * s)
        x = (U - 0.5) * 3.6 * (1 - 0.07 * Vv)
        cl.data.vertices.foreach_set("co", np.stack([x, y, 5.03 - ln * Vv], -1).reshape(-1).astype(np.float32))
        cl.data.update()
        rr = 0.05 + 0.20 * (1 - q)
        roll.location, roll.rotation_euler, roll.scale = (-1.67, 0.42, 5.05 - ln - rr * 0.6), (0, math.pi / 2, 0), (rr, rr, 0.905)
        roll.hide_render = q > 0.985
        z = ease((s - 0.9) / 2.0)
        look(cam, (mix(0.9, 0.0, z) + 0.35 * math.sin(0.5 * s) * z, mix(-4.5, -8.1, z), mix(0.95, 2.5, z)), (0.05 * (1 - z), mix(-1.9, 0, z), mix(0.62, 2.75, z)))
    updates.append(up)


def cover():
    pose = hung_car(0.016)
    cam = camera(34)

    def up(s, u):
        pose(0.62, 6.0, 0.0)
        look(cam, (-0.5, -7.6, 2.4), (0, 0, 4.35))
    updates.append(up)


reset()
globals()[shot]()
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
for o in [o for o in bpy.data.objects if o.modifiers]:   # bake the wheel-arch cuts once, not on every frame
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear()
    o.data = me
os.makedirs(OUT, exist_ok=True)
args = [int(a) for a in sys.argv[3:]]
rng_f = range(args[0], args[1] + 1) if len(args) == 2 else args or range(N)
sc = bpy.context.scene
for f in rng_f:
    path = f"{OUT}/{f:04d}.png"
    if os.path.exists(path):
        continue
    sc.cycles.seed = f
    for fn in updates:
        fn(f / FPS, f / max(1, N - 1))
    bpy.context.view_layer.update()
    sc.render.filepath = OUT + f"/tmp_{f:04d}.png"
    bpy.ops.render.render(write_still=True)
    os.replace(sc.render.filepath, path)
