# Vesper Spindle: sail-repair field (concept, alpha HOLD)

True overhead orbital composition, not a side-on level basis or gameplay-qualified. Three separated salvage assemblies define a broad opening and a central turning pocket. Upper-left sail damage and scattered couplers read in thumbnail; the lower truss acts as a boundary, not collision geometry. Pinned aesthetic context: [The Tattered Orrery](https://github.com/techrote/entsta-maps/blob/ad4e1d5824c527ac4576a69fb4b2245624ee1549/batches/ongoing-concepts/2026-12-11T0300Z-tattered-orrery/es-008-the-tattered-orrery.png). No donor pixels passed to ImageGen.

Native RGBA is 1774×887. 914,986 pixels are alpha zero. Central pocket witnesses (1040,350) and (1110,460) are both alpha zero and at least 163 px from alpha >16. Foil perforations and the assembled silhouette read on the mattes. However, only 115 pixels in the whole file are fully opaque, and none of the 205,179 pixels in the four-pixel-eroded alpha≥200 core are opaque. Do not use this as a production overlay yet: opaque-metal masking needs an independent, source-registered pass that preserves foil translucency. Bottom/side approach widths have not been tested against a player hull.

[Native plate](vesper-spindle.png) · [Dark matte](dark.jpg) · [Light matte](light.jpg)

Tags: overhead, outdoor, salvage, foil, repair-yard, turning-pocket, alpha-hold.

Exact ImageGen prompt (transparent background enabled):

> Native true RGBA transparent PNG, ultrawide game environment asset. Dead straight down 90-degree orthographic plan of a fragmented orbital sail repair field named Vesper Spindle, 3 distinct skeletal structures surrounding an obviously empty traversable diagonal passage from southwest to northeast, with a larger clear turning pocket between the two northern fragments. No enclosed rooms, no filled backing, no horizon, no perspective, no isometric, no text, no stars, no floor, no cast shadows in empty space. One asymmetric fan of delicate extremely thin holographic violet ice-blue solar foil on skeletal tension spokes, two torn angular margins and genuinely open holes. Elsewhere dark oxidized structural metal and small worn ivory couplers with narrow gold articulation pins, exposed broken cable ends, varied scale and sparse crisp details. Iridescence and partial translucency only on foil, solid structural rails fully opaque and only edge antialias alpha; vacuum and holes must be true alpha zero. Leave clear margin all around. Environmental route should read through negative space at thumbnail size, textured detail reads close. Original composition, cinematic material detail but directly overhead plan view only.

Native output Git blob: `96b9d2d8319b42ee39871025e57785eeacf76743`.
