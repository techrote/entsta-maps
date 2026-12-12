# Counterseal winch · side-on Blender anchor packet

[Original Last Counterseal plate](https://github.com/techrote/entsta-maps/blob/b3af82fe4093784cadf90b06c9a154b5849a1705/batches/ongoing-concepts/2026-12-12T0600Z-last-counterseal/last-counterseal.png), 1774×887 RGB, `132992108f9da40f79e4ec3c09d561fe75c91974`. [Anchor proof](anchors.jpg), blob `31ad676c35bff7c5fdd8452000e3ef4674a836ad`, 2× display of native crop (1440,565)–(1774,850); source unchanged. Coordinates hand marked ±4 px, read as a side-on datum, not metric reconstruction.

| Witness | Native (x,y) | Inferred use |
|---|---|---|
| A left bearing | (1488,755) | fixed bushing, drum axis start |
| B right bearing | (1579,754) | fixed bushing, axis end |
| C upper chain | (1519,628) | chain overlaps below rest eye, not bearing |
| D gusset joint | (1575,623) | fixed truss attack point |
| E foot | (1527,796) | contact plane, zero vertical origin |
| F beam | (1706,702) | fixed through-frame direction |

A→B = 91.0 native pixels and ~0.63° from horizontal. Use the observed 91:~41 ratio between axis span and mounting center-to-axis height. Split fixed perforated brace and foot, rotating drum/axle, optional free chain, and background rails. Do not attach floor or distant blue platform to the moving prop. Side/rear depth, fasteners and holes inferred. Quality gate: a matched orthographic front with centers within 4 px after fitting 2D anchor/scale, a second view proving 3D depth, and a drum rotation witness with zero fixed foot or C drift. No inferred runtime collision or exact physics. [Mark derivation](anchors.py).
