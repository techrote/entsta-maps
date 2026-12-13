# Crosswind Anchorage · service passage approach

Two perspective cameras on the [exact earlier scene](https://github.com/techrote/entsta-maps/commit/692929ae3b382532c549cb4fdcf6a6f605b14e43), blend blob `4a09712a96352c578ed06ad71c2514134eec9e9d`. The gantry makes the sail's scale visible. The reverse shows the same foil and open space from outside the passage. Neither view is a gameplay perspective or a collision claim.

- [Editable composed scene](crosswind-approach.blend) · [Service approach](approach.png) · [Reverse](reverse.png) · [Isolated foil](approach-foil.png) · [Reproducer](approach.py)
- 768×432 RGBA, origin (0,0), 16 Cycles samples. Blender 4.3.2 reopened with five cameras and no unpacked external image references. Original edit collections and lighting retained. For the approach foil plate, bypass the complete-scene composite and hide all visible non-foil geometry, without saving those render-only changes. Plate contains 312,791 clear, 18,980 fractional and 5 opaque pixels; both skins and true clear tears checked visually. No claim that separately rendered alpha can reproduce the original full-scene transmission exactly.
- Next: choose a camera and add a distant drift stage only if it strengthens depth; no further shader change needed for this study.

- crosswind-approach.blend: `81c2847baeac45ce46a2dc15dca9bbfa3a1e8252`
- approach.png: `27c8fcf8718f2d7b1e6920996057d8e02aac70a2`
- reverse.png: `da440610648fcb35127d5d1dd45d412fb0ba003d`
- approach-foil.png: `b2f619aedd8b785f7201f76b426ffe0ce5b64dc8`
- approach.py: `a87d2cbb4ee24c197334a1e5540f49253b17eccd`
