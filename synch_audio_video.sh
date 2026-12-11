#!/bin/bash

exec > logs/synch_audio_video.log 2>&1

# Virtual environment activation
source venv/bin/activate

FFMPEG_PATH="/usr/local/bin/ffmpeg"
if [ -z "$FFMPEG_PATH" ]; then
    echo "Error: ffmpeg not found in PATH" >&2
    exit 1
fi

# Python script call
echo "START"
echo $(date -f"%Y-%m-%d %H:%M:%S")

echo "Using ffmpeg: $FFMPEG_PATH"

echo "python3  synch_audio_video.py $FFMPEG_PATH"
python3 synch_audio_video.py "$FFMPEG_PATH"

echo "END"
