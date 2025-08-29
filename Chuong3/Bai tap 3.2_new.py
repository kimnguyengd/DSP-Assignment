# --- START OF FILE Bai tap 3.2_gop.py ---

import matplotlib.pyplot as plt
import numpy as np

def plot_roc(ax, poles, zeros, radius, is_causal=False, title=""):
  """
  Hàm vẽ sơ đồ Cực-Zero và Miền Hội Tụ (ROC) trên một đối tượng Axes (ax) cho trước.
  
  :param ax: Đối tượng Axes của Matplotlib để vẽ lên.
  :param poles: Danh sách các điểm cực (complex numbers).
  :param zeros: Danh sách các điểm zero (complex numbers).
  :param radius: Bán kính ngoài cùng của trục tọa độ để hiển thị.
  :param is_causal: True nếu hệ thống là nhân quả (ROC hướng ra ngoài), False nếu là đối nhân quả (ROC hướng vào trong).
  :param title: Tiêu đề cho biểu đồ con.
  """
  # Thiết lập cho biểu đồ con
  ax.set_aspect('equal')
  ax.set_xlim([-radius*1.3, radius*1.3])
  ax.set_ylim([-radius*1.3, radius*1.3])
  ax.grid(True, which='both')
  ax.set_xlabel("Phần thực")
  ax.set_ylabel("Phần ảo")
  ax.set_title(title)

  # Vẽ vòng tròn đơn vị
  unit_circle = plt.Circle((0, 0), radius=1, fill=False, color='blue', linestyle='-')
  ax.add_artist(unit_circle)

  # Vẽ các điểm cực (poles) và điểm không (zeros)
  # Thêm label chỉ một lần để legend không bị lặp
  if poles:
      ax.plot(poles[0].real, poles[0].imag, 'x', markersize=10, color='r', label='Điểm cực')
      for pole in poles[1:]:
          ax.plot(pole.real, pole.imag, 'x', markersize=10, color='r')
  if zeros:
      ax.plot(zeros[0].real, zeros[0].imag, 'o', markersize=10, fillstyle='none', color='g', label='Điểm không')
      for zero in zeros[1:]:
          ax.plot(zero.real, zero.imag, 'o', markersize=10, fillstyle='none', color='g')
  
  # Vẽ và chú thích Miền Hội Tụ (ROC)
  if is_causal:
    ax.annotate('ROC: |z| > r_max', xy=(0.1, -0.15), xycoords='axes fraction', fontsize=9)
    if poles:
        rmax = max([abs(p) for p in poles], default=0)
        # Chỉ vẽ vòng ROC nếu rmax > 0
        if rmax > 0:
            circle_roc = plt.Circle((0,0), radius=rmax, fill=False, linestyle='--', color='black')
            ax.add_artist(circle_roc)
  else: # Anti-causal
      ax.annotate('ROC: |z| < r_min', xy=(0.1, -0.15), xycoords='axes fraction', fontsize=9)
      if poles:
           rmin = min([abs(p) for p in poles if p != 0], default=np.inf)
           # Chỉ vẽ vòng ROC nếu rmin có giá trị hữu hạn
           if np.isfinite(rmin):
               circle_roc = plt.Circle((0,0), radius=rmin, fill=False, linestyle='--', color='black')
               ax.add_artist(circle_roc)
  
  ax.legend()


# --- PHẦN CHÍNH ---

# Tạo một Figure và một lưới subplot 5x2
# figsize=(width, height) tính bằng inches
fig, axs = plt.subplots(5, 2, figsize=(10, 22))
fig.suptitle("Sơ đồ Cực-Zero và Miền Hội Tụ (ROC)", fontsize=16)

# --- Bài 1 ---
poles1 = [0.7]
zeros1 = []
radius1 = 1.5
plot_roc(axs[0, 0], poles1, zeros1, radius1, is_causal=True, title="Bài 1: Nhân quả")
plot_roc(axs[0, 1], poles1, zeros1, radius1, is_causal=False, title="Bài 1: Đối nhân quả")

# --- Bài 2 ---
poles2 = [1.2, 0.4]
zeros2 = []
radius2 = 1.5
plot_roc(axs[1, 0], poles2, zeros2, radius2, is_causal=True, title="Bài 2: Nhân quả")
plot_roc(axs[1, 1], poles2, zeros2, radius2, is_causal=False, title="Bài 2: Đối nhân quả")

# --- Bài 3 ---
poles3 = [0.3]
zeros3 = []
radius3 = 1.5
plot_roc(axs[2, 0], poles3, zeros3, radius3, is_causal=True, title="Bài 3: Nhân quả")
plot_roc(axs[2, 1], poles3, zeros3, radius3, is_causal=False, title="Bài 3: Đối nhân quả")

# --- Bài 4 ---
poles4 = [0.6, -0.1]
zeros4 = []
radius4 = 1.0
plot_roc(axs[3, 0], poles4, zeros4, radius4, is_causal=True, title="Bài 4: Nhân quả")
plot_roc(axs[3, 1], poles4, zeros4, radius4, is_causal=False, title="Bài 4: Đối nhân quả")

# --- Bài 5 ---
poles5 = [0, 0.5]
zeros5 = [-2]
radius5 = 2.5 # Tăng radius để thấy điểm zero
plot_roc(axs[4, 0], poles5, zeros5, radius5, is_causal=True, title="Bài 5: Nhân quả")
plot_roc(axs[4, 1], poles5, zeros5, radius5, is_causal=False, title="Bài 5: Đối nhân quả")

# Tự động điều chỉnh bố cục để không bị chồng chéo
# rect=[left, bottom, right, top] để tránh suptitle bị che
fig.tight_layout(rect=[0, 0.03, 1, 0.96])

# Hiển thị cửa sổ chứa tất cả các biểu đồ
plt.show()