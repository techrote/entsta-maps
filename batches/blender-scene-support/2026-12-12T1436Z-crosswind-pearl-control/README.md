# Crosswind · isolated angular pearl witness

Exact [grazelight donor](https://github.com/techrote/entsta-maps/commit/97dfa21cf5f5e64de681fcb76ced676b8b9d6c69) native Blender blob `267f454dea74aa23316e5275d1336d5b3803d857`. Same geometry, transparent shader mix, camera, lighting and exposure. One support-only variant: Layer Weight facing drives a low-strength cool→teal→violet emission ramp on the existing foil's opaque branch, not a change to its transparent branch, silhouette or lamp. Actual matched Blender 4.3.2 CPU Cycles renders, 728×442, 24 samples, zero alpha changes; 40,505 fractional pixels shift an average 1.28 code values/channel versus 0.012 in opaque pixels. Max anywhere 29. Still a subdued shimmer at wide angle; when increasing intensity use an oblique camera plus a held-out foil tear as a shape guard. No optical equivalence, additive LED claim or runtime shader work; branch experiment on the render script only.

[Matched pair](pair.png) · [pearl variant PNG](pearl.png) · [reproduce](pearl.py) · [measurement](measure.json).

- `pearl.py`: `5d3e733978c5e1b58da4909b9bb625cf3edd7af5`
- `measure.json`: `82e84ced7ffa768158f44356c7d358ccb4e3dbaf`
- `pair.png`: `0295b049dd355170783f6e52f6bfd57741a08a61`
- `pearl.png`: `63e59439fb265790e11bfec5a71668181764772f`
