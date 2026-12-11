# The Second Sitting · handle state

11 December 2026 · 15:40 UTC slot · Fixed-view layer variant.

[Before/after and grip detail](comparison.jpg) · [Rendered-difference measurements](qa.json)

**Tags:** orbital interior · interactive affordance · lid · registered canvas · common alpha · opaque prop · patch-local colour.

The small D-ring gives a player a specific thing to grasp or inspect without adding text, bright colour or a manual UI icon. Same lid pose and cutout coverage; not a movement or closed-state demonstration. The ring opening shows paint, not the floor underneath the lid. The little shadow of the grip is on the lid; this does not restore the floor shadow of the entire lid.

**Inputs:** [lid cutout](https://github.com/techrote/entsta-maps/tree/8e6fc2cc1cca0d4b46f30a4704f04957b73ecd4d/experiments/layer-separation/2026-12-11T1520Z-second-sitting-hatch), blob `7bdb3c7df5599621b464ddeb13edc7fb90ceb20a`, 1536 × 1024 RGBA; [backing crop](https://github.com/techrote/entsta-maps/tree/773952ef9f641764fb5b98703342d445a4ea1baa/experiments/backing-recovery/2026-12-11T1530Z-second-sitting-hatch-off), blob `48fd94909bb435502ed9012ba918515e730d16fc`, 380 × 400 RGB at (825,380). The exact image reference is the cutout composited on that crop.

The 1222 × 1287 built-in ImageGen donor redraws some existing texture when used whole. Retained only the grip, contact and nearby paint through a feathered region inside opaque fill. The 1536 × 1024 output keeps every alpha sample, and the composite changes only 4,879 pixels in native xyxy (1029,529)–(1112,601), no changes where the patch mask is zero. The edge strip changes 0.093/255 RGB mean absolute difference. The before/after comparison shows a coherent grip under warm light, not improved hinge alignment or a production seam repair.

**Next:** Display the base, lid and lid-with-grip against the same well with an authored hotspot; check readability at reduced viewport sizes. If the handle itself must articulate later, split handle, mounting plate and contact shadow rather than animating this baked colour patch. No game change or new control/configuration.

- [donor.png](donor.png) · `9ffb226f97c40543fbbb0a161f5d2fa9abc77643`
- [lid-with-handle.png](lid-with-handle.png) · `5c4fff74a0fc19331c46ed4a6483b37891812f6d`
- [handle-mask.png](handle-mask.png) · `59899dd6e7a9d66c08d0dc490880fa8cd4496c24`
- [comparison.jpg](comparison.jpg) · `a7e3245a4759c5330ac030e77397606372a9f1d3`
- [qa.json](qa.json) · `c4da43b0711a73a959df7e216e2fe45f5eac9a2e`
- [apply.py](apply.py) · `c7d5238798e369dce5b73cb1fdef2494dd1e2760`

To reproduce: download the pinned lid as lid.png, recovered crop as backing.png and the donor; run `python apply.py lid.png backing.png donor.png .`.

<details>
<summary>Exact ImageGen prompt</summary>

Edit this exact orbital galley crop. Same camera, framing, lid pose, background, colour and texture. Add one subtle, small raised folding D-ring handle for lifting the maroon service lid. Place the entire handle, mounting plate, and its short soft local shadow inside the lid face, near native source crop x=240 and y=185 (centre right of frame, but NOT near the two right-hand hinges). Design it around a horizontal dark oxidised nickel two-screw base with a round-cornered upright oval grip and a clearly visible opening through to the maroon paint, readable and usable, compact enough to cover less than a fifth of the width of the entire lid. Place its contact feet on the paint, cast its short shadow down and slightly right onto the red lid only, and use local worn nickel highlights so it reads as the one graspable thing. Keep everything else literally unchanged, including well, pipes, burgundy silhouette, cream floor, original two hinge mounts, exact frame edges and no crop zoom. No text, arrows, lights, graphic outlines or handles on anything else.

</details>
