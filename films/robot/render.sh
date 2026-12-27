#!/bin/bash
# bash render.sh: 240 kadr, Full HD, 10 namuna. Uzilsa qolgan joyidan davom etadi (2 soatlik bo'lak).
cd "$(dirname "$0")"; mkdir -p frames; end=$((SECONDS+7000))
while [ $SECONDS -lt $end ] && [ $(ls frames/0*.png 2>/dev/null | wc -l) -lt 240 ]; do timeout $((end-SECONDS)) python3 scene.py frames 1920 10 0:240 2>&1 | grep --line-buffered "KADR\|Error" >> frames/log.txt; sleep 2; done
ls frames/0*.png | wc -l
