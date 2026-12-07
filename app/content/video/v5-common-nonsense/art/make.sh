#!/bin/sh
# sh make.sh N name : render video N in 4 parallel parts, join, add sound
N=$1; O=$2; cd "$(dirname "$0")"; E=$(python3 -c "import json;print(json.load(open('../voice/tl$N.json'))['END'])")
for i in 0 1 2 3; do node render.js ../voice/tl$N.json ../out/p$N$i.mp4 $(python3 -c "print($i*$E/4)") $(python3 -c "print(($i+1)*$E/4)") > ../out/r$N$i.log 2>&1 & done; wait
cd ../out; printf "file 'p${N}0.mp4'\nfile 'p${N}1.mp4'\nfile 'p${N}2.mp4'\nfile 'p${N}3.mp4'\n" > parts$N.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i parts$N.txt -c copy v$N.mp4 && ffmpeg -y -loglevel error -i v$N.mp4 -i mix$N.wav -map 0:v -map 1:a -af "loudnorm=I=-16:TP=-1.5,aresample=44100" -c:v libx264 -preset medium -crf 24 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $O
ffmpeg -i $O -af volumedetect -f null - 2>&1 | grep mean_volume; for s in v a; do ffprobe -v error -select_streams $s:0 -show_entries stream=duration -of csv=p=0 $O; done; rm -f p$N?.mp4 v$N.mp4 parts$N.txt; echo done-$N
