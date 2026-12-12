# Frost Ratchet · five-hole graphite counterweight

02:20 UTC slot · **Scenic straight-alpha layer, not a production swap.** [Parent broadside](https://github.com/techrote/entsta-maps/blob/1290f929726c665ab036f1fabffdf13fbdf2cda2/batches/ongoing-concepts/2026-12-12T0200Z-frost-ratchet/the-frost-ratchet.png): 1774×887 RGB, blob `b89dbcc2bfad970021362e3f62a6abbfa2fa8e63`. Exact extraction reference x=[826,965), y=[71,211), 139×140 RGB, blob `06441dbb4971a23967a43258067b0af06aaec58e`.

- [Raw 1349×1166 RGBA ImageGen donor](donor.png) `d9eb6c16b11aa3ce136a13e2c7e473d9b5ee5ee1`.
- [Fitted 1774×887 RGBA layer](counterweight-native.rgba.png) `2390bce4d0f456a2a86458a84e7abfe9e821b510`, with 139×140 active crop at (826,71). [Dark/light matte and source witness](matte-qa.jpg) `0d7cfd85de542e6b3c7b24b487382f3d0eb42743`.
- [Exact transform](fit.py) · [QA](qa.json). Target five estimated source hole centres, least-squares affine mapping, premultiplied bicubic resample, clamp alpha `[0,2]→0` and `[248,255]→255`; fractional rims remain. Reproduce with donor.png and the exact parent crop as perforated-crop.png.

All five holes have truly clear centres and remain separately connected to their original clear interiors. Fitted centroids differ **0.48–0.93 native px** from estimated source witnesses; this is aperture registration, not an exact perimeter or mount check. Within the crop 10,715 pixels transparent, 197 fractional and 8,548 truly opaque. At the matte crop the frost rim reads, but the upper edge, bolt-strip contact and parts of the steel face visibly drift; the donor's gray behind the former copper strap is invented infill. At flight scale the plate belongs to the upper silhouette, not collision geometry. Preserve the baked copper strap as a stationary layer, recover a clean plate behind the weight, and refine the outer edge before a toggle. Don't stack this on the original baked panel. No shadow, occlusion, parallax, physics, rights or runtime qualification.

Tags: `flat broadside` `true alpha` `five holes` `scenic counterweight` `clean backing needed`.

<details><summary>Exact extraction prompt</summary>

Extract the ONE nearly rectangular cold graphite plate in the centre of this close crop to a genuine straight-alpha isolated game art PNG. It has five truly open holes, two large across the top and three smaller below; preserve exact hole count, dark space must be transparent not filled black. The lower edge slopes up to the right, rim icy white, top edge near horizontal with tiny tilt. Preserve its distinctive scuffed stone-steel color and asymmetric chamfers. Remove all background including neighboring partial graphite plates, black sky, both rust-copper vertical straps and the overhead beam. A rust strap overlaps the upper-right face: fill ONLY the hidden portion of the same plate face behind it, keep that infill dark gray and very restrained. Do not reconstruct the strap. No relocation, no added holes, no bevel surrounds, no new text, no graphic border or grey matte; naturally antialiased edge. Original flat-on viewpoint, slight trim margin acceptable but keep native geometric proportions. No separate cast shadow. Obey true transparency.

</details>
