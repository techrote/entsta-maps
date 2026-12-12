# Crosswind Terminus: one far limb, two cameras

An editable complete-scene variant from [the 09:06 low-horizon Blender file](https://github.com/techrote/entsta-maps/blob/658177b8e615f98a1e50a4dad760a54896e5837f/batches/blender-scenes/2026-12-12T0906Z-crosswind-low-horizon/crosswind-lower-limb.blend), blob c7f05b2ffa137a582d83483e24297dc232fb4974. The [09:36 probe](https://github.com/techrote/entsta-maps/commit/c7bd2385c0a9a1f2a4b014f35499512e2c7d998d) moved the limb separately for Port Watch; this variant keeps one actual world placement for both art cameras. The broadside height and horizontal center stay fixed, while the visible arc rises to y=.205 from the bottom in Port Watch. 107 other object transforms, the tears, and the distant sphere's shape stay fixed.

One shared world pose alone produced implausible near-object shadows on the far sphere. The final file isolates it from the foreground in two render layers, composited foreground over background. Both main views and separate isolated plates are 728×442; the gantry and foil remain independently editable. Headless Blender 4.3.2 reopened with 108 objects, both layers, both cameras and no external file images. See [reproduction](fit.py), [normalized projection and depth data](fit.json) and [reopen log](reopen.txt). The shadow separation is an artistic device, not a claim about physical planet scale, optical registration in flight, or runtime.

- [crosswind-shared-limb.blend](crosswind-shared-limb.blend) · Git blob `f19e52e74d8bd1e00045ec703ddf72c74c0707d8`
- [hero.png](hero.png) · Git blob `83cc52a005cece63a7e35c1e2e4091ad5456e63b`
- [port-watch.png](port-watch.png) · Git blob `1923c87e350f0505661e6a43de50ae3f7fdecd24`
- [hero-limb.png](hero-limb.png) · Git blob `f874c0411cee19b3c3d1a6a002ddc0b0b9a7240c`
- [port-watch-limb.png](port-watch-limb.png) · Git blob `24850abd81ed8171e47c377e2a24b594afdd8157`
