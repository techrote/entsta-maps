# Winding Eye · two-bore pin placement prep

Exact [clevis asset](https://github.com/techrote/entsta-maps/commit/aecd07d33444e9ca937765456021b6a1a725a47e), editable scene blob `72a7cced0a3b3f40fcd895e1dac98d9f907380c3`. No edits to the artist asset. Two different +Z bore datums, provisional meters as modeled. 128-sided test pins, .72 m axial length, sweep 81 placements per condition at .025 m spacing, zero and five degrees tilt, centered and offset. Counted evaluated mesh BVH intersections, not physical fit, continuous collision or solid containment.

Main bore r=3.30 m passes centered at both sampled angles, but offset .15 m gives 46 straight or 42 tilted blocked samples against the bronze race. Main r=3.00 m passes all tested offsets/angles. Lug r=.30 m passes centered straight, but either .03 m lateral offset or 5° tilt fails. Lug r=.27 m passes center and single perturbations, but fails their combination (27 positions). Recommend conservative preview pins, and retain datum witness groups independently. Next test a thinner lug pin at the combined guard and measure undercut to choose a sensible rendered sleeve. No geometry or gameplay approval.

[Probe](pin.py) · [sweep data](sweep.json).

- `pin.py`: `7e5d89bd911a9772be4409e38a6d4a7b4074d0c2`
- `sweep.json`: `a91d25ec8651f489d5132d0d30251f1025ce44f9`
