
import argparse
import subprocess
import numpy as np
from pathlib import Path
from scipy.signal import correlate, correlation_lags

BASE_DIR = Path(__file__).parent
INPUT_DIR = BASE_DIR / "media"
OUTPUT_PATH = INPUT_DIR / "video_sync.mov"
VIDEO_DELAY_SECONDS = 0.2


def extract_audio(file_path, ffmpeg_path):
    """Extract the first 60 seconds of audio as a mono signal."""

    command = [
        ffmpeg_path,
        "-v", "error",
        "-i", str(file_path),
        "-t", "10",
        "-vn",
        "-ac", "1",
        "-ar", "2000",
        "-f", "f32le",
        "pipe:1"
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        check=True
    )

    return np.frombuffer(
        result.stdout,
        dtype=np.float32
    ).copy()


def find_offset(video_path, audio_path, ffmpeg_path):
    """Find the time offset between the video audio and WAV."""

    video_signal = extract_audio(video_path, ffmpeg_path)
    audio_signal = extract_audio(audio_path, ffmpeg_path)

    if len(video_signal) < 1000 or len(audio_signal) < 1000:
        raise ValueError("Audio signal is too short or missing.")

    # Remove DC offset
    video_signal -= np.mean(video_signal)
    audio_signal -= np.mean(audio_signal)

    # Calculate cross-correlation
    correlation = correlate(
        video_signal,
        audio_signal,
        mode="full",
        method="fft"
    )

    lags = correlation_lags(
        len(video_signal),
        len(audio_signal),
        mode="full"
    )

    # Search within a +/- 30-second window
    valid = np.abs(lags) <= 60000
    valid_indices = np.flatnonzero(valid)

    best_index = valid_indices[
        np.argmax(np.abs(correlation[valid]))
    ]

    offset = lags[best_index] / 2000

    return float(offset)


def synchronize(video_path, audio_path, output_path, ffmpeg_path):
    """Synchronize the WAV with the video and export the result."""

    offset = find_offset(video_path, audio_path, ffmpeg_path)

    print(f"Detected offset: {offset:+.4f} seconds")

    if offset > 0:
        delay_ms = round(offset * 1000)
        audio_filter = f"adelay=delays={delay_ms}:all=1"

    elif offset < 0:
        trim_seconds = abs(offset)

        audio_filter = (
            f"atrim=start={trim_seconds:.4f},"
            "asetpts=PTS-STARTPTS"
        )

    else:
        audio_filter = "anull"

    command = [
        ffmpeg_path,
        "-y",
        "-itsoffset", str(VIDEO_DELAY_SECONDS),
        "-i", str(video_path),
        "-i", str(audio_path),
        "-filter_complex",
        f"[1:a]{audio_filter},apad=pad_dur={VIDEO_DELAY_SECONDS}[audio]",
        "-map", "0:v:0",
        "-map", "[audio]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(output_path)
    ]

    subprocess.run(command, check=True)

    print(f"Successfully exported: {output_path.name}")


def main():
    """Synchronize the only MOV/WAV pair in the input directory."""

    parser = argparse.ArgumentParser()
    parser.add_argument("ffmpeg_path", help="Path to the ffmpeg executable")
    args = parser.parse_args()

    print(f"Input directory: {INPUT_DIR}")
    if not INPUT_DIR.is_dir():
        raise FileNotFoundError(f"Input directory not found: {INPUT_DIR}")

    files = [path for path in INPUT_DIR.iterdir() if path.is_file()]
    video_files = [
        path for path in files
        if path.suffix.lower() == ".mov" and path != OUTPUT_PATH
    ]
    audio_files = [
        path for path in files
        if path.suffix.lower() == ".wav"
    ]

    if len(video_files) != 1 or len(audio_files) != 1:
        raise ValueError(
            f"Expected exactly one input .mov and one .wav in {INPUT_DIR}; "
            f"found {len(video_files)} .mov and {len(audio_files)} .wav."
        )

    synchronize(video_files[0], audio_files[0], OUTPUT_PATH, args.ffmpeg_path)


if __name__ == "__main__":
    main()
