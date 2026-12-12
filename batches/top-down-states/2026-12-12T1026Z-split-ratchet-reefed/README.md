# Split Ratchet · foil-clear donor

[Deployed source](https://github.com/techrote/entsta-maps/commit/cbb6b4bebdfe8c7ff50b9e87a7ee56a2d3d73969), blob `dd6313bca06acbe9417a0f6f922dcb7b6c6bbecb`, attached unchanged. Built-in ImageGen edit; native 1536×1024 straight RGBA, no crop, rescale or fake alpha. Visually it has removed the torn flap; it did **not** produce a recognisable reefed wrap. Useful as an isolated backing donor only.

- The two eyelets (1307,223), (1276,663) and gold foil collar (1084,369) each give best registration at (0,0) in a ±22px integer search over 19×19 premultiplied-RGBA samples. Mean channel residuals remain 17.71, 16.83 and 17.20: matching position is not identity.
- There are 1,342,522 zero-alpha pixels and 125,500 at alpha ≥250, none exactly 255. Enclosed clear spans reach 230,342 pixels, 4-connected. Alpha support at ≥16 changes in 11,748 cells including 4577 outside the working foil patch `x=[1040,1250), y=[275,480)`. Light/dark composites show the bare support, but the full generated object must not replace the existing fixed structure.
- Next extract only the verified old foil footprint and retain the exact old scaffold, then author a separate rolled foil if desired. No registered swap, mechanics, calibrated transmission or runtime claim.

- [ratchet-reefed-donor.png](ratchet-reefed-donor.png) · Git blob `e73003e4bac6a4cfd352edb8d3195b2129a31b43`
- [dark.jpg](dark.jpg) · Git blob `01f7f650c4f66f073c4bb6254c87ff3ee4b708b7`
- [light.jpg](light.jpg) · Git blob `1d164e9260afb12ca933261c53da8ba9904a3f4e`

## Exact edit prompt

> Edit the supplied original straight overhead transparent Split Ratchet art, one purpose only: REEF the very small iridescent TRIANGULAR foil on the upper-right fork into a narrow wrinkled two-wrap roll fastened to its existing gold collar. Keep both RIGHT eyelet centers exactly fixed (approximately x1307 y223 and x1276 y663 of the original 1536×1024), and keep gold collar center x1084 y369 as the rooted end of the reefed film. Do not move or repaint anything else; keep dimensions, native view, positions, scale, cropping and angle, near-monochrome patina, all C-ring, branch and cable structure. Recreate no removed foil area except to make it truly empty. Prefer preserving the original straight alpha (zero in spaces, no atmosphere, cast shade, stars, labels or checkerboard). Foil should be extremely thin, folded holographic glass/amber/teal sheen on its edges only. Must be the exact same physical object and two anchors, not a redesign.
