# Glass Sluice · hopper obstruction profile

23:40 UTC slot · `side-on` `local-clearance` `manual-silhouette` `not-runtime`

Measured the same two registered visual states from the previous trial, without modifying either plate or the swap. [Extended source](https://github.com/techrote/entsta-maps/blob/f3444f32bd0faa855bf49df677c2a8a22b5f9a86/batches/ongoing-concepts/2026-12-11T1900Z-glass-sluice/the-glass-sluice.png) Git blob `114efabea64150548087dc6d336d11d2ee3a8a1b`; [retracted endpoint](https://github.com/techrote/entsta-maps/blob/6fcea674213cb22a60ea508cd302ab99194615e0/experiments/layer-variations/2026-12-11T2240Z-glass-sluice-retracted-hopper/variant.png) blob `87f893c8dbf6724b47a7e6a132c310f5f8eac932`. Both 1774×887 RGB. Analysis crop is 220×225 at native (845,105). No dropped axes, scaling or pixel changes to either asset.

![Manually traced crop and test footprint, extended left and retracted right](obstruction-ab.png)

For each state I traced a closed outer silhouette on the native crop, treating the dim wall-mounted braces as part of it. [Exact tracing and sweep](measure.py) and [full results](measurements.json). Preview Git blob `8ead77ab89c3c42f8705470bf51e2668b3509bdc`. Yellow line is a flat test path at y=264; sample x=880–1030 inclusive. The box drawn at x=950 is the hypothetical 32×24 footprint.

| Footprint | Centres touching extended at y=264 | Centres touching retracted at y=264 | Minimum clear y across sweep, extended → retracted |
|---|---:|---:|---:|
| 16×16 | 106 / 151 | 0 / 151 | 288 → 239 |
| 32×24 | 125 / 151 | 0 / 151 | 292 → 243 |
| 48×32 | 144 / 151 | 0 / 151 | 296 → 247 |

**Finding:** the local 49 px difference holds for all three test envelopes across this sweep. The overlay reads clearly at native crop scale; at overview scale this is only a local obstacle silhouette, not a new route. The traced lip follows the visible material edge but attachment depth and backing behind it are uncalibrated. Threshold, approach width outside the crop, speed, braking, real actor dimensions and collision remain unqualified. The oldest full-plate registration and fixed-view swap evidence still apply; no mechanics were added. Next: replace these illustrative pixel boxes with the actual planar mover bounds and a braking/turning margin.
