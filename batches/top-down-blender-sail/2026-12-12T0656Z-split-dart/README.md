# Split Dart · adjustable translucent foil

[Editable 3D rig](split-dart.blend) · [angle & material proof](aspect-proof.jpg) · [nadir RGBA](plan-film.png) · [low-angle RGBA](rake-film.png) · [drawn in RGBA](reefed-film.png). Geometry is original, following the principle of actual open tears in [Wreckfold](https://github.com/techrote/entsta-maps/commit/3d78f01778af8c26c6e39154b2cef96164e08c32), and deliberately distinct from the [Ginkgo fan](https://github.com/techrote/entsta-maps/commit/77754b043b2bbc7d9ff55bfc888ccd8939eaaf4c). No donor art bytes or geometry copied.

Twin narrow-root membranes, four sleeved spars with fixed slide axes and indexed foil stays. Frame 1 open, frame 54 drawn in, frame 108 open. Separate keyed membrane meshes, no simulated cloth. Reopen in Blender 4.3.2 measured foil-to-stay connection below 1 µm at exact keys and worst 8.82 mm across six intermediate sampled frames. This is a rig for studying deployment, not a validated flight mechanism. Next replace stay interpolation by continuously evaluated endpoints and add staggered deployment.

The left/right matched images compare neutral translucent metal vs real Cycles thin-film plus a stylized broken facing tint, using fixed camera per pair, lights, exposure, material clearance factor, geometry and seed. Film raises max-channel RGB delta median/95th by 10/14 levels in plan and 6/12 at low angle (0–255, alpha≥128 in both); alpha p95 changes by 4 and 3 levels respectively. Outline and exact-clear populations are the same per pair. True zero-alpha openings survive on both lit aspects and when drawn in. The result shifts cool silver/teal to restrained violet rather than painting a permanent rainbow. This is an artistic material, not calibrated reflectance, physical transmission measurement, Godot import or approved game asset. CPU Cycles, 32 spp, transparent film, 880×536, no denoising. [Setup](dart.py), [reopen](verify.py), [appearance numbers](appearance.json).

- split-dart.blend: `10b6e8d1fc51b951473d77629716add9222c489e`
- plan-film.png: `c0f69ad5b9c2d7b0c75dfb5d673d375fe5b844f7`
- rake-film.png: `02fe4d4ed6c95e8f3b74aa7bd720c4be8cbefe3a`
- reefed-film.png: `e62e011e6f2bf80aca56f8a526bf6a6617e2ef20`
- aspect-proof.jpg: `1af9a3a65e66febac1e16c91b7abc3bb095c90c3`
