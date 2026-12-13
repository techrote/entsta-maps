# Firn Gate · one raised shuttle position

[Native replacement patch](berth-state.png), placement (1615,310), size 121×45 on a fixed 1774×887 source. [Rest vs raised crop](review.jpg) · [Transform](state.py) · [QC](qc.json).

Pinned [base plate](https://github.com/techrote/entsta-maps/commit/a6be5c6b723696b6dc7f159fb6d6d3d11fb69701) blob `08326d4b2a9a954e2f118ffb6e7fb0cdfd6b34f3`, [registered shuttle](https://github.com/techrote/entsta-maps/commit/074658142fef63a90daf7a5fccbed0ba0aa86b22) and [empty berth](https://github.com/techrote/entsta-maps/commit/f038293845ff66dd9bdf840e2b1eec2c0008b680). Input blob identities checked in the source commits. Apply source-matched backing, then translate the shuttle layer by +16 screen X and −9 screen Y. No source transform and no redraw outside the two repairs. All 3,135 changed RGB pixels are within the patch/subject support union. Rows [400,610) remain byte-identical (flight cue). The separately lit amber witness remains fixed. A slightly soft shuttle-edge halo persists, and the elevated prop carries no separately authored moving shadow.

This is an offline scenic variation, not a motion system, authored clearance, physical positioning, or a registration approval for a lighter backdrop. Next: verify rest↔lift toggles and deliberately wrong stacking order under the same lamp witness. Tags: side-on, berth, lift, dedicated scenery.
