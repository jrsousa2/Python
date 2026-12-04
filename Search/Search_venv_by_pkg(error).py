# THIS ONE DOES NOT WORK
import os
import subprocess

ROOT = r"C:\Python"
PACKAGE = "edge-tts"

for root, dirs, files in os.walk(ROOT):
    if "python.exe" in [f.lower() for f in files]:
        python = os.path.join(root, "python.exe")

        # Only consider venvs
        if not os.path.isfile(os.path.join(root, "pyvenv.cfg")):
            continue

        result = subprocess.run(
            [python, "-c",
             "import importlib.metadata as m; "
             f"m.version('{PACKAGE}')"],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print(root)