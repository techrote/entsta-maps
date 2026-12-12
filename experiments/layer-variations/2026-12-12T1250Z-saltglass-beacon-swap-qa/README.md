# Saltglass · registered two-beacon swap check

[Shared source](https://github.com/techrote/entsta-maps/commit/103f9dd2fafe2eb938a7bd06f11c1102745306a3), 1774×887 RGB, blob `2e596aa5f83a7d3f95dbce32983e191e62f697fe`, and [bounded cyan state](https://github.com/techrote/entsta-maps/commit/8daf4119cb5d7dbfa90c8ee43f1d4d3f49361d73). Wrap the exact existing donor pixels and exact mask from that verified state into two native **straight-RGBA** cards. Card 1 is 55×55 at (1228,620), card 2 at (1673,609). Keep their interiors, mounts and bloom fixed to the landing-platform plane. A=0 is exterior, fractional alpha is an edit feather, not physical glass transmission.

Offline Pillow source-over comparison: 2,902 differing pixels vs amber, none outside the mask or in the y=[381,575) flight band; compared to the earlier float composite, 1,573,501 pixels exact, all others differ by at most one code value from rounding. The colour change is visible in the matched 630-pixel overview (top amber / bottom cyan) and in the original variant's ship-scale detail; no claim on visibility while flying or gameplay semantics. For parallax, keep cards parented to the dock, not the backdrop; moving the full dock separately would still require overscan behind the lip and includes no invented backing here.

[Matched overview](matched-overview.jpg) · [near beacon](beacon-1.png) · [far beacon](beacon-2.png) · [transform](swap.py) · [receipt](receipt.json).

- `beacon-1.png`: `0458dbe4023e9c40c55505588df628d31fb88bf7`
- `beacon-2.png`: `ab4e9c6fe69d993eb1be31929def557263700bd8`
- `matched-overview.jpg`: `7b30588b5bb373f289a9aa11f84e736d29a1abf7`
- `swap.py`: `7eb541ee7ca6af9cec95e774c1e428bbe5b4dee0`
- `receipt.json`: `fe2ab8ef7e0fa324a1da840236093aba74f091a7`
