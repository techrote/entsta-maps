# The Cradle Exchange · floor behind the felt screen

11 December 2026 · 21:30 UTC slot · Fixed-camera backing recovery.

[Original / bounded reveal / experimental recomposite](comparison.jpg) · [Clip seam and mask close-up](edge-witness.jpg) · [Full off-state](screen-off-preview.png) · [QA and exact blob identities](qa.json).

**Tags:** occluded floor · fixed peg rail · bounded patch · matching worn paint · static shadow · registration needed.

[Original 1536×1024 room](https://github.com/techrote/entsta-maps/blob/92c4c2547202d99c8e310fb66021b23589278b66/batches/ongoing-concepts/2026-12-11T2110Z-cradle-exchange/the-cradle-exchange.png) is blob `98f186056567a72f9c016546bb2d8b7923ba0af4`. [Published 408×454 cutout](https://github.com/techrote/entsta-maps/blob/283351bf2aa43066604bf032ed4271b138076358/experiments/layer-separation/2026-12-11T2120Z-cradle-exchange-screen/screen-crop.rgba.png) is blob `405934277b46bd81ff3e4a9e686da28792dcbbf0`. Input to ImageGen: original crop 408×454 at (86,382); donor 1189×1323. Reproduce using ImageMagick: `sh register.sh source.png backing-donor.png screen.rgba.png`, with [mask.mvg](mask.mvg) beside the script.

The [coverage mask](coverage.png) limits repainting to the traced cloth and clasp. In the retained composite 60,226 source pixels change and none outside coverage. The centres of all four pegs, two near-rim witnesses and far-right floor witness stay exact. An approximate RGB correction based on neighbouring exposed floor reduces the visible clasp-outline seam. The floor and rail shadow are plausible replacements, not recovered ground truth. The rail end is reconstructed locally under the absent clasp, and a faint tonal contour remains at zoom.

The previously fitted screen on this backing does not put its complete lower edge flush with the porcelain and its top still floats over parts of the fixed rail. Use the bare crop as a provisional backing, not a verified reversible door or moving cutout. Next, align the cloth specifically at the four pegs and clip, hold the rim as its own occluder and verify a discrete off/on pair at native and half resolution. Depth, dynamic shadow, parallax and runtime are untested.

<details><summary>Exact built-in ImageGen prompt</summary>

Remove only the deep burgundy hanging felt panel and its SINGLE brass clasp on the extreme upper-right of the panel from this exact original cropped orbital interior. Reveal the blue-grey worn floor immediately behind the cloth at the same perspective, with a darker soft shadow just inside the curved cream ceramic foreground rim. Extend the existing scuffed powder blue floor from the right and keep the shadow from the FIXED wood pole and rail. Keep the pale wooden rail, its four wooden pegs, the cream curved porcelain rim, the dark foreground shell, the top-left dark wall, patterned rug, stool legs, and all framing / scale fixed in place. Keep the curved rail continuous all the way behind the removed brass clasp; the rail does not become a straight or lower element. No additional objects, decoration, backlighting, text, people or matte. This is a tightly matched removal/clean plate for the same exact static game camera, not a reimagined room. The output is opaque, not transparent.

</details>
