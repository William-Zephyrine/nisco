import sys
import os
import subprocess
from pytube import YouTube
from pytube.cli import on_progress

def download_video_with_progress(url):
    yt = YouTube(url, on_progress_callback=on_progress)
    print(f"Judul video: {yt.title}\n")

    # Filter stream video dengan audio (progressive) dan mp4
    streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()

    print("Daftar resolusi yang tersedia:")
    for i, stream in enumerate(streams):
        print(f"{i+1}. {stream.resolution}")

    choice = int(input("Pilih nomor resolusi yang ingin diunduh: "))
    if 1 <= choice <= len(streams):
        stream = streams[choice - 1]
        print(f"\nMulai mengunduh video dengan resolusi {stream.resolution} ...")
        
        # Unduh video dengan progress bar otomatis dari pytube.cli.on_progress
        output_path = stream.download()
        print("\nDownload selesai!")

        # Buka file video yang sudah diunduh dengan pemutar default OS
        print("Membuka video...")
        open_file_with_default_app(output_path)
    else:
        print("Pilihan tidak valid.")

def open_file_with_default_app(file_path):
    if sys.platform == "win32":
        os.startfile(file_path)  # Windows
    elif sys.platform == "darwin":
        subprocess.call(["open", file_path])  # macOS
    else:
        subprocess.call(["xdg-open", file_path])  # Linux

if __name__ == "__main__":
    video_url = input("Masukkan URL video YouTube: ")
    download_video_with_progress(video_url)
