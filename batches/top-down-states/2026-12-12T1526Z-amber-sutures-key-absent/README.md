# Amber Sutures · isolate the loose coupling tongue

Exact [transparent source](https://github.com/techrote/entsta-maps/commit/7686a8abccbb5195a2cd9e433ec933f94e9ccc20), PNG blob `cc68ead087c28ce66cb88c721cfe12057f9f34f3`, 1312×1199. One change: remove the already detached brass tongue, saving it as an independently editable, registered 417×210 RGBA sprite at (895,490). Separation is deterministic and does not reinterpret a nonexistent mating surface: the selected gate contains all 52,119 pixels of the A>64 tongue component and none of the other core. Total 59,783 nonzero-alpha pixels removed, including just 31 opaque; no fixed changed pixel, and two 11×11 ceramic/foil anchor witnesses at (106,564), (213,929) remain byte-identical. Disjoint replacement at the exact origin replays all four channels. No generated backing needed under the detached part; the exposed area becomes true zero alpha. Upper slot witness remains median A252, not a through-hole. Plate’s rigid alpha remains a limitation. Suitable as a reversible fixed-view on/off proof, not an attached state, geometry/physics or production game result.

[Key absent](key-absent.png) · [loose key layer](loose-key.png) · [light](light.jpg) · [dark](dark.jpg) · [exact transform](lift.py) · [checks](qc.json). Next establish an actual socket datum before trying a docked pose. Tags: overhead, key removed, fixed anchor, alpha support.

- `lift.py`: `52257123598053a19718779b4b3867197446a32e`
- `qc.json`: `4c96017991586c3a53b1f8e889b0e75de8519444`
- `key-absent.png`: `717162761d677f03292b8d6fde5ceec138c47599`
- `loose-key.png`: `b00fd2cfe24a04105a1aa453ec366c170dbe0c72`
- `light.jpg`: `7bdf6d9510576681860b95246bf4d69687082a32`
- `dark.jpg`: `eb6a158e07708f46414f6f1caa5b676140feddbf`
