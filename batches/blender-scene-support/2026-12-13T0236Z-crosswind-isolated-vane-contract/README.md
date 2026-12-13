# Crosswind · isolated D2 vane handoff

**Decision:** keep the [five-camera composed donor](https://github.com/techrote/entsta-maps/tree/f186715253c7e798c20d907b78b2b92361745035/batches/blender-scenes/2026-12-13T0006Z-crosswind-service-approach) as the selected scene. If the optional D2 depth cue is wanted, try a camera-matched **isolated RGBA overlay** before another full-scene rerender. That gives the editor a switchable fragment without paying for or accepting unintended color changes in the sail and gantry.

## Frozen controls

- Donor Blend `81c2847baeac45ce46a2dc15dca9bbfa3a1e8252`; approach `27c8fcf8718f2d7b1e6920996057d8e02aac70a2`, reverse `da440610648fcb35127d5d1dd45d412fb0ba003d`; native 768×432 RGBA, unchanged origin.
- [D2 study and measured witnesses](https://github.com/techrote/entsta-maps/tree/ecd4cc2cee3c2e4a30d46a383f25705aaf30c766/batches/blender-scene-support/2026-12-13T0136Z-crosswind-drift-D2), Blend `7599677897847fb8793e804d84a999408f1b3218`, measurements `30171e6b728abb71ea42bd590f9ba2dde3a8d3cf`. Existing vane: six meshes, anchored at (3,−5,2), axis envelope 0.310 scene units. Scale is relative, not calibrated.
- At alpha ≥16, approach occupies [650,146,680,161], 213 new pixels and ≥65.1 px clearance; reverse [136,93,159,104], 110 new pixels and ≥102 px clearance. Keep those opposite screen-side placements: the approach cue is intentionally more legible than the edge-on reverse. Do not enlarge or center the vane. The full-scene rerender also changes 442/734 prior visible RGB pixels; it is not the color-locked control.

## One comparative next pass

Use the exact two cameras and retained exposure, world, and area lights. On a copy, isolate collection `10 Drift vane support study` with transparent film and no full-scene compositor. Leave the anchor and materials untouched. The PNGs must retain native origin and dimensions, not crop around the fragment. Composite straight-alpha onto the frozen matching camera, once on its own and once over dark and light mattes. Require zero pixel changes outside the overlay's nonzero-alpha support, and no overlap with any previously occupied donor pixel at alpha ≥16. Separately report even sub-threshold alpha overlaps. Keep the D2 upper-right/upper-left relative screen placements and record measured clearance for each. An isolated vane may lose legitimate scene bounce or reflections; compare appearance with the prior whole-scene D2 witness and retain it as a separate selectable option, never as an exact optical replay.

Handoff only: no new renders, scene geometry, source overwrites or runtime/physical claims in this slot.
