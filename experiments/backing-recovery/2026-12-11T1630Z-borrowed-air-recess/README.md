# The Borrowed Air · dryer recess without the screen

11 December 2026 · 16:30 UTC slot · Fixed-view backing reconstruction.

[Original, clean recess and mesh re-overlay](comparison.jpg) · [Protected regions and seam measurements](qa.json)

**Tags:** orbital interior · inset cabinet · translucent mesh · local backing recovery · cyan tube · fixed hinges · no runtime.

- [Original room](https://github.com/techrote/entsta-maps/blob/8b571804998635e524cd66f435a38cf5bf809fc1/batches/ongoing-concepts/2026-12-11T1610Z-borrowed-air/the-borrowed-air.png): 1536 × 1024 RGB, `8e774d2748c4cf8fa603f5e5c92398d48531cda9`.
- [Fitted mesh study](https://github.com/techrote/entsta-maps/blob/d7040501ba83a2fb6b3a59ac7fb6eb54e9cd6045/experiments/layer-separation/2026-12-11T1620Z-borrowed-air-mesh/fitted-diagnostic.png): 360 × 745 RGBA, `e6b7a3fba5b622b4aebd529176a3fd176925fbab`.
- [Replacement crop](backing-crop.png): 360 × 745 RGB at (1115,15) of the baseline, directly pasteable at that location. The mask is already baked into the replacement crop.

ImageGen inferred a clean pipe, smooth tube and dark cavity. Resampled its 871 × 1806 donor and feathered in only the cabinet repair. 176,764 RGB pixels changed; zero outside the mask or inside the protected barrel/edge witness rectangles. The outer feather mean difference was 0.327/255. The green-channel vertical second-difference over the tube fell from 50.76 to 2.08/255 and returned to 50.12 when the separate mesh was composited. That witness supports removing the old pattern and adding back one new lattice, not exact restoration of lattice phase. The recreated sill, lower pipe and brightness differ subtly from the original. The hinge barrels stay pixel-identical but the re-overlay's moving plates are approximate; a few residual dark edging/tint differences are noticeable near the surround.

**Next:** Keep the fixed backing and test a local tube/light treatment or a discrete screen reveal. Measure native hinge offsets and stripe visibility at reduced size before animation or parallax. No calibrated emitter, moving door pose or game test is implied.

- [donor.png](donor.png) · `934712d4dfb61484091a94640c8992f0255c69b7`
- [backing-crop.png](backing-crop.png) · `4f1f2275518ee3e42f2c53c07b221117c5157603`
- [repair-mask.png](repair-mask.png) · `49debd5d3e93681ea981fdda3b8651c5da3cedce`
- [comparison.jpg](comparison.jpg) · `f151233d1c0caf71dbc8de08035c2dcc3527aa9f`
- [qa.json](qa.json) · `b0055ca529d6dc9c4664238e994a00a1e4f310d0`
- [repair.py](repair.py) · `03043fc4e3ca6040720c40be855a6663e90a79ff`

To reproduce: crop the pinned source (1115,15)–(1475,760) as crop.png; download the fitted mesh as screen.png and donor; run `python repair.py crop.png donor.png screen.png`.

<details>
<summary>Exact ImageGen prompt</summary>

Edit this exact source crop into the scene BEHIND the closed removable mesh screen. Same framing, camera, angles and crop, no zoom. Remove the entire thin brown swinging mesh door, its hanging left ring and its attached screw leaves, along with every tiny hex pattern. Preserve the EXACT two heavy fixed right-hand hinge barrels and dark enamel cabinet surrounds and mottled paint. Replace former moving door volume with a plain dark recessed border and a shallow shadowed machine cavity, NOT a new cabinet door or grille. There is exactly one vertical luminous cyan tube, make it smooth continuous frosted glass with no holes, seen in exactly the same place and length as through the screen (x≈207, y≈213–489 inside the supplied 360×745 reference). Preserve aged fixture caps, the faint curved pipes, warm brushed metals and dark teal recess behind it. When mesh is gone the tube becomes brighter but not overexposed; avoid light cast outside the cabinet and avoid redesigning exterior paint or surrounding wall. No wire patterns, gauges, latches, screws beyond the original fixture, text, labels, new panels or decorative parts. Single image at the source crop's aspect ratio.

</details>
