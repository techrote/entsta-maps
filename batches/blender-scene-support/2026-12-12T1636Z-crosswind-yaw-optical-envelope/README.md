# Crosswind · violet fill is not the highlight limiter

Use the exact [whole-scene foil-linked variant](https://github.com/techrote/entsta-maps/commit/9286145caec36b6a5c899d8a343996f4dd1b2966), Blender blob `d640077d632e4124858f16c179daca7c3afaa394`. In scratch rotate the broadside camera about station world Z at −36/−18/0/+18/+36° without changing lens, distance or camera roll relative to the world orbit. In each matched pair lower only the linked violet fill from 850 W to 552.5 W; keep turquoise, material, cameras per pair and exposure intact. CPU Cycles 4.3.2, 520×315, 20 samples, fixed seed 25.

[Matched sheet](yaw-study.jpg) shows original fill top, dimmed bottom, five left-to-right yaw positions. True transparent edge/holes preserved: every pair has zero alpha changes. The separately rendered foil witness shows the dim reduces mean RGB by roughly 1.9–3.1 levels, but **does not lower the 95th-percentile RGB peak at any angle** (242→248 across the positive yaw arc). Near-clipping foil cells (peak ≥250) go from 26 at −36° to 305 at +18° in the control, and from 25 to 300 with the dimmed fill. These are discrete static witnesses, not a verified motion or flicker test.

Keep the existing linked fill preset; do not dim the violet wing as a highlight fix. Next use the bright +18° view to A/B the hard copper light or silvery return, one at a time, then assess time continuity with an interpolated camera if needed. Composition note: both negative yaw thumbnails trim a wingtip, so preserve the base broadside for editorial framing and use the front positive yaw only as an optical alternate. No source edits or exported shader claim.

[Render probe](yaw.py) · [metrics](qc.json) · [comparison script](read_sweep.py).
