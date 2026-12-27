#!/bin/bash
# To'liq render: 4 oqim, uzilsa davom etadi
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g)
for k in 0 1 2 3; do (for q in 1 2 3 4 5 6; do node film/render.js run $k 4 && break; done) & done; wait
ls ${OUT:-/tmp/kadr}/*.jpg | wc -l
