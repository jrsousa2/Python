# TRANSCRIBES OR TRANSLATES (TO ENGLISH) THE AUDIO FROM A FILE
# TRANSLATES THE AUDIO FROM A GIVEN LANG TO ENGLISH
# CREATES A SUBTITLES FILE IN ENGLISH
# IT DOWNLOADS AND SAVES THE MODEL LOCALLY AT THE FIRST RUN
# LARGE MODEL HAS 3.09GB / SMALL MODEL HAS 
import whisper
import os
import torch
from os.path import exists

from timeit import default_timer
from datetime import datetime

import warnings

import faulthandler
faulthandler.enable()

# HIDE SOME WARNINGS
warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    message=".*TypedStorage is deprecated.*"
)

# Verify the TORCH_HOME environment variable
torch_home = os.getenv('TORCH_HOME')

print(f"\nTORCH_HOME is set to {torch_home}")

 # Check if CUDA is available and set device to GPU if possible
if torch.cuda.is_available():
    device = "cuda" 
    print("\nCUDA is available:",torch.cuda.is_available())  # Returns True if CUDA is available, else False
    print("\nDevice number:",torch.cuda.current_device())  # Prints the current CUDA device ID
    print("\nGPU device name:",torch.cuda.get_device_name(torch.cuda.current_device()))  # Name of the GPU
else:
    device = "cpu"

def load_model_to_dev():
    # Load Whisper model
    # "Large" model is required for transcription/translation
    # Move model to GPU if available
    model = whisper.load_model("medium").to(device)
    return model

# task_pmt = translate / transcribe
def generate_srt(audio_path, task_pmt, audio_lang="en", output_srt="subtitles.srt"):
    # Task depends on input
    if task_pmt == 'translate':
       task_desc = 'Translating' 
       task_desc2 = 'Translated' 
    else:
        task_desc = 'Transcribing'   
        task_desc2 = 'Transcribed' 
    # Transcribe and translate
    print(f"\n{task_desc} media...this may take a while")

    # IF MODEL BELOW ERRORS OUT YOU NEED TO CALL THE LOAD_MODEL_TO_DEV FUNCTION  
    print("\nLoading model...")
    model = whisper.load_model("small", download_root=torch_home).to(device) #, device= device)

    print("\nWhere model is stored:",next(model.parameters()).device,"\n")
    
    # CALL MODEL
    result = model.transcribe(audio_path, 
                              language=audio_lang, 
                              task = task_pmt, 
                              verbose=True)
    
    subs = []
    for i, segment in enumerate(result["segments"]):
        start_time = segment["start"]
        end_time = segment["end"]
        text = segment["text"]
        
        # Convert timestamps to SRT format
        start_srt = f"{int(start_time // 3600):02}:{int((start_time % 3600) // 60):02}:{int(start_time % 60):02},{int((start_time % 1) * 1000):03}"
        end_srt = f"{int(end_time // 3600):02}:{int((end_time % 3600) // 60):02}:{int(end_time % 60):02},{int((end_time % 1) * 1000):03}"
        
        subs.append(f"{i+1}\n{start_srt} --> {end_srt}\n{text}\n\n")

    # Write to SRT file
    with open(output_srt, "w", encoding="utf-8") as f:
         f.writelines(subs)

    print(f"\n{task_desc2} SRT file saved as {output_srt}\n")

# Example usage
# input_file = "D:\\Videos\\Arosio\\Audio.aac"
# output_file = "D:\\Videos\\Arosio\\subtitles.srt"
if __name__=="__main__":

    Base_dir = r"D:\Videos\Xuxa" # D:\Videos\Xuxa\2026-12-13 22-18-45.wav

    input_file = rf"{Base_dir}\2026-12-13 22-18-45.wav"

    #input_file = "D:\\Videos\\n8n\\Sound\\audio1.mp3"
    output_file = rf"{Base_dir}\Subtitles.srt"

    elapsed_time = 0
    start_time = default_timer()

    start_time_act = datetime.now()
    print("\nStart time:", start_time_act)

    # AVOID LOADING THE MODEL WITH AN INVALID INPUT FILE
    if exists(input_file):
        generate_srt(input_file, "translate", audio_lang="PT", output_srt=output_file)
    else:
        print("Audio file not found!")

    end_time = default_timer()
    end_time_act = datetime.now()
    print("\nStart time:", start_time_act)
    print("\nEnd time:",end_time_act)

    elapsed_time = end_time - start_time
    print(f"\nElapsed time: {elapsed_time/60:.2f} minutes\n")
