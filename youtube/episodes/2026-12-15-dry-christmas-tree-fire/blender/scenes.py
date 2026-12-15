"""Procedural 3D scenes for the dry-Christmas-tree Short, rendered with Blender (bpy) + Cycles on CPU.

Usage:  python3 scenes.py <shot> <out_dir> [--preview]
  shot: match | bulb | needles | ignite | stopwatch | smoke | charred | bowl | bowl_empty | fir_drops | fir_wide
Frames are written as PNGs and skipped if they already exist, so an interrupted render resumes.
Everything is built from primitives and procedural shaders: no downloaded assets, no credits.
"""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Vector

FPS = 24
RES = (540, 960)  # upscaled to 1080x1920 by the editor

# shot -> seconds (narration length + a little air)
DUR = {"match": 3.0, "bulb": 2.95, "needles": 2.9, "ignite": 3.0, "stopwatch": 2.85, "smoke": 4.2,
       "charred": 2.45, "bowl": 2.4, "fir_drops": 6.1, "bowl_empty": 3.4, "fir_wide": 3.8}


# ---------------------------------------------------------------- helpers
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = int(os.environ.get("SAMPLES", 10))
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.cycles.transmission_bounces = 6
    s.cycles.volume_bounces = 0
    s.cycles.caustics_reflective = False
    s.cycles.caustics_refractive = False
    s.cycles.volume_step_rate = 2.0
    s.render.resolution_x, s.render.resolution_y = RES
    s.render.fps = FPS
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 15
    s.render.use_overwrite = False
    s.render.use_placeholder = True
    try:
        s.view_settings.view_transform = "AgX"
        s.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    w = bpy.data.worlds.new("W")
    s.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.004, 0.003, 0.012, 1)
    bg.inputs[1].default_value = 1.0
    random.seed(7)
    return s


def driver(datapath_owner, prop, expr, index=-1):
    fc = datapath_owner.driver_add(prop, index) if index >= 0 else datapath_owner.driver_add(prop)
    fc.driver.type = "SCRIPTED"
    fc.driver.expression = expr
    return fc


def mat(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=None, emit_str=0.0, transmission=0.0, ior=1.45,
        coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["IOR"].default_value = ior
    p.inputs["Transmission Weight"].default_value = transmission
    p.inputs["Coat Weight"].default_value = coat
    if emit is not None:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = emit_str
    return m


def noise_mat(name, c1, c2, scale=8.0, rough=0.6, bump=0.3, metal=0.0, emit_ramp=None, emit_str=0.0):
    """Principled material whose colour (and bump) come from a noise texture."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 8
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (*c1, 1)
    cr.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], p.inputs["Normal"])
    if emit_ramp:
        er = nt.nodes.new("ShaderNodeValToRGB")
        er.color_ramp.elements[0].position = emit_ramp[0]
        er.color_ramp.elements[0].color = (0, 0, 0, 1)
        er.color_ramp.elements[1].position = emit_ramp[1]
        er.color_ramp.elements[1].color = (1.0, 0.25, 0.03, 1)
        nz2 = nt.nodes.new("ShaderNodeTexNoise")
        nz2.inputs["Scale"].default_value = scale * 2.5
        nt.links.new(tc.outputs["Object"], nz2.inputs["Vector"])
        nt.links.new(nz2.outputs["Fac"], er.inputs["Fac"])
        nt.links.new(er.outputs["Color"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit_str
    return m


def assign(obj, m):
    obj.data.materials.clear()
    obj.data.materials.append(m)
    return obj


def smooth(obj):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def floor(color=(0.02, 0.018, 0.025), rough=0.25, size=40, z=0.0):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    return assign(bpy.context.object, mat("floor", color, rough))


def area(loc, target, energy, size=2.0, color=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc)
    L = bpy.context.object
    L.data.energy = energy
    L.data.size = size
    L.data.color = color
    look_at(L, target)
    return L


def point(loc, energy, color=(1, 0.5, 0.15), radius=0.05):
    bpy.ops.object.light_add(type="POINT", location=loc)
    L = bpy.context.object
    L.data.energy = energy
    L.data.color = color
    L.data.shadow_soft_size = radius
    return L


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def camera(lens=50, fstop=2.8, focus=None):
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    cam.data.lens = lens
    cam.data.sensor_width = 36
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = cam
    if focus is not None:
        cam.data.dof.focus_distance = focus
    return cam


def cam_path(cam, keys, target_keys, frames):
    """keys / target_keys: lists of (t in 0..1, xyz). Camera looks at the interpolated target every frame."""
    def interp(ks, t):
        for (t0, a), (t1, b) in zip(ks, ks[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / (t1 - t0) if t1 > t0 else 0
                u = u * u * (3 - 2 * u)  # ease
                return Vector(a).lerp(Vector(b), u)
        return Vector(ks[-1][1])
    for f in range(1, frames + 1):
        t = (f - 1) / max(frames - 1, 1)
        cam.location = interp(keys, t)
        look_at(cam, interp(target_keys, t))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def bokeh_lights(n=24, center=(0, 6, 1.5), spread=(7, 2, 3), colors=None, strength=25.0, radius=0.06):
    strength *= 0.45
    """Out-of-focus warm fairy lights far behind the subject."""
    colors = colors or [(1, 0.55, 0.18), (1, 0.75, 0.35), (1, 0.35, 0.1), (0.9, 0.8, 0.5)]
    ms = [mat(f"bk{i}", (0, 0, 0), 1, emit=c, emit_str=strength) for i, c in enumerate(colors)]
    for i in range(n):
        loc = (center[0] + random.uniform(-spread[0], spread[0]) / 2,
               center[1] + random.uniform(-spread[1], spread[1]) / 2,
               center[2] + random.uniform(-spread[2], spread[2]) / 2)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=12, ring_count=6)
        assign(bpy.context.object, random.choice(ms))


def build_mesh(name, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------- fire and smoke volumes
def fire_volume(name, loc, size, strength=40.0, grow=None, speed=1.4, scale=3.2, taper=0.85, cut=0.38, gain=3.2):
    """Emission-only volume shaped like flames: noise rising over time inside a tapered cone mask.
    grow: (start_frame, end_frame) to animate the flame height from 0 to full."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    dom = bpy.context.object
    dom.name = name
    dom.scale = size
    m = bpy.data.materials.new(name + "_m")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    out = N("ShaderNodeOutputMaterial")
    tc = N("ShaderNodeTexCoord")
    sep = N("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])  # 0..1 inside the box
    # time-shifted coords for rising noise
    tval = N("ShaderNodeValue")
    driver(tval.outputs[0], "default_value", f"frame/{FPS}*{speed}")
    comb = N("ShaderNodeCombineXYZ")
    nt.links.new(tval.outputs[0], comb.inputs["Z"])
    sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
    nt.links.new(tc.outputs["Object"], sub.inputs[0]); nt.links.new(comb.outputs[0], sub.inputs[1])
    sc = N("ShaderNodeVectorMath"); sc.operation = "MULTIPLY"
    sc.inputs[1].default_value = (1.0, 1.0, 0.55)
    nt.links.new(sub.outputs[0], sc.inputs[0])
    nz = N("ShaderNodeTexNoise")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 6
    nz.inputs["Roughness"].default_value = 0.6
    nz.inputs["Distortion"].default_value = 0.6
    nt.links.new(sc.outputs[0], nz.inputs["Vector"])
    nt.links.new(tval.outputs[0], nz.inputs["W"])
    # cone mask: radius shrinks with height
    def math_node(op, a=None, b=None, va=None, vb=None, clamp=False):
        n = N("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        if a is not None: nt.links.new(a, n.inputs[0])
        elif va is not None: n.inputs[0].default_value = va
        if b is not None: nt.links.new(b, n.inputs[1])
        elif vb is not None: n.inputs[1].default_value = vb
        return n
    dx = math_node("SUBTRACT", sep.outputs["X"], vb=0.5)
    dy = math_node("SUBTRACT", sep.outputs["Y"], vb=0.5)
    dx2 = math_node("MULTIPLY", dx.outputs[0], dx.outputs[0])
    dy2 = math_node("MULTIPLY", dy.outputs[0], dy.outputs[0])
    r = math_node("SQRT", math_node("ADD", dx2.outputs[0], dy2.outputs[0]).outputs[0])
    hgt = N("ShaderNodeValue"); hgt.outputs[0].default_value = 1.0  # flame height 0..1
    if grow:
        hgt.outputs[0].keyframe_insert("default_value", frame=grow[0])
        hgt.outputs[0].default_value = 0.02
        hgt.outputs[0].keyframe_insert("default_value", frame=grow[0])
        hgt.outputs[0].default_value = 1.0
        hgt.outputs[0].keyframe_insert("default_value", frame=grow[1])
    zn = math_node("DIVIDE", sep.outputs["Z"], hgt.outputs[0])
    allowed = math_node("MULTIPLY", math_node("SUBTRACT", va=1.0, b=math_node("MULTIPLY", zn.outputs[0], vb=taper).outputs[0], clamp=True).outputs[0], vb=0.5)
    cone = math_node("SUBTRACT", allowed.outputs[0], r.outputs[0])
    cone = math_node("MULTIPLY", cone.outputs[0], vb=6.0, clamp=True)
    # noise sharpening
    nzs = math_node("SUBTRACT", nz.outputs["Fac"], vb=cut)
    nzs = math_node("MULTIPLY", nzs.outputs[0], vb=gain, clamp=True)
    dens = math_node("MULTIPLY", cone.outputs[0], nzs.outputs[0])
    top = math_node("SUBTRACT", va=1.0, b=zn.outputs[0], clamp=True)
    dens = math_node("MULTIPLY", dens.outputs[0], math_node("POWER", top.outputs[0], vb=0.6).outputs[0])
    ramp = N("ShaderNodeValToRGB")
    el = ramp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (0.0, 0.0, 0.0, 1)
    el[1].position = 1.0; el[1].color = (1.0, 0.85, 0.45, 1)
    e = el.new(0.25); e.color = (0.55, 0.06, 0.005, 1)
    e = el.new(0.6); e.color = (1.0, 0.38, 0.04, 1)
    nt.links.new(dens.outputs[0], ramp.inputs["Fac"])
    vol = N("ShaderNodeVolumePrincipled")
    vol.inputs["Density"].default_value = 0.0
    nt.links.new(ramp.outputs["Color"], vol.inputs["Emission Color"])
    st = math_node("MULTIPLY", dens.outputs[0], vb=strength)
    nt.links.new(st.outputs[0], vol.inputs["Emission Strength"])
    nt.links.new(vol.outputs[0], out.inputs["Volume"])
    dom.data.materials.append(m)
    dom.visible_shadow = False
    return dom, m


def smoke_volume(name, loc, size, density=3.0, speed=0.5, color=(0.04, 0.04, 0.045), dens_anim=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    dom = bpy.context.object
    dom.scale = size
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    out = N("ShaderNodeOutputMaterial")
    tc = N("ShaderNodeTexCoord")
    tval = N("ShaderNodeValue")
    driver(tval.outputs[0], "default_value", f"frame/{FPS}*{speed}")
    comb = N("ShaderNodeCombineXYZ"); nt.links.new(tval.outputs[0], comb.inputs["Z"])
    sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
    nt.links.new(tc.outputs["Object"], sub.inputs[0]); nt.links.new(comb.outputs[0], sub.inputs[1])
    nz = N("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 5
    nt.links.new(sub.outputs[0], nz.inputs["Vector"]); nt.links.new(tval.outputs[0], nz.inputs["W"])
    cr = N("ShaderNodeMapRange")
    cr.inputs["From Min"].default_value = 0.42; cr.inputs["From Max"].default_value = 0.7
    nt.links.new(nz.outputs["Fac"], cr.inputs["Value"])
    # soft box edges
    sep = N("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    edge = 1.0
    prod = None
    for ax in ("X", "Y"):
        a = N("ShaderNodeMath"); a.operation = "PINGPONG"; a.inputs[1].default_value = 0.5
        nt.links.new(sep.outputs[ax], a.inputs[0])
        b = N("ShaderNodeMath"); b.operation = "MULTIPLY"; b.use_clamp = True; b.inputs[1].default_value = 5.0
        nt.links.new(a.outputs[0], b.inputs[0])
        if prod is None:
            prod = b
        else:
            p2 = N("ShaderNodeMath"); p2.operation = "MULTIPLY"
            nt.links.new(prod.outputs[0], p2.inputs[0]); nt.links.new(b.outputs[0], p2.inputs[1]); prod = p2
    dm = N("ShaderNodeMath"); dm.operation = "MULTIPLY"
    nt.links.new(cr.outputs[0], dm.inputs[0]); nt.links.new(prod.outputs[0], dm.inputs[1])
    dv = N("ShaderNodeValue"); dv.outputs[0].default_value = density
    if dens_anim:
        for f, v in dens_anim:
            dv.outputs[0].default_value = v
            dv.outputs[0].keyframe_insert("default_value", frame=f)
    d2 = N("ShaderNodeMath"); d2.operation = "MULTIPLY"
    nt.links.new(dm.outputs[0], d2.inputs[0]); nt.links.new(dv.outputs[0], d2.inputs[1])
    vol = N("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1)
    nt.links.new(d2.outputs[0], vol.inputs["Density"])
    nt.links.new(vol.outputs[0], out.inputs["Volume"])
    dom.data.materials.append(m)
    return dom


# ---------------------------------------------------------------- objects
def fir_tree(height=2.0, radius=0.85, dry=0.0, needles=True, droplets=0, charred=False, loc=(0, 0, 0), seed=3,
             tiers=13, per_tier=12, needle_len=0.085):
    """Procedural fir: trunk + drooping branches covered in needles (one mesh each).
    dry 0..1 shifts the needle colour from lush green to brittle brown."""
    rng = random.Random(seed)
    objs = []
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.06 * height, radius2=0.01, depth=height * 1.05,
                                    location=(loc[0], loc[1], loc[2] + height * 0.52))
    trunk = bpy.context.object
    trunk_m = noise_mat("bark", (0.06, 0.035, 0.02), (0.16, 0.1, 0.06), scale=30, rough=0.9, bump=0.5) if not charred \
        else noise_mat("char", (0.01, 0.01, 0.01), (0.05, 0.045, 0.04), scale=40, rough=0.85, bump=0.8,
                       emit_ramp=(0.72, 0.8), emit_str=1.2)
    assign(trunk, trunk_m)
    objs.append(trunk)
    bverts, bfaces, nverts, nfaces, drops = [], [], [], [], []
    for ti in range(tiers):
        z0 = height * (0.12 + 0.86 * ti / tiers)
        frac = 1 - (z0 / height)
        blen = radius * (frac ** 0.95) * rng.uniform(0.9, 1.1) + 0.05
        n = max(4, int(per_tier * (0.45 + frac)))
        for bi in range(n):
            ang = 2 * math.pi * (bi + rng.uniform(-0.3, 0.3)) / n + ti * 0.6
            droop = rng.uniform(0.25, 0.5)
            pts = []
            segs = 6
            for k in range(segs + 1):
                u = k / segs
                rr = blen * u
                pts.append(Vector((loc[0] + rr * math.cos(ang), loc[1] + rr * math.sin(ang),
                                   loc[2] + z0 + 0.12 * blen * u - droop * blen * u * u)))
            # branch as thin quad strip (two crossed ribbons)
            w = (0.005 if not charred else 0.012) * height
            for (a, b) in zip(pts, pts[1:]):
                d = (b - a).normalized()
                side = d.cross(Vector((0, 0, 1))).normalized() * w
                up = Vector((0, 0, w))
                for off in (side, up):
                    i0 = len(bverts)
                    bverts += [a - off, a + off, b + off * 0.8, b - off * 0.8]
                    bfaces.append((i0, i0 + 1, i0 + 2, i0 + 3))
            if not needles:
                # charred twigs: a few short side sticks
                for k in range(2, segs):
                    base = pts[k]
                    d = (pts[k] - pts[k - 1]).normalized()
                    for sgn in (-1, 1):
                        sd = d.cross(Vector((0, 0, 1))).normalized() * sgn
                        tip = base + sd * blen * 0.18 + d * blen * 0.08 + Vector((0, 0, -0.02))
                        i0 = len(bverts)
                        off = Vector((0, 0, w * 0.6))
                        bverts += [base - off, base + off, tip + off * 0.3, tip - off * 0.3]
                        bfaces.append((i0, i0 + 1, i0 + 2, i0 + 3))
                continue
            # needles along the branch
            count = int(120 * blen / radius) + 20
            for k in range(count):
                u = rng.uniform(0.08, 1.0)
                idx = min(int(u * segs), segs - 1)
                fu = u * segs - idx
                p = pts[idx].lerp(pts[idx + 1], fu)
                d = (pts[idx + 1] - pts[idx]).normalized()
                phi = rng.uniform(0, 2 * math.pi)
                side = d.cross(Vector((0, 0, 1))).normalized()
                upv = side.cross(d).normalized()
                ndir = (side * math.cos(phi) + upv * math.sin(phi) * 0.6 + d * 0.7).normalized()
                L = needle_len * height * rng.uniform(0.7, 1.2) * (0.55 + 0.45 * (1 - u * 0.5))
                tip = p + ndir * L
                nw = Vector(ndir.cross(d)).normalized() * 0.0035 * height
                i0 = len(nverts)
                nverts += [p - nw, p + nw, tip + nw * 0.3, tip - nw * 0.3]
                nfaces.append((i0, i0 + 1, i0 + 2, i0 + 3))
                if droplets and rng.random() < droplets:
                    drops.append(tip + ndir * 0.006 * height)
    br = build_mesh("branches", bverts, bfaces)
    assign(br, trunk_m)
    objs.append(br)
    if needles:
        nd = build_mesh("needles", nverts, nfaces)
        green1, green2 = (0.012, 0.09, 0.025), (0.04, 0.2, 0.05)
        brown1, brown2 = (0.16, 0.08, 0.025), (0.42, 0.24, 0.08)
        c1 = tuple(g * (1 - dry) + b * dry for g, b in zip(green1, brown1))
        c2 = tuple(g * (1 - dry) + b * dry for g, b in zip(green2, brown2))
        nm = noise_mat("needle", c1, c2, scale=6, rough=0.45 + 0.35 * dry, bump=0.1)
        nm.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = 0.0
        assign(nd, nm)
        objs.append(nd)
    if drops:
        wm = mat("waterdrop", (1, 1, 1), 0.02, transmission=1.0, ior=1.33)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.006 * height)
        proto = bpy.context.object
        assign(proto, wm)
        smooth(proto)
        for p in drops:
            o = proto.copy()
            o.location = p
            s = rng.uniform(0.6, 1.4)
            o.scale = (s, s, s * 1.15)
            bpy.context.collection.objects.link(o)
        bpy.data.objects.remove(proto)
    return objs


def tree_stand(loc=(0, 0, 0), water=True, r=0.42, h=0.22):
    """Classic metal tree-stand bowl with a trunk in it."""
    # outer bowl via lathe of a profile
    prof = [(r * 0.55, 0.0), (r * 0.95, 0.02), (r, h * 0.85), (r * 1.06, h), (r * 0.98, h * 1.02), (r * 0.93, h * 0.85),
            (r * 0.88, 0.06), (r * 0.5, 0.05)]
    seg = 64
    verts, faces = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for (pr, pz) in prof:
            verts.append((loc[0] + pr * math.cos(a), loc[1] + pr * math.sin(a), loc[2] + pz))
    P = len(prof)
    for i in range(seg):
        j = (i + 1) % seg
        for k in range(P - 1):
            faces.append((i * P + k, j * P + k, j * P + k + 1, i * P + k + 1))
    bowl = smooth(build_mesh("bowl", verts, faces))
    assign(bowl, mat("bowlpaint", (0.38, 0.02, 0.025), 0.28, coat=0.6))
    bpy.ops.mesh.primitive_cylinder_add(radius=r * 0.5, depth=0.012, location=(loc[0], loc[1], loc[2] + 0.055))
    assign(bpy.context.object, mat("bowlin", (0.35, 0.33, 0.3), 0.35, metal=0.8))
    # screws
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.4
        bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=r * 0.9,
                                            location=(loc[0] + r * 0.98 * math.cos(a), loc[1] + r * 0.98 * math.sin(a),
                                                      loc[2] + h * 0.7),
                                            rotation=(0, math.pi / 2, a))
        assign(bpy.context.object, mat(f"screw{k}", (0.7, 0.68, 0.6), 0.25, metal=1.0))
    # trunk
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r * 0.2, depth=1.4, location=(loc[0], loc[1], loc[2] + 0.75))
    smooth(bpy.context.object)
    assign(bpy.context.object, noise_mat("barkb", (0.06, 0.035, 0.02), (0.18, 0.11, 0.06), scale=25, rough=0.9, bump=0.6))
    water_obj = None
    if water:
        bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r * 0.9, fill_type="NGON",
                                          location=(loc[0], loc[1], loc[2] + h * 0.72))
        water_obj = bpy.context.object
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.subdivide(number_cuts=40)
        bpy.ops.object.mode_set(mode="OBJECT")
        wmat = mat("water", (0.55, 0.78, 0.95), 0.0, transmission=1.0, ior=1.33)
        nt = wmat.node_tree
        p = nt.nodes["Principled BSDF"]
        tc = nt.nodes.new("ShaderNodeTexCoord")
        wave = nt.nodes.new("ShaderNodeTexWave")
        wave.wave_type = "RINGS"
        wave.inputs["Scale"].default_value = 6
        wave.inputs["Distortion"].default_value = 0.5
        driver(wave.inputs["Phase Offset"], "default_value", f"-frame/{FPS}*9")
        nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.08
        nt.links.new(wave.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], p.inputs["Normal"])
        assign(water_obj, wmat)
    return bowl, water_obj


def stage(key=(2.5, -3, 4), key_e=500, rim=(-3, 3, 3), rim_e=350, floor_c=(0.02, 0.018, 0.025)):
    floor(floor_c)
    area(key, (0, 0, 0.5), key_e, size=3, color=(1, 0.92, 0.85))
    area(rim, (0, 0, 0.8), rim_e, size=2, color=(0.55, 0.5, 1.0))


# ---------------------------------------------------------------- shots
def shot_match(F):
    s = bpy.context.scene
    floor((0.015, 0.012, 0.02), 0.3)
    area((1.5, -1.5, 2), (0, 0, 0.1), 40, 2, (0.8, 0.75, 1.0))
    head = Vector((0.0, 0.0, 0.18))
    sdir = Vector((0.0, 0.55, -0.83)).normalized()
    L = 0.42
    bpy.ops.mesh.primitive_cube_add(size=1, location=head + sdir * (L / 2 + 0.015))
    st = bpy.context.object
    st.scale = (0.018, 0.018, L)
    st.rotation_euler = sdir.to_track_quat("Z", "Y").to_euler()
    assign(st, noise_mat("wood", (0.55, 0.38, 0.2), (0.75, 0.56, 0.32), scale=60, rough=0.7, bump=0.2))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=head)
    hd = bpy.context.object
    hd.scale = (1, 1, 1.5)
    hd.rotation_euler = sdir.to_track_quat("Z", "Y").to_euler()
    assign(smooth(hd), noise_mat("matchhead", (0.03, 0.008, 0.004), (0.18, 0.03, 0.01), scale=40, rough=0.6, bump=0.4,
                                 emit_ramp=(0.55, 0.8), emit_str=1.5))
    fire_volume("flame", (0, 0, head.z + 0.1), (0.085, 0.085, 0.24), strength=70, speed=2.2, scale=4.0, taper=1.0)
    L = point((0, 0, head.z + 0.08), 18)
    driver(L.data, "energy", "16*(1+0.2*sin(frame*1.9)+0.12*sin(frame*3.7+1))")
    bokeh_lights(30, center=(0, 4.5, 0.6), spread=(4, 1.5, 2), strength=18, radius=0.04)
    cam = camera(85, 2.0)
    cam.data.dof.focus_object = hd
    cam_path(cam, [(0, (0.25, -1.05, 0.3)), (1, (0.12, -0.62, 0.26))], [(0, (0, 0, 0.24)), (1, (0, 0, 0.25))], F)


def shot_bulb(F):
    floor((0.015, 0.012, 0.02), 0.35)
    area((1.5, -1.5, 2.2), (0, 0, 0.1), 30, 2, (0.8, 0.8, 1.0))
    # cord: bezier curve along floor with a frayed gap near the camera
    def cord(points, name, radius=0.012, m=None):
        cu = bpy.data.curves.new(name, "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = radius
        cu.bevel_resolution = 4
        sp = cu.splines.new("NURBS")
        sp.points.add(len(points) - 1)
        for p, c in zip(sp.points, points):
            p.co = (*c, 1)
        sp.use_endpoint_u = True
        sp.order_u = 3
        ob = bpy.data.objects.new(name, cu)
        bpy.context.collection.objects.link(ob)
        ob.data.materials.append(m)
        return ob
    green = mat("cordg", (0.01, 0.06, 0.02), 0.35)
    copper = mat("copper", (0.95, 0.45, 0.25), 0.25, metal=1.0)
    cord([(-0.6, -0.1, 0.012), (-0.3, -0.05, 0.012), (-0.1, -0.01, 0.014), (-0.03, 0.0, 0.014)], "c1", m=green)
    cord([(0.03, 0.0, 0.014), (0.07, 0.03, 0.014), (0.1, 0.08, 0.025), (0.11, 0.11, 0.045)], "c2", m=green)
    rng = random.Random(4)
    for k in range(9):  # exposed frayed copper strands bridging the gap
        y = rng.uniform(-0.007, 0.007); z = rng.uniform(-0.006, 0.006)
        cord([(-0.035, y, 0.014 + z), (0.0, y * 2.5, 0.014 + z * 3 + 0.004),
              (0.035, y, 0.014 + z)], f"w{k}", radius=0.0012, m=copper)
    # bulb socket + bulb at end of c2
    base = Vector((0.11, 0.12, 0.06))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.014, depth=0.04, location=base)
    assign(bpy.context.object, green)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=base + Vector((0, 0, 0.045)))
    b = bpy.context.object
    b.scale = (1, 1, 1.7)
    bm = mat("bulb", (1, 0.6, 0.3), 0.15, emit=(1, 0.42, 0.1), emit_str=14, transmission=0.4)
    assign(smooth(b), bm)
    point(b.location, 6, (1, 0.45, 0.12), 0.03)
    # sparks at the fray: small emissive spheres flying out, appearing in bursts
    sm = mat("spark", (0, 0, 0), 1, emit=(1, 0.7, 0.3), emit_str=60)
    for k in range(26):
        t0 = rng.randint(1, F - 12)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0025, location=(0, 0, 0.016), segments=8, ring_count=4)
        sp = bpy.context.object
        assign(sp, sm)
        v = Vector((rng.uniform(-0.12, 0.12), rng.uniform(-0.15, 0.05), rng.uniform(0.08, 0.25)))
        for f in range(1, F + 1):
            dt = (f - t0) / FPS
            alive = 0 <= dt <= 0.35
            sp.location = Vector((0, 0, 0.016)) + v * max(dt, 0) + Vector((0, 0, -0.9 * max(dt, 0) ** 2))
            sp.scale = (1, 1, 1) if alive else (0.0001, 0.0001, 0.0001)
            sp.keyframe_insert("location", frame=f)
            sp.keyframe_insert("scale", frame=f)
    flick = point((0, -0.01, 0.03), 0.0, (1, 0.6, 0.25), 0.01)
    driver(flick.data, "energy", "max(0, 3*sin(frame*2.3)*sin(frame*0.7))")
    bokeh_lights(30, center=(0, 4, 0.6), spread=(4, 1.5, 2), strength=15, radius=0.04)
    cam = camera(85, 1.8)
    cam_path(cam, [(0, (-0.06, -0.45, 0.13)), (1, (0.02, -0.42, 0.14))], [(0, (0, 0, 0.02)), (1, (0.07, 0.09, 0.06))], F)
    fd = cam.data.dof
    fd.focus_distance = 0.46; fd.keyframe_insert("focus_distance", frame=1)
    fd.focus_distance = 0.46; fd.keyframe_insert("focus_distance", frame=int(F * 0.3))
    fd.focus_distance = 0.56; fd.keyframe_insert("focus_distance", frame=int(F * 0.8))


def shot_needles(F):
    floor((0.03, 0.022, 0.018), 0.6)
    area((1.2, -1.2, 1.8), (0, 0, 0.1), 45, 1.5, (1, 0.85, 0.7))
    area((-1.5, 1.2, 1.0), (0, 0, 0.1), 25, 1.5, (0.6, 0.5, 1.0))
    # one dry twig lying diagonally with brittle needles, a few dropping off
    rng = random.Random(9)
    tw = [Vector((-0.35, -0.05, 0.03)), Vector((0.0, 0.0, 0.04)), Vector((0.35, 0.06, 0.035))]
    cu = bpy.data.curves.new("twig", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.006
    sp = cu.splines.new("POLY"); sp.points.add(2)
    for p, c in zip(sp.points, tw):
        p.co = (*c, 1)
    ob = bpy.data.objects.new("twig", cu); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(noise_mat("twigm", (0.12, 0.07, 0.03), (0.3, 0.18, 0.08), scale=80, rough=0.8))
    nm = noise_mat("dryneedle", (0.25, 0.12, 0.03), (0.55, 0.33, 0.1), scale=25, rough=0.75, bump=0.2)
    for k in range(140):
        u = rng.uniform(0, 1)
        p = tw[0].lerp(tw[1], u * 2) if u < 0.5 else tw[1].lerp(tw[2], (u - 0.5) * 2)
        ang = rng.uniform(0, 2 * math.pi)
        L = rng.uniform(0.035, 0.055)
        d = Vector((math.cos(ang) * 0.5, math.sin(ang), rng.uniform(0.1, 0.9))).normalized()
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0016, depth=L, location=p + d * L / 2)
        n = bpy.context.object
        n.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        n.scale = (1, 0.6, 1)
        assign(n, nm)
        if k % 9 == 0:  # this needle breaks off and falls
            t0 = rng.randint(1, max(2, F - 20))
            start = n.location.copy(); rot0 = n.rotation_euler.copy()
            for f in range(1, F + 1):
                dt = max(0, (f - t0) / FPS)
                z = max(0.006, start.z - 0.5 * 9.8 * 0.15 * dt * dt)
                n.location = (start.x + 0.02 * dt, start.y - 0.01 * dt, z)
                n.rotation_euler = (rot0.x + dt * 4, rot0.y, rot0.z + dt * 2)
                n.keyframe_insert("location", frame=f); n.keyframe_insert("rotation_euler", frame=f)
    # crumbled needle bits on the floor
    for k in range(40):
        bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=0.0014, depth=rng.uniform(0.008, 0.025),
                                            location=(rng.uniform(-0.3, 0.3), rng.uniform(-0.12, 0.12), 0.002),
                                            rotation=(math.pi / 2, 0, rng.uniform(0, 6.3)))
        assign(bpy.context.object, nm)
    bokeh_lights(20, center=(0, 3.5, 0.5), spread=(4, 1.0, 1.5), strength=12, radius=0.035)
    cam = camera(100, 2.2)
    cam.data.dof.focus_distance = 0.62
    cam_path(cam, [(0, (-0.22, -0.55, 0.22)), (1, (0.12, -0.55, 0.2))], [(0, (-0.08, 0, 0.03)), (1, (0.1, 0.02, 0.03))], F)


def shot_ignite(F):
    stage(key=(2.5, -3, 3.5), key_e=120, rim=(-3, 3, 3), rim_e=120)
    fir_tree(height=2.0, radius=0.8, dry=0.75)
    # flame starts low on one side and climbs fast
    fire_volume("treefire", (0.1, -0.5, 1.05), (1.4, 0.9, 2.5), strength=45, grow=(1, F), speed=1.8, scale=3.4, taper=0.6, cut=0.48, gain=4.5)
    for i, (x, y, z) in enumerate([(0.2, -0.3, 0.5), (-0.2, -0.2, 0.9), (0.1, 0.1, 1.3)]):
        L = point((x, y, z), 0, (1, 0.42, 0.1), 0.2)
        L.data.energy = 0; L.data.keyframe_insert("energy", frame=1)
        L.data.energy = 260; L.data.keyframe_insert("energy", frame=F)
    cam = camera(50, 2.8)
    cam.data.dof.focus_distance = 4.2
    cam_path(cam, [(0, (0.6, -5.2, 1.3)), (1, (0.4, -3.6, 1.25))], [(0, (0, 0, 1.0)), (1, (0, 0, 1.05))], F)
    cam.data.dof.focus_distance = 4.6; cam.data.dof.keyframe_insert("focus_distance", frame=1)
    cam.data.dof.focus_distance = 3.1; cam.data.dof.keyframe_insert("focus_distance", frame=F)


def shot_stopwatch(F):
    floor((0.015, 0.012, 0.02), 0.2)
    area((-1.5, -1.5, 2.0), (0, 0, 0.3), 60, 2, (0.75, 0.75, 1.0))
    fire = area((1.8, -0.6, 0.6), (0, 0, 0.35), 220, 1.2, (1, 0.45, 0.12))
    driver(fire.data, "energy", "220*(1+0.25*sin(frame*1.3)+0.15*sin(frame*3.3+2))")
    chrome = mat("chrome", (0.9, 0.9, 0.92), 0.12, metal=1.0)
    c = Vector((0, 0, 0.36))
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.3, depth=0.09, location=c, rotation=(math.pi / 2, 0, 0))
    body = bpy.context.object
    bev = body.modifiers.new("b", "BEVEL"); bev.width = 0.03; bev.segments = 6
    assign(smooth(body), chrome)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.27, depth=0.01, location=c + Vector((0, -0.046, 0)),
                                        rotation=(math.pi / 2, 0, 0))
    assign(bpy.context.object, mat("face", (0.92, 0.9, 0.86), 0.4))
    # glass
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.27, location=c + Vector((0, -0.04, 0)))
    gl = bpy.context.object; gl.scale = (1, 0.12, 1)
    assign(smooth(gl), mat("glass", (1, 1, 1), 0.02, transmission=1.0, ior=1.5))
    gl.visible_shadow = False
    # crown + loop
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.035, depth=0.07, location=c + Vector((0, 0, 0.33)))
    assign(bpy.context.object, chrome)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.06, minor_radius=0.012, location=c + Vector((0, 0, 0.41)),
                                     rotation=(math.pi / 2, 0, 0))
    assign(bpy.context.object, chrome)
    black = mat("ink", (0.01, 0.01, 0.01), 0.5)
    for k in range(60):
        a = 2 * math.pi * k / 60
        big = k % 5 == 0
        L = 0.04 if big else 0.018
        r = 0.25 - L / 2
        bpy.ops.mesh.primitive_cube_add(size=1, location=c + Vector((r * math.sin(a), -0.052, r * math.cos(a))),
                                        rotation=(0, a, 0))
        t = bpy.context.object; t.scale = (0.006 if big else 0.003, 0.002, L)
        assign(t, black)
    # hand: ticks one second per second, from 0 to about 7 s at the end
    red = mat("hand", (0.75, 0.03, 0.02), 0.35)
    bpy.ops.object.empty_add(location=c + Vector((0, -0.058, 0)))
    piv = bpy.context.object
    bpy.ops.mesh.primitive_cube_add(size=1, location=c + Vector((0, -0.058, 0.1)))
    hand = bpy.context.object; hand.scale = (0.006, 0.003, 0.25)
    assign(hand, red); hand.parent = piv; hand.matrix_parent_inverse = piv.matrix_world.inverted()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.014, depth=0.01, location=c + Vector((0, -0.06, 0)),
                                        rotation=(math.pi / 2, 0, 0))
    assign(bpy.context.object, red)
    secs_start = 4
    for f in range(1, F + 1):
        sec = secs_start + int((f - 1) / FPS * 1.0 + 0.0)
        tick_phase = ((f - 1) % FPS) / FPS
        settle = min(1.0, tick_phase * 8)
        ang = (sec - 1 + settle) * 2 * math.pi / 60
        piv.rotation_euler = (0, ang, 0)
        piv.keyframe_insert("rotation_euler", frame=f)
    bokeh_lights(30, center=(0, 4, 0.8), spread=(5, 1.5, 2), colors=[(1, 0.4, 0.08), (1, 0.6, 0.2)], strength=25)
    cam = camera(70, 2.4)
    cam.data.dof.focus_distance = 1.45
    cam_path(cam, [(0, (-0.6, -1.35, 0.5)), (1, (0.45, -1.4, 0.45))], [(0, c), (1, c)], F)


def shot_smoke(F):
    floor((0.01, 0.01, 0.012), 0.5)
    glow = point((0, 0, 0.6), 1500, (1, 0.4, 0.1), 0.4)
    glow.data.energy = 1500; glow.data.keyframe_insert("energy", frame=1)
    glow.data.energy = 600; glow.data.keyframe_insert("energy", frame=int(F * 0.6))
    glow.data.energy = 0; glow.data.keyframe_insert("energy", frame=F - 6)
    fir_tree(height=2.0, radius=0.8, needles=False, charred=True)
    fire_volume("low", (0, 0, 0.6), (1.3, 1.3, 1.4), strength=40, speed=1.5, scale=3.2, cut=0.48, gain=4.5)
    sm = smoke_volume("smoke", (0, 0, 2.6), (3.6, 3.6, 3.4), density=2.0, speed=0.55,
                      dens_anim=[(1, 1.2), (int(F * 0.7), 6.0), (F, 14.0)])
    area((2, -3, 3), (0, 0, 1.5), 80, 3, (0.7, 0.7, 0.9))
    cam = camera(40, 4.0)
    cam.data.dof.focus_distance = 4.5
    cam_path(cam, [(0, (0.3, -4.4, 1.2)), (1, (0.3, -4.1, 1.6))], [(0, (0, 0, 1.2)), (1, (0, 0, 3.2))], F)


def shot_charred(F):
    floor((0.012, 0.011, 0.012), 0.7)
    fir_tree(height=2.0, radius=0.8, needles=False, charred=True)
    ash = noise_mat("ash", (0.02, 0.02, 0.02), (0.14, 0.135, 0.13), scale=20, rough=0.95, bump=0.9,
                    emit_ramp=(0.74, 0.8), emit_str=3.0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(0, 0, -0.03))
    pile = bpy.context.object; pile.scale = (1, 1, 0.1)
    d = pile.modifiers.new("d", "DISPLACE"); tex = bpy.data.textures.new("c", "CLOUDS"); tex.noise_scale = 0.25
    d.texture = tex; d.strength = 0.08
    assign(smooth(pile), ash)
    for p in [(0.2, -0.2, 0.08), (-0.3, 0.1, 0.06)]:
        L = point(p, 40, (1, 0.35, 0.08), 0.15)
        driver(L.data, "energy", "40*(1+0.3*sin(frame*0.9))")
    smoke_volume("wisp", (0, 0, 2.3), (1.8, 1.8, 2.6), density=0.6, speed=0.4)
    area((2.5, -3, 3.5), (0, 0, 0.8), 90, 3, (0.8, 0.8, 0.95))
    area((-3, 3, 2.5), (0, 0, 1.0), 120, 2, (0.6, 0.55, 1.0))
    cam = camera(45, 3.2)
    cam.data.dof.focus_distance = 3.6
    cam_path(cam, [(0, (0.4, -2.6, 1.1)), (1, (0.6, -4.6, 1.3))], [(0, (0, 0, 0.7)), (1, (0, 0, 0.95))], F)
    cam.data.dof.focus_distance = 2.7; cam.data.dof.keyframe_insert("focus_distance", frame=1)
    cam.data.dof.focus_distance = 4.7; cam.data.dof.keyframe_insert("focus_distance", frame=F)


def shot_bowl(F, empty=False):
    floor((0.03, 0.025, 0.03), 0.35)
    area((1.8, -2.0, 2.4), (0, 0, 0.15), 140 if not empty else 90, 2, (1, 0.95, 0.9))
    area((-2.0, 1.5, 1.5), (0, 0, 0.2), 90, 2, (0.55, 0.5, 1.0))
    bowl, water = tree_stand(water=not empty)
    if not empty:
        # a single droplet falls into the water
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(0.18, -0.12, 1.0))
        dr = bpy.context.object
        assign(smooth(dr), mat("drop", (1, 1, 1), 0.02, transmission=1.0, ior=1.33))
        zt = 0.22 * 0.72
        for f in range(1, F + 1):
            t = (f - 1) / FPS
            z = 0.9 - 0.5 * 9.8 * 0.35 * t * t
            dr.location = (0.18, -0.12, max(z, zt - 0.05))
            dr.scale = (1, 1, 1.3) if z > zt else (0.0001,) * 3
            dr.keyframe_insert("location", frame=f); dr.keyframe_insert("scale", frame=f)
    else:
        rng = random.Random(2)
        nm = noise_mat("dryn2", (0.25, 0.12, 0.03), (0.5, 0.3, 0.1), scale=25, rough=0.8)
        for k in range(30):
            a = rng.uniform(0, 6.28); r = rng.uniform(0.15, 0.33)
            bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=0.002, depth=rng.uniform(0.02, 0.04),
                                                location=(r * math.cos(a), r * math.sin(a), 0.066),
                                                rotation=(math.pi / 2, 0, rng.uniform(0, 6.3)))
            assign(bpy.context.object, nm)
    bokeh_lights(30, center=(0, 4, 1.0), spread=(5, 1.5, 2.5), strength=20, radius=0.05)
    cam = camera(60, 2.6)
    if empty:
        cam_path(cam, [(0, (0.15, -0.9, 0.85)), (1, (0.25, -1.45, 1.05))], [(0, (0, 0, 0.1)), (1, (0, 0, 0.2))], F)
        cam.data.dof.focus_distance = 1.1; cam.data.dof.keyframe_insert("focus_distance", frame=1)
        cam.data.dof.focus_distance = 1.7; cam.data.dof.keyframe_insert("focus_distance", frame=F)
    else:
        cam_path(cam, [(0, (0.2, -1.5, 0.95)), (1, (0.15, -1.0, 0.75))], [(0, (0, 0, 0.15)), (1, (0.05, -0.03, 0.15))], F)
        cam.data.dof.focus_distance = 1.7; cam.data.dof.keyframe_insert("focus_distance", frame=1)
        cam.data.dof.focus_distance = 1.15; cam.data.dof.keyframe_insert("focus_distance", frame=F)


def shot_fir(F, wide=False):
    stage(key=(2.5, -3, 3.5), key_e=420, rim=(-3, 2.5, 3), rim_e=380, floor_c=(0.03, 0.025, 0.03))
    fir_tree(height=2.0, radius=0.82, dry=0.0, droplets=0.05 if not wide else 0.03)
    tree_stand(r=0.3, h=0.16)
    warm = point((1.5, -1.5, 1.2), 200, (1, 0.6, 0.3), 0.5)
    bokeh_lights(40, center=(0, 4.5, 1.4), spread=(7, 2, 3), strength=25, radius=0.06)
    if wide:
        cam = camera(40, 3.5)
        cam.data.dof.focus_distance = 4.4
        cam_path(cam, [(0, (-0.5, -4.4, 1.2)), (1, (0.5, -4.2, 1.15))], [(0, (0, 0, 1.0)), (1, (0, 0, 1.0))], F)
    else:
        cam = camera(85, 2.0)
        cam_path(cam, [(0, (0.6, -2.2, 1.25)), (1, (0.35, -1.25, 1.1))], [(0, (0.15, -0.3, 1.0)), (1, (0.15, -0.38, 0.98))], F)
        cam.data.dof.focus_distance = 2.0; cam.data.dof.keyframe_insert("focus_distance", frame=1)
        cam.data.dof.focus_distance = 1.0; cam.data.dof.keyframe_insert("focus_distance", frame=F)


SHOTS = {"match": shot_match, "bulb": shot_bulb, "needles": shot_needles, "ignite": shot_ignite,
         "stopwatch": shot_stopwatch, "smoke": shot_smoke, "charred": shot_charred, "bowl": shot_bowl,
         "bowl_empty": lambda F: shot_bowl(F, empty=True), "fir_drops": shot_fir,
         "fir_wide": lambda F: shot_fir(F, wide=True)}


def main():
    shot, out = sys.argv[1], sys.argv[2]
    preview = "--preview" in sys.argv
    s = reset()
    F = int(round(DUR[shot] * FPS))
    SHOTS[shot](F)
    s.frame_start, s.frame_end = 1, F
    os.makedirs(out, exist_ok=True)
    if preview:
        for f in [int(x) for x in os.environ.get("PF", str(F // 2)).split(",")]:
            s.frame_set(f)
            s.render.filepath = os.path.join(out, f"preview_{f:04d}.png")
            bpy.ops.render.render(write_still=True)
        return
    s.render.filepath = os.path.join(out, "")
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
