# The Glass Sluice · torn silica layer

11 December 2026 · 19:20 UTC slot · Fixed-view mixing and registration study.

[Source, dark matte, light matte and baked-source overlay](proof.jpg) · [Measured QA](qa.json). The [1774×887 original](https://github.com/techrote/entsta-maps/tree/8e4e6b54c92dafa4c732693715529dae453f9e59/batches/ongoing-concepts/2026-12-11T1900Z-glass-sluice) is blob `114efabea64150548087dc6d336d11d2ee3a8a1b`; reference crop (72,9)–(377,321).

**Tags:** true alpha · fractured silica · false-tint risk · fixed-view · needs registration · needs backing.

The 1240×1269 donor genuinely contains alpha but redraws cracks and recenters the object. Threshold only haze below alpha 12, trim to active bounds and fit to source crop-local (49,19)–(242,278). The full-size RGBA layer keeps opaque and intermediate coverage distinct; in the fitted crop 73,822 pixels are clear, 20,585 partial and 753 opaque. Only **1,397** pixels fall within the stronger transmitting alpha range 32–224, so much of the gold web remains effectively too opaque. Five complete, connected clear holes at least 40 px survive. Approximate witness displacements for major source holes are 5.8–21.5 px. The bright donor differs from the muted glass on the source; the rightmost overlay doubles baked features and is a diagnosis, not a reconstruction. No clean backing, calibrated optical transmission, or runtime/parallax qualification.

**Next:** Register the three tear witnesses independently and restore dark vacuum only behind the source web; retain the stationary scaffold. Test an intermediate-alpha web against both mattes without weakening the threads or the true zero-alpha holes.

- [native.png](native.png) · `848f834e72a96ff8badffd36e671c48986d70a72`
- [silica-layer.png](silica-layer.png) · `d2b858a7ba1cd63f13c3600e4d6c7b1c2635eaf9`
- [proof.jpg](proof.jpg) · `d4cdd1c880d0701ae54572511137631de6383ece`
- [qa.json](qa.json) · `b989f5c1e4740b64add93d8ccb78a1c6a50deb2c`
- [fit.py](fit.py) · `396c2c32f37f9295877e3e2de39aa71bf9b368e3`

Reproduce with pinned `source.png` and retained `native.png` using `python fit.py` and Pillow/NumPy.

<details><summary>Exact generation prompt</summary>

Extract one mixed-opacity object from this exact cropped image into a true straight RGBA PNG: only the thin pale olive-gold torn silica membrane and its fine internal cracks, folded web, and very fine attachment threads. Around it is dark space and heavy brown metal-rock ribs; all those surroundings, the vertical scaffold, rock border and the famous large crescent-shaped open outside area are alpha zero, no matte. The three prominent holes within the glass should be entirely transparent: the large lower-left oval, the small tear above just right of it, and the small middle-right oval, plus the smaller torn lower edge. Broad glass web has intermediate alpha and shows a different underlying matte clearly. Retain ochre textured fiber, no opaque black simulated holes or over-glow. Leave bright rim and thick seams more solid, anti-aliased. Preserve the triangular tear silhouette of the original with the high left edge and downward sweep to the right, existing overall position and scale if possible. Same view and framing; do not reconstruct the arch, invent backdrop or add a new glass shape. No checkerboard, grey/black background, labels or dimension marks, just the alpha cutout.

</details>
