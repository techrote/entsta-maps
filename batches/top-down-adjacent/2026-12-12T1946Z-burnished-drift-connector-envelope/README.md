# Burnished Drift · stepped connector fit envelope

**Draft seam plan, not a tile or finished art.** [Native-pixel trial on dark and cream](connector-envelope.png). The outline tests where a short separate offset fitting could attach while keeping both original RGBA tiles stationary. Current lower sockets differ in height by 73px; preserve the near-aligned upper rail.

- West [Sable Gossamer Step](https://github.com/techrote/entsta-maps/commit/3759a8f41c09e81b2f88c48a282b8f4e8371e151), blob `a84a13af81417fc5a8f341d33f0df07871227e3b`, at (0,0); east [Burnished Drift](https://github.com/techrote/entsta-maps/commit/e75482d7f84058bc26a1224142ca089d4e378c2b), blob `5d7f12b577f3d0837d604e31de72756631714f83`, at (1774,0). Both are 1774×887, unresized. No source bytes were modified.
- The [projected connector envelope](qc.json) contains 2,451 cells: 1,260 currently exact transparent, and 278 west / 647 east attachment witnesses at alpha≥64. Marking this whole envelope occupied leaves the 99px strictly empty and 307px alpha≤1 seam bands unchanged in the 48px join strip. Not a route-width or collision claim.
- In the native crop, the west endpoint is a thin metal lip and the east end is a wider dark tube. A plain diagonal would leave an awkward east stub pointing back across the join. Next design the separate overhead fitting as an articulated stepped sleeve with a short left-facing cap over that stub, staying out of y<338; measure any cap overlap again. Do not shift the entire tile or claim a seamless join. Existing metal opacity remains unqualified.
- Reproduce with [audit.py](audit.py), using the pinned files named `west.png` and `east.png` (Pillow, NumPy). Tags: nadir orbital salvage, seam fit, detached connector, no runtime.

Blobs: `audit.py` `25c8ba96ad31cbb3855ba9dc12c60c3cbe9d8b51`; `connector-envelope.png` `439a2b1827fae1448bb3b55447183591cc259177`; `qc.json` `cf72b73a15c103d827197807e88201c3d854bdad`.
