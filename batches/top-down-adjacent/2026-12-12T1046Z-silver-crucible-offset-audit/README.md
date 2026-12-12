# Silver Crucible · integer east-wing offset audit

Exact [west](https://github.com/techrote/entsta-maps/commit/39a5c7a3d01fc6c53e4c398a7d99368ca903c001), blob `0d69e7b390de0983d7af9160e908325f6c9fe105`, and [detached east](https://github.com/techrote/entsta-maps/commit/2440bbf443f3fbf4feae5271aff30074b2fcd222), blob `dce2661b988d94e34873c659f68fa6eb4ea06c74`. No changes to the native transparent PNGs. Sampled vertical offsets −96 through +96 in 8 px steps while fixing world seam x=1774. Newly uncovered rows count as blocked/unknown, not inferred vacuum. Radius>8 over alpha<16, four-connected components. At dy=0 the apparent central coupler is still unregistered to the upper/lower tips. Moving the east art would shift its coupler by the same tested dy.

[Offsets and per-route results](offsets.json) · [reproduce](offset.py). Counts of admitted outer crossing, center→east edge, center→seam in the 25 trials, respectively: **0 / 0 / 0**. The intended two-camera-space join is not recovered by aligning alpha alone; next author a real open west port rather than slide the tiles until a scenic gap looks aligned. No collider, real transport, or game claim.


