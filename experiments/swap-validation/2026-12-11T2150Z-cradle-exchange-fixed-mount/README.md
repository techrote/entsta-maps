# Cradle Exchange · guarded fixed mount

11 December 2026 · 21:50 UTC slot · **Tags:** isolated toggle · fixed rim · stationary pegs · shared alpha · native crop · no parallax.

[Six-panel proof](comparison.jpg) rows: bare backing, unguarded cloth, guarded cloth; repaired cloth, dark matte, light matte. [QA and fingerprints](qa.json).

- [Normal cloth](https://github.com/techrote/entsta-maps/blob/283351bf2aa43066604bf032ed4271b138076358/experiments/layer-separation/2026-12-11T2120Z-cradle-exchange-screen/screen-crop.rgba.png), `405934277b46bd81ff3e4a9e686da28792dcbbf0`.
- [Repaired cloth](https://github.com/techrote/entsta-maps/blob/4255b7c17d742ef89388b15cf0a5db7799c99b56/experiments/layer-variations/2026-12-11T2140Z-cradle-exchange-stitch/repaired-screen.rgba.png), `15fa0e88a5c6562da47791dd45896e4e855802fa`.
- [Bare backing and traced boundary](https://github.com/techrote/entsta-maps/tree/f115bf02594beab0486a7da83e3b39fa5a81add4/experiments/backing-recovery/2026-12-11T2130Z-cradle-exchange-screen-off), respectively `2bc831beb7c629a19f3ea16d42f8b2d81e11469e`, `d6b72c030e6bb3c2c4d0696f727003443583432b`. All inputs 408×454; crop origin (86,382).

No new ImageGen: covered-pixel isolation is the experimental variable. Intersect the same cloth alpha with the existing soft coverage mask. The unguarded composite leaks over 353 protected pixels; after guarding, neither on-state changes any pixel outside nonzero coverage. All seven fixed peg/rim/floor witnesses and the zero-alpha brass loop opening survive. Repair changes 3,485 RGB pixels inside opaque cloth only. Switch off/on by drawing neither/one over the same backing; switch ordinary/repaired with one sprite and one fixed alpha.

A blue-grey sliver remains along the lower edge, so this is a fixed-angle toggle preview, not registration of the original hem to the rim or qualification of real peg/cloth kinematics. Do not interpolate its position, use the silhouette as collision, or claim an independently correct moving shadow. Next: explicitly fit the lower edge beneath the fixed ceramic with a tight crop; close-up needed to make the stitch legible.

To reproduce with Pillow and NumPy run `python validate.py` using inputs named `cloth.png`, `repaired.png`, `backing-crop.png`, `coverage.png`.
