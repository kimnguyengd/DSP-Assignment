import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo hai tín hiệu
N = 64  # Độ dài tín hiệu
x1 = np.zeros(N)
x1[0:10] = 1  # Xung chữ nhật

n = np.arange(N)
x2 = np.sin(2 * np.pi * 5 * n / N)  # Hình sin

# 2. Chọn các hằng số
a = 2 + 1j  # Số phức a
b = 1 - 3j  # Số phức b

# 3. Tính tổ hợp tuyến tính
x = a * x1 + b * x2

# 4. Tính DFT của các tín hiệu
X1 = np.fft.fft(x1)
X2 = np.fft.fft(x2)
X = np.fft.fft(x)

# 5. Tính tổ hợp tuyến tính của các DFT
Y = a * X1 + b * X2

# 6. So sánh X[k] và Y[k]
# Tính MSE
mse = np.mean(np.abs(X - Y)**2)
print(f"MSE between X[k] and Y[k]: {mse}")

# Tính sự khác biệt giữa các pha
phase_difference = np.angle(X) - np.angle(Y)

# Vẽ đồ thị để so sánh trực quan
plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(np.abs(X), label='DFT of Combined Signal (X[k])')
plt.plot(np.abs(Y), label='Linear Combination of DFTs (Y[k])')
plt.title('Magnitude Comparison')
plt.xlabel('Frequency Bin (k)')
plt.ylabel('Magnitude')
plt.legend()

plt.subplot(2, 1, 2)
plt.plot(phase_difference, label='Phase Difference (angle(X[k]) - angle(Y[k]))')
plt.title('Phase Difference')
plt.xlabel('Frequency Bin (k)')
plt.ylabel('Phase Difference (radians)')
plt.legend()
plt.ylim(-0.1, 0.1)  # Giới hạn trục y để thấy rõ sự khác biệt nhỏ

plt.tight_layout()
plt.show()