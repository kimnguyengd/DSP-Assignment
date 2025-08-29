import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt

# Thông số bộ lọc
fs = 1000  # Tần số lấy mẫu
fc = 100   # Tần số cắt
M = 50     # Bậc của bộ lọc

# 1. Đáp ứng tần số lý tưởng (thông thấp)
def ideal_lowpass(fc, fs, n):
  omega_c = 2 * np.pi * fc / fs
  if n == 0:
    return omega_c / np.pi
  else:
    return np.sin(omega_c * n) / (np.pi * n)

h_d = np.array([ideal_lowpass(fc, fs, i) for i in range(-M//2, M//2 + 1)])

# 2. Hàm cửa sổ (Hamming)
w = signal.windows.hamming(M + 1)

# 3. Đáp ứng xung của bộ lọc FIR
h = h_d * w

# 4. Tính đáp ứng tần số
w, H = signal.freqz(h, a=1, worN=8000, fs=fs)

# Vẽ kết quả
plt.figure(figsize=(12, 6))
plt.subplot(2, 1, 1)
plt.plot(h_d, label="Đáp ứng xung lý tưởng")
plt.plot(h, label="Đáp ứng xung (có cửa sổ)")
plt.legend()
plt.title("Đáp ứng xung")

plt.subplot(2, 1, 2)
plt.plot(w, np.abs(H), label="Đáp ứng tần số")
plt.xlabel("Tần số (Hz)")
plt.ylabel("Biên độ")
plt.title("Đáp ứng tần số (có cửa sổ Hamming)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
