# The Spool Parish · Upper hand tether

06:20 UTC · ES-011 · rotational habitat, traversal cue, open loops, braided line, bright-field alpha test.

[![Source, backing, isolated tether and zero-offset composite](comparison.jpg)](comparison.jpg)

**Result:** the braid and hanging loops can be read on a light field, with genuine clear space in the visible loop openings. The donor is not registered precisely: the hub hoop and some knots have moved or been redrawn, and a longer rope tail overlaps the hab edge. The clear centre run provides a useful test bed for a slack-line variant, but the anchors are not ready to wire into traversal.

[Source plate](https://github.com/techrote/entsta-maps/blob/ee5fb4c7a1f02203d458a686ed693feca2b5d6ce/batches/ongoing-concepts/2026-12-11T0600Z-spool-parish/es-011-the-spool-parish.png) · original blob `1429f4f2bb93142f56088e0688dee241ef6591b8`. Both unmodified ImageGen outputs are 1536 × 1024.

- [upper-tether.rgba.png](upper-tether.rgba.png) · `cfa7cb21dc533e62839adbb7ae2d1fd156ec3cda`
- [backing-study.png](backing-study.png) · `2628be8b7f91a201cf10f7819967a70ebbfd222e`
- [comparison.jpg](comparison.jpg) · `e7f202f14101eed328aea7e9f05c4d3b3ce323d8`

**Alpha QA:** 1,535,130 zero-alpha pixels; 37,734 intermediate; zero at 255 and 2,750 at ≥250. At alpha ≥16 the visible bounds are [286,1241) × [134,663). Thin details remain semi-transparent; zoomed gameplay crops and bleed tests matter more than treating it as opaque wire. **Backing QA:** the upper line is mostly gone with a plausible restored truss; the raw redraw changes 1,147,423 pixels outside [295,1250) × [120,555), mean absolute RGB error 5.44/255 there. The zero-offset recomposite is a visual test only and not a runtime layer package.

**Next:** keep the left knot, central cage node and hub mount fixed, and vary only a short middle span. Confirm preserved attachment endpoints over the original scene before authoring any gameplay anchors.

## Exact ImageGen prompts

### Transparent tether

```
Edit the supplied 1536×1024 Spool Parish game concept into a true transparent PNG of ONLY the thin overhead ochre and muted burgundy hand line and the closed dangling loops on it. Preserve full-canvas registration. Line starts at the left maroon knot near (330,525), bends around (377,415) and (655,238), passes in front of the central triangular cage's top mounting point near (875,237), ends at the silver hub hoop near (1190,155). Keep each loop open with fully transparent enclosed holes, accurate thickness and orientation. Include the silver hoop but not its large mounting plate. Exclude all supports, ceiling, triangular cage, lower stairs, circular hub, furniture and background. Everything but this complete braided line and loops must have alpha zero, not any coloured field. No zoom, reposition or simplification; no text.
```

### Backing

```
In the exact supplied 1536×1024 Spool Parish image, remove only the upper thin ochre/burgundy hand line and hanging loops that go from the maroon knot at lower left to the silver hoop at upper right, including the silver hoop but leaving its mounting plate and all hardware of the triangular cage. Remove only the braid and loop pixels, reconstructing the very small occlusions of background truss, smoky dark insulation and metal with continuous textures. Leave the left domestic alcove, lower walkway, triangular cage, dark foreground beam, lights, station hub, window, camera and framing unchanged. Do not remove the lower walkway handrails. One full-frame backing without upper tether, no text or UI.
```
