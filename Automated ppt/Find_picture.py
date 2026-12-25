# SCANS AN EXCEL FILE WITH NAMES OF ACTORS
# FINDS THE PICTURE OF THE ACTOR IN THE FOLDER
from glob import glob
from os.path import join
import unicodedata

import os
from shutil import copy2

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel 

# path = r"D:\Videos\Atrizes BR"
path = r"D:\Videos\Atrizes 2"
input_xls = "Atrizes3.xlsx"

def normalize(text):
    return "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    ).lower()

# SEARCHES FOR FILES, IGNORING ACCENTS
def search_file(folder, name):
    files = glob(join(folder, "*.png")) + glob(join(folder, "*.jpg"))
    name = normalize(name)

    files = [f for f in files if name in normalize(f)]

    return files, len(files)

# MAIN CODE
def Runs_cmd():
    # OPENS EXCEL FILE
    Excel_file = fr"{path}\{input_xls}"
    excelf = Excel.open_excel(Excel_file,"Atrizes")
    worksheet = excelf["sheet"]
    headers = excelf["headers"]

    rows = Excel.last_row(worksheet)-1

    # Artist	Title	Type
    actor_col = Excel.col_number(headers,"Atriz")
    sel_bef_col = Excel.col_number(headers,"Old")
    # img_col = Excel.col_number(headers,"Found")
    
    next_row = 1
    cnt = 0
    while next_row+1 <= rows+1: # and slides<=14
          next_row = next_row+1
          print(f"Checking row {next_row}")
          actor = worksheet.cell(row=next_row, column=actor_col).value
          sel_bef_val = worksheet.cell(row=next_row, column=sel_bef_col).value
          # print("Searching",next_row-1,"of",rows,":", actor)
          # fr"{path}\Output"
          files_found, count = search_file(r"D:\Videos\Atrizes BR\Pics", actor)
          # COPY FILE TO NEW FOLDER
          if not sel_bef_val and count>0:
             cnt = cnt+1
             img_path = files_found[0]
             dest_file = fr"D:\Videos\Atrizes 2\Input\{os.path.basename(img_path)}"
             Excel.write_to_excel(worksheet,next_row,headers,"Found",files_found[0])
             if not os.path.exists(dest_file):
                copy2(img_path, dest_file)
             if count>1:
                print(f"Found {count} files: {actor}")
             
    print(f"Found {cnt} files")        
    # SAVE EXCEL FILE
    Excel.save_excel(excelf["file"], Excel_file)

# CALLS FUNC
Runs_cmd()
