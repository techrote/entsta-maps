# The Second Sitting · lid-off galley backing

11 December 2026 · 15:30 UTC slot · Fixed-view reconstruction, not a playable hatch.

[Before, raw donor, lid-off repair and re-overlay](comparison.jpg) · [Changed-region mask](patch-mask.png) · [QA](qa.json)

- [Pinned galley baseline](https://github.com/techrote/entsta-maps/blob/948e30e4b10892b59e7ea07709ff48aeee9af4a7/batches/ongoing-concepts/2026-12-11T1510Z-second-sitting/the-second-sitting.png): 1536 × 1024 RGB, blob `7ce5617bf9b97a9f2272340d2b770646739b5e18`.
- [Prior lid cutout](https://github.com/techrote/entsta-maps/tree/8e6fc2cc1cca0d4b46f30a4704f04957b73ecd4d/experiments/layer-separation/2026-12-11T1520Z-second-sitting-hatch): 1536 × 1024 RGBA, blob `7bdb3c7df5599621b464ddeb13edc7fb90ceb20a`.
- [Replacement crop](backing-crop.png): 380 × 400 RGB, paste at (825,380) onto the pinned baseline; no crop-local coordinate scaling. [Mask](patch-mask.png) is diagnostic: the replacement crop already includes the mask blend.

**Tags:** orbital interior · hatch off · local inpaint · fixed hinge · faux depth · fixed camera · comparison.

ImageGen reconstructed the hidden half of the rim and shallow well, not the floor plan. Resample its 1222 × 1287 donor to the pinned native crop, match nearby floor colour and composite through feathered local support. 80,036 pixels changed, zero outside support or in the protected rectangles around fixed barrels, visible pipe and bench corner. The outer feather RGB mean absolute change was 0.259/255.

The continuation reads as one well at crop scale. The pale floor and dark well act as natural contrasting backings for edge inspection. The re-overlay revealed a faint longitudinal floor tint between the hinges in the off state, drift in lid paint/hinge details, and loss of the original cast shadow in the on state. These are legitimate review blockers for a production transition. Neither a physical sweep nor a seal is claimed: the red part is not large enough to prove it covers this opening. Prefer treating this as removal/service access, not a closed airtight hatch. Next: compare a discrete toggle with a separate state-specific contact shadow, and inspect hinge witness match at native scale.

- [donor.png](donor.png) · `647f74ac66eaabea5cb5f7f4e1758f599dc20789`
- [backing-crop.png](backing-crop.png) · `48fd94909bb435502ed9012ba918515e730d16fc`
- [patch-mask.png](patch-mask.png) · `302ebe0ff958f5434eae0ca67065e232c50d8ba0`
- [comparison.jpg](comparison.jpg) · `800afb2255226587bedd595e02c963066ea0a519`
- [qa.json](qa.json) · `599a7399aef7be56027959bbf13b84fc325202b3`
- [repair.py](repair.py) · `44054bcc4a4ae99c3282f4daaed1b70c53d0d7f3`

To reproduce: download the pinned original as source.png, the prior cutout as lid.png (optional comparison), and the donor, then run `python repair.py source.png donor.png .`.

<details>
<summary>Exact ImageGen prompt</summary>

Edit this exact orbital galley crop into a clean backing with the red D-shaped hatch lid and its own cast shadow removed. Keep view, geometry, camera, framing, colour temperature and scale fixed. This is an inpainting donor for a local mask, NOT a redesign. Retain the two fixed small dark brass barrels on the right at their original screen coordinates (around x=337, y=116 and 235 on the supplied 380×400 crop); only remove the moving leaves screwed to the red plate. Preserve the entire LEFT visible half of the old worn circular metal well rim, its current elliptical projection, and the dark pipes and cool recess already visible. Continue the existing rim naturally behind the removed lid to complete the ellipse; the missing right extent should reach around x=330, and the rim's top and bottom remain near y=72 and y=345. Continue only the blue-black well and existing pipe pattern inside the inferred rim; keep interior dim, no new strong light or machinery. Restore warm mottled cream floor above and below the rim where the lid lay outside it. No second hatch, no fasteners or handles across the floor, no red lid, no relocated hinge or altered visible floor, no letters, no labels, and no new cast shadow. Single identical crop with only local repair.

</details>
