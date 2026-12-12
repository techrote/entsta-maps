# Winding Eye · captive pin off-axis withdrawal

Author's [optional captive pin](https://github.com/techrote/entsta-maps/commit/39a8092971924ec26dcd9e17590a6aec5d860e96), Blender blob `a65684d0c0b00b2215a392031268dde679c6a4ce`. Headless Blender 4.3.2 reopens the published asset. Test the actual capped/chamfered shaft and collar, not a simplified cylinder. World +Z is withdrawal; the seated pin origin is now the tilt pivot. Against all 51 fixed mesh/curve objects, evaluate 181 steps at 5 mm increments per alignment, covering signed X/Y tilts up to 8° with 0–40 mm paired perpendicular offsets.

**57 of 77** sampled alignments had no surface overlap across the whole 0.90 m stroke, including centered and all sampled 0°, ±2° and ±5° pairs. **20 of 77** failed: every ±8° configuration intersected the surviving anchor eye, even with no offset (from 0 to 5 mm in that centered trial). The collar did not produce a separate contact with other objects in this test. Angles and offsets are of the modeled assembly; these are not fabrication tolerances, independent all-sign combinations, swept volumes or force claims.

Hand off a guided withdrawal with at most 5° of pre-tilt as the tested preview envelope; align the pin with +Z first if the pose is animated freely. Next test separate tilt/offset signs near the 5°–8° transition if a true loose animation is wanted. No source edit, parallel full model or new hypothesis about original mechanism.

[Exact probe](pin_check.py) · [all sampled results](pin_checks.json).
