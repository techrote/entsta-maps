# Tremor Gallery · one empty-aisle study

[Source/donor/bounded composite](proof.jpg) · [native local patch](empty-aisle.rgba.png). [Pinned 1774×887 original](https://github.com/techrote/entsta-maps/commit/919df1d9e4514f2a8e97cd9d9fbfce657cea1257), `98cfc0751d16c10342bc57833308e171456b39e6`; exact 649×178 ImageGen crop at (285,400) `418678ad454dea1479d87576824303c260260cae`. Native local output same origin/size. New donor 2170×725, resized once; bounded hand silhouette and coarse rail guard. [Fit](fit.py) and [measured locality](metrics.json).

Large vehicle mostly disappears, never changing source outside 49,078-pixel allowed support. 47,774 changes, zero in the 8,376 guard samples. **HOLD.** Some vehicle is still baked into protected near-rail pixels, and the donor puts relocated rail lines slightly underneath, producing ghosts. No reliable player fit can be read from that. Next split the actual foreground rail texture from the old vehicle/substrate, then fit a dark donor excluding all duplicate railing. Left portal still outside scope. No collision/no gameplay acceptance.

- donor.png: `8ac0ea80e8a2737e26faf0a260b32c6b2629b297`
- empty-aisle.rgba.png: `79b215b6b6044fd521efb45d93ae6872a72e264f`
- proof.jpg: `b01fd2ebdeb4a8c45ddfb11ce351bb816135e3ae`

<details><summary>Exact ImageGen prompt</summary>

Exact fixed broadside view from attached Entropy Station Tremor Gallery crop (649×178 proportion). Remove ONLY the large detailed mining vehicle behind the rust guardrail. Rebuild the dark empty recess and warm wall immediately behind it using existing side shadow, and preserve both overhead lamps, ceiling supports and each front railing post, three horizontal pipes/rails and their existing alignment and orange weathering. Keep the lower platform edge, ceiling and frame exactly fixed. No new chair/vehicle/pods or text. Local clean backing donor, no cropping or change to angle. Portal not shown; don't add one.

</details>
