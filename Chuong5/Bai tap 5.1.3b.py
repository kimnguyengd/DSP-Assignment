import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu gốc
N = 64  # Độ dài tín hiệu
x = np.zeros(N)
x[0:10] = 1  # Xung chữ nhật

# 2. Tính DFT của tín hiệu gốc
X = np.fft.fft(x)

# 3. Chọn lượng dịch tần số
m = 10

# 4. Tạo tín hiệu đã điều biến
n = np.arange(N)
y = x * np.exp(1j * 2 * np.pi * m * n / N)

# 5. Tính DFT của tín hiệu đã điều biến
Y = np.fft.fft(y)

# 6. Dịch vòng X[k]
X_shifted = np.zeros(N, dtype=complex)
for k in range(N):
    X_shifted[k] = X[(k - m) % N]

# 7. So sánh Y[k] và X_shifted[k]
# Tính MSE
mse = np.mean(np.abs(Y - X_shifted)**2)
print(f"MSE between Y[k] and X_shifted[k]: {mse}")

# Vẽ đồ thị để so sánh trực quan
plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(np.abs(Y), label='DFT of Modulated Signal (Y[k])')
plt.plot(np.abs(X_shifted), label='Shifted DFT (X_shifted[k])')
plt.title('Magnitude Comparison')
plt.xlabel('Frequency Bin (k)')
plt.ylabel('Magnitude')
plt.legend()

plt.subplot(2, 1, 2)
plt.plot(np.angle(Y), label='Phase of Modulated Signal (Y[k])')
plt.plot(np.angle(X_shifted), label='Phase of Shifted DFT (X_shifted[k])')
plt.title('Phase Comparison')
plt.xlabel('Frequency Bin (k)')
plt.ylabel('Phase (radians)')
plt.legend()

plt.tight_layout()
plt.show()