import numpy as np
import matplotlib.pyplot as plt

def calculate_dtft(x, w):
     X = np.zeros_like(w, dtype=complex)
     for w_idx, w_val in enumerate(w):
        for n_idx, n_val in enumerate(np.arange(len(x))):
            X[w_idx] += x[n_idx] * np.exp(-1j * w_val * n_val)
     return X



# 1. Tạo tín hiệu
n = np.arange(-30, 31)
x = np.sin(0.2 * np.pi * n)
x_shifted = np.zeros_like(x)
x_shifted[5:len(x)] = x[:len(x)-5]

# 2. Tính DTFT
w = np.linspace(-np.pi, np.pi, 500)
X = calculate_dtft(x, w)
X_shifted = calculate_dtft(x_shifted,w)

# 3. Kiểm chứng tính chất dịch thời gian
n0 = 5
X_shifted_check = X * np.exp(-1j*w*n0)
is_time_shifted = np.allclose(X_shifted,X_shifted_check)

print(f'Tính chất dịch thời gian của DTFT là {is_time_shifted}')

# Vẽ
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(w, np.abs(X))
plt.xlabel('ω (rad)')
plt.ylabel('|X(e^jω)|')
plt.title('Phổ biên độ DTFT')

plt.subplot(1, 2, 2)
plt.plot(w, np.abs(X_shifted))
plt.xlabel('ω (rad)')
plt.ylabel('|X_shifted(e^jω)|')
plt.title('Phổ biên độ DTFT (đã dịch)')

plt.tight_layout()
plt.show()
