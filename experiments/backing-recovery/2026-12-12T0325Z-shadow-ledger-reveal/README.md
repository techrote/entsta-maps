# Shadow Ledger · bounded shutter reveal

03:25 UTC slot · **Fixed-view backing trial.** [Original plate](https://github.com/techrote/entsta-maps/blob/dbb344c875db2d003d476ad8d985843044325068/batches/ongoing-concepts/2026-12-12T0300Z-shadow-ledger/the-shadow-ledger.png), 1774×887 RGB, blob `102da43f6dc7519a4609047781e60466d259b1f4`; [existing separate shutter](https://github.com/techrote/entsta-maps/tree/1d4baf9d17b455a8626421b8656c710164dd5961/experiments/layer-separation/2026-12-12T0320Z-shadow-ledger-shutter) fitted to crop (716,97), layer blob `0066582551f70be0a33986fb28a598f79a65c140`.

[Native reveal](shutter-reveal.rgba.png) is 469×434 straight RGBA at (716,97), blob `7028a076f443a3adf5863c91769f65b045878199`. [1304×1206 donor](donor.png), blob `43ac234c32871d696556ec4d23749103861ba791`, uses exact source crop blob `1c50f9ecc4427d0b8e1a4122e3a6b27ceca92f54`. Resize once; fit +2 RGB code values against an unoccluded lower-right vacuum region; apply brightness-guided mask confined to the documented polygon with exact top spar and lug exclusion. [Transform](bounded.py) · [QA](backing-qa.json) · [Native original / donor / bounded preview](compare.jpg).

118,799 modified pixels, all inside 122,478 nonzero support. The initial narrower mask left recognizable teeth in the backing; the wider second pass and matched black point remove those ghosts at the reviewed viewing scale. The coat of hardware above remains fixed and the other two hanging shutters and flight corridor are unchanged. A thin left-side filament and small right mount contacts remain on the native crop; not all attached shadow or cable identity is known. No repeated shadow authoring, no overscan or viewpoint change. Next test ON/OFF with the separate sheet on this backing and compare upper brackets, isolated filament and tint. This is not a collision, runtime or ready-to-move layer.

Tags: `bounded backing` `fixed-view` `dark-vacuum reveal` `side-on` `check contact cable`.

<details><summary>Exact built-in ImageGen prompt</summary>

Create a clean backing donor by removing only the large central torn eclipse shutter in this exact 469×434 flat side-on crop. Remove dark graphite fabric, the pale chipped plate, all tapering tines, lilac beads and tiny crossbar that moves with the shutter. Behind the shutter should be plain nearly black navy vacuum matching the darkness below it, no features, stars, glow, structures or gradient discontinuity. Keep the full stationary brown top spar, left and right fixed brown metal mounting lugs and their holes, the short static cable near far left, existing framing, scale and native orthographic view exactly in place. Do not fill the lugs or regenerate the rest of the frame. No widening, new light, text, outlines, borders or transparency. Render the same crop as an opaque RGB backing donor.

</details>
