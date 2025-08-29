import matplotlib.pyplot as plt
import numpy as np

def plot_roc(poles, zeros, radius, is_causal=False):
  fig, ax = plt.subplots()
  ax.set_aspect('equal')
  ax.set_xlim([-radius*1.3, radius*1.3])
  ax.set_ylim([-radius*1.3, radius*1.3])
  circle = plt.Circle((0, 0), radius=1, fill=False, color='blue')
  ax.add_artist(circle)
  for pole in poles:
      ax.plot(pole.real, pole.imag, 'x', markersize=10, label='Poles')
  for zero in zeros:
      ax.plot(zero.real, zero.imag, 'o', markersize=10, fillstyle='none', label='Zeros')
  if is_causal:
    ax.annotate('ROC (Causal): |z| > rmax', xy=(0.1,-0.15), textcoords='offset points',fontsize=10)
    if poles:
        circle_roc = plt.Circle((0,0),radius=max([abs(p) for p in poles], default=0),fill=False,linestyle='--') #Sửa
        ax.add_artist(circle_roc)
  else:
      ax.annotate('ROC (Anti-Causal): |z| < rmin', xy=(0.1,-0.15), textcoords='offset points',fontsize=10)
      if poles:
           circle_roc = plt.Circle((0,0),radius=min([abs(p) for p in poles], default=10),fill=False,linestyle='--') #Sửa
           ax.add_artist(circle_roc)
  ax.set_title("Miền hội tụ (ROC)")
  ax.set_xlabel("Real")
  ax.set_ylabel("Imag")
  ax.grid(True, which='both')
  ax.legend()
  plt.show()


# Bài 1
plot_roc([0.7], [], 1.5, is_causal = True)
plot_roc([0.7], [], 1.5, is_causal=False)

# Bài 2
plot_roc([1.2, 0.4], [], 1.5, is_causal=True)
plot_roc([1.2, 0.4], [], 1.5)
# Bài 3
plot_roc([0.3], [], 1.5, is_causal = True)
plot_roc([0.3], [], 1.5, is_causal=False)

#Bài 4
poles = [0.6,-0.1]
plot_roc(poles, [],1, is_causal=True)
plot_roc(poles, [],1)

# Bài 5
plot_roc([0, 0.5], [-2], 2,is_causal=True)
plot_roc([0, 0.5], [-2], 2)