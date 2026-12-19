# Bhuvan's ("Bachi Darling") VIP Birthday Website

A ready-to-run Flask birthday website with a luxury nightlife theme, automatic media folder scanning, video seeking support, background music controls, confetti bursts, masonry photo gallery with lightbox, and animated wishes wall.

## Folder Structure

```text
bhuvani/
├── app.py                  # Flask backend + EDIT HERE settings
├── requirements.txt        # Python dependencies
├── README.md               # Setup guide
└── templates/
    └── index.html          # Complete frontend (HTML5 + CSS3 + vanilla JS)
```

## Quick Start (Windows)

1. Open Command Prompt or PowerShell in this project folder.
2. Install Flask:
   ```cmd
   pip install flask
   ```
   *(Or `pip install -r requirements.txt`)*
3. Run the server:
   ```cmd
   python app.py
   ```
4. Open in your browser:
   ```text
   http://127.0.0.1:5000
   ```

## Share on the Same Wi-Fi

When `python app.py` starts, it prints a local Wi-Fi link (for example `http://192.168.1.42:5000`).  
Anyone connected to the same Wi-Fi can open that link on their phone or laptop.  
*(If Windows Firewall asks for permission, allow Python on Private networks.)*

## Add Photos, Videos & Song

No need to type file names! Put your files in:

- Base folder: `C:\Users\Sujansinh\OneDrive\Desktop\bhuvani pic and song`
- Photos & videos (`jpg`, `jpeg`, `png`, `webp`, `gif`, `mp4`, `mov`, `webm`): `pic` (or `pic'`) sub-folder
- Background song (`mp3`, `wav`, `m4a`, `mpeg`): `song` sub-folder

## Customize

Open `app.py` and edit the `EDIT HERE` section at the top:
- `MEDIA_ROOT` — base folder path
- `NAME`, `NICKNAME` — birthday star name & nickname
- `BIRTHDAY_MONTH`, `BIRTHDAY_DAY` — countdown target date
- `WISHES` — friend names and messages
- `TAGS` — pills in "Why we love you, Bachi"
