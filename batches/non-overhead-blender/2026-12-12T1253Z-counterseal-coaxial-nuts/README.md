# Last Counterseal · through-bored axle nuts

Starts from [pedestal relief 71b68efa](https://github.com/techrote/entsta-maps/commit/71b68efa65ccead0fcd9ed61edf2e3cbb9b685b9), exact donor blob `742960ba9c109843ec5d7bcc727e085471a693c7`. Replace only the two previously solid nut meshes with closed annular bodies sampling their original outer profiles at mid-depth. Bore radius 144 mm versus axle radius 135 mm, along world X at y=0, z=0.82 m. Original materials, object transforms, attachments, animations, source camera, shaft and journals are unchanged. The outer bevel is approximated by the sampled silhouette; no threaded locking or structural claim.

Blender 4.3.2: both nut-only centreline probes were blocked in the donor and clear after the edit. Both 72-direction rings are clear at 138 mm and fully blocked at 158 mm; manifold edge count check passes. Repeat the inherited 108-frame sweep: observed nut-to-axle intersection falls from seven to zero frames; cartridge/pedestal remains zero and cartridge/journal remains 47 frames. Cartridge/nut separation stays clean in those sampled frames; deliberately offset cartridge still gives 228 overlapping triangle pairs. The axle fits the two nut apertures in this geometric fixture. The journal engagement still needs its own bore and contact review. Not a continuous sweep, thread model, or engine certification.

[Editable .blend](counterseal-coaxial-nuts.blend), SHA-256 `58527d3387162a1a0d4cb901b0c21ddd8bad91fee1e53a2cffe6d07077682d6c` · [seated](frame-1.png) · [service](frame-52.png). [Edit](nuts.py) · [bore evidence](bore.json) · [sweep](clearance.json).

- `counterseal-coaxial-nuts.blend`: `b94cf6a32955e8f2814baf33c68112e62eeb5e3e`
- `bore.json`: `da321cdb1a38215f81bd35ab1b3508072e2f3f15`
- `nuts.py`: `bc452e727be5365e0b49b0bb8a91824e68d8edf7`
- `frame-1.png`: `815964ea308bd2c5f02205ddf8ee6cc2a428820c`
- `frame-52.png`: `549de1eb2ad7ead74b23163de5cd61a7f52c6918`
- `clearance.py`: `e3e5dece558c7fb973f302ad7105e7912ec3d9a8`
- `clearance.json`: `c5a425596344075b283c9274b758d966b27779ad`
