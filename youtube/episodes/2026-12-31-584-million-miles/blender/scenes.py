"""3D scenes for the 584-million-miles Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <tex_dir> <out_dir> [first last | frame]
  shot: s1 .. s8 or cover. Existing frames are skipped, so an interrupted render resumes.
Everything is modelled in code. Sizes and distances are illustrative, not to scale.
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
DUR = {"s1": 5.45, "s2": 4.6, "s3": 3.0, "s4": 3.1, "s5": 4.2, "s6": 3.3, "s7": 4.85, "s8": 4.6, "cover": 0.04}
shot, TEX, OUT = sys.argv[1:4]
N = max(1, round(DUR[shot] * FPS))
FLAT = shot in ("s2", "s3", "s4", "s5", "s6")  # pure emission: no noise, so nothing to denoise
late = []  # like updates, but run after the camera has moved
updates = []  # functions of (seconds, 0..1) that pose the scene for one frame
GOLD = (1.0, 0.42, 0.05)


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return a + (b - a) * t


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    flat = FLAT
    c.samples = int(os.environ.get("SAMPLES", 64 if shot == "cover" else 8))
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
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1 if flat else 1 if shot != "cover" else 1)))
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
    e[0].position, e[0].color = 0.25, (0.003, 0.002, 0.010, 1)
    e[1].position, e[1].color = 0.85, (0.004, 0.003, 0.014, 1)
    m = e.new(0.52)
    m.color = (0.012, 0.007, 0.040, 1)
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


def area(loc, target, energy, size=(1.0, 1.0), color=(1, 1, 1)):
    d = bpy.data.lights.new("area", "AREA")
    d.shape, d.size, d.size_y, d.energy, d.color = "RECTANGLE", size[0], size[1], energy, color
    o = bpy.data.objects.new("area", d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False
    return o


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

    def img(self, path):
        x = self.n("TexImage")
        x.image = bpy.data.images.load(os.path.join(TEX, path))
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


def planet(name, tex, radius, polar, loc, rot, sun, strength=1.0, clouds=None, air=None, power=0.85, terminator=0.0):
    """Self-shaded sphere: emission = map x sunlight, so space shots are noise-free and need no lamps."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=1, location=loc)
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
    lam = g.math("MAXIMUM", g.math("POWER", lam, power), 0.4 * terminator)  # a little light on the night side
    col = g.img(tex)
    if clouds:
        c = g.img(clouds)
        mx = g.n("Mix", data_type="RGBA")
        g.put(mx.inputs["Factor"], c)
        g.put(mx.inputs["A"], col)
        g.put(mx.inputs["B"], (0.95, 0.96, 1.0, 1))
        col = mx.outputs["Result"]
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


def glow_card(name, col, size, strength, power=2.2):
    """Camera-facing soft glow (additive)."""
    g = Nodes(name)
    tc = g.n("TexCoord")
    ln = g.n("VectorMath", operation="LENGTH")
    g.put(ln.inputs[0], tc.outputs["Object"])
    f = g.math("POWER", g.math("SUBTRACT", 1.0, ln.outputs["Value"], True), power)
    em, tr, ad = g.n("Emission"), g.n("BsdfTransparent"), g.n("AddShader")
    em.inputs["Color"].default_value = (*col, 1)
    g.put(em.inputs["Strength"], g.math("MULTIPLY", f, strength))
    g.put(ad.inputs[0], em.outputs[0])
    g.put(ad.inputs[1], tr.outputs[0])
    n = 48
    o = obj(name, [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n), 0) for i in range(n)],
            [tuple(range(n))], g.finish(ad.outputs[0]), False)
    o.scale = (size, size, size)
    cam = bpy.context.scene.camera
    o.rotation_mode = "QUATERNION"
    late.append(lambda s, u: setattr(o, "rotation_quaternion", cam.rotation_quaternion))
    return ghost(o)


def tube(name, pts, r, m):
    """Poly curve with a round profile. bevel_factor_end draws it on."""
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", r, 3
    sp = c.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1)
    c.bevel_factor_mapping_start = c.bevel_factor_mapping_end = "SPLINE"
    o = bpy.data.objects.new(name, c)
    bpy.context.collection.objects.link(o)
    c.materials.append(m)
    return ghost(o)


def ball(name, r, m, loc=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r, location=loc)
    o = bpy.context.object
    o.name = name
    o.data.shade_smooth()
    o.data.materials.append(m)
    return ghost(o)


def sun_ball(r, loc=(0, 0, 0), halo_size=3.4):
    """Glowing Sun with moving granulation and a dark-orange limb."""
    g = Nodes("sun")
    geo, tc = g.n("NewGeometry"), g.n("TexCoord")
    nz = g.n("TexNoise", noise_dimensions="4D")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 5.5 / r, 6
    g.put(nz.inputs["Vector"], tc.outputs["Object"])
    updates.append(lambda s, u: setattr(nz.inputs["W"], "default_value", 0.25 * s))
    rp = g.n("ValToRGB")
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.32, (0.75, 0.10, 0.005, 1)
    e[1].position, e[1].color = 0.68, (1.0, 0.62, 0.16, 1)
    g.put(rp.inputs[0], nz.outputs[0])
    face = g.vmath("DOT_PRODUCT", geo.outputs["Normal"], geo.outputs["Incoming"], 1)
    em = g.n("Emission")
    g.put(em.inputs["Color"], rp.outputs[0])
    g.put(em.inputs["Strength"], g.math("ADD", 1.2, g.math("MULTIPLY", face, 2.6)))
    o = ball("sun", r, g.finish(em.outputs[0]), loc)
    c = glow_card("corona", (1.0, 0.36, 0.06), r * halo_size, 1.7, 2.6)
    c.location = loc
    return o, c


def earth(r, loc, sun, rot=(0.0, 0.41, 0.0), strength=1.6, cloud=True, night=0.03):
    e = planet("earth", "earth.jpg", r, r, loc, rot, sun, strength, "clouds.jpg" if cloud else None,
               (0.25, 0.5, 1.0), 0.8, night)
    return e, halo(e, r * 1.045, (0.25, 0.52, 1.0), sun, 0.5 * strength)


# ------------------------------------------------------------ armchair in space
def cushion(name, loc, size, m, parent, bev=0.08, rot=(0, 0, 0), puff=0.0):
    """Rounded upholstery block; puff swells the faces like stuffing."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = bev, 5
    if puff:
        s = o.modifiers.new("s", "SUBSURF")
        s.levels = s.render_levels = 2
    o.data.materials.append(m)
    o.data.shade_smooth()
    o.location, o.rotation_euler, o.parent = loc, rot, parent
    return o


def cyl(loc, r, h, m, parent, rot=(0, 0, 0), r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=r, radius2=r if r2 is None else r2, depth=h)
    o = bpy.context.object
    o.data.shade_smooth()
    e = o.modifiers.new("e", "EDGE_SPLIT")
    e.split_angle = 0.8
    o.data.materials.append(m)
    o.location, o.rotation_euler, o.parent = loc, rot, parent
    return o


def armchair():
    rig = bpy.data.objects.new("rig", None)
    bpy.context.collection.objects.link(rig)
    velvet = bump(pbr("velvet", (0.55, 0.13, 0.02), 0.75, Sheen_Weight=0.9, Sheen_Roughness=0.35), 60, 0.25, 4,
                  ((0.50, 0.110, 0.016), (0.58, 0.140, 0.020)))
    pillow = bump(pbr("pillow", (0.12, 0.05, 0.36), 0.8, Sheen_Weight=0.7), 45, 0.3, 4)
    wood = bump(pbr("wood", (0.10, 0.045, 0.02), 0.35), 7, 0.15, 4, ((0.06, 0.025, 0.01), (0.17, 0.08, 0.035)), (1, 1, 7))
    brass = pbr("brass", (0.85, 0.55, 0.2), 0.25, 1.0)
    c = lambda *a, **k: cushion(*a, velvet, rig, **k)
    c("base", (0, 0, 0.33), (0.98, 0.84, 0.26), bev=0.07)
    c("seat", (0, -0.07, 0.53), (0.76, 0.80, 0.22), bev=0.09, puff=1)
    c("back", (0, 0.36, 0.86), (0.98, 0.22, 0.98), bev=0.10, rot=(-0.16, 0, 0))
    c("backc", (0, 0.24, 0.88), (0.72, 0.18, 0.66), bev=0.085, rot=(-0.16, 0, 0), puff=1)
    for s in (-1, 1):
        c("arm", (s * 0.50, -0.05, 0.50), (0.20, 0.86, 0.50), bev=0.09)
        c("wing", (s * 0.49, 0.26, 1.02), (0.13, 0.36, 0.62), bev=0.06, rot=(-0.16, 0, s * -0.10))
        o = cyl((s * 0.50, -0.05, 0.755), 0.125, 0.88, velvet, rig, (math.pi / 2, 0, 0))
        o.modifiers.new("b", "BEVEL").width = 0.03
        for y in (-0.36, 0.34):
            cyl((s * 0.41, y, 0.11), 0.028, 0.22, wood, rig, (0, 0, 0), 0.042)
    for x in (-0.2, 0, 0.2):  # buttons on the backrest
        for z in (0.98, 1.16):
            b = ball("btn", 0.016, brass)
            b.location, b.parent = (x, 0.115 + 0.16 * (z - 0.88), z), rig
    cushion("pillow", (0.17, 0.06, 0.80), (0.40, 0.13, 0.38), pillow, rig, 0.055, (-0.30, 0.22, 0.1), 1)
    # round rug
    rug = pbr("rug", (0.2, 0.1, 0.4), 0.95)
    for r, col, z in ((1.12, (0.75, 0.55, 0.32), 0), (1.02, (0.10, 0.035, 0.27), 0.004), (0.80, (0.70, 0.27, 0.05), 0.008),
                      (0.72, (0.13, 0.05, 0.32), 0.012)):
        cyl((0.12, 0.05, -0.02 + z), r, 0.03, bump(pbr("rug", col, 0.95), 90, 0.5, 3), rig)
    # floor lamp
    L = (0.86, 0.32)
    cyl((*L, 0.02), 0.17, 0.035, brass, rig)
    cyl((*L, 0.80), 0.014, 1.56, brass, rig)
    shade = Nodes("shade")
    em, tl = shade.n("Emission"), shade.n("BsdfDiffuse")
    em.inputs[0].default_value, em.inputs[1].default_value = (1.0, 0.56, 0.20, 1), 2.6
    tl.inputs[0].default_value = (0.9, 0.7, 0.45, 1)
    ad = shade.n("AddShader")
    shade.put(ad.inputs[0], em.outputs[0])
    shade.put(ad.inputs[1], tl.outputs[0])
    sh = cyl((*L, 1.62), 0.27, 0.34, shade.finish(ad.outputs[0]), rig, r2=0.17)
    sh.visible_shadow = False
    p = bpy.data.objects.new("bulb", bpy.data.lights.new("bulb", "POINT"))
    bpy.context.collection.objects.link(p)
    p.data.energy, p.data.color, p.data.shadow_soft_size = 48, (1.0, 0.60, 0.26), 0.16
    p.location, p.parent = (L[0], L[1], 1.55), rig
    # mug on the armrest
    mug = pbr("mug", (0.9, 0.88, 0.84), 0.25)
    cyl((-0.50, -0.22, 0.93), 0.045, 0.10, mug, rig)
    cyl((-0.50, -0.22, 0.976), 0.038, 0.012, pbr("cocoa", (0.09, 0.03, 0.01), 0.3), rig)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.03, minor_radius=0.007)
    t = bpy.context.object
    t.data.materials.append(mug)
    t.location, t.rotation_euler, t.parent = (-0.55, -0.22, 0.93), (math.pi / 2, 0, 0), rig
    return rig


def streaks(n=420, L=60.0, seed=4):
    """Stars rushing past along the line of flight; the pattern repeats every PERIOD seconds."""
    rng = np.random.default_rng(seed)
    ang, rad = rng.uniform(0, 2 * math.pi, n), rng.uniform(3.2, 15, n)
    y0, w = rng.uniform(0, L, n), rng.uniform(0.006, 0.02, n)
    ln = rng.uniform(1.0, 3.4, n)
    col = rng.random(n)
    objs = []
    for k, m in enumerate((emit("st1", (0.80, 0.88, 1.0), 2.6), emit("st2", (1.0, 0.62, 0.25), 2.6), emit("st3", (0.62, 0.45, 1.0), 2.8))):
        sel = np.where((col * 3).astype(int) == k)[0] if k else np.where(col < 1 / 3)[0]
        v = np.zeros((len(sel) * 4, 3))
        o = obj("streaks", v.tolist(), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(len(sel))], m, False)
        objs.append((ghost(o), sel))
    speed = 30.0  # 60 units per 2 s: the pattern repeats every 2 s

    def up(s, u):
        for o, i in objs:
            y = (y0[i] + speed * (s + PHASE)) % L - 42  # flows towards -Y... away behind the chair
            c, d = np.cos(ang[i]), np.sin(ang[i])
            x, z = rad[i] * c, rad[i] * d
            v = np.empty((len(i), 4, 3))
            for q, (sy, sw) in enumerate(((-0.5, -1), (-0.5, 1), (0.5, 1), (0.5, -1))):
                v[:, q, 0] = x - d * w[i] * sw
                v[:, q, 1] = -(y + ln[i] * sy)
                v[:, q, 2] = z + c * w[i] * sw
            o.data.vertices.foreach_set("co", v.ravel())
            o.data.update()
    updates.append(up)


PHASE = 0.0


def chair_shot(back=False):
    """The chair flies towards the camera. s8 runs the camera move backwards and ends on s1's first frame."""
    global PHASE
    cam = camera(34)
    rig = armchair()
    # end of s8 = start of s1 (time 0): shift time so both pose functions agree there
    off = -DUR["s8"] if back else 0.0
    PHASE = off % 2.0
    streaks()
    starfield(900, 400, 0.0007, 6)
    area((-3.2, -3.0, 3.4), (0, 0, 0.7), 260, (1.6, 1.6), (0.70, 0.76, 1.0))
    area((2.6, 3.4, 2.6), (0, 0, 0.8), 420, (1.2, 2.4), (0.50, 0.34, 1.0))
    area((-3.0, 2.6, 1.0), (0, 0, 0.7), 240, (0.8, 2.4), (0.35, 0.55, 1.0))
    area((0.6, -4.5, 0.4), (0, 0, 0.7), 60, (2.5, 1.2), (1.0, 0.8, 0.6))

    def up(s, u):
        t = s + off
        k = ease(-t / 4.0) if back else ease(t / 5.0)
        w = 2 * math.pi
        rig.location = (0.05 * math.sin(w * t / 3.1), 0, 0.06 * math.sin(w * t / 2.3))
        rig.rotation_euler = (-0.10 + 0.035 * math.sin(w * t / 2.7), 0.05 * math.sin(w * t / 3.7), 0.30 + 0.05 * math.sin(w * t / 4.1))
        a, d = mix(-0.10, 0.42, k), mix(4.0, 5.6, k)
        look(cam, (0.12 + d * math.sin(a), -d * math.cos(a), mix(1.0, 2.3, k)), (0.16, 0, mix(0.86, 0.80, k)), 0.03 * math.sin(w * t / 3.3))
    updates.append(up)


def s1():
    chair_shot()


def s8():
    chair_shot(True)


def cover():
    cam = camera(34)
    rig = armchair()
    streaks()
    starfield(900, 400, 0.0007, 6)
    area((-3.2, -3.0, 3.4), (0, 0, 0.7), 300, (1.6, 1.6), (0.70, 0.76, 1.0))
    area((2.6, 3.4, 2.6), (0, 0, 0.8), 460, (1.2, 2.4), (0.50, 0.34, 1.0))
    area((-3.0, 2.6, 1.0), (0, 0, 0.7), 300, (0.8, 2.4), (0.35, 0.55, 1.0))
    area((0.6, -4.5, 0.4), (0, 0, 0.7), 80, (2.5, 1.2), (1.0, 0.8, 0.6))
    rig.rotation_euler = (-0.12, 0.09, 0.34)
    earth(3.0, (-2.4, 12.0, -3.4), (-0.6, -0.6, 0.6), (0.3, 0.41, 2.4))
    look(cam, (0.0, -5.0, 1.0), (0.14, 0, 1.12), -0.05)


# ------------------------------------------------------------------ space shots
def s2():
    sun = (-0.62, -0.75, 0.22)
    cam = camera(34)
    e, h = earth(1.0, (0, 0, 0), sun, (0.0, 0.0, 0.0))
    starfield(1500, 300, 0.0006)
    ring = 1.012
    tube("equator", [(ring * math.cos(a), ring * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 241)], 0.006,
         emit("eq", (1.0, 0.30, 0.01), 1.7))
    # bright darts riding the equator show how fast it turns
    darts = []
    for i in range(6):
        for j in range(16):
            darts.append((ball("d", 0.021 * (1 - j / 17), emit("dart", (1.0, 0.72, 0.30), 6.0 * (1 - j / 16) ** 1.5)), i, j))

    def up(s, u):
        w = 0.62 * s
        e.rotation_euler = (0, 0, 3.3 + w)
        for o, i, j in darts:
            a = i * math.pi / 3 + w * 1.0 - j * 0.022
            o.location = (1.016 * math.cos(a), 1.016 * math.sin(a), 0)
        d = mix(4.7, 3.9, ease(u))
        el = mix(0.34, 0.16, ease(u))
        look(cam, (0, -d * math.cos(el), d * math.sin(el)), (0, 0, 0.02), 0.20)
    updates.append(up)


def s3():
    cam = camera(36)
    _, corona = sun_ball(0.62, halo_size=3.4)
    late.append(lambda s, u: setattr(corona, "location", -cam.location.normalized() * 2.8))  # glow stays behind Earth
    starfield(1500, 300, 0.0006, 9)
    R = 2.3
    e, h = earth(0.32, (R, 0, 0), (1, 0, 0), strength=2.0, night=0.2)
    ring = [(R * math.cos(a), R * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 361)]
    tube("faint", ring, 0.006, emit("faint", (0.30, 0.36, 0.9), 0.45))
    a0 = -2.5
    tr = tube("trail", [(R * math.cos(a0 + a), R * math.sin(a0 + a), 0) for a in np.linspace(0, 5.2, 400)], 0.020,
              emit("trail", (0.04, 0.36, 1.0), 2.4))
    lit = [n for n in e.data.materials[0].node_tree.nodes if n.type == "VECT_MATH" and n.operation == "DOT_PRODUCT"][0]
    hl = [n for n in h.data.materials[0].node_tree.nodes if n.type == "VECT_MATH" and n.operation == "DOT_PRODUCT"][1]

    def up(s, u):
        k = 0.10 + 0.85 * u
        a = a0 + 5.2 * k
        p = Vector((R * math.cos(a), R * math.sin(a), 0))
        e.location = h.location = p
        e.rotation_euler = (0.0, 0.41, 3.4 + 1.5 * u)
        lit.inputs[1].default_value = -p.normalized()
        hl.inputs[1].default_value = p.normalized()
        tr.data.bevel_factor_end = k
        az, el, d = mix(-0.25, 0.25, u), mix(0.62, 0.44, ease(u)), mix(8.6, 7.6, ease(u))
        look(cam, (d * math.sin(az) * math.cos(el), -d * math.cos(az) * math.cos(el), d * math.sin(el)), (0, 0, -0.05), 0.12)
    updates.append(up)


def on_globe(lat, lon, r=1.0):
    a, b = math.radians(lat), math.radians(lon)
    return Vector((r * math.cos(a) * math.cos(b), r * math.cos(a) * math.sin(b), r * math.sin(a)))


def label(txt, loc, size, up, normal, m):
    c = bpy.data.curves.new("t", "FONT")
    c.body, c.size, c.align_x = txt, size, "CENTER"
    c.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    c.materials.append(m)
    o = bpy.data.objects.new("t", c)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return ghost(o)


def s4():
    """True map positions. The gold arc is the great circle from New York to Los Angeles, lifted for looks."""
    ny, la = on_globe(40.71, -74.01), on_globe(34.05, -118.24)
    mid = (ny + la).normalized()
    cam = camera(30)
    sun = (mid + Vector((0.45, 0.10, 0.45))).normalized()
    e, h = earth(1.0, (0, 0, 0), sun, (0, 0, 0), 1.7, cloud=False)
    starfield(1200, 300, 0.0006, 5)
    ang = ny.angle(la)
    pts = []
    for t in np.linspace(0, 1, 160):
        p = (ny * math.sin((1 - t) * ang) + la * math.sin(t * ang)) / math.sin(ang)
        pts.append(p * (1.004 + 0.13 * math.sin(math.pi * t)))
    arc = tube("arc", pts, 0.0052, emit("arc", (1.0, 0.30, 0.01), 2.0))
    head = ball("head", 0.013, emit("head", (1.0, 0.85, 0.55), 7))
    hg = glow_card("hg", (1.0, 0.5, 0.12), 0.07, 2.4)
    white = emit("w", (1, 1, 1), 5.0)
    labs = []
    for p, txt in ((ny, "NEW YORK"), (la, "LOS ANGELES")):
        ball("pin", 0.010, white, p * 1.004)
        labs.append((label(txt, p, 0.052, None, None, white), p))
    # city labels are drawn a little towards the camera and always face it

    def up(s, u):
        k = ease((s - 0.25) / 1.9)
        arc.data.bevel_factor_end = max(0.001, k)
        head.location = hg.location = pts[min(159, int(k * 159))]
        d = mix(3.35, 2.95, ease(u))
        cpos = (mid + Vector((0, 0, -0.42)) + Vector((0.10, -0.06, 0)) * mix(-1.5, 1, u)).normalized() * d
        look(cam, cpos, mid * 0.94 + Vector((0, 0, 0.03)), 0.0)
        cq = cam.rotation_quaternion
        for o, p in labs:
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = cq
            o.location = p * 1.02 + cq @ Vector((-0.06 if o.data.body[0] == "N" else 0.05, -0.075, 0.09))
    updates.append(up)


def s5():
    """Our galaxy as an illustration: painted spiral disc plus thousands of separate star points."""
    cam = camera(36)
    starfield(900, 300, 0.0005, 8)
    g = Nodes("disc")
    tx = g.n("TexImage")
    tx.image = bpy.data.images.load(os.path.join(TEX, "galaxy.png"))
    em, tr, ad = g.n("Emission"), g.n("BsdfTransparent"), g.n("AddShader")
    g.put(em.inputs[0], tx.outputs[0])
    em.inputs[1].default_value = 1.9
    g.put(ad.inputs[0], em.outputs[0])
    g.put(ad.inputs[1], tr.outputs[0])
    m = g.finish(ad.outputs[0])
    rig = bpy.data.objects.new("rig", None)
    bpy.context.collection.objects.link(rig)
    q = obj("disc", [(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [(0, 1, 2, 3)], m, False, rig)
    uv = q.data.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    bulge = glow_card("bulge", (1.0, 0.66, 0.34), 0.75, 2.2, 2.4)
    d = np.load(os.path.join(TEX, "stars.npy"))
    for k, col in enumerate(((0.62, 0.74, 1.0), (1.0, 0.80, 0.58), (1.0, 0.45, 0.62))):
        p = d[d[:, 4] == k]
        v, f = [], []
        for x, y, z, s, _ in p:
            b = len(v)
            v += [(x - s, y, z), (x, y - s, z), (x + s, y, z), (x, y + s, z)]
            f.append((b, b + 1, b + 2, b + 3))
        ghost(obj("pts", v, f, emit("p", col, 1.7), False, rig))
    R = 1.62  # about half-way out, like the Sun
    a0 = -2.35
    orb = [(R * math.cos(a), R * math.sin(a), 0.03) for a in np.linspace(a0, a0 - 2 * math.pi, 361)]
    f = tube("orb", orb, 0.005, emit("orbf", GOLD, 0.5))
    t = tube("trail", orb, 0.014, emit("orbt", (1.0, 0.30, 0.01), 2.4))
    dot = ball("sol", 0.05, emit("sol", (1.0, 0.80, 0.42), 7))
    gl = glow_card("solg", (1.0, 0.52, 0.12), 0.28, 2.6)
    for o in (f, t, dot, gl):
        o.parent = rig

    def up(s, u):
        k = 0.05 + 0.30 * u
        a = a0 - 2 * math.pi * k
        rig.rotation_euler[2] = 0.0
        t.data.bevel_factor_end = k
        dot.location = gl.location = (R * math.cos(a), R * math.sin(a), 0.03)
        el, d = mix(0.98, 0.68, ease(u)), mix(9.6, 7.6, ease(u))
        look(cam, (0.0, -d * math.cos(el), d * math.sin(el)), (0, 0.0, 0), mix(-0.42, -0.26, u))
    updates.append(up)


def s6():
    """Earth's path seen in the galaxy's frame: orbit plane tilted 60 degrees to the direction of travel, so Earth
    sometimes leads the Sun and sometimes trails it. The coil is squeezed: really the Sun covers about 48 orbit
    radii per lap."""
    cam = camera(38)
    R, V = 1.0, 2.1                        # orbit radius, Sun's advance per lap
    e1 = Vector((0, 1, 0))                 # in the orbit plane, square to the motion (+X)
    e2 = Vector((math.cos(math.radians(60)), 0, math.sin(math.radians(60))))
    sb, corona = sun_ball(0.27)
    e, h = earth(0.21, (0, 0, 0), (1, 0, 0), strength=2.2, night=0.35)
    lit = [n for n in e.data.materials[0].node_tree.nodes if n.type == "VECT_MATH" and n.operation == "DOT_PRODUCT"][0]
    hl = [n for n in h.data.materials[0].node_tree.nodes if n.type == "VECT_MATH" and n.operation == "DOT_PRODUCT"][1]
    starfield(1600, 300, 0.0006, 12)

    def pos(L):
        a = 2 * math.pi * L - 0.6
        return Vector((V * L, 0, 0)) + e1 * (R * math.cos(a)) + e2 * (R * math.sin(a))
    L1 = 4.1
    n = 900
    path = tube("path", [pos(L1 * i / n) for i in range(n + 1)], 0.030, emit("path", (0.04, 0.36, 1.0), 2.4))
    sp = tube("sunpath", [(V * L1 * i / 100, 0, 0) for i in range(101)], 0.010, emit("sunp", (1.0, 0.30, 0.01), 1.3))
    st = pos(0)
    ball("start", 0.055, emit("start", (1, 1, 1), 4), st)
    glow_card("startg", (0.8, 0.85, 1.0), 0.26, 1.6).location = st
    txt = label("START", st, 0.30, None, None, emit("w", (1, 1, 1), 5.0))
    txt.rotation_mode = "QUATERNION"

    def up(s, u):
        L = mix(0.55, 4.0, u ** 0.9)
        p, c = pos(L), Vector((V * L, 0, 0))
        e.location = h.location = p
        sb.location = c
        d = (c - p).normalized()
        lit.inputs[1].default_value = d
        hl.inputs[1].default_value = -d
        e.rotation_euler = (0, 0.41, 14 * u)
        path.data.bevel_factor_end = L / L1
        sp.data.bevel_factor_end = L / L1
        # camera looks down the path from the side, start point stays in view
        k = ease(u)
        tgt = Vector((V * L * 0.52, 0, 0))
        dist = mix(5.2, 11.2, k)
        dr = Vector((0.35, -0.80, 0.48)).normalized()
        look(cam, tgt + dr * dist, tgt, mix(0.70, 0.88, k))
        corona.location = c + (c - cam.location).normalized() * 1.4             # glow stays behind Earth
        txt.rotation_quaternion = cam.rotation_quaternion
        txt.location = st + cam.rotation_quaternion @ Vector((0, 0.26, 0.1))
        txt.scale = (dist / 9,) * 3
    updates.append(up)


# ------------------------------------------------------------------- footprint
def s7():
    """A small slim three-toed print pressed into dried mud. Generic, not a real specimen."""
    n, half = 1200, 3.3
    ax = np.linspace(-half, half, n)
    X, Y = np.meshgrid(ax, ax)
    rng = np.random.default_rng(3)

    def noise(cells, seed):
        g = np.random.default_rng(seed).uniform(-1, 1, (cells + 2, cells + 2))
        x = (ax + half) / (2 * half) * cells
        i = np.minimum(x.astype(int), cells)
        f = x - i
        f = f * f * (3 - 2 * f)
        r = g[i] * (1 - f)[:, None] + g[i + 1] * f[:, None]
        return r[:, i] * (1 - f) + r[:, i + 1] * f
    wx, wy = X + 0.03 * noise(16, 1), Y + 0.03 * noise(16, 2)

    def seg(ax_, ay, bx, by, ra, rb):
        """Distance to a tapered capsule, negative inside."""
        dx, dy = bx - ax_, by - ay
        t = np.clip(((wx - ax_) * dx + (wy - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        return np.hypot(wx - ax_ - t * dx, wy - ay - t * dy) - (ra + (rb - ra) * t)
    parts = [seg(0, -0.34, 0, -0.20, 0.055, 0.12)]                      # small heel
    for ang, ln in ((-33, 0.60), (0, 0.98), (33, 0.60)):
        a = math.radians(ang)
        sx, sy = math.sin(a), math.cos(a)
        parts += [seg(0.05 * sx, -0.20, sx * ln * 0.72, -0.20 + sy * ln * 0.72, 0.075, 0.062),
                  seg(sx * ln * 0.72, -0.20 + sy * ln * 0.72, sx * (ln + 0.12), -0.20 + sy * (ln + 0.12), 0.058, 0.004)]
        for q in (0.34, 0.60):                                          # toe pads
            parts.append(np.hypot(wx - sx * ln * q, wy + 0.20 - sy * ln * q) - 0.083)
    k = 26.0
    d = -np.log(sum(np.exp(-k * p) for p in parts)) / k                 # smooth union
    z = -0.15 / (1 + np.exp(d / 0.020)) + 0.045 * np.exp(-((d - 0.075) / 0.055) ** 2)
    z += 0.030 * noise(9, 4) + 0.014 * noise(28, 5) + 0.006 * noise(104, 6) + 0.003 * noise(312, 7)
    # mud cracks: edges between random cells, faded inside the print
    c = rng.uniform(-half, half, (190, 2))
    ds = np.sort(np.stack([np.hypot(X + 0.05 * noise(38, 8) - a, Y + 0.05 * noise(38, 9) - b) for a, b in c]), 0)
    gap = ds[1] - ds[0]
    z -= 0.085 * np.exp(-(gap / 0.022) ** 2) * np.clip((d - 0.02) / 0.15, 0, 1)
    idx = np.arange(n * n).reshape(n, n)
    faces = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4)
    rock = bump(pbr("rock", (0.3, 0.15, 0.08), 0.85), 9, 0.35, 8, ((0.20, 0.085, 0.045), (0.46, 0.25, 0.13)))
    obj("mud", np.stack([X, Y, z], -1).reshape(-1, 3).tolist(), faces.tolist(), rock)
    prng = random.Random(2)
    for _ in range(140):                                                # pebbles
        x, y = prng.uniform(-2, 2), prng.uniform(-2, 2)
        i, j = int((y + half) / (2 * half) * (n - 1)), int((x + half) / (2 * half) * (n - 1))
        if d[i, j] < 0.10:
            continue
        r = prng.uniform(0.008, 0.028)
        o = ball("peb", r, rock, (x, y, z[i, j] + r * 0.3))
        o.scale, o.visible_shadow, o.visible_diffuse = (1, prng.uniform(0.6, 1), 0.7), True, True
    cam = camera(32)
    key = area((-3, 1.2, 1.0), (0, 0, 0), 330, (0.5, 0.5), (1.0, 0.62, 0.32))
    area((2.5, -1.5, 3.2), (0, 0, 0), 60, (3, 3), (0.45, 0.42, 1.0))
    dust = emit("dust", (1.0, 0.75, 0.45), 1.3)
    ds_ = [(ball("du", prng.uniform(0.0015, 0.0035), dust), prng.uniform(-0.8, 0.8), prng.uniform(-1.4, 0.8), prng.uniform(0.15, 1.3),
            prng.uniform(0, 6.3)) for _ in range(60)]

    def up(s, u):
        a = mix(2.55, 2.95, u)                                          # the low light sweeps round the print
        key.location = (3.0 * math.cos(a), 3.0 * math.sin(a), mix(1.25, 0.85, u))
        key.rotation_euler = (-key.location).to_track_quat("-Z", "Y").to_euler()
        for o, x, y, h, ph in ds_:
            o.location = (x + 0.05 * s + 0.03 * math.sin(s + ph), y + 0.02 * s, h + 0.03 * math.sin(0.8 * s + ph))
        look(cam, (mix(0.30, -0.12, u), mix(-1.75, -1.25, u), mix(3.3, 3.0, u)), (0, 0.05, 0), mix(0.10, -0.04, u))
    updates.append(up)


reset()
globals()[shot]()
os.makedirs(OUT, exist_ok=True)
args = [int(a) for a in sys.argv[4:]]
rng_f = range(args[0], args[1] + 1) if len(args) == 2 else args or range(N)
sc = bpy.context.scene
for f in rng_f:
    path = f"{OUT}/{f:04d}.png"
    if os.path.exists(path):
        continue
    sc.cycles.seed = f
    for fn in updates + late:
        fn(f / FPS, f / max(1, N - 1))
    bpy.context.view_layer.update()
    sc.render.filepath = OUT + f"/tmp_{f:04d}.png"
    bpy.ops.render.render(write_still=True)
    os.replace(sc.render.filepath, path)
