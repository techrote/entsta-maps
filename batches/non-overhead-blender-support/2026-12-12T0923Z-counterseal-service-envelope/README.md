# Counterseal · axial service envelope

Independent sample of [Last Counterseal editable service model](https://github.com/techrote/entsta-maps/commit/a16117d0d8b925717094aeb2cdc65b356b703ded), Blender blob `c3d8724c1b59eb361a7f70a94cdad3ad6eb451d7`. Evaluated actual Blender mesh surfaces for every integer frame 1–108: cartridge and locknut versus each other and 69 fixed mesh objects. Moving pair never intersected. A deliberately offset second annulus triggered 228 triangle-pair hits.

| Fixed contact | Frames with surface crossings | Max pair hits |
|---|---|---:|
| Fixed journal vs cartridge | 1–34, 96–108 | 192 |
| Tapered pedestal blank vs cartridge | 1–36, 95–108 | 72 |
| Continuous axle vs locknut | 1–5, 107–108 | 80 |

The service hold at frames 52–84 has no tested surface crossings. **Do not treat the whole authored animation as free travel.** Early/late pedestal crossings are outside the two nominal cylindrical mating pairs and should be isolated first; journal/axle engagement geometry needs separate classification, not hidden by moving the fixed datum. [Run](clearance.py) with `blender -b counterseal-service.blend --python-exit-code 5 --python clearance.py`; [per-frame output](clearance.json). This is sampled triangle overlap, not continuous collision, rigid-body simulation or mechanical certification; no source model edited.
