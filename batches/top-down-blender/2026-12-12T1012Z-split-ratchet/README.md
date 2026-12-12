# Split Ratchet · editable salvaged tension capstan

Source: [Split Ratchet original transparent plate](https://github.com/techrote/entsta-maps/commit/cbb6b4bebdfe8c7ff50b9e87a7ee56a2d3d73969), blob `dd6313bca06acbe9417a0f6f922dcb7b6c6bbecb`. Original mesh interpretation, not a projection or extrusion of the artwork. Reconstructs the left open C guide, cross-laced rails, split graphite/bronze drum, tension lines, separate fork eyelets and a small partial-alpha tear of nacre foil. Depth, underside bracing, screw seats, plate distress and attachment hardware are inferred.

- Metric convention: +Z is thickness; the nadir camera points down −Z. Scale 0.01 m per reference pixel is provisional. The two modeled socket centers project to (1285,224) and (1283,659) in the 1536×1024 reference coordinate basis. They are deliberately fitted to the approximate visual eyelet centers, not extracted strict attachment registrations. Silhouette is intentionally less asymmetric, with more open rail gaps than in the raster reference.
- Transparent nadir and three-quarter render separate editable geometry/light/material from compositing. The primary C spans remain true empty air. Hand-off is Blender 4.3.2; reopened headless with 122 objects (105 meshes, 10 curves), two cameras, no file image dependencies. Native procedural distress/transmission was not baked, so no GLB equivalence is claimed.
- [Generation script](build.py) · [socket receipt](sockets.json) · [reopen log](reopen.log). Next add irregular damage to one fork web and bring the foil closer to its intended very thin, partly holographic finish. No physical/collision/runtime qualification.

```
(998, 665) RGBA (115, 62, 849, 604) 609261 36938 65430
```

- [split-ratchet.blend](split-ratchet.blend) · Git blob `5af00ef67be0c5665628cb17e90951a1fbf51774`
- [nadir.png](nadir.png) · Git blob `e6914c0e3910003318a43e8bc9f5afd0834ed0c2`
- [inspection.png](inspection.png) · Git blob `d56094b5a71286ed5cf5c2171a9890bc30eed277`
