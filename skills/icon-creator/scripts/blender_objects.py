"""Runs inside Blender (background): models an everyday object, sets the icon's emblem on it in
relief and renders it, seen from the front and a little from above, on a transparent background.

Usage (emblem_3d.py builds the job list and starts Blender):
    blender -b --factory-startup --python blender_objects.py -- <jobs.json>

Each job: {"object": "ticket" | "denim", "shape": svg, "details": svg or null, "out": png,
           "size": px, "colors": {"main", "deep", "light", "pale"} as #RRGGBB}
ticket: an admission ticket of card, a notch in each short side, a printed frame, a row of
perforations and the bars of its stub, the emblem printed in the deep tone. denim: a jeans back
pocket of twill, a hem, two rows of orange stitches, copper rivets, the emblem embroidered in
cream. The object lies in the square [-1, 1] x [-1, 1], its face towards +Z; the camera frames it
at 95 % of the picture, as wide as every style's tile. Materials are generated (no image texture).
"""
import json
import math
import sys

import bmesh
import bpy
import mathutils

FILL = 0.95        # share of the picture the object spans (engine.TILE_SHARE)
PITCH = 16         # degrees the camera leans from the vertical, towards the front


# ── basics ──────────────────────────────────────────────────────────────────

def rgb(hexcolor):
    h = hexcolor.lstrip("#")
    srgb = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb] + [1.0]


def clear():
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.materials,
                 bpy.data.lights, bpy.data.cameras, bpy.data.worlds):
        for item in list(coll):
            coll.remove(item)


def link(name, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def activate(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def smooth(obj, angle=0.7):
    activate(obj)
    try:
        bpy.ops.object.shade_smooth_by_angle(angle=angle)
    except Exception:
        bpy.ops.object.shade_smooth()


def bevel(obj, width, segments=4, limit=50):
    mod = obj.modifiers.new("bevel", "BEVEL")
    mod.width, mod.segments, mod.limit_method, mod.angle_limit = width, segments, "ANGLE", math.radians(limit)
    activate(obj)
    bpy.ops.object.modifier_apply(modifier="bevel")


def loft(name, rings, top=True, bottom=True):
    """A mesh through rings of as many points each, from the bottom one up (counter-clockwise)."""
    bm = bmesh.new()
    verts = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(verts, verts[1:]):
        k = len(a)
        for j in range(k):
            bm.faces.new((a[j], a[(j + 1) % k], b[(j + 1) % k], b[j]))
    if bottom:
        bm.faces.new(list(reversed(verts[0])))
    if top:
        bm.faces.new(verts[-1])
    return link(name, bm)


def prism(name, pts, height, z0=0.0):
    return loft(name, [[(x, y, z0) for x, y in pts], [(x, y, z0 + height) for x, y in pts]])


def arc(cx, cy, r, a0, a1, steps):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / steps)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / steps))) for k in range(steps + 1)]


# ── materials ───────────────────────────────────────────────────────────────

def material(name, color, rough=0.4, metallic=0.0, coat=0.0, coat_rough=0.08, sss=0.0, sheen=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    inputs = mat.node_tree.nodes["Principled BSDF"].inputs

    def put(key, value):
        if key in inputs:
            inputs[key].default_value = value
    put("Base Color", rgb(color)), put("Roughness", rough), put("Metallic", metallic)
    put("Coat Weight", coat), put("Coat Roughness", coat_rough), put("Sheen Weight", sheen)
    if sss:
        put("Subsurface Weight", sss), put("Subsurface Radius", (0.25, 0.12, 0.08)), put("Subsurface Scale", 0.25)
    return mat


def nodes_of(mat):
    tree = mat.node_tree
    return tree, tree.nodes["Principled BSDF"]


def bump(mat, scale, strength, detail=3.0, kind="noise", stretch=None, distance=0.02):
    """Relief from a generated texture: noise, or the bands of a wave (stretch = object-space scale)."""
    tree, bsdf = nodes_of(mat)
    coord = tree.nodes.new("ShaderNodeTexCoord")
    mapping = tree.nodes.new("ShaderNodeMapping")
    if stretch:
        mapping.inputs["Scale"].default_value = stretch
    tree.links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    if kind == "wave":
        tex = tree.nodes.new("ShaderNodeTexWave")
        tex.inputs["Scale"].default_value = scale
        tex.inputs["Distortion"].default_value = 0.6
        tex.inputs["Detail"].default_value = detail
        height = tex.outputs["Fac"]
    else:
        tex = tree.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = scale
        tex.inputs["Detail"].default_value = detail
        height = tex.outputs["Fac"]
    tree.links.new(mapping.outputs["Vector"], tex.inputs["Vector"])
    node = tree.nodes.new("ShaderNodeBump")
    node.inputs["Strength"].default_value = strength
    node.inputs["Distance"].default_value = distance
    tree.links.new(height, node.inputs["Height"])
    tree.links.new(node.outputs["Normal"], bsdf.inputs["Normal"])
    return tex, mapping


def mottle(mat, color_a, color_b, scale, detail=2.0, kind="noise", stretch=None, contrast=(0.35, 0.65)):
    """The base color varying between two tones along a generated texture."""
    tree, bsdf = nodes_of(mat)
    coord = tree.nodes.new("ShaderNodeTexCoord")
    mapping = tree.nodes.new("ShaderNodeMapping")
    if stretch:
        mapping.inputs["Scale"].default_value = stretch
    tree.links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    tex = tree.nodes.new("ShaderNodeTexWave" if kind == "wave" else "ShaderNodeTexNoise")
    tex.inputs["Scale"].default_value = scale
    tex.inputs["Detail"].default_value = detail
    if kind == "wave":
        tex.inputs["Distortion"].default_value = 0.4
    tree.links.new(mapping.outputs["Vector"], tex.inputs["Vector"])
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = contrast[0], rgb(color_a)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = contrast[1], rgb(color_b)
    tree.links.new(tex.outputs["Fac"], ramp.inputs["Fac"])
    tree.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    return tex


# ── the emblem ──────────────────────────────────────────────────────────────

def import_svg(path):
    before = set(bpy.data.objects)
    bpy.ops.import_curve.svg(filepath=path)
    return [o for o in bpy.data.objects if o not in before and o.type == "CURVE"]


def to_mesh(objs, extrude, bevel_depth):
    for o in objs:
        o.data.dimensions, o.data.fill_mode = "2D", "BOTH"
        o.data.extrude, o.data.bevel_depth = extrude, bevel_depth
        o.data.bevel_resolution, o.data.resolution_u = 4, 24
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target="MESH")
    if len(objs) > 1:
        bpy.ops.object.join()
    obj = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    smooth(obj, 0.6)
    obj.data.materials.clear()
    return obj


def emblem(job, size, z, thick, edge, mat, details_mat, cx=0.0, cy=0.0):
    """The emblem lying on the plane z, its longer side `size`, `thick` high with a rounded edge;
    its details as thin inlays in details_mat on top of it."""
    shape = import_svg(job["shape"])
    details = import_svg(job["details"]) if job.get("details") else []
    if not shape:
        raise ValueError("no shape")
    pts = [o.matrix_world @ mathutils.Vector(c) for o in shape for c in o.bound_box]
    lo = mathutils.Vector((min(p.x for p in pts), min(p.y for p in pts), 0))
    hi = mathutils.Vector((max(p.x for p in pts), max(p.y for p in pts), 0))
    center, scale = (lo + hi) / 2, size / max(hi.x - lo.x, hi.y - lo.y)
    for o in shape + details:
        o.location = (o.location - center) * scale
        o.scale = o.scale * scale
    k = shape[0].scale.x
    edge = min(edge, thick / 2 * 0.9)
    body = to_mesh(shape, (thick / 2 - edge) / k, edge / k)
    body.location = (cx, cy, z + thick / 2)
    body.data.materials.append(mat)
    parts = [body]
    if details:
        t = max(0.004, thick * 0.25)
        inlay = to_mesh(details, t / 2 / k, 0.0)
        inlay.location = (cx, cy, z + thick + t / 2 - 0.001)
        inlay.data.materials.append(details_mat)
        parts.append(inlay)
    return parts


# ── the objects ─────────────────────────────────────────────────────────────


def ticket_outline():
    w, h, r, notch, q, px = 1.0, 0.66, 0.10, 0.15, 0.045, 0.48
    pts = []
    pts += arc(-w + r, -h + r, r, 180, 270, 4)
    pts += arc(px, -h, q, 180, 0, 6)                 # perforation notch, bottom
    pts += arc(w - r, -h + r, r, 270, 360, 4)
    pts += arc(w, 0, notch, 270, 90, 12)             # right notch
    pts += arc(w - r, h - r, r, 0, 90, 4)
    pts += arc(px, h, q, 0, -180, 6)                 # perforation notch, top
    pts += arc(-w + r, h - r, r, 90, 180, 4)
    pts += arc(-w, 0, notch, 90, -90, 12)            # left notch
    return pts, px, h, notch


def boxes(name, items, mat):
    """Flat boxes: (cx, cy, z, sx, sy, sz, angle around z)."""
    bm = bmesh.new()
    for cx, cy, z, sx, sy, sz, a in items:
        m = (mathutils.Matrix.Translation((cx, cy, z + sz / 2)) @ mathutils.Matrix.Rotation(a, 4, "Z")
             @ mathutils.Matrix.Diagonal((sx, sy, sz, 1)))
        bmesh.ops.create_cube(bm, size=1.0, matrix=m)
    obj = link(name, bm)
    obj.data.materials.append(mat)
    return obj


def ticket(job, col):
    pts, px, h, notch = ticket_outline()
    body = prism("ticket", pts, 0.045)
    bevel(body, 0.008, 2, 60)
    smooth(body, 0.8)
    card = material("card", col["light"], rough=0.75)
    bump(card, 260, 0.35, 4.0, stretch=(1, 3, 1), distance=0.004)
    body.data.materials.append(card)
    ink = material("ink", col["deep"], rough=0.55)
    z, t, lw = 0.045, 0.004, 0.016
    x0, x1, y0 = -1 + notch + 0.07, px - 0.09, h - 0.10
    items = [((x0 + x1) / 2, y0, z, x1 - x0, lw, t, 0), ((x0 + x1) / 2, -y0, z, x1 - x0, lw, t, 0),
             (x0, 0, z, lw, 2 * y0, t, 0), (x1, 0, z, lw, 2 * y0, t, 0)]
    yy = -h + 0.10
    while yy < h - 0.08:                              # the row of perforations
        items.append((px, yy, z, 0.022, 0.05, t, 0))
        yy += 0.10
    bx = px + 0.13
    for bw in (0.028, 0.014, 0.04, 0.014, 0.028, 0.014):
        items.append((bx + bw / 2, 0, z, bw, 0.62, t, 0))
        bx += bw + 0.022
    boxes("print", items, ink)
    emblem(job, 0.74, z, 0.012, 0.004, ink, material("ink2", col["light"], rough=0.75), (x0 + x1) / 2, 0)


def denim_outline():
    unit = [(0.07, 0.03), (0.93, 0.03), (0.96, 0.06), (0.94, 0.66), (0.935, 0.70), (0.90, 0.725), (0.54, 0.965),
            (0.50, 0.985), (0.46, 0.965), (0.10, 0.725), (0.065, 0.70), (0.06, 0.66), (0.04, 0.06)]
    return [(2 * u - 1, 1 - 2 * v) for u, v in reversed(unit)]    # y up, counter-clockwise


def stitches(name, outline, k, z, mat, length=0.075, gap=0.045, center=(0.0, 0.0)):
    pts = [(center[0] + (x - center[0]) * k, center[1] + (y - center[1]) * k) for x, y in outline]
    items, carry = [], 0.0
    for a, b in zip(pts, pts[1:] + pts[:1]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        pos = carry
        while pos + length <= seg:
            m = pos + length / 2
            items.append((a[0] + (b[0] - a[0]) * m / seg, a[1] + (b[1] - a[1]) * m / seg, z, length, 0.02, 0.014, ang))
            pos += length + gap
        carry = max(0.0, pos - seg)
    return boxes(name, items, mat)


def denim(job, col):
    outline = denim_outline()
    body = prism("pocket", outline, 0.07)
    bevel(body, 0.03, 4, 60)
    smooth(body, 0.9)
    cloth = material("denim", col["main"], rough=0.92, sheen=0.4)
    mottle(cloth, col["deep"], col["pale"], 70, 1.0, kind="wave", stretch=(1, 1, 1), contrast=(0.25, 0.75))
    bump(cloth, 70, 0.8, 1.0, kind="wave", distance=0.008)
    for node in cloth.node_tree.nodes:      # the twill runs across the diagonal
        if node.bl_idname == "ShaderNodeMapping":
            node.inputs["Rotation"].default_value = (0, 0, math.radians(45))
    body.data.materials.append(cloth)
    hem = prism("hem", [(-0.90, 0.70), (0.90, 0.70), (0.915, 0.93), (-0.915, 0.93)], 0.016, 0.07)
    bevel(hem, 0.007, 2, 60)
    hem.data.materials.append(cloth)
    thread = material("thread", "#E9A23B", rough=0.6, sheen=0.3)
    for k in (0.90, 0.845):
        stitches(f"row{k}", outline, k, 0.07, thread, center=(0.0, 0.02))
    boxes("hemrow", [(-0.80 + 0.12 * j, 0.80, 0.086, 0.075, 0.02, 0.014, 0) for j in range(14)], thread)
    copper = material("rivet", "#C98545", rough=0.3, metallic=1.0)
    for x in (-0.80, 0.80):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, 0.86, 0.086), segments=24, ring_count=12)
        rivet = bpy.context.view_layer.objects.active
        rivet.scale.z = 0.5
        bpy.ops.object.shade_smooth()
        rivet.data.materials.append(copper)
    cream = material("embroidery", "#F4E9D2", rough=0.55, sheen=0.5)
    bump(cream, 220, 0.5, 0.0, kind="wave", distance=0.006)
    emblem(job, 0.92, 0.07, 0.045, 0.018, cream, cloth, 0, 0.06)


OBJECTS = {"ticket": ticket, "denim": denim}


# ── stage and render ────────────────────────────────────────────────────────

def stage(scene):
    world = bpy.data.worlds.new("world")
    scene.world = world
    world.use_nodes = True
    tree = world.node_tree
    bg = tree.nodes["Background"]
    coord = tree.nodes.new("ShaderNodeTexCoord")
    sep = tree.nodes.new("ShaderNodeSeparateXYZ")
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.30, (0.30, 0.32, 0.36, 1)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.75, (0.95, 0.97, 1.0, 1)
    scale = tree.nodes.new("ShaderNodeMapRange")
    scale.inputs["From Min"].default_value, scale.inputs["From Max"].default_value = -1.0, 1.0
    tree.links.new(coord.outputs["Generated"], sep.inputs["Vector"])
    tree.links.new(sep.outputs["Y"], scale.inputs["Value"])
    tree.links.new(scale.outputs["Result"], ramp.inputs["Fac"])
    tree.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 0.6
    pitch = math.radians(PITCH)
    eye = 12 * mathutils.Vector((0, -math.sin(pitch), math.cos(pitch)))
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type, cam.location = "ORTHO", eye
    cam.rotation_euler = (-eye).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(cam)
    scene.camera = cam
    for name, loc, energy, size in (("key", (-3.2, 3.6, 5.5), 400, 3.5), ("fill", (3.5, -3.0, 4.0), 110, 4.0),
                                    ("glint", (-1.0, 5.0, 2.2), 120, 1.6)):
        light = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
        light.data.energy, light.data.size, light.location = energy, size, loc
        light.rotation_euler = (-mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(light)
    return cam


def frame(cam):
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    pts = [inv @ (o.matrix_world @ v.co) for o in bpy.data.objects if o.type == "MESH" for v in o.data.vertices]
    x0, x1 = min(p.x for p in pts), max(p.x for p in pts)
    y0, y1 = min(p.y for p in pts), max(p.y for p in pts)
    side = max(x1 - x0, y1 - y0) / FILL
    cam.data.ortho_scale = side
    cam.data.shift_x, cam.data.shift_y = (x0 + x1) / 2 / side, (y0 + y1) / 2 / side


def render(job):
    clear()
    scene = bpy.context.scene
    OBJECTS[job["object"]](job, job["colors"])
    cam = stage(scene)
    frame(cam)
    scene.render.film_transparent = True
    scene.render.resolution_x = scene.render.resolution_y = job.get("size", 512)
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.view_settings.view_transform = "Standard"
    scene.render.filepath = job["out"]
    bpy.ops.render.render(write_still=True)


def main():
    jobs = json.load(open(sys.argv[sys.argv.index("--") + 1], encoding="utf-8"))
    try:
        bpy.ops.preferences.addon_enable(module="io_curve_svg")
    except Exception:
        pass
    scene = bpy.context.scene
    for engine in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            continue
    try:
        scene.eevee.taa_render_samples = 48
        scene.eevee.use_raytracing = True
    except Exception:
        pass
    for job in jobs:
        try:
            render(job)
            print("DONE", job["out"], flush=True)
        except Exception as e:      # one failing object must not stop the batch
            import traceback
            print("FAILED", job["out"], repr(e), traceback.format_exc()[-600:].replace("\n", " | "), flush=True)


main()
