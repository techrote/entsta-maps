# Capillary Dais · inferred quiet parking alcove

Input [fixed broadside plate](https://github.com/techrote/entsta-maps/commit/98792af396747efb794233cc54ed6d293be62087), blob `09ce82676576d1444c2e9bc161767ef1d43d439e`. Matched with the [native skiff layer](https://github.com/techrote/entsta-maps/commit/33dcf72441e99c11639fa8525ba088c76010295a). No resizing, camera change, original ambient capture, or generated donor underneath. At 1774×887, polynomial low-frequency RGB reconstruction was fitted to 3,007 quiet neighboring pixels. It is applied strictly inside the local union of hull and exhaust masks, feathering inward by 7 px rather than diffusing changes into the plate. Actual changed pixels 4077, zero changes outside mask. All 420,438 pixels in y=[325,562) remain exact; arch silhouettes and the foreground geometry stay put. Look at the enlarged before/after for lingering mild tone differences at the lip of the old plume. A pale smooth backing is inferred, not measured; do not assume an on/off pair restores the old exhaust or qualifies visual displacement.

[Reproduce](back.py) · [receipt](receipt.json). Next verify exact position and independently derive original versus replacement exhaust timing/falloff if the skiff becomes movable.

- [dais-clear-berth.png](dais-clear-berth.png) · Git blob `ec043b4c90948d0a5b63f6933e892d3be4e142dc`
- [berth-compare.png](berth-compare.png) · Git blob `9893cce95daab4374365527dc943c25195e58b21`
- [edit-mask.png](edit-mask.png) · Git blob `28f85cd3ce349adff01d49cf2fc7e332568155eb`
