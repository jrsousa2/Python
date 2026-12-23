# FINDS THE ACTOR IMAGE IN THE FOLDER
from glob import glob
from os.path import join
import unicodedata

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel 

# path = r"D:\Videos\Atrizes BR"
path = r"D:\Videos\Atrizes"
input_xls = "Atrizes2.xlsx"

def normalize(text):
    return "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    ).lower()

# SEARCHES FOR FILES, IGNORING ACCENTS
def search_file(folder, name):
    files = glob(join(folder, "*.png"))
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
    Atriz_col = Excel.col_number(headers,"Atriz")
    selec_col = Excel.col_number(headers,"Select")
    Img_col = Excel.col_number(headers,"Image")
    New_col = Excel.col_number(headers,"Found")
    
    next_row = 1
    cnt = 0
    while next_row+1 <= rows+1: # and slides<=14
          next_row = next_row+1
          print(f"Checking row {next_row}")
          atriz = worksheet.cell(row=next_row, column=Atriz_col).value
          # print("Searching",next_row-1,"of",rows,":", atriz)
          files_found, count = search_file(fr"{path}\Output", atriz)
          if count>1:
             print(f"Found {count} files: {atriz}")
          if count>0:
            cnt = cnt+1
            Excel.write_to_excel(worksheet,next_row,headers,"Found",files_found[0])
    print(f"Found {cnt} files")        
    # SAVE EXCEL FILE
    Excel.save_excel(excelf["file"], Excel_file)

# CALLS FUNC
Runs_cmd()
