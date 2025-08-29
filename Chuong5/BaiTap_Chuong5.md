# Bài tập chương 5
# BIẾN ĐỔI FOURIER RỜI RẠC VÀ BIẾN ĐỔI FOURIER NHANH

#  Bài tập 5.1: 
Tính Biến đổi Fourier Rời rạc (DFT) và Biến đổi Ngược (IDFT)

# Mục tiêu:
	Hiểu và áp dụng công thức DFT và IDFT cơ bản (mục 5.1.2 trong tài liệu). Sử dụng thư viện numpy.fft để tính toán một cách hiệu quả và kiểm tra tính đúng đắn bằng cách biến đổi ngược để khôi phục tín hiệu gốc.
#Yêu cầu:
	1. Tạo một tín hiệu rời rạc đơn giản (ví dụ: tổng của hai sóng sin).
	2. Sử dụng numpy.fft.fft để tính DFT của tín hiệu.
	3. Vẽ phổ biên độ của tín hiệu.
	4. Sử dụng numpy.fft.ifft để tính IDFT từ kết quả DFT.
	5. So sánh tín hiệu đã khôi phục với tín hiệu gốc để xác nhận tính chính xác.
    
#Giải thích Code:
	• Tạo tín hiệu: Chúng ta tạo ra một tín hiệu x là tổng của hai sóng sin có tần số 50Hz và 120Hz.
	• Tính DFT: np.fft.fft(x) thực hiện Biến đổi Fourier nhanh (là một thuật toán hiệu quả để tính DFT).
	• Phổ biên độ: Kết quả của DFT là một mảng số phức. np.abs(X) tính biên độ của các thành phần tần số. Chúng ta nhân với 2/N để chuẩn hóa biên độ và chỉ vẽ nửa đầu của phổ vì tín hiệu vào là thực, phổ của nó sẽ đối xứng.
	• Tính IDFT: np.fft.ifft(X) thực hiện biến đổi ngược để lấy lại tín hiệu trong miền thời gian.
	• So sánh: np.allclose là cách tốt nhất để kiểm tra xem hai mảng số thực có gần bằng nhau không, tránh các vấn đề sai số dấu phẩy động. Kết quả True xác nhận IDFT đã khôi phục thành công tín hiệu gốc.

# Bài tập 5.2: 
	Kiểm chứng Tính chất Dịch thời gian (Time-Shifting) của DFT
# Mục tiêu:
	Minh họa và kiểm chứng tính chất dịch thời gian của DFT (mục 5.1.4). Cụ thể, nếu x[n] có DFT là X[k] thì x[n - n₀] có DFT là X[k] * e^(-j*2*pi*k*n₀/N).

# Yêu cầu:
	1. Tạo một tín hiệu x[n].
	2. Dịch tín hiệu này đi n₀ mẫu để tạo ra x_shifted[n]. Lưu ý dịch vòng (circular shift).
	3. Tính DFT của cả hai tín hiệu: X[k] và X_shifted[k].
	4. Tính X_predicted[k] = X[k] * e^(-j*2*pi*k*n₀/N).
	5. So sánh X_shifted[k] và X_predicted[k] để xác nhận tính chất.

    
# Giải thích Code:
	• Dịch vòng: np.roll là một hàm tiện lợi để thực hiện dịch vòng, đúng với bản chất của DFT.
	• Hệ số dịch pha: Chúng ta tạo ra mảng phase_shift_factor chính là e^(-j*2*pi*k*n₀/N) trong công thức.
	• So sánh: np.allclose lại được dùng để xác nhận rằng DFT của tín hiệu đã dịch thực sự bằng DFT của tín hiệu gốc nhân với hệ số dịch pha.
	• Trực quan hóa: Đồ thị cho thấy rõ rằng biên độ của phổ không thay đổi khi dịch thời gian, nhưng pha của phổ thì thay đổi một cách tuyến tính.

# Bài tập 5.3: Ảnh hưởng của Zero-Padding đến Phổ Tín hiệu
# Mục tiêu:
	Hiểu rõ mục đích và ảnh hưởng của kỹ thuật Zero-Padding (mục 5.1.5). Zero-padding không tạo ra thông tin mới nhưng làm mịn phổ DFT, giúp quan sát các đỉnh phổ rõ ràng hơn.
# Yêu cầu:
	1.	Tạo một tín hiệu gồm hai sóng sin có tần số rất gần nhau.
	2.	Tính và vẽ phổ DFT với số điểm N bằng độ dài tín hiệu.
	3.	Thêm một lượng lớn số 0 vào cuối tín hiệu (zero-padding).
	4.	Tính và vẽ lại phổ DFT với số điểm N' lớn hơn.
	5.	So sánh hai phổ để thấy sự khác biệt về "độ phân giải tần số" (thực chất là độ mịn).
#Giải thích Code:
	• Tín hiệu thử: Việc chọn hai tần số gần nhau (100 Hz và 105 Hz) rất quan trọng, vì nó làm nổi bật vấn đề phân giải.
	• Phổ không padding: Khi N=100, phổ DFT khá thô. Chúng ta có thể thấy hai đỉnh nhưng không rõ ràng.
	• Zero-Padding: np.pad là cách dễ dàng để thêm các số 0 vào cuối mảng.
	• Phổ có padding: Khi N được tăng lên 1024, phổ DFT trở nên mịn hơn rất nhiều. Các đỉnh ở 100 Hz và 105 Hz hiện ra sắc nét và rõ ràng. Điều này cho thấy zero-padding hoạt động như một phép nội suy trên phổ, giúp ta "nhìn" rõ hơn các chi tiết đã có sẵn.

# Bài tập 5.4: Ứng dụng FFT để Lọc tín hiệu
# Mục tiêu:
	Minh họa một ứng dụng thực tế của FFT/DFT: lọc tín hiệu trong miền tần số (mục 5.2.4). Nguyên tắc là: biến đổi tín hiệu sang miền tần số, loại bỏ các thành phần không mong muốn, sau đó biến đổi ngược lại miền thời gian.
# Yêu cầu:
	1. Tạo một tín hiệu gốc (sạch).
	2. Thêm nhiễu tần số cao vào tín hiệu để tạo tín hiệu bị nhiễu.
	3. Dùng FFT để chuyển tín hiệu nhiễu sang miền tần số.
	4. Thiết kế một bộ lọc thông thấp lý tưởng: giữ lại các tần số thấp và loại bỏ (đặt bằng 0) các tần số cao.
	5. Áp dụng bộ lọc bằng cách nhân phổ của tín hiệu với đáp ứng tần số của bộ lọc.
	6. Dùng IFFT để chuyển tín hiệu đã lọc về lại miền thời gian.
	7. Vẽ tín hiệu gốc, tín hiệu nhiễu, và tín hiệu đã lọc để so sánh.
    
# Giải thích Code:
	• Thiết kế bộ lọc: H = np.where(np.abs(freq) < cutoff_freq, 1, 0) là một cách đơn giản để tạo ra bộ lọc thông thấp lý tưởng. Nó tạo ra một mảng H có giá trị 1 tại những vị trí mà tần số nhỏ hơn cutoff_freq và 0 ở những vị trí khác.
	• Lọc: Phép lọc trong miền tần số đơn giản chỉ là phép nhân theo từng phần tử (X_noisy * H). Đây là một ưu điểm lớn so với tích chập trong miền thời gian.
	• Kết quả: Đồ thị cho thấy tín hiệu x_filtered đã loại bỏ được thành phần nhiễu tần số cao và gần giống với tín hiệu gốc x_clean. Phổ của tín hiệu đã lọc cũng cho thấy thành phần ở 250Hz đã bị triệt tiêu.

# Bài tập 5.5: Mô phỏng Logic Tìm Tần số Chủ đạo trên ESP32

# Mục tiêu:
	Mô phỏng lại bằng Python logic của đoạn code Arduino IDE (mục 5.3.2) để tìm tần số có biên độ lớn nhất trong một tín hiệu. Điều này giúp hiểu rõ các bước xử lý trong một ứng dụng nhúng thực tế.
# Yêu cầu:
	1.	Tạo một tín hiệu mẫu, giống như tín hiệu thu được từ ADC trên ESP32. Tín hiệu này nên có một tần số chủ đạo rõ rệt.
	2.	Thực hiện FFT trên tín hiệu.
	3.	Lặp qua nửa đầu của phổ kết quả (vì tín hiệu đầu vào là thực).
	4.	Tính toán biên độ (hoặc bình phương biên độ) cho mỗi thành phần tần số.
	5.	Tìm chỉ số k (max_index) tương ứng với biên độ lớn nhất.
	6.	Tính toán tần số tương ứng với max_index bằng công thức: f = max_index * fs / N.
	7.	In ra tần số chủ đạo tìm được.
    
# Giải thích Code:
	• Mô phỏng chính xác: Code Python này được cấu trúc để bám sát từng bước logic trong hàm loop() của ví dụ Arduino.
	• Bình phương biên độ: Trong code C++, việc tính Re*Re + Im*Im nhanh hơn tính sqrt(Re*Re + Im*Im). Vì chúng ta chỉ tìm giá trị lớn nhất, so sánh bình phương biên độ cũng cho kết quả tương tự như so sánh biên độ, nhưng hiệu quả hơn về mặt tính toán trên các vi điều khiển yếu. Code Python mô phỏng lại điều này.
	• Công thức tính tần số: Công thức frequency = max_index * fs / N là chìa khóa để chuyển từ chỉ số k của mảng DFT sang giá trị tần số vật lý (Hz). Nó cho thấy mỗi "bin" (ô) trong mảng kết quả FFT đại diện cho một khoảng tần số là fs / N.
