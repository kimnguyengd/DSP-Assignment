import numpy as np
import matplotlib.pyplot as plt

# --- Thông số ---
f = 3 # Tần số tín hiệu (Hz)
Fs = 20 # Tần số lấy mẫu (Hz)
duration = 1 # Thời gian (s)

# --- Tín hiệu gốc và lấy mẫu ---
t_continuous = np.linspace(0, duration, 1000)
x_continuous = np.cos(2 * np.pi * f * t_continuous) # Dùng cos để điểm bắt đầu rõ hơn

T = 1 / Fs
t_sampled = np.arange(0, duration + T, T)
x_sampled = np.cos(2 * np.pi * f * t_sampled)

# --- Vẽ đồ thị so sánh các phương pháp khôi phục ---
plt.figure(figsize=(12, 7))

# 1. Tín hiệu gốc
plt.plot(t_continuous, x_continuous, 'k--', label='Tín hiệu gốc', linewidth=2, alpha=0.6)

# 2. Các điểm lấy mẫu
plt.stem(t_sampled, x_sampled, 'b', markerfmt='bo', basefmt=' ', label='Điểm lấy mẫu')

# 3. Khôi phục bằng ZOH (Giữ bậc không)
plt.step(t_sampled, x_sampled, 'r', where='post', label='Khôi phục ZOH')

# 4. Khôi phục bằng nội suy tuyến tính
plt.plot(t_sampled, x_sampled, 'g-o', label='Khôi phục tuyến tính', markersize=4)

plt.title('So sánh các phương pháp khôi phục tín hiệu')
plt.xlabel('Thời gian (s)')
plt.ylabel('Biên độ')
plt.legend()
plt.grid(True)
plt.ylim(-1.2, 1.2)
plt.show()
