# Crosswind broadside · colour-only alpha lock

Use the [pinned warm-return model](https://github.com/techrote/entsta-maps/commit/692929ae3b382532c549cb4fdcf6a6f605b14e43) (blend `4a09712a96352c578ed06ad71c2514134eec9e9d`). Rerender camera 01 broadside at 640×400, Cycles 20 spp, seed 37, transparent film. Read [the matched angle-tint donor and isolated foil mask](https://github.com/techrote/entsta-maps/commit/a638767d07e6e73be8c3ef70bf8d68212717f701) (blobs `b9451cc4e3b9e743ba0815da56dee8928c1e20fb`, `c94dcd12f62ea0717a7fb6650b8187362f1f657b`). Place all images at (0,0) on the same broadside raster. Transfer only the foil-gated linear RGB difference into the neutral source. Keep donor straight alpha untouched. Reject changes wherever the witness is very faint, including the cloth edge.

[Neutral](neutral.png) → [registered preview](registered-color.png); 26,659 changed pixels, 0 alpha mismatches, exact RGBA outside the gate. [Navy](navy.jpg) and [pale](pale.jpg) crops show the sail holes and weak tint; pale matte confirms the thinnest parts are still faint. Useful as a fixed-camera art pass, not a live shader, sky/backdrop change or optical/dynamic proof. No separate oblique mask or animation tested. Next use a stronger but equally bounded colour donor and regenerate the witness per view. [Script](replay.py) and [QC](qc.json).

- neutral.png `b085e6887029dba1dd1de74da1605d85b4c8dcb8`
- registered-color.png `b70444168c3c3450872f7353403656d4a6b43271`
- navy.jpg `c8db1e99b67758a7599b7965bf7b485f37b0babb`
- pale.jpg `34a5c797bf8b3d76958e766ea89732d29aa23cb7`
