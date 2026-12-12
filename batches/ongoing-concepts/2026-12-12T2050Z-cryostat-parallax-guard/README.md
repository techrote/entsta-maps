# Cryostat Choir · shared backing and parallax guard
**Keep the rotor, bearing seat, and housing in the same parallax group.** This fixed-camera off/on pair passes at its original origin; shifting the existing patch apart from the wall is not valid. [Whole-map pair](map-swap.jpg) · [detail grid](native-detail.jpg) · [21 measurements](qc.json).

1774×887 [parent](https://github.com/techrote/entsta-maps/commit/8711235747f707b732a63a14e8ec2d7d1af70c22), [straight-alpha rotor](https://github.com/techrote/entsta-maps/commit/c96c1e6fe91baea52a8344fd12953c403c46d1c6), [bearing-seat backing](https://github.com/techrote/entsta-maps/commit/8b7353537a2c99426b67bb515b608fe0bad1516c). Existing 72×74 fixture at (208,283), 25° guarded sample using the donor's independent bicubic rotation, then deterministic 1–12px whole fixture translations for negative controls. No generated art or native pixel edits to the parent. The source/empty/registered detail occupies the top row; the second row shows +4/+8/+12 X.

At zero offset the rotor has exact zero alpha outside the bore and the empty patch exactly matches parent RGB there. All 21 tests leave the native flight band y=[421,507) exactly unchanged. Even a one-pixel shift pastes 8–16 visibly changed backing cells into the fixed housing; two pixels put 8–21 nonzero rotor cells over the housing; at 12px the gap can reveal 68–116 original-rotor cells and duplicate the frame. A ±12px independent-motion experiment needs at least a 12px overscan margin on each potentially revealed side of the reconstructed background, **and** a separately fixed shroud mask. Merely padding the existing rectangular patch cannot repair the moving wall seam. No gameplay, physical clearance, or motion/lighting quality claim.

Reproduce with [parallax.py](parallax.py) using pinned inputs as `parent.png`, `rotor.png`, `off.png`. Tags: broadside flight, registered covering layer, shared parallax, off/on, draft.

- `parallax.py`: `41fbd9db0ddf4813adbaff366730d24012211b9e`
- `qc.json`: `cee252f095178da6e09cfed0728f4b2a3849ec97`
- `native-detail.jpg`: `00451796bbadc3b21a934aa5972f6a3ce9421704`
- `map-swap.jpg`: `62d7678b77d32ab0956709ab09eddd96e4bff11a`
