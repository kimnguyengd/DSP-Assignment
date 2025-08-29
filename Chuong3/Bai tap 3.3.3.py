# ## Bài tập 3
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Annulus

def plot_roc(poles, roc_type, title):
    """Hàm vẽ giản đồ cực và tô màu miền hội tụ (ROC)."""
    fig, ax = plt.subplots(figsize=(6, 6))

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
        roc_patch = Annulus((0,0), 3, width=3-r_outer, color='yellow', alpha=0.3, label=f'ROC: |z| > {r_outer}')
        ax.add_patch(roc_patch)
    elif roc_type == 'inside':
        # ROC phía trong cực nhỏ nhất
        r_inner = radii[0]
        roc_patch = Circle((0,0), r_inner, color='cyan', alpha=0.3, label=f'ROC: |z| < {r_inner}')
        ax.add_patch(roc_patch)
    elif roc_type == 'between' and len(radii) > 1:
        # ROC là một vành khuyên giữa hai cực
        r_inner, r_outer = radii[0], radii[1]
        roc_patch = Annulus((0,0), r_outer, width=r_outer-r_inner, color='magenta', alpha=0.3, label=f'ROC: {r_inner} < |z| < {r_outer}')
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
    plt.xlim(-1.5, 1.5)
    plt.ylim(-1.5, 1.5)
    plt.show()

# --- Phân tích cho Bài tập 1 ---
poles_from_1 = [0.5]
print("--- PHÂN TÍCH ROC TỪ BÀI 1 ---")
print(f"Cực sau triệt tiêu: {poles_from_1}")
print("Các ROC có thể có:")
print("1. |z| > 0.5 (hệ nhân quả, ổn định)")
print("2. |z| < 0.5 (hệ phản nhân quả, không ổn định)")
# Vẽ các ROC
plot_roc(poles_from_1, 'outside', 'ROC từ Bài 1: |z| > 0.5')
plot_roc(poles_from_1, 'inside', 'ROC từ Bài 1: |z| < 0.5')


# --- Phân tích cho Bài tập 2 ---
poles_from_2 = [0.1, 0.4]
print("\n--- PHÂN TÍCH ROC TỪ BÀI 2 ---")
print(f"Các cực sau triệt tiêu: {poles_from_2}")
print("Các ROC có thể có:")
print("1. |z| > 0.4 (hệ nhân quả, ổn định)")
print("2. 0.1 < |z| < 0.4 (hệ không nhân quả, không ổn định)")
print("3. |z| < 0.1 (hệ phản nhân quả, không ổn định)")
# Vẽ các ROC
plot_roc(poles_from_2, 'outside', 'ROC từ Bài 2: |z| > 0.4')
plot_roc(poles_from_2, 'between', 'ROC từ Bài 2: 0.1 < |z| < 0.4')
plot_roc(poles_from_2, 'inside', 'ROC từ Bài 2: |z| < 0.1')