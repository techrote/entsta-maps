# Crosswind · foil-only light-link witness

[Exact coloured-wings scene](https://github.com/techrote/entsta-maps/commit/fb89108f74e27ee3a1427670252ae1b243981bd2), Blender blob `bbac23f5c904b37c1bc3c7bd70ec8b44ac5b649b`. Tested Blender 4.3.2 Cycles as a scratch prep: same broadside camera, same exposure, 24 samples and fixed room materials. Three renders: optional lights off, unlinked (whole scene), then both lights with receiver collection containing only the two existing foil skins. In the opaque gantry witness (5,964 pixels), mean absolute RGB shift versus off **28.59→0.045**. Upper fractional foil witness (37,127 px) retains **23.65** vs 24.95 (94.8% of the unlinked shift). All three alpha channels identical. This is lighting art direction, not a change to shader transmission or validated Godot behaviour. No original .blend was overwritten; apply the small linking step at next artist wake and repeat the oblique view. Keep a neutral baseline available.

[Off / whole / foil-only](comparison.jpg) · [foil-only native RGBA](foil-only.png) · [setup code](link.py) · [measurement](measure.py) · [receipt](qc.json).

- `link.py`: `c362d6fed757c72c5525b88e8c402064e12b3b5d`
- `measure.py`: `9faf5fd277023c031164cffb83ae09aaa817f1aa`
- `setup.json`: `bd163e9cf6655e48e39ee09b97c2457caedaba33`
- `qc.json`: `e9aaeb2914ba5cca97968455e1758ebaece49783`
- `comparison.jpg`: `867b521356f1613fa1e8ba2e1330670f4ce652c8`
- `foil-only.png`: `b4848f6e0b61e748d5fa93612eb4845b017ea2a1`
