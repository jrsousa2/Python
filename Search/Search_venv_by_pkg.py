# THIS ONE WORKS
# It searches every virtual environment under C:\Python 
# and checks its installed package metadata to find say edge_tts.
import os
from pathlib import Path

ROOT = Path(r"C:\Python")
PACKAGE = "edge_tts".replace("-", "_").lower()

for cfg in ROOT.rglob("pyvenv.cfg"):
    venv = cfg.parent

    for site in venv.glob("Lib/site-packages"):
        for p in site.glob("*.dist-info"):
            name = p.name.split("-")[0].replace("-", "_").lower()
            if name == PACKAGE:
                python_exe = venv / "Scripts" / "python.exe"
                print("Venv:", venv)
                print("Python:", python_exe,"\n")
                break