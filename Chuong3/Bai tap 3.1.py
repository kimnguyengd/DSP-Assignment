import numpy as np
import sympy as sp
from sympy.abc import z
from scipy import signal
import matplotlib.pyplot as plt

def z_transform_basic(xn, n_range):
    """Tính biến đổi Z của tín hiệu x[n] trong khoảng n_range"""
    Xz = 0
    for n in n_range:
      Xz += xn[n] * sp.Pow(z, -n)
    return Xz

def z_transform_sequence(xn):
  """ Tính biến đổi Z của dãy hữu hạn xn"""
  Xz = 0
  for n, x in enumerate(xn):
      Xz += x * sp.Pow(z,-n)
  return Xz

# Bài 1
xn_1 = lambda n: (0.8)**n if n >= 0 else 0
n_range = np.arange(-5,10)
xn_1_values = [xn_1(n) for n in n_range]
Xz_1 = z_transform_basic(xn_1_values, n_range)
print("Bài 1: X(z) =", Xz_1)

#Bài 2
xn_2 = lambda n: n * (0.5)**n if n >= 0 else 0
n_range = np.arange(-5,10)
xn_2_values = [xn_2(n) for n in n_range]
Xz_2 = z_transform_basic(xn_2_values, n_range)
print("Bài 2: X(z) =", Xz_2)


#Bài 3
xn_3 = lambda n: np.cos(np.pi*n/4) if n >= 0 else 0
n_range = np.arange(-5,10)
xn_3_values = [xn_3(n) for n in n_range]
Xz_3 = z_transform_basic(xn_3_values, n_range)
print("Bài 3: X(z) =", Xz_3)


#Bài 4
xn_4 = lambda n: sp.Rational(2)**n if n <= -1 else 0 #Sửa ở đây
n_range = np.arange(-10,5)
xn_4_values = [xn_4(n) for n in n_range]
Xz_4 = z_transform_basic(xn_4_values, n_range)
print("Bài 4: X(z) =", Xz_4)

#Bài 5
xn_5 = [2,1,-1]
Xz_5 = z_transform_sequence(xn_5)
print("Bài 5: X(z) =", Xz_5)