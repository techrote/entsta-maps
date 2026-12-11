# The Last Fitting · discrete press swap

11 December 2026 · 19:50 UTC slot · Fixed-view layer validation.

[Same-camera comparison](comparison.jpg) · [RGBA replacement](released-replacement.png) · [QA](qa.json)

**Tags:** orbital workshop · fixed camera · texture preservation · discrete state · point-and-click prop · bellows.

Inputs: [1536 × 1024 original room](https://github.com/techrote/entsta-maps/blob/740fc2f09578201121545f15ed61fd839829b2f8/batches/ongoing-concepts/2026-12-11T1710Z-last-fitting/the-last-fitting.png), blob `1644c94caeee51c40e76edd00ad586854de862fa`; [raised press study and exact ImageGen prompt](https://github.com/techrote/entsta-maps/tree/f3444f32bd0faa855bf49df677c2a8a22b5f9a86/experiments/layer-variations/2026-12-11T1740Z-last-fitting-press-release), crop `1396b23ef88a4830d18ea9c40da48a73c414d586` and mask `b45fc5ef3fea2ae352920b1606e87261473f31ff`. No new ImageGen call; the existing donor sufficed.

**Use:** when released, put the 385 × 328 replacement at integer origin **(730, 275)** over the exact source room at original scale with no filtering. When closed, hide it. These are replacement pixels, not a press cutout. The earlier feather is baked into the RGB, so the PNG deliberately uses binary alpha: **22,282 opaque / 103,998 transparent pixels**. The composite reproduces the existing aligned release exactly, with no changes outside its original mask. The bolt, upright and lower textile witness rectangles match pixel-for-pixel. Reapplying the original feather as alpha produced **5,923 mismatched pixels**.

The bronze shoe lifts from the sleeve and the static frame reads continuously. The released bellows is narrower and the sleeve-contact shadow is not independent. Use a fixed-camera switch only; independent press movement, animated shadows, continuous transitions, and parallax were not qualified. Next: same-axis press cutouts against shared neutral plaster, with a separate contact shadow.

Output blobs: RGBA `f80aa06240de44166cf28a77afe4a1f4db062205`, JPEG `d74f11e512dd384ec10b40818671f7925ada84d1`, JSON `8a904e5e5b7153b7d14b682e4d1d29553813675c`, validator `24472b9c2dbdd8f0626e29c6e6a5cabcb6d94c54`. Reproduce with `python validate.py INPUTS OUTPUTS` (Pillow, NumPy) using source.png, released-crop.png, and local-mask.png.
