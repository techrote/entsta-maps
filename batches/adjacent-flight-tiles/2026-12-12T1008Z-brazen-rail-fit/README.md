# Brazen Evensong: source-sized upper-rail retouch

Uses the [exact cropped-east and seam witnesses](https://github.com/techrote/entsta-maps/commit/7dff0c71e8f5517f582bce67d2533cc0a55cae31) (east `933dc8ed66b8902061f0a58c83bf6703bf29f23e`, seam `7617884379c372a791436c684f37ff2dad0b77c0`). No generated donor spliced in. [Retouch](repair.py) adjusts color over the first 28 eastern columns, y=[126,313), gated to pixels that already have metal-like brightness on both sides. A fuller blend reduced the numeric error more but visibly painted the west support into dark space; it was rejected. The parent west and corridor remain exact.

- Set `brazen-evensong`; west world (0,0) 1774×887; edited east world (1774,0), 1399×887, common native scale and top origin. Test east/west adjacency only, not a uniform grid.
- Changed 961 east pixels. Upper-seam y=[126,313) absolute RGB difference 28.94→26.95; whole border 10.99→10.57. Dark flight band y=[313,607) stays exactly unchanged (0.816 channel error at the seam). Internal edge at the far end of the edit is unchanged.
- The bolted upper rail reads more evenly in the comparison crop, but the western diagonal support cannot carry across with color alone. This is a local finish pass, **not a seamless or playable join**. Next: author a discrete support termination with the opposite edge intact rather than stretching its colors into dark air.

- [east-rail-retouched.png](east-rail-retouched.png) · Git blob `4a50439640c0c4c477c5bb8f7d336b309fe2c86e`
- [rail-before-after.png](rail-before-after.png) · Git blob `e1f7d7c3437406feaaf8cd6709e64d5d0b022a2e`
