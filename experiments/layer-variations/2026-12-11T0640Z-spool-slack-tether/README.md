# The Spool Parish · Slack tether span

06:40 UTC · ES-011 · traversal cue, braided rope, catenary, fixed anchors, bounded layer variation.

[![Original, ImageGen donor and bounded preview, with matched close-ups](comparison.jpg)](comparison.jpg)

The short midspan now hangs visibly lower and the two hand loops still read. The left truss hitch, central cage hitch, and hardware at the distant hub are untouched in the bounded preview. There is a small kink where the new curve leaves the retained left lead. A larger sag would bring the loops closer to the tube; keeping the change shallow makes this a readable alternate view rather than a wholly new route. No swinging motion, grab reach, or collision was tested.

[Original plate](https://github.com/techrote/entsta-maps/blob/ee5fb4c7a1f02203d458a686ed693feca2b5d6ce/batches/ongoing-concepts/2026-12-11T0600Z-spool-parish/es-011-the-spool-parish.png) · `1429f4f2bb93142f56088e0688dee241ef6591b8`. [Earlier true-alpha isolation](https://github.com/techrote/entsta-maps/tree/6fccbb86c30b6033078bbf4b042ed3fa8bea29c5/experiments/layer-separation/2026-12-11T0620Z-spool-upper-tether) · `cfa7cb21dc533e62839adbb7ae2d1fd156ec3cda`. This run uses the original composite as input, not the earlier cutout, because the latter drifted at the attachments.

- [slack-donor.png](slack-donor.png) · `81afaf62e3bd028a9ab72e2be95a3dfb94c1bfd8`
- [comparison.jpg](comparison.jpg) · `fbed62206932a3d8d87e29c43cabe6f6defa0692`
- [mask-and-metrics.json](mask-and-metrics.json) · `15d84fd9f13ca63a393923b08e2586ba65354ca2`

Both source and unmodified donor are 1536 × 1024. ImageGen changed 1,541,159 pixels outside the short-span mask (mean absolute RGB error 4.40/255 there); unrestricted use would replace much more than the rope. For the comparison only, I combined the donor and original at identical pixel coordinates using the source-space polygon in the metrics file and a 3 px Gaussian feather clipped inside it. Before JPEG export, the bounded preview changed 10,351 pixels inside the polygon and zero outside. The donor is opaque and the preview includes backing pixels: neither is a standalone transparent tether layer.

**Next:** isolate this short slack span on clean alpha, retain both exact source attachment leads, and check for matte halos against both dark truss and bright cage before any in-engine swap.

## Exact ImageGen prompt

```
Make a tightly local edit in this exact 1536×1024 game environment. Change only the little ochre/burgundy braided rope section running from the left steel truss hitch at (656,240) to the central triangular cage hitch at (863,237). Add roughly 25 pixels of sag to this existing rope between these same two attachment points; let the existing two prominent dangling hand loops follow the braid down without changing the count, style, scale or knot texture. The rope has a single shallow catenary and no second old strand remains. Blend braided strand by strand into the existing ends; the outermost 16 pixels of rope at each end, the metal attachments and the other rope sections are untouched. Keep the same pixel framing and unchanged background truss/insulation, hab, cage and lights, walkway and hub. No new objects, lettering, UI, guides, tint or lighting change. Preserve the exact composition and resolution.
```
