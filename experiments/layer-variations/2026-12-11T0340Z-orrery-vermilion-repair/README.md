# Tattered Orrery · Vermilion repair

03:40 UTC · ES-008 · foil, local repair variant, fixed silhouette, alpha QA.

This is a reversible **colour/material variation on an existing cutout**, not a new sail, backing, or registered scene. I tested this in preference to a new tear: the preceding backing hallucinated away a neighboring sail, so exposing more of it would make the test ambiguous. The new scorched vermilion patch reads as a visibly different salvage repair without changing the outline.

[![Cobalt original, raw repaint, bounded preview, and support](comparison.jpg)](comparison.jpg)

Input: [cobalt sail](https://github.com/techrote/entsta-maps/blob/a0946b365c5940e4b3b16c7825b2fbb2ea44f5f7/experiments/layer-separation/2026-12-11T0320Z-tattered-orrery-sail/sail.rgba.png), blob `1ecf457009ab1227e0848659730d3902cf5c9e50`. Both input and raw ImageGen output are straight-forward 1672 × 941 RGBA PNG files. Original scene and backing are untouched.

- [vermilion-raw.rgba.png](vermilion-raw.rgba.png) · `9c829b4b662a1b5218fb84a5654b116593632fd8`
- [comparison.jpg](comparison.jpg) · `4e5824d3794fae3cd21618b497f8d713ab869499`
- [mask-and-metrics.json](mask-and-metrics.json) · `13c46aa47ba074d8e2ed19208f6f83dbfcc90c80`

**Finding:** Although the raw repaint looks near-identical at a glance, it changes 96,257 pixels outside the hand-outlined repair polygon (RGBA comparison), and alters alpha at 70,598 pixels overall. The bounded offline preview changes 17,172 pixels, all inside the patch polygon, with zero changes to alpha. The original external contour and ties outside the mask cannot shift; minor stitch and shading changes remain inside it.

**Reproduce the preview:** Rasterize the source-coordinate polygon from the JSON as an 8-bit binary mask with Pillow. Gaussian blur with radius 4, then multiply by the hard mask and the condition that both input alphas are at least 240. Use that mask to composite the raw RGB over original RGB, then restore the original alpha channel exactly. The JPEG includes a display of this mask; metric checks were performed on the uncompressed full frame. This proves a local material swap on the isolated plate, not alignment of the cutout with the scene, or runtime relighting.

Next: pin the original boom and neighboring foil at the scene level before experimenting with an actual tear.

## Exact ImageGen prompt

```
Edit this transparent Tattered Orrery sail PNG. Return one full-frame true transparent RGBA PNG at the same aspect, with every contour and attachment in exactly the same position, no crop. Change only the diagonal cobalt-blue repair patch in the sail's centre: keep its existing diagonal outline, size, wrinkles and gold tie-downs, but replace the dull blue cloth within that outline with a worn oxidized vermilion ceramic-fibre repair panel, with restrained pale stitches and one darker scorch band across its middle. This is an in-place repair layer variant, not a new sail. Preserve all other gold foil, silhouette, edge alpha, corners and existing tears. No new holes, no new hardware, no labels, no background. Keep the wide empty transparent margins and top clip exactly as supplied.
```
