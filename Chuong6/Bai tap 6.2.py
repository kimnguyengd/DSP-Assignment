import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import windows, freqz, firwin

# Thông số kỹ thuật
fs = 8000  # Tần số lấy mẫu (Hz)
fc = 1000  # Tần số cắt (Hz)
attenuation = 60  # Độ suy giảm tối thiểu (dB)

# Tính toán các tham số cho cửa sổ Kaiser
def kaiser_params(attenuation):
    A = attenuation
    if A > 50:
        beta = 0.1102 * (A - 8.7)
    elif A >= 21:
        beta = 0.5842 * (A - 21)**0.4 + 0.07886 * (A - 21)
    else:
        beta = 0  # Approximation, but Kaiser window is not very useful for low attenuation
    return beta

beta = kaiser_params(attenuation)

# Ước tính độ dài bộ lọc
transition_width = 500  # Hz
N = int(np.ceil((fs / transition_width) * (attenuation / 22)))
if N % 2 == 0:
    N += 1 # Ensure odd length

# Thiết kế bộ lọc thông cao sử dụng cửa sổ Kaiser
h = firwin(N, fc, fs=fs, window=('kaiser', beta), pass_zero=False)

# Tính đáp ứng tần số
w, H = freqz(h, a=1, worN=512)

# Vẽ đáp ứng tần số
plt.figure(figsize=(10, 6))
plt.plot(w * fs / (2 * np.pi), 20 * np.log10(np.abs(H)))
plt.title('Đáp ứng tần số của bộ lọc thông cao (Kaiser)')
plt.xlabel('Tần số (Hz)')
plt.ylabel('Biên độ (dB)')
plt.xlim(0, fs / 2)
plt.ylim(-100, 5)
plt.grid(True)
plt.show()
