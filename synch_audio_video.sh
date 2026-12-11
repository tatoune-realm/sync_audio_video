#!/bin/bash

# Virtual environment activation
source venv/bin/activate

# Allow variables definition to be exported
source speech_translationDan1.env

# Python script call
python3 sync_audio_video_decale_marche.py "$@"
