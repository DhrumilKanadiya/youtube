"""3D scenes for the key-and-lock Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <out_dir> [first last | frame ...]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
The lock is a simplified, unbranded model cut in half at y = 0. Its key cuts are made up, not a real key's.
Shots 4 and 8 are each rendered in two parts (a, b) and joined by make_clips.py.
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
DUR = {"s1": 3.3, "s2": 4.6, "s3": 2.9, "s4a": 1.05, "s4b": 2.65, "s5": 5.6, "s6": 3.1, "s7": 4.85, "s8a": 1.7, "s8b": 2.4, "cover": 0.04}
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


def boolean(o, cutter):
    md = o.modifiers.new("cut", "BOOLEAN")
    md.operation, md.object, md.solver = "DIFFERENCE", cutter, "EXACT"
    cutter.hide_render = True


def cyl(name, r, h, m, parent=None):
    return lathe(name, [(0, 0), (r, 0), (r, 0), (r, h), (r, h), (0, h)], m, 64, parent=parent)


def sky(low, mid, top, at=(0.48, 0.60, 0.85)):
    r = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp.elements
    for e, c, p in zip(r, (low, mid, top), at):
        e.position, e.color = p, (*c, 1)



# ------------------------------------------------------------------ key and lock
# x = direction the key goes in, z = up. The cylinder (plug) is centred on z = 0; its edge (shear line) is z = PR.
PR, HR = 1.25, 2.0                       # plug radius, housing radius
PX = [1.15 + 1.0 * i for i in range(5)]  # pin positions
LEN = 6.1
CUTS = (0.30, -0.05, 0.42, 0.06, 0.52)   # height of the key under each pin
WRONG = (0.30, -0.05, 0.42, 0.52, 0.52)  # fourth cut is too high
REST = -0.22                             # lowest a pin can drop with no key
TOP = 3.75                               # chamber ceiling
GOLDK = (0.95, 0.52, 0.13)


def profile(cuts, n=420):
    """Top edge of the key blade as (x, z): flats under the pins, 45-degree slopes, ramp at the tip."""
    x = np.linspace(-0.55, 5.95, n)
    z = np.full(n, 0.66)
    for p, c in zip(PX, cuts):
        z = np.minimum(z, c + np.maximum(0, np.abs(x - p) - 0.15) * 1.05)
    return x, np.minimum(z, -0.45 + np.maximum(0, 5.95 - x) * 1.35)


def key(cuts=CUTS, mat=None, lod=False, parent=None):
    """Brass key, blade tip towards +x. Returns an empty."""
    E = empty("key")
    E.parent = parent
    mat = mat or bump(pbr("keybrass", GOLDK, 0.27, 0.88, Emission_Color=(*GOLDK, 1), Emission_Strength=0.07), 14, 0.04, 5, stretch=(0.25, 1, 1))
    x, z = profile(cuts, 90 if lod else 420)
    nb, th = len(x), 0.15
    # outline of the blade, extruded with a small bevel
    V, F = [], []
    for y, ins in ((-th, 0.045), (-th + 0.045, 0.0), (th - 0.045, 0.0), (th, 0.045)):
        V += [(a, y, b - ins) for a, b in zip(x, z)] + [(a, y, max(-0.78, -0.45 - (5.95 - a) * 1.2) + ins) for a in x]
    for k in range(3):
        b0, b1 = k * 2 * nb, (k + 1) * 2 * nb
        for i in range(nb - 1):
            F += [(b0 + i, b0 + i + 1, b1 + i + 1, b1 + i), (b0 + nb + i + 1, b0 + nb + i, b1 + nb + i, b1 + nb + i + 1)]
        F += [(b0 + nb - 1, b0 + 2 * nb - 1, b1 + 2 * nb - 1, b1 + nb - 1), (b0 + nb, b0, b1, b1 + nb)]
    for i in range(nb - 1):
        F.append((i, nb + i, nb + i + 1, i + 1))
        q = 6 * nb
        F.append((q + i, q + i + 1, q + nb + i + 1, q + nb + i))
    obj("blade", V, F, mat, False, E)
    dk = bpy.data.materials.get("groove") or pbr("groove", (0.30, 0.13, 0.03), 0.4, 1.0)
    for s in (-1, 1):       # milled groove along the blade
        y = s * (th + 0.002)
        g = box("groove", (-0.5, min(y, y - s * 0.02), -0.50), (5.45, max(y, y - s * 0.02), -0.36), dk)
        g.parent = E
    # shoulder + bow: rounded head with a hole
    sh = box("shoulder", (-0.85, -0.17, -1.02), (-0.5, 0.17, 0.92), mat)
    sh.parent = E
    n = 40 if lod else 120
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        c, s = math.cos(a), math.sin(a)
        f = (abs(c) ** 2.6 + abs(s) ** 2.6) ** (-1 / 2.6)
        out.append((-2.15 + 1.45 * f * c, 1.42 * f * s - 0.05))
    hole = [(-2.95 + 0.34 * math.cos(2 * math.pi * k / n), -0.05 + 0.50 * math.sin(2 * math.pi * k / n)) for k in range(n)]
    V, F = [], []
    lay = [(-0.20, 0.07), (-0.13, 0.0), (0.13, 0.0), (0.20, 0.07)]
    for y, ins in lay:
        V += [(-2.15 + (a + 2.15) * (1 - ins), y, b * (1 - ins)) for a, b in out]
        V += [(-2.95 + (a + 2.95) * (1 + ins * 1.5), y, b * (1 + ins)) for a, b in hole]
    for k in range(n):
        j = (k + 1) % n
        for l in range(3):
            o0, o1 = l * 2 * n, (l + 1) * 2 * n
            F += [(o0 + k, o0 + j, o1 + j, o1 + k), (o0 + n + j, o0 + n + k, o1 + n + k, o1 + n + j)]
        F += [(k, n + k, n + j, j), (6 * n + k, 6 * n + j, 7 * n + j, 7 * n + k)]
    obj("bow", V, F, mat, False, E)
    return E


def solid(name, r, h, m, seg=96):
    """Closed cylinder along +z (watertight, so cuts are exact)."""
    c = [(r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg)) for k in range(seg)]
    F = [(k, (k + 1) % seg, seg + (k + 1) % seg, seg + k) for k in range(seg)]
    return obj(name, [(x, y, 0) for x, y in c] + [(x, y, h) for x, y in c], F + [tuple(range(seg))[::-1], tuple(range(seg, 2 * seg))], m, False)


def xcyl(name, r, x0, x1, m, seg=96):
    o = solid(name, r, x1 - x0, m, seg)
    o.rotation_euler, o.location = (0, math.pi / 2, 0), (x0, 0, 0)
    return o


def bake(o):
    """Apply modifiers and transform now."""
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(o.matrix_world)
    o.modifiers.clear()
    o.data = me
    o.location, o.rotation_euler, o.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
    return o


def sub(o, *cutters, cutmat=None):
    for c in cutters:
        boolean(o, c)
        bake(o)
    for c in cutters:
        bpy.data.objects.remove(c)
    o.data.shade_flat()
    if cutmat:       # faces made by the cut get their own material
        for i, m in enumerate(o.data.materials):
            if m and m.name.startswith("tmp"):
                o.data.materials[i] = cutmat
    return o


class Lock:
    """Half-cut lock. set(key_x, turn, cuts) poses pins, springs and plug; key_x = 0 is fully in, None = no key."""

    def __init__(self, cuts=CUTS, key_cuts=CUTS, with_key=True):
        steel = bump(pbr("steel", (0.46, 0.47, 0.56), 0.34, 1.0), 9, 0.05, 5, stretch=(0.2, 1, 1))
        bronze = bump(pbr("bronze", (0.62, 0.24, 0.085), 0.36, 1.0), 9, 0.05, 5, stretch=(0.2, 1, 1))
        scut = bump(pbr("steelcut", (0.40, 0.42, 0.56), 0.42, 0.75), 7, 0.06, 6, stretch=(0.15, 1, 1))
        bcut = bump(pbr("bronzecut", (0.52, 0.17, 0.05), 0.45, 0.75), 7, 0.06, 6, stretch=(0.15, 1, 1))
        dummy = pbr("tmp", (1, 1, 1))
        big = lambda: box("half", (-9, -9, -9), (19, 0, 9), dummy)
        cut = lambda z0, z1, r=0.285: [self.zcyl(r, p, z0, z1, dummy) for p in PX]
        # housing: half a tube, built directly as a solid and then drilled
        n = 64
        arc = [(r * math.cos(t), r * math.sin(t)) for r, ts in ((HR, np.linspace(-math.pi / 2, math.pi / 2, n)), (PR + 0.02, np.linspace(math.pi / 2, -math.pi / 2, n))) for t in ts]
        m = len(arc)
        F = [(k, (k + 1) % m, m + (k + 1) % m, m + k) for k in range(m)] + [(k, 2 * n - 1 - k, 2 * n - 2 - k, k + 1) for k in range(n - 1)] \
            + [(m + k + 1, m + 2 * n - 2 - k, m + 2 * n - 1 - k, m + k) for k in range(n - 1)]
        h = obj("housing", [(0, y, z) for y, z in arc] + [(LEN, y, z) for y, z in arc], F, steel, False)
        h.data.materials.append(scut)
        h.data.polygons.foreach_set("material_index", [1 if k in (n - 1, m - 1) else 0 for k in range(len(F))])
        tower = box("tower", (0.35, -0.72, 0), (LEN - 0.25, 0.72, TOP + 0.42), steel)
        sub(h, *cut(0.5, TOP), cutmat=scut)
        sub(tower, xcyl("c", HR - 0.02, -1, LEN + 1, dummy), *cut(0.5, TOP), big(), cutmat=scut)
        self.rig = empty("plugrig")
        p = xcyl("plug", PR - 0.012, -0.12, LEN + 0.1, bronze)
        lip = xcyl("lip", PR + 0.22, -0.34, -0.06, bronze)
        for o in (p, lip):
            sub(o, box("slot", (-2, -0.20, -0.86), (LEN + 0.0, 0.20, 0.74), dummy), *(cut(REST, 2) if o is p else []), big(), cutmat=bcut)
            o.parent = self.rig
        self.cuts = cuts
        cop = pbr("copper", (1.0, 0.30, 0.10), 0.22, 1.0, Coat_Weight=0.4)
        chrome = pbr("chrome", (0.80, 0.84, 0.95), 0.14, 1.0)
        spr = pbr("spring", (0.75, 0.75, 0.80), 0.25, 1.0)
        self.red = pbr("red", (0.9, 0.02, 0.01), 0.3, 0.2, Emission_Color=(1, 0.03, 0.01, 1), Emission_Strength=0.0)
        self.low, self.up, self.spr = [], [], []
        for i, (x, c) in enumerate(zip(PX, cuts)):
            L = PR - c
            r = 0.255
            lo = lathe("low", curve_pts([(0, 0), (0.09, 0.0), (0.09, 0.0), (r, 0.19), (r, 0.19), (r, L - 0.03), (r, L - 0.03), (r - 0.03, L), (r - 0.03, L), (0, L)], 4), cop, 48, parent=self.rig)
            hi = lathe("top", curve_pts([(0, 0), (r - 0.03, 0), (r - 0.03, 0), (r, 0.03), (r, 0.03), (r, 0.92), (r, 0.92), (r - 0.05, 0.97), (r - 0.05, 0.97), (0, 0.97)], 4), chrome, 48)
            sp = wire([(0.19 * math.cos(t), 0.19 * math.sin(t), t / (2 * math.pi * 7)) for t in np.linspace(0, 2 * math.pi * 7, 190)], spr, 0.032)
            self.low.append(lo), self.up.append(hi), self.spr.append(sp)
        self.key = key(key_cuts, parent=self.rig) if with_key else None
        self.prof = profile(key_cuts)
        lm = emit("line", (1.0, 0.62, 0.12), 6.0)
        self.line = [ghost(box("line", (0.02, -0.30, PR - 0.03), (LEN, -0.285, PR + 0.03), lm))]
        self.line_on(0)

    def zcyl(self, r, x, z0, z1, m):
        o = solid("z", r, z1 - z0, m, 48)
        o.location = (x, 0, z0)
        return o

    def line_on(self, q):
        """q 0..1: the glowing edge line draws itself from left to right."""
        for o in self.line:
            o.hide_render = q <= 0.01
            o.scale = (max(q, 0.01), 1, 1)

    def set(self, key_x=None, turn=0.0, slack=0.0):
        self.rig.rotation_euler = (turn, 0, 0)
        if self.key:
            self.key.location = (key_x, 0, 0)
        for i, (x, c) in enumerate(zip(PX, self.cuts)):
            z = REST
            if key_x is not None:
                xs = np.linspace(x - 0.09, x + 0.09, 5) - key_x
                z = max(z, float(np.max(np.interp(xs, *self.prof, left=-9, right=-9))))
            self.low[i].location = (x, 0, z)
            t = z + PR - c
            self.up[i].location = (x, 0, t + 0.004)
            self.spr[i].location = (x, 0, t + 0.98)
            self.spr[i].scale = (1, 1, max(0.05, TOP - t - 0.98))


def lock_light(k=1.0):
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    bokeh(26, 12, 1.5, (8, 10), seed=9, k=0.55)
    c = (3, 0, 1)
    area((-5, -7, 7), c, 1500 * k, (1.5, 9), (1, 0.93, 0.85))
    area((11, -6, 3), c, 1000 * k, (1.2, 9), (0.60, 0.54, 1.0))
    area((3, 6, 9), c, 1500 * k, (8, 3), (1, 0.6, 0.25))
    area((3, -13, 6), c, 1500 * k, (14, 8), (1, 0.95, 0.9))


# ------------------------------------------------------------------ front door
def door(detail=True):
    """Front door in the plane x = 0, seen from -x; the lock is centred on the origin. 1 unit = about 5 mm, like the lock."""
    paint = bump(pbr("paint", (0.020, 0.022, 0.085), 0.42, 0.0, Coat_Weight=0.35, Coat_Roughness=0.28), 1.2, 0.10, 6, stretch=(1, 3, 0.15))
    brass = bump(pbr("dbrass", (0.90, 0.50, 0.16), 0.22, 1.0), 10, 0.03)
    box("door", (0.25, -26, -60), (3, 60, 60), paint)
    prof = curve_pts([(0, 0), (1.35, 0), (1.35, 0), (1.40, 0.10), (1.40, 0.10), (2.1, 0.16), (2.9, 0.12), (3.15, 0.0), (3.35, -0.10), (3.4, -0.45)], 8)
    o = lathe("rose", prof, brass, 160)
    o.rotation_euler = (0, -math.pi / 2, 0)
    o.location = (0.0, 0, 0)
    plug = empty("dplug")
    face = solid("face", 1.2, 0.2, bump(pbr("fbrass", (0.80, 0.42, 0.13), 0.30, 1.0), 20, 0.04), 128)
    face.rotation_euler = (0, -math.pi / 2, 0)
    bake(face)
    sub(face, box("slot", (-3, -0.19, -0.86), (3, 0.19, 0.74), paint))
    face.parent = plug
    blk = emit("hole", (0.004, 0.003, 0.006), 1.0)
    box("dark", (0.02, -0.5, -1.0), (0.04, 0.5, 1.0), blk).parent = plug
    # round knob below
    kn = lathe("knob", curve_pts([(3.1, 0), (3.0, 0.5), (3.0, 0.5), (1.1, 0.8), (1.0, 2.2), (2.2, 3.0), (3.0, 4.2), (2.7, 5.6), (1.4, 6.2), (0, 6.3)], 10), brass, 160)
    kn.rotation_euler, kn.location = (0, -math.pi / 2, 0), (0.25, 0, -13)
    return plug


def porch():
    """Warm porch light plus cool evening fill."""
    sky((0.006, 0.004, 0.022), (0.050, 0.022, 0.130), (0.010, 0.006, 0.035), (0.30, 0.52, 0.85))
    area((-12, -14, 14), (0, 0, 0), 9000, (3, 10), (1, 0.72, 0.42))
    area((-16, 10, 2), (0, 0, 0), 4200, (3, 14), (0.52, 0.50, 1.0))
    area((-9, -3, -14), (0, 0, -3), 1500, (8, 2), (1, 0.55, 0.28))
    area((-22, -4, 6), (0, 0, 0), 3000, (8, 8))


KEY0 = -7.0      # key position on shot 1's first frame (and shot 8's last)
CAM0 = ((-20.0, -14.5, 6.2), (-4.6, -0.6, -0.6))


def s1():
    porch()
    plug = door()
    k = key(parent=plug)
    cam = camera(34)

    def up(s, u):
        k.location = (-0.2 + KEY0 * (1 - ease((s + 0.25) / 1.75)) / (1 - ease(0.25 / 1.75)), 0, 0)
        plug.rotation_euler = (math.radians(88) * ease((s - 1.75) / 0.9), 0, 0)
        q = ease(u)
        look(cam, Vector(CAM0[0]).lerp(Vector((-12.8, -9.8, 3.4)), q), Vector(CAM0[1]).lerp(Vector((-1.9, 0.0, -0.2)), q))
    updates.append(up)


def s8b():
    """Key floats and turns in front of the lock, then settles into shot 1's first frame."""
    porch()
    plug = door()
    k = key(parent=plug)
    cam = camera(34)
    d = DUR["s8b"]

    def up(s, u):
        q = ease(s / (d - 0.05))
        k.location = (mix(-9.8, -0.2 + KEY0, q), mix(-1.2, 0, q), mix(0.9, 0, q))
        k.rotation_euler = (mix(-1.9, 0, q), 0, mix(0.35, 0, q))
        look(cam, Vector((-18.5, -9.0, 2.6)).lerp(Vector(CAM0[0]), q), Vector((-7.4, -1.0, 0.5)).lerp(Vector(CAM0[1]), q))
    updates.append(up)


def cover():
    porch()
    plug = door()
    k = key(parent=plug)
    cam = camera(34)

    def up(s, u):
        k.location = (-3.6, 0, 0)
        look(cam, (-16.0, -12.5, 5.0), (-2.9, -0.2, 2.2))
    updates.append(up)


def s2():
    lock_light()
    L = Lock(with_key=False)
    cam = camera(34)

    def up(s, u):
        L.set(None)
        # a small ripple shows the springs are live
        for i in range(5):
            b = 0.16 * max(0.0, math.sin(math.pi * min(1, max(0, (s - 0.9 - 0.30 * i) / 0.42))))
            for o in (L.low[i], L.up[i], L.spr[i]):
                o.location.z += b
            L.spr[i].scale.z -= b
        q = ease(u)
        look(cam, (mix(-1.4, 4.9, q), mix(-9.4, -11.2, q), mix(3.6, 2.9, q)), (mix(1.9, 3.3, q), 0, mix(1.55, 1.25, q)))
    updates.append(up)


def s3():
    lock_light()
    L = Lock()
    cam = camera(34)

    def up(s, u):
        L.set(-6.3 * (1 - ease((s + 0.15) / 1.55)))
        L.line_on(ease((s - 1.35) / 0.45))
        q = ease(u)
        look(cam, (mix(0.2, 2.6, q), mix(-14.5, -11.6, q), mix(3.4, 2.5, q)), (mix(1.5, 2.9, q), 0, mix(0.9, 1.2, q)))
    updates.append(up)


def s4a():
    lock_light()
    L = Lock()
    cam = camera(34)

    def up(s, u):
        L.set(0, math.radians(84) * ease((s - 0.02) / 0.9))
        L.line_on(1)
        look(cam, (mix(-4.6, -5.4, u), mix(-11.4, -10.6, u), mix(4.6, 4.2, u)), (1.6, 0, 0.75))
    updates.append(up)


def s4b():
    """Same lock, wrong key: the fourth stack sits across the edge and blocks it."""
    lock_light()
    L = Lock(key_cuts=WRONG)
    for o in (L.low[3], L.up[3]):
        o.data.materials.clear()
        o.data.materials.append(L.red)
    gl = L.red.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    cam = camera(34)

    def up(s, u):
        t = s - 0.45
        a = 0.0
        for st in (0.0, 0.75, 1.5):
            if 0 <= t - st < 0.5:
                a = math.radians(3.2) * math.sin(math.pi * (t - st) / 0.5) ** 0.6
        L.set(0, a)
        L.line_on(1)
        gl.default_value = 0.12 + 0.38 * ease(s / 0.4) * (0.75 + 0.25 * math.sin(7 * s))
        q = ease(u)
        look(cam, (mix(2.0, 3.3, q), mix(-12.2, -8.6, q), mix(2.8, 2.3, q)), (mix(2.8, 3.75, q), 0, mix(1.2, 1.3, q)))
    updates.append(up)


def rand_cuts(rng):
    return tuple(rng.choice((-0.10, 0.03, 0.16, 0.29, 0.42, 0.55)) for _ in range(5))


def s5():
    """Pull back from one key to a wall of them, each with its own edge."""
    sky((0.006, 0.004, 0.022), (0.060, 0.022, 0.150), (0.008, 0.005, 0.030), (0.30, 0.52, 0.85))
    wall = bump(pbr("wall", (0.030, 0.018, 0.075), 0.5), 0.6, 0.06)
    obj("wall", [(-200, 1.3, -200), (200, 1.3, -200), (200, 1.3, 200), (-200, 1.3, 200)], [(0, 1, 2, 3)], wall, False)
    rng = random.Random(4)
    mats = [pbr(f"k{i}", c, r, 1.0) for i, (c, r) in enumerate(((GOLDK, 0.24), ((0.90, 0.46, 0.10), 0.28), ((0.86, 0.50, 0.20), 0.22), ((0.72, 0.72, 0.80), 0.22)))]
    protos = [[o for o in key(rand_cuts(rng), mats[3 if q % 9 == 5 else q % 3], lod=q > 0).children] for q in range(54)]
    hooks = pbr("hook", (0.5, 0.5, 0.6), 0.3, 1.0)
    hk = xcyl("hook", 0.10, 0, 1.6, hooks, 16)
    hk.hide_render = True
    K = []
    for r in range(-19, 20):
        for c in range(-15, 16):
            E = empty("k")
            for p in protos[0 if r == c == 0 else rng.randrange(1, 54)]:
                o = bpy.data.objects.new("i", p.data)
                bpy.context.collection.objects.link(o)
                o.parent = E
            h = bpy.data.objects.new("h", hk.data)
            bpy.context.collection.objects.link(h)
            X, Z = c * 3.7, r * 10.4 + (5.2 if c % 2 else 0)
            h.location, h.rotation_euler = (X, -0.25, Z + 0.28), (0, 0, math.pi / 2)
            E.location = (X, 0, Z)
            K.append((E, X, Z, rng.uniform(0, 6.3)))
    for ps in protos:
        for p in ps:
            p.hide_render = True
    area((-30, -45, 40), (0, 0, 0), 60000, (10, 40), (1, 0.93, 0.85))
    area((38, -40, -5), (0, 0, 0), 32000, (8, 50), (0.60, 0.54, 1.0))
    area((-4, -14, 9), (0, 0, -4), 2200, (4, 4), (1, 0.85, 0.65))
    area((0, -70, 0), (0, 0, 0), 30000, (40, 60))
    cam = camera(34)

    def up(s, u):
        for E, X, Z, ph in K:
            # blade hangs down; the head's hole sits on the hook
            w = 0.05 * math.sin(2.1 * s + ph)
            g = math.exp(-((math.hypot(X, Z) - 26 * (s - 0.8)) / 5.0) ** 2)     # a wave of glints runs outwards
            E.rotation_euler = (0, math.pi / 2 + w, 0)
            E.rotation_euler = (Euler((0, 0, 0.30 * math.sin(1.3 * s + ph) + 0.9 * g)).to_matrix() @ Euler((0, math.pi / 2 + w, 0)).to_matrix()).to_euler()
            E.location = (X, 0, Z - 2.95)
        q = ease(s / 5.2) ** 1.25
        d = 15 * (100 / 15) ** q
        look(cam, (mix(-3.0, 0, q), -d, mix(-4.0, 0, q)), (0, 0, mix(-4.4, 0, q)))
    updates.append(up)


# ------------------------------------------------------------------ houses
def house_mesh(mats, v=0):
    """Tiny house, about 1 unit wide, as one mesh: walls, roof, lit windows, door."""
    V, F, M = [], [], []

    def bx(lo, hi, m):
        b = len(V)
        V.extend((x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1])))
        for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
            F.append(tuple(b + i for i in f))
            M.append(m)
    w, d, h = ((0.50, 0.38, 0.42), (0.42, 0.44, 0.60), (0.60, 0.36, 0.38))[v % 3]
    bx((-w, -d, 0), (w, d, h), 0)
    b, o = len(V), 0.07
    rz = h + 0.36
    V.extend([(-w - o, -d - o, h), (w + o, -d - o, h), (w + o, d + o, h), (-w - o, d + o, h), (-w - o, 0, rz), (w + o, 0, rz)])
    for f in ((0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)):
        F.append(tuple(b + i for i in f))
        M.append(1)
    bx((w * 0.45, 0.05, h), (w * 0.45 + 0.12, 0.17, rz + 0.10), 0)
    for x in (-0.68, 0.42):
        bx((x * w - 0.02, -d - 0.012, 0.15), (x * w + 0.17, -d, 0.33), 2)
    bx((-0.07, -d - 0.015, 0), (0.08, -d, 0.26), 3)
    for s in (-1, 1):
        x0, x1 = sorted((s * w, s * (w + 0.012)))
        bx((x0, -0.10, 0.15), (x1, 0.10, 0.33), 2)
    me = bpy.data.meshes.new("house")
    me.from_pydata(V, [], F)
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", M)
    return me


def town():
    """Endless evening town. Returns (glow setter, list of plot centres)."""
    sky((0.010, 0.006, 0.035), (0.24, 0.085, 0.30), (0.010, 0.006, 0.045), (0.46, 0.515, 0.80))
    bokeh(70, 330, 120, (130, 85), (0.25, 0.65), seed=2, k=1.2)     # a few stars
    g = bump(pbr("ground", (0.016, 0.014, 0.045), 0.8), 0.4, 0.1)
    obj("ground", [(-400, -60, 0), (400, -60, 0), (400, 600, 0), (-400, 600, 0)], [(0, 1, 2, 3)], g, False)
    wins = [emit(f"win{i}", c, 1) for i, c in enumerate(((1.0, 0.50, 0.14), (1.0, 0.62, 0.26), (1.0, 0.40, 0.09)))]
    walls = [pbr(f"wl{i}", c, 0.7) for i, c in enumerate(((0.16, 0.13, 0.26), (0.24, 0.17, 0.24), (0.12, 0.13, 0.28)))]
    roof = [pbr(f"rf{i}", c, 0.6) for i, c in enumerate(((0.055, 0.035, 0.11), (0.10, 0.04, 0.085), (0.035, 0.040, 0.12)))]
    dr = pbr("dr", (0.35, 0.10, 0.03), 0.5)
    meshes = [house_mesh((walls[(i // 3) % 3], roof[(i // 2) % 3], wins[i % 3], dr), i) for i in range(12)]
    rng = random.Random(11)
    plots = []
    for j in range(150):
        y = j * 1.75 - 8 + (j // 2) * 0.9
        span = int(16 + 0.42 * max(0, y) / 1.7) + 4
        for i in range(-min(span, 62), min(span, 62) + 1):
            x = i * 1.72 + (i // 6) * 0.9 + rng.uniform(-0.1, 0.1)
            o = bpy.data.objects.new("h", rng.choice(meshes))
            bpy.context.collection.objects.link(o)
            o.location, o.rotation_euler = (x, y, 0), (0, 0, (0 if j % 2 else math.pi) if rng.random() < 0.0 else rng.uniform(-0.05, 0.05))
            s = rng.uniform(0.85, 1.1)
            o.scale = (s, s, s)
            plots.append((x, y, o))
    sun = bpy.data.objects.new("moon", bpy.data.lights.new("moon", "SUN"))
    bpy.context.collection.objects.link(sun)
    sun.data.energy, sun.data.color, sun.rotation_euler, sun.data.angle = 1.1, (0.55, 0.52, 1.0), (math.radians(52), 0, math.radians(-38)), 0.1
    back = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND"][0]

    def glow(k, moon=1.0):
        for m, b in zip(wins, (4.5, 3.6, 4.0)):
            m.node_tree.nodes["Emission"].inputs[1].default_value = b * k
        sun.data.energy = 1.1 * moon
        back.inputs[1].default_value = 0.3 + 0.7 * moon
    return glow, plots


def s6():
    glow, _ = town()
    cam = camera(40)

    def up(s, u):
        glow(1.25)
        q = ease(s / 2.9)
        look(cam, (mix(0.6, 0.0, q), mix(-10.5, -14.0, q), mix(1.5, 15.0, q)), (0, mix(10, 24, q), mix(0.9, 0.0, q)))
    updates.append(up)


SPOT = ((-3.4, 7.0), (7.4, 38.0))        # where the two matching houses stand


def match_scene():
    glow, plots = town()
    hot = []
    gold = emit("goldwin", (1.0, 0.45, 0.07), 1)
    hw = pbr("hotwall", (0.95, 0.42, 0.10), 0.5, Emission_Color=(1.0, 0.36, 0.06, 1), Emission_Strength=0.9)
    hr = pbr("hotroof", (0.45, 0.12, 0.04), 0.5, Emission_Color=(1.0, 0.30, 0.05, 1), Emission_Strength=0.25)
    me = house_mesh((hw, hr, gold, hr), 0)
    km = pbr("kgold", GOLDK, 0.25, 1.0, Emission_Color=(1.0, 0.45, 0.08, 1), Emission_Strength=0.55)
    for i, (sx, sy) in enumerate(SPOT):
        x, y, o = min(plots, key=lambda p: math.hypot(p[0] - sx, p[1] - sy))
        h = bpy.data.objects.new("hot", me)
        bpy.context.collection.objects.link(h)
        h.location = (x, y, 0)
        size = (1.0, 2.3)[i]
        h.scale = (1.12 * size ** 0.45,) * 3
        k = key(CUTS, km)
        k.scale = (0.42 * size,) * 3
        d = bpy.data.lights.new("hl", "POINT")
        d.color, d.shadow_soft_size = (1.0, 0.48, 0.12), 0.5
        l = bpy.data.objects.new("hl", d)
        bpy.context.collection.objects.link(l)
        l.location = (x, y - 1.3 * size, 1.7 * size)
        hot.append((o, h, k, d, x, y, size))
    gold.node_tree.nodes["Emission"].inputs[1].default_value = 9
    area((-14, -16, 18), (0, 12, 3), 5200, (5, 12), (1, 0.9, 0.8))
    return glow, hot


def pose_hot(h, s, on, keys=1.0):
    o, hh, k, d, x, y, z = h
    o.hide_render, hh.hide_render = on > 0.02, on <= 0.02
    d.energy = 260 * on * z * z
    k.location = (x, y - 0.2, (3.1 + 0.10 * math.sin(2 * s)) * z)
    k.scale = (max(0.001, 0.42 * z * keys),) * 3
    k.rotation_euler = (Euler((0, 0, 0.9 * math.sin(1.25 * s - 0.9))).to_matrix() @ Euler((0, math.pi / 2, 0)).to_matrix()).to_euler()
    for c in k.children:
        c.hide_render = keys < 0.02


FIELD = ((-1.2, -10.5, 10.5), (1.0, 14.5, 1.8))


def s7():
    glow, hot = match_scene()
    cam = camera(40)

    def up(s, u):
        q = ease(s / 1.0)
        glow(mix(1.25, 0.28, q), mix(1, 0.55, q))
        a, b = ease((s - 0.75) / 0.5), ease((s - 2.0) / 0.5)
        pose_hot(hot[0], s, a, a)
        pose_hot(hot[1], s, b, b)
        q = ease(u)
        look(cam, Vector((-1.2, -13.0, 13.0)).lerp(Vector(FIELD[0]), q), Vector((0.6, 17.0, 1.0)).lerp(Vector(FIELD[1]), q))
    updates.append(up)


def s8a():
    """The far house fades back into the crowd."""
    glow, hot = match_scene()
    cam = camera(40)

    def up(s, u):
        q = ease(s / 1.3)
        glow(mix(0.28, 1.25, q), mix(0.55, 1, q))
        pose_hot(hot[0], s + 1, 1, 1)
        pose_hot(hot[1], s + 1, 1 - ease(s / 0.9), 1 - ease(s / 0.7))
        look(cam, Vector(FIELD[0]) + Vector((0.8 * u, -1.2 * u, 1.6 * u)), Vector(FIELD[1]) + Vector((0.8 * u, 2 * u, 0)))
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
