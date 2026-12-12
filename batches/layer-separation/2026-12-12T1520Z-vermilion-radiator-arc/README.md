# Vermilion Float · far radiation tile arc

Pinned [native parent](https://github.com/techrote/entsta-maps/commit/23b685ccc676143b322b09ff7924cd4f4cabc85b), blob `faccfc1989fe4af08f0c288437d0164333ba4808`. Straight RGBA, 1774×153 at (0,0), with no reflow or scaling. Separate the remote shielding arc, not the nearby ship or carrier. Row median subtracts estimated vacuum; keep 50 strong connected regions of at least 15 pixels before two-pixel edge support expansion. 18,901 opaque exactly match source RGB, 12,641 inferred fractional, and 239,880 transparent cells including wide gaps. Recomposition against the same vacuum estimate is exact on support; not calibrated opacity. The light matte reveals minor dark fringe near chips. Full result has 234 alpha-supported top-edge pixels and one left-edge pixel. **Use only at original placement** until backing is recovered and additional arc/overscan is authored beyond top and left. No movement or collision evidence.

[Native RGBA](radiation-strip.png) · [native corner](native.png) · [light](light.jpg) · [dark](dark.jpg) · [transform](arc.py) · [checks](qc.json). Tags: broadside, far scenic, registered cutout, true gaps. Next recover row-matched vacuum under the exact support; do not remove unrelated tiny stars.

- `arc.py`: `1d1d2bc7ee1940f2f89fcc9aac99a7d8142562d1`
- `qc.json`: `00ae37099802c34438e16d590af23fa2bbd9f4b6`
- `radiation-strip.png`: `68908949ab3ee9bbff1aa42785029e97b7fb364d`
- `light.jpg`: `e905dfc5a74fbca88ab29971815875cb7d219e8f`
- `dark.jpg`: `bb7f18b0f1a6a0ba2d1c3026b36f6a109c8e2e73`
- `native.png`: `692680df06678e000f893fd555b62e8ee0f36d53`
