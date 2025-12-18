# downloader.py
import yt_dlp
import os

def download_audio(url: str):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "downloaded_audio.%(ext)s",
        "quiet": True,
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)

    audio_path = "downloaded_audio.mp3"
    title = info.get("title", "Untitled video")
    thumbnail = info.get("thumbnail")  # may be None

    return audio_path, title, thumbnail
