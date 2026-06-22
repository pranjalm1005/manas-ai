import speech_recognition as sr
import sounddevice as sd
from scipy.io import wavfile
import tempfile
import boto3
import time
import winsound  # Built-in Windows audio

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.polly = boto3.client('polly', region_name='us-east-1')
        
    def speak(self, text):
        """Speak with Joanna's voice - NO FILES SAVED"""
        print(f"\n🤖 Manas: {text}\n")
        try:
            import os
            
            # Get audio from AWS Polly
            response = self.polly.synthesize_speech(
                Text=text,
                OutputFormat='pcm',
                VoiceId='Joanna',
                Engine='neural',
                SampleRate='16000'
            )
            
            audio_stream = response['AudioStream'].read()
            
            # Write to WAV
            from scipy.io import wavfile
            import numpy as np
            
            wav_file = "audio.wav"
            audio_array = np.frombuffer(audio_stream, dtype=np.int16)
            wavfile.write(wav_file, 16000, audio_array)
            
            # Play
            import winsound
            winsound.PlaySound(wav_file, winsound.SND_FILENAME)
            
            # DELETE file immediately after playing
            if os.path.exists(wav_file):
                os.remove(wav_file)
            
        except Exception as e:
            pass

    def listen(self, timeout=5):
        """Listen to user"""
        try:
            fs = 16000
            print("🎤 Listening...")
            audio_data = sd.rec(int(fs * timeout), samplerate=fs, channels=1, dtype='int16')
            sd.wait()
            
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                wavfile.write(tmp.name, fs, audio_data)
                
                with sr.AudioFile(tmp.name) as source:
                    audio = self.recognizer.record(source)
                
                text = self.recognizer.recognize_google(audio)
                print(f"👤 You: {text}\n")
                return text
        
        except sr.UnknownValueError:
            print("❌ Sorry, I didn't catch that\n")
            return None
        except Exception as e:
            print(f"❌ Error: {e}\n")
            return None
    
    def detect_wake_word(self, text):
        """Check if wake word is in text"""
        if text is None:
            return False
        wake_words = ["hi manas", "hey manas", "manas"]
        return any(word in text.lower() for word in wake_words)