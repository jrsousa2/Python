
from pathlib import Path
import re
import json
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

ROOT = Path(r"D:\Python")
OUTPUT = ROOT / "Excel" / "Project_Venv_Summary.xlsx"

PATTERN = re.compile(
    r'"python\.defaultInterpreterPath"\s*:\s*"([^"]+)"'
)

results = []

# Scan project folders directly under D:\Python
for project in sorted(ROOT.iterdir()):

    if not project.is_dir() or project.name == "Excel":
        continue

    # Look only one subfolder below each project
    for subfolder in sorted(project.iterdir()):

        if not subfolder.is_dir():
            continue

        settings = subfolder / "settings.json"

        if not settings.is_file():
            continue

        try:
            content = settings.read_text(encoding="utf-8")
            match = PATTERN.search(content)

            if match:
                interpreter = json.loads('"' + match.group(1) + '"')
                results.append([project.name, interpreter])
                break

        except (OSError, ValueError):
            continue

# Create Excel output
wb = Workbook()
ws = wb.active
ws.title = "Project Venvs"

ws.append(["Project", "Python Interpreter"])

for row in results:
    ws.append(row)

if results:
    tab = Table(
        displayName="ProjectVenvs",
        ref=f"A1:B{ws.max_row}"
    )
    tab.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showRowStripes=True
    )
    ws.add_table(tab)

ws.freeze_panes = "A2"
ws.column_dimensions["A"].width = 35
ws.column_dimensions["B"].width = 65

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUTPUT)

print(f"Projects found: {len(results)}")
print(f"Excel saved to: {OUTPUT}")
