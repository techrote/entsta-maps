# Inverted Reservoir · near sling separation

11 December 2026 · 22:20 UTC slot · **Fitted alpha donor, not a drop-in overlay.**

[Original broadside](https://github.com/techrote/entsta-maps/blob/477764c2e26ac4e76ab9f5c75b905dda5d7dca01/batches/ongoing-concepts/2026-12-11T2200Z-inverted-reservoir/the-inverted-reservoir.png) 1774×887 RGB, blob `2f13655d2b162187318d86c19634a80ec0e6ee8a`. Exact native source crop [180×220 at (0,650)](source.png). [Dark/light matte comparison](comparison.jpg), source at left.

- [source.png](source.png) · `cd117a039ceca1ebd264b94bd15d258d16cb5de7`
- [raw.png](raw.png) · `9476514297d118e3cfb952e3c8a034b8fe103946`
- [sling-crop.rgba.png](sling-crop.rgba.png) · `c3bd53e3babca4d6ad1e027855989b18f69eb24d`
- [sling-canvas.rgba.png](sling-canvas.rgba.png) · `8d79bec7ed18b38b00132c2b7cfad467afcc3ddd`
- [comparison.jpg](comparison.jpg) · `05041e6dd122cd702f55621b0bbdcb821a97d1ff`

**Tags:** side-on · near textile · true alpha · loop void · fitted crop · backing needed.

Native ImageGen donor is 1134×1387 RGBA. For registration review only, extracted 804×1280 at (164,66), resized to 114×174 and placed at (6,34) in the 180×220 source crop. Full-canvas copy shares the original 1774×887 coordinates and is transparent outside the crop. Fitted alpha ≥128 bounds [7,119)×[35,206) in local crop. 31,870 exact zero-alpha, 7,396 fractional and 334 exact opaque pixels; 6,280 are ≥250. The middle of the loop at (60,110) is exactly transparent. Slight brightening and lip drift remain on the fabric and the ring openings are not source-exact on both sides. The eyelets are fitted with small positional differences; do not move the mounting plates with a swinging cloth.

**Next:** use the original silhouette as the backing mask, not the resized donor. Restore only hidden ceramic/dark wall beneath the cloth and shadow; preserve fixed metal tabs, remove baked visible echoes before the toggle, and keep contact shading separate. No parallax, physical movement or collision qualification.

<details><summary>Exact ImageGen prompt</summary>

Isolate this exact game art prop onto a truly transparent PNG: the two small gray rectangular mounting tabs, both rings, and the single weathered rusty red hanging slack textile strap between them. Keep exact projected geometry and proportions of the two tabs, ring angle, tilt, open U loop and drooping lower fold. Do not redraw a different shape, change the hue, make it symmetrical, or add rope. Remove ALL surrounding stone, dark walls and background, including the very large gap inside the U, plus any shadow on background. Retain the tab metal itself but not material behind it, distinguish thread/fray at edges. Flat orthographic front-on, straight alpha, clean anti-aliasing, no matte, no checkerboard or outline. Keep the geometry intact with a little blank padding, use the supplied source as sole image reference.

</details>
