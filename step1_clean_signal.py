import numpy as np
import matplotlib.pyplot as plt

# Sampling parameters
fs = 8000              # Sampling frequency (Hz)
duration = 1.0         # Signal duration in seconds
t = np.arange(0, duration, 1/fs)

# Clean signal (sine wave)
frequency = 1000       # 1 kHz sine wave
clean_signal = np.sin(2 * np.pi * frequency * t)

# Plot the clean signal
plt.figure(figsize=(10, 4))
plt.plot(t, clean_signal)
plt.title("Clean Signal (1 kHz Sine Wave)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.xlim(0, 0.01)      # Zoom to first 10 ms for clarity
plt.grid(True)
plt.show()
