# White Keel Yard: local crane-off backing

ES-018 · 13:30 UTC · Tags: hull ceramic, local backing, cast-shadow removal, contact reveal, fixed framing.

[Before/after, donor and coverage](comparison.jpg). Use the [repair crop](crane-off-crop.png) at **x=0, y=565** in the 1672×941 [pinned concept](https://github.com/techrote/entsta-maps/tree/d4c2c535bbfa3d2afcb5c8a6b26f1c3a20cc00ce/batches/ongoing-concepts/2026-12-11T1300Z-white-keel-yard) (master blob `4e15aa33b17e7414382ae316daa03446d3fdb475`). No transparency is needed in the resulting backing: the [coverage PNG](patch-coverage.png) is a grayscale diagnostic for which bits of source were replaced, not a shadow or rendered alpha layer.

The 800×376 source crop was sent to ImageGen; the raw donor **1829×860** came back without the crane or its shadow but redrew unoccluded tiles by a mean **11.18 RGB levels** in the area the script later protects. Use the donor only within a documented silhouette-and-shadow region with a 15-pixel outward feather and a top guard around the walkway. The accepted fixed-camera off state changes **137,902 pixels**, zero outside the mask and zero in the protected walkway. The final four-pixel outer band changes by **0.60/255 mean, 2/255 p95**. The actual removed item and shadow are not recovered geometry. At 1:1 a faint scuff where the left shadow starts and some invented fine scratches remain; the patch touches the left frame, so it provides no off-screen margin.

[13:20 crane donor and matte tests](https://github.com/techrote/entsta-maps/tree/9138b046774662013ef55a377036298358978ea7/experiments/layer-separation/2026-12-11T1320Z-white-keel-yard-crane) are independent of the backing. A next swap can use that fit over the recovered ceramic, but must recheck shoes, hook, separate shadow and seams. This folder qualifies an offline fixed-view removal, not a seamless moving or Godot package. No gameplay repo changes.

**Reproduction:** `python repair.py white-keel-yard.png clean-ceramic-donor.png output-dir` with NumPy, Pillow and SciPy. It reconstructs the full off-state from the pinned source. Full composite blob: `c724b32d10009d0009a917f1a17c264b0c3c2290`. Crop blob: `c926dc615753a436196e359b59f1f59d69df0cb0`. Raw donor blob: `acf2948f72b6b3629269d7016c7fecd56c79dcd8`.

## Exact ImageGen prompt

```
Edit this exact crop from ENTROPY STATION’s White Keel Yard, in place. Remove only the pale folding crane and its hook, hanging wires, spreader bar, shoes, long blue-grey cast shadow to the right, shorter shadow under the feet and the loose cable lying along the left edge below it. Replace the covered area with a believable continuation of the same flat chalk-white worn ceramic hull surface. Extend the delicate cracks and mottled scuffs already visible in the adjacent regions, matching their direction, grain and daylight. Keep the crop frame, camera and scale precisely fixed. The short section of dark walkway across the very top, its rails, dark seams, bolts and yellow reflectors stay unchanged. Keep all unoccluded ceramic texture as close as possible. No new tile joints, objects, shadows, fog, figures, text, logos, highlights, decals, colour shift or different viewing angle. Show the original crop with the crane gone, not a differently framed view or a new scene.
```
