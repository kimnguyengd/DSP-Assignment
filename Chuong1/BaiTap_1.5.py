import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import buttord, butter, freqz

# --- Yêu cầu kỹ thuật ---
f_pass = 40.0  # Tần số cuối dải thông (Hz)
f_stop = 60.0  # Tần số đầu dải chặn (Hz)
g_pass = 1.0   # Độ gợn tối đa trong dải thông (dB)
g_stop = 40.0  # Độ suy giảm tối thiểu trong dải chặn (dB)

# --- Trường hợp 1: Lấy mẫu tới hạn ---
Fs1 = 200.0
nyquist1 = Fs1 / 2.0
wp1 = f_pass / nyquist1 # Tần số dải thông chuẩn hóa
ws1 = f_stop / nyquist1 # Tần số dải chặn chuẩn hóa

# Tìm bậc bộ lọc tối thiểu
N1, Wn1 = buttord(wp1, ws1, g_pass, g_stop)
# Thiết kế bộ lọc
b1, a1 = butter(N1, Wn1, btype='low')
# Tính đáp ứng tần số
w1, h1 = freqz(b1, a1, worN=2000)

# --- Trường hợp 2: Lấy mẫu quá mức ---
Fs2 = 400.0
nyquist2 = Fs2 / 2.0
wp2 = f_pass / nyquist2
ws2 = f_stop / nyquist2

# Tìm bậc bộ lọc tối thiểu
N2, Wn2 = buttord(wp2, ws2, g_pass, g_stop)
# Thiết kế bộ lọc
b2, a2 = butter(N2, Wn2, btype='low')
# Tính đáp ứng tần số
w2, h2 = freqz(b2, a2, worN=2000)

# --- In kết quả và Vẽ đồ thị ---
print(f"Trường hợp lấy mẫu tới hạn (Fs = {Fs1} Hz):")
print(f"  - Yêu cầu bậc bộ lọc: N = {N1}")
print("-" * 30)
print(f"Trường hợp lấy mẫu quá mức (Fs = {Fs2} Hz):")
print(f"  - Yêu cầu bậc bộ lọc: N = {N2}")

# Vẽ đồ thị
plt.figure(figsize=(12, 7))
# Đáp ứng của bộ lọc 1
plt.plot((w1/np.pi)*nyquist1, 20*np.log10(abs(h1)), 'b', label=f'Fs={Fs1}Hz, Bậc={N1}')
# Đáp ứng của bộ lọc 2
plt.plot((w2/np.pi)*nyquist2, 20*np.log10(abs(h2)), 'r', label=f'Fs={Fs2}Hz, Bậc={N2}')

plt.title('So sánh bộ lọc chống chồng phổ cho lấy mẫu tới hạn và quá mức')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Biên độ (dB)')
plt.grid(True, which='both', linestyle='--')
plt.legend()
plt.axvline(f_pass, color='g', linestyle='--', label=f'f_pass = {f_pass}Hz')
plt.axvline(f_stop, color='k', linestyle='--', label=f'f_stop = {f_stop}Hz')
plt.axhline(-g_stop, color='m', linestyle=':', label=f'-{g_stop}dB Stopband Attenuation')
plt.ylim(-80, 5)
plt.xlim(0, 100)
plt.legend()
plt.show()
