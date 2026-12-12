# Porcelain Ecliptic Fork · upper foil reefed

[Light and dark native comparison](matched.jpg) · [native alternate crop](alternate-crop.rgba.png) · [moving film only](folded-film.rgba.png). [Exact baseline](https://github.com/techrote/entsta-maps/commit/c83c43a1a45f43ab6df712a1272f41f81905d1e0), 1774×887, blob `0556c2b21fce58afc0ac8e11e2292b94f6e6bf6a`. Exact ImageGen input crop 605×290 at (1110,70), blob `9564b69f222585c0578b84253226958b27c620b0`. Only the upper sail changes. Lower run, truss, clevis and original armor are not redrawn.

[Fit](fit.py): unmodified transparent donor (1813×868) similarity-registered from approximate fold terminal marks onto two upper-spar seam marks. Explicit binary upper-film polygon, with 826 exact bolt guard pixels excluded; donor constrained to support and alpha below 8 cleared only in the donor. 18,850 changes, no pixels outside allowed support changed; alpha≥16 within support goes from 15,642 to 1,006. 19,270 support pixels exactly clear at reef. All native positions unchanged. No need for vacuum reconstruction in the cleared region; there remains a visible sliver of old film by the bottom lip that may read as scrap rather than as a clean seal. **Pass fixed-structure registration only**; no kinematics, transmission calibration, parallax or runtime qualification.

- donor.png: `4e3ced8bf4a7150bf1ca679070417b53595cf8f8`
- folded-film.rgba.png: `3e9e15e7007c23e2d3efe11c04a694225027950c`
- alternate-crop.rgba.png: `2bda9c5353ed12fb10ebeb66fb0f1d88630bb15d`
- matched.jpg: `a1a2567e11c8e9cdcfe6bf20c3d9b81777ad493d`

<details><summary>Exact ImageGen prompt</summary>

Working from the supplied 605×290 STRICT top-down flat plan crop of the Entropy Station Ecliptic Fork, furnish ONLY a furled/retracted version of the iridescent foil. Native scale/framing unchanged. Render just the thin short crimped folded sliver hugging the diagonal spar between upper bolt at (347,73) and lower bolt at (276,178), width about 35–48 pixels toward the original foil side, curled torn ends particularly near the upper fix. Match teal, pale green and pearlescent violet film, but leave actual clear spaces along the folded strip and broad vacancy where deployed sheet was. Do not repaint, include or regenerate any rails, bolts, dark truss, pale/blue armor, neighboring lower foil, shadows or empty background. We will keep exact source fixed geometry separately. Make the canvas straight RGBA alpha zero outside the new fabric, no matte or checker, no letters. Preserve source width-height ratio and the two named point relationships.

</details>
