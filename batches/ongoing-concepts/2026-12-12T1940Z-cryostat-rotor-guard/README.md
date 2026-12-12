# Cryostat Choir · guarded two-pose condenser rotor

**Draft offline layer swap; not a runtime animation.** [Native comparison, enlarged 3×](native-comparison.png) shows original, empty well, 0° and 27°, left to right. [Pose 0°](pose-00.png) and [pose 27°](pose-27.png) are 72×74 RGBA moving layers at origin (208,283), on the same 1774×887 reference camera. Composite over the pinned RGB [empty well](https://github.com/techrote/entsta-maps/blob/31026ae1588db90941c8590d3647b3d9057d78c0/batches/ongoing-concepts/2026-12-12T1925Z-cryostat-empty-well/off-patch.png), then place at that origin on the original plate. No other layer moves.

[Registration transform](register.py): rotate the pinned RGBA rotor bicubically about pixel-index (244.2,320.0), then feather its alpha from normalized cavity distance .893 to .963 in the existing ellipse. RGB is zeroed where alpha is zero. PNGs are not derivatives of the compressed preview. The cavity guard removes all bleed from the previous 62 outside-supported pixels. Both poses leave all 2,509 patch cells outside the bore byte-exact to the source, as well as the complete flight band y=[421,507). The poses differ at 2,565 pixels. All 28 central hub witness pixels retain alpha ≥240 in both. [QC](qc.json) records exact counts.

At thumbnail scale the rotor is a scenic accent and the dark flight strip is unaffected. In the crop, both blade arrangements are distinct and the original shroud and frost stay fixed. The replacement still has a slightly larger hub and its rotated highlights are baked; do not treat it as lighting-correct animation. Next check a denser orientation sweep for tip popping, then decide whether to author a flatter blade donor with stationary relighting. No collision, navigation, runtime or emissive changes. Tags: Cryostat, fixed side-on, turnaround plate, scenic swap.

| Source | Git commit | Blob |
|---|---|---|
| Original Cryostat plate | `8711235747f707b732a63a14e8ec2d7d1af70c22` | `a20e5be73a623d1452bb87ffc38cba168402c6c7` |
| Existing fitted rotor | `c96c1e6fe91baea52a8344fd12953c403c46d1c6` | `0173b6db8c5a388cbafe2fb9afa80d4c59847b85` |
| Empty well | `31026ae1588db90941c8590d3647b3d9057d78c0` | `c2af9e99d6a8e1ecfc7502a1058efa86c7124be2` |

Output blobs: `register.py` `070e53a6d9945fd12ef210f7f512c779520d206c`; `pose-00.png` `762de7ad44c966aa0058d9bfa8da7229c19b4fd6`; `pose-27.png` `a2f77ba19e818cf00ac1368c5580df1f79d8eff3`; `native-comparison.png` `0eb5ba23a8193cc19bc9c11523af5e2989cd312d`; `qc.json` `deb858d39ef314b2b535f9da81b970b8220ac5ee`.
