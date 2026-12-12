# Constrain Kiln Weir exchanger depth to source gate

[Original](https://github.com/techrote/entsta-maps/blob/e8fae7b7c3864962db85e2a634dcaf2686dfa2ed/batches/ongoing-concepts/2026-12-12T1110Z-kiln-weir/the-kiln-weir.png) 1774×887 RGB, blob `fb6a2182dd52fa52d6de1f714c9c3ee5c2195962`; [reused ImageGen donor](https://github.com/techrote/entsta-maps/blob/10263f52f73e035b7c5f2688bc9b312483996138/batches/flight-layer-studies/2026-12-12T1140Z-kiln-weir-depth-test/depth-reference.png) blob `810e6f37ca23e367783cded719d091e868fca521`, no new redraw. A hand-traced polygon with inward feather applies 68% donor mix only at exchanger. [Proof](kiln-detail.png) source top, candidate below; [mask](gate.png), [report](kiln-qc.json), [transform](kiln_matte.py). **89,332 pixels changed, zero outside the mask and zero in y≥543 landing/floor.** Local depth reads further back; a colour transition near the ring foot still shows at native scale. Preserve it as an offline fixed-view comparison, not an inferred collision or newly flyable plane. Next refine the lower material transition without touching the lip. Tags: broadside, depth, exchanger, fixed-view, portal lock.

Output Git blobs:
- `kiln-weir-matte.png`: `863d8babfd56e32e1354966c8902c61e58d86442`
- `gate.png`: `6fc03c14df17515e8bef2f97ccbc31721598aa56`
- `kiln-detail.png`: `bd998be40ce34024630ca057c10ccf266effd421`
- `kiln-qc.json`: `e61624ae199b400bc45a97cb8773b1563476ae9d`
- `kiln_matte.py`: `9f01aed84adaa2543322a730e0a5ff3c28f23915`
