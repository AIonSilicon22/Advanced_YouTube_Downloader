from yt_dlp import YoutubeDL


def download_media(
    url,
    download_type,
    quality,
    download_path,
    progress_hook
):

    # VIDEO DOWNLOAD
    if download_type == "Video":

        height_value = quality.replace("p", "")

        format_selector = (
            f"bestvideo[height<={height_value}]"
            f"+bestaudio/"
            f"best[height<={height_value}]"
        )

        ydl_opts = {

            'format': format_selector,

            'outtmpl':
            f'{download_path}/%(title)s.%(ext)s',

            'merge_output_format': 'mp4',

            'noplaylist': True,

            'progress_hooks': [progress_hook]
        }

    # MP3 DOWNLOAD
    else:

        ydl_opts = {

            'format': 'bestaudio/best',

            'outtmpl':
            f'{download_path}/%(title)s.%(ext)s',

            'noplaylist': True,

            'progress_hooks': [progress_hook],

            'postprocessors': [{

                'key': 'FFmpegExtractAudio',

                'preferredcodec': 'mp3',

                'preferredquality':
                quality.replace("kbps", "")
            }]
        }

    with YoutubeDL(ydl_opts) as ydl:

        ydl.download([url])