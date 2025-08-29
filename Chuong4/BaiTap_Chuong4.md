# Bài tập chương 4: Phân tích tín hiệu trong miền tần số
## Bài tập và Code Python mẫu:
## 4.1 Chuỗi Fourier rời rạc thời gian (DTFS)

# Bài tập 4.1.1/4.1.2: 

Tạo và kiểm tra tín hiệu tuần hoàn
	1. Tạo tín hiệu vuông rời rạc thời gian với chu kỳ N = 10 và biên độ A = 1.
	2. Kiểm tra tính tuần hoàn của tín hiệu bằng cách kiểm tra x[n] == x[n + N].
	3. Vẽ tín hiệu tuần hoàn trên đồ thị.
    
# Bài tập 4.1.3: Kiểm chứng tính chất DTFS
	1. Tạo hai tín hiệu tuần hoàn x1[n] và x2[n] với chu kỳ N=10.
	2. Tính DTFS của x1[n], x2[n], và x3[n] = 2x1[n] + 3x2[n].
	3. Kiểm chứng tính tuyến tính của DTFS: X3[k] = 2X1[k] + 3X2[k]
    
# 4.2 Biến đổi Fourier rời rạc thời gian (DTFT)

## Bài tập 4.2.1: Tính và vẽ DTFT
	1. Tạo tín hiệu chữ nhật có độ dài L = 21, x[n]=1 với -10 <= n <= 10 và 0 nếu n ngoài khoảng đó.
	2. Tính gần đúng DTFT của tín hiệu trong miền tần số [-π, π].
	3. Vẽ đồ thị biên độ và pha của DTFT theo tần số.
## Bài tập 4.2.2: So sánh DTFT và DTFS
	1. Tạo một tín hiệu tuần hoàn sin x[n] = sin(2pi0.1*n) với chu kỳ N=10.
	2. Tính DTFS của tín hiệu này và vẽ phổ biên độ.
	3. Cắt một đoạn của tín hiệu tuần hoàn này (ví dụ lấy 2 chu kỳ), sau đó tính DTFT gần đúng và vẽ phổ biên độ.
	4. So sánh kết quả của phổ DTFS và DTFT.
    
## Bài tập 4.2.3: Kiểm chứng tính chất DTFT
	1. Tạo tín hiệu x[n], và dịch tín hiệu này đi 5 mẫu.
	2. Tính DTFT của x[n] và DTFT của x[n-5]
	3. Kiểm chứng tính chất dịch thời gian của DTFT

#4.3 Đáp ứng tần số của hệ thống LTI

## Bài tập 4.3.1: Tính đáp ứng tần số
	1. Cho hệ thống LTI có đáp ứng xung h[n] = [1, 0.5, 0.25].
	2. Tính đáp ứng tần số H(e^(jω)) của hệ thống này.
	3. Vẽ đồ thị biên độ và pha của đáp ứng tần số.
    
## Bài tập 4.3.2: Đáp ứng tần số từ hàm truyền
	1. Cho hệ thống có phương trình sai phân y[n] = 0.5y[n-1] + x[n]
	2. Tìm hàm truyền H(z) của hệ thống.
	3. Tìm đáp ứng tần số H(e^jw) từ H(z).
	4. Vẽ đồ thị biên độ và pha của đáp ứng tần số.
    
## Bài tập 4.3.3: Phân tích đáp ứng tần số của bộ lọc
	1. Tạo một bộ lọc FIR trung bình trượt 5 mẫu, h[n] = [1/5, 1/5, 1/5, 1/5, 1/5].
	2. Tính đáp ứng tần số của bộ lọc.
	3. Vẽ đồ thị biên độ và pha của đáp ứng tần số.
	4. Phân tích đặc tính của bộ lọc (băng thông thông, băng thông chặn).
    
## Lưu ý:
	• Các bài tập trên là các ví dụ cơ bản, sinh viên có thể tùy chỉnh các tham số và tín hiệu để thực hành thêm.
	• Chú thích đầy đủ trong code sẽ giúp sinh viên hiểu rõ các bước thực hiện.
	• Nên tự thay đổi giá trị các tham số để kiểm tra và hiểu rõ hơn kết quả thu được.
## Kết luận:
Với các bài tập và code mẫu chi tiết này, sinh viên có thể tự thực hành và củng cố kiến thức về phân tích tín hiệu trong miền tần số một cách hiệu quả. Đừng ngần ngại thử nghiệm và khám phá thêm các khía cạnh khác nhau của các công cụ biến đổi Fourier.

