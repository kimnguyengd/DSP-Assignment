# ## Bài tập 1
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import tf2zpk
from matplotlib.patches import Circle

def plot_pole_zero(zeros, poles, title):
    """Hàm vẽ giản đồ cực-zero."""
    fig, ax = plt.subplots(figsize=(6, 6))

    # Vẽ vòng tròn đơn vị
    unit_circle = Circle((0, 0), 1, color='gray', fill=False, linestyle='--')
    ax.add_patch(unit_circle)

    # Vẽ các cực (x) và zero (o)
    ax.scatter(np.real(poles), np.imag(poles), marker='x', s=100, color='r', label='Cực (Poles)')
    ax.scatter(np.real(zeros), np.imag(zeros), marker='o', s=100, color='b', facecolors='none', label='Zero')
    
    # Đánh dấu sự triệt tiêu cực-zero
    # Tìm các cặp cực-zero gần nhau (triệt tiêu)
    for z in zeros:
        for p in poles:
            if np.isclose(z, p):
                ax.scatter(np.real(z), np.imag(z), marker='d', s=150, color='g', facecolors='none', label='Triệt tiêu')

    # Cài đặt cho biểu đồ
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
# X(z) = (z - 0.3) / (z^2 - 0.8z + 0.15)
# Tử số: 1*z - 0.3
num1 = [1, -0.3]
# Mẫu số: 1*z^2 - 0.8*z + 0.15
den1 = [1, -0.8, 0.15]

# Tìm cực và zero từ hàm truyền
zeros1, poles1, gain1 = tf2zpk(num1, den1)

print("--- BÀI TẬP 1 ---")
print(f"Hàm số: X(z) = (z - 0.3) / (z^2 - 0.8z + 0.15)")
print(f"Các zero tìm được: {np.round(zeros1, 4)}")
print(f"Các cực tìm được: {np.round(poles1, 4)}")
print("Lưu ý: Có sự triệt tiêu giữa cực và zero tại z = 0.3")

# Vẽ giản đồ
plot_pole_zero(zeros1, poles1, 'Giản đồ Cực-Zero của Bài tập 1')