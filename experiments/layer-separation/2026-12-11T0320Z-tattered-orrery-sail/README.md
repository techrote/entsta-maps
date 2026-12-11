# Tattered Orrery · Cobalt-patched sail separation

03:20 UTC layer study. **Useful transparent artwork; not a registered replacement or playable asset.**

[Source ES-008](../../../batches/ongoing-concepts/2026-12-11T0300Z-tattered-orrery/es-008-the-tattered-orrery.png), pinned at `ad4e1d5824c527ac4576a69fb4b2245624ee1549`; source PNG blob `9e3a2d133d1c64e1011d5c9b8cfd45b90e8b32fe`. Tags: orbital industry, torn foil, cobalt salvage patch, vacuum, foreground occluder, forensic layer QA.

[![Source, removal, isolated on dark and light, and recomposite](comparison.jpg)](comparison.jpg)

| Output | Role | Git blob |
| --- | --- | --- |
| [sail.rgba.png](sail.rgba.png) | Foreground membrane; RGBA | `1ecf457009ab1227e0848659730d3902cf5c9e50` |
| [backing-study.png](backing-study.png) | Reconstructed vacuum and ridge; opaque | `596f904b511dcf22b3ec04ad8c649358b77a8027` |
| [comparison.jpg](comparison.jpg) | Cropped five-panel QA | `5d07e25cb5aafc0c11845f1cfcbb3b31f3dbaf97` |

Both untouched ImageGen outputs match the source's 1672 × 941 raster dimensions. The isolated sail has 1,463,694 zero-alpha pixels, 61 fully opaque and 109,597 intermediate; bounds at alpha ≥16 are [683, 1344) × [0, 407). The patched fabric reads cleanly on dark and light, but retains some soft coloured edge pixels; don't interpret foil sheen as true holes. The reconstructed plate also removes an adjacent unpatched panel and loses the middle boom connection; it changes 585,195 pixels below the deck-side y=450 check line (RGB mean absolute error 7.41/255). The zero-offset recomposite exposes the registration drift and altered lower foil edge. Nothing outside the scene has been relit or tested in-engine.

**Next experiment:** Preserve the adjacent sail and both hinge junctions with an explicit source-space mask. Test an intact vs. torn membrane as a local swap while leaving every pixel outside the mask identical. Use the original foil edges and mount points as the alignment witness, not just the cobalt patch.

## Exact ImageGen prompts

### Transparent sail

```
Edit the supplied Tattered Orrery plate into an exact registered production cutout on TRUE TRANSPARENT PNG. Preserve full native landscape frame and camera; no zoom, repositioning, padding, crop or layout. Isolate exactly ONE sail membrane: the central-upper gold foil triangle with the large strapped cobalt-blue patch, above the dark diagonal boom that runs down-right into the middle of the three deck hinges. This sail sweeps from around (750,50) at its left tip to the upper frame near (1100,0), down towards (1350,355). Retain the cobalt patch, amber and lilac highlights and ragged fabric contours in place. All other sails, booms, tension lines not attached to this membrane, asteroid, deck and all vacuum must be alpha zero. Incidental holes and tears in this sail must also be real transparent holes, not black ink. Do not invent extra holes or extend the silhouette. Preserve the original cut by the top image boundary. Use the same 1672x941 landscape geometry. No collage, lettering, checkerboard or shadow. One clean cutout only.
```

### Clean-backing attempt

```
Remove exactly ONE object from this Tattered Orrery image: the central-upper gold foil sail membrane carrying the large cobalt-blue patch, just above the diagonal boom terminating at the middle of the three deck hinges. This membrane sweeps from around (750,50) to the top edge near (1100,0), and down towards (1350,355). Remove only that gold-and-blue fabric, keeping its dark diagonal boom, all three mechanical hinges, adjacent foil sails, deck and everything else absolutely fixed. Where fabric previously occluded the distance, continue the existing barren asteroid slope from the visible ridge at the top only where it would physically continue, with mostly black vacuum behind the lower portion. Preserve local lighting and exact frame registration at 1672x941; no reframing or border, no captions. Produce one full-frame clean backing plate for layering.
```
