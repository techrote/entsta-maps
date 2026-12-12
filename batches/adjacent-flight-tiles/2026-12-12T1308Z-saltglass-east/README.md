# Saltglass Sounding · east berth extension

Pinned west parent [103f9dd](https://github.com/techrote/entsta-maps/commit/103f9dd2fafe2eb938a7bd06f11c1102745306a3), blob `2e596aa5f83a7d3f95dbce32983e191e62f697fe`. Only the exact native x=[1420,1774) boundary strip was supplied to ImageGen. Both plates 1774×887 RGB. World seam x=1774, east offset (1774,0), no scaling/warp or overwrite. Intended shared dark flight aperture y=[381,575).

48-column guards on either side share 199 consecutive rows (y=[376,575)) where max RGB≤30. At the seam itself the lane average absolute RGB-channel difference is only 1.44/255. **Not a seamless set**: upper winch repeat is conspicuous, edge strip y=[345,376) differs by 42.05/255; lower platform weld strip y=[675,755) differs by 15.15/255. The two conflicting silhouettes and the stepped platform outline need a localized seam repair; preserve the actual vacuum lane and parent when doing it. Visual bounds only, not collision or runtime.

[Native east tile](east.png) · [pair](pair.jpg) · [native join crop scaled for review](join.jpg) · [seam metrics](seam.json) · [grid manifest](tile.json). Tags: side-on, east-extension, sail, basalt, seam-hold, flight-aperture.

Exact ImageGen prompt:

> Create one NEW EAST continuation tile for the attached 354x887 right-edge crop of the Saltglass Sounding side-on orbital environment. Output 2:1 1774x887, entirely new tile to the RIGHT of the reference. The reference's last column matches the first column of the new image at the same vertical coordinates, no resize/reframe. Exact strict side-on orthographic, no receding floor or horizon. At new left boundary the tiny upper sail winch foot enters at y=345-376 (only above the shared dark lane), and the side of a charcoal basalt beam/ramp enters at y=575 and continues below. Keep y=381 through y=575 as completely empty near-black vacuum across the entire NEW tile, no tiny skiff in the centre and no collision-looking detail. Continue the gold coupler lip only through the leftmost few percent; farther right introduce a distinct torn white-and-oxidized-teal foil set above and separate small ore ballast/drop-off station below. Four detailed material cues: pitted aged iron, worn painted white sail band, oxidized teal structural rods, coarse dark basalt. No text, UI, dense stars, flames, paintings inside the middle, other tile duplicate or collage.

- `east.png`: `86c143bd3aeb20e5603b5a54a1930813a10d0633`
- `join.jpg`: `41c70f66b5f1c9148c81cb49dbfd3186eb29e400`
- `pair.jpg`: `f74a894521f735a5b19ee29d480b7c26138001e5`
- `seam.json`: `3bca2442d4c1d3c5c1e677243636fa8291232cd7`
