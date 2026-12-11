#!/bin/bash

exec >> log.log 2>&1

# Virtual environment activation
source venv/bin/activate

FFMPEG_PATH=$(command -v ffmpeg)
if [ -z "$FFMPEG_PATH" ]; then
    echo "Error: ffmpeg not found in PATH" >&2
    exit 1
fi

# Python script call
echo "calling from sh" 
echo "Using ffmpeg: $FFMPEG_PATH"
echo "python3  synch_audio_video.py"
python3 synch_audio_video.py "$FFMPEG_PATH"
