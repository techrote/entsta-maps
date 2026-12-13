#!/usr/bin/env bash
set -euo pipefail
[[ $(git hash-object parent.png) == 086b9aa5d4ad181991758fafc43bab710c9fffaf ]]
[[ $(git hash-object glass.png) == 4cdeead3a258e387986a373461bc986089d159dc ]]
[[ $(git hash-object backing.png) == ea5507b8952837188b06242acef7c9056fa2fc58 ]]
convert glass.png -alpha extract mask.png
convert mask.png -morphology Erode Disk:2 keep-rim.png
convert mask.png -morphology Erode Disk:8 -blur 0x2.5 keep-rim.png -compose Multiply -composite -evaluate Multiply 0.47 transmission.png
convert mask.png transmission.png -fx 'max(0,u-v)' -depth 8 alpha.png
convert glass.png alpha.png -alpha off -compose CopyOpacity -composite PNG32:glaze-partial.png
convert backing.png glaze-partial.png -compose Over -composite PNG24:reveal.png
convert backing.png glass.png -compose Over -composite PNG24:closed-control.png
