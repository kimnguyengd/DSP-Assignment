import numpy as np
import matplotlib.pyplot as plt

def calculate_dtfs(x):
    N = len(x)
    k = np.arange(0, N)
    X = np.zeros(N, dtype=complex)
    for k_val in k:
         for n_val in range(N):
             X[k_val] += x[n_val] * np.exp(-1j * 2 * np.pi * k_val * n_val / N)
         X[k_val] /= N
    return X


# 1. Tạo tín hiệu tuần hoàn
N = 10
n_periodic = np.arange(0, 3 * N)
x_periodic = np.sin(2 * np.pi * 0.1 * n_periodic)

# 2. Tính DTFS
X_dtfs = calculate_dtfs(x_periodic[:N])

# 3. Tính DTFT
n_dtft = np.arange(-30, 31)
x_dtft = np.zeros_like(n_dtft)
x_dtft[np.abs(n_dtft) <= 2*N] = np.sin(2 * np.pi * 0.1 * n_dtft[np.abs(n_dtft) <= 2*N])

w = np.linspace(-np.pi, np.pi, 500)
X_dtft = np.zeros_like(w, dtype=complex)
for w_idx, w_val in enumerate(w):
    for n_idx, n_val in enumerate(n_dtft):
        X_dtft[w_idx] += x_dtft[n_idx] * np.exp(-1j * w_val * n_val)

# 4. Vẽ và so sánh
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.stem(np.arange(0,N), np.abs(X_dtfs))
plt.title('Phổ biên độ DTFS')
plt.xlabel('k')
plt.ylabel('|X[k]|')

plt.subplot(1, 2, 2)
plt.plot(w, np.abs(X_dtft))
plt.title('Phổ biên độ DTFT')
plt.xlabel('ω (rad)')
plt.ylabel('|X(e^jω)|')
plt.tight_layout()
plt.show()
