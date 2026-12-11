# Violet Weir: one condensate sheet

ES-019 · 14:20 UTC · Tags: visual FX, water, separated filaments, thin coverage, fixed view, backplate pending.

[Compare the native source crop and two mattes](comparison.jpg). [Original concept, RGB 1672×941](https://github.com/techrote/entsta-maps/tree/5d5962fbf30c302c4733f8b9e02a1ce20fdb3145/batches/ongoing-concepts/2026-12-11T1400Z-violet-weir), blob `319679415ce7e3208cd941895b65325a61201b39`. The ImageGen input was native crop (965,422)–(1396,600). First retain the right-middle fall only: mount lip to splash, no surrounding stone and no pool reflection.

- [Raw ImageGen donor, 1951×806 true RGBA](condensate-donor.rgba.png), blob `6a24c271807818a61302d4dd584c20cc7155ff88`. It keeps the intended look but redraws the individual strands and scales them up; stray alpha-1 pixels extend far beyond the main fall.
- [Provisional aligned FX, 1672×941 true RGBA](condensate.rgba.png), blob `776c15409797c72a1d97535d2d81dd18422140d3`. Trim low haze, area-downsample the donor and place its 78×135 patch at (1165,451) from visible endpoints. Area downsampling avoids three spurious near-opaque pixels found in a Lanczos test. In the measured 6,174-pixel interior, 2,470 are fully clear and 3,150 have alpha 8–239; no selected pixel reaches alpha 250. See [measurements](measurements.json).
 
Useful as an isolated translucent effect, not yet a matched recomposite. Light ceramic makes some strands subtle. The original wet stone, splash and reflections remain baked into the full reference. Next repair the wall locally and keep reflection and foam as separate states before testing a conservative camera reveal. Do not overlay the new fall on the old one. No optical calibration, fluid simulation or runtime claim.

Reproduce with `python fit.py violet-weir.png condensate-donor.rgba.png output-dir` using Pillow and NumPy.

## Exact ImageGen prompt

```
Transparent RGBA isolation edit for Entropy Station's Violet Weir. Work from the reference crop. Isolate ONLY the centre-right bundle of narrow vertical falling white-violet water filaments, whose top is at x about 206 to 275 and y about 33 within the crop, not the curtain at left. Keep it at that exact place and span in the full reference aspect ratio, from its short bright upper lip to the thin mist at y about 158; don't include its reflection, other curtains, hard lip, walls, water surface or floor. This is a nearly transparent small waterfall sprite, not an opaque ribbon: show 6–8 wispy separated vertical filaments, true partial alpha over the strands (very fine in places, slightly stronger at source, washed out at foot), true zero alpha between them, and truly transparent everywhere else. No outlined rectangle, gloss, text, checkerboard, opaque white sheet, bg purple colour fill, new tiers, camera change or crop of the full scene except what's already in this reference.
```
