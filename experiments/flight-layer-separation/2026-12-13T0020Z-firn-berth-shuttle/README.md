# Firn Gate berth shuttle · registered scenic prop

[Exact broadside witness](https://github.com/techrote/entsta-maps/commit/a6be5c6b723696b6dc7f159fb6d6d3d11fb69701), source PNG blob `08326d4b2a9a954e2f118ffb6e7fb0cdfd6b34f3`. Separates only the little parked shuttle, not the berth, support or work light. Original pixels under an authored silhouette alpha mask; no synthetic geometry or enlarged source. [Full-canvas RGBA](cutout.png) · [light](light.jpg) / [dark](dark.jpg) edge witnesses, enlarged to show source limits · [mask](extract.py) · [QC](qc.json).

Native 1774×887 at origin (0,0), alpha bbox (1625,323,1715,348), 748 opaque and 623 partial pixels. Main flight band entirely outside cutout. The lighter matte shows soft source-edge contamination, so dark berth-placement use only until a manual edge pass. Hatch and rail are too small to assign a functional anchor. A separate empty berth backing is needed before moving this prop; neither collision nor playable art is established.

- cutout.png: `7a37f55b1921e7d3ec50fd8dec0ed7b0bf0f352f`
- light.jpg: `66cd29bf94b097a75b660a2a454ca224be7f2a05`
- dark.jpg: `6ed0490f93b8fabe9e9399e0249298b04e34c75e`
- qc.json: `e7c4111e8de80f32d3b55ea08226ab9bee732602`
- extract.py: `d428ffcfb41a3c6937a52156902209c124a9224e`
