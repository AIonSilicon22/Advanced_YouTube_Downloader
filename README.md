# Advanced YouTube Downloader

⚡ A modern desktop-based YouTube Downloader built using Python, Tkinter, yt-dlp, and FFmpeg.

This application allows users to download YouTube videos and audio in multiple qualities with a clean GUI, real-time progress tracking, pause/resume support, and download management features.

---

# Quick Download

---

For users who only want to use the application without technical setup:

Windows Users:
Download the executable application from Releases:

[https://github.com/YOUR_USERNAME/advanced-youtube-downloader/releases](https://github.com/AIonSilicon22/Advanced_YouTube_Downloader/archive/refs/tags/v1.zip)

After downloading:

1. Open the downloaded .exe file
2. Launch the application
3. Start downloading videos or MP3 files

No Python installation required.

---

# Why This Application?

---

Most lightweight YouTube downloaders available online either:

* contain ads
* have poor user experience
* lack download controls
* do not support multiple formats properly
* or require browser-based dependencies

This project was built to create a:

*Clean

*Fast

*Lightweight

*User-friendly 

*Fully local desktop downloader

with modern software engineering concepts such as:

* modular architecture
* threaded downloads
* progress tracking
* state management
* dynamic GUI systems

---

# Features

---

VIDEO DOWNLOADING

* Download YouTube videos in multiple resolutions
* Supports:

  * 144p
  * 240p
  * 360p
  * 480p
  * 720p
  * 1080p

MP3 AUDIO DOWNLOADING

* Extract audio directly from YouTube videos
* Supports:

  * 128kbps
  * 192kbps
  * 320kbps

DOWNLOAD MANAGEMENT

* Pause downloads
* Resume downloads
* Cancel downloads
* Continue partially downloaded files

REAL-TIME PROGRESS TRACKING

* Download percentage
* Download speed
* Downloaded MB / Total MB
* Progress bar updates

SMART GUI FEATURES

* Modern dark-themed interface
* Scrollable metadata section
* Dynamic quality selection
* Folder selection support
* Responsive layout

---

# Technologies Used

---

* Python
* Tkinter
* yt-dlp
* FFmpeg
* Threading
* Git & GitHub

---

# Project Structure

---

youtube-downloader/
│
├── main.py
├── gui.py
├── downloader.py
├── utils.py
├── requirements.txt
│
├── downloads/
│
└── temp/

---

# Installation For Developers

---

1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/advanced-youtube-downloader.git
```

2. Enter Project Folder

```bash
cd advanced-youtube-downloader
```

3. Install Dependencies

```bash
pip install -r requirements.txt
```

4. Install FFmpeg

Ubuntu/Linux:

```bash
sudo apt install ffmpeg
```

Windows:
Download FFmpeg and add it to system PATH.

---

# Running The Application

---

```bash
python main.py
```

---

# Build Executable Application

---

```bash
pyinstaller --onefile --windowed main.py
```

The executable will be generated inside:

```text
dist/
```

---

# Git Commands

---

Initialize Git:

```bash
git init
```

Add Files:

```bash
git add .
```

Commit Changes:

```bash
git commit -m "Initial commit"
```

Connect GitHub Repository:

```bash
git remote add origin YOUR_REPOSITORY_LINK
```

Push Code:

```bash
git push -u origin main
```

---

# Future Improvements

---

* Playlist downloading
* Thumbnail preview
* Download history
* Theme customization
* Multi-download queue
* Drag-and-drop URL support
* Automatic update checker

---

# Learning Outcomes

---

This project helped in understanding:

* GUI application development
* Event-driven programming
* Multi-threading
* Download management systems
* Media processing pipelines
* Software modularization
* Git & GitHub workflows
* Application packaging and deployment

---

# About Me

---

I am an undergraduate student at:

Veermata Jijabai Technological Institute (VJTI), Mumbai

currently pursuing:

B.Tech in Electronics Engineering

I am passionate about:

* software engineering
* robotics
* embedded systems
* AI systems
* hardware-software integration

This project was built as part of my learning journey in real-world software development and desktop application engineering.

⚡ Crafted with Python, yt-dlp & FFmpeg by Prajay

