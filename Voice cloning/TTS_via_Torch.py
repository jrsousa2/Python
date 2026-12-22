# THIS CODE LOADS THE MODEL FROM A SPECIFIED FOLDER 
# (AT THE FIRST RUN IT DOWNLOADS THE MODEL)
# READS AN EXCEL SHEET WITH TEXTS TO CONVERT TO AUDIO
# THERE ARE VARIOUS TEXTS TO BE CONVERTED TO AUDIO FILES

from TTS.api import TTS
import os
from os.path import exists
import warnings

from timeit import default_timer
from datetime import datetime

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Excel

path = r"D:\Videos\AI"
input_xls = "AI.xlsx"

# START TRACKING TIME
elapsed_time = 0
start_time = default_timer()

start_time_act = datetime.now()
print("\nStart time:", start_time_act)

print("Working dir:", os.getcwd(),"\n")

warnings.filterwarnings(
    "ignore",
    category=FutureWarning,
    message=".*torch.load.*weights_only=False.*"
)


# BELOW IS NEEDED BC 
def create_audio(full_path, text, lang, gpt_cond_latent, speaker_embedding):
    if not exists(full_path):
        out = tts.synthesizer.tts_model.inference(
                text=text,
                language=lang.lower(),
                gpt_cond_latent=gpt_cond_latent,
                speaker_embedding=speaker_embedding)
        
        tts.synthesizer.save_wav(out["wav"], full_path)

# Verify the TORCH_HOME environment variable
# TTS_HOME = getenv('TTS_HOME')
# print(f"\nTTS_HOME is set to {TTS_HOME}\n")

lang ="EN"

# SELECTION OF THE AUDIO SAMPLE
if lang.lower() == "pt":
    audio_sample_file = fr"{path}\Jose-PT.wav"  
else:
    # audio_sample_file = fr"{path}\Jose-EN3.wav"
    audio_sample_file = fr"{path}\Audio\Art.mp3"

# INFER SPEAKER CHARACTERISTICS ONCE
# TTS r"D:\Videos\Clone\Jose-PT.wav"
if exists(audio_sample_file) and exists(fr"{path}\Wav"):
    # SET SYS VAR FOR THE MODEL CACHING
    os.environ["TTS_HOME"] = r"F:\TTS"

    print("Loading model...")
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda") 

    # CHECKS
    # print(type(tts))
    # print(type(tts.synthesizer))
    # print(type(tts.synthesizer.tts_model))

    # DO THE INFERENCE ONLY ONCE
    gpt_cond_latent, speaker_embedding = (
    tts.synthesizer.tts_model.get_conditioning_latents(
        audio_path=[audio_sample_file]))

    # OPENS EXCEL FILE TO READ FROM (WRITES TO THE SAME FILE)
    Excel_infile = fr"{path}\{input_xls}"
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
        full_path = fr"{path}\Wav\{name_value}.wav"
        if Text_value and not exists(full_path):
            print("Time:", datetime.now())
            print("Working on audio",next_row-1)
            create_audio(full_path, Text_value, "EN", gpt_cond_latent, speaker_embedding)
else:
    print("Audio sample file doesn't exist")

# TIME FINAL
end_time = default_timer()
end_time_act = datetime.now()
print("\nStart time:", start_time_act)
print("\nEnd time:",end_time_act)

elapsed_time = end_time - start_time
print(f"\nElapsed time: {elapsed_time/60:.2f} minutes")
