# Violet Weir: close one fall without changing its neighbours

ES-019 · 14:30 UTC · Tags: local backing, waterfall off-state, reflection removal, fixed camera, ceramic and pool seam.

[Before, donor, repaired backing and optional layer](comparison.jpg). The original [1672×941 concept](https://github.com/techrote/entsta-maps/tree/5d5962fbf30c302c4733f8b9e02a1ce20fdb3145/batches/ongoing-concepts/2026-12-11T1400Z-violet-weir) is blob `319679415ce7e3208cd941895b65325a61201b39`. The selected [431×244 repair crop](fall-off-crop.png), blob `3fd3884dbb885e54710bf419840850fd61f08828`, replaces the native box (965,422)–(1396,666). The [raw ImageGen donor](dry-wall-donor.png), blob `390ba201c346c7500b1e795b62a0a8a904480235`, is 1667×944; resampling alone is not registration. Retain only a marked zone around the target stream, foam and reflection; feather to restore untouched neighbors. The full dry composite is reproducible as blob `9adc0150ab4d6cfc82f256496fd14cca81619c55`.

**Results.** 23,356 pixels changed, zero outside the mask or in the protected left/right regions. The outer feather mean is 0.55 of 255. In a fixed mid-wall witness, the 95th percentile horizontal luminance step fell from 51.0 to 10.0 (a check for bright vertical streaks, not a physical material metric). The repaired lip remains continuous by eye; a slight vertical sheen remains near the lower feather. See [measurements](measurements.json). Keep the resident left fall exactly as-is.

The lower-right comparison places the [separated RGBA waterfall](https://github.com/techrote/entsta-maps/blob/b869b974a8019cb95cbaee1d43e79c7a55f35321/experiments/layer-separation/2026-12-11T1420Z-violet-weir-condensate/condensate.rgba.png), blob `776c15409797c72a1d97535d2d81dd18422140d3`, over the repair at native-ish endpoints. Read as a preview, not the original reflection reconstructed: the on-state still lacks a restored splash and mirrored streak layer. No overscan, fluid simulation, playable geometry or engine qualification. Next author dependent surface response before claiming a finished switch.

Reproduce with `python repair.py violet-weir.png dry-wall-donor.png condensate.rgba.png output-dir` (Pillow, NumPy, SciPy).

## Exact ImageGen prompt

```
Image edit for Entropy Station layered environment backing. Exactly this wall-and-pool crop and camera. Remove ONLY the right-middle stream bundle that begins just right of the crop centre and falls almost the full wall height into the pool. Remove its individual vertical white-violet strands, the white foam directly below and the vertical mirrored streaks in the pool below that one bundle. Do not remove the waterfall at left, the other upper and right wet edges, their foam or their reflections. Where the target is removed, reconnect the narrow horizontal worn ceramic lip at the same height with no dark notch, the existing dark violet cracked wall grain, the algae at the existing waterline and the faint horizontal calm water ripples. Wet surface behind the former fall is fine, vertical white ghost lines are not. Keep the exact crop, architecture, palette, scale and camera. Nothing new, no steam, no background redraw, no text.
```
