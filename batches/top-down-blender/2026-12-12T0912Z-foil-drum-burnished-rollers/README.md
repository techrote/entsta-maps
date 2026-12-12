# Foil Drum · burnished guide and pinch rollers

[Editable scene](burnished-rollers.blend) · [native 1160×600 transparent nadir](nadir-native.png) · [three-quarter detail](detail.png) · [comparison before](detail-before.png). A narrow material refit of the [clearance-qualified artist model](https://github.com/techrote/entsta-maps/commit/643b34725e39b08e5ca2f2e07af95de1e203e71d), following its [flex sensitivity study](https://github.com/techrote/entsta-maps/commit/811013f3625a3ca8b861137d10df4e61e3c57717). These remain approximate art reconstructions.

Only the free guide and pinch roller get a copied bronze material with a generated local Z roughness wave, 0.24–0.46. The rubbed band catches light against the less polished bearings and foil leader. All object transforms, vertex positions, original foil loss/holes, yokes, service geometry and anchor spacing were preserved. In the 870×450 paired previews, alpha was identical at every pixel in nadir and detail; color differences >3/255 affected 243 and 1,788 pixels respectively. This verifies fixed camera continuity and deliberately small scope, not the native renderer or optics. The saved 102-object Blender source reopened with the independently named material on both rollers. No GLB equivalence claim: procedural roughness needs material baking or a Godot counterpart. [Setup](polish.py) and [reopen](reopen.txt).

Source and reopen witnesses:

```
nadir-native.png PNG 1160x600 1160x600+0+0 8-bit sRGB 726083B 0.000u 0:00.000
088c72c33f23ca283f38afa72845d06083e1fd0d
reopened 102 [('Free guide roller', 'Burnished roller bronze · scoring belt'), ('Pinch roller', 'Burnished roller bronze · scoring belt')]
Blender 4.3.2
Read blend: "/tmp/drum0912.P1XG/burnished-rollers.blend"

Blender quit
```
