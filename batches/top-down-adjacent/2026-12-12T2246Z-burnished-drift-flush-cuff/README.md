# Burnished Drift · hide the exposed pipe lip

[Dark/light seam proof](seam-check.jpg) · [whole pair](whole.jpg) · [RGBA replacement patch](pipe-alpha-replace.png). The preceding native transparent ImageGen cuff is unchanged. An east-only alpha replacement removes the pipe section sticking out of its receiving face, rather than shifting either parent or laying an opaque patch over open vacuum.

- Immutable sources: [west](https://github.com/techrote/entsta-maps/blob/3759a8f41c09e81b2f88c48a282b8f4e8371e151/batches/top-down-concepts/2026-12-12T1730Z-sable-gossamer-step/sable-gossamer-step.png) blob `a84a13af81417fc5a8f341d33f0df07871227e3b` at (0,0), [east](https://github.com/techrote/entsta-maps/blob/e75482d7f84058bc26a1224142ca089d4e378c2b/batches/top-down-adjacent/2026-12-12T1746Z-sable-east-burnished-drift/tile.png) blob `5d7f12b577f3d0837d604e31de72756631714f83` at (1774,0), both native 1774×887. [Native generator, exact prompt and fitted cuff](https://github.com/techrote/entsta-maps/commit/463f4f483295870d95cb50b7f637e0c0641a5c15) (transparent first-pass generation; fitted overlay blob `7fe46314fac97ad3c6793f51b324e3d1ac9424ca`, placed at (1614,305)). No new generation.
- Exact transform: replace the east rectangle x=[0,36), y=[409,437) with the 36×28 RGBA patch (world x=1774, y=409) **by replacement**, not alpha compositing. Source RGB is unchanged; zero alpha to x=28, moving to native by x=35. Then composite the same cuff. [Reproducer](place.py) / [QA](qa.json). Exactly 931 alpha values changed, no outside changes.
- East's exposed first 24 columns now contain **0** pipe pixels at alpha ≥64, down from **509**; west overlap remains **310**, east **733** of which all **733** remain connected through the overlay to the west. The examined 48-column seam retains its 99 px true-empty aperture at y=[510,609). These counts are shape witnesses, not an engine collision or navigation claim.
- Both contrasting mattes show the clipped left projection gone, while the lower seam and exit remain visually connected at map scale. This qualifies this specific visual repair for comparison, not the full mapset as seamless. Next: lock the tested world placement in the adjacent-map preview and screen the other edge separately.

Tags: overhead / fragmented orbital salvage / masked seam / paired static visual join.

- `pipe-alpha-replace.png` blob `04c7da17fda866418562cbf77ecef9b1cd734489`
- `seam-check.jpg` blob `0490452642bc4542d399ab3215080a77aa7e1d45`
- `whole.jpg` blob `16dc7668578422b0fbdeb93d8f65a924f7ed373d`
