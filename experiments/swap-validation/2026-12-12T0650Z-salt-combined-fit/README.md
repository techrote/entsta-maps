# Salt Meridian: combined upper and lower backing swap

[Matched preview](paired.jpg): off / long / short, top to bottom. Left: upper-contact fix only. Right: both fixes, native crop plus full-map scale. [Pinned inputs](source.tsv), [reproduce](compose.py), [measurements](results.json). Six exact Git blobs. Native origin and straight alpha are preserved; the two cleanup supports are disjoint. Native exports are the original plates and local RGBA patches, not this JPEG.

Adding the lower vacuum patch changes 2,756 off-state pixels; unchanged outside its own support in all three states. Pixels over RGB max 40 within that support fall from 280 to 106 in off. Long/short remain distinct beyond the common root and both retain their raised frost silhouettes. The clear central flight strip reads at map scale. At native scale a residual fringe still rides the chain, most visible around the middle and near the anchor, so this is not a clean frost-free swap. A separate hardware occlusion mask plus east backing overscan are still required; the far recovered edge remains at x=1750 on a 1774 px plate. No runtime, collision, or parallax test.

Tags: side-on, orbital, frost, straight alpha, fixed-camera swap, backing hold.
