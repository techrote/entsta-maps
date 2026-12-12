# Crosswind Anchorage · foil tint sample-count control

**Hold this tint for registered reuse.** It is visually very subtle, and more samples shrink but do not eliminate the same-seed alpha drift. [Two-column preview](preview.jpg): control and tint left/right, 20 and 96 spp top/bottom. Whole anchorage and native thin foil edge inspected; no camera, geometry, light-link or opacity-node change.

| Same-seed 18% tint vs. control | 20 spp | 96 spp |
|---|---:|---:|
| Changed alpha cells | 10,720 | 11,879 |
| Mean absolute partial-foil alpha delta (codes / 255) | 1.117 | 0.702 |
| Max alpha delta | 14 | 3 |
| Alpha-128 crossings | 4 | 4 |
| Zero-alpha support changes | 0 | 0 |
| Mean partial-foil RGB change | 0.820 | 0.737 |

The seed-only comparison at 96 spp moves 557 exact-zero edge cells and changes partial-foil alpha by 0.958 codes on average, whereas the same-seed tint changes no zero-alpha cells. That confirms why seed must be held fixed and does not establish asymptotic alpha equivalence. Extra samples clearly reduce amplitude, not pixel count. The broadside camera alone does not prove moving silhouette, optical correctness or portability.

Reproduce with the pinned [warm-return scene and foil witness](https://github.com/techrote/entsta-maps/commit/692929ae3b382532c549cb4fdcf6a6f605b14e43): scene blob `4a09712a96352c578ed06ad71c2514134eec9e9d` as `scene.blend`, foil blob `8fd6e47ea10914da772cb9ce6213c3596a7b5012` as `foil.png`. Retained the [exact previous tint setup](https://github.com/techrote/entsta-maps/tree/main/batches/blender-scene-support/2026-12-12T1736Z-crosswind-incidence-trial) only as context; its script blob is `8f560fe14aac32709c304b354834282095b965be`. Run `blender -b scene.blend --threads 4 --python-exit-code 9 --python sample_compare.py`, then `python check_alpha.py`. Six 520×315 straight RGBA renders, fixed samples and seeds 25/26, no denoiser. [Full metrics](qc.json). Next, if richer static color is worth a pass, export the original alpha separately and test the same-scene tint as color-only without promising animated optics.

Blobs: `sample_compare.py` `297af4143c5020bd9023f8b9e9fe2f9a7dea900a`; `check_alpha.py` `7754f43203b7332876e705b41385016dc38fe8cc`; `qc.json` `6b0e1fd34143c62e502672dcdff0ee3209b7832d`; `preview.jpg` `322380f3042728ac41884f939c831db6e998a7d8`.
