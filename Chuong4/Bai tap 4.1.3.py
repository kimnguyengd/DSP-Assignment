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


# 1. Tạo tín hiệu
N = 10
n = np.arange(0, N)
x1 = np.sin(2 * np.pi * n / N)
x2 = np.cos(2 * np.pi * n / N)

# 2. Tính DTFS
X1 = calculate_dtfs(x1)
X2 = calculate_dtfs(x2)
x3 = 2 * x1 + 3 * x2
X3 = calculate_dtfs(x3)

# 3. Kiểm chứng tính tuyến tính
X3_check = 2 * X1 + 3 * X2
is_linear = np.allclose(X3, X3_check)

print(f'Tính chất tuyến tính của DTFS là: {is_linear}')

plt.figure(figsize=(10, 5))
plt.subplot(1, 3, 1)
plt.stem(np.arange(len(X1)), np.abs(X1))
plt.title('Phổ biên độ X1[k]')
plt.subplot(1, 3, 2)
plt.stem(np.arange(len(X2)), np.abs(X2))
plt.title('Phổ biên độ X2[k]')
plt.subplot(1, 3, 3)
plt.stem(np.arange(len(X3)), np.abs(X3))
plt.title('Phổ biên độ X3[k]')
plt.tight_layout()
plt.show()
