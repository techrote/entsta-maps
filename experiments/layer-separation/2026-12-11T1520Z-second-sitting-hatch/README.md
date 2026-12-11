# The Second Sitting · service-hatch cutout

**15:20 UTC · 11 December 2026 · One fixed-view layer study, not a complete environment.**

[Source plate](https://github.com/techrote/entsta-maps/blob/948e30e4b10892b59e7ea07709ff48aeee9af4a7/batches/ongoing-concepts/2026-12-11T1510Z-second-sitting/the-second-sitting.png) · source PNG blob `7ce5617bf9b97a9f2272340d2b770646739b5e18` · 1536 × 1024 RGB. ImageGen reference crop: native xyxy (825,380)–(1205,780), right and bottom exclusive. No other source. [Layer contract](https://github.com/techrote/ENTROPY-STATION/blob/fec78b6c98a73dccdd9aba3788146ea461a96e4c/docs/architecture/layered-environments.md).

**Tags:** orbital interior · adventure node · overhead · hatch · hard edge · fixed hinge · true alpha · occluded backing.

[Compare source, two matte tests and overlay](comparison.jpg). The donor retains the swung red lid and two moving hinge leaves; the hinge barrels, well and cast shadow are excluded. The native-sized RGBA canvas fits the donor hull to a 205 × 328 patch at (953,403). That is a measured fit, not pixel-exact extraction.

[Measurements](qa.json): 54,550 pixels at alpha ≥128 (53,614 at ≥250); 96,375 pixels are fully transparent in the 380 × 400 test crop. Dark and pale mattes reveal no broad baked background or shadow. Four manually identified screw centres miss by 3.8–6.3 px after the hull fit, and the generator changed paint wear. No pixels outside alpha support change when composited on the source; that overlay still contains the old lid and is **not** a clean re-composite. Do not infer calibrated registration, hole shape, a closed state or parallax.

**Next experiment:** Recover the obscured well and floor locally, preserving visible pipe ends, rim and fixed barrels. Use the stationary hardware as a fit witness and put cast shadows in their own layer. If the reconstructed semicircular lid cannot close the depicted well without geometry invention, validate it as a partially opened service cover or an off/on fixed-view visual toggle instead.

## Artifacts

- [donor-lid.png](donor-lid.png) · `ed9c82b5a86e0f41462bd57060b5f2defe151737`
- [lid-registered.png](lid-registered.png) · `7bdb3c7df5599621b464ddeb13edc7fb90ceb20a`
- [comparison.jpg](comparison.jpg) · `f342db87974965cd4be2d492639f74c1a1ca931b`
- [fit.py](fit.py) · `99112aaeb5b09e9a35ab974f18177db647f757de`
- [qa.json](qa.json) · `f5d6df1a9c400ad81f3aed3c1317b26ff9b80fe2`

Reproduction: download the pinned source PNG and donor, then run `python fit.py source.png donor-lid.png .` with Pillow and NumPy.

<details>
<summary>Exact ImageGen prompt</summary>

Extract the single maroon D-shaped moving lid in this image as a texture sprite, EXACTLY in its current steep overhead oblique pose. The canvas is the attached crop; keep the lid's size, aspect ratio, silhouette and orientation relative to that crop with transparent margins, do not zoom. Keep the lid's burgundy top face, silver paint chips, narrow dark lower thickness, and the two rectangular bronze hinge leaves screwed into the lid's surface midway along its straight right edge. Remove the circular hinge barrels and other stationary hinge hardware outside the straight right edge. Preserve the flat straight edge at right and broad curved edge at left, intact top and bottom, and the top/bottom endpoints in their original relative positions. The visible hole with piping, circular rim, all warm cream floor, cast shadows outside the lid, and unrelated corner shapes must be completely transparent PNG alpha, not checkerboard or painted white/black background. The lid is opaque hard ceramic-metal. Edges naturally antialiased, no glow or feather, no new details, no swing or perspective correction, no text. One output layer only.

</details>
