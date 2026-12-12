# Split Dart · crease-localized tint control

**Retain the balanced-rim donor as the default.** [Pinned editable donor](https://github.com/techrote/entsta-maps/commit/3fd06682b6bf8133a1d86b2963d2c078e2b48c99), Blender blob `80949e9fc1329fb83ed1ced151a91d605ed984f1`. Following the [18 nm control](https://github.com/techrote/entsta-maps/commit/b04dedfe5f62f94878a9bcd2638c6a07c4b768b8), modulate existing foil colour with one noisy grazing gate; keep light positions/power, foil meshes, transforms, film thickness and transmission sockets fixed. This is an artistic view-angle approximation.

[Editable material](dart-crease-tint.blend) · [Nadir RGBA](film-nadir.png), 510×310 · [usual/under/nadir comparisons](review.jpg), left base and right candidate. Blender 4.3.2, Cycles CPU, 24 spp seed 17, no denoising. Reopen confirms 42 objects and no external files. Across all three views exact-clear coverage did not change. Average fractional RGB differences 0.295/255 upper, 0.298 underside and 0.027 nadir; useful as a sensitivity check, visually insufficient as a new material. Fractional alpha changed in 5,123 / 5,427 / 596 samples (max 7 / 12 / 6), so the actual render is not alpha-identical. Pale/dark matte holes and edges read; sheen remains muted. Next try a different input with greater physical leverage, such as a distinct specular-only component, not larger multipliers on base hue. No game export or calibrated optics. [Generator](crease.py), [comparison](compare.py), [QC](qc.json).

- dart-crease-tint.blend `d1686bdcc7c203707d6e019fe0a6428f5105d1e8`
- film-nadir.png `71d44fc0d8186932e50e6d726c6a1f0eadc2a8ba`
- review.jpg `e129f18a8d5d35984ad04089afd7d645f62710a1`
