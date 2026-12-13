# Vitreous Retort · partial backing reveal

A second static aperture state, beside the original opaque glazing. This is an **alpha-only** layer iteration: the glaze RGB is unchanged, but the soot-dark ribs of the already reconstructed backing come through the middle. The original crack is legible in the native crop. The contact rim stays opaque. This is a broadside scenic state, not an obstacle toggle.

Inputs, all verified and pinned:
- [parent.png](https://github.com/techrote/entsta-maps/blob/e54d6f3d48721fa8dd2d7bfff568c52e0eb12a0a/batches/ongoing-concepts/2026-12-12T2310Z-vitreous-retort/the-vitreous-retort.png) · blob `086b9aa5d4ad181991758fafc43bab710c9fffaf`.
- [glass.png](https://github.com/techrote/entsta-maps/blob/a94d37772224041bfb40415ec1f1efdd8c22e52b/batches/flight-layers/2026-12-12T2320Z-vitreous-retort-glass/central-glass-static.png) · blob `4cdeead3a258e387986a373461bc986089d159dc`.
- [backing.png](https://github.com/techrote/entsta-maps/blob/9de629a0461d79afebcb09402bcb641ee60d14b6/batches/flight-layers/2026-12-13T0125Z-vitreous-retort-backing/backing.png) · blob `ea5507b8952837188b06242acef7c9056fa2fc58`.

[Glazing RGBA](glaze-partial.png) · [Registered preview](reveal.png) · [Full-frame pair](overview.jpg), original left · [Native detail](detail.jpg), original / partial / unglazed backing. Output PNGs are 1774×887 at origin (0,0). No new generated pixels: [reproducer](reveal.sh) derives the alpha from the exact glass matte, erodes the transmissive region by eight pixels, smooths at σ2.5 and caps its transmission at 47%; the inner two-pixel contact boundary is explicitly preserved.

[QC](qc.json): 51,925 fractional glass pixels at alpha 136–254, 1,553 still opaque, and all 1,520,060 pixels outside the existing glass support remain alpha zero. 51,914 composite RGB pixels change, all inside that support. Flight strip y=[485,560), frame edges and neighboring panes are exact. Using the original opaque layer on this same backing restores the complete parent with zero RGB differences. The retort frame reads unchanged at map size, while the vertical internal ribs emerge in the native crop. The bright contact lip and some reflections remain baked; this is not calibrated optical transmission or evidence for moving glass, parallax, or runtime. Next useful test: isolate the fracture highlight as its own fixed layer before asking for stronger transparency.

Tags: broadside, interior, retort, fixed-camera alternate, partial alpha, offline preview.

Outputs: `glaze-partial.png` `cc16fd807f75fd13f38437085ffc70293abec1e3`; `reveal.png` `ee464da8be663f01aa62ec1bf3be677c1a6d99a3`; `detail.jpg` `535ae17bb8d3dc991cbd5c0a86eac6ad9fdc9f0d`; `overview.jpg` `9b4dd4812fb0720c591408f3baa6de4e68196156`.
