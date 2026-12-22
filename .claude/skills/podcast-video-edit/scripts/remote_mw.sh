#!/bin/bash
# usage: remote_mw.sh <workdir> <track> <master_start> <dur>   whisper one short span of one track
W=$1
off=$(python3 -c "import json;print(json.load(open('$W/offsets.json'))['$2'])")
s=$(python3 -c "print($3-($off))")
mkdir -p "$W/seam"
ffmpeg -v error -y -ss "$s" -t "$4" -i "$W/audio/$2_16k.wav" -af apad=pad_dur=1 "$W/seam/_mw.wav"
echo "$2 $3+$4: $(whisper-cli -m ~/.cache/whisper/ggml-small.en.bin -f "$W/seam/_mw.wav" -mc 0 -np -nt 2>/dev/null | tr '\n' ' ')"
