# CHECK RECOVERED MEDIA FILES AFTER DISK FAILURE
# MOVE TO D:\Videos\Corrupto-verificado FIRST
# IF FILE IS LIKELY CORRUPT, FILE IS DELETED

import json
import subprocess
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

FOLDER = Path(r"D:\Videos\Whatsapp")
OUTPUT_DIR = Path(r"D:\Python\Excel")
OUTPUT = OUTPUT_DIR / "video_integrity_report.xlsx"

VIDEO_EXTENSIONS = {
    ".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv",
    ".webm", ".m4v", ".3gp", ".3g2", ".mpg", ".mpeg",
    ".ts", ".mts", ".m2ts", ".vob", ".ogv", ".asf", ".divx"
}


def run_command(cmd):
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        errors="replace"
    )


def probe_file(path):
    result = run_command([
        "ffprobe", "-v", "error",
        "-show_streams",
        "-of", "json",
        str(path)
    ])

    if result.returncode != 0:
        return None, result.stderr.strip()

    try:
        return json.loads(result.stdout).get("streams", []), ""
    except json.JSONDecodeError:
        return None, "Could not parse FFprobe output"


def test_stream(path, stream_type):
    result = run_command([
        "ffmpeg", "-v", "error",
        "-max_error_rate", "0",
        "-i", str(path),
        "-map", f"0:{stream_type}",
        "-f", "null",
        "-"
    ])

    errors = result.stderr.strip()
    return result.returncode == 0 and not errors, errors


def check_video(path):
    streams, probe_error = probe_file(path)

    if streams is None:
        return {
            "Status": "UNREADABLE",
            "Video": "UNKNOWN",
            "Audio": "UNKNOWN",
            "Errors": probe_error
        }

    has_video = any(s["codec_type"] == "video" for s in streams)
    has_audio = any(s["codec_type"] == "audio" for s in streams)

    if not has_video and not has_audio:
        return {
            "Status": "NO_MEDIA_STREAMS",
            "Video": "MISSING",
            "Audio": "MISSING",
            "Errors": ""
        }

    if not has_video:
        return {
            "Status": "AUDIO_ONLY",
            "Video": "MISSING",
            "Audio": "PRESENT",
            "Errors": ""
        }

    video_ok, video_errors = test_stream(path, "v")

    audio_ok, audio_errors = (
        test_stream(path, "a") if has_audio else (None, "")
    )

    video_status = "OK" if video_ok else "DAMAGED"
    audio_status = (
        ("OK" if audio_ok else "DAMAGED")
        if has_audio else "MISSING"
    )

    if not video_ok and has_audio and not audio_ok:
        status = "VIDEO_AND_AUDIO_DAMAGED"
    elif not video_ok:
        status = "VIDEO_DAMAGED"
    elif has_audio and not audio_ok:
        status = "AUDIO_DAMAGED"
    elif not has_audio:
        status = "VIDEO_OK_AUDIO_MISSING"
    else:
        status = "OK"

    errors = " | ".join(
        x for x in [video_errors, audio_errors] if x
    )

    return {
        "Status": status,
        "Video": video_status,
        "Audio": audio_status,
        "Errors": errors[:2000]
    }


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(
        p for p in FOLDER.rglob("*")
        if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS
    )

    print(f"Found {len(files)} video files.\n")

    wb = Workbook()
    ws = wb.active
    ws.title = "Video Integrity"

    headers = [
        "Filename", "Full Path", "Size (MB)",
        "Status", "Video", "Audio", "Errors"
    ]
    ws.append(headers)

    for i, path in enumerate(files, 1):
        print(f"[{i}/{len(files)}] {path.name}")

        result = check_video(path)

        ws.append([
            path.name,
            str(path),
            round(path.stat().st_size / 1024**2, 2),
            result["Status"],
            result["Video"],
            result["Audio"],
            result["Errors"]
        ])

        print(f"    {result['Status']}")

    # Format header
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")
        cell.alignment = Alignment(horizontal="center")

    # Column widths
    widths = [35, 65, 14, 30, 15, 15, 80]

    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    wb.save(OUTPUT)

    print(f"\nFinished. Excel report saved to:\n{OUTPUT}")


if __name__ == "__main__":
    main()
