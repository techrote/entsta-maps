# Vermilion Float · transparent arc backing

Exact [parent](https://github.com/techrote/entsta-maps/commit/23b685ccc676143b322b09ff7924cd4f4cabc85b), RGB PNG blob `faccfc1989fe4af08f0c288437d0164333ba4808`, and [registered RGBA strip](https://github.com/techrote/entsta-maps/commit/9c84d379b6abdd552d1e9449d5d8d20cf94ed970), blob `68908949ab3ee9bbff1aa42785029e97b7fb364d`. Full source 1774×887; cutout 1774×153 at (0,0). RGB vacuum is the rounded row median only inside nonzero strip alpha. 31,542 cells replaced exactly inside the gate, zero off-gate edits; all 31,542 replay exactly on this shared estimated matte. Ship, lower structures and lane untouched. A few tiny bright stars/chips remain on the two-pixel rim (max RGB156), intentionally kept while ownership is uncertain. No top/left overscan; an actual far-layer move would need border reconstruction. Proven fixed-camera operation only. No runtime/collision acceptance.

[Full clean backing](clean-shielding-backing.png) · [original / off / replay](before-off-replay.jpg) · [script](recover.py) · [metrics](qc.json). Next review residual stars on the two-pixel rim separately before expanding the mask.

- `recover.py`: `225edc79b39fe198098942ca6c3d6e0f918014aa`
- `qc.json`: `92a01f3cdaf99bfdfbc81e016c787e559adf42a7`
- `clean-shielding-backing.png`: `84ae4e96a26a4ff692fe0059b24fba6886180bf8`
- `before-off-replay.jpg`: `aa0c947daf9614cf4516412c5e499795aed7aac2`
