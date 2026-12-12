# Inverted Reservoir · tensioned sling state

12 December 2026, 00:40 UTC slot. **Fixed-view near-scenic state**, with no changes to the side-on flight plane. [Native state comparison](state-comparison.png) · [Whole-plate thumbnail](thumbnail.jpg) · [Pixel QA](qa.json).

| Provenance | Registration and Git blob |
|---|---|
| [Original side-on plate](https://github.com/techrote/entsta-maps/blob/477764c2e26ac4e76ab9f5c75b905dda5d7dca01/batches/ongoing-concepts/2026-12-11T2200Z-inverted-reservoir/the-inverted-reservoir.png) | 1774×887 RGB, `2f13655d2b162187318d86c19634a80ec0e6ee8a` |
| [Fitted sling cutout](https://github.com/techrote/entsta-maps/blob/372daddb7235b9a75813e95216bc3dd439d4c1e5/experiments/layer-separation/2026-12-11T2220Z-inverted-reservoir-sling/sling-crop.rgba.png) | 180×220 at (0,650), straight RGBA, `c3bd53e3babca4d6ad1e027855989b18f69eb24d` |
| [Masked backing and original ImageGen donor prompt](https://github.com/techrote/entsta-maps/tree/cac6f434ad8e81e91da30b7c42347d97028735dc/experiments/backing-recovery/2026-12-12T0025Z-reservoir-sling-reveal) | Reveal `1d9d7cc7ea2e35a6a0ef29903068053ad4baa05a`; composited crop `853773875b9fa152dcbade366371761046618231` |
| [Tensioned replacement patch](tensioned-state-patch.rgba.png) | 180×220 at (0,650), straight RGBA, `1a8a1a7fce9b00d95c14640fcb52d18fb52e0c8c` |
| [Warped sling only](tensioned-sling.rgba.png) | Analysis layer at the same registration, `56e034005d8d69ccb13e27122add2af0a6c41d70` |
| [Native witness](state-comparison.png) / [thumbnail](thumbnail.jpg) | `2f408d2ccd843cdcde388beae1cea915bd7386ab` / `ef2f7188e7dbf305f816b1c66457a8c2e520654b` |

**Tags:** near-scenic · fixed anchors · tension state · RGBA patch · side-on · no geometry · preserved backing.

[Exact transform](tension.py): vertically compress the sling below local row 74 to 72.5% using bicubic interpolation in premultiplied RGBA, composite over the existing masked ImageGen backing, and restore the original first 74 rows. Use the discrete replacement patch over the original plate at (0,650); it covers the union of the old reveal and new silhouette. No new generation. 9,380 pixels change inside the 10,493-pixel support; zero change outside. The 50%-alpha sling lower bound moves 36 native pixels upwards (exclusive bounds 206 → 170); attachment placement is unchanged. At crop scale the U remains readable, with slightly more compressed weave at the lower turn and a small contact-edge mismatch; at plate scale both states read as decoration below the left approach, outside the flight corridor.

No world calibration, cast-shadow reconstruction, playback, parallax, collision or game-ready claim. Before any movement, repair the two fabric contacts and commission backing that extends beyond the left crop. Run `python experiments/layer-variations/2026-12-12T0040Z-reservoir-tensioned-sling/tension.py` from the repository root to reproduce.
