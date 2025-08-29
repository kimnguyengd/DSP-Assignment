# Bài tập Chương 6
# THIẾT KẾ BỘ LỌC PHI ĐỆ QUY (FIR)
	Do một số sinh viên chưa nắm rõ cách cài đặt và sử dụng thư viện nên tôi phải hướng dẫn lại.
	Cài đặt các thư viện, tại cửa sổ Terminal gõ cacs lệnh sau để cài đặt các thư viện
	pip install numpy scipy matplotlib
	Thiết lập chung cho các bài tập
	Trước tiên, chúng ta cần import các thư viện cần thiết. Đoạn code này sẽ được sử dụng cho tất cả các bài tập.
		import numpy as np
		import scipy.signal as signal
		import matplotlib.pyplot as plt
# Thiết lập matplotlib để hiển thị tiếng Việt
	plt.rcParams['font.family'] = 'DejaVu Sans'
	plt.rcParams['axes.unicode_minus'] = False
    
## Bài tập 6.1: Thiết kế bộ lọc Thông thấp bằng Phương pháp Cửa sổ Chữ nhật (Minh họa Hiệu ứng Gibbs)
## Mục tiêu: 
	Hiểu rõ bước cơ bản của phương pháp thiết kế Fourier là cắt ngắn đáp ứng xung lý tưởng và quan sát hiệu ứng Gibbs (Gibbs phenomenon) khi sử dụng cửa sổ chữ nhật (tức là không làm trơn).
    
## Giải thích:
	1. Chúng ta tính đáp ứng xung lý tưởng h_d[n] của bộ lọc thông thấp, đây là một hàm sinc có độ dài vô hạn.
	2. Chúng ta "cắt ngắn" nó bằng cách nhân với một cửa sổ chữ nhật (hàm boxcar). Đây là bước cơ bản nhất trong phương pháp Fourier.
	3. Khi vẽ đáp ứng tần số (biểu đồ dB), sinh viên sẽ thấy rõ:
		o Dải thông (Passband): Tương đối phẳng.
		o Dải chặn (Stopband): Có các gợn sóng (ripples) rất lớn không tắt dần. Gợn sóng gần tần số cắt nhất có biên độ khoảng -21 dB. Đây chính là hiệu ứng Gibbs.
		o Dải chuyển tiếp (Transition band): Có một độ dốc nhất định.

## Bài tập 6.2: 
	So sánh Cửa sổ Hamming và Blackman để cải thiện bộ lọc
## Mục tiêu: 
	Áp dụng các cửa sổ khác nhau (Hamming, Blackman) để giảm thiểu hiệu ứng Gibbs và so sánh ưu/nhược điểm của chúng như đã nêu trong tài liệu.
    
## Giải thích:
	1.	Chúng ta sử dụng cùng một đáp ứng xung lý tưởng h_d[n] như bài 1.
	2.	Lần này, chúng ta nhân h_d[n] với cửa sổ Hamming và Blackman.
	3.	Khi so sánh biểu đồ:
		o	Độ suy giảm dải chặn (Stopband attenuation): Cửa sổ Blackman có độ suy giảm lớn hơn nhiều (các gợn sóng nhỏ hơn đáng kể) so với Hamming.
		o	Dải chuyển tiếp (Transition band): Cửa sổ Blackman có dải chuyển tiếp rộng hơn so với Hamming.
		o	Điều này minh họa rõ ràng sự đánh đổi: để có độ gợn sóng trong dải chặn tốt hơn (Blackman), chúng ta phải chấp nhận một dải chuyển tiếp rộng hơn.

## Bài tập 6.3: 
	Thiết kế bộ lọc Thông cao (High-pass)

## Mục tiêu: 
	Áp dụng phương pháp cửa sổ để thiết kế một loại bộ lọc khác (thông cao) và hiểu cách tạo ra đáp ứng xung lý tưởng cho nó.
    
## Giải thích:
	1.	Đáp ứng xung lý tưởng của bộ lọc thông cao h_hp[n] có thể được tính bằng cách lấy đáp ứng của bộ lọc "all-pass" (chỉ là một xung delta[n]) trừ đi đáp ứng của bộ lọc thông thấp h_lp[n] có cùng tần số cắt.
	2.	Công thức trở thành: h_hp[n] = δ[n] - h_lp[n].
		o	Tại n=0, δ[0]=1, nên h_hp[0] = 1 - ωc/π.
		o	Tại n≠0, δ[n]=0, nên h_hp[n] = -sin(ωc*n)/(π*n).
	3.	Sau khi có h_d_hp[n], chúng ta nhân với một cửa sổ (ví dụ Hamming) và phân tích đáp ứng tần số như bình thường. Kết quả là một bộ lọc giữ lại các tần số cao và triệt tiêu các tần số thấp.

## Bài tập 6.4: 
	Thiết kế bộ lọc Thông dải (Band-pass)
## Mục tiêu: 
	Mở rộng kỹ thuật để thiết kế bộ lọc phức tạp hơn như bộ lọc thông dải, yêu cầu hai tần số cắt.
    
## Giải thích:
	1.	Bộ lọc thông dải lý tưởng có thể được tạo bằng cách lấy một bộ lọc thông thấp với tần số cắt cao (fc2) trừ đi một bộ lọc thông thấp khác với tần số cắt thấp (fc1).
	2.	Do đó, đáp ứng xung lý tưởng của nó là h_bp[n] = h_lp2[n] - h_lp1[n].
	3.	Chúng ta áp dụng công thức sinc cho cả hai thành phần và trừ chúng đi để có h_d_bp[n].
	4.	Nhân với một cửa sổ phù hợp (Blackman được chọn để có dải chặn "sạch") và vẽ kết quả. Biểu đồ sẽ cho thấy một dải tần số được giữ lại giữa fc1 và fc2.

## Bài tập 5: 
	Sử dụng cửa sổ Kaiser để kiểm soát sự đánh đổi
## Mục tiêu: 
	Khám phá cửa sổ Kaiser, một loại cửa sổ linh hoạt có tham số beta (β) cho phép người thiết kế kiểm soát trực tiếp sự đánh đổi giữa độ rộng dải chuyển tiếp và độ suy giảm dải chặn.
    
## Giải thích:
	1.	Cửa sổ Kaiser (signal.windows.kaiser) nhận một tham số beta.
	2.	Chúng ta tạo ba bộ lọc giống hệt nhau, chỉ khác ở giá trị beta của cửa sổ Kaiser.
	3.	Quan sát trên biểu đồ:
		o	Beta thấp (ví dụ: 2): Dải chuyển tiếp hẹp nhất, nhưng độ suy giảm dải chặn kém nhất (gợn sóng lớn nhất).
		o	Beta cao (ví dụ: 8): Dải chuyển tiếp rộng nhất, nhưng độ suy giảm dải chặn tốt nhất (gợn sóng rất nhỏ).
	4.	Bài tập này cho thấy sức mạnh của cửa sổ Kaiser: thay vì phải chọn giữa các cửa sổ cố định như Hamming hay Blackman, chúng ta có thể "tinh chỉnh" beta để đạt được sự cân bằng chính xác giữa hai yêu cầu thiết kế trái ngược nhau.
---