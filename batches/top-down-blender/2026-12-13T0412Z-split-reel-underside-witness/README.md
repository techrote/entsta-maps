# Split-Reel · underside and grazing export witness

Matched Blender renders of the [exact eased-fork scene](https://github.com/techrote/entsta-maps/commit/852f852ba0590e5cbe5677704d5335a5fbf88727), Blend blob 0c4f7bd264931e513acd264435b96c77f288a9b3, and its [existing portable fallback GLB](https://github.com/techrote/entsta-maps/commit/e6725fdc326b1324d15f1d1c85f566c478ccc1ba), blob e67748593c7af6fcde313e93bf4594f5ca02a92f. No geometry, camera anchors, shader source or game changes. Inspection cameras use the same lateral position and lens of the original inspection camera with opposite/near-horizontal height; under each camera the native and GLB-imported shots share lighting, framing, seed and exposure.

| View | Mean RGB difference, common foreground (out of 255) | p95 | Changed clear-alpha membership |
|---|---:|---:|---:|
| Underside | 7.68 | 31 | 737 |
| Grazing | 8.50 | 34 | 296 |

[Matched contact sheet](paired-witness.jpg) · [Measurements](angles-results.json) · [Reproducer](angles.py) · [Pixel audit](audit.py). Blender 4.3.2, 810×405 RGBA, 16 matched samples. Native from above/about same matched handoff remains separate. Both hollow reels and copper collars read in both views. The fallback foil is duller than the authored foil, particularly seen edge-on; even with good overall value and shape it does not preserve shimmer or all alpha. Keep the portable geometry/basic-PBR donor as opt-in review, not as the selected visual. Rendering after reimport in Blender, not Godot qualification. Next: check a deliberately minimal runtime foil material if the surface is selected for production.
