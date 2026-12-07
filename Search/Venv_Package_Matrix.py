
# CREATES A TWO-WAY TABLE OF PACKAGES INSTALLED
# ACROSS ALL VIRTUAL ENVIRONMENTS IN C:\Python

from pathlib import Path
import subprocess
import json
import re

from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter


# CONFIGURATION
VENV_DIR = Path(r"C:\Python")
Excel_file = Path(r"D:\Python\Excel\Venv_Packages.xlsx")


# NORMALIZES PACKAGE NAMES (PEP 503)
def normalize(pkg):
    return re.sub(r"[-_.]+", "-", pkg).lower()


# FINDS VIRTUAL ENVIRONMENTS
venvs = {}

for cfg in VENV_DIR.glob("*/pyvenv.cfg"):

    venv = cfg.parent
    python = venv / "Scripts" / "python.exe"

    if python.exists():
        venvs[venv.name] = python


if not venvs:
    raise RuntimeError("No virtual environments found!")


print("Virtual environments found:", len(venvs))


# GETS PACKAGES FROM EACH VENV
packages = {}
all_packages = {}

for venv, python in venvs.items():

    print("\nReading:", venv)

    result = subprocess.run(
        [str(python), "-m", "pip", "list", "--format=json"],
        capture_output=True,
        text=True,
        check=True
    )

    data = json.loads(result.stdout)

    installed = {
        normalize(pkg["name"])
        for pkg in data
    }

    packages[venv] = installed

    # PRESERVES ORIGINAL PACKAGE NAME
    for pkg in data:
        key = normalize(pkg["name"])
        all_packages.setdefault(key, pkg["name"])

    print("Packages:", len(installed))


# CREATES EXCEL WORKBOOK
wb = Workbook()
ws = wb.active
ws.title = "Venv Packages"


# HEADERS
headers = ["Package"] + list(venvs.keys())
ws.append(headers)


# PACKAGE MATRIX
for key in sorted(all_packages):

    row = [all_packages[key]]

    for venv in venvs:
        row.append("Y" if key in packages[venv] else "N")

    ws.append(row)


# FORMATS AS EXCEL TABLE
last_col = get_column_letter(ws.max_column)
last_row = ws.max_row

tab = Table(
    displayName="VenvPackageMatrix",
    ref=f"A1:{last_col}{last_row}"
)

style = TableStyleInfo(
    name="TableStyleMedium2",
    showFirstColumn=False,
    showLastColumn=False,
    showRowStripes=True,
    showColumnStripes=False
)

tab.tableStyleInfo = style
ws.add_table(tab)


# FORMATTING
ws.freeze_panes = "B2"
ws.column_dimensions["A"].width = 30

for col in range(2, ws.max_column + 1):
    ws.column_dimensions[get_column_letter(col)].width = 20


# SAVES
wb.save(Excel_file)

print("\nExcel created:", Excel_file)
print("Virtual environments:", len(venvs))
print("Unique packages:", len(all_packages))
