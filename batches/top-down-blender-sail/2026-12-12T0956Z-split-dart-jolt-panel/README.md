# Split Dart · simulated one-panel pin drive in Godot

First cloth-solver witness for the [published perforated panel](https://github.com/techrote/entsta-maps/commit/5609023fa448e05ab38a086290a8fcfc78a9010c), port-film.glb blob `2714c0bb5b2ebdfec25d806de4deabf66bf6b319`. No scene, shader, pin positions, Blender rig or published geometry changed. Godot **4.7.2**, Compatibility headless, Jolt physics, gravity zero, no collision layers/pressure, precision 8, nominal test mass .5 kg. Used one actual panel surface rather than a PlaneMesh proxy: 1,368 Godot vertices, 2,518 index triangles. Topology and perforations retained; the authored morph is disabled for the solver. Two exact nearest vertices at the existing pin anchors (zero rest offset) are moved per physics frame along the already-authored deployment track using the [Godot physics point API](https://docs.godotengine.org/en/4.7/classes/class_physicsserver3d.html), with the engine's [SoftBody3D](https://docs.godotengine.org/en/4.7/classes/class_softbody3d.html) advancing the other vertices.

| 120-step control | Peak movement of selected unpinned vertex | Max pin error | Largest sampled first-edge strain magnitude |
|---|---:|---:|---:|
| Driven anchors | 1.565 m | 0.00000024 m | 24.35% |
| Static anchors | 0.000163 m | 0.00000024 m | 0.215% |

Both controls were finite. First-edge strain samples only one triangle edge every 20 steps; it is a screening result, not a full strain envelope. 24% is far too stretchy for an inextensible foil representation. Keep the Blender deployment as the baseline shape and test small secondary deformations around that moving rest shape, or more distributed edge constraints, before adopting whole-stroke cloth. No frame time, GPU rendering, calibrated aero/solar pressure, rigid collision/self-contact, moiré or optical/signoff claims. Thin-film and export appearance remain exactly as documented in the previous donor; this run only confirms actual solver motion and pin following.

[Fixture](cloth.gd), [project](project.godot), [moving log](moving.log), [static log](static.log). Put the exact upstream port-film.glb beside those files; run `godot --headless --path . --script cloth.gd`, then add `-- --static` for the static control.
