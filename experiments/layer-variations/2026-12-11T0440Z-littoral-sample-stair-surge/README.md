# The Littoral Engine · Sample stair surge

04:40 UTC · ES-009 · localized water state, fixed camera, salt terrace, foam and reflected light.

[![Original, raw edit, bounded edit, and both full-frame views](comparison.jpg)](comparison.jpg)

**Result:** the comparison makes a passing surge readable on the lower treads without raising the entire reservoir or changing its route. The workspace, hatch, rims and dry upper terrace stay fixed. The raw edit also shifts broad water reflections and redraws structure globally, so it cannot be swapped in as a plate.

[Source](https://github.com/techrote/entsta-maps/blob/6ecce55e7b9d75271c76d8f47f0b7fee247ec176/batches/ongoing-concepts/2026-12-11T0400Z-littoral-engine/es-009-the-littoral-engine.png), PNG blob `973e7bbc4802a1fc3b07eb2c174deb96087dd266`. The ImageGen donor is opaque RGB at the original 1672 × 941. The near-rim study is separate and wasn't used as backing; the source rim remains in place.

- [surge-raw.png](surge-raw.png) · `7150125110bf25ca6379b02428bc02065500c2ea`
- [comparison.jpg](comparison.jpg) · `7438fce5610baac2abf4959ab4233f40701851db`
- [mask-and-metrics.json](mask-and-metrics.json) · `6b73240020927743efa2f20a5cbd8345aca60512`

**Bounded static test:** under the source-coordinate mask, show the opaque donor via a 9 px Pillow Gaussian blur of the rasterized polygon clipped to its own support, composited onto the original. The raw edit changed 1,522,567 pixels outside the polygon. The bounded preview changes 40,690 pixels, all inside it, checked before JPEG encoding. This is a camera-locked art preview, not an isolated translucent water layer, proof of wetted collision, or fluid simulation. A slight motion of the reflected highlights is appropriate; don't animate this as a two-frame on/off toggle.

**Next:** separate contact foam and reflection as independently timed FX before attempting continuous motion. Anchor the endpoint of the tide interaction to the stair geometry, not the image luminance.

## Exact ImageGen prompt

```
Edit this exact full-frame 1672 × 941 Littoral Engine reference as an in-place environment state, no reframing. Only change the water around the central-right short sample stair and hanging sample basket, approximately x=940–1290 and y=650–790. Show one localized transient green reservoir surge curling onto the bottom two or three treads and around the basket: a low wave with an irregular dark jade wet edge, very fine broken pale foam at contact, believable translucent coverage over the step edges where shallow, and a broken warm lamp reflection tapering naturally into the old water texture. This is a local surge, not a timeless difference in level across a connected basin. Leave the top landing, tower, pipe shape, lamp position, basket construction, rest of the causeway, opposing hatch and near rims exactly unchanged. Keep the visible stair at the same location and angle. Photoreal-leaning, no giant white splash, no new objects, no text. Same dimensions and camera; one opaque full plate.
```
