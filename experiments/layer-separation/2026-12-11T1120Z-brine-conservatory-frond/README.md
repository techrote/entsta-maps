# The Brine Conservatory · Frond separation

11:20 UTC · ES-016 · fine foliage alpha, porous silhouette, edge clip, detached shadow.

[![Source, clean donor, recomposite and matte checks](comparison.jpg)](comparison.jpg)

[Native source](https://github.com/techrote/entsta-maps/blob/541019c4ab961ca320e945ea854ab212a5e0d0dc/batches/ongoing-concepts/2026-12-11T1100Z-brine-conservatory/es-016-the-brine-conservatory.png), blob `8a386f227353ff4cfb8044ccb775edaa4f2bc5f4`. All plates are 1536 × 1024, at native coordinates.

- [comparison.jpg](comparison.jpg) · `53b6fa9be00a2a47646f9d799f49cd7ebe2f3764`
- [measurements.json](measurements.json) · `a0df592b3588b5413336f83bdf331f7fe32f27f8`
- [frond.rgba.png](frond.rgba.png) · `616e22a1b287f4de007d5568fdbd2ec2c70ff41a`
- [backing-donor.png](backing-donor.png) · `1742627e3f9dafbf80cedccecc2a03f8c39077b3`

The pot and branches extract as a genuine RGBA asset with open gaps; pale and dark mattes show the fine silhouettes. The position is close, but the model redrew branch forks and pot details. Some twigs remain clipped at the left edge. The cutout does not include the cast shadow; the shadowless recomposite looks less grounded.

There are 61,732 alpha-positive pixels, 33,147 at ≥128, and 13,283 at ≥250. In the sampled twig region, 1,727 pixels meet ≥128 but only 8 reach ≥250, while all 3,192 pixels in the pot sample reach ≥250. Zero pixels are exactly 255; that does not make the pot perceptually translucent. Three pixels on the left edge are still ≥128. The regenerated backing restores the material plausibly but changes tile seams, and 1,368,376 pixels beyond the edit window change (MAE 8.67/255), so it is not an unchanged floor. Next, test separately lit foliage states at the same pot pose, or match the floor seams and restore a separately authored shadow. Parallax needs overscan; none is established here.

## Exact ImageGen prompts
### Cutout
```
Extract exactly the foreground coral-like russet salt frond and its turquoise pot in lower left of this exact 1536 × 1024 reference, x approximately 0–337 and y 582–922, as one naturally antialiased true transparent RGBA cutout. Preserve the native frame, original pixel coordinates, left edge clip and complete pot at (46,797)–(166,923). Preserve fine reddish twigs and negative gaps; all floor seen between twigs must be transparent. Nothing except visible pot and tree, no cast shadow, dirt outside pot, other foliage, fixtures, text, guides, background or invented extension. Do not recenter, rescale, or crop.
```
### Removal donor
```
Inpaint this exact 1536 × 1024 image: remove ONLY the foreground lower-left turquoise pot and rust-red branching frond at x=0–337 and y=582–922 AND its own long cast shadow across bottom-left floor, extending past the pot to x~410 and to the bottom edge. Restore matching beige stone texture, original pattern and direction of visible tile seams, keeping the separate bench and unrelated shadows intact. Absolutely no camera or colour changes, no movement of the drain channels, stairs, blue enclosed passage, garden, doors, windows, or other items. Keep all outside pixels as near the original as possible. No text or annotations.
```
