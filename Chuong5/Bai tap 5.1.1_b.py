import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu
N = 8
n = np.arange(N)
x = np.array([1, 2, 3, 4, 4, 3, 2, 1])  # Tín hiệu đối xứng

# 2. Tính DFT (dùng NumPy)
X = np.fft.fft(x)

# 3. Tính IDFT (dùng NumPy)
x_reconstructed = np.fft.ifft(X)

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