# Saltglass Sounding · bounded east seam control

Pinned [untouched parent](https://github.com/techrote/entsta-maps/commit/103f9dd2fafe2eb938a7bd06f11c1102745306a3) PNG blob `2e596aa5f83a7d3f95dbce32983e191e62f697fe` and [east donor](https://github.com/techrote/entsta-maps/commit/b7e2d0e763f81a0cf248bfff9985125c8118799e) PNG blob `86c143bd3aeb20e5603b5a54a1930813a10d0633`. Two 1774×887 RGB tiles; east grid (1,0), origin (1774,0), unchanged scale and y-origin. One-column edge-colour bias tapers over 56 px with cosine falloff at y=[337,376) and [655,777); exact transform in [fit.py](fit.py). No new generated pixels, parent untouched; 7,676 east pixels changed, all 199 rows of flight y=[376,575) remain byte-identical and 48px guards still ≤30 RGB max.

**Adverse/hold.** Native join review ([before left, after right](seam-review.jpg)) still shows the silhouette step and a stretched upper seam streak, even though edge RGB error moved 42.05 → 1.44 and 15.15 → 0 at the boundary. Edge colour alone is a misleading acceptance metric. Keep the original east candidate; next isolate the upper winch and lower rail silhouettes for shape-aware refitting or regenerate within each local gate. No collision, playable adjacency or seamless claim.

[Trial tile](east-fit.png) · [metrics](metrics.json). Tags: side-on, saltglass, east, seam-control, hold.

- `east-fit.png`: `d620625a8b9f2ddff396c1350a495472e1823f2f`
- `seam-review.jpg`: `8d15289db5a7a502a95e95eb95a6211125dbfa90`
- `fit.py`: `b3357de2aaac5bb508b264c7af3a52acb936ccd1`
- `metrics.json`: `7c6c262b85d69f94657c4313242baaab734b8a1b`
