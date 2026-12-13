# Firn Gate east · structural seam registration audit

Decision: **HOLD** as a mapset join. Do not slide either complete tile up or down. The apparent repeated radiator profile is not a literal repeated pixel strip, and spatially different seams prefer incompatible offsets. Use a new registered upper and lower edge repair on the extension, not a global shift or a recolour.

Sources are untouched ImageGen plates: [parent](https://github.com/techrote/entsta-maps/blob/a6be5c6b723696b6dc7f159fb6d6d3d11fb69701/batches/ongoing-concepts/2026-12-13T0000Z-firn-gate/firn-gate.png), blob 08326d4b2a9a954e2f118ffb6e7fb0cdfd6b34f3; [east candidate and source-scale seam](https://github.com/techrote/entsta-maps/tree/84330b3bab1cb08b6e489d8e0a6c1620eda1a223/batches/adjacent-flight-tiles/2026-12-13T0008Z-firn-gate-east), tile blob e3a11ac91c0a96d9ae1edd6a6fcdc73c7b081028. Both 1,774×887; coordinate transform (1,774,0), original adjacent strips left/right following that set ID.

| Witness | Direct seam RGB MAE | Best independent candidate row offset | MAE at its independent offset |
|---|---:|---:|---:|
| Upper radiator, rows 8–234 | 50.19 | +20 | 44.44 |
| Flange, rows 238–295 | 55.10 | +19 | 29.89 |
| Front berth, rows 302–376 | 33.27 | −16 | 23.85 |
| Lower block, rows 607–809 | 18.17 | +41 | 13.84 |

These are uncalibrated RGB column-loss minima over up to ±42 rows, **not** geometrical offsets or seam instructions; the lower minimum at the bound has weak registration confidence. The paired 200-column radiator windows look broadly repetitive but only 0.67% of pixels were exactly equal and the normalized horizontal-gradient correlation was 0.007, so the audit does not support a literal copy. Native first/last touching columns are the actual seam test. The across-tile 180-row visual route remains intact at rows 420–599, max RGB 1 and 2, but this says nothing about collision. No source editing/rescaling/re-rendering this pass.

[Reproducer](audit.py) · [Measurements](audit.json). Next: generate a local upper flange/berth repair and a separate lower-block edge plate against the exact native witness, while protecting the registered route and east-tile interior. Recheck touching-column structure and both outer silhouettes before selection.
