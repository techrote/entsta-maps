# Split-Reel Coupler: broken-tip registration study

**Draft reference for the next mesh pass.** [Matched 2× crop](tail-comparison.png) · [measurements](tail-measurements.json) · [reproduction script](tail-study.py).

The concept reads as a substantial torn shell with an asymmetric lip. The model reads as an open truss that ends in four clean prongs. In the existing 1350×675 authoring fit, the x=1190–1219 cross-sections retain a median 66.5 covered pixels per column in the concept, against 14.0 in the render (alpha ≥40). The last supported x is 1268 vs 1245. In x=1075–1124, before the break, coverage is already 49 vs 30. Reproducing only the longest prong would not fix the missing shell mass.

Suggested first mesh pass: add a short split sleeve around the existing terminal collar; keep one longer curling upper lip and a thicker, shorter lower peeled sheet. Put the new coverage primarily between x=1190 and 1220, preserving the open middle of the mouth rather than drawing a solid cap. Keep the undamaged boom, collar attachment and ring assembly fixed for this pass; add the upstream sheet/liner in a separate pass only if it helps the silhouette. Compare at the existing nadir camera and inspect the open mouth obliquely before publishing.

The concept was area-resampled to the existing render dimensions without local registration, then both alpha plates were measured in the same rectangular crop. The 2D alpha difference is a silhouette and layering target, not a surface measurement or a collision proxy. Side and underside form remain inferred. No source or model was changed.

- Concept: [b074df93](https://github.com/techrote/entsta-maps/commit/b074df93004209c89b65451c266146fb79eef212), PNG blob `7920e4f3b529f71401665fb2626560caf2bba0eb`.
- [Editable study and nadir](https://github.com/techrote/entsta-maps/tree/54457303500b457f6a4af77bd77c1b7f2848e25c/batches/top-down-blender/2026-12-12T1812Z-split-reel-coupler), model blob `5279cd83464758a195f66efcfbb59e9af81f92f6`, nadir blob `7b6f7fcaf5281baa2d3b84d337162633dd0dbc0f`.
- Reproduce with `python tail-study.py concept.png nadir.png out` (Pillow and NumPy). Preview `8912a4fcc61095c7b1eb30ffa546ff7137d4599a`, measurements `760d2bbfa11f63029ac4f734ee5a2655532929aa`.
