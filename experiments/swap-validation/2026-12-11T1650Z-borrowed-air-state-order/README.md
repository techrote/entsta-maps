# The Borrowed Air · independently switchable light and screen

11 December 2026 · 16:50 UTC slot · Offline fixed-camera validation.

[Four states and rejected render-order control](comparison.jpg) · [QA metrics](qa.json)

**Tags:** mesh · layer order · local light state · reversible control · discrete toggle · no runtime.

The light belongs **behind** the perforated door. Retain its alpha as-is; change the backing from lit to standby, then optionally draw the screen once. Changing power and screen in either order gives identical composed output, and all seven tested reset sequences returned bit-exact to standby with no screen. With the screen fitted, no lighting change leaks beyond the documented repair support. Clear and fully opaque pixels obey their respective endpoints, and the maximum per-channel deviation from the predicted alpha-scaled change is 0.9961/255 (8-bit rounding). In the tube sample the sRGB luma difference remains 101.46 with mesh versus 157.47 without, readable in the reduced comparison. As a negative control, adding the lighting delta in front of the mesh creates 52.98/255 tube-region RGB MAE versus correct ordering and washes out the lattice.

**Qualified:** one fixed view with two independent visual state bits. **Not qualified:** screen swing/contact registration, dynamic light spill, parallax, input actions or runtime performance. Next: use a declared screen control and independent power control in a viewer; if animated, check coverage and light transmission through each intermediate pose rather than crossfading door and tube together. Screen-off is removal, not an inferred hinge pose.

## Pinned inputs

- `source.png`: [lit crop](https://github.com/techrote/entsta-maps/blob/6b605b0a344475d8db9f56813c4338eb53e7e244/experiments/backing-recovery/2026-12-11T1630Z-borrowed-air-recess/backing-crop.png), `4f1f2275518ee3e42f2c53c07b221117c5157603`.
- `screen.png`: [perforated screen](https://github.com/techrote/entsta-maps/blob/d7040501ba83a2fb6b3a59ac7fb6eb54e9cd6045/experiments/layer-separation/2026-12-11T1620Z-borrowed-air-mesh/fitted-diagnostic.png), `e6b7a3fba5b622b4aebd529176a3fd176925fbab`.
- `standby-backing.png` and `standby-mask.png`: [standby study](https://github.com/techrote/entsta-maps/tree/3d8d7a233b7650e20d5ac55cc4003a1d0d1feda5/experiments/layer-variations/2026-12-11T1640Z-borrowed-air-standby), respectively `bc6c9df1cf3e094677f0b8b8cee6009b5df5d527` and `d025decd98b99eb788e4aa6e0489972e3c983aaf`. All four are 360 × 745 at (1115,15) in the source artwork. No additional ImageGen call in this QA run; exact prompts live with the pinned inputs.

Run `python check.py` with Pillow and NumPy.

- [comparison.jpg](comparison.jpg) · `f4165f581a2771686019864c6fee8734280f0560`
- [qa.json](qa.json) · `b09e67970903c42ad73f2ea6673293b1f8158283`
- [check.py](check.py) · `eda53ff4fdc7252e594cf58fa260b4418fd5e039`
