
import os
import subprocess

root = "D:\\"
extensions = {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".mp3", ".wav", ".m4a", ".flac"}

for folder, _, files in os.walk(root):
    for file in files:
        if os.path.splitext(file)[1].lower() not in extensions:
            continue

        path = os.path.join(folder, file)

        result = subprocess.run(
            ["ffprobe", "-v", "error",
             "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1",
             path],
            capture_output=True, text=True
        )

        try:
            duration = float(result.stdout.strip())
            if 34 <= duration <= 36:
                print(f"{duration:.2f}s  {path}")
        except ValueError:
            pass
