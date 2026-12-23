# FINDS THE ACTOR IMAGE IN THE FOLDER
from glob import glob
from os.path import join

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel 

# path = r"D:\Videos\Atrizes BR"
path = r"D:\Videos\Atrizes"
input_xls = "Atrizes2.xlsx"

# SEARCHES FOR A FILE
def search_file(folder, name):
    pattern = fr"**{name}**.png"
    files = glob(join(folder, pattern), recursive=False)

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
    while next_row+1 <= rows+1: # and slides<=14
          next_row = next_row+1
          atriz = worksheet.cell(row=next_row, column=Atriz_col).value
          print("Searching",next_row-1,"of",rows,":", atriz)
          files_found, count = search_file(fr"{path}\Output", atriz)
          if count>0:
            print("Found {count} files")
            Excel.write_to_excel(worksheet,next_row,headers,"Found",files_found[0])
    # SAVE EXCEL FILE
    Excel.save_excel(excelf["file"], Excel_file)

# CALLS FUNC
Runs_cmd()
