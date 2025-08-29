import numpy as np
import time
import matplotlib.pyplot as plt

def dft(x):
    """Tính DFT chậm O(N^2) để so sánh với FFT."""
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    return X

if __name__ == "__main__":
    # Các kích thước tín hiệu sẽ thử nghiệm
    signal_sizes = [64, 128, 256, 512, 1024, 2048]

    # Lưu trữ thời gian tính toán
    dft_times = []
    fft_times = []

    rng = np.random.default_rng()

    for N in signal_sizes:
        # Tạo tín hiệu ngẫu nhiên
        x = rng.random(N)

        # Tính DFT và đo thời gian
        start_time = time.perf_counter()
        dft(x)  # dùng hàm DFT tự viết
        dft_time = time.perf_counter() - start_time
        dft_times.append(dft_time)

        # Tính FFT và đo thời gian
        start_time = time.perf_counter()
        np.fft.fft(x)
        fft_time = time.perf_counter() - start_time
        fft_times.append(fft_time)

    # Vẽ đồ thị so sánh
    plt.figure(figsize=(10, 6))
    plt.plot(signal_sizes, dft_times, marker='o', label='DFT (O(N^2))')
    plt.plot(signal_sizes, fft_times, marker='o', label='FFT (O(N log N))')
    plt.xlabel('Kích thước tín hiệu (N)')
    plt.ylabel('Thời gian tính toán (giây)')
    plt.title('So sánh thời gian tính toán DFT và FFT')
    plt.grid(True)
    plt.legend()
    plt.yscale('log')  # Thang log để thấy rõ sự khác biệt
    plt.tight_layout()
    plt.show()
