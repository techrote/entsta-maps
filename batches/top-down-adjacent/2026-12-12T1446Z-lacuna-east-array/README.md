# Lacuna Trestles · eastern array seam trial

Exact [west concept](https://github.com/techrote/entsta-maps/commit/dacf3e10f19fca08687050f2dcb2f901d111f4b0), native PNG blob `dea43dbeb98ed06fc88baf27653d95c67b0e746c`. Supplied only native x=[1470,1774) edge strip. Both source and east candidate 1774×887 RGBA; nominal grid west (0,0), east (1,0), offset (1774,0), no transform or overwrite of the parent. East has 1,012,030 true transparent, 561,195 fractional and 313 fully opaque cells. Alpha-zero 24-column guards share y=[26,122) for 96 consecutive rows, but structural registration fails. At the 3-column seam with mean alpha >20, west boom contributes 34 supporting rows and east boom none in y=[250,327); upper foil >20 support 40 vs 3 with zero overlapping; lower foil 70 vs zero. Pale foil and native seam prominently display the join. Keep as a separate array concept, not a tileable extension. Next register just the central boom terminal with native row anchors or prepare a bridging insert; avoid translating the entire tile which would move the return lane. No geometry or runtime checks.

[Native east](east.png) · [edge input](edge.png) · [light seam](light-join.jpg) · [dark pair](dark-pair.jpg) · [checks](qc.json). Tags: nadir, orbital, adjacency draft, transparent, hold.

Exact ImageGen prompt:

> A NEW EAST TILE only, 1774×887 true transparent straight RGBA, strict 90° overhead for Entropy Station Lacuna Trestles. Attached image is the LAST 304 PIXELS of the west tile at FULL native height; do not repeat it, redraw it, scale it or include it in output. At the new left boundary, continue the single dense antique titanium boom entering at y about 255–321, same cross section and diagonal rising toward the right; continue only its attached blue-pink veiled foil where it actually enters the left boundary around y 493–569 and 610–804, tapering to torn cable and one new brass array far right. Preserve a truly empty vacuum opening across at least y 30–240 at the left, opening into a clean navigable-looking upper well to the right. No structure touching the upper left in that open band. In the east interior, a different low comb of fragmented ivory radiator fins at lower right, not another diagonal duplicate. True zero alpha outside structure, through holes, and on open passage, opaque metal, transparent delicate foil, no background or checker, no stars, floor, horizon, bevel perspective, lettering/UI or baked shadows. Keep inspection scale and battered iron / chameleon foil details.

- `east.png`: `c5628760e16a94e3a99289ecb897d19519f63e84`
- `edge.png`: `6806daf0718c3b167a2048cba232b4bf37d47b8c`
- `seam.py`: `e4fffeba6636a548e1a6188e211373f6eee3b2d1`
- `qc.json`: `0543f09179ffc80bae863b3aeb2c536fa3cee664`
- `light-join.jpg`: `8e84c4d2591297360b95e7c1e03cf226e275bd92`
- `dark-pair.jpg`: `5a783d598f38fbdd95464f9cb9d74b6e600c1b95`
