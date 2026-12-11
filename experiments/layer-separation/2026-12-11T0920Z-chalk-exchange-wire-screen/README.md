# The Chalk Exchange · Wire-screen separation

09:20 UTC · ES-014 · perforation, fine-wire alpha, foreground occlusion, ceramic backing.

[![Original, backing and recomposite with matte and alpha checks](comparison.jpg)](comparison.jpg)

The diagonal lattice and punched rim read on both bright and dark mattes. The main silhouette rejoins the floor at nearly the original location, but the diamond grid is redrawn and the backing changes floor lines and partially hidden props. The zero-offset composite is legible, not a pixel-exact reconstruction. The wire needs a separate coverage policy from the solid rim: in the sampled central mesh only 44 pixels reach alpha ≥250, despite 5,476 reaching ≥128. A high runtime cutoff could erase most of the wire.

[Original plate](https://github.com/techrote/entsta-maps/blob/2e5cfa1672c259c5c8d04b1c1540304e17fe5e24/batches/ongoing-concepts/2026-12-11T0900Z-chalk-exchange/es-014-the-chalk-exchange.png) · `24ac401a4050b4d0eb8b5b55785371e40fb9e261`. Both unmodified ImageGen outputs are 1672 × 941.

- [wire-screen.rgba.png](wire-screen.rgba.png) · `36488cf581d55af157e2860cdf8c4d3965eb3f0d`
- [backing-study.png](backing-study.png) · `adb0ba8aa921e85cad3466d8700464e84fa23462`
- [comparison.jpg](comparison.jpg) · `b1f1ceeaa8b328e72a1afea0ca445182be166ea2`
- [measurements.json](measurements.json) · `8c71f87ff36ebdf624407acdc382ff365bd06ade`

**QA:** 1,453,159 pixels are alpha zero; 120,193 reach ≥1, 62,430 reach ≥128, 33,382 reach ≥250, and 354 reach 255. The nonzero box is x=[31,1497), y=[23,909), while ≥128 is x=[415,946), y=[527,864), close to the intended silhouette. The central mesh crop contains 54 enclosed four-connected exactly transparent regions of at least five pixels; this is a sample, not a count of all openings. Dark and pale mattes show no obvious filled grid at the compared scale. The backing has 1,370,577 changed pixels outside the review window, with mean absolute channel difference 8.69/255. Do not reuse it full-frame as the unchanged floor or assume these alpha counts establish in-engine depth behavior.

**Next:** compare a blank perforated screen with an optional cloth windbreak on fixed backing, or use an offline moving marker to test grid and rim separately. Preserve the original feet at measured landmarks, and test low-alpha tails against the two mattes before any runtime import.

## Exact ImageGen prompts

### Transparent screen
```
Isolate the freestanding foreground wire screen from this exact image as a true transparent full-frame 1672x941 RGBA layer. Keep the screen at the original pixel location, from about x=423..940 and y=529..856, including both mounting feet, its weathered rim and the actual thin diagonal wire grid. Preserve original corners and spacing. The diamond-shaped holes in the grid and the circular holes in the rusted border are physically open and must show true alpha zero, NOT the beige floor, a matte, black paint or checkerboard. The solid rim and wires are metal, not cloudy glass. Exclude the floor, shadows, bowls, packages, rope, nearby walls and all other structure. Everything except the full wire screen is transparent. No reframing, magnification, text or guides.
```

### Backing
```
Remove only the freestanding wire lattice screen from this exact Chalk Exchange reference. Its bounding box is approximately x=423..940 and y=529..856. Remove the metal frame, narrow wires, feet and only their small contact shadows; put back continuous chalk floor tiles, seams and any parts of the bag and bowl silhouettes the screen logically covered. Do not reposition bags or bowls, change the front circular rim, add floor markings or alter the market architecture, exits, lighting or framing. Full frame 1672x941 with no text or UI.
```
