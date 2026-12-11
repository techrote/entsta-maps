# The Quiet Seam · iris backing / door cover order test

11 December 2026 · 18:50 UTC slot · Source-pinned offline fixed-view comparison.

[Four states](four-states.jpg) (top: no leaf; bottom: leaf fitted; left: plain recess; right: iris) · [Half-size legibility and intentional wrong order](small-viewport-and-negative.jpg) · [QA](qa.json).

**Inputs:** [recess crop](https://github.com/techrote/entsta-maps/tree/bb60dbc17a0980723a29cf917c89db50f5112a3d/experiments/backing-recovery/2026-12-11T1830Z-quiet-seam-recess), RGB 328×389, blob `60360a09ac015d705759146e57d7fcdb03c18115`; [iris backing and mask](https://github.com/techrote/entsta-maps/tree/bab2b969ffd1c288411c01dbfee98bbc5134e031/experiments/layer-variations/2026-12-11T1840Z-quiet-seam-inspection-iris), blobs `76539d5002358a89c50a2efca09c59be1d7c7bfe` and `9198d3f6facd2db4096b20502e7da9df9c195c5b`; [straight-alpha 1672×941 leaf](https://github.com/techrote/entsta-maps/tree/26a555e0c8288dedee9434e8ff74749a37d9cc29/experiments/layer-separation/2026-12-11T1820Z-quiet-seam-door-leaf), blob `da4160cbaff923aa19ae13ba8d6bf2a6fd5e8f24`, cropped at room (882,323). Exact pinned ImageGen prompts are in those upstream READMEs; no new generation or repaint was needed for this test.

**PASS under fixed framing:** Choose one complete backing first, then draw the leaf once if present. With the leaf absent, 10,175 RGB pixels change and zero outside the patch. All changed pixels lie under alpha 255 when the leaf is fitted: **zero covered pixels change** at both native and half-size 164×195, including after seven repeat state renders. Putting the backing patch in front instead changes 10,707 pixels and creates an obviously false hole in the green panel. The iris is still visible in the close crop at half-size; it is small in the full room and hasn't been tested as a gameplay affordance.

**Not qualified:** This demonstrates an independent backing toggle and discrete cover removal, not a moving door, registered replacement of the original handle, independently layered shadows, animated depth, pressure behavior or runtime. Upper rollers still need their own foreground occluder before motion.

- [four-states.jpg](four-states.jpg) · `cac08bfc6c3587953ff8e61235933b460c83db09`
- [small-viewport-and-negative.jpg](small-viewport-and-negative.jpg) · `bda76d6adf8fcc686b174b9231c98c90cd18f148`
- [qa.json](qa.json) · `bfcc15384cbcdb7a401cd1c1c043313a40bb5611`
- [validate.py](validate.py) · `adc4ef5c9d986657fe296999f73880c06c68a6ee`

Run `python validate.py` on the pinned inputs named `recess.png`, `iris.png`, `iris-mask.png` and `leaf.png` using Pillow, NumPy and Git.
