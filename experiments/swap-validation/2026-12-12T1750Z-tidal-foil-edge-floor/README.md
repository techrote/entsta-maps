# Tidal Reed Array · independent single-flake swap audit

**Hold movable admission.** [Reference on](https://github.com/techrote/entsta-maps/commit/2245ed21bc0f2b920c15caa344b67849fabb1fb1) Git blob `b93cdc1930e9867f40e43362f93c30a3d56106c5` at native 1774×887. [Pinned single-foil state and layer](https://github.com/techrote/entsta-maps/commit/bd9d674062ead93ed95c9a5f8f3c808dc1072993):
- [off.png](https://raw.githubusercontent.com/techrote/entsta-maps/bd9d674062ead93ed95c9a5f8f3c808dc1072993/experiments/layer-variations/2026-12-12T1740Z-tidal-reed-single-foil-state/one-foil-off.png): `206cf43b0a6459a6d25bd442961006b9f4437370`
- [key.png](https://raw.githubusercontent.com/techrote/entsta-maps/bd9d674062ead93ed95c9a5f8f3c808dc1072993/experiments/layer-variations/2026-12-12T1740Z-tidal-reed-single-foil-state/one-foil.png): `4764ffadc93712b0807978a5128fa953a98af913`

[Whole off plate](whole.jpg) and [native-scale audit crop](crop-proof.jpg) compare on, off, replay, then magenta for the unreachable fractional pixels. Fit origin (340,771), 190×65. 597 changed texels, no changed layer-free scene pixel, three fixed guard boxes (bolt/rock/neighbor) are byte exact. A straight-alpha replay leaves all 509 opaque cells exact. The 88 fractional cells have **38.59/255** mean. At each fixed alpha, solve `on = a·RGB+(1−a)·off` over bounded RGB. Even any physically drawable value at fixed alpha cannot beat **13.31/255** float mean (13.30 with integer compositor rounding); 41 of 88 samples have at least one channel outside that interval by over half a code. **An RGB-only grade cannot solve this shot.**

Native shift stress: 24 offsets ±3/6 px expose the flake over **78–356** unchanged original cells; only one crosses a named fixed guard, but all demand real overscan beyond existing 597 pixels to move convincingly. Don't reserve the clear high flight lane as part of the backing. Next expand only a locally authored fractional receiver boundary around the upper-right flake, while separately solving the actual alpha/occlusion at bolts and keeping the two remaining faces fixed. No new altered art plate, collision, overscan or gameplay admission.

[Script](audit.py), [QC](qc.json). Tags: fixed broadside, exact registration, bounded RGB floor, reject motion. 
- Preview `crop-proof.jpg` blob `e85548c5b7563f7625bb3a6d81f1d1354abee6df`
- Preview `whole.jpg` blob `2b470a7640fa9fd26a7ebed1a1e42e5d3067664b`
