# Bismuth Cradle east rim bridge · held
[Native test tile](trial-east.png) · [overview](overview.jpg) · [native seam comparison](native-comparison.jpg), control above trial · [set manifest](set.json). Broadside adjacent test only. Same origin (+1774,0), same 1774×887 native scale. Parent and previous east tile remain immutable.

One local ImageGen repair tested. It removes the obvious doubled rim in its own crop, but bends the parent portion of the curved rail downward. Taking only the edited eastern part as intended therefore leaves a large break in the lip right at the join. The early strip’s mean RGB error improves (44.68→30.55 for y=[457,530)), and the lower-edge mean drops 36.33→29.87, but visible geometry continuity is worse at the main anchor. **Do not select this variant over the 16:08 draft.** A metric decline alone cannot validate a join. Next pin the parent lip's actual out-of-crop continuation using an authored anchor or ask for a deliberate pier break, not a smoothed curve that needs repainting west. Upper spars still unmatched. No runtime, physics or seamless admission.

The only generated input was a gapless native crop: west x1454–1773, east x0–539, shared y457–886. Input blob `3d3276bc551782bddeaad22e3df90ac4808493c7`. Donor was returned at 1774×887, reduced to the exact 860×430 crop solely for the measured trial. [Script](trial.py) copies and feathers only east x=[0,250), y=[457,887), resulting in 99,605 changed pixels. Flight y=[180,445) untouched, first-column mean .5283 unchanged. No whole-tile displacement. Tags: Bismuth Cradle, repair trial, first-hit seam check, false-positive mean improvement.

## Exact generation request
```
Strictly use this exact 860x430 orthographic side-on section as a local seam repair geometry guide. Output a broad 2:1 picture of the exact same crop and don’t zoom or pan. The left 320 pixels are protected visual anchors and must not be redesigned. At seam x=320 the two metal rims erroneously cross into a double hump. In the right-hand side only, give the central existing rising dark jade structural rim a single rounded crest, then connect its fine copper lip to the existing falling right-hand retaining brake as one uninterrupted curve within x=320 to 530. Match fine parts with world scale; no extra rails or new parallel rim. Maintain empty black space above the ore and fix the 11px step low at left seam. Everything x>530 and below the rim should be as close to the original copper pipes, base and ore palette as possible. Use near black above; no effects, no letters, no annotations, no guide ruler. This is a subtle mechanical art repair, not redesign. Preserve y geometry and same exact crop composition.
```

## Git blobs
- [trial-east.png](trial-east.png): `ea9af39b31ac6ed95203991cc88f3d9cbadc1641`.
- [donor.png](donor.png): `2e419118449a502017fcdafd9be1854228af1b30`.
- [native-comparison.jpg](native-comparison.jpg): `c6a1c90549860c083c88e3896f5fe5818ece2767`.
- [overview.jpg](overview.jpg): `b7fb12192be37f426abe42925913ce4f71ce579b`.
