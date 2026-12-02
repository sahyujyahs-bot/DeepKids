#!/bin/sh
# Mix the voice track: founder clips as recorded (cut between words), Alba for the five unit questions.
# usage: sh audio.sh GAIN_DB  -> voice/mix.wav (54.7 s)
V=../voice/founder-voiceover-10-slides-1m53.m4a; G=${1:-0}
cd "$(dirname "$0")"
ffmpeg -loglevel error -y \
 -ss 37.35 -to 40.60 -i $V -ss 40.90 -to 44.10 -i $V -ss 44.20 -to 47.25 -i $V -ss 107.50 -to 111.60 -i $V \
 -i voice/q1.wav -i voice/q2.wav -i voice/q3.wav -i voice/q4.wav -i voice/q5.wav \
 -filter_complex "
[0]afade=in:d=0.03,afade=out:st=3.2:d=0.05,adelay=600|600,aresample=44100,pan=mono|c0=c0[a];
[1]afade=in:d=0.03,afade=out:st=3.15:d=0.05,adelay=4300|4300,aresample=44100,pan=mono|c0=c0[b];
[2]afade=in:d=0.03,afade=out:st=3.0:d=0.05,adelay=45300|45300,aresample=44100,pan=mono|c0=c0[c];
[3]afade=in:d=0.03,afade=out:st=4.0:d=0.08,adelay=49100|49100,aresample=44100,pan=mono|c0=c0[d];
[a][b][c][d]amix=inputs=4:normalize=0,volume=${G}dB[f];
[4]adelay=8500|8500,aresample=44100,pan=mono|c0=c0[q1];[5]adelay=14700|14700,aresample=44100,pan=mono|c0=c0[q2];[6]adelay=21900|21900,aresample=44100,pan=mono|c0=c0[q3];[7]adelay=27300|27300,aresample=44100,pan=mono|c0=c0[q4];[8]adelay=35300|35300,aresample=44100,pan=mono|c0=c0[q5];
[q1][q2][q3][q4][q5]amix=inputs=5:normalize=0,volume=0dB[q];
[f][q]amix=inputs=2:normalize=0,apad=whole_dur=54.7,atrim=0:54.7,alimiter=limit=0.89:level=false[o]" -map "[o]" -ar 44100 voice/mix.wav
