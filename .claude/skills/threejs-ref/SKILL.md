---
name: threejs-ref
description: Current three.js r186 / React Three Fiber 9.8 reference (13 topics) for 3D web, shaders, games and the qr-anamorph and web-effects templates.
disable-model-invocation: true
argument-hint: "[topic: fundamentals | geometry | materials | lighting | textures | animation | loaders | shaders | postprocessing | interaction | performance | react-three-fiber | asset-pipeline]"
---

# three.js reference (r186, verified)

Vendored from CloudAI-X/threejs-skills (MIT, see `LICENSE`, `SOURCE_COMMIT`) as **reference files, not
auto-loading skills**: 13 skills would cost ~650 always-on tokens; this costs 0. Read only the topic you
need: `topics/<topic>.md`. Use `grep -n` to jump to a section in the bigger ones.

| Topic file | Covers |
|---|---|
| fundamentals | scene, cameras, renderer, loop (`Timer`), hierarchy, transforms |
| geometry | BufferGeometry, merging, **instancing**, BatchedMesh, points, lines |
| materials | PBR, blending, stencil, node materials |
| lighting | physical units, shadows, HDR env, light probes |
| textures | color spaces, UVs, render targets, memory |
| animation | AnimationMixer, skeletal, morph, blending |
| loaders | glTF + Draco/meshopt/KTX2, HDR (`HDRLoader`), disposal |
| shaders | ShaderMaterial/RawShaderMaterial, chunks, **TSL** |
| postprocessing | EffectComposer, WebGPU `RenderPipeline` |
| interaction | raycasting, controls, gizmos, drag/box select |
| performance | frame cost, draw calls, GPU memory, compile stalls |
| react-three-fiber | R3F 9.8 + drei 10.7, WebGL or WebGPU |
| asset-pipeline | gltf-transform: Draco, meshopt, KTX2, WebP |

## Breaking changes since our templates' pin (three 0.169 → r186)
`RGBELoader` → `HDRLoader` · `Clock` → `Timer` · `PostProcessing` → `RenderPipeline` · WebGL 1 removed ·
the three.js docs steer custom shaders toward `WebGPURenderer` + TSL. Our templates (qr-anamorph,
web-effects examples) are pinned to 0.169 on purpose and work. Bump the pin only in a new project,
check these renames, and re-run the qr-anamorph verifier after any bump.
Security scan (2026-11-30): SAFE apart from two false alarms on ordinary code lines.
