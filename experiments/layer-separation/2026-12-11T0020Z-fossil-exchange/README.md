# The Fossil Exchange: lower transit bridge separation

**Study:** a removable foreground bridge over a repaired backing plate. Both images are native 1536 × 1024, produced independently in ImageGen from the same [ES-004 source](../../../batches/interior-districts/es-004-the-fossil-exchange.png), blob `9c22fae5485a5a45710b3fd0bc0170c0da867886`. Art only, not game geometry or a runtime-ready depth stack.

Tags: interior, orbital archaeology, greenhouse, transit bridge, near occluder, true alpha, reconstructed backing.

| Plate | Git blob |
|---|---|
| [lower-bridge.rgba.png](./lower-bridge.rgba.png) | `f969c223931dfb18c39828a5f037e88322b484f0` |
| [comparison.jpg](./comparison.jpg) | `1481fd1185d214b5b56c9d54e799fa84145db723` |
| [clean-backing.png](./clean-backing.png) | `7a40857a35f618e15418d4742dcf81dd5c4bce5b` |

![Source, backing, isolated bridge on a neutral swatch, and recomposition](./comparison.jpg)

Read left-to-right, top-to-bottom. The two candidate plates share the source frame and dimensions. The contact sheet uses straight-alpha compositing directly at (0,0), without warping or translation. The bridge sits in approximately the right place; the right outlet, greenhouse and overhead walk retain their broad composition. The independent layer redraw adds an exposed left ramp and alters some window and railing details. The backing adds an inferred distant walkway in the newly exposed band; minor differences outside the edited band are visible. None of those hidden structures were verified against geometry.

**Alpha and registration QA.** The bridge is real RGBA: 1,385,860 of 1,572,864 pixels have alpha 0, 187,004 have partial alpha, none reaches 255 (max 254). 143,148 pixels have alpha ≥250, so the bridge body is nearly opaque. Alpha ≥16 is contained in x 197–1535, y 766–945; weak traces outside that area remain and are not a checkerboard. Recomposition reduces mean absolute RGB error in the bridge band (y=775–944) from 34.00 to 18.12 / 255 compared with the source. Above y=740 the remaining difference is 7.02 / 255. Thus this is a usable *concept* toggle, not pixel-locked production art. Before any runtime test: preserve source pixels outside a tight bridge mask, fix the ramp seam against the original left silhouette, check the matte against bright and black plates, and keep collision independent. Next variant: swap only the bridge for a derelict pressure tube, holding these attachment points and the backing fixed.

## Exact ImageGen prompts

### Bridge, transparency enabled

> Edit the supplied ENTROPY STATION Fossil Exchange plate into a single isolated FOREGROUND OCCLUDER overlay on real transparent alpha, full original 1536×1024 3:2 canvas. Match original pixel registration, no crop, pan, resize or reframing. Keep ONLY the lower amber-window tubular bridge and its own railings, hanging cloth, pipe clamps and cables. Its top edge is about y=780 and bottom edge y=935 in the original 1024-high frame, across the lower width; do not invent a continuation where it is occluded by ivory machinery on the left. All other pixels fully transparent, including the greenhouse, upper rigging, ivory side machinery, dark diagonal ribs, and background visible through rail gaps. Keep the original scale, silhouette, original window spacing, colour and local textures. No display board, no outline, no background, no checkerboard, no text. This is an overlay at the original coordinates, not a crop or centered object.

### Backing, transparency disabled

> Edit the supplied ENTROPY STATION Fossil Exchange plate as a clean backing plate for removal of the lower amber-window tubular bridge only. Full original 1536×1024 3:2 framing and camera. Lock all existing pixels visually outside the original bridge footprint including the side machinery, greenhouse, top walk, atmosphere and darkness; don't reframe or redesign. Inside its approx y=775–945 footprint only, bridge across the missing image seamlessly: continue washed-out distant arches, vertical steel structure, blue grey haze, and foreground fixed ribs with plausible existing curvature. Keep the left ivory pressure vessel and right anchor stack intact. Remove the warm bridge windows, rail and hanging cloth. No new walkways or foreground objects, no text. Full opaque backing image, not a crop.
