# Foil Drum · portable roller roughness witness

[Two-roller GLB fixture](rollers-roughness-fixture.glb) and [bake script](bake.py); source [Foil Drum burnished rollers](https://github.com/techrote/entsta-maps/commit/8e13b1081394dbf2049bc6108e21689f13684b1b), Blender blob `a623e99dcfee572d5ead4afe4bab3cc5ac7f011a`. Work is on a copy: source, scene, foil and all anchors unchanged.

Baked procedural roughness independently into the existing UVs, two 128×128 Non-Color maps with 4 px margins. The Green channel of each embedded glTF metallic-roughness image matches its baked grayscale source byte-for-byte. Each roller's working band has 15,732 samples in the measured 55–125 alpha-independent gray range, 62 distinct levels, MAE 0. Blender 4.3.2 reimport retained two meshes and UVs on both. [Independent maps](roller-0-roughness.png) and [roller 1](roller-1-roughness.png), [checks](verify.txt).

The 46,544 B fixture transfers roughness, not the original procedural micro-bump (removed from the replacement material to bound this test), actual finish equivalence, or a target Godot render. Keep as a reusable handoff for the artist; no need to ship the full scene just to test the G channel. Later validate sampler/mip behavior in actual Godot and bake tangent normals separately only if they read at target distance.
