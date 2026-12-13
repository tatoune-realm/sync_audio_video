# Audio and Video Synchronization

This project synchronizes an external WAV recording with the audio in a MOV
video. It detects the time offset between the two audio tracks and exports a
new MOV file with the original video and synchronized audio.

## Input files

Place exactly one source `.mov` file and one `.wav` file in the `media/`
directory. The filenames do not need to match. For example:

```text
media/
├── camera_recording.mov
└── external_audio.wav
```

The script uses the `media/` directory next to `sync_audio_video.py` by
default. To use a different directory, change `INPUT_DIR` near the top of
`sync_audio_video.py`.

## Run

Call the bash script

```bash
sync_audio_video.sh
```

Il loads the virtual environement et launches the python script.

The synchronized video is saved as `media/video_sync.mov`. If that output file
already exists, it is overwritten. It is not counted as an input video, so you
can run the script again with the same source files.

The script reports the detected offset. It raises an error if the input
directory is missing or does not contain exactly one source MOV and one WAV.

---

## Requirements

- Python 3
- FFmpeg available on your `PATH`
    if not it musht be defined on sync_audio_video.sh script
- The Python packages listed in `requirements.txt`

## Setup

Install FFmpeg if it is not already available, then create a virtual environment
and install the Python dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```
