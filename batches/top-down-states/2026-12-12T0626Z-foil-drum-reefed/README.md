# Foil Drum · reefed coil state

[Native paired RGBA alternate](drum-reefed.png) · [Dark and light comparison](paired-mattes.jpg). [Pinned unmodified source](https://github.com/techrote/entsta-maps/blob/c632a657d1639dc4289b317ea4373112d0afaa97/batches/top-down-modules/2026-12-12T0603Z-foil-drum/foil-drum.png), 1774×887, blob `69f0deae5eb806805a57413b57ede2ad638056ec`. ImageGen input crop x=[1170,1774), y=[0,376), blob `ae941bb80045b155cbd040974793cf7593ad75f6`. [Original native 1590×989 donor](reefed-donor.png) `b3fa2283b52580ee776a9abe016095c9ddb07fa6`.

[Bounded native fit](bounded-fit.py) applies the reworked foil only above the stationary truss edge, feathered in premultiplied alpha, with source bytes forced outside the mask and over both rivet disks. Native pivots around (1256,219), (1394,316), both unchanged exactly in 1,142 guarded pixels. 82,004 changes over allowed support, zero outside. Active support pixels (alpha≥16) 56,967→6,908, and truly clear 87,220→160,627. Dark/light and native crop show two visually attached ends and an open coil. The complete fixed render outside the foil area remains original, including its inherited low-alpha halo. PASS for fixed-camera swap registration only; no simulated tension or transfer to 3D, geometry, calibrated optics, collision or runtime. Next fit a simple rigged membrane against both authored silhouettes rather than interpolating artwork. Tags: `top-down` `registered two-state` `reefing` `foil`.

Alternate blob `e26856f1a226f14fe68b1bbd2cb23fda3ceb3797`, matte proof `879aea1f0476160fa9376f82f4e35b7a35624756`.

<details><summary>Exact ImageGen prompt</summary>

On this exact native crop change ONLY the iridescent translucent foil held by the two bronze rivets: reef it into a slack narrow crinkled band about 60% shorter, still attached exactly to both existing rivets (stationary at x≈86,y≈220 and x≈224,y≈316 in reference). One or two tiny existing tears may bunch up in the tail. Preserve fixed dark metal truss silhouette, weld seams, holes and cut-off lower edge pixel-consistently, exactly the same framing and scale. Keep coil completely above and to the right of the pins, with full vacuum through the previously occupied area. 90 degree overhead orthographic, true straight RGBA zero elsewhere and through empty openings, metallic fixed rock-solid, partial alpha only on the physical thin translucent foil. No background, chessboard, labels or fabricated shadows. This is a stowed/reefed alternate, not another assembly or redrawn module.

</details>
