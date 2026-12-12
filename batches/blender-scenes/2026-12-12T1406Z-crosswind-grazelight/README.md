# Crosswind Terminus · pearl grazelight control

[Exact source](https://github.com/techrote/entsta-maps/commit/9f0228853379639160868ba06f8e2624f4e6699c), Blender blob `196fec4a94711217772fa0145d7f383635def34a`. Original full scene and 110 original world transforms unchanged. Independent low-energy cool directional light added to a separate collection; default off. Reopened in Blender 4.3.2, 111 objects, 3 cameras, 7 root scene collections. Two existing cameras read the sail, gantry and distant limb at distinct angles; nothing baked into the primary camera.

Matched 728×442 RGBA renders on broadside: all alpha values identical, with 39,907 partial pixels and 60,436 opaque; opaque RGB average shift 2.25 code values/channel. The restrained rim does not deliver an obviously more magical sheen at thumbnail. Keep it optional; try an angle-dependent foil-colour response next with the same cameras and alpha checks. No physical transmission or Godot claim.

[Editable scene](crosswind-rim.blend) · [on](rim.png) · [off](base.png) · [oblique](spatial.png) · [comparison](pair.png) · [script](pass.py) · [scene checks](scene-check.json).

- `crosswind-rim.blend`: `267f454dea74aa23316e5275d1336d5b3803d857`
- `base.png`: `277510d08038ae9406dc1b996952fd1775813d8f`
- `rim.png`: `6bc363bd41b62f74dced13bfa796f892ca0626a9`
- `spatial.png`: `66143cbe7fd3abf97395408d5d7a4d96be335005`
- `pair.png`: `e2132c6d2b5087871e7cf741a0d423a6006e3703`
- `pass.py`: `1be79f46fa607859abfe9fc0e01423834fe16596`
- `scene-check.json`: `f09792119b6fd49f48509419605903dd94c84d3c`
