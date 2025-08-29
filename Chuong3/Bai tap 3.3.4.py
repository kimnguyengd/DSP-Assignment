# ## Bài tập 3.3.4
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import tf2zpk
from matplotlib.patches import Circle

# Sử dụng lại hàm plot_pole_zero
def plot_pole_zero(zeros, poles, title):
    fig, ax = plt.subplots(figsize=(6, 6))
    unit_circle = Circle((0, 0), 1, color='gray', fill=False, linestyle='--')
    ax.add_patch(unit_circle)
    ax.scatter(np.real(poles), np.imag(poles), marker='x', s=100, color='r', label='Cực (Poles)')
    ax.scatter(np.real(zeros), np.imag(zeros), marker='o', s=100, color='b', facecolors='none', label='Zero')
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

# Định nghĩa hệ thống H(z)
# H(z) = (z - 1) / (z - 0.9)
num4 = [1, -1]
den4 = [1, -0.9]

zeros4, poles4, gain4 = tf2zpk(num4, den4)

print("--- BÀI TẬP 4 ---")
print(f"Hàm số: H(z) = (z - 1) / (z - 0.9)")
print(f"Các zero tìm được: {np.round(zeros4, 4)}")
print(f"Các cực tìm được: {np.round(poles4, 4)}")

# Vẽ giản đồ
plot_pole_zero(zeros4, poles4, 'Giản đồ Cực-Zero của Bài tập 4')

# Đánh giá tính ổn định
pole_magnitudes = np.abs(poles4)
is_causal_stable = np.all(pole_magnitudes < 1)

print("\nĐánh giá tính ổn định:")
print(f"Độ lớn của các cực: {np.round(pole_magnitudes, 4)}")
if is_causal_stable:
    print("Tất cả các cực đều nằm trong vòng tròn đơn vị.")
    print("Kết luận: Hệ thống có thể ổn định nếu là hệ nhân quả (ROC là |z| > 0.9).")
    print("Miền hội tụ này chứa vòng tròn đơn vị, do đó hệ thống nhân quả là ổn định.")
else:
    print("Có ít nhất một cực nằm trên hoặc ngoài vòng tròn đơn vị.")
    print("Kết luận: Hệ thống không thể vừa nhân quả vừa ổn định.")