# Shale Reed · lower foil release

Exact [original ImageGen module](https://github.com/techrote/entsta-maps/commit/3e31f19b5b880e79afb8daafc0263684519826b0), native PNG blob `58fadb05d8ce86d7f8b7db0671209c0b8364d1e1`, 2172×724 RGBA. One functional change: the damaged lower membrane is cut loose, leaving a narrow pinned perimeter remnant. The upper sail, center signal cords and brass docking tongue are untouched. Exact bounded polygon mask, no generative redraw or scaling of the fixed module. The two mount patches centered at (1280,531) and (1762,532) are byte-identical (242 pixels checked). Gate removes 23,411 supported cells, 23,400 fractional and 11 opaque, all now transparent and none from the pre-existing empty background. The 610×215 moving foil crop is placed at (1210,485); disjoint supports reconstruct all four source channels exactly at that origin.

[Released fixed state](cleared.png) · [moving foil layer](removed-foil.png) · [light before/after](light.jpg) · [dark before/after](dark.jpg) · [transform](release.py) · [metrics](qc.json). Registered fixed pair, not travel or renderer qualification. As with the parent, rigid material alpha is still not uniformly opaque; the tear edge near the brass pegs remains partly inferred. Tags: overhead, detachable foil, fixed anchor, real alpha. Next test the removed foil on a rotated/translated preview separately from the fixed rail.

- `release.py`: `6b9e5a42814ce1c41ac850ce08e00dd041283d6f`
- `qc.json`: `95256d4a5e298e091c81ccfd276ada50f3d7a6ec`
- `cleared.png`: `d8fbdf1f0e2cb345632bbc0fc851e08a8c620c20`
- `removed-foil.png`: `15002f7ecf02657815c7a98717ab0b41007c1669`
- `light.jpg`: `9ca310c11aa6c1a129814a1ff384bfe3a624b387`
- `dark.jpg`: `37eab0f00fc200bb3159fc88f3305253139ea69e`
