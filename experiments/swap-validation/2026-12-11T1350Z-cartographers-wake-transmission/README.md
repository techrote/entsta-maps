# Cartographer’s Wake: closed, clear and translucent controls

ES-017 · 13:50 UTC · Tags: cutout, partial opacity, fixed-view swap, moving background check, matte QA.

[Comparison](comparison.jpg): hold the foreground fixed and shift a high-contrast bar pattern by 9 px. The ring fully reveals both stripe phases for all three inputs; only the locally registered smoke layer lets the bars move behind its rectangular insert. The bottom row is the black-to-white equivalent backdrop response measured in linear RGB, encoded for viewing. The original amber and raw foggy ImageGen insert are near-opaque controls.

| Witness | Sampled pixels | Linear backdrop difference retained in registered swap |
| --- | ---: | ---: |
| Open ring | 864 | 100% |
| Centre of rectangular insert | 667 | 49.8–53.7% |
| Solid hub | 220 | 1.18–1.57% |

The raw ImageGen donor passes only 0.78–1.18% through its insert despite a painted smoked appearance. The selected version preserves all pixels outside the 48×42 inset. This measures digital source-over coverage on the separated instrument, **not** real glass transmission, refraction, in-scene alignment or playable parallax.

### Pinned inputs
- [Original isolated tripod](https://github.com/techrote/entsta-maps/blob/887fe9cd196297cae356db1131f7630e5c7dedb6/experiments/layer-separation/2026-12-11T1220Z-cartographers-wake-tripod/tripod-donor.rgba.png), 1754×897, `8ccccda78f67d444e668045a8e801664c0500180`.
- [Raw smoke edit](https://github.com/techrote/entsta-maps/blob/c1eb3f19a6986ef27caedfe8353773a6635a3069/experiments/layer-variations/2026-12-11T1240Z-cartographers-wake-smoke-filter/smoke-donor.rgba.png), 1754×896, `33da54736f75d2c3071cfcdac1fd89dcf716aeb7`.
- [Registered smoke](https://github.com/techrote/entsta-maps/blob/c1eb3f19a6986ef27caedfe8353773a6635a3069/experiments/layer-variations/2026-12-11T1240Z-cartographers-wake-smoke-filter/tripod-smoke.rgba.png), 1754×897, `f3909f88e5da0800d9fdecdd7cdb4ccc686d7430`.

No new generation; exact prompt accompanies the [previous study](https://github.com/techrote/entsta-maps/blob/c1eb3f19a6986ef27caedfe8353773a6635a3069/experiments/layer-variations/2026-12-11T1240Z-cartographers-wake-smoke-filter/README.md). Reproduce with `python verify.py original.png raw-donor.png registered.png output-dir` using Pillow and NumPy. See [regional measurements and bounds](measurements.json). Next prove foot placement and a recovered local backing in the native 1752×897 scene before reusing this optical fixture in motion.
