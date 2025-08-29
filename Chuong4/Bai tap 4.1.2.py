import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu răng cưa
N = 8
n = np.arange(0, N)
x = n # tín hiệu răng cưa

# 2. Tính DTFS
k = np.arange(0, N)
X = np.zeros(N, dtype=complex)
for k_val in k:
    for n_val in n:
         X[k_val] += x[n_val] * np.exp(-1j * 2 * np.pi * k_val * n_val / N)
    X[k_val] /= N


# 3. Vẽ đồ thị biên độ và pha
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.stem(k, np.abs(X))
plt.xlabel('k')
plt.ylabel('|X[k]|')
plt.title('Phổ biên độ DTFS')

plt.subplot(1, 2, 2)
plt.stem(k, np.angle(X))
plt.xlabel('k')
plt.ylabel('∠X[k]')
plt.title('Phổ pha DTFS')
plt.tight_layout()
plt.show()
