# Crosswind Anchorage · angular foil tint control

**Draft / negative control.** [Exact warm-return donor](https://github.com/techrote/entsta-maps/commit/692929ae3b382532c549cb4fdcf6a6f605b14e43), blend blob `4a09712a96352c578ed06ad71c2514134eec9e9d`. Keep the geometry, three cameras, illumination, film-thickness and transparency connections; add a Layer Weight–driven orchid-to-mint multiply at just 0.23 into the foil base colour. [Editable Blender](crosswind-angular.blend), [broadside](angular0.png), [port witness](angular1.png), [isolated foil](isolated-foil.png), [matched contact sheet](review.jpg) (left donor, right variant), [script](angular.py). Render 640×400 straight RGBA, origin (0,0), two matched cameras, Cycles 20 fixed-seed samples. Headless reopened under 4.3.2 with three cameras and no file-image dependencies.

Mean RGB change on changed pixels: 2.28/255 broadside, 1.63/255 port. Zero pixels changed exact-clear membership on either image, but alpha values themselves changed on 26,208 and 17,393 cells (max 14 and 15; p99 on changed alpha 6). A matching material transparency socket is not proof of byte-identical rendered alpha. The visible effect is too subtle to sell the moving sheen. Preserve as a comparator, not selected default or proof of optical equivalence; next isolate transmission and calibrate a stronger angle shift under matched noise and angle sweep.

- crosswind-angular.blend `a059285bc6a648d692885db0c9791b8ec1915a05`
- angular0.png `b9451cc4e3b9e743ba0815da56dee8928c1e20fb`
- angular1.png `5022e16dbf2993dcdee87172c8ebb514bf2df324`
- isolated-foil.png `c94dcd12f62ea0717a7fb6650b8187362f1f657b`
- review.jpg `d48a1d8381efdc8215f7ba69e4befaa3d073eded`
