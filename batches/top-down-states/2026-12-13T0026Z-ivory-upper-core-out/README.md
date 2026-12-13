# Ivory Clevis radiator · upper core withdrawn

[Exact baseline](https://github.com/techrote/entsta-maps/commit/835822bc449c9016795bd66e82681c9c6a0714f7), blob `3c7cb8f7cfe1edf350344d6ba0689f3d7a7ef05a`. A single upper infill rectangle is opened, with two braces remaining. Inspect [registered state](registered.png), [raw draft from ImageGen](raw.png), [light and dark native crops](review.jpg), [mask replay](register.py) and [alpha QC](qc.json).

Source and generated draft are 1536×1024 RGBA, native common origin. Four clevis alpha silhouettes each best matched at zero translation in a ±5 px local search, but raw generation still changed over 150,000 alpha values outside the repair. It is held, not a valid full-module replacement. The registered state uses only the documented rectangle (279,282)–(469,427), half-open. Exactly 27,550 changed RGBA pixels, all inside; the four rigid mounts/cables and other radiator cells remain byte-identical; the window opens from zero to 14,660 clear pixels. Outside is exact, not merely visually similar. Slight glazing fringe and original rigid alpha below full opacity remain; geometry, animation and physically calibrated transmission are not established.

For reproduction, put the pinned baseline and untouched draft at the two script input paths. The exact generation prompt was:

```text
Make one alternate layer state for exactly this module. Native straight transparent RGBA, same canvas and same registration, flat 90° nadir orthographic. Remove ONLY the first (uppermost) dark striped rectangular panel inside the tall radiator bank at left. Leave its rectangular gold frame and edges exactly unchanged, leaving truly clear alpha-zero vacuum through that rectangle, with only two thin cross-braces across it. The middle and bottom radiator infill, all four ivory clevis jaws, the entire right broken rack, central truss, loose cable, small iridescent damage patch, edges, pose, scale, colors and global pixel positions stay exactly unchanged. No repaint or mirror. Aim for mechanically purposeful quick-swap assembly, no drop shadow, ground, labels or stars, no checkerboard. Actual transparent PNG with true clear apertures and opaque rigid parts.
```

- raw.png: `e16f69d051537536f981407e0049b4a042d94016`
- register.py: `79c6da2db7e568e14b50d6e52bf267f8d642b940`
- registered.png: `bed9ed3ec858d34f795259fbcdd963af1989da0b`
- review.jpg: `149db99bc2563d3f409f6232f3c4b9ef8e32109c`
- qc.json: `5dc964cd6903234e069e98e7efd1b7fba5d8fb3d`
