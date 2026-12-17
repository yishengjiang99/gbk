#!/bin/bash
# usage: ./mkdraft.sh <dir>  -> <dir>/song.wav (gbk engine + export master chain), song.mp3, gate on the folder
set -e
D=$(realpath $1); G=/workspace/gbk
(cd $G && node --import tsx/esm scripts/artist-render.ts $D/project.json --out $D/song.wav) > $D/artist-render.json
ffmpeg -hide_banner -loglevel error -y -i $D/song.wav -codec:a libmp3lame -b:a 192k $D/song.mp3
python3 -c "import json;r=json.load(open('$D/artist-render.json'));print('$1',r['durationSeconds'],json.dumps(r['loudness']),r['warnings'])"
