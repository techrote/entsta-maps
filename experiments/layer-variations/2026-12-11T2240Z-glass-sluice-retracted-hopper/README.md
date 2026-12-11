# Glass Sluice · retracted hopper neck

11 December 2026 · 22:40 UTC slot · **Fixed-view clearance silhouette experiment**, not a mechanic or admitted level. [Local A/B](comparison.jpg) · [Full registered comparison variant](variant.png) · [RGBA replacement patch](patch.rgba.png).

[Owner-selected original](https://github.com/techrote/entsta-maps/blob/f3444f32bd0faa855bf49df677c2a8a22b5f9a86/batches/ongoing-concepts/2026-12-11T1900Z-glass-sluice/the-glass-sluice.png): 1774×887 RGB, `114efabea64150548087dc6d336d11d2ee3a8a1b`. ImageGen edited an exact native 476×298 crop at (735,75). Raw RGB donor returned 1585×992, fit to 476×298. A feathered rounded mask limits the edit around the neck and contact slopes (core local bounds x=111–317, y=66–223, rounded radius 14, Gaussian sigma 4). Applied the patch over the original, at the crop origin without moving that origin, then compared decoded RGB.

- [donor.png](donor.png) `07b7209a088a67cc3910a9a376f741f3fcc25714`
- [patch.rgba.png](patch.rgba.png) `7c17939a0661c15649eb7f78825d5c739ad397b1`
- [variant.png](variant.png) `87f893c8dbf6724b47a7e6a132c310f5f8eac932`
- [comparison.jpg](comparison.jpg) `6c1d9aa3b1a8efa23fda7d6d76c3a31881a41ac3`

**Tags:** side-on · upper flight pocket · silhouette geometry trial · fixed local patch · occlusion not calibrated.

- **Working silhouette target:** raise the lower hopper silhouette by roughly 50 native pixels at its middle while leaving the worn mounting band and the opposite crescent island untouched. Center stripe x=940–969 read visibly bright/material through scene y≈278 before, y≈223 after (same RGB mean >36 sample threshold, visual estimate only). The cleared pocket is contiguous in this crop, but this is not a guaranteed world-space clearance envelope.
- **Registration:** 38,204 RGB pixels changed, all inside 41,230 nonzero-alpha support pixels; zero changes outside. At thumbnail the lip now reads as a compact fitting, not a partly closed door. At native scale the newly painted glass is brighter in the contact area and some small ribs are not physically continuous. This patch includes dark backing; it is not a movable transparent nozzle overlay and does not replace the independent Glass Sluice frost study.
- **Next:** draw a true 2D obstruction profile and use the intended drone footprint, steering and arrest distance to qualify the overhead channel. If retraction is commissioned as a mechanic, separate both nozzle poses from shared clean backing, hold attachment landmarks fixed and use an independent collision envelope. No runtime test in this lane.

<details><summary>Exact ImageGen prompt</summary>

Edit this exact orthographic side-on game crop without reframing. One edit only: shorten the projecting neck of the central olive glass and metal slag hopper by about one third of its currently visible height (old lip about 68% down the image, new narrow dark mouth about 46–47% down). Treat it as a plausible retracted insert within the same huge old hopper: leave the original upper wider body, rim structure, amber hot glass, side fittings and fasteners ALONE, and retain slope and scale as they meet the new cut-off. A slightly flared dull metal collar, dark aperture at the bottom edge, no light spilling out. Restore the released area underneath as the same continuous very dark olive-black clear vacuum; no dangling hooks, machinery, text, brackets, particle clouds, ladders, or route signage there. Preserve all pixels beyond the local neck and its immediate attachment as closely as possible; preserve rectangular dimensions, grayscale black field, no camera change, bottom corner hint of glass stays outside work, no new background. This is a local variant of a single piece of scenery in an existing side-scrolling flight environment, not a new composition. Native-like material grain and narrow edge highlights, no framing and no labels.

</details>
