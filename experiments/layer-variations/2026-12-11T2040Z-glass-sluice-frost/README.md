# The Glass Sluice · frost through existing apertures

11 December 2026 · 20:40 UTC slot · fixed-view optical-state study.

[Before / after](comparison.jpg) · [Full-frame preview](frost-preview.png) · [RGBA insert](frost-insert.png) · [Measured results and exact output blobs](qa.json).

**Tags:** frost · torn silica · existing apertures · fixed camera · bounded overlay · backing not recovered.

[Original source](https://github.com/techrote/entsta-maps/blob/8e4e6b54c92dafa4c732693715529dae453f9e59/batches/ongoing-concepts/2026-12-11T1900Z-glass-sluice/the-glass-sluice.png) is 1774×887 RGB, Git blob `114efabea64150548087dc6d336d11d2ee3a8a1b`. Built-in ImageGen edited the (72,9)–(377,321) crop from that original; see [exact prompt](prompt.txt) and [1240×1269 donor](frost-donor.png). The donor rendered legible cyan crystals but subtly redrew holes, cracks, and scaffold. Don't swap the whole donor into the scene. The selected 305×312 insert restricts its contribution to hand-traced pane interiors with a soft outer edge and protected holes, over the unchanged baked glass. Run `sh fit.sh <original.png> frost-donor.png` with ImageMagick.

Cold glass separates more clearly from brown support structure without occluding the three principal openings. No source pixels outside the insert's nonzero alpha changed, and each principal opening's centre has zero insert alpha. Near the inner edges, original gold and generated cracks can coexist. This is frost over the fixed-view original, not standalone glass, material transmissivity, a replacement for the previous fitted layer, or verified traversal. Next: obtain a clean backing and register fracture witnesses before trying parallax or independent opacity/colour states.
