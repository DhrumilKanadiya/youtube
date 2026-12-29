"""3D scenes for the paper-folding Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  TEX=<texture dir> python3 scenes.py <shot> <out_dir> [first last | frame ...]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size
(default: full size for the space shots, 0.85 for the slower ones that need real lighting).
Tabletop shots: 1 unit = 10 cm and the folded sizes are real (A4, 0.1 mm). Tower shots are not to scale.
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
DUR = {"s1": 3.3, "s2": 7.8, "s3": 3.2, "s4": 2.9, "s5": 2.4, "s6": 3.7, "s7": 3.9, "s8": 6.9, "cover": 0.04}
shot, OUT = sys.argv[1:3]
TEX = os.environ.get("TEX", "tex")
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
    flat = shot in ("s5", "s6", "s7", "cover")  # drawn with emission only: no light noise to clean up
    c.samples = int(os.environ.get("SAMPLES", 64 if shot == "cover" else 6 if flat else 4))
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
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1 if flat else 0.85)))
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


# ------------------------------------------------------------------ paper
def paper_mats():
    """Smooth white faces, and edges that show the layers. The stripe count is set through the UVs."""
    face = bump(pbr("paper", (0.95, 0.94, 0.92), 0.62, Specular_IOR_Level=0.25), 45, 0.05)
    edge = pbr("edge", (0.8, 0.79, 0.76), 0.75, Specular_IOR_Level=0.2)
    t = edge.node_tree
    uv, sp, sn = t.nodes.new("ShaderNodeUVMap"), t.nodes.new("ShaderNodeSeparateXYZ"), t.nodes.new("ShaderNodeMath")
    sn.operation = "FRACT"
    r = t.nodes.new("ShaderNodeValToRGB")
    e = r.color_ramp.elements
    e[0].position, e[0].color = 0.0, (0.16, 0.14, 0.17, 1)
    e[1].position, e[1].color = 1.0, (0.16, 0.14, 0.17, 1)
    for p in (0.26, 0.74):
        e.new(p).color = (0.86, 0.85, 0.81, 1)
    t.links.new(uv.outputs[0], sp.inputs[0])
    t.links.new(sp.outputs[1], sn.inputs[0])
    t.links.new(sn.outputs[0], r.inputs[0])
    t.links.new(r.outputs[0], t.nodes["Principled BSDF"].inputs["Base Color"])
    return face, edge


class Paper:
    """A sheet (or block of layers) a x b x h that folds in half about x = 0."""

    def __init__(self):
        self.o = bpy.data.objects.new("paper", bpy.data.meshes.new("paper"))
        bpy.context.collection.objects.link(self.o)
        self.mats = paper_mats()

    def pose(self, a, b, h, p=0.0, layers=1, ri=0.0, turn=0.0, lift=0.0):
        """p = 0 flat .. 1 folded over; ri = inner radius of the bend; layers = stripes drawn on the edges."""
        ang, piv = p * math.pi, h + ri
        lo, hi = [(-a / 2, 0.0), (0.0, 0.0)], [(-a / 2, h), (0.0, h)]
        if p > 0:
            k = 28
            for i in range(1, k + 1):
                q = ang * i / k
                lo.append((math.sin(q) * (h + ri), piv - math.cos(q) * (h + ri)))
                hi.append((math.sin(q) * ri, piv - math.cos(q) * ri))
        c, s = math.cos(ang), math.sin(ang)
        L = max(0.02 * a, a / 2 - ang * ri)
        for q in (0.34, 0.67, 1.0):
            lo.append((lo[2 + (28 if p > 0 else 0) - 1][0] + c * L * q, lo[2 + (28 if p > 0 else 0) - 1][1] + s * L * q))
            hi.append((hi[2 + (28 if p > 0 else 0) - 1][0] + c * L * q, hi[2 + (28 if p > 0 else 0) - 1][1] + s * L * q))
        cx = -a / 4 * p  # keep the folded block centred
        n = len(lo)
        v = [(x - cx, y, z) for y in (-b / 2, b / 2) for x, z in lo + hi]
        f, mi, uv = [], [], []

        def add(q, m, u=((0, 0),) * 4):
            f.append(q), mi.append(m), uv.extend(u)
        for i in range(n - 1):
            add((i, i + 2 * n, i + 1 + 2 * n, i + 1), 0)
            add((n + i, n + i + 1, n + i + 1 + 2 * n, n + i + 2 * n), 0)
            add((i, i + 1, n + i + 1, n + i), 1, ((0, 0), (1, 0), (1, layers), (0, layers)))
            add((2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1), 1, ((0, 0), (0, layers), (1, layers), (1, 0)))
        for i in (0, n - 1):
            add((i, n + i, 3 * n + i, 2 * n + i), 1, ((0, 0), (0, layers), (1, layers), (1, 0)))
        me = self.o.data
        me.clear_geometry()
        me.from_pydata(v, [], f)
        if not me.materials:
            for m in self.mats:
                me.materials.append(m)
        me.polygons.foreach_set("material_index", mi)
        ul = me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")
        ul.data.foreach_set("uv", [c for q in uv for c in q])
        me.update()
        self.o.rotation_euler = (0, 0, turn)
        self.o.location = (0, 0, lift)


def folded(k, a=2.97, b=2.10, t=0.001):
    """Real size of an A4 sheet after k folds, as (next side to fold, other side, thickness, quarter turns)."""
    for i in range(k):
        a, b = b, a / 2
    return a, b, t * 2 ** k, k


def fold_seq(pap, s, times, base, thin=0.006, stripes=40):
    """times = [(start, length), ...]; finished folds stay done. Very thin sheets get a visible minimum edge."""
    k, p = 0, 0.0
    for st, ln in times:
        if s >= st + ln:
            k += 1
        elif s >= st:
            p = ease((s - st) / ln)
            break
        else:
            break
    a, b, h, q = folded(k)
    hv = max(h, thin)
    pap.pose(a, b, hv, p, min(2 ** k, stripes), max(0.0, (0.16 if k == 0 else 0.10 if k == 1 else 0.05 if k == 2 else 0.0) * (1 - 0.94 * p)),
             base + q * math.pi / 2)
    return k + p


# ------------------------------------------------------------------ props
def mug(loc):
    m = pbr("mug", (0.16, 0.05, 0.42), 0.18, Coat_Weight=1.0, Coat_Roughness=0.05)
    o = lathe("mug", curve_pts([(0, 0.0), (0.36, 0.0), (0.36, 0.0), (0.40, 0.03), (0.41, 0.2), (0.41, 0.9), (0.42, 0.985),
                                (0.40, 1.0), (0.38, 0.985), (0.372, 0.9), (0.365, 0.1), (0.3, 0.06), (0, 0.06)]), m, 96)
    o.location = loc
    cu = bpy.data.curves.new("h", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", 0.052, 8
    pts = curve_pts([(0.39, 0.82), (0.62, 0.82), (0.72, 0.62), (0.68, 0.36), (0.39, 0.20)], 12)
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, (x, z) in zip(sp.points, pts):
        p.co = (x, 0, z, 1)
    cu.materials.append(m)
    h = bpy.data.objects.new("h", cu)
    bpy.context.collection.objects.link(h)
    h.location, h.rotation_euler = loc, (0, 0, -0.5)
    return o


def roll(loc, rot):
    """Plain toilet roll: soft white cylinder with a cardboard core."""
    e = empty("roll")
    e.location, e.rotation_euler = loc, rot
    w = bump(pbr("tissue", (0.86, 0.85, 0.84), 0.95, Specular_IOR_Level=0.1), 24, 0.35)
    c = pbr("core", (0.36, 0.22, 0.12), 0.9)
    lathe("r", [(0.23, -0.5), (0.54, -0.5), (0.56, -0.48), (0.56, 0.48), (0.54, 0.5), (0.23, 0.5)], w, 128, parent=e)
    lathe("c", [(0.235, -0.5), (0.235, 0.5), (0.215, 0.5), (0.215, -0.5)], c, 64, parent=e)
    return e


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


def night(col=(0.0022, 0.0018, 0.006)):
    """Flat dark sky for the space shots."""
    t = bpy.context.scene.world.node_tree
    for l in list(t.nodes["Background"].inputs[0].links):
        t.links.remove(l)
    t.nodes["Background"].inputs[0].default_value = (*col, 1)


def moon(loc, r, sun, strength=1.25, turn=0.0):
    return planet("moon", "moon.jpg", r, r, loc, (0.1, 0, turn), sun, 1.9 * strength, power=0.7, terminator=0.03)


def tower(w, d, loc, lit=(0.95, 0.93, 0.90), stripe=0.05, strength=2.3):
    """White column of paper drawn with light and shade built in, so it stays clean and noise-free.
    Returns set_height(h): the column grows from loc and keeps evenly spaced layer lines."""
    g = Nodes("tower")
    geo = g.n("NewGeometry")
    side = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], Vector((-0.75, -0.55, 0.35)).normalized(), 1)
    sh = g.math("ADD", g.math("MULTIPLY", side, 0.55), 0.42, True)
    pos = g.n("SeparateXYZ")
    g.put(pos.inputs[0], geo.outputs["Position"])
    fr = g.math("FRACT", g.math("DIVIDE", pos.outputs[2], stripe))
    ln = g.math("ADD", 0.72, g.math("MULTIPLY", g.math("GREATER_THAN", fr, 0.22), 0.28))
    em = g.n("Emission")
    g.put(em.inputs["Color"], g.scale(lit, g.math("MULTIPLY", g.math("MULTIPLY", sh, ln), strength)))
    m = g.finish(em.outputs[0])
    v = [(x * w / 2, y * d / 2, z) for z in (0, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = obj("tower", v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, False)
    o.location, o.rotation_euler = loc, (0, 0, 0.55)

    def height(h):
        o.scale = (1, 1, max(h, 1e-4))
        o.hide_render = h <= 1e-3
    height.o = o
    return height


def snap(s, steps, h0):
    """Height that doubles at each time in steps, with a quick springy jump."""
    h = h0
    for st in steps:
        if s >= st:
            q = min(1.0, (s - st) / 0.30)
            h *= 1 + (1 - (1 - q) ** 3) + 0.10 * math.sin(math.pi * q) * (1 - q)
    return h


# ------------------------------------------------------------------ shots
def key(k=1.0):
    """Broad soft light from the upper left so the paper reads as white."""
    area((-2.2, -3.0, 4.2), (0, 0, 0.1), 330 * k, (2.2, 2.2), (1, 0.97, 0.93))


def s1():
    """Sheet folds itself, then the thought experiment: a paper column shoots up past the Moon."""
    floor()
    studio(1.0, 0.6)
    key()
    starfield(700, 60, 0.0011, 4)
    pap = Paper()
    m = moon((1.55, 9, 3.9), 1.45, (-0.75, -0.75, 0.35), 1.3)
    tw = tower(0.20, 0.20, (0.0, 0.0, 0.02), stripe=0.035)
    cam = camera(36)

    def up(s, u):
        fold_seq(pap, s + 0.22, [(0.0, 0.62), (0.66, 0.42), (1.12, 0.32), (1.46, 0.2), (1.68, 0.16)], 0.45)
        pap.o.hide_render = s > 1.66
        g = ease((s - 1.62) / 0.95)
        tw(0.05 + 3.75 * g ** 2.2 if s > 1.62 else 0)
        z = ease((s - 1.7) / 1.0)
        look(cam, (0.0, mix(-5.6, -6.3, z), mix(2.55, 2.2, z)), (0.0, 0.0, mix(1.45, 2.25, z)))
        m.rotation_euler = (0.1, 0, 0.4 + 0.03 * s)
    updates.append(up)


def s2():
    """Seven folds at true size (the camera moves in as the block shrinks), then the eighth springs back."""
    floor()
    studio(0.6, 0.5)
    key(0.8)
    bokeh(z=3.0, k=0.9)
    pap = Paper()
    cam = camera(30)
    T = [(0.15, 0.70), (0.90, 0.60), (1.55, 0.50), (2.10, 0.42), (2.56, 0.36), (2.96, 0.32), (3.32, 0.32)]

    def up(s, u):
        k = fold_seq(pap, s, T, 0.5, 0.004, 32)
        if s > 5.0:  # tries fold eight and cannot close it
            a, b, h, q = folded(7)
            tr = 0
            for st, am in ((5.05, 0.17), (5.75, 0.21), (6.5, 0.14)):
                if st < s < st + 0.62:
                    v = (s - st) / 0.62
                    tr = am * math.sin(math.pi * v) ** 0.7 + 0.008 * math.sin(60 * s) * math.sin(math.pi * v)
            pap.pose(a, b, h, max(0, tr), 32, 0.0, 0.5 + q * math.pi / 2)
        elif k >= 6:
            pass
        z = ease(s / 3.9)
        d = 6.6 * (0.62 / 6.6) ** z if z < 1 else 0.62
        d *= 1 - 0.05 * max(0, s - 3.9)
        th = 0.42 - 0.13 * z
        tz = mix(0.75, 0.115, ease(s / 3.4))
        look(cam, (0.10 * d, -d * 1.55 * math.cos(th), tz + d * 1.55 * math.sin(th)), (0, 0, tz))
    updates.append(up)


def s3():
    """Block doubles 1.28 -> 2.56 -> 5.12 -> 10.24 cm beside a mug about 10 cm tall."""
    floor()
    studio(0.9, 0.6)
    key(0.8)
    bokeh(z=2.0, k=0.9)
    mug((0.62, 0.15, 0))
    pap = Paper()
    cam = camera(30)

    def up(s, u):
        h = snap(s, (0.75, 1.15, 1.55), 0.128)
        pap.pose(0.62, 0.72, h, 0, round(h / 0.0256), 0, 0.42)
        pap.o.location = (-0.42, -0.05, 0)
        look(cam, (0.25 - 0.5 * u, -4.5 + 0.35 * u, 1.35), (0.06, 0, 0.62))
    updates.append(up)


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


def s4():
    """1 unit = 1 km in height: summit 8.85, tower 1.68 -> 3.36 -> 6.71 -> 13.42."""
    t = bpy.context.scene.world.node_tree
    r = [n for n in t.nodes if n.type == "VALTORGB"][0].color_ramp.elements
    for e, c, p in zip(r, ((0.75, 0.30, 0.14), (0.30, 0.12, 0.26), (0.030, 0.022, 0.13)), (0.48, 0.58, 0.80)):
        e.position, e.color = p, (*c, 1)
    n = 760
    x = np.linspace(-26, 26, n)
    X, Y = np.meshgrid(x, x)
    px, py = 3.4, 3.0
    h1 = ridge(n, 5, 11)
    d = np.hypot(X - px, (Y - py) * 0.9)
    ang = np.arctan2(Y - py, X - px)
    cone = np.clip(1 - d / (9.5 + 1.8 * np.cos(3 * ang + 0.7)), 0, 1) ** 1.25
    Z = 1.2 + 2.6 * h1 ** 1.5 + cone * 7.0 * (0.72 + 0.42 * h1)
    for qx, qy, qh, qr in ((-9, 9, 5.0, 9), (13, 10, 4.6, 8), (-17, 14, 4.6, 9), (3, 17, 4.2, 9)):
        Z += np.clip(1 - np.hypot(X - qx, Y - qy) / qr, 0, 1) ** 1.2 * qh * (0.5 + 0.7 * h1)
    near = np.exp(-(np.hypot(X, Y - py) / 14) ** 6)
    Z = 1.0 + (Z - 1.0) * (0.35 + 0.65 * near)
    win = np.hypot(X - px, Y - py) < 4
    Z *= 8.85 / Z[win].max()
    # flat valley where the tower stands
    v = np.exp(-(np.hypot(X + 2.2, Y + 1.0) / 1.7) ** 4)
    Z = Z * (1 - v) + 0.6 * v
    verts = np.stack([X, Y, Z], -1).reshape(-1, 3)
    i = np.arange(n * n).reshape(n, n)
    faces = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    g = Nodes("rock")
    geo, sp, nz = g.n("NewGeometry"), g.n("SeparateXYZ"), g.n("TexNoise")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 3.5, 12
    g.put(nz.inputs["Vector"], geo.outputs["Position"])
    g.put(sp.inputs[0], geo.outputs["Position"])
    ns = g.n("SeparateXYZ")
    g.put(ns.inputs[0], geo.outputs["Normal"])
    snow = g.math("ADD", g.math("MULTIPLY", ns.outputs[2], 2.4), g.math("MULTIPLY", sp.outputs[2], 0.34))
    snow = g.math("SUBTRACT", g.math("ADD", snow, g.math("MULTIPLY", nz.outputs[0], 1.3)), 3.95)
    snow = g.math("MULTIPLY", snow, 3.0, True)
    mx = g.n("Mix", data_type="RGBA")
    g.put(mx.inputs["Factor"], snow)
    g.put(mx.inputs["A"], (0.050, 0.038, 0.050, 1))
    g.put(mx.inputs["B"], (0.92, 0.94, 1.0, 1))
    b = g.n("BsdfPrincipled")
    g.put(b.inputs["Base Color"], mx.outputs["Result"])
    b.inputs["Roughness"].default_value = 0.8
    bp = g.n("Bump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.7, 0.10
    g.put(bp.inputs["Height"], nz.outputs[0])
    g.put(b.inputs["Normal"], bp.outputs[0])
    # distance haze toward the horizon colour
    cd = g.n("CameraData")
    hz = g.math("MULTIPLY", g.math("SUBTRACT", cd.outputs["View Distance"], 27.0), 0.016, True)
    em = g.n("Emission")
    em.inputs[0].default_value = (0.42, 0.18, 0.22, 1)
    ms = g.n("MixShader")
    g.put(ms.inputs[0], hz)
    g.put(ms.inputs[1], b.outputs[0])
    g.put(ms.inputs[2], em.outputs[0])
    o = obj("range", verts.tolist(), faces.tolist(), g.finish(ms.outputs[0]), True)
    o.visible_diffuse = False
    L = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    bpy.context.collection.objects.link(L)
    L.data.energy, L.data.color, L.data.angle = 7.5, (1.0, 0.76, 0.56), 0.02
    L.rotation_euler = Vector((0.85, 0.42, -0.42)).to_track_quat("-Z", "Y").to_euler()
    tw = tower(0.62, 0.62, (-2.2, -1.0, 0.0), (1.0, 0.95, 0.90), 0.28)
    area((-14, -26, 20), (0, 0, 3), 9000, (12, 12), (0.6, 0.62, 1.0))
    cam = camera(34)

    def up(s, u):
        tw(snap(s, (0.12, 0.52, 0.95), 1.6777))
        z = ease(s / 1.7)
        look(cam, (0.3 + 1.2 * u, mix(-24, -27, z), mix(9.5, 10.5, z)), (0.6, 0, mix(4.6, 6.3, z)))
    updates.append(up)


def s5():
    """Tower climbs through the thin blue line at the edge of the Earth. Heights are exaggerated."""
    night()
    sun = (-0.55, -0.55, 0.62)
    R = 30.0
    e = planet("earth", "earth.jpg", R, R, (0, 0, -R), (0.55, 0.2, 0.9), sun, 1.15, "clouds.jpg", (0.25, 0.5, 1.0), 0.8, 0.04)
    halo(e, R * 1.022, (0.25, 0.52, 1.0), sun, 0.85)
    starfield(1500, 900, 0.0008)
    tw = tower(0.62, 0.62, (0, -3.0, -0.4), stripe=0.30)
    cam = camera(38)

    def up(s, u):
        tw(1.0 + snap(s, (0.05, 0.5, 0.95), 1.45) + 0.10 * s)
        z = ease(s / 1.8)
        look(cam, (1.2 - 1.6 * u, -19.5 - 1.5 * z, mix(4.2, 6.6, z)), (0, 0, mix(2.6, 5.0, z)))
        e.rotation_euler = (0.55, 0.2, 0.9 + 0.006 * s)
    updates.append(up)


GAP = 10.0  # Earth's surface to the Moon's distance in the diagram shots


def diagram():
    night()
    sun = (-0.72, -0.62, 0.42)
    e = planet("earth", "earth.jpg", 2.7, 2.7, (0, 0, -2.7), (0.2, 0.41, 2.6), sun, 1.2, "clouds.jpg", (0.25, 0.5, 1.0), 0.8, 0.03)
    halo(e, 2.7 * 1.04, (0.25, 0.52, 1.0), sun, 0.55)
    m = moon((2.25, 0, GAP), 1.45, sun, 1.1, 0.4)
    starfield(1500, 900, 0.0009)
    # faint dashes along the way, and an orange mark at exactly half the distance
    dash = emit("dash", (0.45, 0.42, 0.85), 1.2)
    for i in range(1, 20):
        z = GAP * i / 20
        if i != 10:
            obj("d", [(0.55, 0, z), (0.90, 0, z), (0.90, 0, z + 0.05), (0.55, 0, z + 0.05)], [(0, 1, 2, 3)], dash, False)
    obj("half", [(0.50, 0, GAP / 2 - 0.07), (2.1, 0, GAP / 2 - 0.07), (2.1, 0, GAP / 2 + 0.07), (0.50, 0, GAP / 2 + 0.07)],
        [(0, 1, 2, 3)], emit("half", (1.0, 0.36, 0.03), 2.2), False)
    return e, m, tower(0.78, 0.78, (-0.35, 0, -0.08), stripe=0.2), camera(33)


FRAME = ((0.4, -24.0, 5.4), (0.4, 0, 4.4))


def s6():
    e, m, tw, cam = diagram()

    def up(s, u):
        g = 1 - (1 - min(1.0, s / 1.15)) ** 3
        tw(0.05 + GAP * 0.572 * g)
        z = ease(s / 1.6)
        look(cam, Vector((0.2, -17, 3.0)).lerp(Vector(FRAME[0]), z), Vector((0.2, 0, 1.8)).lerp(Vector(FRAME[1]), z))
        e.rotation_euler = (0.2, 0.41, 2.6 + 0.05 * s)
    updates.append(up)


def s7():
    e, m, tw, cam = diagram()

    def up(s, u):
        q = min(1.0, max(0.0, (s - 0.30) / 0.75))
        g = 1 - (1 - q) ** 3
        tw(0.05 + GAP * 0.572 * (1 + g))
        k = math.exp(-max(0, s - 0.35) / 0.35) * (s > 0.35) * 0.10
        z = ease((s - 1.5) / 2.2)  # drift in on the Moon and the tip above it
        look(cam, Vector(FRAME[0]).lerp(Vector((-0.8, -17.0, 9.0)), z) + Vector((k * math.sin(70 * s), 0, k * math.cos(83 * s))),
             Vector(FRAME[1]).lerp(Vector((0.8, 0, 7.9)), z))
        e.rotation_euler = (0.2, 0.41, 2.785 + 0.05 * s)
        m.rotation_euler = (0.1, 0, 0.4 + 0.02 * s)
    updates.append(up)


def s8():
    """Glint (0-1.0), tissue strip folding into a wad beside a roll (1.0-5.4), then the sheet of shot 1."""
    floor()
    studio(1.0, 0.6)
    key()
    bokeh(z=2.6, k=0.9)
    party = [o for o in bpy.data.objects if o.name == "b" or o.name.startswith("b.")]
    st = starfield(700, 60, 0.0011, 4)
    mo = moon((1.55, 9, 3.9), 1.45, (-0.75, -0.75, 0.35), 1.3)
    pap = Paper()
    tis = Paper()
    tis.o.data.materials.clear()
    tis.mats = (bump(pbr("tis", (0.86, 0.85, 0.84), 0.95, Specular_IOR_Level=0.1), 30, 0.3), tis.mats[1])
    ro = roll((0.85, 1.35, 0.56), (math.pi / 2, 0, 0.5))
    tw = tower(0.20, 0.20, (0.0, 0.0, 0.02), stripe=0.035)
    gl = ghost(obj("glint", [(math.cos(a * math.pi / 4) * (1 if a % 2 == 0 else 0.16), 0, math.sin(a * math.pi / 4) * (1 if a % 2 == 0 else 0.16)) for a in range(8)],
                   [tuple(range(8))], emit("gl", (0.9, 0.88, 1.0), 9), False))
    gl.location = (0, 0, 1.5)
    cam = camera(36)
    A, B = 1.10, 5.45

    def up(s, u):
        p0, p1, p2 = s < A, A <= s < B, s >= B
        for o in party:
            o.hide_render = not p1
        for o in (st, mo):
            o.hide_render = p1
        for o in ro.children:
            o.hide_render = not p1
        tis.o.hide_render, pap.o.hide_render = not p1, not p2
        tw(3.8 if p0 else 0)
        w = max(0.0, 1 - s / 0.55) ** 1.6
        tw.o.scale = (max(w, 0.012), max(w, 0.012), 3.8)
        tw.o.hide_render = not p0 or s > 0.75
        gl.hide_render = not p0
        gs = 0.34 * math.sin(math.pi * min(1, max(0, (s - 0.35) / 0.7))) ** 2
        gl.scale = (gs, gs, gs)
        if p1:
            v = s - A
            T = [(0.55, 0.50), (1.08, 0.42), (1.52, 0.36), (1.90, 0.32), (2.24, 0.30)]
            k, p = 0, 0.0
            for a0, ln in T:
                if v >= a0 + ln:
                    k += 1
                elif v >= a0:
                    p = ease((v - a0) / ln)
                    break
            # one-direction folds of a long strip; thickness is exaggerated so the layers can be seen
            tis.pose(9.6 / 2 ** k, 0.62, 0.0075 * 2 ** k, p, min(12, 2 ** k), max(0, (0.10 if k < 2 else 0.03) * (1 - 0.9 * p)), 0.35)
            tis.o.location = (-0.12, -0.35, 0)
            z = ease(v / 2.7)
            look(cam, (mix(0.6, 0.1, z), mix(-7.0, -2.9, z) + 0.05 * v, mix(3.0, 1.55, z)), (mix(0, 0.12, z), 0, mix(0.75, 0.42, z)))
        else:
            if p2:
                fold_seq(pap, max(0.0, s - B - (DUR["s8"] - B - 0.24)), [(0.0, 0.62)], 0.45)
            look(cam, (0.0, -5.6, 2.55), (0.0, 0.0, 1.45))
        mo.rotation_euler = (0.1, 0, 0.4)
    updates.append(up)


def cover():
    night((0.010, 0.006, 0.030))
    sun = (-0.72, -0.62, 0.42)
    R = 7.0
    e = planet("earth", "earth.jpg", R, R, (0.4, 0, -R - 0.3), (0.35, 0.3, 1.9), sun, 1.25, "clouds.jpg", (0.25, 0.5, 1.0), 0.8, 0.04)
    halo(e, R * 1.03, (0.25, 0.52, 1.0), sun, 0.8)
    moon((2.5, 6, 7.4), 2.2, sun, 1.0, 0.4)
    starfield(1500, 900, 0.0010)
    tw = tower(1.15, 1.15, (-0.55, -1.0, -0.6), stripe=0.20)
    tw(11.0)
    look(camera(33), (2.2, -22, 2.6), (0.35, 0, 4.7), -0.05)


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
