# Simple YouTube Downloader - by kiddie
# Works on all Linux

import subprocess

# This is the golden command that beats SABR
BASE_COMMAND = [
    "yt-dlp",
    "--remote-components", "ejs:github",
    "--extractor-args", "youtube:player_client=android",
]

def download(url, mode):
    # mode = "video" or "mp3"
    if mode == "mp3":
        # 18 = small video, then convert to mp3
        command = BASE_COMMAND + ["-f", "18", "-x", "--audio-format", "mp3", "--audio-quality", "5", url]
    else:
        # worst = small video, fast download
        command = BASE_COMMAND + ["-f", "worst", url]

    print(f"\nDownloading {mode}... please wait\n")
    subprocess.run(command)
    print("\nDone! Check your folder.")

def main():
    print("=== YT DOWNLOADER ===")
    print("1 = Video (mp4)")
    print("2 = Audio (mp3)")

    choice = input("Choose 1 or 2: ")
    url = input("Paste video URL: ")

    if choice == "2":
        download(url, "mp3")
    else:
        download(url, "video")

if __name__ == "__main__":
    main()
