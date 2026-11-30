---
name: blender-skills
description: Router to the 95-skill Blender pack (arjun988/blender-skills) kept outside the skill list. Use for any 3D model, prop, character, creature, vehicle, environment, material, UV, retopo, rig, lighting or export work, and whenever a model looks lowpoly or cheap.
---

# blender-skills

Pack: `~/.claude/blender-skills/<skill>/SKILL.md` (+ `references/`). Not auto-listed on purpose (95 descriptions ≈ 5K tokens a session). Read only the files a task needs.
Missing pack → `git clone --depth 1 https://github.com/arjun988/blender-skills` to a temp dir, copy `.claude/skills/*` there.

## How
1. Read `blender-director/SKILL.md` → write its production brief (asset, target, tris/texture budget, style, phases).
2. Read 1 discipline + 1 style skill from the table, then only the phase skills you reach.
3. Execute headless, never Blender MCP or UI steps: turn every step the pack writes as an MCP/UI action into a bpy script and run `"$B" -b --python <script> -- <args>` (`B` = `C:\Users\<me>\Apps\blender-4.5\blender.exe`). Characters: follow `3d-characters` for paths, budgets and MPFB.
4. End with `qa-review` + the target budget check; render one Eevee preview to compare.

## Pick
| Need | Skill |
|-|-|
| blockout, modifiers | blender-modeler, procedural-modeling, geometry-nodes |
| discipline | character-artist, creature-artist, hard-surface, prop-artist, vehicle-artist, environment-artist, vegetation-artist, hair-groom |
| detail → game mesh | sculpting → retopology → uv-workflow |
| surface | materials, texture-workflow, lookdev |
| light, render | lighting, rendering, camera-cinematography, compositing |
| motion | rigging, animation, cloth-sim, physics-sim, vfx-fx |
| game ready | asset-optimization, lod-pipeline, collision-proxy, export-pipeline (+ godot/unity/unreal-export) |
| style | realistic-style, stylized-style, hand-painted-style, anime-style, cartoon-style, lowpoly-style… (`ls` the pack for the rest: genre-*, *-worlds, *-mood) |

## Quality bar (not cheap-looking)
- Silhouette first: no box-primitive shapes left; bevel/support loops on every hard edge, weighted normals, smooth shading.
- Hero asset: high-poly sculpt/subdiv → bake normal (+AO) onto the game mesh; never ship flat-shaded, unbaked lowpoly unless the style is lowpoly.
- PBR set (base, normal, ORM) with real roughness variation, edge wear and color breakup; no single flat color per part.
- UVs: no stretch, consistent texel density, padding ≥ 4 px.
- Spend tris where the silhouette shows (face, hands, rims), not on flat areas.
