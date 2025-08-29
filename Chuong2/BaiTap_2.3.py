import numpy as np
# Định nghĩa hàm tính năng lượng
def calculate_energy(x):
    """Tính tổng năng lượng của một tín hiệu hữu hạn."""
    return np.sum(np.abs(x)**2)
# Định nghĩa hàm tính công suất trung bình
def calculate_power(x):
    """Tính công suất trung bình của một tín hiệu hữu hạn."""
    N = len(x)
    if N == 0:
        return 0
    return (1/N) * np.sum(np.abs(x)**2)
# 1. Tạo một tín hiệu năng lượng
# Hàm mũ suy giảm: x[n] = (0.9)^n cho n từ 0 đến 50
n_energy = np.arange(0, 51)
x_energy = 0.9**n_energy
# 2. Tạo một tín hiệu công suất
# Hàm sin tuần hoàn: x[n] = 2*cos(π/8 * n) cho n từ -100 đến 100
n_power = np.arange(-100, 101)
x_power = 2 * np.cos(np.pi/8 * n_power)

# 3. Tính toán và in kết quả
energy_of_energy_signal = calculate_energy(x_energy)
power_of_energy_signal = calculate_power(x_energy)
energy_of_power_signal = calculate_energy(x_power)
power_of_power_signal = calculate_power(x_power)
print("--- Phân tích Tín hiệu Năng lượng (Hàm mũ suy giảm) ---")
print(f"Năng lượng (Ex): {energy_of_energy_signal:.4f}")
print(f"Công suất (Px): {power_of_energy_signal:.4f}")
print("=> Kết luận: Năng lượng hữu hạn (< ∞), Công suất tiến tới 0 (khi N->∞). Đây là tín hiệu năng lượng.")
print("\n" + "="*50 + "\n")
print("--- Phân tích Tín hiệu Công suất (Hàm sin tuần hoàn) ---")
print(f"Năng lượng (Ex) trên đoạn [-100, 100]: {energy_of_power_signal:.4f}")
print(f"Công suất trung bình (Px) trên đoạn [-100, 100]: {power_of_power_signal:.4f}")
print("=> Kết luận: Năng lượng vô hạn (tăng mãi theo N), Công suất hữu hạn. Đây là tín hiệu công suất.")
# Lý thuyết: Công suất của x[n] = A*cos(ωn+φ) là P = A^2 / 2
# Với A=2, P_ly_thuyet = 2^2 / 2 = 2.
print(f"Công suất lý thuyết của tín hiệu sin: A^2/2 = 2^2/2 = {2**2/2}")
print("Giá trị tính toán xấp xỉ giá trị lý thuyết.")
