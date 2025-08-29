import numpy as np
from scipy import signal
import matplotlib.pyplot as plt

# 1. Định nghĩa thông số kỹ thuật của bộ lọc
Fs = 48000  # Tần số lấy mẫu
Fc = 8000   # Tần số cắt
Fstop = 12000 # Tần số chặn
Rp = 1       # Ripple dải thông (dB)
Rs = 60      # Suy hao dải chặn (dB)

# 2. Chuẩn hóa tần số
f_pass = Fc / (Fs / 2)  # Chuẩn hóa tần số cắt
f_stop = Fstop / (Fs / 2) # Chuẩn hóa tần số chặn

# 3. Tính trọng số
# Trọng số được chọn để đạt được yêu cầu về ripple và suy hao
wp = 10**(Rp/20)  # Chuyển dB sang hệ số
ws = 10**(-Rs/20) # Chuyển dB sang hệ số
weight = wp/ws # Tỷ lệ trọng số giữa dải chặn và dải thông

# 4. Xác định băng tần và đáp ứng mong muốn
bands = [0, f_pass, f_stop, 1]  # Sử dụng tần số chuẩn hóa!
desired = [1, 0]

# 5. Ước tính bậc bộ lọc (sử dụng quy tắc kinh nghiệm)
N = int(3.1 / (f_stop - f_pass))  # Một cách ước tính bậc (có thể cần điều chỉnh)

# Đảm bảo bậc là số lẻ (đối với bộ lọc FIR loại 1, pha tuyến tính)
if N % 2 == 0:
    N += 1

print(f"Bậc bộ lọc ước tính ban đầu: {N}")

# 6. Thiết kế bộ lọc và kiểm tra (lặp để tìm bậc phù hợp)
max_dev_pass = wp - 1  # Độ lệch tối đa cho phép trong dải thông (tuyến tính)
min_att_stop = ws       # Độ suy giảm tối thiểu yêu cầu trong dải chặn (tuyến tính)
N_max = 200  # Giới hạn trên cho bậc bộ lọc (để tránh vòng lặp vô hạn)

while N < N_max:
    taps = signal.remez(N, bands, desired, weight=weight, fs=Fs)

    # Phân tích đáp ứng tần số
    w, h = signal.freqz(taps, worN=8192, fs=Fs)
    freq = w * (Fs / (2 * np.pi)) # tần số trong freqz là radian/sample

    # Xác định độ lệch trong dải thông và độ suy giảm trong dải chặn
    passband_indices = np.where(freq <= Fc)
    stopband_indices = np.where(freq >= Fstop)

    magnitude_linear = np.abs(h)
    max_passband_dev = np.max(np.abs(magnitude_linear[passband_indices] - 1))
    min_stopband_att = np.min(np.abs(magnitude_linear[stopband_indices]))

    print(f"Bậc: {N}, Độ lệch dải thông: {max_passband_dev:.4f}, Suy hao dải chặn: {min_stopband_att:.4f}")

    if max_passband_dev <= max_dev_pass and min_stopband_att >= min_att_stop:
        print(f"Đã tìm thấy bậc bộ lọc phù hợp: {N}")
        break  # Đã tìm thấy bậc phù hợp

    N += 2  # Tăng bậc (luôn là số lẻ)

if N >= N_max:
    print("Không tìm thấy bậc bộ lọc phù hợp trong giới hạn cho phép.  Điều chỉnh thông số hoặc tăng N_max.")
    exit()


# 7. Phân tích và hiển thị kết quả (sử dụng N cuối cùng đã tìm được)
w, h = signal.freqz(taps, worN=8192)
freq = w * (Fs / (2 * np.pi))

# Chuyển đáp ứng sang dB
magnitude = 20 * np.log10(np.abs(h))
phase = np.angle(h)

# Vẽ đáp ứng tần số
plt.figure(figsize=(12, 6))
plt.subplot(2, 1, 1)
plt.plot(freq, magnitude)
plt.title('Đáp ứng tần số')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Độ lớn (dB)')
plt.grid(True)
plt.axvline(Fc, color='red', linestyle='--', label='Fc')
plt.axvline(Fstop, color='green', linestyle='--', label='Fstop')
plt.legend()

# Vẽ đáp ứng pha
plt.subplot(2, 1, 2)
plt.plot(freq, phase)
plt.title('Đáp ứng pha')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Pha (radian)')
plt.grid(True)

plt.tight_layout()
plt.show()

# Vẽ đáp ứng xung
plt.figure(figsize=(12, 4))
plt.stem(taps)
plt.title('Đáp ứng xung')
plt.xlabel('Mẫu')
plt.ylabel('Biên độ')
plt.grid(True)
plt.show()