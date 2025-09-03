# from pytube import YouTube

# url = "https://www.youtube.com/watch?v=hvcsy2yTqEA"
# yt = YouTube(url)
# print(yt.title)


# import yt_dlp

# url = input("Masukkan URL video YouTube: ")

# ydl_opts = {
#     'format': 'best[ext=mp4]',
#     'progress_hooks': [
#         lambda d: print(f"{d['_percent_str']} downloaded") if d['status'] == 'downloading' else print('Download selesai!') if d['status'] == 'finished' else None
#     ],
#     'outtmpl': '%(title)s.%(ext)s',
# }

# with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#     ydl.download([url])

import yt_dlp
import sys
import subprocess
import os

def open_file_with_default_app(file_path):
    if sys.platform == "win32":
        os.startfile(file_path)  # Windows
    elif sys.platform == "darwin":
        subprocess.call(["open", file_path])  # macOS
    else:
        subprocess.call(["xdg-open", file_path])  # Linux

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', '').strip()
        eta = d.get('eta', 0)
        print(f"\rDownloading... {percent} at {speed}, ETA: {eta}s", end='')
    elif d['status'] == 'finished':
        print("\nDownload selesai!")

def main():
    url = input("Masukkan URL video YouTube: ")

    ydl_opts = {
        'quiet': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        formats = info.get('formats', [])

        # Filter format video dengan resolusi dan ekstensi mp4/webm
        video_formats = [f for f in formats if f.get('resolution') and f.get('ext') in ['mp4','webm']]

        if not video_formats:
            print("Tidak ada format video dengan resolusi yang ditemukan.")
            return

        print(f"\nJudul video: {info.get('title')}\n")
        print("Resolusi video yang tersedia:")
        unique_resolutions = sorted({f['resolution'] for f in video_formats}, key=lambda x: int(x.replace('p','')))
        print(", ".join(unique_resolutions))

        chosen_res = input("Masukkan resolusi yang diinginkan (contoh: 480p): ").strip()

        if chosen_res not in unique_resolutions:
            print("Resolusi tidak tersedia.")
            return

        # Cari format dengan resolusi sesuai input dan filesize terbesar
        candidates = [f for f in video_formats if f['resolution'] == chosen_res]
        if not candidates:
            print("Format dengan resolusi tersebut tidak ditemukan.")
            return

        best_format = max(candidates, key=lambda x: x.get('filesize') or 0)
        format_id = best_format['format_id']

    ydl_opts = {
        'format': format_id,
        'progress_hooks': [progress_hook],
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    filename = f"{info.get('title')}.{best_format['ext']}"
    print(f"Membuka file: {filename}")
    open_file_with_default_app(filename)

if __name__ == "__main__":
    main()


