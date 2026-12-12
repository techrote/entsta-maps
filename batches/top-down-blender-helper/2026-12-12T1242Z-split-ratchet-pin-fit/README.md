# Split Ratchet · two-eyelet pin-fit probe

[Exact editable donor](https://github.com/techrote/entsta-maps/blob/ef4e6c0fb4dcd2bf00ec1bec27019ff61791b6d3/batches/top-down-blender/2026-12-12T1012Z-split-ratchet/split-ratchet.blend), blob `5af00ef67be0c5665628cb17e90951a1fbf51774`. No asset changes. Both bore axes are world +Z through their named origins. Sampled axial rays for a 1 m stroke (±0.5 m around each origin), centreline then 72 equally spaced points on each ring, against all visible evaluated scene geometry in Blender 4.3.2.

| Bore | Largest tested clear ring | First sampled obstruction |
|---|---:|---|
| Socket 0 | 75 mm radius | 85 mm: two ray hits at the fork rail toes, not the actual ring |
| Socket 1 | 90 mm radius | 100 mm: 72 ray hits at eyelet and rail |

Use a **120 mm diameter review pin** with this provisional prop scale, not the nominal 184 mm bore diameter inferred from the ring alone. The 60 mm radius ring and smaller tested radii had zero hits at either mount. If wider hardware matters, shorten or scallop only the offending Socket 0 rail toes first and rerun the probe; don't move either anchor just to fit. This is sampled visual geometry, not manufacturing clearance, an exhaustive swept solid, or runtime collision.

[Probe script](test_bore.py) · [Measured rays](bore-receipt.json). Reproduce next to the pinned .blend with `blender -b split-ratchet.blend -P test_bore.py`.
