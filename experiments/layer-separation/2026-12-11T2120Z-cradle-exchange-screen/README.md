# The Cradle Exchange · burgundy felt screen

11 December 2026 · 21:20 UTC slot · Fixed-view near layer, not a full stack.

[Original, dark matte, light matte, baked-source overlay](proof.jpg) · [QA and output blob IDs](qa.json).

**Tags:** genuine alpha · antialiased felt edge · brass clip · fixed peg rail · foreground ceramic mask · needs clean backing.

[Original room](https://github.com/techrote/entsta-maps/blob/92c4c2547202d99c8e310fb66021b23589278b66/batches/ongoing-concepts/2026-12-11T2110Z-cradle-exchange/the-cradle-exchange.png) is 1536×1024 RGB, blob `98f186056567a72f9c016546bb2d8b7923ba0af4`. Built-in ImageGen edited the 408×454 crop at (86,382). The 1189×1323 [donor](donor.png) excludes the rail and shell. The [fitted RGBA crop](screen-crop.rgba.png) and [native-size layer](screen-native-frame.rgba.png) use an affine fit against three manually selected silhouette landmarks. Source bytes are unchanged. Only near-solid alpha above 0.972 is snapped opaque; levels below 0.024 are cleared. Near-white and near-black mattes distinguish the solid cloth from the transparent background and the small clip opening.

The clip, right seam and wine-coloured folds read well. The donor redraws the pleats, has a narrower/differently cropped left arc, and partially overlaps the baked rail where the original cloth dips under pegs. The overlay layers new cloth on baked cloth and is **diagnostic**, not a verified recomposite. The fitted coordinates do not register the full curved seam. Lower left was already hidden by ceramic; no missing cloth or calibrated depth is recovered.

**Next:** pin the peg rail and cream rim as stationary masks. Restore only the blocked room/floor immediately behind the cloth, then fit the top edge under the pegs and the lower edge behind the porcelain before qualifying a discrete on/off prototype. No parallax or in-engine check. Reproduce offline with `sh fit.sh source.png donor.png` using the pinned original and ImageMagick.

<details><summary>Exact built-in ImageGen prompt</summary>

Exact fixed-camera extraction from this crop for an original orbital room: output a genuine straight-alpha PNG of only the wine-burgundy felt hanging panel, including naturally antialiased upper ridges and the brass edge clip at the far upper right that moves with the felt. Preserve the original crop frame ratio, placement, taper, exact curved top edge under the rail, three visible deep vertical pleats, right-hand stitched edge, and dark wine colors. Its diagonal CUT edge at the lower left is initially occluded by a permanent curved foreground porcelain wall; end the silhouette precisely along that wall lip, do not paint extra cloth or fabricate the missing bottom hem. The tan wooden rail and its four pegs, cream ceramic wall, blue floor, stool and rug are all EXCLUDED and become alpha zero, without replacing them. No background colors, drop shadows, fake checkerboard, caption, panel border, glow, or added objects. One material panel with brass clip only, exact projection and alignment. Keep opaque fabric solid, with alpha used only on object edges.

</details>
