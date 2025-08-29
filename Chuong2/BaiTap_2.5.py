import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Tahoma', 'DejaVu Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False
# 1. Định nghĩa Đáp ứng xung của hệ thống LTI
# Ví dụ: h[n] = (0.7)^n * u[n] (hệ thống tích lũy suy giảm)
nh = np.arange(0, 15)
h = 0.7**nh
# 2. Định nghĩa tín hiệu đầu vào
# Ví dụ: x[n] là một xung chữ nhật từ n=2 đến n=7
nx = np.arange(0, 21)
x = np.zeros_like(nx)
x[(nx >= 2) & (nx <= 7)] = 1.0
# 3. Tính tín hiệu đầu ra bằng phép chập: y[n] = x[n] * h[n]
y = np.convolve(x, h, mode='full')
# Trục thời gian cho tín hiệu đầu ra
ny = np.arange(0, len(y))
# 4. Tìm đáp ứng bước s[n] của hệ thống
# Đáp ứng bước s[n] là đầu ra khi đầu vào là bước nhảy đơn vị u[n]
# s[n] = u[n] * h[n]
# Hoặc, s[n] = tổng tích lũy của h[k] từ -inf đến n.
# s[n] = Σ h[k] (tổng từ k=0 đến n)
s = np.cumsum(h)
ns = np.arange(0, len(s))

# 5. Vẽ đồ thị
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Đáp ứng xung, Đáp ứng bước và Phép chập', fontsize=16)
# Đồ thị đáp ứng xung
axs[0, 0].stem(nh, h)
axs[0, 0].set_title('Đáp ứng xung h[n]')
axs[0, 0].set_xlabel('n')
axs[0, 0].grid(True)
# Đồ thị tín hiệu đầu vào
axs[0, 1].stem(nx, x)
axs[0, 1].set_title('Tín hiệu vào x[n]')
axs[0, 1].set_xlabel('n')
axs[0, 1].grid(True)
# Đồ thị tín hiệu đầu ra (kết quả phép chập)
axs[1, 0].stem(ny, y)
axs[1, 0].set_title('Tín hiệu ra y[n] = x[n] * h[n]')
axs[1, 0].set_xlabel('n')
axs[1, 0].grid(True)
# Đồ thị đáp ứng bước
axs[1, 1].stem(ns, s)
axs[1, 1].set_title('Đáp ứng bước s[n] = Σ h[k]')
axs[1, 1].set_xlabel('n')
axs[1, 1].grid(True)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()
