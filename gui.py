import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading

from yt_dlp import YoutubeDL

from downloader import download_media

from utils import (
    VIDEO_QUALITIES,
    AUDIO_QUALITIES
)


# ----------------------------
# GLOBAL VARIABLES
# ----------------------------
cancel_download = False
pause_download = False
download_path = ""


# ----------------------------
# COLORS
# ----------------------------
BG_COLOR = "#121212"
CARD_COLOR = "#1E1E1E"

BLUE = "#2196F3"
GREEN = "#4CAF50"
RED = "#F44336"
ORANGE = "#FF9800"
PURPLE = "#9C27B0"
TEAL = "#009688"

TEXT = "white"


# ----------------------------
# UPDATE QUALITY MENU
# ----------------------------
def update_quality_menu(*args):

    quality_menu['menu'].delete(0, 'end')

    if type_var.get() == "Video":

        qualities = VIDEO_QUALITIES

    else:

        qualities = AUDIO_QUALITIES

    for q in qualities:

        quality_menu['menu'].add_command(

            label=q,

            command=tk._setit(
                quality_var,
                q
            )
        )

    quality_var.set(qualities[0])


# ----------------------------
# CHOOSE DOWNLOAD FOLDER
# ----------------------------
def choose_folder():

    global download_path

    folder = filedialog.askdirectory()

    if folder:

        download_path = folder

        folder_label.config(
            text=f"📂 Download Folder:\n{folder}"
        )


# ----------------------------
# FETCH VIDEO INFO
# ----------------------------
def fetch_video_info():

    url = url_entry.get()

    if not url:

        messagebox.showerror(
            "Error",
            "Please enter URL"
        )

        return

    try:

        ydl_opts = {
            'quiet': True,
            'noplaylist': True
        }

        with YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(
                url,
                download=False
            )

            title = info.get('title')

            uploader = info.get('uploader')

            duration = info.get('duration')

            formats = info.get('formats', [])

            result = (
                f"TITLE: {title}\n\n"
                f"CHANNEL: {uploader}\n\n"
                f"DURATION: "
                f"{duration//60} min "
                f"{duration%60} sec\n\n"
            )

            result += (
                "AVAILABLE VIDEO FORMATS:\n\n"
            )

            shown = set()

            for f in formats:

                height = f.get('height')

                ext = f.get('ext')

                filesize = (
                    f.get('filesize')
                    or
                    f.get('filesize_approx')
                )

                if height and ext == 'mp4':

                    quality = f"{height}p"

                    if quality in shown:
                        continue

                    shown.add(quality)

                    if filesize:

                        size_mb = round(
                            filesize /
                            (1024 * 1024),
                            2
                        )

                        size_text = (
                            f"{size_mb} MB"
                        )

                    else:

                        size_text = (
                            "Unknown Size"
                        )

                    result += (
                        f"{quality}"
                        f"  →  "
                        f"{size_text}\n"
                    )

            result += (
                "\n\nMP3 FORMATS:\n\n"
            )

            result += (
                "128kbps → Small Size\n"
            )

            result += (
                "192kbps → Medium Size\n"
            )

            result += (
                "320kbps → High Quality\n"
            )

            info_text.delete(
                "1.0",
                tk.END
            )

            info_text.insert(
                tk.END,
                result
            )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


# ----------------------------
# CANCEL DOWNLOAD
# ----------------------------
def cancel_download_func():

    global cancel_download
    global pause_download

    cancel_download = True
    pause_download = False

    progress_bar['value'] = 0

    status_label.config(
        text="❌ Download Cancelled"
    )


# ----------------------------
# PAUSE DOWNLOAD
# ----------------------------
def pause_download_func():

    global pause_download

    pause_download = True

    status_label.config(
        text="⏸ Download Paused"
    )


# ----------------------------
# RESUME DOWNLOAD
# ----------------------------
def resume_download_func():

    global pause_download

    pause_download = False

    status_label.config(
        text="▶ Resuming Download..."
    )


# ----------------------------
# PROGRESS HOOK
# ----------------------------
def progress_hook(d):

    global cancel_download
    global pause_download

    # CANCEL
    if cancel_download:

        progress_bar['value'] = 0

        raise Exception(
            "Download Cancelled"
        )

    # PAUSE LOOP
    while pause_download:

        root.update()

    # DOWNLOADING
    if d['status'] == 'downloading':

        downloaded = d.get(
            'downloaded_bytes',
            0
        )

        total = (
            d.get('total_bytes')
            or d.get('total_bytes_estimate')
            or 1
        )

        speed = d.get(
            'speed',
            0
        )

        percent = (
            downloaded / total
        ) * 100

        progress_bar['value'] = percent

        downloaded_mb = round(
            downloaded / (1024 * 1024),
            2
        )

        total_mb = round(
            total / (1024 * 1024),
            2
        )

        speed_mb = round(
            speed / (1024 * 1024),
            2
        ) if speed else 0

        status_label.config(

            text=(

                f"⬇ Downloading: "
                f"{percent:.1f}%\n\n"

                f"{downloaded_mb} MB"
                f" / "
                f"{total_mb} MB\n\n"

                f"⚡ Speed: "
                f"{speed_mb} MB/s"
            )
        )

        root.update_idletasks()

    elif d['status'] == 'finished':

        progress_bar['value'] = 100

        status_label.config(
            text="✅ Download Complete"
        )


# ----------------------------
# START THREAD
# ----------------------------
def start_download_thread():

    thread = threading.Thread(
        target=download_video
    )

    thread.start()


# ----------------------------
# DOWNLOAD VIDEO
# ----------------------------
def download_video():

    global cancel_download

    cancel_download = False

    url = url_entry.get()

    quality = quality_var.get()

    download_type = type_var.get()

    if not url:

        messagebox.showerror(
            "Error",
            "Please enter URL"
        )

        return

    if not download_path:

        messagebox.showerror(
            "Error",
            "Choose download folder"
        )

        return

    # VALIDATION
    
    if (
        download_type == "MP3"
        and quality.endswith("p")
    ):

        messagebox.showerror(
            "Invalid Selection",
            "MP3 cannot use video quality"
        )

        return

    if (
        download_type == "Video"
        and "kbps" in quality
    ):

        messagebox.showerror(
            "Invalid Selection",
            "Video cannot use audio bitrate"
        )

        return

    try:

        download_media(

            url,

            download_type,

            quality,

            download_path,

            progress_hook
        )

        messagebox.showinfo(
            "Success",
            "Download Completed"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


# ----------------------------
# RUN APP
# ----------------------------
def run_app():

    global root

    global url_entry

    global type_var

    global quality_var

    global quality_menu

    global folder_label

    global progress_bar

    global status_label

    global info_text

    root = tk.Tk()

    root.title(
        "⚡ Advanced YouTube Downloader"
    )

    # CENTER WINDOW
    window_width = 1500
    window_height = 1000

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x = int(
        (screen_width / 2)
        - (window_width / 2)
    )

    y = int(
        (screen_height / 2)
        - (window_height / 2)
    )

    root.geometry(
        f"{window_width}x{window_height}+{x}+{y}"
    )

    root.configure(bg=BG_COLOR)

    # ----------------------------
    # SCROLLABLE MAIN AREA
    # ----------------------------
    canvas = tk.Canvas(
        root,
        bg=BG_COLOR,
        highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        root,
        orient="vertical",
        command=canvas.yview
    )

    scrollable_frame = tk.Frame(
        canvas,
        bg=BG_COLOR
    )

    scrollable_frame.bind(

        "<Configure>",

        lambda e:
        canvas.configure(
            scrollregion=
            canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=scrollable_frame,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=
        scrollbar.set
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    # ----------------------------
    # TITLE
    # ----------------------------
    title = tk.Label(

        scrollable_frame,

        text="⚡ Advanced YouTube Downloader",

        font=("Arial", 30, "bold"),

        fg=BLUE,

        bg=BG_COLOR
    )

    title.pack(pady=20)

    # ----------------------------
    # URL CARD
    # ----------------------------
    url_frame = tk.Frame(
        scrollable_frame,
        bg=CARD_COLOR,
        bd=2,
        relief="ridge"
    )

    url_frame.pack(
        pady=20,
        padx=100,
        fill="x"
    )

    # URL LABEL
    url_label = tk.Label(

        url_frame,

        text="Paste YouTube URL",

        font=("Arial", 14, "bold"),

        fg=TEXT,

        bg=CARD_COLOR
    )

    url_label.pack(pady=10)

    # URL ENTRY
    url_entry = tk.Entry(

        url_frame,

        width=120,

        font=("Arial", 13)
    )

    url_entry.pack(pady=15)

    # TYPE MENU
    type_var = tk.StringVar()

    type_var.set("Video")

    type_var.trace(
        "w",
        update_quality_menu
    )

    type_menu = tk.OptionMenu(

        url_frame,

        type_var,

        "Video",

        "MP3"
    )

    type_menu.pack(pady=10)

    # QUALITY MENU
    quality_var = tk.StringVar()

    quality_var.set(
        VIDEO_QUALITIES[0]
    )

    quality_menu = tk.OptionMenu(

        url_frame,

        quality_var,

        *VIDEO_QUALITIES
    )

    quality_menu.pack(pady=10)

    # ----------------------------
    # BUTTON FRAME
    # ----------------------------
    button_frame = tk.Frame(
        scrollable_frame,
        bg=BG_COLOR
    )

    button_frame.pack(
        pady=20,
        anchor="center"
    )

    # CHOOSE FOLDER BUTTON
    folder_button = tk.Button(

        button_frame,

        text="📂 Choose Folder",

        command=choose_folder,

        bg=ORANGE,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    folder_button.grid(
        row=0,
        column=0,
        padx=10
    )

    # FETCH BUTTON
    fetch_button = tk.Button(

        button_frame,

        text="🔍 Fetch Info",

        command=fetch_video_info,

        bg=GREEN,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    fetch_button.grid(
        row=0,
        column=1,
        padx=10
    )

    # DOWNLOAD BUTTON
    download_button = tk.Button(

        button_frame,

        text="⬇ Download",

        command=start_download_thread,

        bg=BLUE,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    download_button.grid(
        row=0,
        column=2,
        padx=10
    )

    # PAUSE BUTTON
    pause_button = tk.Button(

        button_frame,

        text="⏸ Pause",

        command=pause_download_func,

        bg=PURPLE,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    pause_button.grid(
        row=0,
        column=3,
        padx=10
    )

    # RESUME BUTTON
    resume_button = tk.Button(

        button_frame,

        text="▶ Resume",

        command=resume_download_func,

        bg=TEAL,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    resume_button.grid(
        row=0,
        column=4,
        padx=10
    )

    # CANCEL BUTTON
    cancel_button = tk.Button(

        button_frame,

        text="❌ Cancel",

        command=cancel_download_func,

        bg=RED,

        fg="white",

        font=("Arial", 12, "bold"),

        padx=20,

        pady=10,

        bd=0
    )

    cancel_button.grid(
        row=0,
        column=5,
        padx=10
    )

    # ----------------------------
    # FOLDER LABEL
    # ----------------------------
    folder_label = tk.Label(

        scrollable_frame,

        text="No folder selected",

        fg=TEXT,

        bg=BG_COLOR,

        font=("Arial", 12)
    )

    folder_label.pack(pady=10)

    # ----------------------------
    # PROGRESS BAR
    # ----------------------------
    progress_bar = ttk.Progressbar(

        scrollable_frame,

        orient='horizontal',

        length=1100,

        mode='determinate'
    )

    progress_bar.pack(pady=20)

    # ----------------------------
    # STATUS LABEL
    # ----------------------------
    status_label = tk.Label(

        scrollable_frame,

        text="Waiting...",

        fg=TEXT,

        bg=BG_COLOR,

        font=("Arial", 14)
    )

    status_label.pack(pady=10)

    # ----------------------------
    # INFO CARD
    # ----------------------------
    info_frame = tk.Frame(
        scrollable_frame,
        bg=CARD_COLOR,
        bd=2,
        relief="ridge"
    )

    info_frame.pack(
        pady=20,
        padx=40,
        fill="both",
        expand=True
    )

    # ----------------------------
    # INFO TEXT FRAME
    # ----------------------------
    info_text_frame = tk.Frame(
        info_frame,
        bg=CARD_COLOR
    )

    info_text_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # SCROLLBAR
    info_scrollbar = tk.Scrollbar(
        info_text_frame
    )

    info_scrollbar.pack(
        side="right",
        fill="y"
    )

    # TEXT AREA
    info_text = tk.Text(

        info_text_frame,

        wrap="word",

        yscrollcommand=
        info_scrollbar.set,

        bg="#2B2B2B",

        fg="white",

        font=("Consolas", 12),

        height=30,

        width=140,

        bd=0
    )

    info_text.pack(
        side="left",
        fill="both",
        expand=True
    )

    info_scrollbar.config(
        command=info_text.yview
    )

    # ----------------------------
    # FOOTER
    # ----------------------------
    footer = tk.Label(

        scrollable_frame,

        text=(
            "⚡ Crafted with Python, yt-dlp "
            "& FFmpeg by Prajay"
        ),

        font=("Arial", 11, "italic"),

        fg="#9E9E9E",

        bg=BG_COLOR
    )

    footer.pack(
        pady=30
    )

    root.mainloop()