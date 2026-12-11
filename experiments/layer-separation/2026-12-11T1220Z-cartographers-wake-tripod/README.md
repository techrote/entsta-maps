# The Cartographer’s Wake · Optical tripod separation

12:20 UTC · ES-017 · open aperture, mixed-opacity failure, thin metal, removable prop.

[![Source, floor donor, recomposite and two mattes](comparison.jpg)](comparison.jpg)

[Native source](https://github.com/techrote/entsta-maps/blob/dd65ee6b40f93d684ec9a8712a2e74ededb415f8/batches/ongoing-concepts/2026-12-11T1200Z-cartographers-wake/es-017-the-cartographers-wake.png), blob `f6cf710983fbca4777ac88a328c0fc6f90511440`, 1752 × 897. Both intact new donors are 1754 × 897; the contact sheet alone resamples them to source width for comparison.

- [comparison.jpg](comparison.jpg) · `fd3069f5f59112fc17afe0710ad0e25155f4f595`
- [measurements.json](measurements.json) · `67fcbf7d9cf001560c00139fe0ef281ca4affef5`
- [qa.py](qa.py) · `74be4ad3a540405472e5e227fb1a48439bf18b6f`
- [tripod-donor.rgba.png](tripod-donor.rgba.png) · `8ccccda78f67d444e668045a8e801664c0500180`
- [backing-donor.png](backing-donor.png) · `6c5f5567647f2a338a188c067dbfcfb1be2b6459`

**Partial result.** The open ring separates correctly: 950/950 pixels of a witness crop are alpha zero. The opaque hub also reads correctly: 220/220 pixels at ≥250. But 924/924 sampled amber-filter interior pixels reach ≥250 (median 253), not the requested semi-transparent glass. The filter does not reveal background texture on either matte. These are donor-position crops; they are not claims of source alignment. The tripod is also substantially enlarged and shifted left: donor α≥128 bounds are x=[1325,1586), y=[518,888), versus the source object's approximate box x=[1397,1598), y=[572,854). The regenerated backing shifts slate seams; after width correction, 1,482,501 pixels outside the edit window change (MAE 7.06/255).

**Next:** use the donor as a shape reference only, align frame and feet, then test an independent glass-only plate or a visibly open replacement cell over a contrasting marker. A tinted alpha approximation is not calibrated transmission. Keep shadow and background repair separate. No in-game depth or parity is claimed.

## Exact ImageGen prompts
### Tripod
```
Extract exactly the small foreground optical tripod at the lower-right x≈1397–1598, y≈572–854 from the attached 1752x897 scene, as transparent full-frame RGBA in unchanged pixel position, no zoom. The circular brass ring near (1487,612) is EMPTY: its interior is exactly transparent. The adjacent rectangular amber gel at (1557,621) is partially transparent amber, not completely transparent or flat opaque: aim at 40–60% alpha in glass interior but keep the metal bezel, ring, tripod legs and all three feet opaque antialiased. Preserve pose, feet and shape; clear all floor, shadows, other fixtures and background to alpha zero. No duplicated object, checkerboard, guides or text.
```
### Floor
```
Localized edit of this exact 1752x897 art: remove only the small isolated lower-right optical tripod, including ring, small rectangular amber filter, legs, feet and their contact shadows. It lies at x≈1397–1598,y≈572–854. Restore the original slate pavement pattern and continue its existing seams at the same slope and tone. Keep every other detail including lighting, door, trolley, rail, backdrop disc, foreground floor framing, left bench unchanged. No new props, text, crop or zoom.
```
