# Crosswind Anchorage · warm-return light option

Complete editable scene variant, loosely based on [Heliograph Wreckfold](https://github.com/techrote/entsta-maps/blob/3d78f01778af8c26c6e39154b2cef96164e08c32/batches/top-down-concepts/2026-12-12T0330Z-heliograph-wreckfold/the-heliograph-wreckfold.png) and [Counterfoil Anchorage](https://github.com/techrote/entsta-maps/tree/4c3abd3bee37bdb6651acd977c4d9d100ce5e418/batches/top-down-adjacent/2026-12-12T0446Z-counterfoil-anchorage). The fork retains the [linked-fill donor](https://github.com/techrote/entsta-maps/commit/9286145caec36b6a5c899d8a343996f4dd1b2966) `.blend` blob `d640077d632e4124858f16c179daca7c3afaa394`. The [support A/B](https://github.com/techrote/entsta-maps/commit/1298db09339693c1ce29786028cc4d2537feac32) showed less violet power did not cut the bright tail at five yaw poses. This pass varies one other setting: the 700 W aperture lamp's linear RGB (0.12, 0.69, 1.0) to (0.516, 0.5415, 0.6085), using a 45% mix toward copper without changing power or receiver links. Violet settings unchanged.

![Broadside warm fill](broadside-warm-return.png)

[Port watch camera](port-warm-return.png) · [Isolated foil alpha witness](broadside-foil.png) · [Four-way comparison](comparison.jpg), columns original/silvery/full copper/warm return, rows +18° yaw/broadside/port. Native render 520×315 straight RGBA, film transparent, camera-specific origin (0,0). The separate foil image is the same broadside registration with structural receivers hidden, a measurement witness not a straight replacement composite. Large foil, central coupler and dark approach remain in place; the port angle makes it clear the two wings and distant walkway are separate in depth. Warm return preserves a faint cool-to-warm shift without the uniformly cream highlight of the full copper alternative.

| View | Partial foil p95 brightest channel | Nearly white texels | Mean nonfoil structure delta |
|---|---:|---:|---:|
| +18° | 248 → 241 | 59 → 73 | 0.78 / 255 |
| Broadside | 247 → 241 | 232 → 245 | 0.87 / 255 |
| Port | 245 → 239 | 1 → 19 | 0.65 / 255 |

Max code drops from 255 to 250/251/251. Nearly white means all channels ≥235; lower peak is **not** fewer nearly white texels. Use the fair comparison script and `qc.json` for all 12 renders. Alpha byte-identical in all variants vs corresponding controls. Fixed samples require isolated foil alpha zero and base alpha ≥250; partial samples use isolated alpha 24–235 matching base alpha. Headless reopen checked the 110 noncamera transforms, all 3 cameras present, collection separation/receiver links, and no external file images. Pin original as default; this optional camera-lighting variant is not rollout, live angular shader, motion, collision, or physically calibrated optics. Next try keyed incidence in the actual foil material only if the objective is changing colour with motion rather than softening the bright tail.

## Git blobs
- [crosswind-warm-return.blend](crosswind-warm-return.blend): `4a09712a96352c578ed06ad71c2514134eec9e9d`.
- [broadside-warm-return.png](broadside-warm-return.png): `b04445efa4bce852194f20e758153989b62dc881`.
- [port-warm-return.png](port-warm-return.png): `8f14936ac780ee05ff46c2453bd926581cb316d8`.
- [broadside-foil.png](broadside-foil.png): `8fd6e47ea10914da772cb9ce6213c3596a7b5012`.
- [comparison.jpg](comparison.jpg): `776a68917f95abb7cb401f67dc1b8bb76962b10c`.
