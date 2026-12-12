# Foil Drum · isolated Godot roughness import

Exact [existing isolated roller GLB](https://github.com/techrote/entsta-maps/commit/43a680eaf836ddaf8c834e3335c1ad184f6aa057), blob `c42fa8e620a3d8d85e554ece1053d9f83175b833`. Standalone Godot 4.7.2 import binds both materials’ roughness textures to **green**; each decodes as 128×128 pixels and both surfaces have 192 UV entries. This is actual asset/programmatic import, not visual GPU acceptance or a normal-map claim. No copied GLB, textures or art source updates. For the next validation use a controlled raking light A/B to see if the roughness change is legible at gameplay scale. Place the pinned GLB as rollers.glb next to the standalone project, run headless editor import then read.gd. [Clean readout](clean-proof.txt).


