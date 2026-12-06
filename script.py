import os
import subprocess

import yt_dlp


def get_video_length(url: str) -> int | None:
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:# type: ignore
        info = ydl.extract_info(url, download=False)

    seconds = info.get("duration")
    if seconds is None:
        return None

    return int(seconds)


def get_stream_url(url: str) -> str | None:
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "noplaylist": True,
        "format": "bestvideo[height<=1080][protocol^=http]/best[height<=1080][protocol^=http]",
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:# type: ignore
        info = ydl.extract_info(url, download=False)

    return info.get("url")


def processing_video(url: str, output_dir: str = "resource", interval: int = 10):
    t = get_video_length(url)
    if t is None:
        print("could not get video length")
        return

    stream_url = get_stream_url(url)
    if stream_url is None:
        print("could not get stream url")
        return

    os.makedirs(output_dir, exist_ok=True)

    for idx, sec in enumerate(range(0, t, interval), start=1):
        output_path = os.path.join(output_dir, f"{idx}.jpg")
        cmd = [
            "ffmpeg",
            "-y",
            "-loglevel", "error",
            "-ss", str(sec),
            "-i", stream_url,
            "-frames:v", "1",
            "-q:v", "2",
            output_path,
        ]
        subprocess.run(cmd, check=True)
        print(f"saved {output_path} ({sec}s)")


def processing_playlist(url: str, interval: int = 10):
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:# type: ignore
        info = ydl.extract_info(url, download=False)

    entries = info.get("entries", [])
    for idx, entry in enumerate(entries, start=1):# type: ignore
        video_url = entry.get("url")
        if not video_url and entry.get("id"):
            video_url = f"https://www.youtube.com/watch?v={entry['id']}"

        if video_url:
            video_dir = os.path.join("resource", str(idx))
            processing_video(video_url, output_dir=video_dir, interval=interval)


url = input("enter the yt video or playlist url: ").strip()

if "shorts" in url:
    print("pls enter video or playlist link")
elif "playlist" in url:
    processing_playlist(url)
elif "watch" in url or "youtu.be" in url:
    processing_video(url)
else:
    print("pls enter a valid yt video or playlist link")
