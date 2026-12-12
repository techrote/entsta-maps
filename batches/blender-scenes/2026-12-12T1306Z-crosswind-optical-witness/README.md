# Crosswind Terminus · optical witness

[Exact scene donor](https://github.com/techrote/entsta-maps/commit/485e75543f9c76678a43009c6abed32af23809b6), blob `f19e52e74d8bd1e00045ec703ddf72c74c0707d8`. Executed the [pinned companion test](https://github.com/techrote/entsta-maps/commit/1ed414cb53a2c52e8e1f3230bdb493ef2e2a6a00) without touching either existing production camera, foil geometry, distant limb or any original object transform. New separate review collection: clone of broadside camera, neutral emissive disc behind foil, x=260, y=210, radius 48 at 728×442. In the saved asset the scan disc defaults hidden and the donor camera remains active. Turn on the review disc and select the named witness camera explicitly.

Actual Cycles renders, 24 samples, same exposure. In the 7×7 tear witness at (265,210), disk-off alpha is zero and disk-on RGB is exactly the same as the no-foil control. Two nearby intact patches show a background increment with the disc lit yet are about 29.5 code values darker per channel than the no-foil control. These witnesses distinguish an open tear from apparent partial opacity in this renderer. They do not measure a physical material's transmittance or prove Godot shader equivalence. Not a production sky change; keep the dramatic overlap only for an optional inspection shot.

[Normal exposure](disk-off.png) · [experimental backlight](disk-on.png) · [no-foil control](no-foil.png) · [metrics](witness.json) · [projection](projection.json). [Editable .blend](crosswind-optical-witness.blend), SHA-256 `7fcb7e1a8625b17722a5eecd75007f64ca3d40a2752a16d74690cd99c7c0bf69` · [reproduce](light_witness.py). For art next, preserve readable holes while adjusting the native lighting independently; use these fixed-camera controls to detect overdone opacity or interference colour.

- `crosswind-optical-witness.blend`: `196fec4a94711217772fa0145d7f383635def34a`
- `light_witness.py`: `bdcb3236c6a7bdb7f76ad2a3782dcd4995da522a`
- `disk-off.png`: `00a81283fc7f8ff4605ab6d255dd9be467f9f8d2`
- `disk-on.png`: `182d90c58cf9b26f9a821a291afac00589c0849f`
- `no-foil.png`: `9faa6eb5c69985dc9b6ca6186f52c5c029694eab`
- `projection.json`: `9c4dd2e73254092418502b5fb7f8df1bd81f8023`
- `witness.json`: `a56d4140eedc4f43d953651aa90440534a868a4a`
