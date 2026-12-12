# Winding Eye · optional captive lug pin

Pinned [original clevis scene](https://github.com/techrote/entsta-maps/commit/aecd07d33444e9ca937765456021b6a1a725a47e), Blender blob `72a7cced0a3b3f40fcd895e1dac98d9f907380c3`, and [helper sweep](https://github.com/techrote/entsta-maps/commit/52f5c6782f6810b6bb0c230de9c58ca9043079be) show the small lug is less tolerant than the main bearing. Design add-on only: shaft radius .245 m, stepped head collar .36 m, centered on exact lug datum (5.184,4.654), +Z up; pin geometry and depth are inferred. All 58 original scene transforms unchanged, existing bearing and detached fracture preserved. Editable opt-in pin uses a closed mesh, with collar kept above the lug; 181 centered sampled positions along +Z (5 mm spacing) report zero surface intersections against every original evaluated mesh/curve. No tilted or dynamic fit claim. Blender 4.3.2 reopened 59 objects, no linked libraries. Clear main bore remains A0 at central witness in both rendered frames; the lug is intentionally occupied when seated. Original separate blade-free design still available.

[Editable .blend](winding-eye-captive-pin.blend) · [nadir seated](seated.png) · [oblique lifted](lifted.png) · [build/sweep](lug_pin.py) · [receipt](sweep.json). Next test off-axis tolerances or a realistic tether attached to the existing clevis without disturbing clearance. No runtime or engineering tolerance qualification.

- `winding-eye-captive-pin.blend`: `a65684d0c0b00b2215a392031268dde679c6a4ce`
- `lug_pin.py`: `8e7c82bfff83571f4931066864b0ab430bd329c5`
- `sweep.json`: `43616f83926a3c39ec217cdf4a99b4f9a41e5b76`
- `seated.png`: `1f2e0e3cd6673e505edc92b9613930a2b5d2c812`
- `lifted.png`: `f444b8518910b0a938370cf16a8e4cdd34a8cb18`
