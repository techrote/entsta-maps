# Last Counterseal · chain winch

[Editable Blender scene](counterseal-winch.blend) · [inspection on two mattes](inspection.jpg) · [locked broadside RGBA](broadside.png) · [alternate service view RGBA](service.png).

[Exact source: Last Counterseal](https://github.com/techrote/entsta-maps/blob/b3af82fe4093784cadf90b06c9a154b5849a1705/batches/ongoing-concepts/2026-12-12T0600Z-last-counterseal/last-counterseal.png) (blob `132992108f9da40f79e4ec3c09d561fe75c91974`). [Six marked source witnesses](https://github.com/techrote/entsta-maps/commit/6287eab17cbcb8b7590796ae6b9bc58c2458fe74), hand recognition ±4 native px. Fixed double-web open truss, bronze journal seats, a separate X-axis rotor with real helix, and a separate hanging chain at the upper eye. No environment planes or source pixels reused. Material patina, depth, bolt placement and inferred 0.02 m/px scale are original interpretation, not measured reconstruction. No physically coupled chain/rotor yet.

Play frames 1–108 to rotate the winding unit 360°; frame 36 is 90°. The fitted broadside projects all six source anchors at <0.01 px numerical error to marked points, not to independent ground truth. Fixed datums do not move while the cable turns. Reopened in Blender 4.3.2: no external files; 14 cutout center rays clear and two solid-web controls hit; every rotating part attached to one pivot. Both 984×720 images are bounded, genuine straight-alpha renders with zero-alpha clearings. Cycles CPU, 32 spp, no denoising. No GLB, engine integration, collision or physical load rating tested. Next: side-on placement against the layer crop and an optional chain-swing pose, keeping the fixed mount locked.

[Source](winch.py) · [Reopen checks](reopen.py) · [Witnesses](witness.json).

- counterseal-winch.blend: `a2252baf69584000ea7b78a0367d5b851bae62bc`
- broadside.png: `9a79c70965d3473cf7af04b90f5acd0482e3f968`
- service.png: `9e6eb37531d0344d35c252330335418a8805b36f`
- inspection.jpg: `aa98d265c983648a9e4d1ad8d8566a22c63ced86`
