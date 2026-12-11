# The Quiet Aperture · Calibration-yoke separation

10:20 UTC · ES-015 · foreground occluder, open silhouette, ceramic shoes, copper rail crossing.

[![Source, removal donor, recomposite, alpha and two mattes](comparison.jpg)](comparison.jpg)

[Source plate](https://github.com/techrote/entsta-maps/blob/6c9cf96aaee3d6566ca62675787566393852fcb3/batches/ongoing-concepts/2026-12-11T1000Z-quiet-aperture/es-015-the-quiet-aperture.png) · `b9002a52160a3700402f00602b71f8ab5340455b` · all three plates are 1774 × 887, no rescaling.

- [calibration-yoke.rgba.png](calibration-yoke.rgba.png) · `383ad71e31f7f9b98e4042a91d2d2df410dbe8ee`
- [backing-donor.png](backing-donor.png) · `f59b6a99c0275f4774bbc3cd5b88dd5c295b81ef`
- [comparison.jpg](comparison.jpg) · `7dbd30ead5f52fa243a15a4a5f4078361170cb20`
- [measurements.json](measurements.json) · `7a9dd72ca8f294222ebcdcd5d32881aa6ea9b569`

The cutout preserves the open U, visible eyelets and gap between both shoes. The registered >=128 silhouette spans x=[285,721), y=[604,854); the raw nonzero bounding box extends much farther due to faint stray alpha. The sampled upper opening and below-crossbar regions have 10,000 and 2,934 exactly transparent pixels respectively; all 2,015 sampled central crossbar pixels reach alpha 250. The yoke was redrawn: the face catches more light, the collars differ slightly, and it has no projected floor shadow.

The removal donor reconnects the tube plausibly, but shifts the adjacent tube brackets and floor seam pattern and redraws 1,414,690 pixels outside the editing window (MAE 5.44/255). Do not promote the full donor to unchanged backing. Next try a local yoke-off toggle: mask the silhouette and its separate cast shadow, register the original rail endpoints at either edge and retain source floor beyond that patch. Compare both states at a fixed view before any parallax claims; no dynamic occlusion or collision was tested.

## Exact ImageGen prompts

### Cutout
```
Extract ONLY the foreground rust-red U-shaped calibration yoke from this Quiet Aperture art plate into true RGBA. Keep the exact 1774 by 887 canvas, same camera and same pixel position. The yoke occupies only x approx 285–718 and y 607–854. Preserve the two pears of rusted metal with small round lifting eyes and scratched silver-ceramic shoes; preserve the curved bridge between them. Open space in the big U, under the yoke crossbar between the shoes and inside the two eyelets must be alpha zero, not dark paint, deck or rail. Preserve original outlines and dimensions. Remove both foreground cast shadow and all deck, platform, cable, bowls, edges, bowl/satellite and sky. Outside the yoke itself is genuinely transparent. No border, annotations, text, reframe, zoom, or object movement.
```

### Removal donor
```
Edit only the near rust-red U-shaped calibration yoke and its cast foreground shadow out of the existing 1774 x 887 source, x approx 285–718, y 607–887. Keep the exact camera, original framing, image proportions and outside content. Restore the deck's underlying scratched grey plates, seams and the narrow copper tube spanning BEHIND the yoke at the original slope and endpoints. Retain the left crates, lower ladder, roadway and lamps, dish, central receiver, planet and right orange hut; no new details. Preserve the original photo-like finish and shadows except those cast by the yoke. No labels, diagrams or overlay graphics.
```
