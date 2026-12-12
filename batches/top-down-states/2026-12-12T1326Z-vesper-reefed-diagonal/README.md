# Vesper Spindle: reef the upper-right diagonal

[Source plate](https://github.com/techrote/entsta-maps/blob/a135b33fbb7d36b34c9756cc5f427d141c031bd8/batches/top-down-concepts/2026-12-12T1230Z-vesper-spindle/vesper-spindle.png), blob `96b9d2d8319b42ee39871025e57785eeacf76743`. [Reefed RGBA state](vesper-reefed.png), blob `416e17daf256be76a0e7c19b10cdbba1ced08066`; both 1774×887 native, origin (0,0). [Light](light.jpg) / [dark](dark.jpg) composites. Tags: skeletal orbit, salvage, orthographic, thin foil, reefed, state study.

The target wedge of unsupported foil now reads as a narrow wrap along its original diagonal spar. In the intended upper-right region x1100:1774 / y0:380, 54,475 previously nonzero pixels become alpha-zero. Overall: 1,093,884 zero alpha, 478,462 partial, 1,192 opaque. Rigid opacity remains unqualified.

**Not registered.** The elbow and rail-end shoe match by eye, but local 19×19 normalized cross-correlations suggest +24 and +13 px horizontal shifts respectively (0.806, 0.817); one translation cannot align both. There are 546,632 changed nonzero-support pixels outside the target rectangle; the lower and left pieces were redrawn. Native input untouched. This variant is visual guidance, not a static backing or layer swap. Next try a foil-only donor bounded to the two original sockets, with original metal held pixel-exact. [Measurements](qc.json) / [reproduce](measure.py).

## Exact ImageGen prompt

Top down 90 degree true orthographic salvage asset state update from exact attached source. Keep entire layout scale and orientation unchanged. ONE change: retract ONLY the foil of the small independent upper-right broken Y-frame, rolling it tight against its existing angled diagonal spar and exposing true transparent vacuum below. Bolted rigid truss, top left U elbow of that component and far right vertical end shoe stay exactly where they are. Keep lower fragment and large left fan absolutely untouched, do not invent new fixtures or new breaks. Real RGBA transparent background throughout and between the three fragments, no shadows, no backdrop, no checkerboard or text, no isometric camera. Only foil has iridescent glassy translucency.
