#!/bin/sh
# Usage: sh mix.sh pinned-screen.rgba.png recorded-donor.png published-backing.png
set -eu
t=$(mktemp -d)
trap 'rm -f "$t/alpha.png" "$t/mask.png" "$t/insert.png" "$t/rgb.png" "$t/before.png" "$t/after.png"; rmdir "$t"' EXIT
magick -size 151x149 xc:black -fill white -draw 'ellipse 82,85 22,26 0,360' -blur 0x3.5 -alpha off -colorspace Gray -depth 8 "$t/mask.png"
magick -size 408x454 xc:black "$t/mask.png" -geometry +158+178 -compose Over -composite -depth 8 coverage.png
magick "$2" -resize '151x149!' "$t/mask.png" -alpha off -compose CopyOpacity -composite PNG32:"$t/insert.png"
magick "$1" -alpha off "$t/insert.png" -geometry +158+178 -compose Over -composite PNG24:"$t/rgb.png"
magick "$1" -alpha extract -depth 8 "$t/alpha.png"
magick "$t/rgb.png" "$t/alpha.png" -alpha off -compose CopyOpacity -composite PNG32:repaired-screen.rgba.png
magick "$3" "$1" -compose Over -composite PNG24:"$t/before.png"
magick "$3" repaired-screen.rgba.png -compose Over -composite PNG24:"$t/after.png"
magick "$t/before.png" "$t/after.png" \( "$t/after.png" -crop 151x149+158+178 +repage -resize 200% \) +append -quality 94 comparison.jpg
