# The Quiet Aperture · Reversible yoke removal

10:40 UTC · ES-015 · removal patch, cast shadow, original handrail, fixed-camera layer toggle.

[![Yoke on, bounded yoke off, patch colour and alpha](comparison.jpg)](comparison.jpg)

Toggle [the RGBA patch](yoke-off.rgba.png) over the [unchanged original](https://github.com/techrote/entsta-maps/blob/6c9cf96aaee3d6566ca62675787566393852fcb3/batches/ongoing-concepts/2026-12-11T1000Z-quiet-aperture/es-015-the-quiet-aperture.png) (`b9002a52160a3700402f00602b71f8ab5340455b`) using straight alpha at the exact same pixel origin. With it off, the original yoke and cast shadow are restored exactly. With it on, the deck and copper pipe reappear. The lower-left pane of the comparison shows the masked colour from the donor, not its full frame.

The previous [transparent yoke cutout](https://github.com/techrote/entsta-maps/tree/72c482282beb0d166e1f61534bdd2716cf540eb7/experiments/layer-separation/2026-12-11T1020Z-quiet-aperture-yoke) (`383ad71e31f7f9b98e4042a91d2d2df410dbe8ee`) supplies the silhouette support; a separate hand-marked polygon covers the cast shadow. [The compositor](composite.py) expands and feathers the support, then copies the new donor colour only inside it. All plates are 1774 × 887 at native coordinates.

- [yoke-off.rgba.png](yoke-off.rgba.png) · `bcd57572465e2602cf0a4ffe58b6a2a49f3c1916`
- [comparison.jpg](comparison.jpg) · `2d93a02f7c66a9fc5068107c9ff60a5c6e5579cf`
- [measurements.json](measurements.json) · `ed1e065e4c0d7b9782b4344d3687ad19db30747e`
- [composite.py](composite.py) · `e9832cdc562e2b93c6914b33f23d9d2950716dc7`
- [removal-donor.png](removal-donor.png) · `483292b663b9fd035fe0cdb041616448e0616820`

The visible copper path reconnects, with small local changes to clamps and deck highlights. 115,796 source pixels change; none outside the alpha patch. The hut, planet, central walkway and upper ladder/lamp witness crops stay pixel-exact. Because the shadow reaches the lower image edge, this cannot be offset to create parallax without overscan. This is a subtractive fixed-view art toggle, not a depth layer for actor occlusion or a collision change. A next pass could separate the handrail into its own registered layer and extend the lower deck for independent camera motion.

## Exact ImageGen prompt

```
Localized game-art inpainting, same frame 1774x887. The original is the exact before plate. Remove only the red U-shaped movable calibration yoke and the dark cast shadow it throws onto the lower-left deck. Imagine the yoke was lifted off the deck, exposing worn granite-grey floor tiles and the narrow shadowed bronze copper safety pipe behind it. The pipe enters the hidden left region near (354,660) and exits to the right near (690,699); trace the original slope and thickness straight and continuous, and do not shift any exposed clamp. The diagonal lip of the near deck passes behind the yoke; continue exactly from visible left and right edges. Keep all exposed pixels in the source artwork as close as physically possible, especially ladder, handrail, reflected lights, deck marks, crate, far bowl and orange hut. Tiny charcoal shoe scuffs where it rested are welcome; no dramatic floor changes. No reframe, lighting change, props, people, labels, diagrams or text. Output a single opaque full frame matched to the reference.
```
