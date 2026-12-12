"""Compare two existing nadir plates without altering or fitting either asset."""
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

concept, model, out = map(Path, sys.argv[1:])
out.mkdir(parents=True, exist_ok=True)
size = (1350, 675)
raw = Image.open(concept).convert("RGBA")
src = raw.resize(size, Image.Resampling.BOX)
dst = Image.open(model).convert("RGBA")
assert dst.size == size
roi = (970, 314, 1285, 435)
bands = [(1000, 1050), (1075, 1125), (1150, 1190), (1190, 1220), (1220, 1250), (1250, 1285)]
result = {"size": size, "concept_size": raw.size, "alpha_threshold": 40,
          "roi_xyxy_half_open": roi, "plates": {}}
panel = Image.new("RGB", (696, 590), (23, 30, 40))
draw = ImageDraw.Draw(panel)
for idx, (name, image) in enumerate((("concept", src), ("model", dst))):
    alpha = np.asarray(image.getchannel("A"))
    x0, y0, x1, y1 = roi
    mask = alpha[y0:y1,x0:x1] >= 40
    yp, xp = np.nonzero(mask)
    part = image.crop(roi).resize(((x1-x0)*2,(y1-y0)*2), Image.Resampling.NEAREST)
    top = 30 + 285*idx
    panel.paste(part, (38, top), part)
    draw.text((39,top-20), f"{name.upper()} | tail crop at 2x | same canvas coordinates",
              fill=(235,238,246))
    for x in (1000, 1050, 1100, 1150, 1200, 1250):
        u = 38 + (x-x0)*2
        draw.line((u,top+242,u,top+248), fill=(173,190,218))
        draw.text((u-13,top+251),str(x),fill=(173,190,218))
    stats = []
    for a,b in bands:
        sub = mask[:,a-x0:b-x0]
        yr,xr = np.nonzero(sub)
        stats.append({"x": [a,b], "sampled_pixels": int(len(xr)),
                      "y_inclusive": [int(yr.min()+y0),int(yr.max()+y0)] if len(yr) else None,
                      "median_covered_y_pixels_per_column": float(np.median(sub.sum(axis=0)))})
    result["plates"][name] = {"tail_support_bounds_inclusive": [int(xp.min()+x0),int(yp.min()+y0),int(xp.max()+x0),int(yp.max()+y0)],
                              "bands": stats}
(out/"tail-measurements.json").write_text(json.dumps(result, indent=2)+"\n")
panel.save(out/"tail-comparison.png")
