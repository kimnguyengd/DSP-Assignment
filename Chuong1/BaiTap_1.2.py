import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq

# --- Thông số tín hiệu ---
f1 = 20  # Tần số thành phần 1 (Hz)
f2 = 80  # Tần số thành phần 2 (Hz)
duration = 1 # Thời gian tín hiệu (giây)

Fs_correct = 200 # Tần số lấy mẫu đúng ( > 2*80 )
Fs_incorrect = 100 # Tần số lấy mẫu sai ( < 2*80 )

# --- Hàm tính và vẽ phổ ---
def plot_spectrum(ax, Fs, title):
    T = 1 / Fs
    N = int(duration / T)
    t = np.arange(N) * T
    
    # Tạo và lấy mẫu tín hiệu
    x = np.sin(2 * np.pi * f1 * t) + 0.5 * np.sin(2 * np.pi * f2 * t)
    
    # Tính FFT
    yf = fft(x)
    xf = fftfreq(N, T)[:N//2] # Chỉ lấy phần tần số dương
    
    # Vẽ phổ biên độ
    ax.plot(xf, 2.0/N * np.abs(yf[0:N//2]))
    ax.set_title(title)
    ax.set_xlabel('Tần số (Hz)')
    ax.set_ylabel('Biên độ')
    ax.grid(True)
    ax.set_xlim(0, Fs/2) # Hiển thị phổ đến tần số Nyquist của mỗi trường hợp

# --- Vẽ đồ thị ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

# Trường hợp 1: Lấy mẫu đúng
plot_spectrum(ax1, Fs_correct, f'Phổ khi Fs = {Fs_correct} Hz (Đúng định lý Nyquist)')
ax1.axvline(x=f1, color='g', linestyle='--', label=f'f1 = {f1} Hz')
ax1.axvline(x=f2, color='g', linestyle='--', label=f'f2 = {f2} Hz')
ax1.legend()


# Trường hợp 2: Lấy mẫu sai (gây chồng phổ)
plot_spectrum(ax2, Fs_incorrect, f'Phổ khi Fs = {Fs_incorrect} Hz (Vi phạm Nyquist - Chồng phổ)')
ax2.axvline(x=f1, color='g', linestyle='--', label=f'f1 = {f1} Hz')
# Tần số 80Hz bị chồng phổ xuống tần số mới: |80 - 100| = 20 Hz
f_alias = abs(f2 - Fs_incorrect)
ax2.axvline(x=f_alias, color='r', linestyle='--', label=f'Tần số ảo của f2 = {f_alias} Hz')
ax2.legend()


plt.tight_layout()
plt.show()
