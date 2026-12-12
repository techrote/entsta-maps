# Split-Reel Coupler — editable orbital salvage study

**Draft/HOLD.** Native editable Blender geometry, not a painted image plane or a production prop. Start with the [overhead render](nadir.png), then the [three-quarter inspection](three-quarter.png) and [editable Blender scene](split-reel-study.blend). [Generator](build.py) reproduces the scene and renders without external assets.

## Source and registration
- [Split-Reel Coupler concept](https://github.com/techrote/entsta-maps/blob/b074df93004209c89b65451c266146fb79eef212/batches/top-down-modules/2026-12-12T1703Z-split-reel-coupler/split-reel-coupler.png), blob `7920e4f3b529f71401665fb2626560caf2bba0eb`, 1774×887. Model coordinates were traced against a 900×450 fit of that image. Preview anchors: inlet collar (79,243), central block (380,246), high foil mount (385,53). All three have alpha 255 at their corresponding 1350×675 nadir samples. Positive X runs toward the broken fork; +Z is up. One model metre per 100 preview pixels is an arbitrary authoring scale, not recovered dimensions.
- Source alpha >5 bounds normalized to the output canvas are approximately (78,63)–(1269,591); model (110,67)–(1246,597). The inset left handle and damage tail are deliberately simplified. Ring interiors and textile openings are real gaps; shell section, underside rails, hinge heights, and mounts are inferred, not observed.
- Modular rails, independent curved ring halves and wear shoes, and a buckled perforated solid-surface foil that is optically translucent. Iridescence uses a view-dependent ramp modulated by low-frequency mottling. Two named mating empties and a separately labelled damage witness; no detachment or collision guarantee.

## Verification
- Reopened in Blender 4.3.2, 202 meshes, 120 curves, 3 empties, two cameras, and no image dependencies. Cycles CPU, 40 spp, transparent film, no denoiser.
- Nadir 1350×675: 778,500 transparent and 75,188 strictly opaque pixels. Centre samples of both ring openings and both foil cuts were zero, intact foil witness alpha 169. Inspected a dark three-quarter matte and cream foil crop; the thinner membrane and apertures read, but the metal is less damaged and the sheen softer than the concept.
- No GLB claimed: the Blender thin-film shading is not qualified for faithful runtime export. Next: rebuild the broken boom as a torn tube, add positive cable terminations, and improve foil reflectance from additional angles before making a portable proxy.

| Deliverable | Git blob |
|---|---|
| .blend | `5279cd83464758a195f66efcfbb59e9af81f92f6` |
| Nadir | `7b6f7fcaf5281baa2d3b84d337162633dd0dbc0f` |
| Three-quarter | `61f410a09a7f7ef7a8a80576c747046409adc88c` |
| Generator | `6a4cebd539bf56a6fb113530bab10658c38b9f00` |
