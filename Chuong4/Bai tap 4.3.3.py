import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo bộ lọc trung bình trượt
h = np.array([1/5, 1/5, 1/5, 1/5, 1/5])
n = np.arange(len(h))

# 2. Tính đáp ứng tần số
w = np.linspace(-np.pi, np.pi, 500)
H = np.zeros_like(w, dtype=complex)

for w_idx, w_val in enumerate(w):
     for n_idx, n_val in enumerate(n):
         H[w_idx] += h[n_idx] * np.exp(-1j * w_val * n_val)


# 3. Vẽ đồ thị
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(w, np.abs(H))
plt.xlabel('ω (rad)')
plt.ylabel('|H(e^jω)|')
plt.title('Phổ biên độ đáp ứng tần số')

plt.subplot(1, 2, 2)
plt.plot(w, np.angle(H))
plt.xlabel('ω (rad)')
plt.ylabel('∠H(e^jω)')
plt.title('Phổ pha đáp ứng tần số')

plt.tight_layout()
plt.show()
