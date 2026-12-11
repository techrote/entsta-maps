# The Borrowed Air · perforated dryer screen

11 December 2026 · 16:20 UTC slot · Fixed-view separation and open-cell diagnostic.

[Native crop, light/dark mattes and source-overlay comparison](comparison.jpg) · [Alpha measurements](qa.json)

**Tags:** vestibule · human-scale · hard surface · fine mesh · true alpha · multiple coverage · perspective fit.

[Source](https://github.com/techrote/entsta-maps/blob/8b571804998635e524cd66f435a38cf5bf809fc1/batches/ongoing-concepts/2026-12-11T1610Z-borrowed-air/the-borrowed-air.png): 1536 × 1024 RGB, blob `8e774d2748c4cf8fa603f5e5c92398d48531cda9`. Reference crop 360 × 745 at (1115,15). The 871 × 1805 built-in ImageGen donor removes the tube and fixed barrels, retaining a copper ring and regenerated mesh. Warp the four exterior corner witnesses into a 360 × 745 RGBA diagnostic crop. Those points constrain the fit; they do not independently qualify contact or registration.

In the central mesh sample (62,550 source-scale pixels), 894 are fully open, 18,914 at alpha ≤16 and only six at ≥250. The average matte transmittance is 63.31%, versus 1.29% in an opaque-frame sample and essentially 100% outside. At half/quarter scale the mean coverage holds within 0.15 percentage points, while alpha contrast declines (standard deviation 83.48 → 67.25 → 38.45). This is a coverage check, not proof of moiré-free subpixel motion. Both mattes show open mesh rather than a solid cyan fill. The copper latch and mesh pattern are redrawn, and the overlay has a double lattice because the original mesh is still baked in; **not drop-in or native registration**.

**Next:** Make a shared clean recess containing the tube and continuous dark backing; preserve fixed barrels and reveal the far rim before trying a pose change. Use a high-contrast moving stripe to detect false coverage and check hinge screws independently. The open area and light response are artistic, not calibrated. No inferred parallax or runtime claims.

- [donor.png](donor.png) · `d91fd6d3fdfeca7a1e930ebd13240f62274e32a9`
- [fitted-diagnostic.png](fitted-diagnostic.png) · `e6b7a3fba5b622b4aebd529176a3fd176925fbab`
- [comparison.jpg](comparison.jpg) · `1e094411f756c00d1d97fac8d5772d8bf59b6db5`
- [qa.json](qa.json) · `bbd43be188eea6b013309c12801fee29e28d796d`
- [qa.py](qa.py) · `a803d79c0e60d86428a3de717831b5143b1deea5`

To reproduce: crop the pinned source at (1115,15)–(1475,760), save as crop.png, and run `python qa.py crop.png donor.png`.

<details>
<summary>Exact ImageGen prompt</summary>

Extract ONLY the moveable copper/bronze framed dryer mesh screen visible in the exact reference crop on true transparent PNG alpha. Preserve current tall slightly oblique trapezoid, same four outer and inner vertices, same perimeter thickness, and projecting bronze ring latch on left. Preserve fine hexagonal perforations as physical voids: EVERY open cell truly transparent, allowing any future background to show through, with sharp dark bronze wire/metal between holes and natural alpha at edges. Remove absolutely ALL cyan tube, cyan colour cast, pipes, cabinet, wall, shadow outside the door, and those two stationary cylindrical hinge barrels to its right; leave only the plates fixed to the moving frame. Keep ring centre transparent where it lies outside the solid frame and not otherwise occluded. True holes and clear transparent exterior, no black fill, reflections, or checker pattern. Keep this framing and near closed pose; no added shape, intact top/bottom crop with minimal margins, no writing. The reference's cyan light is only visible behind the mesh, not part of the sprite.

</details>
