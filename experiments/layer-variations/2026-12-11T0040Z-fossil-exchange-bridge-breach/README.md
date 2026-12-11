# The Fossil Exchange: exposed transit bay

Swap only the lower bridge. The greenhouse, upper walkway and architectural backing are the same image in both states. The two missing window bays now read as an exposed crossing rather than a sheltered transit tube. The deck still appears continuous; no traversal or collision logic was added or tested.

![Intact and breached bridge composites, with paired detail crops](./comparison.jpg)

The upper pair shows the intact state (left) and breached state (right). The lower strips enlarge the same native source bounds: intact above, breached below.

| Role | Plate | Git blob |
|---|---|---|
| Unchanged backing | [Reconstructed backing](../../layer-separation/2026-12-11T0020Z-fossil-exchange/clean-backing.png) | `7a40857a35f618e15418d4742dcf81dd5c4bce5b` |
| Baseline and exact ImageGen input | [Intact bridge alpha](../../layer-separation/2026-12-11T0020Z-fossil-exchange/lower-bridge.rgba.png) | `f969c223931dfb18c39828a5f037e88322b484f0` |
| Swap candidate | [Breached bridge alpha](./bridge-breached.rgba.png) | `a6df858a4ae26adbd8e40587a83631c72bbbe37d` |
| QA sheet | [Comparison](./comparison.jpg) | `662c46a5c7a5cc1edffbf4e1f998b07b4fb8e5bb` |

**Verification:** both 1536 × 1024 overlays were composited on the unchanged backing at (0,0), straight alpha, no scaling. The breached PNG contains 1,391,991 fully transparent pixels and 180,873 partial-alpha pixels; no pixel is fully opaque. In a 120 × 55 window inside the exposed opening (x=950–1069, y=835–889), 5,720 of 6,600 pixels have alpha below 16; the same window had zero in the intact layer. The scene above y=740 is pixel-identical between both composites. The overall alpha silhouette bounds at threshold 16 moved by at most one pixel.

**What didn't lock:** ImageGen redrew fine details at both ends despite the fixed outline. Mean absolute RGB difference in the left and right anchor windows was 9.16 and 13.63 / 255 versus 35.22 in the edited middle. The variant also inherits the existing ramp discrepancy versus the original artwork. Good enough to compare the two art states, not a seamless runtime switch. Next: composite a narrowly bounded middle replacement over the exact original bridge pixels, then compare switch flicker at 1:1 and reuse the anchor-preservation test for another scene.

Tags: orbital archaeology, near occluder, replaceable layer, structural damage, exposed deck, true alpha.

## Exact ImageGen prompt

> Edit the supplied transparent Fossil Exchange foreground transit bridge overlay into a derelict pressure-tube state of the SAME bridge. Full 1536 x 1024 transparent RGBA canvas; no crop, translation, pan, resize, scaling, recentering or camera change. The bridge lies at the very bottom. LOCK both terminal connections and the continuous deck baseline. Preserve the left inclined ramp, its contour and join exactly at x≈198–343 and y≈767–922; preserve the rightmost end at x≈1380–1535 and y≈775–942. Preserve the existing longitudinal line and cylinder height. Change only the middle two bays, not the ends: strip several glass panels and the fawn fabric, expose their black steel mullions, bent handrail stubs and pale ceramic ribs, leave a palpable dark see-through opening into the station through the bay near the centre right, and extinguish most amber light except one weak maintenance lamp near that breach. Keep the lower deck structurally continuous, so this reads as an exposed traverse, not as a new bridge or a missing floor. True transparent holes between mullions with no painted black fill, no colored halo, smoke, matte, backing, sky or scenery. World detail and material realism must match the reference. No text, no labels, no UI.
