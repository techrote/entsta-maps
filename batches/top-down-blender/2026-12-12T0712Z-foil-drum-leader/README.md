# Foil Drum · guided reefing leader

[Editable Blender refinement](foil-drum-leader.blend) · [Nadir](nadir.png) · [close three-quarter guide](leader-detail.png). Uses [exact first model](https://github.com/techrote/entsta-maps/commit/e2eee14c177ca0308524e1071c9d6509160858dc), blend blob `147c90a030ddfc93588e392172b9b68de3022ddf`, and the [0.677 m attachment-gap diagnosis](https://github.com/techrote/entsta-maps/commit/98f8624ed7d8e7c92693da892b70d24b4301ba5e). Earlier images/model untouched.

Inferred green-gray foil leader travels from the winding cylinder's +Y tangent to the original root through a bronze guide and pinch roller, with separately editable yokes, ferrules, skin and roller. Source body and foil untouched; the leader is 875 vertices/816 quads before its thickness modifier. Three original boundary witnesses meet to numerical zero at this authored pose; the entire cylinder-side edge is 0.56 m from axis as intended. Physical contacts/roller rotation and reeled motion are not simulated or asserted. Next articulate roller and leader span, checking clearances at intermediate trim positions before animating transport in-engine.

Reopened Blender 4.3.2 headless: 102 objects, same foil vertex count, no external assets; two original frame anchors are exact-clear at (242,359) and (1003,359), original nadir bounds unchanged, 549,639 zero-alpha pixels. Full nadir and intentionally cropped 3D mechanism detail are native 1160×600 RGBA, Cycles CPU 32 spp without denoising. [Generate](guide.py) and [numeric witness](verify.json); no GLB optics equivalence or game test.

- foil-drum-leader.blend: `1a71ff015bda7337bf339234366dee8827836583`
- nadir.png: `f5969d136050cc918de419d2baf0f7ce3493f585`
- leader-detail.png: `4884df1c9392561a37e6a93f745aa324b263abbd`
