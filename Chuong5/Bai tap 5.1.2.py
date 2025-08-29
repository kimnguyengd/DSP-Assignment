import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu
N = 8
x = np.array([1, 2, 3, 4, 4, 3, 2, 1])

# 2. Tạo ma trận DFT
W = np.zeros((N, N), dtype=complex)
for k in range(N):
    for n in range(N):
        W[k, n] = np.exp(-1j * 2 * np.pi * k * n / N)

# 3. Tính DFT (dùng phép nhân ma trận)
X = np.dot(W, x)

# In kết quả
print("Tín hiệu gốc x[n]:", x)
print("DFT X[k]:", X)

#Vẽ đồ thị
plt.figure(figsize=(8, 4))
plt.stem(np.arange(len(X)), np.abs(X))
plt.xlabel('k')
plt.ylabel('|X[k]|')
plt.title('Biên độ DFT dùng ma trận')
plt.tight_layout()
plt.show()