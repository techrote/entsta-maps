# The Gyre Reliquary · eclipse through the aperture

A far-scenery swap using [ES-006](../../../batches/ongoing-concepts/2026-12-11T0100Z-gyre-reliquary/es-006-the-gyre-reliquary.png) as the exact ImageGen input, blob `33f9c970420b8ad5bc32761ce8db85fe545f49f8`. Replaces the bright blue planet and orbital silhouette with a dark ringed planet. Both plates are native 1672 × 941 RGB PNGs.

| Output | Git blob |
|---|---|
| [eclipse-study.png](./eclipse-study.png) | `16dcff464501c50b9cac0cb4e50c415c0e3d5262` |
| [aperture-mask.json](./aperture-mask.json) | `604419fe85c2563ef4318a3295fdd01c3e19efb4` |
| [comparison.jpg](./comparison.jpg) | `0ede1843b5561ec141f24fa01b6b3f5dc30fdee3` |

![Original, raw ImageGen edit, masked edit and full-scene view](comparison.jpg)

Top left to right: original, raw edit, masked comparison. Below: masked full scene. The raw generation redrew textures outside the intended opening despite the prompt, changing 1,536,382 pixels outside the selected region. The masked comparison changes zero pixels outside its 33,357-pixel footprint; wheel deck, walking loop and brake station remain as before. The mask admits a sliver of inner wall for a natural blend and is not a depth silhouette.

**Recipe:** At native scale, fill the polygon in aperture-mask.json on a mask with zeros elsewhere. Apply radius-2 Gaussian blur, bounded by the unblurred mask. Composite the generated view over the original using this mask without shifting either plate. For a runtime asset, extend the far scene beyond the opening for overscan and explicitly author the wheel rim occlusion. This fixed-view study does not simulate parallax or relighting.

**Readability:** The eclipse feels deeper and leaves attention on the pale maintenance apron. At small scale the opening risks reading as dark machinery rather than a void; preserve the limb highlight when testing at player scale. The cool highlights on the rim are intentionally unmodified, not evidence of physically valid lighting.

Tags: high oblique, far-layer swap, eclipse, orbital archaeology, aperture, fixed foreground, masked preview.

## Exact ImageGen prompt

> Edit this exact Entropy Station Gyre Reliquary landscape artwork, no crop or camera move. Use the original 1672x941 frame. Edit ONLY the far scenery visible beneath the flywheel's central oval opening, x approximately 580–872 and y 285–400. Replace the bright blue clouded planet and distant round orbital silhouetted in that little opening with the dark eclipse limb of a rust-mauve planet and a delicate narrow tilted dust-ring lit by dim amber sunlight. Keep the subject within this single opening. Make the far view legible at 280 pixels wide, dark enough that it reads as genuine depth, not a painted panel or a glowing new walkable floor. Keep ALL inner and outer rim metal, silhouette of the hole, spokes, overhead cable, stair/apron, sump and brake housing absolutely unchanged; do not relight them. Don't add text, decals, glow spilling onto the surrounding wheel, new structures, labels, or borders.
