# USED IN MY VIDEO OF AI BREAKTHROUGHS
# THIS CREATES A POWERPOINT AUTOMATICALLY 
# WITH SLIDES CONTAING IMAGES AND CAPTIONS
# A VIDEO IS CREATED WITH AUDIO CREATED WITH TTS
# THE AUDIO CLIPS WILL BE ADDED WITH XML/MUTAGEN

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
# from pptx.enum.text import MSO_ANCHOR
#from pptx.util import PP_ALIGN  # Import this for text alignment
from pptx.enum.text import PP_ALIGN
from re import sub

from Insert_audio_clips import get_audio_duration, get_audio_mime, set_audio_autoplay, set_slide_duration

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel 
# from Images import Wid # type: ignore

import pandas as pd

# Disable the SettingWithCopyWarning
pd.options.mode.chained_assignment = None

# Create a new PowerPoint presentation
presentation = Presentation()

# files_path = r"D:\Videos\Atrizes BR"
files_path = r"D:\Videos\AI"
input_xls = "AI.xlsx"

def add_slide(Field, Desc, img_path, audio_path):
    # Set slide dimensions for a 16:9 aspect ratio (13.33 inches by 7.5 inches)
    presentation.slide_width = Inches(10)
    presentation.slide_height = Inches(5.625)

    # Add a blank slide layout to customize
    slide_layout = presentation.slide_layouts[5]  # Using a blank layout
    slide = presentation.slides.add_slide(slide_layout)

    # Add title at the top
    title = slide.shapes.title
    title.text = Field

    # Set position and size of the title box
    title.left = Inches(0.3)  # Horizontal position from the left
    title.top = Inches(0.05)    # Vertical position from the top (era 0.1)
    title.width = Inches(6.33)  # Set width
    title.height = Inches(0.64)  # Set height

    # Rotate the title box
    title.rotation = 0  # No rotation

    title.text_frame.paragraphs[0].font.name = "Bookman Old Style"
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 0, 0)  # Set font color to red
    title.text_frame.paragraphs[0].font.bold = True  # Set font to bold
    title.text_frame.paragraphs[0].font.italic = True  # Set font to bold

    # Left justify the text
    title.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT  # Make text left justified

    # Position and size of the image
    img_left = Inches(0.3)  # Horizontal position from the left
    img_top = Inches(0.7)    # Vertical position from the top
    img_height = Inches(4.8)  # Fixed height

    # Add the picture with automatic width based on aspect ratio
    image = slide.shapes.add_picture(img_path, img_left, img_top, height=img_height)
    
    # Calculate image width 
    # Convert to inches
    img_width_in = image.width.inches

    # Centralize the textbox in the remaining space
    txt_horiz = Inches(img_width_in + 0.3 + 0.15)
    txt_vert = Inches(0.31)
    # txt_wid = Inches(4.5)
    txt_wid = Inches(10 - txt_horiz.inches - 0.2)
    txt_hei = Inches(4.54)

    # Add a textbox with the specified dimensions and position
    textbox = slide.shapes.add_textbox(txt_horiz, txt_vert, txt_wid, txt_hei)

    # TEXT frame
    text_frame = textbox.text_frame
    text_frame.word_wrap = True

    paragraph = text_frame.paragraphs[0]
    paragraph.text = Desc

    run = paragraph.runs[0]
    run.font.size = Pt(12)
    run.font.name = "Castellar" # "Courier New"
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.font.bold = True

    # Get audio duration in seconds
    audio_duration = get_audio_duration(audio_path)

    # Insert audio into the slide
    audio_shape = slide.shapes.add_movie(
        audio_path,
        left=Inches(-1),
        top=Inches(0),
        width=Inches(0.3),
        height=Inches(0.3),
        poster_frame_image=None,
        mime_type=get_audio_mime(audio_path)
    )

    # Set audio to play automatically
    set_audio_autoplay(slide, audio_shape)

    # Set slide duration equal to audio duration
    set_slide_duration(slide, audio_duration + 1.5)

    # Add background wallpaper
    bg = slide.shapes.add_picture(
        fr"{files_path}\WP2.png",
        0, 0,
        width=Inches(10),
        height=Inches(5.625)
    )

    # Move wallpaper behind all other slide elements
    spTree = slide.shapes._spTree
    spTree.remove(bg._element)
    spTree.insert(2, bg._element)
    

# MAIN CODE
def Runs_cmd(PL_name=None,PL_nbr=None):
    # Load the Excel file into a DataFrame
    # df = pd.read_excel(fr"{files_path}\{input_xls}", sheet_name="Main")

    # OPENS EXCEL FILE
    Excel_file = fr"{files_path}\{input_xls}"
    excelf = Excel.open_excel(Excel_file,"Final")
    worksheet = excelf["sheet"]
    headers = excelf["headers"]

    rows = Excel.last_row(worksheet)-1

    # Artist	Title	Type
    Field = Excel.col_number(headers,"Field")
    Desc_col = Excel.col_number(headers,"Desc")
    Img_col = Excel.col_number(headers,"Img")
    
    next_row = 1
    slides = 0
    while next_row+1 <= rows+1: 
          next_row = next_row+1
          Field_value = worksheet.cell(row=next_row, column=Field).value
          Desc_value = worksheet.cell(row=next_row, column=Desc_col).value
          File_value = worksheet.cell(row=next_row, column=Img_col).value
          if Field_value:
            Img_value_full = fr"{files_path}\Images\{File_value}.jpg"
            audio_value_full = fr"{files_path}\Wav\{File_value}.wav"
            print("Creating slide",next_row-1,"of",rows,":", Field_value)
            add_slide(Field_value, Desc_value, Img_value_full, audio_value_full)
            slides = slides + 1
    presentation.save(fr"{files_path}\New.pptx")

# CALLS FUNC
Runs_cmd()
