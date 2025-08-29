import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu
N = 32
n = np.arange(N)
x = np.zeros(N)
x[5:15] = 1  # Xung chữ nhật

# 2. Tính DFT
X = np.fft.fft(x)  # Dùng hàm có sẵn để tính DFT

# 3. Dịch tín hiệu
n0 = 10
x_shifted = np.roll(x, n0)  # Dịch tín hiệu bằng hàm roll
X_shifted = np.fft.fft(x_shifted)

# 4. Kiểm chứng tính chất dịch thời gian
n_range = np.arange(N)
phase_shift = np.exp(-1j * 2 * np.pi * n0 * n_range / N)
X_shifted_check = X * phase_shift

is_time_shift_correct = np.allclose(X_shifted, X_shifted_check)
print("Tính chất dịch thời gian chính xác:", is_time_shift_correct)

 #Vẽ đồ thị
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(n, x)
plt.xlabel('n')
plt.ylabel('x[n]')
plt.title('Tín hiệu gốc')

plt.subplot(1, 2, 2)
plt.plot(n, x_shifted)
plt.xlabel('n')
plt.ylabel('x_shifted[n]')
plt.title('Tín hiệu dịch thời gian')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(n, np.abs(X))
plt.xlabel('k')
plt.ylabel('|X[k]|')
plt.title('Biên độ DFT')

plt.subplot(1, 2, 2)
plt.plot(n, np.abs(X_shifted))
plt.xlabel('k')
plt.ylabel('|X_shifted[k]|')
plt.title('Biên độ DFT (đã dịch)')
plt.tight_layout()
plt.show()