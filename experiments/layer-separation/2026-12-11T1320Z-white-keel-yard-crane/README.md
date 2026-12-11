# White Keel Yard: hoist silhouette and cable

ES-018 · 13:20 UTC · Tags: external hull, crane, fine tension wires, true alpha, contact alignment, separately baked shadow.

[Source concept](https://github.com/techrote/entsta-maps/tree/d4c2c535bbfa3d2afcb5c8a6b26f1c3a20cc00ce/batches/ongoing-concepts/2026-12-11T1300Z-white-keel-yard), RGB 1672×941, blob `4e15aa33b17e7414382ae316daa03446d3fdb475`. [Transparent donor](crane-donor.rgba.png), 1671×941 and blob `4b92f15fa2d87e7a126b160bc39b52c58b39aed8`. [Compare native source against the estimated fit and raw donor](comparison.jpg) · [Measurements](measurements.json).

The two tension wires and suspended bar remain visible in both matte tests. A sampled interior of the triangle is fully clear (299 of 299 alpha zero); the background witness has two stray alpha-1 pixels out of 45,600. The source's big diagonal cast shadow is absent in the donor. Do not conflate this with an isolated, reusable shadow plate.

The donor scales the crane up and shifts it up and left. A single affine fit to six manually picked shoe, boom and hook landmarks gives 2.77 px RMS residual against those same fit points. This is not independent registration; fine silhouette and foot placement still differ. The fit is shown on mattes, not over the baked original crane. Next, inpaint just the crane/shadow patch against the actual ceramic paving, preserving its cracks and landing cues, and verify removal or local overlay with independent anchors before trying any swap. This is not a complete layered scene or runtime proof.

To reproduce the diagnostics, run `python check.py original.png crane-donor.rgba.png output-dir` with Pillow and NumPy.

## Exact ImageGen prompt

```
Isolate ONLY the lower-left folding maintenance crane as one true transparent RGBA PNG sprite from the supplied ENTROPY STATION White Keel Yard reference. Keep the full original wide landscape frame and absolute location/scale, same low-left established ground contacts. Retain all visible crane hardware: near and far stabilizer feet and yellow shoes, worn pale steel body, diagonal hydraulic strut, black hoses, arm and hook assembly, the two thin tension wires and small horizontal spreader bar. The triangle inside those wires and gap under the arm are literal alpha-zero openings. Remove the cast shadow completely (it belongs to a separate render pass), remove the free cable lying on the floor left of the stabilizers, remove all pale ceramic paving, rail, platform, sky, backgrounds and other props. Crane is not a new design; do not move its shoes, redraw the hook, enlarge, crop, rotate, add depth blur, render a background or use a painted checkerboard. Tight, useful antialiased edges; no full-frame haze.
```
