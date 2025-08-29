import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu
N = 8
n = np.arange(N)
x = np.array([1, 2, 3, 4, 4, 3, 2, 1])  # Tín hiệu đối xứng

# 2. Tính DFT (cách 1: dùng công thức trực tiếp)
X = np.zeros(N, dtype=complex)
for k in range(N):
    for n_val in range(N):
        X[k] += x[n_val] * np.exp(-1j * 2 * np.pi * k * n_val / N)

# 3. Tính IDFT (cách 1: dùng công thức trực tiếp)
x_reconstructed = np.zeros(N, dtype=complex)
for n_val in range(N):
    for k in range(N):
        x_reconstructed[n_val] += (1/N) * X[k] * np.exp(1j * 2 * np.pi * k * n_val / N) # sửa n thành n_val

# In kết quả
print("Tín hiệu gốc x[n]:", x)
print("DFT X[k]:", X)
print("Tín hiệu tái tạo x_reconstructed[n]:", x_reconstructed)


#Vẽ đồ thị
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.stem(n, x)
plt.xlabel('n')
plt.ylabel('x[n]')
plt.title('Tín hiệu gốc')

plt.subplot(1, 2, 2)
plt.stem(n, np.abs(X))
plt.xlabel('k')
plt.ylabel('|X[k]|')
plt.title('Biên độ DFT')
plt.tight_layout()
plt.show()