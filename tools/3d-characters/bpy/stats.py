# blender -b --python stats.py -- model.glb   -> one-line budget report
import bpy, sys, os

path = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_homefile(use_empty=True)
bpy.ops.import_scene.gltf(filepath=path)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in meshes)
bones = sum(len(o.data.bones) for o in bpy.context.scene.objects if o.type == "ARMATURE")
mats = {m.name for o in meshes for m in o.data.materials if m}
images = sorted({f"{i.size[0]}x{i.size[1]}" for i in bpy.data.images if i.size[0]})
zs = [(o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices]
height = (max(zs) - min(zs)) if zs else 0
anims = len(bpy.data.actions)
mb = os.path.getsize(path) / 1e6
print(f"STATS tris={tris} meshes={len(meshes)} bones={bones} mats={len(mats)} "
      f"images={','.join(images) or '-'} anims={anims} height={height:.2f}m size={mb:.2f}MB")
