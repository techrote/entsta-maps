# Split Dart · underside patina control

[Exact donor](https://github.com/techrote/entsta-maps/commit/62973dcf33df836616c9b29dc4180cc13b93bd3c), editable Blender blob `604537258e3e4e60ee3739bbaf9aa71c0c400048`. Original world matrices, lights, thin-film thickness connection and transparency mix retained. Added a dedicated underside camera and a conditional cool tint of the foil colour only, driven by the Backfacing output. Artistic approximation, not a calibrated front/back model. Blender 4.3.2 CPU Cycles, 28 samples, matched exposure, four 572×348 RGBA renders. Reopened with 40 objects, three cameras, no external linked libraries.

Zero/nonzero alpha membership is unchanged across both view pairs, so the visible perforations remain genuinely empty. Per-sample alpha is not exact: top has 30 changes, none above 8 code levels; underside has 16,103 changes (128 above 8, peak 14). Mean partial RGB changes just 0.001 top and 0.166 under at the original exposure. The underside reads too dark for a worthwhile tint. **Do not select as the lead look.** Keep the branch as a control; try a readable symmetric rim-light next and separate stochastic alpha differences from true material change before approving. No runtime shader, optics or GLB claim.

[Editable trial](split-dart-underside.blend) · [paired render grid](pair.jpg) · [upper before](upper-shared.png) / [after](upper-tinted.png) · [underside before](underside-shared.png) / [after](underside-tinted.png) · [setup](backface.py) · [comparison](compare.py) · [receipt](ab.json).

- `backface.py`: `cfec4f9fa9c1ed18b75183ce6126f1112015efda`
- `compare.py`: `8d3c6f0394144261e6659d82be32b0786f5a36e2`
- `scene.json`: `60d81536275d6d97fbb0b9fd35ee81b53085e1a1`
- `ab.json`: `1d26907d34b3dc20fa781875a466ad5e1fc41135`
- `split-dart-underside.blend`: `851b900a173882108b7361740012bfc8ed6872de`
- `upper-shared.png`: `7c4bd4aab46170e36b8cab49cfc5da04a2e6c26f`
- `upper-tinted.png`: `1ce13243abb14dfd3869eca4ab38479c735dd6e4`
- `underside-shared.png`: `445a21828479cc44bb69666289421786b669b0d2`
- `underside-tinted.png`: `f55d39434c97946b97eded83583ae1fc95ec6f81`
- `pair.jpg`: `8431de2fd6eec9378d986d7a31c78d781c3b97a3`
