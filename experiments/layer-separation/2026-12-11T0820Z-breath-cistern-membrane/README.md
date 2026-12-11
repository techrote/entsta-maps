# The Breath Cistern · Torn flap separation

08:20 UTC · ES-013 · transparent perforations, pressure membrane, foreground occlusion, matte checks.

[![Original, reconstruction, zero-offset recomposite, two matte checks, and alpha channel](comparison.jpg)](comparison.jpg)

The flap has real transparency: the tears let the pale matte show through and the fabric still reads against the dark matte. It is not a registered cutout of the source. The model drew a complete new upper hem lower in the frame, so the zero-offset recomposite reads as a loose scrap in front of the membrane. The opaque-hem request also was not met in a literal sense: the PNG has no fully opaque pixels. Partial alpha alone does not prove plausible transmission for this material.

[Source plate](https://github.com/techrote/entsta-maps/blob/598800d459bdf12d1296c31090cfaff414a804aa/batches/ongoing-concepts/2026-12-11T0800Z-breath-cistern/es-013-the-breath-cistern.png) · `1a6a284befced3a431f6ebadcaf2a28e76cc3a30`. Both unmodified ImageGen outputs are 1536 × 1024.

- [torn-flap.rgba.png](torn-flap.rgba.png) · `9726b2bfb67956f2506314cb0d74a55b6e9ecccf`
- [backing-study.png](backing-study.png) · `02e714e4fd39b7b99566c21d112ea1028ea4253f`
- [comparison.jpg](comparison.jpg) · `ef41da43dac5c43e8e3a7c9db0b1e84eed66dc53`
- [measurements.json](measurements.json) · `25b315e1fafdea7555e1ea76bd13d1e31a4689a0`

**QA:** 1,538,724 zero-alpha pixels, 34,140 partial-alpha pixels and zero fully opaque pixels. At alpha ≥128 the flap lies in x=[637,938), y=[344,588), versus a source review window x=[685,977), y=[300,565). These are coverage bounds, not a translation estimate; contours and the top join changed. The clean backing removes the hanging tip convincingly at thumbnail scale but changes 1,463,784 pixels outside the review window, mean absolute channel error 4.83/255. Neither donor is ready as a runtime layer, collision surface or material map.

**Next:** instead of compositing the loose cutout back into the canopy, test a bounded slack-versus-retracted hem edit from the original. Keep the upper seam unchanged and keep the stairs and ladder as fixed reference witnesses. Alternatively treat this flap as a distinct detached scrap asset, not a registered replacement.

## Exact ImageGen prompts

### Transparent flap
```
From this exact 1536×1024 Breath Cistern still, isolate a single torn hanging bronze silk flap in true RGBA transparency: the fold descending in the centre from around (705,315) to the ragged dangling tip near (880,540), then returning to the crease near (947,414). Only this local dangling flap; exclude the broad upper drapes, structural ribs, stairs and handrails, ladder, dark chamber, basin and all other objects. Keep original full canvas and original patch placement, no zoom, centering or reframing. Preserve the distinct curled opaque hem, semitransparent warm brown fabric across the thin regions, and fully open holes near the lower tip with true alpha zero. No baked background or shadow outside the cloth, no checkering, no text.
```

### Backing
```
Edit the exact Breath Cistern source still with one subtraction only: remove the small center-hanging torn bronze silk flap between approximately (705,315), (947,414), and the dangling tip (880,540), leaving the rest of the large overhead membrane and its original contours. Reconstruct the narrow sliver of chamber and underlying cloth behind that flap, matching the existing unlit slate-black background and the seams immediately adjacent. Do not erase or alter the left handrail, right ladder, rest of the hanging membrane, lime glint at waterline, architecture, lighting, or image framing. Full frame 1536×1024, no labels or extra elements.
```
