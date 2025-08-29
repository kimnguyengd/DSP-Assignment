import numpy as np
import matplotlib.pyplot as plt
# 1. Tạo tín hiệu
Fs = 1000 # Tần số lấy mẫu
T = 1 # Thời gian
t = np.arange(0, T, 1/Fs)
f1 = 50 # Tần số tín hiệu 1
f2 = 200 # Tần số tín hiệu 2
noise_amp = 0.5
x = np.sin(2 * np.pi * f1 * t) + noise_amp*np.random.randn(len(t)) # thêm nhiễu
# 2. Thiết kế bộ lọc (ví dụ: thông thấp)
cutoff_freq = 100 # tần số cắt
H = np.zeros(len(t),dtype=complex)
H[:cutoff_freq] = 1
H[-cutoff_freq:] = 1
# 3. Lọc tín hiệu trong miền tần số
X = np.fft.fft(x)
Y = X*H
y = np.fft.ifft(Y)
# 4. Vẽ đồ thị
plt.figure(figsize=(12, 6))
plt.subplot(2, 2, 1)
plt.plot(t, x)
plt.xlabel('Thời gian (s)')
plt.ylabel('x(t)')
plt.title('Tín hiệu gốc (có nhiễu)')
plt.subplot(2, 2, 2)
plt.plot(t, y.real) # chỉ lấy phần thực
plt.xlabel('Thời gian (s)')
plt.ylabel('y(t)')
plt.title('Tín hiệu sau lọc')
plt.subplot(2, 2, 3)
plt.plot(np.fft.fftfreq(len(t), 1/Fs), np.abs(X))
plt.xlim(0,500)
plt.xlabel('Tần số (Hz)')
plt.ylabel('|X[k]|')
plt.title('Phổ tín hiệu gốc')
plt.subplot(2, 2, 4)
plt.plot(np.fft.fftfreq(len(t), 1/Fs), np.abs(Y))
plt.xlim(0,500)
plt.xlabel('Tần số (Hz)')
plt.ylabel('|Y[k]|')
plt.title('Phổ tín hiệu sau lọc')
plt.tight_layout()
plt.show()