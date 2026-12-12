# Salt Meridian · airborne flecks over chain attachment

05:25 UTC · Local backing follow-up to [the verified same-camera comparison](https://github.com/techrote/entsta-maps/tree/6e24bd24b605b652b1cbea7bde392d21e6115278/experiments/swap-validation/2026-12-12T0450Z-salt-frost-states). Parent remains exact; use its existing off composite as input. New [169×140 RGBA patch](contact-vacuum.rgba.png) `7df4bd22e67dc5023575d31424c73bbc493952f4` has native origin (1386,463) on the full map, or (470,38) within the previous 834×249 backing crop. No need to place the donor at full size.

Exact ImageGen input was the corresponding crop of the previously verified off composite, blob `932eb6fdb3f68cbca520faf8aace2009ef0a7cc7`. [1378×1142 donor](vacuum-donor.png) `740df8cf54d253c387bf6b0d896b642554eb0789`; [before/after crop at 2×](comparison.jpg) `9403d4bccec64b11640a9f08d1330c263a356e09`; [fit script](fit.py). Sample only donor vacuum, add (+1,+1,+1) using the original clear field, then feather a hand-checked polygon above the highest link. 548 changed samples in 836 supported pixels, zero elsewhere, including the bronze attachment and ballast. Bright flecks (>75 max channel) in the hand mask fall **110→1**. A couple of faint flecks and the earlier left/root disturbance remain outside this narrow repair. This makes the upper off state cleaner, does not establish a fully frost-free ship, or parallax. Preserve the fixed contact matte separately if the moving stripe is installed. Tags: `side-on` `bounded backing` `stationary hardware` `frost cleanup`.

<details><summary>Exact ImageGen prompt</summary>

Only clean the bright loose beads floating in the black vacuum immediately above this copper chain and the rusty top edge. Keep the entire chain and the rusty block and its attached frost as they are. Match the original black-indigo vacuum to either side of the airborne flecks; no stars, lettering, a new light, moving any hardware or adding elements. A local donor for a small masked patch, same width-height relationship and framing.

</details>
