# The Borrowed Air · dryer standby

11 December 2026 · 16:40 UTC slot · Fixed-camera recess light state, not runtime relighting.

[Lit and standby, with and without mesh](comparison.jpg) · [Measured differences](qa.json)

**Tags:** orbital interior · local RGB patch · lit/standby · same screen · dependent spill · optical hotspot.

[Lit backing](https://github.com/techrote/entsta-maps/blob/6b605b0a344475d8db9f56813c4338eb53e7e244/experiments/backing-recovery/2026-12-11T1630Z-borrowed-air-recess/backing-crop.png), blob `4f1f2275518ee3e42f2c53c07b221117c5157603`, and [fitted mesh](https://github.com/techrote/entsta-maps/blob/d7040501ba83a2fb6b3a59ac7fb6eb54e9cd6045/experiments/layer-separation/2026-12-11T1620Z-borrowed-air-mesh/fitted-diagnostic.png), blob `e6b7a3fba5b622b4aebd529176a3fd176925fbab`, both 360 × 745, origin (1115,15) in the parent plate. The clean lit backing was the exact sole ImageGen reference. Resampled the 871 × 1806 donor and retained only the local darkened tube and its immediate spill; caps and screen stay fixed.

The two states read clearly while screen-on: mean tube-region sRGB luma proxy 168.19 → 66.73/255. Without the mesh it is 222.02 → 64.55. 51,296 pixels changed inside local bounds (109,176)–(276,529) in the crop; zero outside the mask. Feather mean RGB change 0.089/255. The unchanged mesh can brighten a dim sample via its warm metal; this is a colour result, not evidence for an optical transmission coefficient. Trace cool illumination outside the patch remains on both states and is not an independent renderable light. Screen position, hinge fit, swing, actual power behaviour and runtime not established.

**Next:** Validate the four independent state combinations and repeated toggles on one fixed camera. For a polished build author hotspot and low-light cues independently, using the visible tube response instead of changing the mesh state. Check the retaining caps and edges at native and reduced views.

- [donor.png](donor.png) · `d3a1116a1670ce2657aa63ca52bd2aac56cd9432`
- [standby-backing.png](standby-backing.png) · `bc6c9df1cf3e094677f0b8b8cee6009b5df5d527`
- [standby-mask.png](standby-mask.png) · `d025decd98b99eb788e4aa6e0489972e3c983aaf`
- [comparison.jpg](comparison.jpg) · `6f1e81f4ccb97dd02d11b9238fb5a1bc026b64e3`
- [qa.json](qa.json) · `a5af10f4d726e9e0b8a8634d9fb2bfbe23bbc42b`
- [apply.py](apply.py) · `7b32174fcae2cde10f71ca0d80a9ae3a351677a5`

Reproduce with `python apply.py source.png donor.png screen.png` using the pinned lit backing as source.png.

<details>
<summary>Exact ImageGen prompt</summary>

Edit this exact tall crop of an orbital dryer in place. Change the operating state only. Turn the bright cyan vertical glass tube off: retain precisely the same physical length, width, cap coordinates and silhouette, but make it dark gray blue frosted glass with a muted warm reflection from the room, still visible as an object rather than a black hole. Its brief local cyan spill on the deep teal metal inside the recess disappears, revealing the same metal under dim warm bounces. Keep the brackets, both elbows, wear marks and stationary bronze hinge barrels unchanged. Do not move the light, brighten the outer cabinet, introduce an amber pilot, add an object or replace the tube. Same crop, camera, geometry and tonal range, no text, no door or grille. The surrounding dark paint and outside highlights should match as exactly as possible.

</details>
