import numpy as np
import matplotlib.pyplot as plt

# --- Thông số tín hiệu ---
f = 5  # Tần số của tín hiệu sin (Hz)
duration = 1  # Thời gian tín hiệu (giây)
Fs1 = 100 # Tần số lấy mẫu 1 (Hz)
Fs2 = 20 # Tần số lấy mẫu 2 (Hz)

# --- 1. Tạo tín hiệu liên tục (mô phỏng) ---
# Sử dụng tần số rất cao để giả lập tín hiệu liên tục
t_continuous = np.linspace(0, duration, 1000)
x_continuous = np.sin(2 * np.pi * f * t_continuous)

# --- 2. Lấy mẫu với Fs1 = 100 Hz ---
T1 = 1 / Fs1
n1_max = int(duration / T1)
t_sampled1 = np.arange(0, n1_max) * T1
x_sampled1 = np.sin(2 * np.pi * f * t_sampled1)

# --- 3. Lấy mẫu với Fs2 = 20 Hz ---
T2 = 1 / Fs2
n2_max = int(duration / T2)
t_sampled2 = np.arange(0, n2_max) * T2
x_sampled2 = np.sin(2 * np.pi * f * t_sampled2)

# --- 4. Vẽ đồ thị so sánh ---
plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Đồ thị cho Fs1 = 100 Hz
ax1.plot(t_continuous, x_continuous, 'b-', label='Tín hiệu gốc (5 Hz)')
ax1.stem(t_sampled1, x_sampled1, 'r', markerfmt='ro', basefmt=' ', label=f'Mẫu (Fs = {Fs1} Hz)')
ax1.set_title('Lấy Mẫu với Tần số Cao (Fs = 100 Hz)')
ax1.set_ylabel('Biên độ')
ax1.legend()

# Đồ thị cho Fs2 = 20 Hz
ax2.plot(t_continuous, x_continuous, 'b-', label='Tín hiệu gốc (5 Hz)')
ax2.stem(t_sampled2, x_sampled2, 'g', markerfmt='go', basefmt=' ', label=f'Mẫu (Fs = {Fs2} Hz)')
ax2.set_title('Lấy Mẫu với Tần số Thấp hơn (Fs = 20 Hz)')
ax2.set_xlabel('Thời gian (s)')
ax2.set_ylabel('Biên độ')
ax2.legend()

plt.tight_layout()
plt.show()
