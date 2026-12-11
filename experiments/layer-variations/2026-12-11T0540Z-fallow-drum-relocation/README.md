# The Fallow Anchor · Alternate ballast position

05:40 UTC · ES-010 · free EVA, obstacle placement, fixed surroundings.

[![Original, bounded variant, raw donor, and mask support](comparison.jpg)](comparison.jpg)

**Finding:** moving the near drum left and up opens more space immediately before the station hatch, but creates a narrower diagonal gap between the two drums. The revision is a second placement to evaluate, not a validated EVA route. The colony craft, far drum, station and horizon are pixel-identical in the bounded preview.

[Original](https://github.com/techrote/entsta-maps/blob/2cda95a17b9f1e489929f54b89144fdfd0f30cf9/batches/ongoing-concepts/2026-12-11T0500Z-fallow-anchor/es-010-the-fallow-anchor.png), blob `d41b96e18f1ddadab349aa1255f067cb872944b0`. This run edits the original opaque 1672 × 941 plate directly. The previous transparent donor was enlarged, so it wasn't used as a position reference.

- [drum-move-raw.png](drum-move-raw.png) · `312d5c122ff0f1e8f4ce51808d8f4a62e995a49d`
- [comparison.jpg](comparison.jpg) · `b4cb627af4b7d90bf2a238512992577498fc3d33`
- [mask-and-metrics.json](mask-and-metrics.json) · `6c8f1165827b784adfafb316e3d7ca5214f17d1e`

**QA:** approximate bright-enough object extents (max RGB ≥24 in the object window, exclusive maxima) are [783,1043) × [380,667) before and [639,897) × [334,620) after. The top-left moves about 144 px left and 46 px up; the model did not hit the requested 180 px horizontal displacement. Collar and rock details were locally redrawn. The raw plate changes 1,228,733 pixels outside the two occupied poses' mask; the bounded version changes 138,937 pixels, with zero changes outside the mask. The mask JSON is in source coordinates; rasterize the polygon, blur by 4 px (Pillow GaussianBlur), clip by the original hard polygon, then blend raw donor RGB over original RGB. This publishes a still preview and recipe, not two interchangeable transparent planes or a clean animation. No engine or collision checks were run.

**Next:** for continuous motion, use a fixed source-matched cutout and move it by transform over an exact localized fill. Keep this generation as a reference for choosing where the drum should end up, not as animation frames.

## Exact ImageGen prompt

```
Modify this exact Fallow Anchor artwork at full 1672×941 framing to show a different position of ONLY the large near ballast drum. Translate the large lower drum around 180 pixels LEFT and 45 pixels UP, from its original approximate top-left (783,380) to (603,335), maintaining its original apparent width 259px and height 290px, orientation, charcoal stone shape, pale clamping collars and amber grip lights. Empty the old site to black vacuum, no echo or duplication. Keep its new silhouette distinguishable from the far smaller drum; allow a little space between the two objects. Hold the small high drum, left craft, right station and hatch, cables and planetary horizon absolutely fixed and unchanged. No new effects, arrows or text. Two drums total, same exact size relative to the scene, one is merely displaced. This is an alternate obstacle state, not a new camera view.
```
