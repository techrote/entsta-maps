# Split Dart: restrained facing-dependent film control

**Keep the prior balanced-rim presentation.** Tested an optional 18 nm maximum artistic facing-based shift to the existing Principled thin-film socket, with 460 W upper and 1,150 W lower foil rims held at the selected values. [Pinned editable parent](https://github.com/techrote/entsta-maps/commit/3fd06682b6bf8133a1d86b2963d2c078e2b48c99), blob `80949e9fc1329fb83ed1ced151a91d605ed984f1`. No geometry, transforms, cameras, exposure or setup changes between controls. The new editable variant is not calibrated film optics or simulated polarization; it changes an artistic node value based on facing.

[Paired review](film-review.jpg), left is existing, right variant, rows upper/under/nadir. Same Blender 4.3.2 CPU Cycles, 510×310 RGBA, 24 samples, seed 17, no denoise. Mean fractional-pixel RGB differences are **0.034/255 upper, 0.033/255 under and 0.00084/255 nadir**. This does not produce a useful visible enhancement. No exact-zero coverage changed across the three pairs; fractional alpha differs in 165/170/5 pixels, at most 6/7/1 levels. This supports unchanged holes, not pixel-identical translucency. [Native transparent nadir variant](film-nadir.png) and [QC](qc.json), no game export. [Editable Blender](dart-facing-film-18nm.blend) reopened with 42 objects, no external libraries or image dependencies. Next try a restrained second tint band tied to specular lighting on creases instead of increasing a global rainbow. Tags: split dart, directional foil, negative material A/B, true-alpha render, native control.

Use pinned setup as `donor.blend`, run [film.py](film.py) in Blender and [compare.py](compare.py) with Pillow/NumPy. 
- `dart-facing-film-18nm.blend`: `1b563998b09c381837756534e38b478365a377f3`
- `film-review.jpg`: `6032269b79605d20db0ee46266ba79d57d5d9688`
- `film-nadir.png`: `6adb11a5661b01bb649c4edd8cece3665e6f4d4d`
- `film.py`: `8fe436d9df14aadbca0539e115d583ed1606a8d1`
- `compare.py`: `b0dd2f0ad3328022b62bbe5751af5e698a45ffec`
- `qc.json`: `d0baf4d3af61b8f91559af5414fc401be41dc735`
