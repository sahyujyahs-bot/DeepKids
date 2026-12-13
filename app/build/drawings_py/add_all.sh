#!/bin/sh
# sh app/build/drawings_py/add_all.sh <folder of rendered PNGs named <unit id>__<key>.png>: adds each to its unit
for f in "$1"/*.png; do b=$(basename "$f" .png); python3 app/build/add_drawing.py "${b%%__*}" "${b##*__}" "$f"; done
