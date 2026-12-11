#!/bin/sh
# Usage: sh fit.sh pinned-full-source.png frost-donor.png
# Geometry traced against original crop; conservatively stays inside front membrane.
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/crop.png "$tmp"/alpha.png; rmdir "$tmp"' EXIT
magick "$2" -resize '305x312!' -alpha off "$tmp/crop.png"
magick -size 305x312 xc:black -fill white -draw 'polygon 56,31 94,78 123,103 158,136 192,154 226,172 226,226 200,243 177,250 129,256 91,255 57,239' \
 -fill black -draw 'polygon 99,107 116,105 128,115 129,141 116,149 104,142 polygon 64,183 78,148 94,146 111,154 119,184 118,209 108,239 89,246 70,232 60,208 polygon 159,182 170,169 180,169 190,188 191,203 180,220 168,218 160,206 polygon 192,244 206,231 228,229 238,247 236,266 194,266 polygon 93,253 115,248 134,259 132,275 91,275 polygon 151,254 171,245 193,254 193,273 149,273' \
 -alpha off -colorspace Gray -blur 0x1 -evaluate multiply 0.77 -depth 8 "$tmp/alpha.png"
magick "$tmp/crop.png" "$tmp/alpha.png" -alpha off -compose CopyOpacity -composite PNG32:frost-insert.png
magick "$1" frost-insert.png -geometry +72+9 -compose Over -composite PNG24:frost-preview.png
magick \( "$1" -crop 305x312+72+9 +repage \) \( frost-preview.png -crop 305x312+72+9 +repage \) +append -quality 93 comparison.jpg
