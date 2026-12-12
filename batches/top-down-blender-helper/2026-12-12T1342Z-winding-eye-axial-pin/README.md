# Sample Winding Eye axial bore openings

[Exact editable model](https://github.com/techrote/entsta-maps/blob/10263f52f73e035b7c5f2688bc9b312483996138/batches/top-down-blender/2026-12-12T1312Z-winding-eye-bearing/winding-eye.blend) blob `accfbb8815da341f480724d4603733c96cd93a8f`. Independent Blender evaluated mesh/curve BVH. At each datum, sampled 128 vertical rays per ring top-to-bottom from z1.379 to −1.460 in model metres. Main bore: no hits through sampled radius 3.0 m, all 128 hit by 3.5 m. Lug: no hits through 0.32 m, all 128 hit at 0.33 m. This bounds the sampled first wall, **not** the exact limit of a swept pin, not wear allowance, physical scale, collision mesh, or optically calibrated alignment. For the next artist pass, start an independent 0.30 m radius model-pin fixture at the lug; then test off-axis errors and explicit mesh overlap before claiming a clearance. No source edits. [Evidence](eye-probe.json) / [reproduce](pin.py). Tags: axial sampling, bearing, lug, provisional scale, helper.

Output Git blobs:
- `eye-probe.json`: `bf51b78b964b1f01b40699461b6d733d3e403602`
- `pin.py`: `f02d84ea49b9a21ae98643dd70f9c8d245a9458a`
