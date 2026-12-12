# Tidal Reed Array · lattice behind the visible foil trio

**Fixed backing candidate, hold against parallax.** [Full off plate](off.png) keeps the same 1774×887 frame at origin (0,0). Pinned [original](https://github.com/techrote/entsta-maps/commit/2245ed21bc0f2b920c15caa344b67849fabb1fb1) `b93cdc1930e9867f40e43362f93c30a3d56106c5`; [native matte](https://github.com/techrote/entsta-maps/commit/8024f8660455673e2afac916eade8269a84906d7) `038ab471085f5af3abd33c97d10f07faae00f335`. Native 380×180 crop at (255,706) was the sole ImageGen input; its exact derived blob is `b432f984b34aaa56f099433b962feffc37204e8b`. Inspect [proof](review.jpg): on / off / direct covered replay. The dark openings and gray struts behind central foil are new inferred pixels. Basalt, pipes, actual anchor bolts and original crop edges untouched.

The ImageGen donor (1821×864) is resized to exactly 380×180 for the trial. Anchor correlation near upper pivot and right pipe showed 0,0; reveal-border upright +1,−1; left basal edge −8,+15 and low correlation .694, so don't register the full image or adjust the parent to it. Floor mismatch was quarantined by the cutout support. A fixed origin (340,771) and binary write gate `source alpha > 0` yields exactly **6,842 changed texels** and zero others, flight band unchanged. Native off preview shows thin isolated remnants of foil at the seams and discontinuity between old tears and inferred bars; not a clean geometry solve. The source-matte re-cover is a first registered test, not modeled motion. Next constrain the tiny left-over rim pixels on a native-scale bounded pass, retaining the pin and rock exclusion. No overscan, runtime, collision, or gameplay validation.

## Exact generation request
```
Precise local background reconstruction for this exact 380×180 image; retain its exact frame, material, positions, texture size and view. Erase ONLY the three overlapping iridescent pearly lilac/cyan sheet fragments in the center of the strip, left of the open rectangular rails. Leave the small leftmost pearly scrap, the black basalt covering the lower margin, all rocks, the upper machines and copper pipes, dark upper clamps, lower shelf and the exposed vertical gray rails on right exactly fixed. In the holes revealed where the three removed pieces were, continue the same rectangular steel supports and dark open recessed cavities from immediately right. Dark charcoal empty slots recessed behind the fence, slim gray struts anchored to the already pictured bolts, consistent right-angle geometry; no pale piece outlines or rusty splats. Do not reshape existing support lattice. Exact original side-on crop, dark and quiet, no text, no flags or UI.
```
[Bounded apply and alignment probes](fit.py) · [QC](qc.json). `fit.py reed` defaults to zero translation; original and matte expected in scratch paths given in source. Recreate the crop before running. Fixed view only.

## Output blobs
- [off.png](off.png): `2948b6ca52acb0362d08342e83377d25ec45ee8d`
- [review.jpg](review.jpg): `cf7c9cd54a48d6c5cc54413149ae88f64883a190`
- [donor.png](donor.png): `9251002aeb043a94c4533c66d4bf6fb0c29d7f3a`
