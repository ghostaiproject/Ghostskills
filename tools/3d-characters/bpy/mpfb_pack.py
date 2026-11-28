# blender -b --python mpfb_pack.py -- makehuman_system_assets_cc0.zip   -> unzip the CC0 pack into MPFB user data
import bpy, sys, importlib, addon_utils, zipfile, os
mod = "bl_ext.user_default.mpfb"; addon_utils.enable(mod, default_set=True, persistent=True)
LS = importlib.import_module(mod + ".services.locationservice").LocationService
dst = LS.get_user_data(); src = sys.argv[sys.argv.index("--") + 1]
print("PACK user_data", dst)
with zipfile.ZipFile(src) as z: z.extractall(dst)
for d in ("skins", "clothes", "hair", "eyes", "eyebrows"):
    p = os.path.join(dst, d); print("PACK", d, len(os.listdir(p)) if os.path.isdir(p) else "MISSING")
