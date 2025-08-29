import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
from scipy.signal import butter, lfilter

# --- Thông số tín hiệu và lọc ---
f1 = 20
f2 = 80
duration = 1
Fs_sample = 100  # Tần số lấy mẫu sẽ dùng
Fs_continuous = 1000 # Tần số mô phỏng tín hiệu liên tục

# Tần số cắt của bộ lọc (phải < Fs_sample/2)
cutoff_freq = 45.0
filter_order = 6

# --- 1. Tạo tín hiệu liên tục (mô phỏng) ---
t_continuous = np.linspace(0, duration, int(Fs_continuous * duration), endpoint=False)
x_continuous = np.sin(2 * np.pi * f1 * t_continuous) + 0.5 * np.sin(2 * np.pi * f2 * t_continuous)

# --- 2. Thiết kế và áp dụng bộ lọc chống chồng phổ ---
# Chuẩn hóa tần số cắt
nyquist_freq_cont = 0.5 * Fs_continuous
normal_cutoff = cutoff_freq / nyquist_freq_cont

# Thiết kế bộ lọc Butterworth
b, a = butter(filter_order, normal_cutoff, btype='low', analog=False)

# Áp dụng bộ lọc
x_filtered = lfilter(b, a, x_continuous)

# --- 3. Lấy mẫu tín hiệu đã lọc ---
# Tạo mảng thời gian lấy mẫu
t_sampled = np.arange(0, duration, 1.0/Fs_sample)
# Nội suy tín hiệu đã lọc vào các thời điểm lấy mẫu
x_sampled_filtered = np.interp(t_sampled, t_continuous, x_filtered)

# --- 4. Tính và vẽ phổ ---
N = len(x_sampled_filtered)
T = 1.0 / Fs_sample
yf = fft(x_sampled_filtered)
xf = fftfreq(N, T)[:N//2]

plt.figure(figsize=(10, 6))
plt.plot(xf, 2.0/N * np.abs(yf[0:N//2]))
plt.title(f'Phổ sau khi dùng bộ lọc chống chồng phổ (Fs = {Fs_sample} Hz)')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Biên độ')
plt.axvline(x=f1, color='g', linestyle='--', label=f'f1 = {f1} Hz (giữ lại)')
plt.axvline(x=f2, color='r', linestyle=':', label=f'f2 = {f2} Hz (đã bị loại bỏ)')
plt.grid(True)
plt.legend()
plt.xlim(0, Fs_sample/2)
plt.show()
