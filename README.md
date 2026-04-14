# yt2flacmp3

Download audio from YouTube videos in MP3 (320kbps) or FLAC format.

## Requirements

- Python 3
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/)

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python script.py <youtube_url> <format>
```

- `format` — `mp3` or `flac`

### Examples

```bash
python script.py "https://www.youtube.com/watch?v=example" mp3
python script.py "https://www.youtube.com/watch?v=example" flac
```

## Project Structure

```
input/       — (reserved for future use)
output/      — downloaded audio files are saved here
script.py    — main script
```
