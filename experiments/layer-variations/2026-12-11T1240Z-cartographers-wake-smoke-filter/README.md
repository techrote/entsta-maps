# The Cartographer’s Wake: smoked survey filter

**Study:** Fixed-view material and translucency swap, not a runtime scene. Tags: optics, antique survey station, localised RGBA, smoked glass, fixed donor geometry.

Compare the opaque amber insert and the replacement above an identical stripe matte, plus a light matte. [Comparison](comparison.jpg) · [Measurements](measurements.json) · [Reproduction](compose.py)

The pinned [tripod source](../../layer-separation/2026-12-11T1220Z-cartographers-wake-tripod/tripod-donor.rgba.png) is 1754×897, blob `8ccccda78f67d444e668045a8e801664c0500180` at `887fe9cd196297cae356db1131f7630e5c7dedb6`. It is a separated donor, not registered to the full composite concept, whose blob is `f6cf710983fbca4777ac88a328c0fc6f90511440`. The new ImageGen donor (`33da54736f75d2c3071cfcdac1fd89dcf716aeb7`, 1754×896) has a convincing smoke colour, but its glass centre is still alpha 252–253 and it redraws some hardware. Neither donor's alpha represents calibrated light transmission.

The [registered replacement](tripod-smoke.rgba.png) (`f3909f88e5da0800d9fdecdd7cdb4ccc686d7430`, 1754×897) transfers only the local ImageGen detail and feathers authored coverage inside the existing bezel. 1,840 pixels changed; zero outside the 48×42 inset. Centre alpha 118–128, 864 sampled ring pixels stayed fully clear, and 220 sampled hub pixels stayed near-opaque. The rear stripe is visible in the replacement's inset without modifying the ring or carrier. This is alpha-composited translucency, not optical simulation.

Next: register the separated instrument to the original scene and rebuild its backing locally before attempting any in-game toggle or parallax. Do not overlay it on the still-baked tripod.

## Exact ImageGen prompt

> Entropy Station prop layer test. Edit the supplied isolated transparent bronze survey tripod. Keep absolutely identical canvas size/framing and tripod placement, all three feet, open bronze circular aperture, riveted square carrier at ring right. Change ONLY the orange panel inset inside the square carrier: replace the opaque orange insert with smoky amber transmission glass, clear enough to see high contrast backing through its broad central portion, with a few irregular faint pale etched glass scars and brighter corners. True partial PNG alpha for the glass interior, true zero alpha in the circular ring and outside tripod, opaque bronze (no coloured ground or checkerboard). An archaeological instrument, quiet and practical. No new props, no outline changes, no text. Full canvas not a crop.
