# blender -b --python mixamo_join.py -- --rig char.fbx --anims idle.fbx,walk.fbx --out rigged.glb
# Mixamo skinned FBX + "without skin" anim FBXs -> one .glb with named actions (one NLA track each).
import bpy, sys, argparse, os

p = argparse.ArgumentParser()
p.add_argument("--rig", required=True)
p.add_argument("--anims", default="")
p.add_argument("--out", required=True)
a = p.parse_args(sys.argv[sys.argv.index("--") + 1:])

bpy.ops.wm.read_homefile(use_empty=True)
bpy.ops.import_scene.fbx(filepath=a.rig, automatic_bone_orientation=True)
arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
arm.animation_data_create()

for path in [x for x in a.anims.split(",") if x]:
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, automatic_bone_orientation=True)
    new = [o for o in bpy.data.objects if o not in before]
    src = next(o for o in new if o.type == "ARMATURE")
    act = src.animation_data.action
    act.name = os.path.splitext(os.path.basename(path))[0]
    track = arm.animation_data.nla_tracks.new()
    track.name = act.name
    track.strips.new(act.name, 1, act)
    act.use_fake_user = True
    for o in new:
        bpy.data.objects.remove(o, do_unlink=True)

bpy.ops.export_scene.gltf(filepath=a.out, export_format="GLB", export_skins=True, export_animations=True,
                          export_animation_mode="NLA_TRACKS", export_image_format="JPEG", export_yup=True)
print(f"MIXAMO out={a.out} anims={len(arm.animation_data.nla_tracks)}")
