import numpy as np

# Định nghĩa hệ thống: Trung bình trượt 3 điểm (Moving Average)
# y[n] = (1/3) * (x[n] + x[n-1] + x[n-2])
def moving_average_system(x):
    # [1/3, 1/3, 1/3] là các hệ số của bộ lọc
    h = np.array([1/3, 1/3, 1/3])
    # Dùng mode='same' để giữ output cùng kích thước với input
    return np.convolve(x, h, mode='same')

# --- Chuẩn bị dữ liệu để kiểm tra ---
# Trục thời gian
n = np.arange(-10, 21)

# Hai tín hiệu đầu vào x1, x2
x1 = np.zeros_like(n, dtype=float)
x1[n == 0] = 3.0  # Một xung ở n=0

x2 = np.zeros_like(n, dtype=float)
x2[(n >= 5) & (n <= 10)] = 2.0 # Một xung chữ nhật

# Các hằng số a, b
a = 2.0
b = -0.5

# --- 1. Kiểm tra tính Tuyến tính ---
# Vế trái: T{a*x1 + b*x2}
input_combined = a * x1 + b * x2
lhs_linearity = moving_average_system(input_combined)

# Vế phải: a*T{x1} + b*T{x2}
output1 = moving_average_system(x1)
output2 = moving_average_system(x2)
rhs_linearity = a * output1 + b * output2

# So sánh
is_linear = np.allclose(lhs_linearity, rhs_linearity)
print("--- 1. Kiểm tra tính Tuyến tính ---")
print(f"Hệ thống có tuyến tính không? {'Có' if is_linear else 'Không'}")

# --- 2. Kiểm tra tính Bất biến theo thời gian ---
k = 5  # Dịch 5 mẫu

# Vế trái: T{x[n-k]}
x1_shifted = np.zeros_like(n, dtype=float)
x1_shifted[n == k] = 3.0
lhs_ti = moving_average_system(x1_shifted)

# Vế phải: y[n-k]
y1 = moving_average_system(x1)
rhs_ti = np.roll(y1, k)  # dịch vòng

is_time_invariant = np.allclose(lhs_ti, rhs_ti)
print("\n--- 2. Kiểm tra tính Bất biến theo thời gian ---")
print(f"Hệ thống có bất biến theo thời gian không? {'Có' if is_time_invariant else 'Không'}")