# Gyre Reliquary · overhead cable separation

[Original ES-006](../../../batches/ongoing-concepts/2026-12-11T0100Z-gyre-reliquary/es-006-the-gyre-reliquary.png), 1672 × 941, Git blob `33f9c970420b8ad5bc32761ce8db85fe545f49f8`. Two reference edits with ImageGen. Tags: orbital salvage, high oblique, near occluder, cable loops, true alpha, inpainting.

| Output | Dimensions | Git blob |
|---|---|---|
| [Cable overlay](cables.rgba.png) | 1672 × 941 RGBA | `b25ec1c6af729c6b69eb96e1ff2462d9342940f3` |
| [Raw backing study](clean-backing-study.png) | 1671 × 941 RGB | `2d4a3c69c6d76b7b158d363a7e0205a4f75fd093` |
| [Registration comparison](registration.jpg) | 780 × 715 JPEG | `ea69a8359118e315a4879da14f44f3d1f3409e65` |

![Four corner crops: original, clean backing, isolated cables, and recomposition](registration.jpg)

**What worked:** three cable curves, uncluttered adjacent gap and distinct clamp survive extraction. Alpha checked: 1,547,431 fully transparent pixels, 336 fully opaque and 25,585 partial. Alpha ≥16 stays inside x=0–632, y=0–94. At the common origin in the common-width area, the recomposite cuts mean absolute RGB error in the corner (x=0–649, y=0–104) from 33.667 to 16.488 / 255.

**What didn't:** the backing lost one column of width and regenerated textures outside the target. Error below y=104 remains 13.130 / 255. In the original-size crop, the clamps and crossing are close but not pixel-identical. The preview compares within the overlapping area without rescaling the source layers; no full-frame registration or runtime movement is claimed. Keep the overlay as the useful art candidate, but treat the backing as a study. For production, splice only footprint repairs back into the original coordinate frame, then test small parallax offsets against the two edge exits.

## Exact prompts

**Transparent overlay**

> Extract only the three dark overhead cable curves plus their clamps in the upper left of this exact Gyre Reliquary image; export a full-canvas transparent RGBA overlay at the exact same 1672 x 941 canvas and camera. Cables occupy only x=0–640 and y=0–98; preserve their existing positions and thickness, edge cropping, crossing order, subtle cool highlights and the pale clamp at roughly x=400,y=76. All other pixels, including the space between all loops and everything underneath, must be true zero-alpha transparency. Do not center, extend, recompose, complete, add, redraw in another position, or show the floor or rim. No residual lighting halos, shadows or matte. No text or labels.

**Opaque backing study**

> Edit the supplied Gyre Reliquary plate without reframing, resize or crop, same native 1672 x 941 image. Remove ONLY the suspended black cable loops and tiny clamps crossing the extreme top left, in x=0–640,y=0–100. Fill the narrow footprints with the exact visual continuation of the cyan exterior architecture, red ceramic basin tiles and curved nickel ring trim behind them. Preserve every region outside the cable footprints, including the flywheel spokes, deep central cyan aperture, cart, right apron and sump; do not redesign or invent new hardware. Opaque backing; no applied effects, lettering or border.
