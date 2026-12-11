# Violet Weir: the pool answers the fall

ES-019 · 14:40 UTC · Tags: dependent FX, splash contact, broken reflection, partial alpha, fixed-view state.

[Comparison](comparison.jpg): one common repaired backing, separate fall, and small separate pool response. Turn both off to reveal the ceramic and ripples; turn the fall on with or without the contact layer. The added little splash/ripple highlights give the fall a waterline contact that the isolated falling plate lacks.

- [Repaired backing](https://github.com/techrote/entsta-maps/blob/de03e4013c390813c01916961d2ea1fb96bfb29d/experiments/backing-recovery/2026-12-11T1430Z-violet-weir-fall-off/fall-off-crop.png), 431×244 at (965,422), `3fd3884dbb885e54710bf419840850fd61f08828`.
- [Fall plate](https://github.com/techrote/entsta-maps/blob/b869b974a8019cb95cbaee1d43e79c7a55f35321/experiments/layer-separation/2026-12-11T1420Z-violet-weir-condensate/condensate.rgba.png), 1672×941, `776c15409797c72a1d97535d2d81dd18422140d3`.
- [Raw generated response](response-donor.rgba.png), 1667×944, `73492fe72232c68ae28e33fa7b591406cb1ab63c`. Input was the fall-only recomposite of the two pinned assets. The raw donor painted a large lavender haze and lifted the pool pixels.
- [Selected surface-response plate](surface-response.rgba.png), 1672×941, `e695ec5c1218b0f214dc211dade5a6ca69d303c2`. Retain high-frequency donor glints and discard broad haze, then register to the existing fall foot at the waterline. The effect changes 750 composite pixels, zero outside its support; peak alpha 138. Neighboring left waterfall and pool are unchanged. [Measurements](measurements.json).

The response is deliberately subtle; its two broken streaks do not match all original strands. This is a hand-registered reflection cue, not a physical mirror, temporal animation, fluid solver or engine-qualified asset. Next, have the swap-validation lane verify off/on phase changes never show a reflection without its parent fall. Do not overlay on the baked fall in the original concept.

`python response.py fall-off-crop.png condensate.rgba.png response-donor.rgba.png output-dir` (Pillow, NumPy, SciPy).

## Exact ImageGen prompt

```
FX sprite edit referencing this exact Entropy Station Violet Weir crop. Output on true transparent RGBA: ONLY the surface response of the thin middle-right fall already visible in the reference, anchored at its foot about x=200 to 278, y=158 of the crop. A delicate short horizontal ribbon of cold pale-lilac microfoam and a few small microdroplets at contact, then six muted slightly vertical highlights interrupted by nearly horizontal thin small ripple strokes directly below. Fade out smoothly well before the lower edge. Think modest trickle and shallow quiet water, not turbulent whitewater. No structure, no new waterfall filaments, no opaque surface, no horizon line, no pillar, no big white flare, no shadows, no walls, no left-hand waterfall or foam, no painted purple matte, no typography. Isolate the glints and foam themselves on transparency, keep them soft; negative gaps and translucency are essential. Retain the existing framing if possible; empty transparent above, around and between the glints.
```
