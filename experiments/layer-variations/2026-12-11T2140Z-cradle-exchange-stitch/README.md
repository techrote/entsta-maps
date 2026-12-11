# The Cradle Exchange · stitched felt

11 December 2026 · 21:40 UTC slot · Same-pose, fixed-coverage costume/material variant.

[Ordinary / repaired / closer crop](comparison.jpg) · [QA and exact output blobs](qa.json).

**Tags:** textile wear · hand repair · fixed alpha · same pose · close-up detail · no new occlusion.

Use the [published cutout](https://github.com/techrote/entsta-maps/blob/283351bf2aa43066604bf032ed4271b138076358/experiments/layer-separation/2026-12-11T2120Z-cradle-exchange-screen/screen-crop.rgba.png), 408×454 RGBA blob `405934277b46bd81ff3e4a9e686da28792dcbbf0`, on the [published 408×454 backing](https://github.com/techrote/entsta-maps/blob/f115bf02594beab0486a7da83e3b39fa5a81add4/experiments/backing-recovery/2026-12-11T2130Z-cradle-exchange-screen-off/backing-crop.png), blob `2bc831beb7c629a19f3ea16d42f8b2d81e11469e`. Built-in ImageGen edited a 151×149 interior swatch at (158,178), giving a 1254×1254 [donor](donor.png). A soft bounded mask kept the small stitching but excluded all surrounding regen.

The variant changes 3,485 RGB pixels, zero beyond coverage and zero in nonopaque fabric pixels. Alpha, brass loop and silhouette match byte-for-byte. Use one cloth surface and replace its RGB texture rather than stacking translucent duplicates. The stitch becomes difficult to see at room scale and should not be a mandatory clue there. No new room backing or geometry; the previous rim/peg misalignment is inherited. Next: render a closer fixed view if the detail merits inspection; qualify the original rim at that framing separately.

`sh mix.sh screen.rgba.png donor.png backing.png` reproduces the retained composite and offline comparison.

<details><summary>Exact built-in ImageGen prompt</summary>

Edit only the middle of this actual cropped wine-burgundy hanging felt from an original orbital lending room, keeping precisely the same framing, material, fold direction, nap, dark edge colors, lighting and along-edge contours. Add one small old hand-repaired crescent tear, made of muted oatmeal-colored cross stitches and a tiny rectangular dark plum underpatch, sewn flat following the vertical fold, centered approximately at x=54 percent y=58 percent. The cloth is opaque and completely closed there. Visible appropriate seams, not shiny metal, not typography, no emblem, decorations, character, burst of light or newly transparent hole. Leave a clean broad unaltered margin around the repair so it can be softly reinserted into the existing fixed-camera alpha layer. The shape boundary, top edge, and surrounding blank sliver must not move or be repainted. This is a fabric wear variation only; keep the repairs fairly small and believable.

</details>
