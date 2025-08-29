import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Annulus

# ## Bài tập 3 - Viết lại

# --- BƯỚC 1: Sửa đổi hàm vẽ ---
# Hàm này giờ nhận một đối tượng `ax` để vẽ lên đó, thay vì tự tạo figure
def plot_roc(ax, poles, roc_type, title):
    """Hàm vẽ giản đồ cực và tô màu miền hội tụ (ROC) trên một axes cho trước."""
    
    # Xóa nội dung cũ trên ax (nếu có) và bắt đầu vẽ
    ax.clear()

    # Vẽ vòng tròn đơn vị
    unit_circle = Circle((0, 0), 1, color='gray', fill=False, linestyle='--')
    ax.add_patch(unit_circle)
    
    # Vẽ các cực
    ax.scatter(np.real(poles), np.imag(poles), marker='x', s=100, color='r', label='Cực (Poles)')
    
    # Tô màu ROC
    radii = sorted([abs(p) for p in poles])
    if roc_type == 'outside':
        # ROC phía ngoài cực lớn nhất
        r_outer = radii[-1]
        # Sử dụng bán kính lớn (ví dụ: 3) để tô màu ra vô cùng
        roc_patch = Annulus((0,0), 3, width=3-r_outer, color='yellow', alpha=0.3, label=f'ROC: |z| > {r_outer:.1f}')
        ax.add_patch(roc_patch)
    elif roc_type == 'inside':
        # ROC phía trong cực nhỏ nhất
        r_inner = radii[0]
        roc_patch = Circle((0,0), r_inner, color='cyan', alpha=0.3, label=f'ROC: |z| < {r_inner:.1f}')
        ax.add_patch(roc_patch)
    elif roc_type == 'between' and len(radii) > 1:
        # ROC là một vành khuyên giữa hai cực
        r_inner, r_outer = radii[0], radii[1]
        roc_patch = Annulus((0,0), r_outer, width=r_outer-r_inner, color='magenta', alpha=0.3, label=f'ROC: {r_inner:.1f} < |z| < {r_outer:.1f}')
        ax.add_patch(roc_patch)

    # Cài đặt biểu đồ
    ax.set_title(title)
    ax.set_xlabel("Phần thực (Re)")
    ax.set_ylabel("Phần ảo (Im)")
    ax.axhline(0, color='black', lw=0.5)
    ax.axvline(0, color='black', lw=0.5)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')
    ax.legend()
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)

# --- BƯỚC 2: Tạo lưới Subplots và gọi hàm vẽ ---

# Tổng cộng có 2+3=5 biểu đồ, ta tạo lưới 2x3 để chứa tất cả
# `fig` là toàn bộ cửa sổ, `axs` là một mảng 2D chứa các ô subplot
fig, axs = plt.subplots(2, 3, figsize=(18, 12))

# Thêm một tiêu đề chung cho toàn bộ cửa sổ
fig.suptitle("Phân Tích Miền Hội Tụ (ROC)", fontsize=20)


# --- Phân tích cho Bài tập 1 ---
poles_from_1 = [0.5]
print("--- PHÂN TÍCH ROC TỪ BÀI 1 ---")
print(f"Cực sau triệt tiêu: {poles_from_1}")
# Vẽ vào ô đầu tiên của hàng 1 (axs[0, 0])
plot_roc(axs[0, 0], poles_from_1, 'outside', 'Bài 1: ROC nhân quả |z| > 0.5')
# Vẽ vào ô thứ hai của hàng 1 (axs[0, 1])
plot_roc(axs[0, 1], poles_from_1, 'inside', 'Bài 1: ROC phản nhân quả |z| < 0.5')


# --- Phân tích cho Bài tập 2 ---
poles_from_2 = [0.1, 0.4]
print("\n--- PHÂN TÍCH ROC TỪ BÀI 2 ---")
print(f"Các cực sau triệt tiêu: {poles_from_2}")
# Vẽ vào ô đầu tiên của hàng 2 (axs[1, 0])
plot_roc(axs[1, 0], poles_from_2, 'outside', 'Bài 2: ROC nhân quả |z| > 0.4')
# Vẽ vào ô thứ hai của hàng 2 (axs[1, 1])
plot_roc(axs[1, 1], poles_from_2, 'between', 'Bài 2: ROC không nhân quả 0.1 < |z| < 0.4')
# Vẽ vào ô thứ ba của hàng 2 (axs[1, 2])
plot_roc(axs[1, 2], poles_from_2, 'inside', 'Bài 2: ROC phản nhân quả |z| < 0.1')


# Ẩn ô subplot không sử dụng (ô cuối cùng của hàng 1)
axs[0, 2].axis('off')

# Tự động điều chỉnh khoảng cách giữa các subplot để không bị chồng chéo
plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Điều chỉnh để tiêu đề chung không đè lên subplot

# --- BƯỚC 3: Hiển thị cửa sổ ---
# Chỉ gọi một lần duy nhất ở cuối cùng
plt.show()