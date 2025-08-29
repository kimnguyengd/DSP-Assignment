import matplotlib.pyplot as plt
import numpy as np

# Sao chép hàm plot_roc đã sửa đổi vào đây
def plot_roc(ax, poles, zeros, radius, is_causal=False, title=""):
  ax.set_aspect('equal')
  ax.set_xlim([-radius*1.3, radius*1.3]); ax.set_ylim([-radius*1.3, radius*1.3])
  ax.grid(True, which='both'); ax.set_xlabel("Phần thực"); ax.set_ylabel("Phần ảo"); ax.set_title(title)
  unit_circle = plt.Circle((0, 0), radius=1, fill=False, color='blue'); ax.add_artist(unit_circle)
  if poles: ax.plot([p.real for p in poles], [p.imag for p in poles], 'x', markersize=10, color='r', label='Điểm cực')
  if zeros: ax.plot([z.real for z in zeros], [z.imag for z in zeros], 'o', markersize=10, fillstyle='none', color='g', label='Điểm không')
  if is_causal:
    if poles:
        rmax = max([abs(p) for p in poles], default=0)
        if rmax > 0: ax.add_artist(plt.Circle((0,0), radius=rmax, fill=False, linestyle='--', color='black'))
  else:
      if poles:
           rmin = min([abs(p) for p in poles if p != 0], default=np.inf)
           if np.isfinite(rmin): ax.add_artist(plt.Circle((0,0), radius=rmin, fill=False, linestyle='--', color='black'))
  ax.legend()
  
# --- Dữ liệu Bài 5 ---
poles = [0, 0.5]
zeros = [-2]
radius = 2.5 # Tăng radius để thấy điểm zero

# Tạo một cửa sổ với 1 hàng, 2 cột
fig, axs = plt.subplots(1, 2, figsize=(12, 6))
fig.suptitle("Bài tập 5: Sơ đồ Cực-Zero và Miền Hội Tụ", fontsize=16)

# Vẽ biểu đồ Nhân quả (bên trái)
plot_roc(axs[0], poles, zeros, radius, is_causal=True, title="Nhân quả (ROC: |z| > 0.5)")

# Vẽ biểu đồ Đối nhân quả (bên phải)
# Lưu ý: cực tại z=0 không ảnh hưởng đến ROC đối nhân quả, nên r_min = 0.5
plot_roc(axs[1], poles, zeros, radius, is_causal=False, title="Đối nhân quả (ROC: |z| < 0.5)")

# Hiển thị cửa sổ
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()