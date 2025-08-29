# ## Bài tập 2
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import tf2zpk
from matplotlib.patches import Circle

# Sử dụng lại hàm plot_pole_zero từ bài 1
def plot_pole_zero(zeros, poles, title):
    fig, ax = plt.subplots(figsize=(6, 6))
    unit_circle = Circle((0, 0), 1, color='gray', fill=False, linestyle='--')
    ax.add_patch(unit_circle)
    ax.scatter(np.real(poles), np.imag(poles), marker='x', s=100, color='r', label='Cực (Poles)')
    ax.scatter(np.real(zeros), np.imag(zeros), marker='o', s=100, color='b', facecolors='none', label='Zero')
    for z in zeros:
        for p in poles:
            if np.isclose(z, p):
                ax.scatter(np.real(z), np.imag(z), marker='d', s=150, color='g', facecolors='none', label='Triệt tiêu')
    ax.set_title(title)
    ax.set_xlabel("Phần thực (Re)")
    ax.set_ylabel("Phần ảo (Im)")
    ax.axhline(0, color='black', lw=0.5)
    ax.axvline(0, color='black', lw=0.5)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')
    ax.legend()
    plt.xlim(-1.5, 1.5)
    plt.ylim(-1.5, 1.5)
    plt.show()

# Định nghĩa hệ thống X(z)
# X(z) = (z^2 + 0.2z) / (z^3 - 0.5z^2 + 0.04z)
# Tử số: 1*z^2 + 0.2*z + 0
num2 = [1, 0.2, 0]
# Mẫu số: 1*z^3 - 0.5*z^2 + 0.04*z + 0
den2 = [1, -0.5, 0.04, 0]

# Tìm cực và zero
zeros2, poles2, gain2 = tf2zpk(num2, den2)

print("--- BÀI TẬP 2 ---")
print(f"Hàm số: X(z) = (z^2 + 0.2z) / (z^3 - 0.5z^2 + 0.04z)")
print(f"Các zero tìm được: {np.round(zeros2, 4)}")
print(f"Các cực tìm được: {np.round(poles2, 4)}")
print("Lưu ý: Có sự triệt tiêu giữa cực và zero tại z = 0")

# Vẽ giản đồ
plot_pole_zero(zeros2, poles2, 'Giản đồ Cực-Zero của Bài tập 2')