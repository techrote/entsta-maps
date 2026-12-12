# Capillary Dais skiff · dimmed engine root

Use [the exact skiff cutout](https://github.com/techrote/entsta-maps/commit/33dcf72441e99c11639fa8525ba088c76010295a), blob `1f0a6f99b10264dae66dfe02ca54a63d2684864a`, and [native recovered berth](https://github.com/techrote/entsta-maps/commit/58463dd7d72cb8dd29ed7192312701b85a44ba77). Offline full-frame 1774×887 RGBA layer at original registration. Color-only mask `x=[77,91),y=[284,297)` cools the painted bright root and feathers inward. Changed 161 hull RGB pixels, none beyond the intended root; all alpha remains identical. Strong red root witnesses 38→0. The two previews use the same cleared berth. This is a fixed-camera lighting variation, not emissive separation, physically neutral color, or runtime animation; the old long halo wasn't part of the cutout. Next move the recovered hull and author a separate original additive plume instead of baking another one.

[Reproduction](engine.py) · [receipt](receipt.json).
- [skiff-cold.png](skiff-cold.png) · Git blob `d4a9bf690278fb39bab44037408e62fab0c688e4`
- [states.png](states.png) · Git blob `91e50a1be3d6910e094b9da716d12bc32b6889a0`
