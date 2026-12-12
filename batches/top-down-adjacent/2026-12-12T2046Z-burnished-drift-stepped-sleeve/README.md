# Burnished Drift · stepped sleeve art
**Draft outdoor seam trial, not a seamless tile or collision route.** [Native-scale comparison on dark and light](before-after.jpg) · [whole pair](whole-map-preview.jpg) · [editable RGBA overlay](connector-local.png) · [unresized ImageGen donor](connector-generated.png).

Both 1774×887 parents are byte-unchanged: [west Sable Gossamer Step](https://github.com/techrote/entsta-maps/commit/3759a8f41c09e81b2f88c48a282b8f4e8371e151) blob `a84a13af81417fc5a8f341d33f0df07871227e3b` at (0,0), [east Burnished Drift](https://github.com/techrote/entsta-maps/commit/e75482d7f84058bc26a1224142ca089d4e378c2b) blob `5d7f12b577f3d0837d604e31de72756631714f83` at (1774,0). Overlay crop origin (1614,305), 320×190; visible transformed fitting 96×92 at global (1753,339). A 340×215 native reference crop covers [1604..1944) × [320..535) in the composite.

Placement search leaves the upper structure (y<338) untouched. At alpha≥64, 343 west and 607 east overlap pixels, zero non-anchor overlap. All 607 east witnesses connect to west through the fitting's own 4-connected alpha≥64 mask. The full 48px join strip's widest completely empty band remains y=[510,609), width 99px. The narrower pocket beside the repair is intentionally bridged. The eastern original pipe tip remains visible as a short lip under the sleeve; retain the fitting as a separate optional overlay and refine the left-facing cuff rather than moving the parent.

[Reproduction and metrics](fit.py) · [QC](qc.json). Generator used transparent mode; raw donor has 83.93% exact-zero alpha. No generated matte used; the light and dark backgrounds are preview-only. Crop/fit and resizing apply only to the separate donor, never to either tile. Tags: top-down, orbital salvage, modular connector, transparent overlay.

## Exact generation prompt
Produce ONE separate small game-world fitting sprite as true RGBA transparency, an exact nadir orthographic 90 degree view. Reference is a crop of two fixed adjacent orbital map tiles and shows ONLY what the fitting has to span: thin brass/gray upper-left beam tip, and broad gray pipe with gold bands entering from the right about 73 native pixels lower. Do NOT copy any reference structures, foil, sail, or scene. Render only the short offset coupling as an isolated prop in a clear transparent margin: emerging east horizontally from the high/narrow socket, then a compact angular down-right jog, then out east horizontally into the low/wider socket. Read like a bent modular sleeve made of gunmetal rectangular braced tube with a few worn brass clamp bands and a dark broad forked receiving cuff at the southeast end; no loops/no extra branch, no extended platform, no spacescape. On sprite bounding box left contact near its top edge and right contact near its bottom edge, width about 1.35× height; silhouette angular, manufacturable, finely worn, matching the gray metal/brass accents of the supplied crop. Exact ortho top-down with no perspective, no drop shadow, no background, no checkerboard, no labels, no text, no UI. The prop should occupy most of the middle of output with generous blank margin.

- `connector-generated.png`: `13ec3df6231094a00f24fb46b051f9475dcf9545`
- `connector-local.png`: `81c1a32763d6bb358f2948c303c442c0b8ef6c27`
- `before-after.jpg`: `be76c044baed59bf5e2c8748e8ed9f24a1b8acbf`
- `whole-map-preview.jpg`: `101de0061a5ea03444325ceb76ead63900fecd06`
- `fit.py`: `351519dd593b6a55897659a41ad5b69c318a3eb6`
- `qc.json`: `74857845296cc1addff966b2f1931cefec33484b`
