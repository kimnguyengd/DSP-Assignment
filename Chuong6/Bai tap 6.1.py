import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import windows, freqz

# Thông số kỹ thuật
fs = 8000  # Tần số lấy mẫu (Hz)
fc = 1000  # Tần số cắt (Hz)
N = 51  # Độ dài bộ lọc (số lẻ)

# Hàm thiết kế bộ lọc thông cao lý tưởng (trong miền tần số)
def ideal_highpass(N, fc, fs):
    w = np.linspace(-np.pi, np.pi, N, endpoint=False)  # Tần số góc chuẩn hóa
    hd = np.zeros(N)
    wc = 2 * np.pi * fc / fs  # Tần số cắt góc chuẩn hóa
    hd[np.abs(w) > wc] = 1
    return hd

# Hàm thiết kế bộ lọc FIR bằng phương pháp Fourier và cửa sổ
def fir_window_design(N, fc, fs, window_type='rectangular'):
    hd = ideal_highpass(N, fc, fs)
    # Inverse DFT to get impulse response
    h = np.fft.ifft(hd)
    h = np.fft.fftshift(h).real

    # Apply window
    if window_type == 'hamming':
        window = windows.hamming(N)
    elif window_type == 'blackman':
        window = windows.blackman(N)
    else:  # rectangular
        window = windows.boxcar(N)  # Rectangular window (boxcar)
    h = h * window
    return h, window

# Thiết kế bộ lọc với các loại cửa sổ khác nhau
h_rect, rect_window = fir_window_design(N, fc, fs, window_type='rectangular')
h_hamm, hamm_window = fir_window_design(N, fc, fs, window_type='hamming')
h_black, black_window = fir_window_design(N, fc, fs, window_type='blackman')

# Tính đáp ứng tần số
w, H_rect = freqz(h_rect, a=1, worN=512)
w, H_hamm = freqz(h_hamm, a=1, worN=512)
w, H_black = freqz(h_black, a=1, worN=512)

# Vẽ đáp ứng tần số
plt.figure(figsize=(12, 8))

plt.subplot(2, 1, 1)
plt.plot(w * fs / (2 * np.pi), 20 * np.log10(np.abs(H_rect)), label='Rectangular')
plt.plot(w * fs / (2 * np.pi), 20 * np.log10(np.abs(H_hamm)), label='Hamming')
plt.plot(w * fs / (2 * np.pi), 20 * np.log10(np.abs(H_black)), label='Blackman')
plt.title('Đáp ứng tần số của bộ lọc thông cao (dB)')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Biên độ (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-80, 5)
plt.grid(True)
plt.legend()

# Vẽ cửa sổ
plt.subplot(2, 1, 2)
plt.plot(rect_window, label='Rectangular')
plt.plot(hamm_window, label='Hamming')
plt.plot(black_window, label='Blackman')
plt.title('Các loại cửa sổ')
plt.xlabel('Mẫu')
plt.ylabel('Biên độ')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
