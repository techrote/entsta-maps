# The Littoral Engine · Left near rim

04:20 UTC · ES-009 · flooded interior, foreground occluder, salt crust, reflective waterline.

**Result:** isolated one true-alpha foreground rim. The cutout is useful for testing foreground occlusion at a fixed framing; the generated backing is a study, not a registered scene replacement.

[![Original, backing, bright-field alpha check, and zero-offset recomposite](comparison.jpg)](comparison.jpg)

[Source plate](https://github.com/techrote/entsta-maps/blob/6ecce55e7b9d75271c76d8f47f0b7fee247ec176/batches/ongoing-concepts/2026-12-11T0400Z-littoral-engine/es-009-the-littoral-engine.png), blob `973e7bbc4802a1fc3b07eb2c174deb96087dd266`. Both ImageGen PNGs are unmodified at 1672 × 941.

- [left-rim.rgba.png](left-rim.rgba.png) · `0de37831fc09373c428dc01e125694a52606564c`
- [backing-study.png](backing-study.png) · `f8e451289febf78b94dc4de79de5b2acbff0ba9e`
- [comparison.jpg](comparison.jpg) · `c780ce8dc7ba3b89c545081a51d7fb655d4e5dfb`

The rim keeps the maroon/ivory structure and brittle salt fringe without carrying the shop with it. The PNG contains 1,490,542 zero-alpha pixels, 82,674 partial-alpha and 136 fully opaque. At alpha ≥16 the bounds are [0,228) × [0,941); **all 941 rows** touch the left edge. This is clipped artwork: a horizontal parallax offset needs off-frame paint extension, not an assumption that transparent pixels exist beyond the canvas. The backing plausibly extends the pipes and reservoir, but differs on 1,342,540 pixels at x≥240 (mean absolute RGB error 7.69/255); even close visual alignment in the recomposite does not make the raw backing interchangeable. The window and workshop must stay pinned for layer swaps. No Godot or dynamic relighting checks were run.

**Next:** for a bounded waterline test, leave the source rim parked and use a separate mask around the stair waterline. For runtime parallax, first localize the backing reconstruction and extend the rim with shared overscan in the intended motion direction.

## Exact ImageGen prompts

### Cutout

```
Edit the reference into one exact-size transparent production cutout. Isolate ONLY the salt-encrusted maroon and ivory arch rim clipped to the LEFT frame edge, from the top-left curve via the narrow mid-left contour to the widening lower-left curve. Keep every existing rivet plate, mineral fringe and clip by the frame exactly positioned. This object occupies no pixels right of about x=230 on its 1672×941 canvas. Remove the entire scene behind it, including the distant pipes, awning, ladder, right rim, floor and water; alpha zero everywhere except the left near rim. No reframing, resizing, dark painted void, labels or added objects. Crisp mineral fringes with true partial alpha. The empty transparent area must remain full-size.
```

### Backing

```
In the supplied Littoral Engine full 1672×941 plate, remove ONLY the close salt-encrusted maroon and chalk rim clipped to the extreme left edge, within about 230px of the left. Preserve the whole right near rim. Fill behind the removed near rim with plausible continuations of the existing dark upper ceiling, same horizontal background pipes/wall, workshop deck and green reservoir ripples at the bottom. Leave the awning, ladder, lamp, deck lip, window geometry, filter island and right hatch exactly in place and visually unchanged. Continue existing reflections only where newly exposed. Maintain same orthographic camera and exact frame; no reframing or camera shifts. No text. Full-resolution clean backing plate.
```
