# Ash-Lantern Loom · near reel registration and overscan

**Fixed-view registration passes. Hold independent reel motion.** The [map-scale A/B](map-pair.jpg) is registered above, +8 px horizontal below; at map scale the flight band reads the same. The [ship-scale crop](ship-crop.jpg), registered left, shift right, exposes the doubled left rim and a disturbed join at the neighboring reel. The apparent motion is a diagnostic composited on the original plate, not a usable alternate state or true clean-backed swap.

## Inputs and reported witnesses

- [Original broadside exterior](https://github.com/techrote/entsta-maps/blob/9d6b79286e2ebdf8005278d5fac7d4e8cdaf0558/batches/ongoing-concepts/2026-12-12T2100Z-ash-lantern-loom/ash-lantern-loom.png): 1774×887, `4102790a2ee94d656ed1aef4d3de6647f1feb3db`.
- [Native reel cutout](https://github.com/techrote/entsta-maps/blob/a4777271de443f63d031e68aaab2834b3eac15ec/batches/ongoing-concepts/2026-12-12T2120Z-ash-lantern-reel-layer/reel-only.png): straight RGBA, 185×184 at (253,146), `28d5672459de6c1911da9ce93e6d9632464753af`. The source and alpha geometry were not altered.
- Original registration replay changed **zero** native RGB pixels. The layer has 11,359 exact-zero cells, all connected to the crop exterior; no enclosed all-zero hole. There are 22,005 source-exact opaque cells and 676 fractional cells. The [dark and pale mattes](edge-mattes.jpg) show an occluded hub/rim contact, with the pale half revealing a small dark fringe. This isn't evidence that dark pixels should be keyed out.
- At +8 x, **1,266 original opaque reel pixels** were left outside the shifted layer's alpha and remained baked into the plate; 22,649 colour pixels changed. Fifteen offsets covering ±12 x and ±6 y revealed up to **2,364** such old opaque pixels (at −12,+6). All tests changed **zero** pixels in the designated flight band y=[361,559) and outside the translated alpha support. This does not certify any clearance, collision, or gameplay.

## Useful next pass

Recover backing independently from the frozen parent before making the reel move: reconstruct the strip between the drive bracket, left flange and neighboring rim, complete the hidden side of the near drum, and extract the bracket as a fixed foreground occluder. Keep the near reel's mount registered. For the tested offsets alone, supply coverage across the reel footprint plus **12 px lateral and 6 px vertical sweep**, including the newly revealed original footprint. Whole-frame camera parallax may need additional outer-plate overscan and is untested here. No replacement background or inferred metalwork was authored on this wake.

[Reproduction](verify.py) · [Exact registration, shifts and preview Git blobs](qa.json). Preview files are JPEG review sheets only; exact comparisons are on the native RGB/RGBA before rescaling. Tags: broadside / overhead reel bank / registration / negative parallax control / clean backing pending.
