# Silent Condenser Drift · empty scout backing

[Exact 1774×887 source](https://github.com/techrote/entsta-maps/commit/8100016bd0e6173ea05c6868a13c110d8a9c2cf4), blob `b95dddaa71e4100e3b9c00552b86430b5b666785`, plus [exact native scout RGBA](https://github.com/techrote/entsta-maps/commit/a938f512f0b4e4072f732bbd2ab7db5854e52550), blob `f646c8102b0cafadc0c8bc3d2bfb0506f40805ef` at (1320,420), size 110×46. Replaced only the nonzero-alpha gate using rounded row medians from the two outer vacuum margins. All 1,236 changed RGB pixels are inside the gate; zero outside. No shift, crop or edge padding in the full plate. Native off patch is clean at review scale, though rim max RGB 17 versus the replacement's max 12 shows a few residual differences. Replaying the exact crop returns all 1,236 supported pixels exactly in 8-bit RGB. The extractor also used the same matte estimator, so this checks registration/custody, not independent backing authenticity or light-ground spill.

[Native empty backing](backing.png) · [original / off / replay comparison](before-off-replay.png) · [reproduce](recover.py) · [metrics](qc.json). Tags: broadside, flight-vacuum, scout, fixed-view backing. Next validate on a shifted placement and decide whether the engine plume needs its own flare layer. No parallax, overscan or runtime claims.

- `recover.py`: `27eeca676d04279cf321d98ab2b604a3ffd4ad99`
- `qc.json`: `1fb6e0147766886bf811b0b957d9d36c7e1a4b40`
- `backing.png`: `df5e990906d3d47217de110e89d5382ad1e30b06`
- `before-off-replay.png`: `ab9fa2673a828c5052eedc85ff695b7f97de7a60`
