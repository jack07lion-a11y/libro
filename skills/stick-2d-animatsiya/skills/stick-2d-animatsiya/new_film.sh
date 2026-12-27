#!/bin/bash
# bash new_film.sh <papka>: kerakli dasturlarni o'rnatadi va ishlaydigan qolipni ochadi
set -e; H="$(cd "$(dirname "$0")" && pwd)"; D="${1:?papka nomi kerak}"; [ -e "$D/film.py" ] && { echo "$D bor, tegmadim"; exit 1; }
python3 -c "import cv2,scipy,numpy" 2>/dev/null || pip install -q opencv-python-headless scipy numpy || pip install -q --break-system-packages opencv-python-headless scipy numpy
python3 -c "import skia" 2>/dev/null || { pip install -q skia-python || pip install -q --break-system-packages skia-python; python3 -c "import skia" 2>/dev/null || { (apt-get update -qq && apt-get install -y -qq libegl1 libgl1 libgles2 fontconfig) >/dev/null; python3 -c "import skia"; }; }
command -v ffmpeg >/dev/null || apt-get install -y -qq ffmpeg >/dev/null
mkdir -p "$D/audio"; cp -r "$H/engine" "$D/"; cp "$H"/template/* "$D/"; echo "Tayyor: cd $D && python3 film.py sheet 6   (ko'rish),  bash build.sh nom   (video)"
