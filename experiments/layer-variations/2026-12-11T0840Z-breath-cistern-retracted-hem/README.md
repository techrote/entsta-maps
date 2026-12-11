# The Breath Cistern · Retracted hem

08:40 UTC · ES-013 · pressure membrane, local silhouette, foreground occlusion, fixed architectural witnesses.

[![Source, raw donor and bounded retraction, with matched crops](comparison.jpg)](comparison.jpg)

The central torn tip recedes into a fold rather than floating separately. It leaves a slightly wider dark opening without touching the stair approach. The bounded version keeps the nearby right scallop closer to the source than the unbounded redraw. On the close-up, the right edge of the edit still has a small soft transition into the original drape. This is a still comparison, not an independently swappable transparent membrane.

[Original plate](https://github.com/techrote/entsta-maps/blob/598800d459bdf12d1296c31090cfaff414a804aa/batches/ongoing-concepts/2026-12-11T0800Z-breath-cistern/es-013-the-breath-cistern.png) · `1a6a284befced3a431f6ebadcaf2a28e76cc3a30`. [Earlier transparent flap](https://github.com/techrote/entsta-maps/tree/7563030e5b53be4b0fe65b8e9f9f33ecc64bd590/experiments/layer-separation/2026-12-11T0820Z-breath-cistern-membrane) · `9726b2bfb67956f2506314cb0d74a55b6e9ecccf`. This run uses the original composite, not the earlier detached flap. Both source and the unmodified donor are 1536 × 1024 RGB.

- [retracted-hem-donor.png](retracted-hem-donor.png) · `8855bd42e13c0ce1b4cda66ca24a65dfb27bde75`
- [comparison.jpg](comparison.jpg) · `ca5b966a7aacc59865630c87cb02eb1248ca78f3`
- [mask-and-metrics.json](mask-and-metrics.json) · `31fd3292123a493a20eaa4e2edb9de08decb5cc2`

**QA:** The raw donor changes 1,508,934 pixels outside the source-space mask (mean absolute channel error 3.98/255). The diagnostic preview uses an 8 px inward feather at zero offset. Before JPEG export it changes 28,027 pixels inside the mask and zero outside. The defined upper canopy, stair rail, ladder and basin glint rectangles are all pixel-exact. The donor is opaque; no transmittance, motion, collision or pressure state has been qualified.

**Next:** for a genuine two-state layer, match a common backing behind the union of the original and retracted silhouettes. Author and check both alpha plates against the same upper join. Keep the detached RGBA scrap as a separate asset rather than substituting it for either hem state.

## Exact ImageGen prompt

```
Edit this exact 1536×1024 still only along the CENTRAL ragged membrane hem. The small pendant triangular tongue at about (878,525), under the first big central scallop, has been drawn back into the existing overlapping fabric by a short nearly invisible fastening. Shorten its hanging silhouette by about 60 pixels and bunch the same frayed material into a shallow horizontal fold under the same parent membrane. Do not create a separate sheet or a full new hem. The revealed dark chamber under that one tongue must continue the original muted black surface without new highlights. Keep the rest of the canopy, stitched seams above y=360, neighboring hanging points, left handrail and stairs, right ladder, railings, alcoves and green waterline unchanged. Original framing and size. No lettering, split panel, or UI.
```
