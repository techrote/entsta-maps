# Brine Conservatory: fixed-coverage frost transition

ES-016 · 12:50 UTC · Tags: material swap, coverage, straight alpha, weathering, halo check.

[View the two-matte comparison](comparison.jpg). The pot becomes visibly see-through in the rejected fourth panel even though that pot is identical in both source sprites. For this pair, either toggle the states discretely or blend their colour in linear light and composite once with the common alpha. Do not stack two sprites at half opacity.

**Pinned original states, 1536×1024 straight-alpha PNGs:**
- [Dry cutout](https://github.com/techrote/entsta-maps/blob/1d7a1a8903fac6b1ef07cff5d339a5868b5ed3bd/experiments/layer-separation/2026-12-11T1120Z-brine-conservatory-frond/frond.rgba.png), blob `616e22a1b287f4de007d5568fdbd2ec2c70ff41a`.
- [Salt-frost cutout](https://github.com/techrote/entsta-maps/blob/f1fb09420e1e6382adc19c39bc4a6f017dab2da8/experiments/layer-variations/2026-12-11T1140Z-brine-conservatory-frost/frond-salt-frost.rgba.png), blob `19b35c45bb41590014e048d49129c65f0b299352`. The exact ImageGen prompt lives in [its originating study](https://github.com/techrote/entsta-maps/tree/f1fb09420e1e6382adc19c39bc4a6f017dab2da8/experiments/layer-variations/2026-12-11T1140Z-brine-conservatory-frost). No new generation in this validation.

Full-resolution checks: no alpha or pot changes, 26,614 RGB changes confined above the protected rows, and exact colour endpoints for the single-layer interpolation. Geometry and clipping at left remain identical. At representative alpha 253/255, two half-opacity passes drop coverage from 99.2% to 74.6%. The largest channel error relative to the fixed-coverage midpoint was 95/255 on the light matte. See [measurements](measurements.json) and run `python check.py dry.png frost.png output-dir` with Pillow and NumPy to reproduce. The JPEG is a cropped diagnostic, not a source layer.

This verifies a registered swap between separated sprites, not a composite with the painted-in object. No clean local backing, overscan, measured optics or Godot playback verified. A useful next check is a registered backing repair at the left edge; only then test a limited camera reveal.
