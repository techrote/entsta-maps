# Crosswind Terminus

[Editable composed scene](crosswind-terminus.blend) · [preview sheet](preview.jpg) · [art camera](crosswind.png) · [port-watch camera](port-watch.png) · [registered near-only RGBA](near-layer.png), all 1120×680. This scene recomposes the [Split Dart deployed-foil rig](https://github.com/techrote/entsta-maps/commit/e5e1d3cf86b7fd769af91d98eabcde0dae9e0cc7) (exact donor blend `10b6e8d1fc51b951473d77629716add9222c489e`) with a new staggered bronze gantry, copper passing beacons, wisps of debris and a shaded mauve limb. Nods to the size and open foil of [Wreckfold](https://github.com/techrote/entsta-maps/commit/3d78f01778af8c26c6e39154b2cef96164e08c32), not a tracing. The low dark saddle between tipped sail and broken departure gantry is more important than the size of the planet.

Real geometry in 108 objects, with separated foil, rig, near gantry, far body and studio [collections](collections.json). Reopened in Blender 4.3.2 with two cameras, exact far separate, no external files. The donor's deployment is frozen in this composition; original keyed motion stays in the Split Dart bundle. Removed implausible far-body cast shadows. Secondary port-watch view is an inspection, not a second gameplay axis. CPU Cycles 40 spp, no denoising.

[QA](visual.json) and [recipe](visual-check.py): the same-camera near-only alpha plate has 633,971 exact clear pixels. A horizontal crossing inside the chosen curved inspection band exists at clearance radius 14 px against alpha≥16, x=50→1070. That's a visual corridor witness only, and it pinches beside the first panel tip. Larger envelopes, boundaries, parallax overscan and runtime collision are unqualified. Use the near-only render for foil holes against a chosen other backing, not a segmentation of the fully composed JPEG. Next separate gantry as an independent plane or move pylon two if a larger flight gap is wanted.

[Build script](scene.py) with the exact donor named split-dart.blend. No engine, optical or game-ready claim.

- crosswind-terminus.blend: `e4875aa6c07ac1af2bb46bd16d3e8c50eec4d178`
- crosswind.png: `2ff56c7298d2d6bad172ba952df8c372f083ba29`
- port-watch.png: `2bf3259bab039077f0813bcf01a0907d379c962e`
- near-layer.png: `a3de41a0fd4ff97bb38c5cee6e178db4fbc0f491`
- preview.jpg: `ba71d6ca4250d82ffc94bb5fcfc1190565ca5649`
