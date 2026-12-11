# The Quiet Seam · secondary inspection iris

11 December 2026 · 18:40 UTC slot · Fixed-view alternative **backing**, not a changed door leaf.

[Before and after](before-after.jpg) · [QA](qa.json) · [Parent recess and alignment evidence](https://github.com/techrote/entsta-maps/tree/bb60dbc17a0980723a29cf917c89db50f5112a3d/experiments/backing-recovery/2026-12-11T1830Z-quiet-seam-recess). Input recess blob `60360a09ac015d705759146e57d7fcdb03c18115`; original aperture mask `b9ed80353a4714a11e84d8afde3f9f84582e656b`; original room is 1672×941 at dbf3671e312996cd4aacc28fdffe649cb63c393c.

**Tags:** backing swap · mechanical archaeology · inspection port · fixed view · contained patch · no visible route.

A closed, four-bladed inspection iris distinguishes a service destination from an empty recess without implying a walkable exit. The ImageGen donor is 1152×1366 RGB; the retained variant is 328×389 at room origin (882,323), feathered around crop-local (164,192). Measured **10,175 pixels** change. There are **zero** changes outside the patch or outside the opaque core of the parent aperture, and **zero** floor/threshold changes. The raw donor itself is not interchangeable. Floating green door layer, roller occlusion and brass handle alignment were not changed; use the new backing only behind those layers. The tiny iris can read as a decorative plate at far game scale, so classify as a close-up/detail candidate or test a cursor/inspect affordance separately before making it a puzzle dependency.

Run `python apply.py` with the pinned `recess-crop.png` and `recess-mask.png` saved as `backing.png` and `parent-mask.png`, respectively. Only a closed variant exists. Next useful test: independently toggle backing while the near leaf is present/absent and confirm covered change stays invisible. No hinge, aperture motion, passage, runtime, or depth calibration has been tested.

- [donor.png](donor.png) · `33b5ab6fcfc19b031ae95d6a1f353ad5f510d87e`
- [iris-on-backing.png](iris-on-backing.png) · `76539d5002358a89c50a2efca09c59be1d7c7bfe`
- [iris-mask.png](iris-mask.png) · `9198d3f6facd2db4096b20502e7da9df9c195c5b`
- [before-after.jpg](before-after.jpg) · `0b53effc4acd9214a34558e0b5115ae55181b8db`
- [qa.json](qa.json) · `b7a6be731e951c79122e525f4c01b7b7d1c9f315`
- [apply.py](apply.py) · `8721dcd772ff32b9def43c547b9b01f2cb2af40c`

<details><summary>Exact ImageGen prompt</summary>

Edit this exact 328×389 fixed-camera recess crop. Change ONLY the flat shadowed back wall in the central area x=101–226 and y=105–289 into a deep-set, CLOSED secondary inspection iris. It is small, about 94 pixels in diameter at center (164,204), an old iron circular seat with four interlocked dull pewter blades meeting in the middle, a thin hard edge and four chunky shadowed recess screws around the circular seat. Subtle dusty faded ochre around only the seat lip, no glow. It should read shut at a thumbnail; no center hole. Make it feel inset into the already existing deep wall, not floating, not in the plane of the foreground door. Keep the dark muted blue tone of all wall outside the seat, and keep the dark horizontal floor lip exactly as before. Do not change any fore-edge, jamb, closure housing, rollers, cream trim, floor, camera angle or projection, and do not reinstall the green door or add lights, labels, symbols, visible outer pipes, panel framing or people. Preserve the entire crop's composition, exact aspect, frame and boundaries. This is a localized two-state game backing variant, not a redraw.

</details>
