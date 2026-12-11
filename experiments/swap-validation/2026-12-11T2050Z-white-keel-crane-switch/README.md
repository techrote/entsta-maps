# White Keel Yard · discrete hoist switch

11 December 2026 · 20:50 UTC slot · fixed view. **Tags:** shared backing, crane, articulated pose, alpha, preserve foot contacts, ghosting, no cast shadow.

[Four-way proof](comparison.jpg): extended and folded poses at top; simultaneous half-alpha sprites and a 50/50 baked-crop dissolve below. No new ImageGen: the prior donor states and recovered backing isolate the compositing variable.

- [Extended sprite, 1671×941](https://github.com/techrote/entsta-maps/blob/9138b046774662013ef55a377036298358978ea7/experiments/layer-separation/2026-12-11T1320Z-white-keel-yard-crane/crane-donor.rgba.png) · `4b92f15fa2d87e7a126b160bc39b52c58b39aed8`.
- [Folded sprite, 1671×941](https://github.com/techrote/entsta-maps/blob/a75770fa5e0e0a4b5ef4bd32f0cb4d2cd198118a/experiments/layer-variations/2026-12-11T1340Z-white-keel-yard-crane-folded/crane-folded.rgba.png) · `3b61a40ff5c337e651867bf81cfaa9cdca309bcc`.
- [Shared backing, 800×376 at (0,565)](https://github.com/techrote/entsta-maps/blob/453ce3b93dd648bd75219a21a46a380d31808ae5/experiments/backing-recovery/2026-12-11T1330Z-white-keel-yard-crane-off/crane-off-crop.png) · `c926dc615753a436196e359b59f1f59d69df0cb0`.

A **discrete** fixed-camera switch retains the same base and all 247,807 pixels outside both silhouettes. Two half-opacity sprites visibly bleed ceramic through the supposedly opaque mounting plate: 220 of 222 identical shared opaque pixels change. Blending the completed crops holds that body coverage, but still shows both incompatible arms (7,757 and 7,378 near-opaque, pose-exclusive pixels). Neither dissolve reads as mechanical movement. Use a discrete cut for a fixed-view prop, or author actual intermediate linkage poses plus contact and pose-specific shadows. The mapped flange is an approximate existing fit; no motion, calibrated pose geometry, parallax, shadows or gameplay qualified.

`python validate.py extended.png folded.png backing.png output-dir` reproduces [QA](qa.json) and the comparison from the pinned inputs.
