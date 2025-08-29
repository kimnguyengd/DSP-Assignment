import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu chữ nhật
L = 21
n = np.arange(-30, 31)
x = np.zeros_like(n)
x[np.abs(n) <= 10] = 1

# 2. Tính gần đúng DTFT
w = np.linspace(-np.pi, np.pi, 500)
X = np.zeros_like(w, dtype=complex)

for w_idx, w_val in enumerate(w):
    for n_idx, n_val in enumerate(n):
        X[w_idx] += x[n_idx] * np.exp(-1j * w_val * n_val)

# 3. Vẽ đồ thị biên độ và pha
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(w, np.abs(X))
plt.xlabel('ω (rad)')
plt.ylabel('|X(e^jω)|')
plt.title('Phổ biên độ DTFT')

plt.subplot(1, 2, 2)
plt.plot(w, np.angle(X))
plt.xlabel('ω (rad)')
plt.ylabel('∠X(e^jω)')
plt.title('Phổ pha DTFT')

plt.tight_layout()
plt.show()
