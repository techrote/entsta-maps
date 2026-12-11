# The Chalk Exchange · Removable windbreak

09:40 UTC · ES-014 · fabric repair, foreground applique, wire occlusion, fixed-camera layer toggle.

[![Original, windbreak toggled on, and two alpha mattes](comparison.jpg)](comparison.jpg)

The market keeps its original floor, feet and props. The new cloth hangs along the top frame, leaving a readable strip of bare mesh below. The original frame and scene are the unchanged backing; the separately generated cloth can be switched off simply by omitting the layer. Some ties read as resting against the edge rather than visibly wrapping fully behind it, and the cloth has no separate cast-shadow pass.

## Source and outputs

- [Original plate](https://github.com/techrote/entsta-maps/blob/2e5cfa1672c259c5c8d04b1c1540304e17fe5e24/batches/ongoing-concepts/2026-12-11T0900Z-chalk-exchange/es-014-the-chalk-exchange.png): `24ac401a4050b4d0eb8b5b55785371e40fb9e261`, RGB 1672 × 941.
- [Earlier wire-screen study](https://github.com/techrote/entsta-maps/tree/b43b019fbc422d97fe5f612fcae10593436d214d/experiments/layer-separation/2026-12-11T0920Z-chalk-exchange-wire-screen) is context only, not composited here.
- [windbreak.rgba.png](windbreak.rgba.png): `505c1172d91b710a9281717fa4ab26e23704fbf5`
- [comparison.jpg](comparison.jpg): `0f739eb5833436cec8f42dfa4237f828883580a8`
- [measurements.json](measurements.json): `4721df6c694274dab575e2b0e0bf61525ee8bc04`
- [register.py](register.py): `edcd974574d94e27f70965d28f0649108901f4ce`
- [windbreak-donor.png](windbreak-donor.png): `3275bc26bafe9265561953c11f6922f849dace07`

The native RGBA donor (1671 × 941) covers too much of the mesh. It is retained unaltered. [Registration](register.py) removes 127 alpha-one traces outside a padded donor crop and maps the actual texture and alpha into a 1672 × 941 frame, compressing its height while retaining the top slope. No original plate pixels are overwritten. Composite locally with ordinary straight-alpha source-over, unchanged original first, registered PNG second.

[Measurements](measurements.json): 46,860 nonzero-alpha pixels, 44,882 at ≥128, and 42,892 at ≥250. On/off differs at 46,470 pixels and nowhere with zero overlay alpha. Lower mesh test band, both feet, and the bowls are pixel-identical. The comparison shows dark and pale mattes. This qualifies a fixed-view **visual toggle only**; the baked screen/floor relationship does not qualify as stand-alone parallax or dynamic actor occlusion. Next, align the independent wire cutout and a bounded reconstructed backing to the same frame, then test a moving marker behind both as separate planes.

## Exact ImageGen prompt

```
Using the attached 1672×941 Chalk Exchange plate for absolute alignment, author ONLY a removable cloth windbreak insert as a true transparent full-frame RGBA game asset. On the wire screen in the lower foreground, hang a single taut weathered dusty sage-grey fabric strip with one desaturated vermilion repair patch and four tiny copper ties; camera-facing image-space trapezoid, upper edge roughly (479,598) to (850,566), lower edge roughly (850,669) to (481,701). Keep the lower third or more of the mesh unoccluded and all outer rim, holes, feet, bags and bowls unchanged by excluding them from this asset. Use small restrained seams and rubbed edges, matched to aged canvas overhead. This is an applique that toggles over the exact source RGB, NOT a redraw of the screen, floor, scene or grille. Do not depict any mesh, rim, floor, roof, scenery, checkerboard, shadows outside the fabric, text or UI. Every pixel except the correctly placed sheet and its ties is transparent; keep the source canvas and do not center or enlarge the object. Use edge transparency only for antialiasing, with solid material through the cloth core.
```
