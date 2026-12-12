# Compare Split Dart foil and opaque nickel in two cameras

[Exact Split Dart secondary-flex donor](https://github.com/techrote/entsta-maps/commit/0acc6c9b86f93cc345995ebdd4a47910778c68f0), blob `ca7c81b19d478c0f2aa95d9a60d118e19b971d28`. Frame 1; camera, lights, geometry and exposure held fixed. The only rendered A/B variable is foil vs opaque neutral nickel (linear RGB .42/.43/.44, metallic .72, roughness .31) in the original foil slots. Blender 4.3.2 CPU Cycles, 20 samples, 572×348 native RGBA, no composited background in native renders. The saved copy retains original foil by default; nickel material is stored as an optional control. Light/dark comparison files inspect the canopy independently of background. 

Both show real shared alpha-zero holes; largest enclosed common hole is 1,685 px in plan and 888 px at grazing. Foil alpha is lower than the control at 50,162 plan pixels and 26,338 grazing pixels within common support. Mean RGB difference is 10.86 / 11.64 levels respectively; front/side colour response remains visually subtle. This distinguishes optional foil translucency from open holes under these two poses, not physically calibrated optics or shader export parity. Next test controlled warm/cool incidence while keeping this opaque control. Tags: sail, thin foil, two-angle matte, steel control, exact geometry. 

- [split-dart-ab.blend](split-dart-ab.blend) `604537258e3e4e60ee3739bbaf9aa71c0c400048`
- [plan-foil.png](plan-foil.png) `80a71861bc4abdf2bacbdc8e81bd68b0dab91a45`
- [grazing-foil.png](grazing-foil.png) `6e69330bd9cccedea0242a5f355131e101ddf743`
- [plan-metal.png](plan-metal.png) `cdbc1ce9432f847e3f2de55470ae4524468ecd07`
- [grazing-metal.png](grazing-metal.png) `8e2d4f23f6bce15f5df8e22569dec70d5ee29119`
- [plan-dark.jpg](plan-dark.jpg) `04e56a181ee67f0390556422deb5b8abbc0e7d26`
- [grazing-light.jpg](grazing-light.jpg) `a81be1d3040219b114ba1e5fc6b46bc92580320b`
- [comparison.json](comparison.json) `4a3f862b3cbe48d9aaf3972d3ce174cf558ba3e0`
- [matte_ab.py](matte_ab.py) `42aef06c127f415dd76ad3b3af8eb0314521b197`
- [compare.py](compare.py) `122f2824d04b9fd494d9521c28a962c10740dbbf`
