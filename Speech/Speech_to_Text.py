import speech_recognition as sr

# GOOGLE TEXT TO SPEECH MODULE (not being used)
# from pydub import AudioSegment
# from gtts import gTTS
# import librosa
# import soundfile as sf

# Function to transcribe audio and get word timings
def transcribe_audio(audio_path, lang):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio = recognizer.record(source)
    
    # Use Google's speech recognition (this requires an internet connection)
    try:
        result = recognizer.recognize_google(audio,language=lang,show_all=True)
        print(f"\nTranscription OK? {result['final']}")
        # print(result)
        # print(result['alternative'][0]['transcript'])
    except sr.UnknownValueError:
        print("Google could not understand the audio.")
    except sr.RequestError as e:
        print(f"Google API error: {e}")
    
    return result['alternative'][0]['transcript']

# Example usage
# audio_path = "D:\\Videos\Lula\\Debate_crop.wav"
audio_path = r"D:\Videos\Xuxa\2026-12-13 22-18-45.wav"

transcript = transcribe_audio(audio_path, "pt-BR")

# Print transcription
print(transcript)

# Print transcribed words and timings
# for word, start, end in words:
#     print(f"{word}: {start}-{end}")
