# White Keel Yard: folded hoist state

13:40 UTC · ES-018 · Tags: movable silhouette, hydraulic linkage, fixed shoe contacts, layered RGBA, common backing.

[Comparison](comparison.jpg) shows the same recovered ceramic bare, with the crane extended, and with the arm folded. Both on-states omit a cast shadow and therefore look under-anchored beside the original daylight scene; this is an offline pose study.

- [Extended donor, 1671×941](https://github.com/techrote/entsta-maps/blob/9138b046774662013ef55a377036298358978ea7/experiments/layer-separation/2026-12-11T1320Z-white-keel-yard-crane/crane-donor.rgba.png), `4b92f15fa2d87e7a126b160bc39b52c58b39aed8`.
- [Shared clean backing crop, 800×376, native origin (0,565)](https://github.com/techrote/entsta-maps/blob/453ce3b93dd648bd75219a21a46a380d31808ae5/experiments/backing-recovery/2026-12-11T1330Z-white-keel-yard-crane-off/crane-off-crop.png), `c926dc615753a436196e359b59f1f59d69df0cb0`.
- [Raw folded donor, 1670×941](folded-donor.rgba.png), `924519021d24a1ae63719f4314d1954cb2de0ca8`.
- [Selected folded layer, 1671×941](crane-folded.rgba.png), `3b61a40ff5c337e651867bf81cfaa9cdca309bcc`.

The raw generation changes 33,864 base RGBA pixels. The selected variant restores the extended layer exactly at y≥786 and feathers the join around the round flange, resulting in zero changes at the shoes. The rightmost alpha ≥128 moves from x=786 to x=539 without changing that contact region. Both previews use the same approximate source affine; native contacts are not independently registered. Next, fit a local contact shadow and a pose-specific cast shadow, then check in-engine. No mechanical kinematics or runtime scene is claimed.

Reproduce with `python fold.py extended.png folded-donor.rgba.png crane-off-crop.png output-dir` using Pillow and NumPy. [Measurements](measurements.json).

## Exact ImageGen prompt

```
Edit this exact transparent clamp-mounted White Keel Yard hydraulic crane sprite for a folded transport state. Outside of the arm be identical to the source, same full landscape 1671×941 frame, same lower-left mounting plate and all three identical stabilizer feet in exactly the same footprints. Change only the arm ABOVE the round base flange: retract the telescoping forearm and fold it downward and back right against the grey hydraulic boom, leaving a visible triangular air gap where the linkage meets the base. Short secured hook clipping into the lower boom, no dangling spreader or wires at far right. Keep worn ivory metal and muted yellow endcaps, correct machinery with hinge and piston, no extra legs, no ground, no shadow, no text. No camera changes or cropping. True transparent RGBA, including all through gaps. Height lower than current extended arm and farthest right extent roughly half the original reach.
```
