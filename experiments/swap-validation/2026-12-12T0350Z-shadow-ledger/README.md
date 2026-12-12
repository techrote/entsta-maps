# Shadow Ledger · deployed/off/reefed validation

03:50 UTC · **Same-camera scenic swap, tested offline.** [Whole-map sheet](overview.jpg) · [native 469×434 crop sheet](native.jpg). Both show the authored original at top left, off at top right, deployed on clean backing at bottom left, reefed on the same backing at bottom right.

## Pinned inputs

- [1774×887 original plate](https://github.com/techrote/entsta-maps/blob/dbb344c875db2d003d476ad8d985843044325068/batches/ongoing-concepts/2026-12-12T0300Z-shadow-ledger/the-shadow-ledger.png), blob `102da43f6dc7519a4609047781e60466d259b1f4`.
- [Fitted deployed](https://github.com/techrote/entsta-maps/blob/1d4baf9d17b455a8626421b8656c710164dd5961/experiments/layer-separation/2026-12-12T0320Z-shadow-ledger-shutter/shutter.rgba.png) `0066582551f70be0a33986fb28a598f79a65c140`; [vacuum backing](https://github.com/techrote/entsta-maps/blob/34ef7f16e55ee42d45589a812ef47d6dd97f6ab7/experiments/backing-recovery/2026-12-12T0325Z-shadow-ledger-reveal/shutter-reveal.rgba.png) `7028a076f443a3adf5863c91769f65b045878199`; [reefed](https://github.com/techrote/entsta-maps/blob/df10df6eae5841f6704f666a4468739f840f3ab8/experiments/layer-variations/2026-12-12T0340Z-shadow-ledger-reefed/reefed.rgba.png) `3f1b1d6a57513bd2217d162a8a96a450ef59d11b`. All are straight RGBA at native (716,97), x=[716,1185), y=[97,531).

## Results

No regeneration. [Exact transform](verify.py) uses PIL alpha compositing: backing over the baked crop once, then deployed or reefed over that same result without rescaling. Checks run before compressing the JPEG previews. Zero changes outside the 124,433-pixel union of alpha support, including all 79,113 crop pixels outside it and the full plate outside the crop. Off/deployed/reefed changed 118,799/120,631/120,719 RGB pixels against original. Fully clear deployed/reefed samples (106,350/123,131) reveal exactly the off state. Foreground and composite top 90 rows match exactly between the two installed poses. 19,588 below-transition samples become clear at the alpha≥16 threshold; the alternative carries a visibly higher lower silhouette, not a movement trajectory.

At whole-map scale the wide left/right sweep reads in all states, and the lower bank and neighboring curtains remain unchanged. At ship scale the deployed image has a sharper upper-left edge and contrast differs from the baked plate. The fixed right lug stays visible. In the off pose the left contact line is interrupted and a separate thin light filament remains; static versus attached identity is not established. The reefed pose also shifts the fold tone below the pinned top. Good for a stationary scenic state demo only; not an invisible restoration.

**Next:** recover one explicit attachment/cable matte with fixed lug separation, and define a real near/far offset before sizing overscan. Current backing covers only the tested shutter union at zero offset. For camera movement extend the navy reveal left/right and beyond the lower/right tines by the allowed layer displacement plus filter margin, and separate the lugs/spar from the moving alpha; no parallax, clearance, collision or runtime tested.

Outputs: native sheet blob `093d1a83c1892b2f2f08da8e819514640f7ec1a4`, full-map sheet blob `cfddb3aed3b74323d59ec585fc772c0095fb768b`. Tags: `side-on` `same-camera swap` `fixed upper registration` `left cable unresolved`.
