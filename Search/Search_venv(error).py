# THIS ONE DOES NOT WORK
import os

ROOT = r"C:\Python"
MODULE = "edge_tts"

for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in {
        "site-packages", "__pycache__"
    }]

    if os.path.basename(root).lower() == "site-packages":
        if os.path.isdir(os.path.join(root, MODULE)) or any(
            f.lower().startswith(MODULE.lower() + ".")
            for f in files
        ):
            # site-packages -> Lib -> venv root
            venv = os.path.dirname(os.path.dirname(os.path.dirname(root)))
            print(venv)