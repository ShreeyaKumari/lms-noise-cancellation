import sounddevice as sd
import numpy as np

# -----------------------------
# Parameters
# -----------------------------
fs = 16000
frame_size = 512
filter_order = 16
mu = 0.01

# -----------------------------
# LMS state (IMPORTANT: global)
# -----------------------------
weights = np.zeros(filter_order)
buffer = np.zeros(filter_order)

# -----------------------------
# Audio callback
# -----------------------------
def audio_callback(indata, outdata, frames, time, status):
    global weights, buffer

    if status:
        print(status)

    x = indata[:, 0]          # input frame
    noise = 0.05 * np.random.randn(len(x))
    x = x + noise
    y = np.zeros(len(x))      # output frame

    for n in range(len(x)):
        # Update input buffer
        buffer[1:] = buffer[:-1]
        buffer[0] = x[n]

        # Filter output
        y[n] = np.dot(weights, buffer)

        # Error signal (using delayed/self reference)
        error = x[n] - y[n]

        # LMS weight update
        weights = weights + 2 * mu * error * buffer

    alpha = 0.7   # noise reduction strength (0–1)
    outdata[:, 0] = x - alpha * y

# -----------------------------
# Start stream
# -----------------------------
print("Running real-time LMS noise cancellation...")
print("Speak or create steady noise (fan / AC)")
print("Press Enter to stop.\n")

with sd.Stream(samplerate=fs,
               blocksize=frame_size,
               channels=1,
               dtype='float32',
               callback=audio_callback):
    input()
