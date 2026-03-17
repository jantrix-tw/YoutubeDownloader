# YouTube Downloader (pytube)

Simple YouTube video downloader using Python's `pytube` library.

## Installation

```bash
pip install pytube
```

## Usage

```bash
# Download highest quality
python3 yt-downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Download audio only (MP4)
python3 yt-downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --quality audio_only

# Download specific resolution
python3 yt-downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --quality 720p

# Save to specific directory
python3 yt-downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --output ~/Downloads
```

## Options

- `-o, --output`: Output directory (default: current directory)
- `-q, --quality`: Video quality
  - `highest` (default)
  - `audio_only`
  - `720p`, `480p`, `360p`, `240p`

## Features

✓ Download videos in multiple qualities
✓ Audio-only download
✓ Progress indication
✓ Error handling
✓ Cross-platform support

## GitHub

Ready to push to GitHub at your command! 🚀

## License

MIT
