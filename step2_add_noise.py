import numpy as np
import matplotlib.pyplot as plt

# Sampling parameters
fs = 8000
duration = 1.0
t = np.arange(0, duration, 1/fs)

# Clean signal
frequency = 1000
clean_signal = np.sin(2 * np.pi * frequency * t)

# Generate white noise
noise_amplitude = 0.5
noise = noise_amplitude * np.random.randn(len(t))

# Noisy signal
noisy_signal = clean_signal + noise

# Plot clean vs noisy
plt.figure(figsize=(10, 6))

plt.subplot(2, 1, 1)
plt.plot(t, clean_signal)
plt.title("Clean Signal")
plt.xlim(0, 0.01)
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(t, noisy_signal)
plt.title("Noisy Signal (Clean + White Noise)")
plt.xlim(0, 0.01)
plt.grid(True)

plt.tight_layout()
plt.show()
