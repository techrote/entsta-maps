# Split Dart · signed secondary flex in Godot

From the exact [2 mm Blender foil study](https://github.com/techrote/entsta-maps/commit/0acc6c9b86f93cc345995ebdd4a47910778c68f0), Blender blob `ca7c81b19d478c0f2aa95d9a60d118e19b971d28`. Headless Blender 4.3.2 exports only the two perforated foil meshes and their three position morphs. Blender drivers and authored animations are deliberately not exported. The source asset and material are untouched. [Standalone GLB](split-dart-flex-review.glb), SHA-256 `decd45f756df431c863f59d1bff6b38b2f7a7a6cbd961be0c66c6edc3c24551e`.

Godot 4.7.2's importer returned the three named channels (`Drawn in`, `Secondary flex sine`, `Secondary flex cosine`) for both panels. Setting frame-29 witness weights (0.5, +0.272135, −0.962259) on each MeshInstance3D reads back unchanged to tolerance; negative phase is not clipped by this API. Evaluated numerical reconstruction **from the imported arrays** over 215 synthetic deployment positions and the original phase formula: maximum local point error vs Blender key coordinates <4 nm, zero measured secondary motion at both clevis pin witnesses on each panel. All 2,518 port and 2,508 starboard unoriented triangles match after matching local vertices; 53/58 unreferenced Blender vertices were correctly omitted. No holes are capped or bridged by export. This verifies mesh data and supplied weights, not GPU output, engine cloth, deployed cable motion, the original animation curve, normals or iridescent shader transport.

Reuse the authored deployment scalar for `Drawn in`, drive sine/cosine from the same independent phase, and keep the original material in the render handoff. Next: replicate this with actual rig/scene motion and inspect both sides in a moving rendered camera. In this folder run Blender with the pinned donor and [export script](export_flex.py); use Godot `--headless --path . --script compare.gd`; then `python verify.py` (NumPy and SciPy). [Godot fixture](compare.gd) · [numeric verifier](verify.py) · [receipt](morph-receipt.json).

- `split-dart-flex-review.glb`: `af10e4dfe7b7be3d68d7cbbdee514839f92f193c`
- `export_flex.py`: `53818830c1cd290417f172db21846e19f33c94c6`
- `project.godot`: `f58b803c054728eb8db62080fd106fee3bb5433a`
- `compare.gd`: `e8acbcefe0f250bf3d4d4465cfbb01a3383993df`
- `verify.py`: `eba01904c416e28be1a5a5519898c4703037e564`
- `morph-receipt.json`: `293646c5e23ef7023efdb5d16226fe2d79739f5c`
