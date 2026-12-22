# THIS CODE LOADS THE MODEL FROM A SPECIFIED FOLDER 
# AT THE FIRST RUN IT DOWNLOADS THE MODEL

from TTS.api import TTS
import os
from os.path import exists
import warnings

from timeit import default_timer
from datetime import datetime
#from sys import exit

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

# Verify the TORCH_HOME environment variable
# TTS_HOME = getenv('TTS_HOME')
# print(f"\nTTS_HOME is set to {TTS_HOME}\n")

# SET SYS VAR FOR THE MODEL CACHING
os.environ["TTS_HOME"] = r"F:\TTS"

print("Loading model...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")

# Move to GPU
#tts.to("cuda")

lang ="EN"

if lang.lower() == "en":
    Sample=(
        "Would it be possible for earth to become rogue and people survive with more advanced technology (tech of say 100 years ahead)?"
        "Yes, let's unpack it step by step." 
        "But what does it mean for Earth to become a rogue planet?" 
    )
else:
    Sample=(
        "Seria possível a Terra se tornar um planeta errante e as pessoas sobreviverem com tecnologia mais avançada (tecnologia de, digamos, 100 anos à frente)?"
        "Sim, vamos analisar passo a passo."
        "Mas o que significa a Terra se tornar um planeta errante? "
)

path = r"D:\Videos\Clone"
# SELECTION OF THE AUDIO SAMPLE
if lang.lower() == "pt":
    audio_sample_file = fr"{path}\Jose-PT.wav"  
else:
    audio_sample_file = fr"{path}\Jose-EN3.wav"

# TTS r"D:\Videos\Clone\Jose-PT.wav"
if exists(audio_sample_file):
    tts.tts_to_file(
        text = Sample,
        speaker_wav = audio_sample_file,
        language = lang.lower(),
        file_path = fr"{path}\output5-{lang}.wav"
    )
else:
    print("File doesn't exist")    

# TIME FINAL
end_time = default_timer()
end_time_act = datetime.now()
print("\nStart time:", start_time_act)
print("\nEnd time:",end_time_act)

elapsed_time = end_time - start_time
print(f"\nElapsed time: {elapsed_time/60:.2f}\n")

