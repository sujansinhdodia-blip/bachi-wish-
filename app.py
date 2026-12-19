# ==============================================================================
#  BHUVAN'S ("BACHI DARLING") VIP BIRTHDAY WEBSITE — FLASK BACKEND
# ==============================================================================
#  Run on Windows:
#      pip install -r requirements.txt
#      python app.py
#  Open in browser:
#      http://127.0.0.1:5000
# ==============================================================================

import mimetypes
import re
import socket
from pathlib import Path
from urllib.parse import quote, unquote

from flask import Flask, abort, render_template, send_from_directory

# ==============================================================================
#  >>> EDIT HERE <<<  (Customize everything for the birthday star!)
# ==============================================================================

# Base folder on your PC containing the "pic" and "song" sub-folders.
# Use a raw string (r"...") so Windows backslashes work cleanly.
MEDIA_ROOT = r"C:\Users\Sujansinh\OneDrive\Desktop\bhuvani pic and song"

# Birthday star details
NAME = "BHUVAN"
NICKNAME = "Bachi Darling"

# Next birthday countdown target (month: 1-12, day: 1-31)
BIRTHDAY_MONTH = 12
BIRTHDAY_DAY = 25

# Wishes from the whole gang (add, edit, or remove as many as you like!)
WISHES = [
    {
        "name": "The Whole Gang",
        "message": (
            "Happy Birthday, Bhuvan! From crazy late-night drives to nonstop laughter, "
            "you make every moment feel like a movie. Here's to another legendary year, Bachi Darling!"
        ),
    },
    {
        "name": "Sujan",
        "message": (
            "To my brother for life — may your glass always be full, your playlists always hit, "
            "and your vibes stay undefeated. Cheers to you, legend!"
        ),
    },
    {
        "name": "Nishchay",
        "message": (
            "Nobody turns an ordinary evening into a VIP party quite like you do. "
            "Stay wild, stay gold, and keep shining bright!"
        ),
    },
    {
        "name": "Tirth",
        "message": (
            "Thanks for always having everyone's back and bringing the loudest laughs. "
            "Wishing you health, wealth, and unforgettable nights ahead!"
        ),
    },
    {
        "name": "Tanishq",
        "message": (
            "Raise a toast to the man of the hour! May this new chapter bring bigger wins, "
            "crazier trips, and memories we'll talk about forever."
        ),
    },
    {
        "name": "Isha",
        "message": (
            "Happy Birthday Bachi Darling! Keep that unmatched energy, that golden heart, "
            "and let's celebrate tonight like there's no tomorrow!"
        ),
    },
]

# Colorful tag pills for "Why we love you, Bachi"
TAGS = [
    "Brother for life",
    "King of vibes",
    "Party starter",
    "Loyalty level 100",
    "Night-drive legend",
    "Unfiltered humor",
    "Heart of gold",
    "Always got our back",
    "DJ of the gang",
    "Main character energy",
    "Zero drama, pure vibes",
    "VIP certified",
]

# ==============================================================================
#  END OF "EDIT HERE" SECTION
# ==============================================================================

# Supported file extensions (case-insensitive)
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
VIDEO_EXTS = {".mp4", ".mov", ".webm"}
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".mpeg"}

# Allowed sub-folder names under MEDIA_ROOT for the /media route
ALLOWED_FOLDERS = {"pic", "song"}

# Ensure common media MIME types are always recognized on Windows
mimetypes.add_type("video/mp4", ".mp4")
mimetypes.add_type("video/quicktime", ".mov")
mimetypes.add_type("video/webm", ".webm")
mimetypes.add_type("audio/mpeg", ".mp3")
mimetypes.add_type("audio/mpeg", ".mpeg")
mimetypes.add_type("audio/wav", ".wav")
mimetypes.add_type("audio/mp4", ".m4a")
mimetypes.add_type("image/webp", ".webp")

app = Flask(__name__)


def natural_sort_key(filename: str):
    """Sort filenames naturally (e.g. photo2.jpg before photo10.jpg)."""
    parts = re.split(r"(\d+)", filename.lower())
    return [int(part) if part.isdigit() else part for part in parts]


def build_media_url(folder: str, filename: str) -> str:
    """Build a safely URL-encoded path for filenames with spaces or special chars."""
    return f"/media/{folder}/{quote(filename, safe='')}"


def resolve_subfolder(folder: str):
    """
    Resolve 'pic' or 'song' under MEDIA_ROOT.
    Falls back to the bundled ./media directory (for Vercel/cloud deployment)
    and also supports "pic'" (trailing apostrophe) if the folder on disk is named that way.
    """
    local_media = Path(__file__).resolve().parent / "media"
    roots = [Path(MEDIA_ROOT), local_media]
    for base_path in roots:
        if not base_path.is_dir():
            continue
        candidates = [base_path / folder]
        if folder == "pic":
            candidates.append(base_path / "pic'")
        for candidate in candidates:
            if candidate.is_dir():
                return candidate.resolve()
    return None


def scan_media():
    """
    Automatically scan MEDIA_ROOT/pic (or pic') and MEDIA_ROOT/song.
    Returns (photos, videos, songs) where each media entry is a dict with
    'name' and 'url'. Gracefully handles missing folders or empty directories.
    """
    pic_dir = resolve_subfolder("pic")
    song_dir = resolve_subfolder("song")

    photos = []
    videos = []
    songs = []

    if pic_dir is not None:
        for entry in sorted(pic_dir.iterdir(), key=lambda p: natural_sort_key(p.name)):
            if not entry.is_file():
                continue
            ext = entry.suffix.lower()
            item = {"name": entry.name, "url": build_media_url("pic", entry.name)}
            if ext in IMAGE_EXTS:
                photos.append(item)
            elif ext in VIDEO_EXTS:
                # Provide MIME hint for the <source> tag
                mime_map = {
                    ".mp4": "video/mp4",
                    ".mov": "video/quicktime",
                    ".webm": "video/webm",
                }
                item["mime"] = mime_map.get(ext, "video/mp4")
                videos.append(item)

    if song_dir is not None:
        for entry in sorted(song_dir.iterdir(), key=lambda p: natural_sort_key(p.name)):
            if not entry.is_file():
                continue
            ext = entry.suffix.lower()
            if ext in AUDIO_EXTS:
                mime_map = {
                    ".mp3": "audio/mpeg",
                    ".mpeg": "audio/mpeg",
                    ".wav": "audio/wav",
                    ".m4a": "audio/mp4",
                }
                songs.append(
                    {
                        "name": entry.stem,  # Display-friendly title without extension
                        "filename": entry.name,
                        "url": build_media_url("song", entry.name),
                        "mime": mime_map.get(ext, "audio/mpeg"),
                    }
                )

    return photos, videos, songs


@app.route("/")
def index():
    """Render the birthday bash website with live-scanned media."""
    photos, videos, songs = scan_media()
    primary_song = songs[0] if songs else None

    return render_template(
        "index.html",
        name=NAME,
        nickname=NICKNAME,
        birthday_month=BIRTHDAY_MONTH,
        birthday_day=BIRTHDAY_DAY,
        wishes=WISHES,
        tags=TAGS,
        photos=photos,
        videos=videos,
        song=primary_song,
        songs=songs,
        media_root=MEDIA_ROOT,
    )


@app.route("/media/<folder>/<path:filename>")
def serve_media(folder: str, filename: str):
    """
    Serve images, videos, and songs directly from MEDIA_ROOT/<folder>/<filename>.
    - Protects against directory traversal attacks.
    - Supports HTTP byte-range requests (conditional=True) so video/audio seeking works.
    - Handles spaces and special characters safely.
    """
    if folder not in ALLOWED_FOLDERS:
        abort(404)

    folder_path = resolve_subfolder(folder)
    if folder_path is None:
        abort(404)

    # Decode any percent-encoded characters safely
    decoded_name = unquote(filename)
    target_path = (folder_path / decoded_name).resolve()

    # Block path traversal outside the allowed media sub-folder
    try:
        target_path.relative_to(folder_path)
    except ValueError:
        abort(403)

    if not target_path.is_file():
        abort(404)

    # conditional=True enables HTTP 206 Partial Content for smooth video/audio seeking
    response = send_from_directory(
        directory=str(folder_path),
        path=target_path.name,
        conditional=True,
        as_attachment=False,
    )
    response.headers["Accept-Ranges"] = "bytes"
    return response


def get_local_ip() -> str:
    """Best-effort detection of this PC's Wi-Fi/LAN IP address for sharing."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't actually send traffic; just determines the preferred outbound interface
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


if __name__ == "__main__":
    local_ip = get_local_ip()
    photos, videos, songs = scan_media()
    print("=" * 64)
    print(f"  {NAME}'s ({NICKNAME}) Birthday Bash Server")
    print("=" * 64)
    print(f"  Media Root : {MEDIA_ROOT}")
    print(f"  Found      : {len(photos)} photos | {len(videos)} videos | {len(songs)} song(s)")
    print("-" * 64)
    print("  Open on this PC       : http://127.0.0.1:5000")
    print(f"  Open on same Wi-Fi    : http://{local_ip}:5000")
    print("=" * 64)

    # threaded=True keeps multiple video range requests and phone clients responsive
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
