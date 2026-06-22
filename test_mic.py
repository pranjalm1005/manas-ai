import speech_recognition as sr
import sounddevice as sd
import numpy as np
from scipy.io import wavfile
import tempfile

recognizer = sr.Recognizer()

print("🎤 Listening for 5 seconds...")

# Record audio using sounddevice
try:
    fs = 16000  # Sample rate
    duration = 5
    print("Say something...")
    audio_data = sd.rec(int(fs * duration), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    
    # Save to temp file
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wavfile.write(tmp.name, fs, audio_data)
        
        # Recognize
        with sr.AudioFile(tmp.name) as source:
            audio = recognizer.record(source)
        
        text = recognizer.recognize_google(audio)
        print(f"✅ You said: {text}")
except Exception as e:
    print(f"❌ Error: {e}")