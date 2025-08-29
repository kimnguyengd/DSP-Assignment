# ## Bài tập 3.3.5
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import tf2zpk
from matplotlib.patches import Circle

# Sử dụng lại hàm plot_pole_zero
def plot_pole_zero(zeros, poles, title):
    fig, ax = plt.subplots(figsize=(6, 6))
    unit_circle = Circle((0, 0), 1, color='gray', fill=False, linestyle='--')
    ax.add_patch(unit_circle)
    # Vẽ các cực với số lượng để biểu thị cực bội
    unique_poles, counts = np.unique(np.round(poles, 4), return_counts=True)
    for p, count in zip(unique_poles, counts):
        label = f'Cực (Bội {count})' if count > 1 else 'Cực (Pole)'
        ax.scatter(np.real(p), np.imag(p), marker='x', s=100, color='r', label=label)
        if count > 1:
            ax.text(np.real(p) + 0.05, np.imag(p) + 0.05, f'({count})', color='r', fontsize=12)
            
    ax.scatter(np.real(zeros), np.imag(zeros), marker='o', s=100, color='b', facecolors='none', label='Zero')
    ax.set_title(title)
    ax.set_xlabel("Phần thực (Re)")
    ax.set_ylabel("Phần ảo (Im)")
    ax.axhline(0, color='black', lw=0.5)
    ax.axvline(0, color='black', lw=0.5)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')
    # Xử lý legend để không bị trùng lặp
    handles, labels = ax.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax.legend(by_label.values(), by_label.keys())
    plt.xlim(-1.5, 1.5)
    plt.ylim(-1.5, 1.5)
    plt.show()

# Định nghĩa hệ thống H(z)
# H(z) = (z + 0.2) / (z^2 - z + 0.25)
num5 = [1, 0.2]
den5 = [1, -1, 0.25]

zeros5, poles5, gain5 = tf2zpk(num5, den5)

print("--- BÀI TẬP 5 ---")
print(f"Hàm số: H(z) = (z + 0.2) / (z^2 - z + 0.25)")
print(f"Các zero tìm được: {np.round(zeros5, 4)}")
print(f"Các cực tìm được: {np.round(poles5, 4)} (Đây là cực bội 2 tại z=0.5)")

# Vẽ giản đồ
plot_pole_zero(zeros5, poles5, 'Giản đồ Cực-Zero của Bài tập 5')

# Đánh giá tính ổn định
pole_magnitudes = np.abs(poles5)
is_causal_stable = np.all(pole_magnitudes < 1)

print("\nĐánh giá tính ổn định:")
print(f"Độ lớn của các cực: {np.round(pole_magnitudes, 4)}")
if is_causal_stable:
    print("Tất cả các cực (bao gồm cả cực bội) đều nằm trong vòng tròn đơn vị.")
    print("Kết luận: Hệ thống có thể ổn định nếu là hệ nhân quả (ROC là |z| > 0.5).")
    print("Miền hội tụ này chứa vòng tròn đơn vị, do đó hệ thống nhân quả là ổn định.")
else:
    print("Có ít nhất một cực nằm trên hoặc ngoài vòng tròn đơn vị.")
    print("Kết luận: Hệ thống không thể vừa nhân quả vừa ổn định.")