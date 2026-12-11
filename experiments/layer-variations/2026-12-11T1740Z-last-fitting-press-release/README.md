# The Last Fitting · raised press shoe

11 December 2026 · 17:40 UTC slot · Bounded fixed-camera pose comparison.

[Near-contact, raw donor and bounded release](comparison.jpg) · [QA](qa.json)

**Tags:** orbital workshop · bellows · moving shoe · dwell pose · textile · patch-local reconstruction.

[Source room](https://github.com/techrote/entsta-maps/blob/740fc2f09578201121545f15ed61fd839829b2f8/batches/ongoing-concepts/2026-12-11T1710Z-last-fitting/the-last-fitting.png): 1536 × 1024 RGB, blob `1644c94caeee51c40e76edd00ad586854de862fa`. Reference crop (730,275)–(1115,603), 385 × 328. Local donor only; no pre-existing separated press stack. Native crop is retained on [released-crop.png](released-crop.png) with the patch already applied for paste at (730,275).

The fixed iron frame and top fitting anchor the retracted red pleats; the bronze shoe leaves about forty native pixels of visible air above the garment. The donor redraws sleeve, brass and bolts if used whole. The retained region changes 22,282 pixels inside native crop bounds (91,98)–(236,260), zero outside the mask; lower garment rows and the right upright are unchanged. Outer feather mean change 0.217/255. The immediate contact rim of the sleeve sits adjacent to the feather and has not been separately recovered/registered. The bellows appears slightly narrower in release, so these are two credible static readings, not mechanically matched geometry or an intermediate animation.

**Next:** Separate bellows and shoe against one neutral plaster backing, align axis and top fitting with independent witnesses, and carry garment contact shadow as a dependent local state. Until then use a discrete pose comparison; never claim physical travel or a functioning press.

- [donor.png](donor.png) · `7bd3c9ed34ae0c45382deb15e9615ea9e7d646ba`
- [released-crop.png](released-crop.png) · `1396b23ef88a4830d18ea9c40da48a73c414d586`
- [local-mask.png](local-mask.png) · `b45fc5ef3fea2ae352920b1606e87261473f31ff`
- [comparison.jpg](comparison.jpg) · `c74ff3b7ce2bc5fe283262cb385808c16559fc2e`
- [qa.json](qa.json) · `6cad238aecc76d8ac3c4a4199a106e479bf3c31f`
- [apply.py](apply.py) · `25fe301ee90e539c451ac2131a9f335398ae6a86`

Reproduce with `python apply.py crop.png donor.png` after cropping the pinned source.

<details>
<summary>Exact ImageGen prompt</summary>

Use this exact close-up crop. Change only the vertical red bellows and its bronze circular pressing shoe into the same machine's RAISED RELEASE pose. Keep the top fitting and fixed dark iron C-frame motionless and identical. Shorten the red pleated cylinder by about one third upward, bottom edge and bronze shoe lift together straight up with unchanged diameter, axis and ordinary perspective. Leave a visible ~40-pixel physical daylight gap between the bottom of the shoe and the patchwork sleeve in this supplied 385×328 crop. Fill the gap by continuing the plain warm plaster behind it. Leave sleeve silhouette, folds, stance, bench and all metal outside moving group exactly unchanged. Fixed top join starts near y=101 and the shoe once ended near y=257; new bronze bottom near y=215, sleeve top near y=256. Keep no movement or shape changes elsewhere and no new machine components. Same camera, fixed framing, same old muted red finish, realistic unlabelled close-up with no cropping change or annotations.

</details>
