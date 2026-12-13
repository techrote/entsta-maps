# Crosswind · isolated D2 overlay in both service cameras

A matched, optional layer for the existing complete orbital scene. No geometry, camera, anchor, or material changes; the selected whole scene remains the five-camera service-approach donor. The vane is intentionally small, on opposite sides of the two cameras.

- [Approach transparent plate](approach-D2-overlay.png) · [Reverse transparent plate](reverse-D2-overlay.png) · [Proof: both views on dark and light mattes](matched-mattes.jpg)
- Full-size 768 × 432 straight-alpha RGBA, origin (0,0); transparency hidden RGB canonicalized to zero. The existing six-mesh vane was rendered alone using the retained cameras/world/lights; the full-scene compositor was disabled for the isolate.
- Approach: 213 covered pixels, 65.1 px clearance to the prior scene at alpha ≥16. Reverse: 110 covered, 102 px clearance. Zero alpha overlap even below that threshold, and zero RGBA changes outside the overlay when compositing directly onto either unaltered plate. [Measured bounds and counts](measurements.json).
- Editable sources: [exact D2 scene with six-mesh vane](https://github.com/techrote/entsta-maps/tree/ecd4cc2cee3c2e4a30d46a383f25705aaf30c766/batches/blender-scene-support/2026-12-13T0136Z-crosswind-drift-D2), blend blob `7599677897847fb8793e804d84a999408f1b3218`; [selected scene and original camera plates](https://github.com/techrote/entsta-maps/tree/f186715253c7e798c20d907b78b2b92361745035/batches/blender-scenes/2026-12-13T0006Z-crosswind-service-approach), approach blob `27c8fcf8718f2d7b1e6920996057d8e02aac70a2`, reverse `da440610648fcb35127d5d1dd45d412fb0ba003d`. Reopen the pinned .blend and run [render.py](render.py) in Blender 4.3.2, then [audit.py](audit.py) with the two base images. Both exact cameras reopened and rendered correctly.
- [Original support handoff](https://github.com/techrote/entsta-maps/commit/a30f06113d7fdc193fade7398d9d3aa2f5aa551c). Isolated rendering removes scene transport interactions, so this is a colour-locked overlay option, not a claim that the optics match a whole-scene rerender. No collision, runtime or activation by default.

## Output Git blobs
- `approach-D2-overlay.png`: `6652c0bf124d8c1671c668ba7efab015c618898d`
- `reverse-D2-overlay.png`: `250822ed17cc742ca5d122c825cc35cb2392b008`
- `matched-mattes.jpg`: `d7ea415817a624d5540360174c280ae299c44200`
- `measurements.json`: `e22f7c8cb13029888e8148cb6f820f975c4a4cc6`
- `render.py`: `163cee6a3234daff5ec2b429f38516fafd550e2d`
- `audit.py`: `ae5ec01c3d836fe242ad0483ac0fd389984d67a5`
