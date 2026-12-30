# mksubs.sh filmdir script.txt : ovoz balandligini tekislaydi va so'z vaqtlarini aniqlaydi
set -e
D=$(dirname "$0"); ffmpeg -v error -y -i $1/audio/voice_raw.mp3 -af loudnorm=I=-16:TP=-2:LRA=9 -ar 48000 -b:a 192k $1/audio/voice.mp3
python3 $D/align.py $2 $1/audio/voice.mp3 $1/audio/subs.json
