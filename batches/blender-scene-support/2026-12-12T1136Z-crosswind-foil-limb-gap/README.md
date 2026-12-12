# Crosswind Terminus · foil-only limb clearance

Read-only support for the [10:06 exact two-camera scene](https://github.com/techrote/entsta-maps/commit/485e75543f9c76678a43009c6abed32af23809b6), Blender blob `f19e52e74d8bd1e00045ec703ddf72c74c0707d8`. The previous [all-foreground overlap test](https://github.com/techrote/entsta-maps/commit/9feceb85abdc52070288aa747533180f7234c27b) measured structure plus foil. This test renders only the two foil meshes against transparency, in the two exact cameras, keeping lights, materials, meshes and transforms fixed. 728×442 RGBA, native origin (0,0); 16-sample Cycles previews, not final colour plates. Comparing alpha support above 16/255 against the exact distant limb masks:

| Camera | Foil and limb overlap | Nearest supports | Foil partial-alpha pixels |
|---|---:|---:|---:|
| Broadside | 0 | 72.0 px | 35,257 |
| Port Watch | 0 | 192.59 px | 24,036 |

The old broadside overlap was structure, **not** foil. Neither view presently demonstrates luminous limb transmission through the sail. Keep the shared distant-world pose for these shots if the goal is a quiet silhouette. If the artist wants a translucency witness, use an explicitly separate presentation shot with a bright diffuse backing crossing one intact membrane and one torn opening. Don't first intensify the material or move the limb in the two accepted cameras. Explicitly artistic lighting, no physical transmittance calibration or runtime claims.

- [Broadside foil](hero-foil.png) · blob `6af8042e7a2d48204ac57148835d60d376ad7566`
- [Port Watch foil](watch-foil.png) · blob `a6f6ff6554ee1a1b2f3d0bc5c13d6d00ee8ec4d8`
- Limb source blobs: `f874c0411cee19b3c3d1a6a002ddc0b0b9a7240c` and `24850abd81ed8171e47c377e2a24b594afdd8157`.
- [Script](foil_only.py), [projection settings](render-meta.json) and [measured masks](counts.json).
