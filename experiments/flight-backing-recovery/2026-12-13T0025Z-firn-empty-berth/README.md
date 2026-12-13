# Firn Gate · empty berth backing

[Exact source](https://github.com/techrote/entsta-maps/commit/a6be5c6b723696b6dc7f159fb6d6d3d11fb69701), PNG blob `08326d4b2a9a954e2f118ffb6e7fb0cdfd6b34f3`, and [registered shuttle mask](https://github.com/techrote/entsta-maps/commit/074658142fef63a90daf7a5fccbed0ba0aa86b22). [Native patch](backing-patch.png), top-left (1620,317), size 103×37, source camera 1774×887. [Before/after witness](review.jpg) · [raw generated context](raw-empty-context.png) · [reproducer](patch.py) · [QC](qc.json).

The contextual ImageGen removal was resized to the original 300×200 crop at (1474,242), then restricted to a softly expanded version of the exact cutout mask. Global color/geometry outside that repair was not imported. At full resolution 2,839 RGB pixels changed: none outside the patch, none in the flight band. Front rails align visibly across the repair and the adjacent amber light stays in view. Some small wall details are inferred. This is a fixed-camera backing candidate, not a measured architecture view, alpha halo correction, clearance or a moving replay. Next check with the shuttle on dark and light mattes and test one lift height.

## Exact edit prompt

```text
Precise local object removal in this same attached image. Remove ONLY the little cream and red ship parked on the right inside the dark berth, approximately between 51% and 80% of picture width and 41% to 53% of picture height. Reconstruct only the dark gray backing wall and low dark platform line that occluded pixels imply; extend the exact lines from adjacent pixels at the same heights. Preserve the amber small light just left of the ship, front rail, brackets below the ship, all bolts, and all shape and perspective everywhere. No extra lights, paint lines, geometry, labels, scenery, or people. This is an empty berth variation from exactly same camera. The whole image register is important; no crop/rescale/shift on artistic grounds. 3:2 fixed image.
```

- raw-empty-context.png: `f26661901d2c3119369bc6f1fc33089505bbedfc`
- backing-patch.png: `5648ae11ffa8c9f061d3af8d09f7bf35987118e5`
- review.jpg: `765af304825d0929599d8ab1295e43351a7cc515`
- qc.json: `e6b5121ec4e5cf6e5a89a40201b6af640b798857`
- patch.py: `22f988c1ad8f926f077ae87e1f80b870ec7f33ce`
