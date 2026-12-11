# Fossil Exchange · add a pressure refuge without moving the bridge ends

The breached bridge gains a small ceramic pressure refuge and a teal pilot lamp in one bay. The next bay still reads as exposed, not as a floor gap. This tests whether a useful destination can be added without making adjacent scenery jump.

![Breached baseline, unconstrained retrofit, localized retrofit and full-view thumbnail](comparison.jpg)

| Role | Asset | Git blob |
|---|---|---|
| ImageGen reference and switch baseline | [Breached bridge](../2026-12-11T0040Z-fossil-exchange-bridge-breach/bridge-breached.rgba.png) | `a6df858a4ae26adbd8e40587a83631c72bbbe37d` |
| Unchanged architecture | [Backing](../../layer-separation/2026-12-11T0020Z-fossil-exchange/clean-backing.png) | `7a40857a35f618e15418d4742dcf81dd5c4bce5b` |
| Raw ImageGen variant | [Refuge RGBA](refuge-study.rgba.png) | `88ac015e7fa9efc28deedfd408832bdb7bdf7b5f` |
| Comparison | [QA sheet](comparison.jpg) | `6a3dd4cd28013d4bd71f8b7d9bdf88123796a910` |

Both bridge overlays and backing are 1536 × 1024. New RGBA: 1,392,244 fully transparent pixels and 180,620 partial-alpha pixels, no alpha=255. The right opening maintains near-zero coverage in 5,876/6,600 sampled pixels (x=950–1069, y=835–889, alpha <16). The hatch is a painted affordance only, not an interaction implementation.

## Localized preview recipe

Composite each RGBA overlay separately over the exact same backing at (0,0). For the third row, mix the two resulting 8-bit RGB views with a separable mask: multiply the clipped ramps `min((x-636)/18,(859-x)/18)` and `min((y-780)/12,(943-y)/12)`, each clamped to [0,1]. Blend baseline plus mask times the difference, round once. The unmasked generation changed **141,096** composite pixels outside the patch; the localized preview changed **zero** there. That includes both junctions and the adjacent exposed bay. Slight detail softening at the patch feather is visible at native size. This is a comparison recipe for the fixed backing, not a render-engine switch or a new transparent runtime asset. For independent parallax, apply the same mask to art in premultiplied colour and compare black/white matte and moving joins.

Tags: orbital archaeology, retrofit, pressure refuge, exposed crossing, near layer, localized replacement, true alpha.

## Exact ImageGen prompt

> Edit this exact transparent 1536 x 1024 Fossil Exchange bridge overlay. Create a salvage-retrofit state, changing only the two middle bays between x 650–1150. Retrofit the left of those open bays with a compact pressure refuge: a recessed curved pale ceramic shell within the existing tube envelope, one muted teal lamp and a visible inset round pressure hatch viewed front-on. Leave the adjacent right bay genuinely see-through, with the existing sparse broken ribs and continuous metal walking deck kept unobstructed. These should read in silhouette as enclosed refuge then exposed crossing. Keep the original shape, positions, overall scale, framing, ramp, terminal ends, colour and mounting collars outside the new central refuge. Real RGBA transparency everywhere outside the bridge, including the open right bay, no backdrop, haze, matte, color spill, centered crop or text.
