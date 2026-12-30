"""3D scenes for the giant-straw Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <out_dir> [first last | frame ...]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
City shots: 1 unit = 1 m and all heights are real (straw 10.67 m, water limit about 10.1 m at 20 C); the widths of
the straw and glass are enlarged so they can be seen. Tree shot: 1 unit = 10 m, tree 116 m, straw 10.67 m.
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
DUR = {"s1": 3.5, "s2": 3.9, "s3": 3.0, "s4": 3.1, "s5": 2.8, "s6": 2.7, "s7": 7.4, "s8": 3.0, "cover": 0.04}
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

def starfield(n, dist, size, seed=3):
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
        verts += [tuple(p * dist + (a * math.cos(i * math.pi / 3) + b * math.sin(i * math.pi / 3)) * s) for i in range(6)]
        faces.append(tuple(range(k, k + 6)))
    return ghost(obj("stars", verts, faces, emit("star", (0.85, 0.9, 1.0), 1.6), False))



def ridge(n, size, seed):
    """Ridged fractal noise height field, 0..1."""
    rng = np.random.default_rng(seed)
    out, amp = np.zeros((n, n)), 1.0
    ax = np.linspace(0, 1, n)
    for o in range(8):
        m = int(size * 2 ** o) + 2
        g = rng.uniform(-1, 1, (m + 1, m + 1))
        x = ax * (m - 1)
        i = np.minimum(x.astype(int), m - 1)
        f = x - i
        f = f * f * (3 - 2 * f)
        gx = g[i] * (1 - f)[:, None] + g[i + 1] * f[:, None]
        v = gx[:, i] * (1 - f)[None] + gx[:, i + 1] * f[None]
        out += amp * (1 - np.abs(v)) if o < 6 else amp * v * 0.5
        amp *= 0.48
    return (out - out.min()) / (out.max() - out.min())




# ------------------------------------------------------------------ props
AQUA = (0.02, 0.62, 0.95)
STRAW, LIMIT, TEST = 10.67, 10.1, 7.0


def sky(low, mid, top, at=(0.48, 0.60, 0.85)):
    r = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp.elements
    for e, c, p in zip(r, (low, mid, top), at):
        e.position, e.color = p, (*c, 1)


def clear(name, tint=(0.75, 0.85, 1.0), edge=0.9, stripes=None, base=0.05):
    """See-through glass or plastic without slow refraction. stripes=(turns per unit, share) adds a gold spiral."""
    g = Nodes(name)
    lw = g.n("LayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    gl, tr, em, ad, ms = g.n("BsdfGlossy"), g.n("BsdfTransparent"), g.n("Emission"), g.n("AddShader"), g.n("MixShader")
    gl.inputs["Color"].default_value, gl.inputs["Roughness"].default_value = (*tint, 1), 0.05
    em.inputs[0].default_value, em.inputs[1].default_value = (*tint, 1), 0.16
    g.put(ad.inputs[0], gl.outputs[0])
    g.put(ad.inputs[1], em.outputs[0])
    g.put(ms.inputs[0], g.math("ADD", g.math("MULTIPLY", g.math("POWER", lw.outputs["Facing"], 2.2), edge), base, True))
    g.put(ms.inputs[1], tr.outputs[0])
    g.put(ms.inputs[2], ad.outputs[0])
    out = ms.outputs[0]
    if stripes:
        tc, sp, b, m2 = g.n("TexCoord"), g.n("SeparateXYZ"), g.n("BsdfPrincipled"), g.n("MixShader")
        g.put(sp.inputs[0], tc.outputs["Object"])
        a = g.math("DIVIDE", g.math("ARCTAN2", sp.outputs[1], sp.outputs[0]), 2 * math.pi)
        f = g.math("FRACT", g.math("ADD", g.math("ADD", a, 1.0), g.math("MULTIPLY", sp.outputs[2], stripes[0])))
        b.inputs["Base Color"].default_value = (1.0, 0.27, 0.03, 1)
        b.inputs["Roughness"].default_value = 0.25
        b.inputs["Emission Color"].default_value = (1.0, 0.27, 0.03, 1)
        b.inputs["Emission Strength"].default_value = 0.25
        g.put(m2.inputs[0], g.math("LESS_THAN", f, stripes[1]))
        g.put(m2.inputs[1], out)
        g.put(m2.inputs[2], b.outputs[0])
        out = m2.outputs[0]
    return g.finish(out)


def water_mat(glow=0.55):
    return pbr("water", AQUA, 0.08, Coat_Weight=1.0, Coat_Roughness=0.03, Emission_Color=(*AQUA, 1), Emission_Strength=glow)


def straw(loc, r, length, turns, parent=None, share=0.2):
    o = ghost(lathe("straw", [(r, 0), (r, length), (r * 0.93, length), (r * 0.93, length - 0.02 * r)],
                    clear("straw", stripes=(turns, share)), 48, parent=parent))
    o.location = loc
    return o


def column(loc, r, parent=None, glow=0.55):
    """Water inside a straw. Returns set(height)."""
    o = lathe("col", [(0, 0), (r, 0), (r, 0), (r, 1), (r, 1), (0, 1)], water_mat(glow), 32, parent=parent)
    o.location = loc
    o.visible_shadow = False

    def height(h):
        o.scale = (1, 1, max(h, 1e-3))
    return height


def glass(loc, R, Hh, fill):
    """Tumbler of water with its base at loc."""
    p = curve_pts([(0, 0.0), (R * 0.80, 0.0), (R * 0.80, 0.0), (R * 0.86, 0.02 * Hh), (R, Hh), (R, Hh), (R * 0.955, Hh), (R * 0.955, Hh),
                   (R * 0.82, 0.09 * Hh), (R * 0.82, 0.09 * Hh), (0, 0.08 * Hh)], 6)
    ghost(lathe("glass", p, clear("glass", (0.80, 0.90, 1.0), 1.0, base=0.06), 96)).location = loc
    g = Nodes("drink")  # water you can see into: tinted, brighter toward the rim
    lw, tr, em, gl, ms, ad = g.n("LayerWeight"), g.n("BsdfTransparent"), g.n("Emission"), g.n("BsdfGlossy"), g.n("MixShader"), g.n("AddShader")
    lw.inputs["Blend"].default_value = 0.4
    tr.inputs[0].default_value = (0.35, 0.80, 1.0, 1)
    em.inputs[0].default_value, em.inputs[1].default_value = (*AQUA, 1), 0.55
    gl.inputs[0].default_value, gl.inputs["Roughness"].default_value = (0.3, 0.3, 0.3, 1), 0.04
    g.put(ad.inputs[0], em.outputs[0])
    g.put(ad.inputs[1], gl.outputs[0])
    g.put(ms.inputs[0], g.math("ADD", g.math("MULTIPLY", lw.outputs["Facing"], 0.5), 0.22, True))
    g.put(ms.inputs[1], tr.outputs[0])
    g.put(ms.inputs[2], ad.outputs[0])
    m = g.finish(ms.outputs[0])

    def rad(z):
        return R * (0.80 + 0.145 * z / Hh)
    w = lathe("drink", [(0, 0.1 * Hh), (rad(0.1 * Hh), 0.1 * Hh), (rad(0.1 * Hh), 0.1 * Hh), (rad(fill), fill), (rad(fill), fill), (0, fill)], m, 96)
    w.location = loc
    return ghost(w)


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


def building(x, y, w, d, seed=2):
    """Three storeys of brick, 9.6 m tall, with lit windows."""
    wall = pbr("brick", (0.30, 0.10, 0.07), 0.8)
    t = wall.node_tree
    b, tc, mp = t.nodes.new("ShaderNodeTexBrick"), t.nodes.new("ShaderNodeTexCoord"), t.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.pi / 2, 0, 0)
    b.inputs["Color1"].default_value, b.inputs["Color2"].default_value = (0.36, 0.11, 0.07, 1), (0.22, 0.07, 0.06, 1)
    b.inputs["Mortar"].default_value, b.inputs["Scale"].default_value = (0.13, 0.09, 0.10, 1), 2.2
    t.links.new(tc.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], b.inputs["Vector"])
    t.links.new(b.outputs[0], t.nodes["Principled BSDF"].inputs["Base Color"])
    trim = pbr("trim", (0.55, 0.50, 0.52), 0.6)
    dark = pbr("pane", (0.02, 0.02, 0.05), 0.08)
    lit = [emit("lit", c, k) for c, k in (((1.0, 0.55, 0.20), 2.0), ((1.0, 0.66, 0.34), 1.3))]
    box("wall", (x, y, 0), (x + w, y + d, 9.6), wall)
    box("cap", (x - 0.2, y - 0.25, 9.6), (x + w + 0.2, y + d, 9.95), trim)
    rng = random.Random(seed)
    n = int(w // 1.7)
    for f in range(3):
        box("band", (x - 0.06, y - 0.08, f * 3.2 - 0.09), (x + w + 0.06, y, f * 3.2 + 0.09), trim)
        for i in range(n):
            cx, z = x + (i + 0.5) * w / n, f * 3.2 + 0.95
            box("frame", (cx - 0.56, y - 0.10, z - 0.1), (cx + 0.56, y - 0.01, z + 1.72), trim)
            box("win", (cx - 0.46, y - 0.12, z), (cx + 0.46, y - 0.10, z + 1.62), rng.choice(lit + [dark]))
            box("bar", (cx - 0.03, y - 0.15, z), (cx + 0.03, y - 0.12, z + 1.62), trim)
            box("bar", (cx - 0.46, y - 0.15, z + 0.8), (cx + 0.46, y - 0.12, z + 0.86), trim)


SURF = 0.62  # height of the water surface in the glass; every height is measured from here


def city(scale=True):
    sky((0.62, 0.22, 0.20), (0.20, 0.07, 0.30), (0.012, 0.010, 0.060), (0.47, 0.57, 0.80))
    g = bump(pbr("street", (0.035, 0.03, 0.06), 0.28), 3.0, 0.08)
    obj("street", [(-80, -40, 0), (80, -40, 0), (80, 90, 0), (-80, 90, 0)], [(0, 1, 2, 3)], g, False)
    building(1.2, 1.0, 5.4, 5)
    rng = random.Random(9)  # far skyline with small lit windows
    far = pbr("far", (0.03, 0.02, 0.07), 0.9)
    spark = emit("spark", (1.0, 0.55, 0.22), 1.1)
    for i in range(16):
        x, w, y, h = -34 + i * 4.6, rng.uniform(3, 5.5), rng.uniform(38, 52), rng.uniform(5, 13)
        box("far", (x, y, 0), (x + w, y + 4, h), far)
        for k in range(int(h * 1.4)):
            a, z = x + rng.uniform(0.3, w - 0.6), rng.uniform(0.8, h - 0.8)
            ghost(box("sp", (a, y - 0.1, z), (a + 0.28, y - 0.05, z + 0.4), spark))
    area((-9, -13, 11), (0, 0, 5), 2600, (5, 7), (0.80, 0.80, 1.0))
    area((-3, -7, 1.6), (-0.6, 0, 0.6), 130, (2, 2), (1.0, 0.72, 0.45))
    area((9, 9, 13), (-1, 0, 7), 1500, (4, 4), (1.0, 0.5, 0.25))
    P = (-0.7, -1.2, 0)
    glass(P, 0.52, 0.98, SURF)
    straw((P[0], P[1], 0.10), 0.155, STRAW + SURF - 0.10, 0.7)
    col = column((P[0], P[1], 0.12), 0.130)
    if scale:
        m = emit("tick", (0.80, 0.80, 1.0), 1.3)
        for ft in range(0, 36, 5):
            z, big = SURF + ft * 0.3048, ft % 10 == 0
            ghost(box("tick", (P[0] - (0.95 if big else 0.72), P[1], z - 0.022), (P[0] - 0.40, P[1] + 0.02, z + 0.022), m))
            if big:
                text(f"{ft} ft", (P[0] - 1.08, P[1], z), 0.40, m, "RIGHT")
    return P, (lambda h: col(SURF - 0.12 + h))


def marker(P, h, on):
    """Gold bar and pointer on the right of the straw at height h (metres above the water)."""
    m = emit("gold", (1.0, 0.40, 0.04), 2.6)
    z = SURF + h
    o = ghost(obj("mark", [(P[0] + 0.24, P[1] - 0.3, z), (P[0] + 0.62, P[1] - 0.3, z + 0.20), (P[0] + 0.62, P[1] - 0.3, z + 0.06), (P[0] + 1.5, P[1] - 0.3, z + 0.06),
                           (P[0] + 1.5, P[1] - 0.3, z - 0.06), (P[0] + 0.62, P[1] - 0.3, z - 0.06), (P[0] + 0.62, P[1] - 0.3, z - 0.20)],
                  [(0, 1, 2, 3, 4, 5, 6)], m, False))
    updates.append(lambda s, u: setattr(o, "hide_render", s < on))
    return o


# ------------------------------------------------------------------ shots
LOW = ((0.35, -4.3, 0.42), (-0.62, -1.2, 1.55))   # first frame of shot 1 and last frame of shot 8
WIDE = ((-0.6, -22.8, 4.4), (0.25, 0, 6.0))


def crane(cam, z):
    """z = 0 at the glass, 1 at the wide view."""
    look(cam, Vector(LOW[0]).lerp(Vector(WIDE[0]), z), Vector(LOW[1]).lerp(Vector(WIDE[1]), min(1, z * 1.35)))


def s1():
    P, h = city(False)
    cam = camera(34)

    def up(s, u):
        h(0.5 + 1.1 * ease(s / 1.2) - 0.9 * ease((s - 1.9) / 0.8))
        z = ease((s - 0.10) / 1.75)
        crane(cam, z ** 1.5)
        if s > 1.85:
            cam.location.x += 0.35 * (s - 1.85)
    updates.append(up)


def s3():
    P, h = city()
    cam = camera(34)
    marker(P, TEST, 1.55)

    def up(s, u):
        q = min(1, s / 1.6)
        h(0.4 + (TEST - 0.4) * (1 - (1 - q) ** 2.2) + 0.10 * math.sin(9 * s) * (s > 1.6) * math.exp(-(s - 1.6) * 1.6))
        look(cam, (-0.8, -23.4 + 1.0 * u, 4.4), (0.0, 0, 6.0))
    updates.append(up)


def s4():
    P, h = city()
    cam = camera(34)
    steel = pbr("steel", (0.62, 0.62, 0.70), 0.22, 0.95)
    z0 = SURF + STRAW
    e = empty("pump")
    e.location = (P[0], P[1], z0)
    lathe("cap", curve_pts([(0.0, -0.05), (0.20, -0.05), (0.20, -0.05), (0.22, 0.10), (0.36, 0.22), (0.36, 0.95), (0.36, 0.95), (0.28, 1.06), (0, 1.08)]), steel, 64, parent=e)
    lathe("ring", [(0.37, 0.50), (0.39, 0.50), (0.39, 0.66), (0.37, 0.66)], pbr("or", (1.0, 0.27, 0.03), 0.3), 64, parent=e)
    for k, r, z, mt in ((0, 0.20, -0.40, pbr("dial", (0.95, 0.95, 0.98), 0.4)),):
        v = [(r * math.cos(a * math.pi / 24), z, 0.58 + r * math.sin(a * math.pi / 24)) for a in range(48)]
        obj("dial", v, [tuple(range(48))], mt, False, e)
    nd = obj("needle", [(-0.016, 0, 0), (0.016, 0, 0), (0, 0, 0.17)], [(0, 1, 2)], emit("nd", (0.9, 0.05, 0.02), 1.5), False, e)
    nd.location = (0, -0.42, 0.58)
    marker(P, LIMIT, 1.55)

    def up(s, u):
        q = min(1, max(0, s - 0.15) / 1.4)
        h(TEST + (LIMIT - TEST) * (1 - (1 - q) ** 2) + 0.05 * math.sin(11 * s) * (s > 1.55) * math.exp(-(s - 1.55) * 1.8))
        nd.rotation_euler = (0, mix(2.0, -2.1, ease(q)) + 0.04 * math.sin(40 * s), 0)
        e.location = (P[0] + 0.012 * math.sin(63 * s), P[1], z0)
        z = ease((s - 1.0) / 1.7)
        look(cam, Vector((-0.8, -22.4, 4.4)).lerp(Vector((-0.6, -11.5, 9.4)), z), Vector((0.0, 0, 6.0)).lerp(Vector((-0.35, 0, 10.3)), z))
    updates.append(up)


def s8():
    P, h = city(False)
    cam = camera(34)

    def up(s, u):
        h(mix(LIMIT, 0.5, ease((s - 0.2) / 2.3)))
        crane(cam, ease((2.85 - s) / 2.5) ** 1.5)
    updates.append(up)


def table():
    floor()
    studio(1.0, 0.7)
    bokeh(30, 9, 2.6, (5, 5.5), k=0.9)


def s2():
    """Close-up, 1 unit = 1 glass height. Gold arrows press on the surface; water climbs the straw."""
    table()
    P, F = (0, 0, 0), 1.12
    glass(P, 0.66, 1.55, F)
    straw((0, 0, 0.18), 0.125, 7, 0.75, share=0.18)
    col = column((0, 0, 0.2), 0.105)
    m = emit("gold", (1.0, 0.36, 0.03), 2.4)
    ar = []
    for i in range(6):
        a = math.pi / 3 * i + 0.45
        o = ghost(lathe("arrow", [(0, 0), (0.085, 0.15), (0.085, 0.15), (0.034, 0.15), (0.034, 0.15), (0.034, 0.52), (0, 0.52)], m, 24))
        ar.append((o, 0.37 * math.cos(a), 0.37 * math.sin(a)))
    cam = camera(34)

    def up(s, u):
        a = ease((s - 1.75) / 0.35)
        for i, (o, x, y) in enumerate(ar):
            o.location = (x, y, F + 0.03 + 0.9 * (1 - a) + 0.075 * (1 + math.sin(7.5 * s)))
            o.hide_render = a <= 0
            o.scale = (a, a, a) if a > 0 else (0.01,) * 3
        g = ease((s - 0.95) / 0.9) * 0.22 + 2.9 * ease((s - 2.0) / 1.6) ** 1.3
        col(F - 0.2 + g)
        look(cam, (mix(1.0, 0.35, u), mix(-4.9, -5.9, ease(u)), mix(1.75, 2.35, u)), (0, 0, mix(1.12, 1.75, ease(u))))
    updates.append(up)


def s5():
    """Inside the top of the column: bubbles burst out of cool water."""
    floor(-6)
    studio(0.4, 0.9)
    bokeh(26, 9, 0.6, (5, 5.5), seed=11, k=0.8)
    R, top = 1.0, 0.25
    s_ = straw((0, 0, -5), R * 1.10, 10, 0.16, share=0.14)
    lathe("rim", [(1.0, 0)] * 2, clear("x"), 8).hide_render = True
    body = lathe("body", [(R, -5), (R, top - 0.02)], water_mat(0.32), 96)
    body.visible_shadow = False
    n = 90
    ax = np.linspace(-R, R, n)
    X, Y = np.meshgrid(ax, ax)
    rr = np.hypot(X, Y) / R
    k = np.where(np.maximum(abs(X), abs(Y)) > 0, np.maximum(abs(X), abs(Y)) / np.maximum(np.hypot(X, Y), 1e-6), 1)
    X, Y = X * k, Y * k  # square grid mapped onto the disc
    ids = np.arange(n * n).reshape(n, n)
    fc = np.stack([ids[:-1, :-1], ids[:-1, 1:], ids[1:, 1:], ids[1:, :-1]], -1).reshape(-1, 4)
    surf = obj("surf", np.stack([X, Y, X * 0 + top], -1).reshape(-1, 3).tolist(), fc.tolist(), water_mat(0.38), True)
    bm = clear("bubble", (0.85, 0.97, 1.0), 1.5, base=0.16)
    rng = random.Random(4)
    bub = []
    for i in range(110):
        r = rng.uniform(0.03, 0.12) * (1.35 if i % 9 == 0 else 1)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=r)
        o = ghost(bpy.context.object)
        o.data.shade_smooth()
        o.data.materials.append(bm)
        a = rng.uniform(math.pi, 2 * math.pi)  # the side facing the camera
        bub.append((o, a, r, rng.uniform(1.3, 2.6), rng.uniform(0, 4), rng.uniform(0, 6)))
    dr = []
    dm = water_mat(0.6)
    for i in range(46):
        r = rng.uniform(0.012, 0.038)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r)
        o = ghost(bpy.context.object)
        o.data.shade_smooth()
        o.data.materials.append(dm)
        dr.append((o, rng.uniform(0, 6.28), rng.uniform(0, 0.8), rng.uniform(1.6, 3.4), rng.uniform(0, 0.75)))
    cam = camera(34)

    def up(s, u):
        k = 0.35 + 0.65 * ease(s / 0.9)
        z = top + 0 * X
        for j, (o, a, r, v, d, ph) in enumerate(bub):
            life = (s * v + d) % 4.0
            zz = -3.6 + life
            hide = j > 40 + 70 * k
            if zz > top - 0.02:  # swell the surface, then pop
                q = min(1, (zz - top + 0.02) / 0.4)
                rad = 0.80 * (0.35 + 0.65 * ((j * 0.37) % 1))
                bx, by = rad * math.cos(a), rad * math.sin(a)
                z = z + 1.3 * r * (1 - q) * np.exp(-((X - bx) ** 2 + (Y - by) ** 2) / (1.6 * r) ** 2)
                o.location = (bx, by, top + r * 0.5)
                o.scale = (1.5,) * 3
                hide = hide or q > 0.7
            else:
                w = a + 0.05 * math.sin(5 * s + ph)
                o.location = ((R + 0.01) * math.cos(w), (R + 0.01) * math.sin(w), zz)
                o.scale = (1, 0.8, 1)
            o.hide_render = hide
        z = z + k * 0.035 * (np.sin(7 * X + 9 * s) * np.cos(6 * Y - 8 * s) + 0.6 * np.sin(13 * X - 11 * Y + 14 * s)) * (1 - rr ** 4 * 0.5)
        surf.data.vertices.foreach_set("co", np.stack([X, Y, z], -1).ravel())
        surf.data.update()
        for o, a, rad, v, d in dr:
            t = (s + d) % 0.75
            o.location = (rad * math.cos(a), rad * math.sin(a), top + v * k * t - 4.6 * t * t)
            o.hide_render = o.location.z < top
        look(cam, (0.25 * math.sin(s), mix(-7.6, -6.6, ease(u)), mix(2.4, 2.1, u)), (0, 0, 0.18))
    updates.append(up)


def s6():
    """Snowy summit at sunset; the water stops at 32% of the straw (3.4 of 10.67 m)."""
    sky((0.80, 0.34, 0.18), (0.30, 0.14, 0.34), (0.020, 0.022, 0.13))
    n = 620
    x = np.linspace(-30, 30, n)
    X, Y = np.meshgrid(x, x)
    h1 = ridge(n, 6, 23)
    d = np.hypot(X, Y * 0.9)
    Z = -9 + 3.0 * h1 ** 1.5 + np.clip(1 - d / 15, 0, 1) ** 1.35 * 9.5 * (0.80 + 0.25 * h1)
    for qx, qy, qh in ((-15, 16, 6), (15, 19, 7.0), (-3, 26, 6.5)):
        Z += np.clip(1 - np.hypot(X - qx, Y - qy) / 10, 0, 1) ** 1.2 * qh * (0.5 + 0.7 * h1)
    near = np.exp(-(d / 1.3) ** 4)
    top = Z[d < 0.6].max()
    Z = (Z * (1 - near) + top * near) - top
    i = np.arange(n * n).reshape(n, n)
    fc = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    g = Nodes("rock")
    geo, sp, ns, nz = g.n("NewGeometry"), g.n("SeparateXYZ"), g.n("SeparateXYZ"), g.n("TexNoise")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 3.0, 12
    g.put(nz.inputs["Vector"], geo.outputs["Position"])
    g.put(sp.inputs[0], geo.outputs["Position"])
    g.put(ns.inputs[0], geo.outputs["Normal"])
    snow = g.math("ADD", g.math("MULTIPLY", ns.outputs[2], 2.6), g.math("MULTIPLY", nz.outputs[0], 1.4))
    snow = g.math("MULTIPLY", g.math("SUBTRACT", g.math("ADD", snow, g.math("MULTIPLY", sp.outputs[2], 0.06)), 1.95), 3.0, True)
    mx, b, bp = g.n("Mix", data_type="RGBA"), g.n("BsdfPrincipled"), g.n("Bump")
    g.put(mx.inputs["Factor"], snow)
    g.put(mx.inputs["A"], (0.055, 0.042, 0.055, 1))
    g.put(mx.inputs["B"], (0.90, 0.93, 1.0, 1))
    g.put(b.inputs["Base Color"], mx.outputs["Result"])
    b.inputs["Roughness"].default_value = 0.8
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.6, 0.10
    g.put(bp.inputs["Height"], nz.outputs[0])
    g.put(b.inputs["Normal"], bp.outputs[0])
    cd, em, ms = g.n("CameraData"), g.n("Emission"), g.n("MixShader")
    em.inputs[0].default_value = (0.50, 0.22, 0.22, 1)
    g.put(ms.inputs[0], g.math("MULTIPLY", g.math("SUBTRACT", cd.outputs["View Distance"], 26.0), 0.018, True))
    g.put(ms.inputs[1], b.outputs[0])
    g.put(ms.inputs[2], em.outputs[0])
    obj("range", np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(), fc.tolist(), g.finish(ms.outputs[0])).visible_diffuse = False
    L = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    bpy.context.collection.objects.link(L)
    L.data.energy, L.data.color, L.data.angle = 6.0, (1.0, 0.74, 0.54), 0.02
    L.rotation_euler = Vector((0.85, 0.42, -0.45)).to_track_quat("-Z", "Y").to_euler()
    area((-10, -20, 14), (0, 0, 2), 4200, (10, 10), (0.6, 0.62, 1.0))
    k = 0.62
    F = 0.62
    glass((0, 0, -0.05), 0.52, 0.95, F)
    straw((0, 0, 0.08), 0.17, STRAW * k + F - 0.08, 1.0)
    col = column((0, 0, 0.1), 0.143)
    m = emit("gold", (1.0, 0.40, 0.04), 2.6)
    z = F + 3.4 * k
    mk = ghost(obj("mark", [(0.26, -0.3, z), (0.56, -0.3, z + 0.17), (0.56, -0.3, z + 0.05), (1.35, -0.3, z + 0.05), (1.35, -0.3, z - 0.05), (0.56, -0.3, z - 0.05), (0.56, -0.3, z - 0.17)],
                   [(0, 1, 2, 3, 4, 5, 6)], m, False))
    rng = random.Random(3)  # drifting snow
    sm = emit("flake", (0.9, 0.92, 1.0), 0.9)
    fl = []
    for i in range(130):
        r = rng.uniform(0.012, 0.035)
        fl.append((ghost(obj("f", [(r, 0, 0), (0, 0, r), (-r, 0, 0), (0, 0, -r)], [(0, 1, 2, 3)], sm, False)),
                   rng.uniform(-7, 7), rng.uniform(-9, 5), rng.uniform(-2, 10), rng.uniform(2.5, 5)))
    cam = camera(34)

    def up(s, u):
        q = min(1, s / 1.35)
        col(F - 0.1 + 3.4 * k * (1 - (1 - q) ** 2.4) + 0.05 * math.sin(10 * s) * (s > 1.35) * math.exp(-(s - 1.35) * 2))
        mk.hide_render = s < 1.3
        for o, x0, y0, z0, v in fl:
            o.location = ((x0 + v * s + 7) % 14 - 7, y0, z0 - 0.5 * s)
        look(cam, (mix(1.4, 0.4, u), mix(-12.0, -13.4, ease(u)), 3.1), (0.1, 0, 3.6))
    updates.append(up)


def s7():
    """1 unit = 10 m. Straw and building at true height beside a 116 m redwood."""
    sky((0.55, 0.30, 0.20), (0.20, 0.10, 0.28), (0.014, 0.012, 0.070), (0.48, 0.60, 0.84))
    gm = bump(pbr("ground", (0.03, 0.035, 0.03), 0.9), 6.0, 0.5, colors=((0.018, 0.022, 0.020), (0.06, 0.06, 0.04)))
    obj("ground", [(-60, -40, 0), (60, -40, 0), (60, 80, 0), (-60, 80, 0)], [(0, 1, 2, 3)], gm, False)
    TOP, bx = 11.6, 0.35

    def rad(z):
        return 0.26 * (1 - z / TOP) ** 0.75 + 0.012 + 0.16 * math.exp(-z / 0.35)
    bark = bump(pbr("bark", (0.25, 0.09, 0.05), 0.9), 5.0, 1.0, 5, ((0.085, 0.030, 0.020), (0.34, 0.135, 0.075)), (5, 5, 0.5), 0.35, 0.65)
    lathe("trunk", [(rad(z), z) for z in np.linspace(0, TOP, 90)], bark, 64,
          lambda r, z, a: (r * (1 + 0.09 * math.sin(9 * a + 1.3 * math.sin(z)) * math.exp(-z / 5)), z)).location = (bx, 0, 0)
    rng = random.Random(6)
    leaf = bump(pbr("leaf", (0.05, 0.14, 0.05), 0.75), 4.0, 0.2, colors=((0.018, 0.060, 0.030), (0.085, 0.19, 0.060)))
    meshes = []
    for q in range(4):  # one drooping spray of needles, reused many times
        v, f = [], []
        for i in range(210):
            t = rng.uniform(0.12, 1)
            w = 0.34 * math.sin(math.pi * min(1, t * 0.85 + 0.1)) + 0.03
            c = Vector((t, rng.uniform(-w, w), rng.uniform(-0.10, 0.05) - 0.38 * t * t))
            a = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-0.9, 0.2))).normalized() * 0.075
            b = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-0.5, 0.5))).normalized() * 0.026
            k = len(v)
            v += [tuple(c - a), tuple(c + b), tuple(c + a), tuple(c - b)]
            f.append((k, k + 1, k + 2, k + 3))
        o = obj("spray", v, f, leaf, False)
        o.hide_render = True
        meshes.append(o.data)
    for i in range(620):
        z = 4.3 + (TOP - 4.3) * rng.random() ** 0.9
        a = rng.uniform(0, 2 * math.pi)
        front = abs((a - 1.5 * math.pi + math.pi) % (2 * math.pi) - math.pi)  # 0 = straight at the camera
        if front < 0.62 and z < 10.6:
            continue
        L = (0.35 + 1.25 * (1 - (z - 4.3) / (TOP - 4.3)) ** 0.7) * rng.uniform(0.65, 1.1) * min(1, 0.55 + (z - 4.3) * 0.5)
        o = bpy.data.objects.new("br", rng.choice(meshes))
        bpy.context.collection.objects.link(o)
        o.location = (bx + 0.6 * rad(z) * math.cos(a), 0.6 * rad(z) * math.sin(a), z)
        o.rotation_euler, o.scale = (0, rng.uniform(-0.15, 0.25), a), (L, L, L * 0.9)
    # glowing threads of water: bright dashes that travel up inside the trunk
    g = Nodes("thread")
    geo, sp, em = g.n("NewGeometry"), g.n("SeparateXYZ"), g.n("Emission")
    g.put(sp.inputs[0], geo.outputs["Position"])
    ph = g.n("Value")
    fr = g.math("FRACT", g.math("SUBTRACT", g.math("MULTIPLY", sp.outputs[2], 0.8), ph.outputs[0]))
    g.put(em.inputs[1], g.math("ADD", 1.1, g.math("MULTIPLY", g.math("POWER", fr, 4.0), 4.0)))
    em.inputs[0].default_value = (0.02, 0.50, 1.0, 1)
    tm = g.finish(em.outputs[0])
    clip = []
    for j in range(5):
        off = (j - 2) * 0.36
        cu = bpy.data.curves.new("th", "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", 0.0125, 3
        zs = np.linspace(0.02, TOP - 0.25, 80)
        p = cu.splines.new("POLY")
        p.points.add(len(zs) - 1)
        for c, z in zip(p.points, zs):
            a = 1.5 * math.pi + off + 0.10 * math.sin(1.9 * z + j)
            r = rad(z) * 1.10 + 0.012
            c.co = (r * math.cos(a), r * math.sin(a), z, 1)
        cu.materials.append(tm)
        o = bpy.data.objects.new("th", cu)
        bpy.context.collection.objects.link(o)
        o.location = (bx, 0, 0)
        ghost(o)
        clip.append(cu)
    # straw and three-storey building for scale
    k = 0.1
    sx = -0.95
    straw((sx, -0.6, 0), 0.032, STRAW * k + 0.05, 8, share=0.3)
    column((sx, -0.6, 0), 0.026)(LIMIT * k + 0.05)
    wall = pbr("wall", (0.30, 0.10, 0.07), 0.8)
    lit = emit("lit", (1.0, 0.55, 0.2), 1.8)
    box("house", (-2.1, -0.3, 0), (-1.3, 0.3, 0.96), wall)
    for f in range(3):
        for i in range(4):
            x = -2.1 + 0.2 * i + 0.055
            box("w", (x, -0.31, 0.32 * f + 0.10), (x + 0.09, -0.30, 0.32 * f + 0.25), lit)
    # vapour leaving the crown
    vm = soft("vap", 1.5, 0, card=True)
    vap = []
    for i in range(46):
        a, z = rng.uniform(0, 6.28), rng.uniform(6.5, 11.6)
        r = 0.3 + 1.0 * (1 - (z - 4.3) / 7.3)
        o = ghost(obj("v", [(math.cos(q * math.pi / 12), 0, math.sin(q * math.pi / 12)) for q in range(24)], [tuple(range(24))], vm, False))
        vap.append((o, bx + r * math.cos(a), -abs(r * math.sin(a)) - 0.2, z, rng.random(), rng.uniform(0.05, 0.13)))
    rs = random.Random(12)  # dark forest behind
    fm = pbr("fores", (0.012, 0.022, 0.026), 1.0)
    for i in range(46):
        hh, x, y = rs.uniform(2.5, 5.2), rs.uniform(-17, 17), rs.uniform(13, 24)
        lathe("fir", [(0.55, 0), (0.9, 0.12 * hh), (0.55, 0.45 * hh), (0.3, 0.75 * hh), (0, hh)], fm, 10).location = (x, y, 0)
    starfield(500, 300, 0.0008)
    area((-9, -13, 13), (0, 0, 5), 3600, (6, 8), (0.86, 0.84, 1.0))
    area((-2.5, -5, 1.2), (-0.8, 0, 0.5), 60, (1.5, 1.5), (1.0, 0.75, 0.5))
    area((9, 7, 9), (0, 0, 7), 2600, (4, 6), (1.0, 0.55, 0.28))
    cam = camera(34)

    def up(s, u):
        ph.outputs[0].default_value = 0.85 * s
        g = ease((s - 0.15) / 2.6)
        for cu in clip:
            cu.bevel_factor_end = max(0.001, g)
        for o, x, y, z, p, r in vap:
            t = (s * 0.33 + p) % 1
            al = ease((s - 3.6) / 0.8) * math.sin(math.pi * t) * 0.30
            o.color = (0.55, 0.85, 1.0, al)
            o.hide_render = al < 0.004
            o.location = (x + 0.1 * math.sin(3 * t + z), y, z + 1.0 * t)
            q = r * (0.6 + 1.6 * t)
            o.scale = (q, q, q)
        c = ease(s / 2.9)
        a = Vector((-0.75, -4.6, 0.75)).lerp(Vector((-0.4, -23.6, 5.0)), c)
        b = Vector((-0.45, 0, 1.10)).lerp(Vector((-0.1, 0, 6.2)), c)
        d = ease((s - 3.3) / 3.6)
        look(cam, a.lerp(Vector((0.3, -16.5, 9.6)), d), b.lerp(Vector((0.35, 0, 9.3)), d))
    updates.append(up)


def cover():
    P, h = city(False)
    h(LIMIT)
    look(camera(40), (-0.2, -9.5, 0.55), (0.0, 0, 5.2), 0.0)


reset()
globals()[shot]()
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
