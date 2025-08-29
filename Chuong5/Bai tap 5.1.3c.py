import numpy as np  # Nhập thư viện NumPy để làm việc với mảng và các phép toán số học
import matplotlib.pyplot as plt  # Nhập thư viện Matplotlib để vẽ đồ thị

# 1. Tạo hai tín hiệu
N = 64  # Độ dài tín hiệu (số lượng mẫu)
x1 = np.zeros(N)  # Tạo một mảng toàn số 0 có độ dài N để chứa tín hiệu x1
x1[0:10] = 1  # Tạo một xung chữ nhật bằng cách gán giá trị 1 cho 10 phần tử đầu tiên của mảng x1

n = np.arange(N)  # Tạo một mảng các chỉ số từ 0 đến N-1 (0, 1, 2, ..., 63)
x2 = np.sin(2 * np.pi * 5 * n / N)  # Tạo một tín hiệu hình sin với tần số 5 chu kỳ trên N mẫu

# 2. Chọn các hằng số (số nhân)
a = 2 + 1j  # Số phức a (1j là đơn vị ảo trong Python)
b = 1 - 3j  # Số phức b

# 3. Tính tổ hợp tuyến tính của hai tín hiệu
x = a * x1 + b * x2  # Tạo tín hiệu x bằng cách kết hợp tuyến tính x1 và x2 với các hệ số a và b

# 4. Tính DFT (Biến đổi Fourier rời rạc) của các tín hiệu
X1 = np.fft.fft(x1)  # Tính DFT của tín hiệu x1
X2 = np.fft.fft(x2)  # Tính DFT của tín hiệu x2
X = np.fft.fft(x)  # Tính DFT của tín hiệu x (tổ hợp tuyến tính)

# 5. Tính tổ hợp tuyến tính của các DFT
Y = a * X1 + b * X2  # Tạo tín hiệu Y bằng cách kết hợp tuyến tính DFT của x1 và x2 (X1 và X2) với các hệ số a và b

# 6. So sánh X[k] và Y[k]
# Tính MSE (Sai số trung bình bình phương) để đánh giá sự khác biệt
mse = np.mean(np.abs(X - Y)**2)  # Tính MSE giữa X và Y
print(f"MSE between X[k] and Y[k]: {mse}")  # In ra giá trị MSE

# Vẽ đồ thị để so sánh trực quan
plt.figure(figsize=(12, 6))  # Tạo một hình vẽ lớn với kích thước 12x6 inch

# Vẽ đồ thị độ lớn (magnitude) của các tín hiệu
plt.subplot(2, 1, 1)  # Tạo một subplot ở vị trí (2 hàng, 1 cột, vị trí 1)
plt.plot(np.abs(X), label='DFT của tín hiệu kết hợp (X[k])')  # Vẽ độ lớn của X và đặt tên nhãn
plt.plot(np.abs(Y), label='Tổ hợp tuyến tính của các DFT (Y[k])')  # Vẽ độ lớn của Y và đặt tên nhãn
plt.title('So sánh độ lớn')  # Đặt tiêu đề cho subplot
plt.xlabel('Khoảng tần số (k)')  # Đặt nhãn cho trục x
plt.ylabel('Độ lớn')  # Đặt nhãn cho trục y
plt.legend()  # Hiển thị chú thích (nhãn)

# Vẽ đồ thị pha (phase) của các tín hiệu
plt.subplot(2, 1, 2)  # Tạo một subplot ở vị trí (2 hàng, 1 cột, vị trí 2)
plt.plot(np.angle(X), label='Pha của tín hiệu kết hợp (X[k])')  # Vẽ pha của X và đặt tên nhãn
plt.plot(np.angle(Y), label='Pha của tổ hợp tuyến tính của các DFT (Y[k])')  # Vẽ pha của Y và đặt tên nhãn
plt.title('So sánh pha')  # Đặt tiêu đề cho subplot
plt.xlabel('Khoảng tần số (k)')  # Đặt nhãn cho trục x
plt.ylabel('Pha (radian)')  # Đặt nhãn cho trục y
plt.legend()  # Hiển thị chú thích (nhãn)

plt.tight_layout()  # Điều chỉnh bố cục của các subplot để tránh chồng chéo
plt.show()  # Hiển thị đồ thị