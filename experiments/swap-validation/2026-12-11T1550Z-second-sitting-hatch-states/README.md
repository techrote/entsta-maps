# The Second Sitting · three hatch states

11 December 2026 · 15:50 UTC slot · Overlay and hit-coordinate witness, offline only.

[Three states at native crop and reduced full view](comparison.jpg) · [Measured results](qa.json)

**Tags:** orbital interior · fixed view · cutout swap · hit area · letterbox · whole-object target · no parallax.

Three source-pinned states use one reconstructed well and at most one visible lid: off, plain, and D-ring. The handle reads as a grasp cue at native crop scale. At a 480 × 320 full view its footprint is roughly 19 × 14 px and dwarfed by the lid. Use the lid as the practical target, not a tiny mandatory ring click. The script uses its alpha silhouette as an offline witness; production still needs an authored interaction polygon and runtime tests.

Seven outputs across repeated discrete state selections were byte-identical to their own baselines; plain-to-grip changed 4,879 pixels inside opaque coverage, zero alpha samples and zero elsewhere. Twenty coordinate probes across four letterboxed sizes distinguish the lid centre, off state, exposed well and outer corner. This is not playtesting. At reduced size the ring is a useful cue, not proof a player will notice it. Native crops still show the floor tint near the fixed hinges and lack the lid's floor shadow. No hinge sweep, seal, side-view clearance, parallax, or animation claimed. Next: try a discrete flip in a viewer using a separately declared hotspot; only then consider animated poses with a fitted contact shadow.

## Pinned inputs

- `scene.png`: [original room](https://github.com/techrote/entsta-maps/blob/948e30e4b10892b59e7ea07709ff48aeee9af4a7/batches/ongoing-concepts/2026-12-11T1510Z-second-sitting/the-second-sitting.png), 1536 × 1024, `7ce5617bf9b97a9f2272340d2b770646739b5e18`.
- `lid.png`: [plain cutout](https://github.com/techrote/entsta-maps/blob/8e6fc2cc1cca0d4b46f30a4704f04957b73ecd4d/experiments/layer-separation/2026-12-11T1520Z-second-sitting-hatch/lid-registered.png), 1536 × 1024, `7bdb3c7df5599621b464ddeb13edc7fb90ceb20a`.
- `backing.png`: [well repair](https://github.com/techrote/entsta-maps/blob/773952ef9f641764fb5b98703342d445a4ea1baa/experiments/backing-recovery/2026-12-11T1530Z-second-sitting-hatch-off/backing-crop.png), 380 × 400 at (825,380), `48fd94909bb435502ed9012ba918515e730d16fc`.
- `grip.png`: [D-ring cutout](https://github.com/techrote/entsta-maps/blob/421b0bf3b705ed1527269a9700aceb86f2620d2d/experiments/layer-variations/2026-12-11T1540Z-second-sitting-lid-grip/lid-with-handle.png), 1536 × 1024, `5c4fff74a0fc19331c46ed4a6483b37891812f6d`.

No fresh ImageGen prompt for this QA-only validation; the input reports contain the originals. With the four files above, run `python check.py` (Pillow and NumPy).

- [comparison.jpg](comparison.jpg) · `a1f598a464a4697cfcd859542715a162f15c7ea5`
- [qa.json](qa.json) · `69dedf3db269efa0b608fa4eb19dfe5fc2bc3b88`
- [check.py](check.py) · `ef62f4b83779cd595412aea1f5340f37180b338b`
