#!/bin/sh
# Usage: sh register.sh pinned-source.png backing-donor.png fitted-screen.rgba.png
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/donor.png "$tmp"/hard.png "$tmp"/patch.png "$tmp"/source-crop.png "$tmp"/fitted.png; rmdir "$tmp"' EXIT
magick "$1" -crop 408x454+86+382 +repage "$tmp/source-crop.png"
magick "$2" -resize '408x454!' +repage -channel R -fx "u+(14-7*min(1,max(0,(j-150)/100)))/255" -channel G -fx "u+(14-4*min(1,max(0,(j-150)/100)))/255" -channel B -fx "u+13/255" +channel "$tmp/donor.png"
magick -size 408x454 xc:black -draw "$(cat mask.mvg)" -alpha off -colorspace Gray -depth 8 "$tmp/hard.png"
# Soften only within the traced polygon. Do not expand onto fixed structure.
magick "$tmp/hard.png" -blur 0x1.15 "$tmp/hard.png" -compose Multiply -composite -depth 8 coverage.png
magick "$tmp/donor.png" coverage.png -alpha off -compose CopyOpacity -composite PNG32:"$tmp/patch.png"
magick "$tmp/source-crop.png" "$tmp/patch.png" -compose Over -composite PNG24:backing-crop.png
magick "$1" "$tmp/patch.png" -geometry +86+382 -compose Over -composite PNG24:screen-off-preview.png
magick backing-crop.png "$3" -compose Over -composite PNG24:"$tmp/fitted.png"
magick "$tmp/source-crop.png" backing-crop.png "$tmp/fitted.png" +append -quality 94 comparison.jpg
