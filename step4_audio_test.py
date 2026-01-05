import sounddevice as sd
import numpy as np

fs = 16000        # Sampling rate
duration = 3      # seconds

print("Recording...")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
sd.wait()
print("Recording finished. Playing back...")

sd.play(audio, fs)
sd.wait()
print("Done.")
