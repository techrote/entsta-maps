# Saltglass Sounding · cold-beacon variant

[Exact side-on source](https://github.com/techrote/entsta-maps/commit/103f9dd2fafe2eb938a7bd06f11c1102745306a3), blob `2e596aa5f83a7d3f95dbce32983e191e62f697fe`. Two amber dock beacons become visually distinct cyan; the cargo crane and small craft remain warm. This is a fixed-view colour-state study, not a gameplay state machine or lighting implementation.

Both native plates are 1774×887. Full-frame donor redraw changed 1,550,020 pixels, so it was not used as a replacement scene. Instead, take the unchanged source and blend the donor only within two 22 px radius circles, feathered over the outer 7 px, around the source emitter centres. Donor emitter centroid shifts were 0.39 and 0.65 px; edited 2,903 pixels total. Zero changed outside the mask and zero inside the original y=[381,575) open flight band. The surrounding platform pixels, sails and sky stay fixed. Next: lift the lamp plates into two separately registered overlays and test their readability at player zoom if this palette is adopted.

[Native result](saltglass-cold-beacons.png) · [top original / bottom cyan detail](comparison.png) · [mask](mask.png) · [donor](donor.png) · [transform](bounded.py) · [receipt](receipt.json). Tags: side-on, orbital-approach, dock, beacon, bounded-variation.

Exact ImageGen prompt:

> Edit this exact fixed-camera 2D side-on industrial orbital flight plate. Only change the two small amber guide lamps on the lower-right landing platform to a distinct cold cyan while maintaining their physical glass, housing, bloom envelope, pixel anchors and exact platform geometry. Small lamps approximately at 71 percent X and 96 percent X, both 73 percent Y. Do not change the overhead sail, black lane, tiny orange skiff, moon, rock hoist, platform itself, any layout, exposure, framing, star field, or style. No added lamps. The cyan should read at overview without any spread into the lane. Same image dimensions and registered camera, no text or UI.

- `saltglass-cold-beacons.png` · blob `fc627a7c8a7db88bbd5f76a60db17b242a2cd46b`
- `donor.png` · blob `de5758b5b4397f79b282d0337eb5fb8322f1fa48`
- `mask.png` · blob `0ba21440962f582396850f46ebcad666b3a18aee`
- `comparison.png` · blob `1bea93bb779b2335c415a549593a1c2ca8a1d073`
- `bounded.py` · blob `5afbe5a74099d8a7e4d723a22181bc051e2cd212`
- `receipt.json` · blob `444dd15711bab0d5566651b45c2d451adf1c3be4`
