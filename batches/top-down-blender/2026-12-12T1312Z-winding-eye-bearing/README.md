# Winding Eye · editable orbital slew bearing

Pinned [transparent plan concept](https://github.com/techrote/entsta-maps/commit/04c4cf9ed07b64066b908bcf812d9f7bda33fa26), blob `43615d5541356c575a187d43844f279e18cac827`. Original volumetric interpretation with separate bearing races/rollers, replaceable graphite shoes, broken lower clevis, toothed bronze anchor and retained cable loops. Depth, rail construction, number of shoes, and underside are inferred. Provisional scale 0.01 m per reference pixel, +Z up. The guide's real holes inform the new mesh; its insufficient metal opacity is not baked into the asset.

At the native 1312×1199 source basis, visible central hole and mount hole centres approximately (640.38,596.10) and (1158.78,130.74); model datums project to (640.40,596.10) and (1158.80,130.70). These are fitted points, not complete pixel silhouette registration. 852×779 RGBA nadir: 207,267 A255 pixels, three largest enclosed clear regions 153,604 / 3,644 / 1,291 px. The 3/4 view confirms actual depth and open bores; simplified damage compared to the original tear. Blender 4.3.2, CPU Cycles, 24 samples, no denoise. Source reopened with 58 objects (49 meshes, 2 curves), zero external linked libraries or file images. No game collider, mechanical tolerance or GLB shading claim.

[Editable Blender](winding-eye.blend), SHA-256 `91f60354d250dd4ee397a682549036ca443136b3dbe2ebce7041508f538234a4` · [source setup](build_eye.py) · [orthographic alpha](nadir.png) · [three-quarter](inspection.png) · [anchors](anchors.json). Next refine the torn left bracket profile and independently sweep a pin through both existing bores.

- `winding-eye.blend`: `accfbb8815da341f480724d4603733c96cd93a8f`
- `build_eye.py`: `9d39445fa92f50210227397660fb60158d075cfc`
- `nadir.png`: `05bd04cdbb8b0e41ce8b752b19c01687ee623e7f`
- `inspection.png`: `34e51394f834c9389dbc9bc2e6aec1783dce3b13`
- `anchors.json`: `e6a7124e2f6d523fbce743b34223c9b3aafe25c5`
