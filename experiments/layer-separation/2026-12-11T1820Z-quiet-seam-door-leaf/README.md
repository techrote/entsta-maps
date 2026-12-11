# The Quiet Seam · removable door leaf

11 December 2026 · 18:20 UTC slot · One fixed-view RGBA separation, not a complete layer stack.

[Comparison: original | checker preview | overlay on original](comparison.jpg) · [Measured QA](qa.json). [Pinned source plate](https://github.com/techrote/entsta-maps/blob/dbf3671e312996cd4aacc28fdffe649cb63c393c/batches/ongoing-concepts/2026-12-11T1810Z-quiet-seam/the-quiet-seam.png) is 1672 × 941 PNG, blob `1d8c141e84896c816fb173f8789e1ae80f8d2874`. ImageGen used the exact crop (882,323)–(1210,712), not a recreation of the surrounding room.

**Tags:** true alpha · pressure door · fixed camera · opaque leaf · brass handle · needs registration · needs backing.

The raw sprite is 724 × 2172 and not registered: it grew and recentered the object. `align.py` trims weak alpha haze, snaps the nearly opaque interior to opaque, and fits the active shape to original crop bounds (56,34)–(280,365), leaving the fixed jamb/rollers outside. The result is a 1672 × 941 straight-alpha plate with **1,500,275 transparent pixels, 1,072 partially covered edges and 72,005 opaque pixels**. Checker only appears in the JPG diagnostic, never in the RGBA file. The right panel overlays the isolated donor on the baked original with zero changes outside the supplied alpha. It is not a layered reconstruction: fitted interior differs by 12.23 RGB levels mean absolute, and two brass-handle witness centroids shift **7.57 and 8.52 px**. No pixel-exact swap or mechanical motion claim.

**Next:** Reuse source colour and manually register the leaf edge and brass grip for identity; generate only the exposed jamb recess under the existing leaf and separate the contact shadow. Prove exact swaps at the original pose and check where the slab can actually retract before any lifted-state art. No runtime, collision, calibrated depth, parallax or airtightness qualification.

- [leaf-native.png](leaf-native.png) · `92fff059170ebeb7e1dd09a2100e3da84a3770cb`
- [door-layer.png](door-layer.png) · `da4160cbaff923aa19ae13ba8d6bf2a6fd5e8f24`
- [comparison.jpg](comparison.jpg) · `da25533fc43932e1690d6518279d16f41133878a`
- [qa.json](qa.json) · `626d4fadbba51e303a7cd66a979d3a9f31e6cb12`
- [align.py](align.py) · `57afb57e662c43c591f6988adc519591ada00dfb`

To reproduce the fit, place the pinned source at `source.png` alongside `leaf-native.png` and run `python align.py .` with Pillow and NumPy.

<details><summary>Exact ImageGen instruction</summary>

Extract the one movable object from this exact cropped image: only the dark forest-green flat rounded-corner pressure door LEAF and its attached gold vertical pull handle. Make a true RGBA sprite with transparent pixels outside that green steel leaf, keeping the exact composition, relative position, scale, silhouette, width/height and grain, no movement or redesign. The green leaf is at x≈56–280, y≈34–366 in this 328×389 source crop: leave all surrounding pixels at alpha 0, including the pale steel jamb, cream frame, bolts, overhead rollers, wall and threshold. Preserve its nearly square lower corners and round upper corners; no side shadows or background. Gold handle belongs to the solid leaf, with the original narrow grip and two round joints. The leaf is entirely opaque inside. Antialias only the cut perimeter. Nothing else in frame, no added glow, checkerboard pattern, replacement backdrop, margins added or typography.

</details>
