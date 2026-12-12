# Capillary Dais · native service skiff silhouette

From [the exact fixed broadside plate](https://github.com/techrote/entsta-maps/commit/98792af396747efb794233cc54ed6d293be62087) (blob `09ce82676576d1444c2e9bc161767ef1d43d439e`). This is a baked scale cue isolated for future amending or replacing the berth, not a completed flying actor. It was manually traced at 4× then box-sampled into an original-size **1774×887** RGBA with origin (0,0). All retained source RGB is byte-exact. Only pixels with alpha zero have RGB cleared. Native alpha bbox (77,279) to (145,305), upper exclusive, nose witness (143,291); 882 opaque and 142 partial antialias cells.

The elongated halo and full plume are excluded, but the brightest engine-root pixels remain. Dark and warm-light composites show small source-background contamination at the aft edges; don't use this as an independent lighting layer. No claim of an original empty berth behind the ship, collider, new placed silhouette or clean re-composite. Next: remove the old fixed halo and hull from a bounded, texture-smoothed backdrop before attempting additive exhaust. [Trace](matte.py) · [matte receipt](matte.json).

- [dais-service-skiff.png](dais-service-skiff.png) · Git blob `1f0a6f99b10264dae66dfe02ca54a63d2684864a`
- [skiff-detail.png](skiff-detail.png) · Git blob `1b346913075414326cca49c85bb82a22089071fc`
- [light.png](light.png) · Git blob `542f16baad730ed32b35a6204670becafae655e5`
