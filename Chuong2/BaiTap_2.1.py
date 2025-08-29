import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Tahoma', 'DejaVu Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# Tạo trục thời gian và hai tín hiệu ban đầu
n = np.arange(-5, 11)

# x1[n] là một xung chữ nhật từ n=0 đến n=5
x1 = np.zeros_like(n)
x1[(n >= 0) & (n <= 5)] = 1

# x2[n] là một hàm dốc (ramp) từ n=0 đến n=7
x2 = np.zeros_like(n, dtype=float)
n_positive = n[n >= 0]
x2[n >= 0] = 0.5 * n_positive

# 1. Phép cộng tín hiệu: y1[n] = x1[n] + x2[n]
y1 = x1 + x2

# 2. Phép nhân với hằng số: y2[n] = a * x1[n] (với a = 2)
a = 2
y2 = a * x1

# 3. Phép dịch thời gian: y3[n] = x1[n-k] (với k = 3, dịch phải 3 mẫu)
k = 3

# Vẽ đồ thị
fig = plt.figure(figsize=(12, 10))
fig.suptitle('Các Phép toán trên Tín hiệu', fontsize=16)

# Tín hiệu gốc x1
ax1 = fig.add_subplot(3, 2, 1)
ax1.stem(n, x1)
ax1.set_title('Tín hiệu gốc x1[n]')
ax1.grid(True)

# Tín hiệu gốc x2
ax2 = fig.add_subplot(3, 2, 2)
ax2.stem(n, x2)
ax2.set_title('Tín hiệu gốc x2[n]')
ax2.grid(True)

# Phép cộng
ax3 = fig.add_subplot(3, 2, 3)
ax3.stem(n, y1)
ax3.set_title('Cộng: y1[n] = x1[n] + x2[n]')
ax3.grid(True)
ax3.set_xlabel('n')

# Phép nhân
ax4 = fig.add_subplot(3, 2, 4)
ax4.stem(n, y2)
ax4.set_title(f'Nhân: y2[n] = {a} * x1[n]')
ax4.grid(True)
ax4.set_xlabel('n')

# Phép dịch thời gian (chiếm trọn hàng cuối)
ax5 = fig.add_subplot(3, 1, 3)
ax5.stem(n, x1, linefmt='b-', markerfmt='bo', basefmt=' ')
ax5.stem(n + k, x1, linefmt='r-', markerfmt='ro', basefmt=' ')
ax5.set_title(f'Dịch thời gian: x1[n] và x1[n-{k}]')
ax5.grid(True)
ax5.set_xlabel('n')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()
