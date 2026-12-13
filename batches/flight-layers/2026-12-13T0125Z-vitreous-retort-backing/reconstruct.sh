#!/usr/bin/env bash
set -euo pipefail
[[ $(git hash-object parent.png) == 086b9aa5d4ad181991758fafc43bab710c9fffaf ]]
[[ $(git hash-object glass.png) == 4cdeead3a258e387986a373461bc986089d159dc ]]
if [[ -f donor.png ]]; then
 [[ $(git hash-object donor.png) == 69a035415d5b49bc8c82815792d9118cfa4c5a29 ]]
 convert glass.png -alpha extract -define png:color-type=0 original-mask.png
 convert original-mask.png -morphology Erode Disk:3 -blur 0x1.1 original-mask.png -compose Multiply -composite mask.png
 convert donor.png mask.png -alpha off -compose CopyOpacity -composite -crop 271x252+795+137 +repage PNG32:backing-patch.png
fi
convert parent.png backing-patch.png -geometry +795+137 -compose Over -composite +repage PNG24:backing.png
convert backing.png glass.png -compose Over -composite PNG24:glazed-replay.png
