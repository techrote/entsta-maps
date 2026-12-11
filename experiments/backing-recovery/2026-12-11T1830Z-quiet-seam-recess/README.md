# The Quiet Seam · clean door recess

11 December 2026 · 18:30 UTC slot · Fixed-view local backing, not an airlock simulation.

[Proof: original, recess-only, same-pose overlay; shifted edge, dark matte, light matte](proof.jpg) · [QA](qa.json). The source of record is the [1672×941 original](https://github.com/techrote/entsta-maps/blob/dbf3671e312996cd4aacc28fdffe649cb63c393c/batches/ongoing-concepts/2026-12-11T1810Z-quiet-seam/the-quiet-seam.png), Git blob `1d8c141e84896c816fb173f8789e1ae80f8d2874`, and the previously published [RGBA door layer](https://github.com/techrote/entsta-maps/blob/26a555e0c8288dedee9434e8ff74749a37d9cc29/experiments/layer-separation/2026-12-11T1820Z-quiet-seam-door-leaf/door-layer.png), blob `da4160cbaff923aa19ae13ba8d6bf2a6fd5e8f24`.

**Tags:** backing-recovery · fixed-view · pressure door · threshold · source preservation · RGB recess · true-alpha witness.

ImageGen supplied a 1152×1366 RGB recess donor; the existing frame was redrawn incidentally. Resampled into the native 328×389 crop at (882,323), with changes limited to the prior leaf coverage plus a narrow feather clipped to crop-local bounds (55,33)–(281,367). The crop is a replacement at that exact origin, not a resized plate. The measured mask changes **74,591 pixels** with **zero within the 53,001 off-mask crop pixels**; the rest of the full plate is untouched when pasted at origin. The fixed rollers, brass/cream frame, and threshold retain original values outside the seam. Compare [difference](difference.png) and [mask](recess-mask.png).

A shallow cool recess and floor lip now read behind the position where the green leaf was baked. On both matte checks the old leaf edges read well; a 26 px lifted diagnostic exposes the lip, but also shows the leaf drawing **in front of the upper roller**. It must not ship as a motion state. The prior leaf still shifts its brass witnesses by roughly 8 px, and a discrete frame with the original leaf is not pixel-exact. Use an independent fixed header occluder and a registered source-colored leaf next. No calibrated depth, independent cast shadow, sweep clearance, far-side passage, pressure behavior or runtime assertion.

- [donor.png](donor.png) · `cebc4503c501996701d829840774b914b3adc8f2`
- [recess-crop.png](recess-crop.png) · `60360a09ac015d705759146e57d7fcdb03c18115`
- [recess-mask.png](recess-mask.png) · `b9ed80353a4714a11e84d8afde3f9f84582e656b`
- [difference.png](difference.png) · `b7cce697207808b04ca5cd62487674e89a0ad85b`
- [proof.jpg](proof.jpg) · `abe631d857e512fe26a969d376784737602ed70e`
- [qa.json](qa.json) · `a2ed9159724634a08f80bfd29217477754d2b1dc`
- [register.py](register.py) · `4599d4a94a53157a84370e05530c19fefdec2b59`

Place the pinned `source.png` and `door-layer.png` alongside the retained `donor.png`; run `python register.py` with Pillow and NumPy.

<details><summary>Exact generation prompt</summary>

Edit this EXACT 328x389 close crop as a localized source for an environment backing patch. Remove the green pressure-door leaf and gold handle ONLY, exposing an empty unoccupied short dark blue-gray metal jamb recess behind them with a dim neutral floor sill at the same existing level. Inside the rounded opening simple subdued cool matte blue-grey metal inner walls and soft deep black blue vacuum-side shadow, no additional door, window, lamps, stars, text, pipes, signage, objects or bright horizon. Preserve the exact position, size and silhouette of the rounded opening, and every surrounding cream bolt, tan jamb, threshold and overhead roller pixel. The opening is within x=56 to 280, y=34 to 365. The top stays dark where the header overhangs; at the bottom an ordinary brushed charcoal floor continues quietly into the recess, never painted over the threshold. No reposition, no zoom and no perspective shift, source aspect and borders exactly. The middle can be diffuse and quiet for clean reconstruction. Deliver one full-bleed RGB crop, same framing, not a graphic on a canvas.

</details>
