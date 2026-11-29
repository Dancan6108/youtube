# YT DOWNLOADER - by Dancan6108
# Cool version - works on all Linux

import subprocess

# Colors - this is what makes it look cool
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

BASE_COMMAND = [
    "yt-dlp",
    "--remote-components", "ejs:github",
    "--extractor-args", "youtube:player_client=android",
]

def banner():
    print(f"{CYAN}{BOLD}")
    print("  __   __ _____   ____   _____  _    _ _      _____          _____  ______ _____  ")
    print("  \\ \\ / /|_   _| |  _ \\ / ____|| |  | | |    |  __ \\   /\\   |  __ \\|  ____|  __ \\ ")
    print("   \\ V /   | |   | |_) | |     | |  | | |    | |  | | /  \\  | |  | | |__  | |__) |")
    print("    > <    | |   |  _ <| |     | |  | | |    | |  | |/ /\\ \\ | |  | |  __| |  _  / ")
    print("   / . \\  _| |_  | |_) | |____ | |__| | |____| |__| / ____ \\| |__| | |____| | \\ \\ ")
    print("  /_/ \\_\\|_____| |____/ \\_____| \\____/|______|_____/_/    \\_\\_____/|______|_|  \\_\\")
    print(f"{RESET}")
    print(f"{GREEN}  Made by Dancan6108  |  github.com/Dancan6108/youtube{RESET}")
   

def download(url, mode):
    if mode == "mp3":
        command = BASE_COMMAND + ["-f", "18", "-x", "--audio-format", "mp3", "--audio-quality", "5", url]
        print(f"{GREEN}Downloading MP3...{RESET}")
    else:
        command = BASE_COMMAND + ["-f", "worst", url]
        print(f"{CYAN}Downloading Video...{RESET}")

    subprocess.run(command)
    print(f"\n{GREEN}{BOLD}Download complete.{RESET}")

def main():
    banner()
    print(f"{BOLD}  [1] Video (mp4)")
    print(f"  [2] Audio (mp3){RESET}")
    print(f"  [3] Exit\n")

    choice = input(f"{YELLOW}Choose 1 / 2 / 3: {RESET}")
    if choice == "3":
        print(f"{RED}Qiuting.....!{RESET}")
        return

    url = input(f"{YELLOW}Enter video URL: {RESET}")

    if choice == "2":
        download(url, "mp3")
    else:
        download(url, "video")

if __name__ == "__main__":
    main()
