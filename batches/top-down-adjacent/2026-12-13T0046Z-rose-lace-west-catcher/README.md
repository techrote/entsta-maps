# Rose-Lace west catcher · detached neighbor, draft seam

[Exact parent](https://github.com/techrote/entsta-maps/commit/00b2a0249783c47676cac8fc651418fc51da4958), PNG blob `9841b805932e00c4c676cf97b08b362c636a27ab`. Reference input is its native x [0,235) west strip. [West candidate](candidate.png) is untouched ImageGen RGBA, 1774×887 like the parent. Proposed integer placement (−1774,0) relative to parent origin. No rescale, mirroring or parent modifications.

[Dark full pair](pair-dark.jpg) · [Light full pair](pair-light.jpg) · [Native seam](seam-light.jpg) · [Exact strip profiles](qc.json). 1,028,428 exactly clear pixels. The common all-zero-alpha strip corridor includes [385,887), 502 px vertically across both 12 px border strips. The design leaves it wide and can read as separate salvage bodies on one approach. It **does not join mechanically**: the parent edge has alpha ≥32 at y [59,76) and [110,126) but the candidate's last 12 columns never reach that threshold. At 24–36 px inset the candidate adds four prong rows unrelated to the two corresponding edge bands. The lower terminal also stays separated. Slight almost-transparent edge noise and near-transparent foil fringes are visible on light matte, with only 499 fully opaque pixels overall. No collision, world-scale estimate, runtime or overlay qualification. Keep this as the detached west neighbor; only fabricate a bridge if a future scene specifically needs a contiguous structure.

## Exact prompt

```text
This transparent narrow reference is the WEST edge of an existing original 1774×887 overhead solar sail layout, its very left edge is the plane of the join. Create the NEW TILE that would fit LEFT (west) of it with no overlap, wide 2:1 canvas, strict flat 90 degree nadir. At the far-right edge of your new tile, two tiny old bronze open-ended horizontal coupler prongs connect at y approximately 7–9% and 12–14% of picture height, both continuing left into one skeletal boom. Leave the entire right edge for y≈17–81% clear alpha zero for the broad through-vacuum passage. At y around 90–95% end a separate lower branch just short of right edge (an intentional detached air gap across from the second old clevis). Beyond the left half, open into a varied skeletal spool-and-cable catcher: an open holed oval rack above, torn very thin warm-rose pearl solar foil wrapped around a couple of lower spars with delicate shadows NO baked shadow in vacuum. Keep visual scale of hardware similar to the reference. The upper branch and the lower branch must remain separated across the whole image to leave a diagonal open channel through. Outward left edge clears finally. No starfield, landscape, planets, pebbles, signage, rooms, text, horizon, perspective, background color or checkerboard. Output TRUE transparent straight RGBA, exposed holes and vast negative space alpha zero, foil partial only, solid metal opaque. Do not paste the reference strip into the new tile or redraw its old composition.
```

- candidate.png: `86c571139bfe0ddb44d82e705a28f2eca777182b`
- pair-dark.jpg: `4748bb314cb6c758d984798e487d75bfd5833a02`
- pair-light.jpg: `d9c8c23f7c39d3ed00cf76fd915e92c86571e8d1`
- seam-light.jpg: `9e6af0eb9abc196cc30d314bb84c32974b4e6bba`
- qc.json: `557428c063c4eeef493b90d0586e6ed8f7b104f3`
- qc.py: `fe931e80be7ab1dd3ebd9a21e4a3685a4d578e58`
