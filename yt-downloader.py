#!/usr/bin/env python3
"""
YouTube Downloader using pytube
Download videos from YouTube with quality selection
"""

import os
import sys
import argparse
from pathlib import Path

try:
    from pytube import YouTube
    from pytube.exceptions import PytubeError
except ImportError:
    print("Error: pytube not installed. Install with: pip install pytube")
    sys.exit(1)


def download_video(url, output_path=None, quality="highest"):
    """
    Download YouTube video
    
    Args:
        url: YouTube video URL
        output_path: Output directory (default: current directory)
        quality: Video quality - 'highest', 'audio_only', or specific resolution
    
    Returns:
        bool: True if successful
    """
    try:
        print(f"📥 Downloading: {url}")
        
        yt = YouTube(url)
        print(f"✓ Title: {yt.title}")
        print(f"✓ Duration: {yt.length}s")
        print(f"✓ Author: {yt.author}")
        
        # Set output path
        if output_path is None:
            output_path = os.getcwd()
        else:
            Path(output_path).mkdir(parents=True, exist_ok=True)
        
        # Select stream based on quality
        if quality == "audio_only":
            print("\n🔊 Downloading audio only (MP4)...")
            stream = yt.streams.filter(only_audio=True).first()
        elif quality == "highest":
            print("\n📹 Downloading highest quality...")
            stream = yt.streams.get_highest_resolution()
        else:
            # Specific resolution like "720p" or "1080p"
            print(f"\n📹 Downloading {quality} quality...")
            stream = yt.streams.filter(res=quality).first()
            if stream is None:
                available = [s.resolution for s in yt.streams.filter(progressive=True)]
                print(f"❌ Resolution {quality} not available. Available: {available}")
                return False
        
        if stream is None:
            print("❌ No suitable stream found")
            return False
        
        print(f"💾 Saving to: {output_path}")
        output_file = stream.download(output_path=output_path)
        print(f"✅ Download complete: {output_file}")
        return True
        
    except PytubeError as e:
        print(f"❌ Pytube Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Download YouTube videos using pytube",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 yt-downloader.py "https://www.youtube.com/watch?v=jw_o0xr8MWU"
  python3 yt-downloader.py "https://www.youtube.com/watch?v=..." --quality audio_only
  python3 yt-downloader.py "https://www.youtube.com/watch?v=..." --output ~/Downloads --quality 720p
        """
    )
    
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "-o", "--output",
        help="Output directory (default: current directory)",
        default=None
    )
    parser.add_argument(
        "-q", "--quality",
        choices=["highest", "audio_only", "720p", "480p", "360p", "240p"],
        default="highest",
        help="Video quality (default: highest)"
    )
    
    args = parser.parse_args()
    
    success = download_video(args.url, args.output, args.quality)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
