# The Fallow Anchor · Near ballast drum

05:20 UTC · ES-010 · free EVA, detachable obstacle, black vacuum, charcoal compound, emissive bands.

[![Light and dark alpha checks, fitted tests and original plate](comparison.jpg)](comparison.jpg)

**Result:** isolated a full, true-alpha drum with no frame clipping. This is a useful standalone donor, but not a registered drop-in layer. It survives the light-field check without losing the dark top and lower rock faces. ImageGen changed the collar details and made the object roughly 2.3× larger while recentering it, despite the requested fixed camera.

[Original plate](https://github.com/techrote/entsta-maps/blob/2cda95a17b9f1e489929f54b89144fdfd0f30cf9/batches/ongoing-concepts/2026-12-11T0500Z-fallow-anchor/es-010-the-fallow-anchor.png) · source blob `d41b96e18f1ddadab349aa1255f067cb872944b0`, 1672 × 941. Both unmodified ImageGen outputs are 1671 × 941; the preview compares on common extent without stretching the full canvas.

- [near-drum.rgba.png](near-drum.rgba.png) · `195bd2dacc1b62cb953ffd3018845163d3e6f42f`
- [backing-study.png](backing-study.png) · `7f5217b05a0aa71e50986a39b3456b3d2c076d05`
- [comparison.jpg](comparison.jpg) · `fe3be1a9c44a5f57a4dc1deb670ecfa71ea5f17b`

**Alpha/geometry:** 1,196,921 all-clear pixels, 374,946 partial-alpha pixels and 544 fully opaque pixels. 361,179 pixels have alpha ≥250, so most non-clear pixels are near opaque rather than visibly transparent rock. At alpha ≥16 the bounding box is [529,1144) × [166,840), compared with the source drum's approximate [783,1042) × [380,670). The fit panel crops to that donor box, resizes to 259 × 290 for visual QA and places it at (783,380); it is not a source registration claim. Some periphery hairlines and reinterpreted vein details remain.

**Backing:** the large drum is gone and the small one remains. The rest is not pixel-stable: 1,273,179 changed pixels outside x=[769,1060), y=[365,685) on the common 1671 × 941 canvas; RGB mean absolute error 4.65/255 there. No navigation or dynamic relighting checks were made. For the next pose or material experiment use the original as baseline; a localized backing transplant into the clear vacuum avoids unnecessarily changing the planet and hatch. If exact source preservation is required, treat the cutout as a donor, not as a mask registered to the source.

## Exact ImageGen prompts

### Transparent donor

```
Isolate only the large, near ballast drum from this exact Fallow Anchor reference. The drum is the lower central object at roughly x=783–1042 and y=380–670 on a 1672×941 canvas. The smaller upper-left drum is NOT part of the cutout. Preserve every dark rock facet, elliptical top and lower silhouette, metal collar, amber emissive strip and original position. Keep drum opaque including hard-to-see black rock at edges. Everything else including planet, black vacuum, small drum, craft and right station must be genuinely transparent. Keep original full canvas, no crop, zoom, centering, expansion, scaling or rewriting. One transparent PNG only; no labels or additional objects.
```

### Backing study

```
In the supplied Fallow Anchor image at 1672×941, remove the large lower central rock-and-metal drum at x≈783–1042,y≈380–670 entirely. Replace only its pixels with adjacent untextured near-black vacuum. Leave the smaller upper-left drum, left craft, cables, right station hatch and planet limb all exactly as they are. Do not change the lighting, camera, layout, aspect or framing. The edit should be indiscernible outside the disappearing object's boundaries. No new objects and no text. Full opaque plate.
```
