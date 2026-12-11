# The Pale Switchyard · Narrower tilt

07:40 UTC · ES-012 · heliostat, alternate silhouette, fixed pivot, localized reconstruction, baked reflection.

[![Three-way comparison of the source, generated tilt, and bounded tilt](comparison.jpg)](comparison.jpg)

The second mirror from the left presents a much narrower face and a weaker reflection, while still reading as a distinct angle from the nearly edge-on third leaf. The close-up reveals a faint diagonal tonal seam in the sky vacated by the old broad leaf. The tested central pivot crop is pixel-exact, not the entire mounting saddle. This is a useful alternate pose study, not a seamless transparent swap or physical relighting result.

[Source plate](https://github.com/techrote/entsta-maps/blob/4899f9b954ef9a18e548a26c9284b2eee2429660/batches/ongoing-concepts/2026-12-11T0700Z-pale-switchyard/es-012-the-pale-switchyard.png) · `693e5b3c9eed627a68fc006f6d7f79df3b1fbf60`. [Prior transparent leaf and backing](https://github.com/techrote/entsta-maps/tree/bef49487c750839c43b5c6105fb1218995101325/experiments/layer-separation/2026-12-11T0720Z-pale-second-mirror). Input was the original plate, not the drifting full backing; both source and donor are unchanged 1672 × 941 RGB.

- [tilt-donor.png](tilt-donor.png) · `e82af64f3e812309ab785d40a71b4337113adb57`
- [comparison.jpg](comparison.jpg) · `09fba4fcf6191fa3e0460230919694bb2bf44346`
- [mask-and-metrics.json](mask-and-metrics.json) · `e0255d5bdadfb6cbc766bafe57d65155598c9a1b`

**QA:** Raw donor redraw changed 1,448,283 pixels outside the edit mask, mean absolute channel difference 5.39/255. The diagnostic preview composites the donor over the original at zero offset, using a 5 px inward feather. Before JPEG encoding it changes 102,336 pixels inside the mask, zero outside, and preserves the central round drive crop x=[630,672), y=[301,350) exactly. Other mirror leaves, the walkway and receiver remain fixed. It does not test continuous motion, live highlights, or shared asset swapping.

**Next:** build one sky-matched backing patch that can be held constant for both poses, isolate the alternate leaf in true alpha, and compare both over the same backing and under a light matte. The diagonal sky seam, not the strength of the alternate reflection, is the first thing to fix.

## Exact ImageGen prompt

```
Make one local edit to this exact 1672 by 941 Pale Switchyard environment. The second broad mirror leaf from the left, from roughly (623,43) to (990,411), rotates modestly towards an edge-on angle. It stays attached behind the SAME fixed round drive near (658,323), at the same height, and stays approximately the same vertical length; its rightmost tip appears about 100 pixels closer to the drive, not as far back as the existing thin third blade. Keep the pivot housing itself and ceramic tower unchanged. The exposed right area behind the moved plate is quiet original charcoal sky. Reproduce dull lavender silver with an off-axis narrower, weaker sunlight reflection, no beams. Preserve every other mirror exactly; no changes to hatches, horizon, platform, background exposure, framing or other hardware. Do not add, delete or reposition a second object. Full original canvas, no writing, diagrams, split view or UI.
```
