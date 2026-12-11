# Glass Sluice · exact fixed-view hopper swap

11 December 2026 · 22:50 UTC slot. [Ship-area A/B crop](compare.jpg), off left and on right. **Pass:** static full-frame toggle with one application to the immutable parent. **Fail:** movable-nozzle or parallax layer.

- [Original parent](https://github.com/techrote/entsta-maps/blob/f3444f32bd0faa855bf49df677c2a8a22b5f9a86/batches/ongoing-concepts/2026-12-11T1900Z-glass-sluice/the-glass-sluice.png), 1774×887, `114efabea64150548087dc6d336d11d2ee3a8a1b`.
- [Exact published patch and expected endpoint](https://github.com/techrote/entsta-maps/tree/6fcea674213cb22a60ea508cd302ab99194615e0/experiments/layer-variations/2026-12-11T2240Z-glass-sluice-retracted-hopper): 476×298 straight RGBA patch `7c17939a0661c15649eb7f78825d5c739ad397b1` at native origin (735,75); expected full-frame RGB `87f893c8dbf6724b47a7e6a132c310f5f8eac932`. Crop preview 1280×415, `06fc1999a8e867067192b003d0e5f5582975b7d0`.

**QA:** ImageMagick Over once on the original matches the published full-frame endpoint pixel for pixel, changes 38,204 pixels and leaves every pixel outside alpha support untouched. Off draws no patch. Duplicating the patch on top of itself changes 6,630 pixels because of the feather; applying it one pixel right changes 28,261 and changes 147 protected pixels. Thus do not stack the patch or give it independent movement. The alpha has 100,618 exact-zero, 24,510 fully-covered and 16,720 fractional pixels. The newly dark chamber between the lips is *painted backing* inside the patch, not an alpha hole in movable hardware. The fixed upper frame and far crescent are untouched. No independent shadows or lateral overscan provided.

Three illustrative 32×24 image-space boxes centred at (920,249), (950,249), (980,249) had respectively 447, 758 and 664 bright pixels (RGB mean >36) before the swap, and zero after. This is a local legibility witness, not drone collision or traversal qualification. At map scale the shorter hopper is readable; do not infer drawn wall clearance off the selected crop. Author a separate obstruction profile, two real silhouettes, backing with enough reveal margin and an actor-envelope test before moving either pose.

**Tags:** `fixed-view-swap` `single-overlay` `registration-exact` `nonstacking` `needs-collision`.

Reproduce: save inputs as `parent.png`, `patch.png`, `expected.png`, then use ImageMagick `-geometry +735+75 -compose Over -composite PNG24:` to generate `once.png` (parent first), `twice.png` (once first), and `offset.png` (one-pixel right on parent, +736+75). Run [audit.py](audit.py) with Pillow/NumPy for [QA results](qa.json).
