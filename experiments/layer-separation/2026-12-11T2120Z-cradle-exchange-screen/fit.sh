#!/bin/sh
# Usage: sh fit.sh source.png donor.png
set -eu
magick "$1" -crop 408x454+86+382 +repage source-crop.png
magick "$2" -alpha on -virtual-pixel transparent -define distort:viewport=408x454+0+0 -distort Affine '123,237 47,88 998,390 344,138 1121,1290 380,423' +repage -channel A -fx 'u<0.024?0:(u>0.972?1:u)' +channel PNG32:screen-crop.rgba.png
magick -size 1536x1024 xc:none screen-crop.rgba.png -geometry +86+382 -compose Over -composite PNG32:screen-native-frame.rgba.png
magick source-crop.png \( -size 408x454 xc:'#15141a' screen-crop.rgba.png -compose Over -composite \) \( -size 408x454 xc:'#d7dae0' screen-crop.rgba.png -compose Over -composite \) \( source-crop.png screen-crop.rgba.png -compose Over -composite \) +append -quality 94 proof.jpg
