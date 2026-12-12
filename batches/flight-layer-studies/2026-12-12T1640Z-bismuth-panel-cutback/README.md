# Bismuth Cradle · one sail panel torn back

A single static different damage state, not an animated flap. [Native plate](https://github.com/techrote/entsta-maps/commit/8fe165f4fbdc0e53958e0c785504286242e2d291) `5e7c9584203b4652350adaa03af449a8e1f222e1`, [scenic RGBA strip](https://github.com/techrote/entsta-maps/commit/60fce0a14bcc44046fe4337bb679976852647184) `a4bb8a81a1370bbe698cb766671cc1e871dab7ff`, [registered vacuum backing](https://github.com/techrote/entsta-maps/commit/20f1b9e845becf6f1a03fbf5291723fceaba3242) `dea4877bc9c2fb639ef85a1d92ad3dbf9167a4d4`.

Trace one far scenic membrane at (1130,0) in a 370×152 crop. Subtract guards for three towlines/edge cords; remove only supported central membrane samples and retain torn hems. The registered RGB state [full 1774×887 alternate](foil-panel-cutback.png) `f70bcb7e7b74cb628eb16fff22b1475debbb5c3c` uses the existing backing inside that gate; [paired 990×152 RGBA](sail-rib-cutback.png) `585d2566f07276ea3a5b102eaf8d00e3b9158ad9` stays at the old (784,0) origin with the same parent frame. 2,580 exact changes, zero outside the allowed polygon and none below y=151. Four attachment witness samples and the whole flight lane stay pixel-exact. Removed 1,485 opaque and 1,095 partial alpha samples.

[Native on/off crop](cutback-crop.jpg) and [light/dark matte](panel-mattes.jpg) reveal sparse remnant flakes, especially along the protected cord boundaries; do not interpret them as a new mechanism or move the entire roof. No overscan, moving parallax, authored collision or game acceptance. Next check for unintended residual wires in the cut-back area without replacing the fixed cords or changing other scenic layers.

[Transform](cutback.py) · [QC](qc.json). Tags: side-on, torn-sail, fixed-scene, isolated-damage-state.
