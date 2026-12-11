# The Pale Switchyard · Second mirror leaf

07:20 UTC · ES-012 · heliostats, pivot mount, baked reflection, transparent layer, orbital exterior.

[![Source, isolated layer, backing and zero-offset recomposite](comparison.jpg)](comparison.jpg)

The second leaf separates cleanly enough to read over a pale matte. Its zero-offset recomposite rejoins the circular drive near the original position, without resizing or shifting the image. The reconstructed drive saddle is plausible, but has new detail and is not pixel-identical at the join. The backing also redraws portions of the other mirrors, sky and access deck, so do not use the full donor backing as the unchanged common layer.

[Source plate](https://github.com/techrote/entsta-maps/blob/4899f9b954ef9a18e548a26c9284b2eee2429660/batches/ongoing-concepts/2026-12-11T0700Z-pale-switchyard/es-012-the-pale-switchyard.png) · `693e5b3c9eed627a68fc006f6d7f79df3b1fbf60`. Source and both unmodified ImageGen outputs: 1672 × 941.

- [second-mirror.rgba.png](second-mirror.rgba.png) · `60941d22c003d2ceafe7879cfd57f2b404c75e80`
- [backing-study.png](backing-study.png) · `48fcb4b5a762321bad423180ae3591065f29fa8c`
- [comparison.jpg](comparison.jpg) · `1c89fd5c563b3ae9a264652bed3a3f6d04b8a0dd`

**Alpha and registration:** 1,500,869 fully transparent pixels, 72,186 intermediate, 297 fully opaque. At alpha ≥128, the panel occupies x=[620,989), y=[41,414), close to the intended absolute frame placement. The pale matte is QA only; it is not embedded. The largely non-255 panel needs an edge and opacity check under bright backing before being used as a solid occluder.

**Backing drift:** outside x=[605,1010), y=[30,432), 1,404,172 of 1,410,542 pixels changed, mean absolute RGB difference 7.04/255. This demonstrates that a small target and stable framing do not guarantee a local edit. No metric depth, runtime relighting, pivot animation, or collision was tested.

**Next:** use the original as the fixed surround, build the local sky-and-saddle region only, and compare a slightly narrower tilt with the same pivot. For a visual mockup the reflected band should change position or intensity; an actual light path would need authored geometry.

## Exact ImageGen prompts

### Transparent layer
```
From this exact source image, isolate ONLY the second broad mirror panel from left, the silver-lilac concave metal plate that starts at approximately x=624 y=44 and extends to x=990 y=411. Include its lower metallic rim, not its round dark pivot mechanism or the supporting ceramic tower. True alpha zero for absolutely everything else. Maintain this exact full-frame 1672-by-941 source coordinate system, including extensive blank transparent space left, right, below, above. The object must remain at its original size and pixel position in upper center-left; do not center, enlarge, reframe, rotate, redraw scratches, add glow or shadow, change specular highlight, or include edges of adjacent mirrors. No text, guides, matte or checkerboard. Full-frame PNG intended as a registered visual layer.
```

### Backing
```
Retouch this exact 1672-by-941 still to remove ONLY the second broad reflective foil mirror leaf from the left, not the circular mechanical pivot or its ceramic support. The target leaf lies mainly from (624,44) to (990,411); it is the broad plate immediately left of the edge-on blade. Rebuild the hidden portion behind it as quiet charcoal indigo sky matching adjacent sky and the short, dark mounting saddle attached to its round pivot. Preserve the original framing, lighting, other three mirrors, horizon, both EVA routes, receiver and both shelters. No alternate plate, no framing shift or changes in color balance; no text. Output the entire scene as a backing study.
```
