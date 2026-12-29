#!/bin/sh
# OGG tovushlarni WAV qiladi (sound.py WAV o'qiydi)
cd "$(dirname "$0")/../assets" && for f in */*.ogg; do [ -f "${f%.ogg}.wav" ] || ffmpeg -loglevel error -y -i "$f" "${f%.ogg}.wav"; done
