"""3D scenes for the champagne cork Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <out_dir> [first last | frame]
Existing frames are skipped, so an interrupted render resumes. SCALE=0.5 renders at half size.
1 unit = 10 cm. Gas, shock rings, colours and timing are illustrations, slowed down and not to scale.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Euler, Vector

FPS = 30
W, H = 720, 1280
DUR = {"s1": 3.45, "s2": 3.7, "s3": 4.1, "s4": 4.5, "s5": 3.2, "s6": 3.3, "s7": 3.2, "s8": 5.6, "loop": 0.4, "cover": 0.04}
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
    c.samples = int(os.environ.get("SAMPLES", 64 if shot == "cover" else 8))
    c.use_adaptive_sampling = False
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_quality = os.environ.get("DQ", "HIGH")
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 7, 1, 3, 7
    c.transparent_max_bounces = 40
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    s.render.use_persistent_data = True
    if os.environ.get("THREADS"):
        s.render.threads_mode, s.render.threads = "FIXED", int(os.environ["THREADS"])
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.resolution_percentage = round(100 * float(os.environ.get("SCALE", 1)))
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


# ------------------------------------------------------------------ props
TOP = 3.02  # height of the bottle mouth
GLASS = [(0.0, 0.0), (0.40, 0.0), (0.40, 0.0), (0.44, 0.05), (0.445, 0.4), (0.445, 1.2), (0.425, 1.5), (0.35, 1.85),
         (0.235, 2.2), (0.172, 2.5), (0.155, 2.75), (0.152, 2.84), (0.152, 2.84), (0.182, 2.855), (0.186, 2.90),
         (0.168, 2.93), (0.155, 2.95), (0.155, 3.0), (0.145, TOP), (0.118, TOP), (0.105, 3.0), (0.10, 2.9), (0.10, 2.6)]


def bottle(parent=None, sealed=False, frost=False):
    g = pbr("glass", (0.004, 0.030, 0.012), 0.06, Coat_Weight=1.0, Coat_Roughness=0.02, Specular_IOR_Level=0.8)
    if frost:
        bump(g, 34, 0.16, 8.0, ((0.004, 0.032, 0.013), (0.10, 0.16, 0.14)), lo=0.42, hi=0.85)
        g.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.16
    lathe("bottle", curve_pts(GLASS), g, 128, parent=parent)
    # gold foil: crinkled skin a little outside the glass, torn at the top once opened
    foil = bump(pbr("foil", (1.0, 0.58, 0.16), 0.24, 1.0), 14, 0.55, 5.0, stretch=(1, 1, 0.5))
    top = 2.80 if sealed else 2.72
    pr = [(r + 0.007, z) for r, z in curve_pts(GLASS) if 2.02 < z < top]
    lathe("foil", [(pr[0][0] - 0.006, pr[0][1] - 0.004)] + pr, foil, 160, parent=parent,
          warp=lambda r, z, a: (r + 0.003 * math.sin(14 * a + 9 * z), z + (0.022 * math.sin(5 * a) + 0.012 * math.sin(13 * a + 1)
                                                                          if z > top - 0.06 and not sealed else 0)))
    # plain label with gold bands and one medallion, no words or brand
    lab, gm = pbr("label", (0.020, 0.012, 0.075), 0.45), pbr("gold", (1.0, 0.55, 0.14), 0.22, 1.0)
    for z0, z1, m, d in ((0.45, 1.22, lab, 0.004), (0.50, 0.525, gm, 0.007), (1.145, 1.17, gm, 0.007)):
        lathe("band", [(0.445 + d, z0), (0.445 + d, z1)], m, 128, parent=parent)
    if frost:  # small gold studs make the turning bottle easy to see
        for k in range(6):
            a = k * math.pi / 3
            stud = lathe("stud", [(0, 0.016), (0.055, 0.010), (0.062, 0.0)], gm, 32, parent=parent)
            n = Vector((math.cos(a), math.sin(a), 0.22)).normalized()
            stud.location, stud.rotation_euler = (0.402 * n.x / 0.977, 0.402 * n.y / 0.977, 1.64), n.to_track_quat("Z", "Y").to_euler()
    for k in range(5):
        a0 = -math.pi / 2 + k * 2 * math.pi / 5
        vs = []
        for i in range(48):
            t = i * math.pi / 24
            rad = 0.15 * (1 + (0.18 if i % 4 < 2 else 0))
            a = a0 + rad * math.cos(t) / 0.454
            vs.append((0.4545 * math.cos(a), 0.4545 * math.sin(a), 0.835 + rad * math.sin(t)))
        c = (0.4545 * math.cos(a0) * 1.012, 0.4545 * math.sin(a0) * 1.012, 0.835)
        obj("medal", vs + [c], [(i, (i + 1) % 48, 48) for i in range(48)], gm, False, parent)


CORK = [(0.0, -0.27), (0.125, -0.27), (0.150, -0.25), (0.146, -0.18), (0.120, -0.06), (0.108, 0.03), (0.112, 0.06),
        (0.148, 0.085), (0.156, 0.13), (0.150, 0.19), (0.115, 0.225), (0.05, 0.236), (0.0, 0.238)]


def cork(parent=None, seated=False):
    """Mushroom-shaped cork, origin near its neck. The foot flares once it has left the bottle."""
    m = bump(pbr("cork", (0.6, 0.38, 0.2), 0.78), 30, 0.8, 9.0, ((0.20, 0.085, 0.030), (0.70, 0.42, 0.20)), stretch=(1, 1, 0.55), lo=0.30, hi=0.50)
    rng = random.Random(2)
    ph = [rng.uniform(0, 6.3) for _ in range(6)]

    def warp(r, z, a):
        return r * (1 + 0.012 * math.sin(7 * a + ph[0]) * math.sin(23 * z) + 0.010 * math.sin(17 * a + 31 * z + ph[1])), z
    p = [(min(r, 0.10) if seated and z < 0.05 else r, z) for r, z in CORK]
    return lathe("cork", curve_pts(p, 8), m, 96, warp, parent)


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


def ring_pts(r, z, n=64):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for k in range(n)]


def cage(parent=None):
    m = pbr("wire", (0.75, 0.72, 0.68), 0.25, 1.0)
    cap = pbr("cap", (0.10, 0.04, 0.42), 0.25, 0.6, Coat_Weight=1.0)
    lathe("cap", [(0, TOP + 0.262), (0.10, TOP + 0.258), (0.140, TOP + 0.235), (0.146, TOP + 0.215)], cap, 64, parent=parent)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        pr = [(0.128, TOP + 0.262), (0.158, TOP + 0.215), (0.172, TOP + 0.12), (0.166, TOP + 0.02), (0.196, 2.84)]
        wire([(r * math.cos(a), r * math.sin(a), z) for r, z in curve_pts(pr, 6)], m, 0.008, parent)
    wire(ring_pts(0.128, TOP + 0.262), m, 0.008, parent, True)
    wire(ring_pts(0.196, 2.84), m, 0.010, parent, True)


def plume(n, pos, mat=None, seed=1, noise=3.2):
    """n soft puffs. pos(i, rng_values, seconds) -> (location, radius, (r, g, b, alpha)) or None when hidden."""
    rng = random.Random(seed)
    m = mat or soft("gas", 2.2, noise, (0.33, 0.72), drift=1.4, card=True)
    me = None
    for i in range(n):
        if me is None:
            o = obj("puff", [(math.cos(a * math.pi / 16), math.sin(a * math.pi / 16), 0) for a in range(32)], [tuple(range(32))], m, False)
            me = o.data
        else:
            o = bpy.data.objects.new("puff", me)
            bpy.context.collection.objects.link(o)
        ghost(o)
        o.visible_glossy = o.visible_transmission = False
        o.rotation_mode = "QUATERNION"
        v = [rng.random() for _ in range(6)]

        def up(s, u, o=o, i=i, v=v):
            r = pos(i, v, s)
            o.hide_render = r is None or r[1] < 1e-3 or r[2][3] < 0.004
            if not o.hide_render:
                o.location, o.scale, o.color = r[0], (r[1],) * 3, r[2]
                o.rotation_quaternion = bpy.context.scene.camera.rotation_quaternion
        updates.append(up)


def specks(n, pos, m, seed=4, r=0.006):
    rng = random.Random(seed)
    me = None
    for i in range(n):
        if me is None:
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
            o = bpy.context.object
            o.data.shade_smooth()
            o.data.materials.append(m)
            me = o.data
        else:
            o = bpy.data.objects.new("speck", me)
            bpy.context.collection.objects.link(o)
        ghost(o)
        v = [rng.random() for _ in range(6)]

        def up(s, u, o=o, v=v):
            p = pos(v, s)
            o.hide_render = p is None
            if p:
                o.location, o.scale = p, (r * (0.5 + v[5]),) * 3
        updates.append(up)


def jet(s, v, speed, life, spread=0.30, r0=0.07, grow=0.30, z0=TOP, col=(0.80, 0.84, 1.0), al=0.5, start=0.0, slow=1.6):
    """One puff of a jet that leaves the mouth, spreads and slows down."""
    s0 = start + v[0] * life
    age = s - s0
    if age < 0:
        return None
    age %= life
    q = age / life
    d = speed * (1 - math.exp(-slow * q)) / (1 - math.exp(-slow))
    a, rr = 2 * math.pi * v[1], math.sqrt(v[2]) * spread * d
    return ((rr * math.cos(a), rr * math.sin(a), z0 - 0.05 + d * (1 - 0.35 * v[2])), r0 + grow * d * (0.6 + 0.6 * v[3]),
            (*col, al * min(1, q * 8) * (1 - q) ** 1.3))


def ice(n, area_xy, z0, layers, seed=8, size=0.20, hole=0.0):
    m = pbr("ice", (0.80, 0.92, 1.0), 0.07, Transmission_Weight=0.82, IOR=1.25)
    bump(m, 5, 0.35)
    rng = random.Random(seed)
    out = []
    for i in range(n):
        bpy.ops.mesh.primitive_cube_add(size=size * rng.uniform(0.8, 1.15))
        o = bpy.context.object
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = 0.028, 3
        o.data.shade_smooth()
        o.data.materials.append(m)
        a, r = rng.uniform(0, 2 * math.pi), mix(hole, area_xy, math.sqrt(rng.random()))
        lay = rng.randrange(layers)
        o.location = (r * math.cos(a), r * math.sin(a), z0 + 0.09 + lay * 0.15 * (1 - 0.6 * r / area_xy))
        o.rotation_euler = [rng.uniform(0, 3) for _ in range(3)]
        o.visible_shadow = False
        out.append(o)
    return out


# ------------------------------------------------------------------ shots
def pop(t0=0.0):
    """Shot 1 and its loop frames share one set-up. t0 shifts the clock."""
    rig, ck = empty(), empty("cork")
    bottle(rig)
    cork(ck)
    studio(3.4)
    bokeh(k=1.2, z=3.5)
    cam = camera(27)
    m = pbr("drop", (1.0, 0.86, 0.6), 0.02, Transmission_Weight=1.0, IOR=1.33)

    def z(s):
        return TOP + 0.02 + max(0.0, 0.33 + 0.235 * s if s > 0 else 0.33 + s * 0.9)

    def up(s, u):
        s += t0
        ck.location = (0.0 + 0.02 * s, 0, z(s) + 0.05)
        ck.rotation_euler = (0.10 - 0.10 * s, 0.10 + 0.22 * s, 1.1 * s)
        look(cam, (0.55 - 0.16 * s, -3.15 + 0.17 * s, TOP + 0.42 + 0.17 * s), (0, 0, TOP + 0.30 + 0.17 * s), 0.05)
    updates.append(up)
    plume(46, lambda i, v, s: jet(s + t0 + 1.6, v, 1.5, 1.5, 0.30, 0.05, 0.20, al=0.52 * min(1, max(0, (s + t0 + 0.15) * 6.6)),
                                  col=(0.78, 0.80, 1.0)))

    def dr(v, s):
        s += t0 + 0.12
        if s < 0:
            return None
        a, sp = 2 * math.pi * v[0], 0.25 + 0.5 * v[1]
        k = 1 - math.exp(-1.1 * s)
        return (0.12 * math.cos(a) + sp * k * math.cos(a), 0.12 * math.sin(a) + sp * k * math.sin(a), TOP + (0.35 + 1.1 * v[2]) * k)
    specks(46, dr, m, r=0.013)


def s1():
    pop()


def loop():
    pop(-0.4)


def s2():
    """Ice melts away, the light turns from blue to amber and the bar climbs from 4.7 to 10.2."""
    rig, ck = empty(), empty("c")
    bottle(rig, sealed=True)
    cork(ck, True)
    ck.location = (0, 0, TOP + 0.0)
    cage(rig)
    floor()
    bokeh(k=0.8, z=3.0)
    ls = studio(1.7, 1.3)
    cubes = ice(95, 1.0, 0.0, 6, hole=0.50)
    base = [(tuple(o.location), o.scale[0]) for o in cubes]
    cam = camera(31)
    # pressure bar beside the bottle: glass tube with a glowing fill
    x, y, z0, h = 0.86, 0.15, 1.05, 2.1
    tube = emit("tube", (0.045, 0.028, 0.12), 1.0)
    ghost(lathe("tube", [(0, 0), (0.085, 0), (0.085, h), (0, h)], tube)).location = (x, y + 0.2, z0)
    fm = emit("fill", (0.2, 0.5, 1.0), 1.1)
    fill = lathe("fill", [(0, 0), (0.06, 0), (0.06, 1), (0, 1)], fm)
    fill.location = (x, y, z0)
    ghost(fill)
    wm = pbr("tick", (0.9, 0.9, 0.95), 0.4)
    for k in range(5):
        wire([(x + 0.10, y - 0.02, z0 + h * k / 4), (x + 0.16, y - 0.02, z0 + h * k / 4)], wm, 0.007)
    cold, hot = (0.35, 0.60, 1.0), (1.0, 0.45, 0.12)

    def up(s, u):
        q = ease((s - 0.7) / 2.1)
        c = [mix(a, b, q) for a, b in zip(cold, hot)]
        for L, w in zip(ls, (0.75, 0.6, 1.0, 0.8)):
            L.data.color = [mix(1.0, a, w) for a in c]
        for o, (p, sc) in zip(cubes, base):
            f = max(0.02, 1 - q)
            o.location = (p[0], p[1], p[2] * f - 0.25 * q)
            o.scale = (sc * f ** 0.5,) * 3
        fill.scale = (1, 1, h * mix(4.7, 10.2, q) / 12)
        fm.node_tree.nodes["Emission"].inputs[0].default_value = (*[mix(a, b, q) for a, b in zip((0.03, 0.28, 1), (1, 0.16, 0.01))], 1)
        look(cam, (0.35 - 0.35 * u, -6.7 + 0.5 * u, 2.1), (0.20, 0, 1.72))
    updates.append(up)


def s3():
    """The camera flies along with the cork; evenly spaced light marks rush past."""
    ck = empty()
    cork(ck)
    studio(0, 0.9)
    cam = camera(30)
    m = [emit("t1", (1.0, 0.30, 0.02), 1.3), emit("t2", (0.22, 0.10, 0.85), 1.0)]
    marks = []
    for k in range(26):
        for side in (-1, 1):
            o = obj("mark", [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [(0, 1, 2, 3)], m[k % 4 != 0], False)
            ghost(o)
            marks.append((o, k, side))
    streak = emit("st", (0.6, 0.55, 1.0), 0.9)
    rng = random.Random(3)
    lines = [(ghost(obj("ln", [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [(0, 1, 2, 3)], streak, False)),
              rng.uniform(-2.6, 2.6), rng.uniform(1.5, 5.5), rng.random()) for _ in range(46)]

    def travel(s):  # distance flown; speed ramps up over 1.6 s
        return 7.5 * (s - 0.8 * (1 - math.exp(-s / 0.8)))

    def up(s, u):
        d, v = travel(s), 1 - math.exp(-s / 0.8)
        for o, k, side in marks:
            z = (k * 0.42 - d) % (26 * 0.42) - 5.4
            big = k % 4 == 0
            o.location, o.scale = (side * (1.02 if big else 1.08), 1.3, z), (0.34 if big else 0.2, 1, 0.022 + 0.16 * v)
        for o, x, y, p in lines:
            o.location, o.scale = (x, y, (p * 12 - 1.3 * d) % 12 - 6), (0.012, 1, 0.05 + 1.5 * v)
        ck.location = (0.03 * math.sin(3 * s), 0, 0.05 * math.sin(2.1 * s))
        ck.rotation_euler = (-0.10 + 0.22 * math.sin(2.2 * s), 0.30 * math.sin(1.7 * s), 1.6 * s)
        look(cam, (0.5 - 0.3 * u, -2.5 + 0.2 * u, -0.15), (0, 0, 0.0), 0.12)
    updates.append(up)
    plume(16, lambda i, v, s: ((0.10 * (v[1] - .5), 0.1, -0.25 - 1.5 * ((v[0] + 1.6 * s) % 1)), 0.09 + 0.22 * ((v[0] + 1.6 * s) % 1),
                               (0.75, 0.75, 1, 0.22 * (1 - (v[0] + 1.6 * s) % 1))))


def s4():
    """The gas starts behind the cork, wraps around it and shoots ahead."""
    rig, ck = empty(), empty("cork")
    bottle(rig)
    cork(ck)
    studio(3.8, 1.1)
    bokeh(k=0.9, z=4.0)
    cam = camera(33)

    def up(s, u):
        ck.location = (0, 0, TOP + 0.36 + 0.21 * s)
        ck.rotation_euler = (0.05 + 0.10 * s, 0.13 * s, 0.7 * s)
        q = ease((s - 0.6) / 2.8)
        look(cam, (0.45, -4.6 - 0.9 * q, TOP + 0.55 + 0.75 * q), (0, 0, TOP + 0.55 + 0.75 * q))
    updates.append(up)

    def front(s):  # how high the gas has reached above the mouth
        return 0.25 + 3.6 * ease((s - 0.55) / 2.3)

    def pos(i, v, s):
        f = front(s)
        q = (v[0] + 0.55 * s) % 1
        d = q * f
        zc = 0.36 + 0.21 * s  # the cork's height: the gas parts around it
        a = 2 * math.pi * v[1]
        rr = 0.03 + math.sqrt(v[2]) * (0.10 + 0.14 * d)
        rr += 0.17 * math.exp(-((d - zc) / 0.30) ** 2)
        c = mix(0.0, 1.0, min(1, d / 2.6))
        return ((rr * math.cos(a), rr * math.sin(a), TOP + d), 0.055 + 0.075 * d + 0.03 * v[3],
                (mix(0.72, 0.52, c), mix(0.80, 0.62, c), 1.0, 0.55 * min(1, (1 - q) * 4) * min(1, q * 10)))
    plume(110, pos, soft("gas", 2.0, 4.2, (0.30, 0.68), drift=2.5, card=True))
    hot = emit("streak", (0.75, 0.85, 1.0), 3.0)

    def sp(v, s):
        q = (v[0] + 0.9 * s) % 1
        d = q * front(s)
        a, rr = 2 * math.pi * v[1], 0.16 + 0.10 * d * v[2] + 0.12 * math.exp(-((d - 0.36 - 0.21 * s) / 0.3) ** 2)
        return None if s < 0.55 else (rr * math.cos(a), rr * math.sin(a), TOP + d)
    specks(46, sp, hot, r=0.009)


def s5():
    """A bright shock disk stands in the jet between the mouth and the cork, then fades."""
    rig, ck = empty(), empty("cork")
    bottle(rig)
    cork(ck)
    studio(3.3, 0.7)
    bokeh(k=0.6, z=3.4)
    cam = camera(24)
    disk = lathe("disk", [(0, 0), (0.10, 0.0), (0.135, 0.012)], soft("disk", 0.01, 0))
    halo = lathe("halo", [(0.30 * math.sin(a * math.pi / 24), 0.055 * math.cos(a * math.pi / 24)) for a in range(25)], soft("halo", 2.2, 0))
    barrel = lathe("barrel", curve_pts([(0.10, 0), (0.20, 0.12), (0.215, 0.22), (0.17, 0.34), (0.135, 0.40)]), soft("barrel", 1.5, 7.0, (0.25, 0.75), rim=True, drift=6))
    for o in (disk, halo, barrel):
        ghost(o)
    light = bpy.data.objects.new("p", bpy.data.lights.new("p", "POINT"))
    bpy.context.collection.objects.link(light)
    light.data.color, light.data.shadow_soft_size = (0.7, 0.8, 1.0), 0.1

    def up(s, u):
        on = ease((s - 0.35) / 0.35) * (1 - ease((s - 2.7) / 0.5))
        fl = on * (0.92 + 0.08 * math.sin(31 * s))
        z = 0.40 + 0.02 * math.sin(5 * s)
        barrel.location, barrel.scale = (0, 0, TOP), (1, 1, z / 0.40)
        disk.location = halo.location = (0, 0, TOP + z)
        disk.color, halo.color = (2.6, 2.9, 3.4, fl), (0.9, 1.2, 2.6, 0.75 * fl)
        barrel.color = (0.35, 0.55, 1.6, 0.42 * fl)
        light.location, light.data.energy = (0, 0, TOP + z + 0.02), 4.5 * fl
        ck.location = (0.01, 0, TOP + 0.98 + 0.05 * s)
        ck.rotation_euler = (0.12 + 0.1 * s, 0.1, 0.6 * s)
        look(cam, (0.5 - 0.3 * u, -3.2 + 0.45 * u, TOP + 0.52), (0, 0, TOP + 0.36))
    updates.append(up)
    plume(34, lambda i, v, s: jet(s + 2, v, 1.6, 0.9, 0.26, 0.06, 0.20, col=(0.40, 0.48, 1.0), al=0.46))


def s6():
    """Blue haze and tiny white crystals pour from the mouth."""
    rig = empty()
    bottle(rig)
    studio(3.0, 0.75, 0.8)
    bokeh(k=0.55, z=3.2)
    cam = camera(29)
    x, z0, h = 0.62, 2.35, 1.6
    tube = emit("tube", (0.045, 0.028, 0.12), 1.0)
    ghost(lathe("tube", [(0, 0), (0.052, 0), (0.052, h), (0, h)], tube)).location = (x, 0.15, z0)
    fm = emit("fill", (1, 0.4, 0.1), 1.1)
    fill = ghost(lathe("fill", [(0, 0), (0.034, 0), (0.034, 1), (0, 1)], fm))
    fill.location = (x, 0, z0)

    def up(s, u):
        q = ease((s - 0.3) / 2.3)
        fill.scale = (1, 1, h * mix(0.95, 0.06, q))
        fm.node_tree.nodes["Emission"].inputs[0].default_value = (*[mix(a, b, q) for a, b in zip((1, 0.20, 0.01), (0.03, 0.30, 1))], 1)
        look(cam, (-0.3 + 0.45 * u, -3.9 + 0.35 * u, TOP + 0.35), (0.10, 0, TOP + 0.22))
    updates.append(up)

    def pos(i, v, s):
        r = jet(s + 2.6, v, 1.5, 2.4, 0.34, 0.07, 0.24, al=0.80, col=(0.10, 0.24, 1.0))
        if not r:
            return None
        (px, py, pz), rad, c = r
        w = 0.05 * (pz - TOP)
        k = min(1, max(0, (pz - TOP) / 1.4))
        return (px + w * math.sin(2 * s + 6 * v[4]), py, pz), rad, (mix(0.30, 0.07, k), mix(0.52, 0.17, k), 1.0, c[3])
    plume(60, pos, soft("gas", 2.0, 3.6, (0.30, 0.70), drift=0.9, card=True))

    def cr(v, s):
        r = jet(s + 2.6, v, 1.7, 2.2, 0.42)
        return r and (r[0][0], r[0][1] - 0.1, r[0][2])
    specks(110, cr, emit("crystal", (0.85, 0.93, 1.0), 5.0), r=0.0055)


def s7():
    """The cork streaks in from the left and freezes while a ring timer closes."""
    ck = empty()
    c = cork(ck)
    c.rotation_euler = (0, math.pi / 2, 0)
    studio(0, 1.0)
    bokeh(k=0.9, z=0)
    cam = camera(29)
    rm = emit("ring", (1.0, 0.26, 0.015), 1.4)
    pts = [(0.62 * math.sin(2 * math.pi * k / 128), 0.25, 0.62 * math.cos(2 * math.pi * k / 128)) for k in range(129)]
    rg = ghost(wire(pts, rm, 0.024))
    ghost(wire(pts, emit("track", (0.16, 0.10, 0.36), 0.8), 0.010))
    tm = pbr("tick", (0.8, 0.8, 0.9), 0.4)
    for k in range(20):
        a = 2 * math.pi * k / 20
        r1 = 0.75 if k % 5 == 0 else 0.71
        wire([(r * math.sin(a), 0.25, r * math.cos(a)) for r in (0.67, r1)], tm, 0.006)
    rng = random.Random(6)
    sm = soft("trail", 0.01, 0)
    tr = []
    for _ in range(34):
        o = ghost(obj("t", [(-1, 0, -.5), (0, 0, -.06), (0, 0, .06), (-1, 0, .5)], [(0, 1, 2, 3)], sm, False))
        tr.append((o, rng.uniform(-0.15, 0.15), rng.uniform(0.05, 0.25), rng.uniform(0.6, 2.2)))

    def x(s):
        return -2.6 + 2.6 * min(1, s / 0.42) if s < 0.42 else 0.035 * (s - 0.42)

    def up(s, u):
        ck.location = (x(s), 0, 0)
        ck.rotation_euler = (1.2 + (6 * s if s < 0.42 else 2.52 + 0.30 * (s - 0.42)), 0.0, 0.10)
        rg.data.bevel_factor_end = min(1, max(0.0001, s / 0.42))
        fade = 1 if s < 0.42 else max(0, 1 - (s - 0.42) / 1.6)
        for o, z, y, ln in tr:
            o.location, o.scale = (x(s) - 0.2, y, z), (ln, 1, 0.022)
            o.color = (0.9, 0.8, 1.0, 0.45 * fade)
        k = ease((s - 0.42) / 3)
        look(cam, (0.25 - 0.45 * k, -3.3 + 0.4 * k, 0.12), (0, 0, 0.02))
    updates.append(up)


def flute(loc):
    g = pbr("fg", (1, 1, 1), 0.0, Transmission_Weight=1.0, IOR=1.45)
    rig = empty("flute")
    rig.location = loc
    out = [(0.0, 0.0), (0.30, 0.0), (0.31, 0.015), (0.10, 0.045), (0.028, 0.12), (0.024, 0.70), (0.05, 0.80), (0.17, 1.10),
           (0.215, 1.6), (0.19, 2.15)]
    inn = [(0.178, 2.15), (0.203, 1.6), (0.158, 1.12), (0.05, 0.87), (0.0, 0.85)]
    lathe("flute", curve_pts(out) + curve_pts(inn), g, 72, parent=rig).visible_shadow = False
    liq = pbr("wine", (1.0, 0.72, 0.30), 0.0, Transmission_Weight=1.0, IOR=1.33, Emission_Color=(1.0, 0.55, 0.12, 1), Emission_Strength=0.10)
    b = curve_pts([(0.0, 0.855), (0.046, 0.875), (0.154, 1.12), (0.198, 1.6), (0.192, 1.86)])
    lathe("wine", b + [(0.0, 1.86)], liq, 72, parent=rig).visible_shadow = False
    return rig


def s8():
    """Bottle at 45 degrees in the ice bucket. The towel stays still while the bottle turns under it."""
    tilt = empty("tilt")
    spin = empty("spin")
    spin.parent = tilt
    tilt.rotation_euler = (0, math.radians(45), 0)
    tilt.location = (-1.28, 0, 0.78)
    bottle(spin, sealed=True, frost=True)
    ck = empty("ck")
    ck.parent = tilt
    ck.location = (0, 0, TOP)
    cork(ck, True)
    floor()
    bokeh(k=1.0, z=3.2)
    studio(1.9, 1.25)
    steel = pbr("steel", (0.78, 0.76, 0.80), 0.17, 1.0)
    bk = lathe("bucket", curve_pts([(0.0, 0.0), (0.66, 0.0), (0.66, 0.0), (0.72, 0.06), (0.92, 1.42), (0.92, 1.42), (0.965, 1.44), (0.965, 1.48),
                                    (0.905, 1.48), (0.88, 1.42), (0.88, 1.42), (0.70, 0.2), (0.0, 0.2)]), steel, 128)
    bk.location = (-0.72, 0, 0)
    for o in ice(70, 0.80, 1.18, 3, seed=11, size=0.23):
        o.location.x += -0.72
    # draped towel: folds deepen towards the hem; the lower side hangs free
    cloth = bump(pbr("cloth", (0.86, 0.84, 0.86), 0.9, Sheen_Weight=0.4), 95, 0.35, 2.0)
    prof = curve_pts([(0.0, 0.32), (0.10, 0.318), (0.175, 0.28), (0.20, 0.18), (0.205, 0.02), (0.225, -0.16), (0.27, -0.40), (0.33, -0.66)], 14)

    def drape(r, z, a):
        k = ease((0.15 - z) / 0.75)
        w = 0.5 * math.sin(7 * a + 0.6) + 0.35 * math.sin(11 * a + 2.1 + 2 * z) + 0.25 * math.sin(4 * a + 1)
        return r * (1 + 0.34 * k * w) + 0.012 * math.sin(5 * a + 14 * z), z + 0.10 * k * math.sin(3 * a + 1.0)
    tw = lathe("towel", prof, cloth, 260, drape, tilt)
    sd = tw.modifiers.new("s", "SOLIDIFY")
    sd.thickness = 0.014
    f = flute((0.72, -0.75, 0))
    bub = emit("bub", (1.0, 0.80, 0.45), 1.6)

    def bp(v, s):
        q = (v[0] + s * (0.35 + 0.25 * v[3])) % 1
        z = 0.90 + 0.94 * q
        a = 2 * math.pi * v[1]
        r = v[2] * 0.75 * min(0.18, 0.03 + (z - 0.87) * 0.42)
        return (f.location.x + r * math.cos(a), f.location.y + r * math.sin(a), z)
    specks(70, bp, bub, r=0.0085)
    cam = camera(33)

    def up(s, u):
        q = ease(s / 1.0)
        tw.location = (0, 0, TOP + 0.02 + 0.85 * (1 - q))
        tw.scale = (mix(1.5, 1, q),) * 2 + (mix(0.8, 1, q),)
        spin.rotation_euler = (0, 0, -2.6 * ease((s - 1.9) / 3.4))
        look(cam, (0.35 - 0.5 * u, -6.5 + 0.5 * u, 2.25), (0.0, 0, 1.62))
    updates.append(up)


def cover():
    rig, ck = empty(), empty("cork")
    bottle(rig)
    cork(ck)
    studio(3.4, 1.15)
    bokeh(k=1.4, z=3.6)
    ck.location, ck.rotation_euler = (0.10, -0.55, TOP + 0.72), (0.55, 0.30, 0.4)
    ck.scale = (1.25,) * 3
    look(camera(27), (0.45, -3.6, TOP + 0.35), (0, 0, TOP + 0.33), 0.05)
    plume(80, lambda i, v, s: jet(s + 4, v, 1.7, 1.5, 0.34, 0.06, 0.24, al=0.45, col=(0.72, 0.76, 1.0)))
    m = pbr("drop", (1.0, 0.86, 0.6), 0.02, Transmission_Weight=1.0, IOR=1.33)
    specks(60, lambda v, s: ((v[0] - .5) * 1.5 * v[2], -0.7 * v[4], TOP + 0.1 + 1.0 * v[2]), m, r=0.014)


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
