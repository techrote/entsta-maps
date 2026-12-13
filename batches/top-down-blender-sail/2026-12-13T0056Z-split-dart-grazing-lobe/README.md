# Split Dart · grazing specular supplement

Test a selective weathered glossy lobe instead of scaling the foil base hue. [Exact balanced-rim donor](https://github.com/techrote/entsta-maps/commit/3fd06682b6bf8133a1d86b2963d2c078e2b48c99), Blend blob `80949e9fc1329fb83ed1ced151a91d605ed984f1`. Keep original transparency Mix Shader and Thin Film socket, lighting, topology, transforms, cameras and exposure; insert the named low-weight glossy group only on the reflecting branch. The original foil is the exact left-column control. This is artistic, not calibrated interference or engine equivalence.

[Editable Blender](split-dart-grazing-lobe.blend) · [Native transparent nadir](lobe-nadir.png) · [Same-light upper/underside/nadir A/B](review.jpg) · [Generator](lobe.py) · [Raster check](qc.py) and [numbers](qc.json). Cycles CPU 510×310 RGBA, 24 spp seed 17, no denoising. Blender 4.3.2 reopen confirms 42 objects and no exterior image paths. Mean fractional RGB differences 2.55/255 upper, 1.93 underside and only 0.053 nadir. The upper sensitivity is greater than the earlier base-tint control and does not wash out the tear contour; still a subtle sheen. Both mattes show preserved holes; no clear-membership change. Fractional alpha does shift in the oblique renders (maximum 14/12); don't swap this as an alpha-identical state. Keep balanced-rim as default until a calibrated sweep or stronger test light shows sustained directional benefit. No runtime or orientation-independent material approval.

- lobe.py: `bd3049b3110ba3db4c1710249bfd41ae9fcb0139`
- qc.py: `63c7e9dd0ea87c9a1f54b80c770ffd8532a9fa1f`
- qc.json: `120cc72cc6e8f7c628bca944325c29163f35b835`
- review.jpg: `59e7fe80550cb4ac21729cf5d2c8311870620084`
- lobe-nadir.png: `c1c8d2604d0a75525b97e82276a3bda6f9758a9f`
- split-dart-grazing-lobe.blend: `b5cfae468a14478f0d8c12cbbb59a91612cc4be5`
