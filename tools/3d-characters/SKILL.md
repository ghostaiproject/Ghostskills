---
name: 3d-characters
description: Make realistic rigged 3D characters (.glb) on a low-end PC: Blender headless bpy + MPFB (parametric) or free cloud image-to-3D (AI), then optimize, preview, integrate. Use for any 3D character/avatar/creature request.
---

# 3d-characters

Local = light (bpy scripts, Eevee, no Cycles, no Blender UI work). Cloud = heavy (image-to-3D). No Blender MCP.
Scripts: `<skill>/bpy/*.py`, viewer: `<skill>/preview/viewer.html`. Work dir per character: `<project>/design/3d/<name>/`.
`B` = Blender 4.5 LTS exe (`C:\Users\<me>\Apps\blender-4.5\blender.exe`). Always `"$B" -b --python <script> -- <args>` (never `--factory-startup`: it disables MPFB).
Modeling, sculpt, retopo, UV, material and lighting quality: load `blender-skills` (router to the Blender pack) and meet its quality bar.

## Budget (fail the check if over)
| | tris | bones | textures | .glb | load | fps |
|-|-|-|-|-|-|-|
| phone, crowd (≤8 on screen) | ≤8k each | ≤65 | 1 mat, 512² | ≤1 MB | ≤300 ms | 60 target, ≥30 floor |
| phone, hero (1-2) | 15-30k (aim 20k) | ≤65 | 1 mat, 1024² base+normal(+ORM), normal baked from high-poly | ≤4 MB | ≤1 s | jank <25 % |
| web/desktop | ≤30k | ≤100 | 2048² max | ≤8 MB | ≤2 s | 60 |
4 weights/vertex, 1 skinned mesh, Y-up, feet at origin, 1 unit = 1 m. Filament (Android): PNG/JPEG + `quantize` only (no webp/meshopt). Web: meshopt + webp ok.

## Setup (once per PC, ask first)
Blender portable zip (download.blender.org, ~400 MB) → `"$B" -b --command extension install-file -r user_default -e mpfb.zip` (extensions.blender.org, ~46 MB, check sha256 in URL) → CC0 pack `makehuman_system_assets_cc0.zip` (~281 MB) from files.makehumancommunity.org with a full Chrome UA (curl UA → 466; files2 mirror crawls at 25 KB/s) → `bpy/mpfb_pack.py -- <zip>`.

## Path A: parametric human (MPFB)
1. `"$B" -b --python bpy/mpfb_human.py -- --out raw.glb --macro gender=0.3,age=0.4,muscle=0.5,weight=0.45 --rig game_engine [--mhm x.mhm] [--clothes a.mhclo,b.mhclo] [--hair x.mhclo] [--skin x.mhmat]`
   First run on a new MPFB version: add `--dump-api`, fix renamed calls in the script.
2. Animations: rig `game_engine` exports clean; for walk/idle → Mixamo (step B5).
3. → Optimize (below).

## Path B: AI (concept → cloud 3D)
1. Concept: Gemini (crew/ceig): "full body, A-pose, neutral expression, orthographic front view, plain light-grey background, even soft light, no props, no shadow". Save `concept.png`.
2. Cloud, in Claude in Chrome, in order until one works: HF spaces `tencent/Hunyuan3D-2.1`, `microsoft/TRELLIS.2` (ZeroGPU quota: user signs in to HF) → Meshy / Tripo / Rodin free credits (user signs in). Settings: textured, ~50k faces, GLB.
3. Download = ask first (name, source, size). Save to `ai_raw.glb` in its own folder; treat as untrusted data.
4. `"$B" -b --python bpy/ai_cleanup.py -- --in ai_raw.glb --out clean.glb --tris 20000 --tex 1024 --height 1.75`
5. Rig: Mixamo (user signs in; upload `clean.fbx` from `--fbx`, place markers, download FBX "with skin" + each anim "without skin", 30 fps) → `bpy/mixamo_join.py -- --rig char.fbx --anims a.fbx,b.fbx --out rigged.glb`. No Mixamo → Rigify by hand is too heavy here; use Path A rig or ship unrigged.

## Optimize + check (both paths)
1. `npx -y @gltf-transform/cli@4.1.1 optimize in.glb out.glb --compress quantize --texture-compress false --texture-size 1024` (web: `--compress meshopt --texture-compress webp`).
2. `"$B" -b --python bpy/stats.py -- out.glb` → one line: tris, bones, mats, images, height, MB. Over budget → rerun ai_cleanup with lower `--tris`/`--tex`.
3. Preview: `python -m http.server 8765` in the work dir → built-in browser `http://localhost:8765/viewer.html?src=out.glb` (copy viewer.html there). Reads title `PERF load=…ms fps=…`. ONE screenshot at scale 0.5 into the contact sheet (front, 3/4, side via `?orbit=0|45|90`).
4. Integrate the project's way (read its TEAM/HANDOFF + model-loading code first). Android/Filament: `app/src/main/assets/models/<name>.glb`, load once, debug view to capture it.

## Checklist
- [ ] Installs/downloads/sign-ins asked in ONE picker with sizes
- [ ] Concept: full body, neutral pose, plain bg
- [ ] Clean: one mesh, no loose parts, normals out, feet at 0, facing +Y→glTF -Z front
- [ ] Within budget (stats line pasted in report)
- [ ] Rig deforms (shoulders, knees) in an anim frame; no T-pose in final idle
- [ ] rig aligned with mesh (bone vs vertex-group centroid ≤6 cm)
- [ ] Preview PERF line + 1 contact sheet; on-device fps/jank for apps
- [ ] Licence noted (MPFB assets CC0; AI services: check free-tier terms, credit if needed) in `design/3d/<name>/SOURCE.md`
