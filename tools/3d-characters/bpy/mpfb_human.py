# blender -b --python mpfb_human.py -- --out raw.glb [--macro gender=0.3,age=0.4] [--rig game_engine]
#   [--mhm char.mhm] [--clothes a.mhclo,b.mhclo] [--hair h.mhclo] [--skin s.mhmat] [--dump-api]
# Parametric human via MPFB 2 (MakeHuman for Blender). Needs MPFB enabled + its system asset pack installed.
import bpy, sys, argparse, importlib, addon_utils

p = argparse.ArgumentParser()
p.add_argument("--out", required=True)
p.add_argument("--macro", default="")
p.add_argument("--rig", default="game_engine")
p.add_argument("--mhm", default="")
p.add_argument("--clothes", default="")
p.add_argument("--hair", default="")
p.add_argument("--skin", default="")
p.add_argument("--dump-api", action="store_true")
a = p.parse_args(sys.argv[sys.argv.index("--") + 1:])

mod = next((m.__name__ for m in addon_utils.modules() if m.__name__.split(".")[-1] == "mpfb"), None)
if not mod:
    sys.exit("MPFB not installed: install the extension zip, then enable it")
addon_utils.enable(mod, default_set=True, persistent=True)
svc = lambda name, cls: getattr(importlib.import_module(f"{mod}.services.{name}"), cls)
HumanService = svc("humanservice", "HumanService")
TargetService = svc("targetservice", "TargetService")

if a.dump_api:
    for cls in (HumanService, TargetService):
        print(cls.__name__, [n for n in dir(cls) if not n.startswith("_")])
    sys.exit(0)

bpy.ops.wm.read_homefile(use_empty=True)
HumanObjectProperties = importlib.import_module(f"{mod}.entities.objectproperties").HumanObjectProperties
if a.mhm:
    # deserialize_from_mhm(filename, settings_dict); rig is added below, so none here
    st = HumanService.get_default_deserialization_settings()
    st.update(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True, feet_on_ground=True,
              scale=0.1, subdiv_levels=0, override_rig="NONE", clothes_deep_search=False,
              bodypart_deep_search=False)
    body = HumanService.deserialize_from_mhm(a.mhm, st)
else:
    body = HumanService.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True,
                                     feet_on_ground=True, scale=0.1)
    # reapply_macro_details() reads the human's own properties and ignores any dict passed in
    for kv in filter(None, a.macro.split(",")):
        k, v = kv.split("=")
        HumanObjectProperties.set_value(k.strip(), float(v), entity_reference=body)
    TargetService.reapply_macro_details(body)

if a.skin:
    HumanService.set_character_skin(a.skin, body, skin_type="GAMEENGINE")
for clo in [c for c in a.clothes.split(",") + [a.hair] if c]:
    HumanService.add_mhclo_asset(clo, body, asset_type="Clothes", subdiv_levels=0, material_type="MAKESKIN")
if a.rig:
    rig = HumanService.add_builtin_rig(body, a.rig, import_weights=True)
    rig = rig if getattr(rig, "type", "") == "ARMATURE" else next(
        (o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    if rig:
        # The rig rest is built before feet_on_ground and can sit ~0.8 m off the mesh:
        # shift the bones by the mean (bone centre - vertex-group centroid) over key bones.
        from mathutils import Vector
        def centroid(g):
            gi = body.vertex_groups[g].index
            pts = [v.co for v in body.data.vertices for e in v.groups if e.group == gi and e.weight > 0.6]
            return sum(pts, Vector()) / len(pts) if pts else None
        offs = []
        for g in ("hand_l", "hand_r", "foot_l", "foot_r", "head", "calf_l", "calf_r"):
            b, c = rig.data.bones.get(g), body.vertex_groups.get(g) and centroid(g)
            if b and c is not None:
                offs.append(c - (b.head_local + b.tail_local) / 2)
        if offs:
            off = sum(offs, Vector()) / len(offs)
            print("RIG_ALIGN", tuple(round(c, 3) for c in off))
            bpy.context.view_layer.objects.active = rig
            bpy.ops.object.mode_set(mode="EDIT")
            for eb in rig.data.edit_bones:
                eb.head += off
                eb.tail += off
            bpy.ops.object.mode_set(mode="OBJECT")

bpy.ops.export_scene.gltf(filepath=a.out, export_format="GLB", export_apply=True, export_skins=True,
                          export_image_format="JPEG", export_jpeg_quality=85, export_yup=True)
print(f"MPFB out={a.out} rig={a.rig}")
