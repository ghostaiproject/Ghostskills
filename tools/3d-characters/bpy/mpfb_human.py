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
if a.mhm:
    body = HumanService.deserialize_from_mhm(a.mhm, mask_helpers=True, detailed_helpers=False,
                                             extra_vertex_groups=True, feet_on_ground=True, scale=0.1)
else:
    body = HumanService.create_human(mask_helpers=True, detailed_helpers=False, extra_vertex_groups=True,
                                     feet_on_ground=True, scale=0.1)
    if a.macro:
        macro = TargetService.get_macro_info_dict_from_basemesh(body)
        for kv in a.macro.split(","):
            k, v = kv.split("=")
            macro[k.strip()] = float(v)
        TargetService.reapply_macro_details(body, macro)

if a.skin:
    HumanService.set_character_skin(a.skin, body, skin_type="GAMEENGINE")
for clo in [c for c in a.clothes.split(",") + [a.hair] if c]:
    HumanService.add_mhclo_asset(clo, body, asset_type="Clothes", subdiv_levels=0, material_type="MAKESKIN")
if a.rig:
    HumanService.add_builtin_rig(body, a.rig, import_weights=True)

bpy.ops.export_scene.gltf(filepath=a.out, export_format="GLB", export_apply=True, export_skins=True,
                          export_image_format="JPEG", export_jpeg_quality=85, export_yup=True)
print(f"MPFB out={a.out} rig={a.rig}")
