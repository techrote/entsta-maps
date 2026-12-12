# Split Dart · bounded secondary foil flex

An editable alternative to pulling a soft body through the full deployment stroke. Source: [the exact continuous Split Dart rig](https://github.com/techrote/entsta-maps/blob/5855b83728ae3f95af95448658130ecb032fc071/batches/top-down-blender-sail/2026-12-12T0756Z-split-dart-continuous-stays/coupled-split-dart.blend), blob `d4c7b0cf219dd4910d0a661235b592748a1dfc1a`. Its authored deployment remains authoritative. Two orthogonal 2 mm local-Z shape keys give a travelling ripple over the moving rest shape, fading out at roots, tips and existing clevis vertices. No material, lighting, rig constraints, tearing, topology or physical station model altered. This is geometric secondary motion, not pressure, stiffness or cloth simulation.

**Measured in Blender 4.3.2:** 215 half-frame samples per panel, all 5,246 edges in each matched sample. Port and starboard peak incremental edge strain 0.492% and 0.493%, max pin discrepancy below 0.0002 mm, free-panel displacement up to 2.00 mm. The 6 mm trial was rejected at 1.51% peak. These are same-frame incremental deltas, not overall deployment strain; do not directly equate them with the earlier Godot solver's limited first-edge estimate.

**Appearance:** frame 29, Cycles 24 samples, 880×536 RGBA. Headless reopen reproduces the keys and external-image-free scene. Nadir alpha footprint at >16 is identical to the flex-off control, and all 14 enclosed clear areas ≥100 px keep the exact counts. In the grazing view, 67 pixels change alpha support while all 13 enclosed clear areas ≥100 px remain present. The overall silhouette and foil holes read in both views. The effect is intentionally subtle; this is not calibrated interference or Godot material parity.

**Next:** drive two exported blend shapes with the same phase and the existing deployment value in a Godot sandbox. Pin and compare vertices and perforations across the existing pose track. Blender drivers will not be assumed to export. Test the look from a moving camera separately.

[Source generation](flutter.py) · [reopen and filter-off control](control.py) · [strain](strain.json) · [rejected 6 mm](rejected-6mm.json) · [alpha check](alpha.json).

- [split-dart-secondary-flex.blend](split-dart-secondary-flex.blend) · blob `ca7c81b19d478c0f2aa95d9a60d118e19b971d28`
- [plan-flex.png](plan-flex.png) · blob `79864ff6883538e8a8fa783bdb8d2c6a2a036e02`
- [plan-control.png](plan-control.png) · blob `1a89a446803ba1f0ebcc726e62700236f005fe48`
- [grazing-flex.png](grazing-flex.png) · blob `80491447006ec85d5ea957e2a87d13f29b2c4139`
- [grazing-control.png](grazing-control.png) · blob `9df073c1bc8ed1359adc04486815da0bfdb2b21b`
