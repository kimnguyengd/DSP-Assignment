import numpy as np
import matplotlib.pyplot as plt

# 1. Cho phương trình sai phân
a = [0.5] # hệ số y[n-1]
b = [1] # hệ số x[n]
# 2. Tìm hàm truyền H(z)
#H(z) = 1/(1 - 0.5z^-1)

# 3. Tìm đáp ứng tần số
w = np.linspace(-np.pi, np.pi, 500)
H = np.zeros_like(w, dtype=complex)

for w_idx, w_val in enumerate(w):
    z = np.exp(1j*w_val)
    H[w_idx] = b[0] / (1 - a[0] / z)
# 4. Vẽ đồ thị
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
