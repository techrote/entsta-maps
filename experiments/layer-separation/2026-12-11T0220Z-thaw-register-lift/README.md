# The Thaw Register · independent rail capsule

[Original ES-007](../../../batches/ongoing-concepts/2026-12-11T0200Z-thaw-register/es-007-the-thaw-register.png), blob `2571b2c7fd9346a4f18963a4184e91e172cf048a`. Both ImageGen edits use that exact plate. Source, overlay and backing are 1024 × 1536. Tags: vertical shaft, movable object, salvage lift, ice, rail repair, true alpha.

| Output | Git blob |
|---|---|
| [lift.rgba.png](./lift.rgba.png) | `64b102c4d319ef1c4a658f24b9dda15ddca69c13` |
| [preview.jpg](./preview.jpg) | `19d94470b3a04be1764144eaf1e5d6c4864bcb74` |
| [rails-backing.png](./rails-backing.png) | `b993ed443699ec2037f2ce8cb3e1bdfa593a5d7b` |

![Original, rails alone, recomposed at original origin, capsule moved upward](./preview.jpg)

**Verification:** left to right, fixed viewing coordinates and same crop for all four panels. The final panel moves the overlay by (0, −350) pixels without changing the backing. True alpha: 1,546,103 fully transparent pixels, 26,761 partial, no fully opaque; alpha ≥16 fits x=785–900, y=952–1197. In the old capsule region (x=770–909, y=940–1209) recomposition drops mean absolute RGB error from 29.592 to 17.844 / 255. The new cabin is slightly wider and its mounting ears vary; there is a faint halo and the unoccupied backing still redraws areas above the edit (5.061 / 255 error for y<900). The elevated state also retains baked steam and floor lighting which are not linked to the cabin.

**Readability:** the elevated pose reads immediately as the same cabin moving along fixed rails. That is an offline two-pose check, not a continuous or playable lift. Split the rail face and effects, keep exact original pixels outside a small repair, and draw landing access before runtime use. Do not infer colliders, rails in world space or metric depth from this study.

## Exact prompts

**Capsule, transparency enabled**

> Take this exact Thaw Register portrait and extract ONLY the orange elevator capsule as an alpha cutout in its exact lower-right position. Full 1024x1536 original canvas; do not recenter or resize. The orange cabin assembly occupies roughly x=785–889 and y=953–1204. Retain its orange doors, dark window with glass still in place, right-side casing and small moving mounting ears. Cut away the dark stationary guide rails above, below and beside it, all floor, rail footings, mist, ice and reflected orange light. These must be true zero-alpha, so the capsule can translate straight up on the same rails. Maintain silhouette and original pixel scale. No other object, halo, text or matte.

**Backing**

> Remove the orange lift capsule only from this exact Thaw Register portrait. Keep the 1024x1536 framing, camera and architecture. Patch ONLY x approximately 785–890, y 950–1205: continue the exact straight dark stationary rails and their ice backing vertically from exposure above and below the capsule, preserving their x coordinates, rail feet and surrounding drip marks. No new car, orange object, rail jog, new bracket or replacement architecture. Keep all other pixels as close to source as possible, including stair, foreground, lighting, fog and reflections. Opaque PNG, no lettering.
