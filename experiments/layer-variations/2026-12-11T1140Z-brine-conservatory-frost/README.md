# The Brine Conservatory · Salt-frost frond

11:40 UTC · ES-016 · material state swap, coverage preservation, translucent branch edges, unchanged pot.

[![Original foliage, raw frost donor and registered material variation over two mattes](comparison.jpg)](comparison.jpg)

The [baseline frond](https://github.com/techrote/entsta-maps/blob/1d7a1a8903fac6b1ef07cff5d339a5868b5ed3bd/experiments/layer-separation/2026-12-11T1120Z-brine-conservatory-frond/frond.rgba.png) (`616e22a1b287f4de007d5568fdbd2ec2c70ff41a`) and the state swap are straight-alpha PNGs at the same native 1536 × 1024 coordinates. Swap them one for the other over the same matte or matched backing, not over each other. No change is made to the native concept or underlying deck.

- [frond-salt-frost.rgba.png](frond-salt-frost.rgba.png) · `19b35c45bb41590014e048d49129c65f0b299352`
- [comparison.jpg](comparison.jpg) · `10181e80da0e937e4eaba079f0906091f8c2e3fa`
- [measurements.json](measurements.json) · `4ee209241812a7590382e67b3100bb59ebe45a3d`
- [transfer.py](transfer.py) · `553816272584fbda5c18c1fc11795c142a6d3d31`
- [frost-donor.rgba.png](frost-donor.rgba.png) · `674d43ca4a38fe4feea8dab086c738b4e335abab`

The raw donor made the frost more sharply defined but thinned or rerouted many twigs. Its alpha differs at 66,876 pixels, with only 71.0% intersection-over-union at alpha ≥128. The selected state uses the donor's local RGB differences on overlapping visible foliage, smoothed as a colour field, then applies them to baseline RGB without modifying alpha. The result reads as a finer pale salt patina rather than the donor's sharply drawn frost crystals. It changes 26,614 RGB pixels, zero alpha values and none of the protected pot-and-lower-stem rows at y≥798. No RGB was changed on faint alpha <16. The old left-edge clipping remains exact, not extended.

This is a swap within the separated layer, not a replacement for the still-baked frond in the source plate. No new shadow, backing repair, overscan, calibrated material maps or runtime demonstration. Try this method for small weathering changes where silhouette and edge coverage must stay fixed; use a separate depth/lighting pass if the material should change translucency or cast shadows.

## Exact ImageGen prompt

```
Modify only the coloration and surface finish of the russet twigs in this transparent 1536×1024 Brine Conservatory frond layer. A cold flush has deposited pale chalky rose-ivory salt frost, concentrated at small outer forks and faint across mid branches, leaving deep auburn visible in crotches and the lower stem. The material is granular frost, not snow mounds, flowers, altered geometry, glow or a painted outline. Match every twig silhouette, negative gap, clipping at left frame edge, alignment and transparency exactly. Keep the turquoise mottled pot and soil unchanged, at pixel-identical position and appearance. No cast shadow, scenery, title or new elements. Genuine transparent full frame, no cropping or magnifying.
```
