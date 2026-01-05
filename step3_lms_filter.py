import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Signal generation
# -----------------------------
fs = 8000
duration = 1.0
t = np.arange(0, duration, 1/fs)

frequency = 1000
clean_signal = np.sin(2 * np.pi * frequency * t)

noise = 0.5 * np.random.randn(len(t))
noisy_signal = clean_signal + noise

# -----------------------------
# LMS parameters
# -----------------------------
filter_order = 32       # Number of filter taps
mu = 0.0005             # Step size (small for stability)

# Initialize filter weights
weights = np.zeros(filter_order)

# Output and error signals
output = np.zeros(len(noisy_signal))
error = np.zeros(len(noisy_signal))

# -----------------------------
# LMS adaptive filtering loop
# -----------------------------
for n in range(filter_order, len(noisy_signal)):
    # Input vector (most recent samples)
    x = noisy_signal[n-filter_order:n][::-1]

    # Filter output
    y = np.dot(weights, x)
    output[n] = y

    # Error between desired and output
    error[n] = clean_signal[n] - y

    # Update weights
    weights = weights + 2 * mu * error[n] * x

# -----------------------------
# Performance evaluation
# -----------------------------
mse_before = np.mean((clean_signal - noisy_signal) ** 2)
mse_after = np.mean((clean_signal - output) ** 2)

print("MSE before LMS:", mse_before)
print("MSE after LMS :", mse_after)


# -----------------------------
# Plot results
# -----------------------------
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, noisy_signal)
plt.title("Noisy Input Signal")
plt.xlim(0.5, 0.51)

plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, output)
plt.title("LMS Filter Output (Estimated Clean Signal)")
plt.xlim(0.5, 0.51)

plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, error)
plt.title("Error Signal (Estimated Noise)")
plt.xlim(0.5, 0.51)

plt.grid(True)

plt.tight_layout()
plt.show()
