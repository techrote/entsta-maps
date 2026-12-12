# Glass Finer · bounded cap-halo repair

[Local repair](cap-halo-repair.rgba.png) · [cap inspection](glass-qc.png) · [untouched donor](top-donor.png). Source [Glass Finer](https://github.com/techrote/entsta-maps/commit/05405cd777cd67c6f9f3154c330ecd04bdefbaef), blob `22aa64db087b1c9a3519eb13b6d33f801618cfa0`; repair is layered over the [prior bare recess patch](https://github.com/techrote/entsta-maps/commit/fc0e59e9f8b559361ed83723d2a3ba3e8118db54), blob `d303eab7b9778d54faf53da4dd195cd6aaf81e7b`. 500×357 native RGBA at (760,40); actual repair support local x=[109,400), y=[27,53). The donor weakened but did not remove the halo at top, so sample its dark graphite ribs 18 local pixels down after resampling, then apply only within a feathered gate under the rock cap. Changed 5,208 source-composite pixels, **none outside the gate**. Diagnostic cool bright pixels under dense alpha dropped **195→3**. Side posts and bottom unchanged in this comparison; combine with the separate sill repair as its own tested step, not by replacing either source. Side ghosts and lateral overscan remain HOLD. Tags: backing recovery, side-on, native patch, halo, glass.

- `cap-halo-repair.rgba.png`: `107711d1c095cfedcdbbbba2cdb5ea8eb75a782b`
- `top-donor.png`: `b291f35e396bec37614e6d3c8499b487428b4f24`
- `glass-qc.png`: `4101e626703050989f0433ae33874eb51e5becb4`

[Reproduce](fit.py) with the exact source and donor named above. The baseline inspection is the original with prior patch at (760,40), cropped to 500×357 (glass-active.png).

## Exact ImageGen prompt

Restore only the bright translucent grey-blue stale gas curtain residual along the upper lip of this exact shallow side-on furnace recess. In the top-center from x approx 105 to 402 and y 21 to 52 only, extend the dark graphite ribbed rear backing upwards behind the irregular rock lip and remove the cold silver fog/halo at that lip. Leave the mottled jagged rock and purple fissure above exact, leave both bronze posts and fasteners exact and do not move them. Keep the rest of the existing backing, dark horizontal braces, sides and bottom rim exactly as in the reference. No replacements elsewhere, no new depth angle, no text. Same shape and framing.
