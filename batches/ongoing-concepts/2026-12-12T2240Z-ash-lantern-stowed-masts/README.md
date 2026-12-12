# Ash-Lantern Loom · telescoped island masts

[Native crop comparison](crop-compare.jpg) · [Full-map preview](map-compare.jpg) · [QA](qa.json). A same-camera alternative lowers the central docking island's two antenna masts without reworking the reel band, amber lamp, or 2D flight axis.

Use the exact [1774×887 parent](https://github.com/techrote/entsta-maps/commit/9d6b79286e2ebdf8005278d5fac7d4e8cdaf0558), RGB blob `4102790a2ee94d656ed1aef4d3de6647f1feb3db` as `parent.png`. Crop x=[899,1219), y=[549,789) for the ImageGen input. The [1448×1086 native donor](mast-donor.png) is unresized as checked in; [compose.py](compose.py) resizes it into that crop and pastes through [mask.png](mask.png), never overwriting the parent. Run the script to recover the exact localized preview. No alpha cutout or animation is claimed.

- Brightest visible mast limit in the documented x region shifts from native y=560 to y=627, gaining 67 px of visual clearance right above this island. This is an image-space threshold, not a collision clearance.
- 5474 changed native pixels, zero outside the mask, zero in the full flight band y=[361,559), zero in the fixed amber-lamp guard. Original lane maximum channel remains 8. Native crop and map-scale inspection show stowed posts and a stable lamp/deck silhouette.
- Next: if the stowed state fits the actual planar encounter, author a narrow silhouette mask for the rising posts; do not use the donor crop rectangle as geometry.

Tags: side-on, alternate obstacle profile, orbital salvage, local registered mask, no runtime.

## Exact edit prompt

Edit the supplied exact side-on crop from an industrial space salvage flight map. Replace only the two thin upright grey service masts, centered roughly at x=47% and x=54%. Show them telescoped and locked low, a short segmented vertical pair with narrow copper collars and dark end caps. The taller stump ends at the height of the lamp's lower rim; the other a little lower. Remove the original tall projections into pure black vacuum. Leave the amber lamp immediately to their right, piping extending left, vat, deck, beams and black space completely unchanged. No extra boom, markings, particles or glow. No camera movement or change in projection, original framing, no border. The reduction should read as actual stowage for more visual clearance, not destruction.

- `mast-donor.png` blob `ecc5441509dc32401088643ad0da8d405d34cb3b`
- `mask.png` blob `7eee82d351b2810e7b3cf0d871930e25c4bfb9dc`
- `crop-compare.jpg` blob `affd21bc0158a0e5a6e74bbfe16dc069c1276837`
- `map-compare.jpg` blob `3b500708ebe37ceb81c60c75249e7e23f733b252`
