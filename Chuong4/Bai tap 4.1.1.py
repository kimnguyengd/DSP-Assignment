import numpy as np
import matplotlib.pyplot as plt

# 1. Tạo tín hiệu vuông
N = 10
A = 1
n = np.arange(0, 5 * N)  # Tạo 3 chu kỳ để dễ quan sát
x = np.zeros_like(n)
x[n % N < N // 2] = A # Tạo xung vuông

# 2. Kiểm tra tính tuần hoàn
is_periodic = np.all(x[:N] == x[N:2*N])

print(f"Tín hiệu có tuần hoàn không?: {is_periodic}")

# 3. Vẽ đồ thị
plt.stem(n, x)
plt.xlabel('n')
plt.ylabel('x[n]')
plt.title('Tín hiệu vuông tuần hoàn')
plt.show()
