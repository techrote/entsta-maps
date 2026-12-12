# Inverted Reservoir · backing below the near sling

12 December 2026 · 00:25 UTC slot. **Bounded, fixed-view backing study.** [Crop witness: source / backing / fitted recomposite](source-reveal-fitted.png).

- [Original broadside](https://github.com/techrote/entsta-maps/blob/477764c2e26ac4e76ab9f5c75b905dda5d7dca01/batches/ongoing-concepts/2026-12-11T2200Z-inverted-reservoir/the-inverted-reservoir.png) 1774×887 RGB, `2f13655d2b162187318d86c19634a80ec0e6ee8a`.
- [Exact native source crop and separated sling](https://github.com/techrote/entsta-maps/tree/372daddb7235b9a75813e95216bc3dd439d4c1e5/experiments/layer-separation/2026-12-11T2220Z-inverted-reservoir-sling), crop 180×220 at native (0,650), source `cd117a039ceca1ebd264b94bd15d258d16cb5de7`; fitted cutout `c3bd53e3babca4d6ad1e027855989b18f69eb24d`.
- [Donor edit](donor.png) 1134×1387 RGB, `206c617b37521723f36bccf3c3a192b22ba771fb`; resized once to 180×220. [Straight RGBA patch](reveal-patch.rgba.png) `1d9d7cc7ea2e35a6a0ef29903068053ad4baa05a`; [composited crop](registered-backing-crop.png) `853773875b9fa152dcbade366371761046618231`. [Witness](source-reveal-fitted.png) `0e5ca917ed5b7e30932d9cf57aa55ac8cc8c7780`.

**Tags:** side-on · fitted near textile · mask-limited reveal · anchors protected · fixed view · no overscan.

Manual mask traced the original fabric, including its outer fringe, rather than using the displaced generated cutout. A two-pixel dilation and short feather avoid most of the cut edge. The composite changes 8,644 native RGB pixels, all within 10,074 nonzero-alpha pixels. Every pixel outside that support is identical to the original full plate. Upper 71 crop rows, fixed mount plates, and an inner-hole witness are bit-exact. The revealed wall reads as continuous at full crop scale. At native detail the two mounting ends still have tiny rusty fringes, deliberately not erased through the fixed eyes; the fitted recomposite adds small registration drift and there is no independent cast shadow. **Do not animate or parallax this.** The left-cropped asset has no outside backing; first clean the contact pixels against exact source anchors, then commission lateral overscan for any move.

[QA and reproduction](qa.json): save the pinned native inputs as `plate.png`, `source.png`, `sling.rgba.png` next to `donor.png`, then run [compose.py](compose.py). No flight-plane change, collision or runtime claim.

<details><summary>Exact ImageGen prompt</summary>

Edit this exact flat side-on Entropy Station crop for a background repair. One thing only: erase the rusty red hanging fabric strap from its two mountrings downward, revealing the already present very dark olive-charcoal layered wall behind it, continuing the quiet horizontal low-contrast banding and grain already in the loop and right of it. The fabric, fraying, and its immediate cast shadow vanish. Keep the two small rectangular steel mounting tabs with the dark eyes and fasteners up top, every upper ledge, cracked ceramic and pipe fragment in exactly the same locations. No new design, no extra cable, teeth, markings, floor, lettering or window. Keep the same rectangular ratio and pixels as closely as you can, don't reframe, do not make the reveal lighter or blur all the material. The result is meant for a bounded source-scale patch over a known silhouette.

</details>
