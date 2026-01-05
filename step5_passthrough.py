import sounddevice as sd
import numpy as np

fs = 16000
frame_size = 256

def audio_callback(indata, outdata, frames, time, status):
    if status:
        print(status)
    outdata[:] = indata   # direct pass-through

print("Starting real-time pass-through. Speak into mic...")
with sd.Stream(samplerate=fs,
               blocksize=frame_size,
               channels=1,
               dtype='float32',
               callback=audio_callback):
    input("Press Enter to stop...\n")
