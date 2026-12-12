# Tension boom · Blender to Godot mating-point witness

05:42 UTC · Narrow attachment-prep pass, no source model changes. [Pinned tension boom package](https://github.com/techrote/entsta-maps/tree/23137998832df863b0f8345890f4955b78464ba4/batches/top-down-blender/2026-12-12T0512Z-wreckfold-tension-boom), Blender blob `936dec14056c00908f8c975f7d99596f66059946`, GLB blob `7d476a35d87e46cb063a8d3660c2fc43406ed5c7`. Same local origin as parent; units are relative model metres, not production scale.

| Socket | Blender (Z-up) | glTF and Godot (Y-up) |
|---|---|---|
| MATE • distal (1634,146) | (2.34, 1.24, 0.22) | (2.34, 0.22, -1.24) |
| MATE • outboard (1503,375) | (1.03, -1.05, 0.02) | (1.03, 0.02, 1.05) |
| MATE • root (1181,399) | (-2.19, -1.29, 0.00) | (-2.19, 0.00, 1.29) |

The GLB retained all three named top-level nodes exactly under `(x,y,z) → (x,z,−y)`. Independently loaded the same GLB in a tiny **Godot 4.7.2 Compatibility** project and all socket global positions agreed at reported precision. Triangle side lengths 5.1933 / 3.2290 / 2.6458 model m; handedness matches, with normal about (0,−0.9962,−0.0872) in Godot. The wrong mirror is rejected, max 2.58 m wrong. Coordinates, not material appearance or motion, are qualified. No tactile, physics, renderer parity or visual test claim.

[Anchor contract](anchors.json) · [extract/check from Blender and GLB](anchors.py) · [Godot witness](verify.gd). Blender: `blender -b tension-boom.blend -t 2 --python-exit-code 4 -P anchors.py -- tension-boom.glb`. In a scratch Godot project save original GLB as `boom.glb`, import with `godot4 --headless -e --import --path .` and run `godot4 --headless --path . --script verify.gd`.

**Next modeling action:** put a separate docking parent at root, use root→distal as longitudinal basis, then outboard side for handedness. Do not infer a mount fit merely from the shared hole silhouette. Retest node transforms when the asset is nested or rescaled in a complete scene; this was the unscaled isolated asset.
