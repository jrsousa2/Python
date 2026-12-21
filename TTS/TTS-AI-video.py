# READS AN EXCEL SHEET WITH TEXTS TO CONVERT TO AUDIO
# THERE ARE 20 TEXTS TO BE CONVERTED TO AUDIO

# BELOW IS NEEDED BC 
import asyncio
import edge_tts

from os.path import exists
 
import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel

files_path = r"D:\Videos\AI"
input_xls = "AI.xlsx"

async def main(path, text, lang):
     if not exists(path):
          # tts = edge_tts.Communicate(text, voice="pt-BR-AntonioNeural", rate="+10%") # , rate="+50%"
          if lang=="BR":
               tts = edge_tts.Communicate(text, voice="pt-BR-AntonioNeural", rate="+10%")
          else:     
               tts = edge_tts.Communicate(text, voice="en-US-AndrewNeural") 
               # tts = edge_tts.Communicate(text, voice="en-US-BrianNeural") # rate="+10%"
          await tts.save(path)

# MAIN CODE
async def Creates_audio():

    lang = "EN"
    # OPENS EXCEL FILE TO READ FROM (WRITES TO THE SAME FILE)
    # C:\Users\JR Sousa\Desktop\Rogue Earth.xlsx
    # Excel_infile = r"D:\Videos\n8n\Rogue Earth.xlsx"
    Excel_infile = fr"{files_path}\{input_xls}"
    # Excel_outfile = r"D:\Videos\Atrizes BR\Atrizes_out.xlsx"
    excelf = Excel.open_excel(Excel_infile,"Final")
    workbook = excelf["file"]
    worksheet = excelf["sheet"]
    headers = excelf["headers"]
    rows = Excel.last_row(worksheet)-1

    # TEXT TO BE TRANSLATED
    Text_col = Excel.col_number(headers,"Audio")
    name_col = Excel.col_number(headers,"Img")

    # LOOP        
    next_row = 1 # rows+1
    while next_row + 1 <= rows + 1:
          next_row = next_row+1
          Text_value = worksheet.cell(row=next_row, column=Text_col).value
          name_value = worksheet.cell(row=next_row, column=name_col).value
          full_path = fr"{files_path}\Audio\{name_value}.mp3"
          if Text_value and not exists(full_path):
             print("Working on audio",next_row-1)
             await main(full_path, Text_value, "EN")
             await asyncio.sleep(20)
             
# CALLS FUNC
asyncio.run(Creates_audio())

# asyncio.run(main())