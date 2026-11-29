# blender -b --python ai_cleanup.py -- --in raw.glb --out clean.glb --tris 20000 --tex 1024 --height 1.75 [--fbx]
# Cleans a cloud image-to-3D mesh: join, weld, decimate, shrink textures, stand on origin, export.
import bpy, sys, argparse, os

p = argparse.ArgumentParser()
p.add_argument("--in", dest="src", required=True)
p.add_argument("--out", required=True)
p.add_argument("--tris", type=int, default=20000)
p.add_argument("--tex", type=int, default=1024)
p.add_argument("--height", type=float, default=0)  # 0 = keep scale
p.add_argument("--fbx", action="store_true")  # also write <out>.fbx for Mixamo
a = p.parse_args(sys.argv[sys.argv.index("--") + 1:])

bpy.ops.wm.read_homefile(use_empty=True)
bpy.ops.import_scene.gltf(filepath=a.src)
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
for o in bpy.context.scene.objects:
    o.select_set(o in meshes)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1:
    bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.remove_doubles(threshold=0.0005)
bpy.ops.mesh.delete_loose()
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")

tris = sum(len(f.vertices) - 2 for f in body.data.polygons)
if tris > a.tris:
    dec = body.modifiers.new("dec", "DECIMATE")
    dec.ratio = a.tris / tris
    dec.use_collapse_triangulate = True
    bpy.ops.object.modifier_apply(modifier=dec.name)

zs = [v.co.z for v in body.data.vertices]
if a.height:
    s = a.height / (max(zs) - min(zs))
    body.scale = (s, s, s)
    bpy.ops.object.transform_apply(scale=True)
    zs = [v.co.z for v in body.data.vertices]
xs = [v.co.x for v in body.data.vertices]; ys = [v.co.y for v in body.data.vertices]
body.location = (-(max(xs) + min(xs)) / 2, -(max(ys) + min(ys)) / 2, -min(zs))
bpy.ops.object.transform_apply(location=True)
bpy.ops.object.shade_smooth()

for img in bpy.data.images:
    w, h = img.size
    if max(w, h) > a.tex:
        k = a.tex / max(w, h)
        img.scale(int(w * k), int(h * k))
        img.pack()

bpy.ops.export_scene.gltf(filepath=a.out, export_format="GLB", export_image_format="JPEG",
                          export_jpeg_quality=85, export_yup=True)
if a.fbx:
    bpy.ops.export_scene.fbx(filepath=os.path.splitext(a.out)[0] + ".fbx", path_mode="COPY", embed_textures=True)
print(f"CLEAN tris_before={tris} target={a.tris} out={a.out}")
