# BÀI TẬP CHƯƠNG 2: 
# TÍN HIỆU VÀ HỆ THỐNG RỜI RẠC THỜI GIAN
- Mỗi bài tập sẽ có:
	• Mục tiêu: Giải thích khái niệm sẽ được minh họa.
	• Tham chiếu: Liên kết đến mục tương ứng trong tài liệu của sinh viên.
	• Code Python: Đoạn mã nguồn có chú thích chi tiết bằng tiếng Việt.
	• Kết quả: Mô tả đầu ra hoặc biểu đồ và ý nghĩa của nó.
- Để chạy các đoạn code này, sinh viên cần cài đặt các thư viện numpy và matplotlib:
	gõ lệnh:
			pip install numpy matplotlib

## Bài tập 2.1: Tạo và Biểu diễn các Tín hiệu Rời rạc Cơ bản
## Mục tiêu: Minh họa cách tạo và vẽ đồ thị các dạng tín hiệu cơ bản được mô tả trong chương, giúp hình dung rõ hơn về đặc điểm của từng loại tín hiệu.
## Tham chiếu: Mục 2.1.2 Các dạng tín hiệu cơ bản.

Code Python: Trong thư mục

    
## Kết quả: Chương trình sẽ hiển thị một cửa sổ với 5 đồ thị, mỗi đồ thị biểu diễn một dạng tín hiệu cơ bản. Ta có thể quan sát trực quan hình dạng của xung, bước nhảy, sự suy giảm của hàm mũ, tính tuần hoàn của hàm sin và độ rộng của xung chữ nhật.

## Bài tập 2.2: Các Phép toán trên Tín hiệu
## Mục tiêu: Minh họa các phép toán cơ bản như cộng, nhân với hằng số và dịch thời gian trên tín hiệu rời rạc.
## Tham chiếu: Mục 2.1.3 Các phép toán trên tín hiệu.

Code Python: Trong thư mục
    
## Kết quả: Đồ thị cho thấy kết quả của các phép toán. Phép cộng tạo ra một tín hiệu mới là tổng biên độ tại mỗi điểm n. Phép nhân làm thay đổi biên độ của tín hiệu gốc. Phép dịch thời gian giữ nguyên hình dạng tín hiệu nhưng dịch chuyển nó sang phải trên trục thời gian.

## Bài tập 2.3: Tính Năng lượng và Công suất Tín hiệu
## Mục tiêu: Viết hàm để tính năng lượng và công suất của tín hiệu, sau đó áp dụng để phân biệt giữa tín hiệu năng lượng và tín hiệu công suất.
## Tham chiếu: Mục 2.2 Tín hiệu năng lượng, công suất.
Code Python: Trong thu mục
## Kết quả:
	• Đối với tín hiệu mũ suy giảm, kết quả cho thấy năng lượng là một số hữu hạn, trong khi công suất (trung bình trên một đoạn hữu hạn) nhỏ và sẽ tiến về 0 khi độ dài tín hiệu tăng. Đây là đặc điểm của tín hiệu năng lượng.
	• Đối với tín hiệu sin, năng lượng tính trên đoạn lớn sẽ rất lớn (và tiến đến vô cùng nếu đoạn dài vô tận), nhưng công suất trung bình hội tụ về một giá trị hữu hạn (xấp xỉ 2, khớp với lý thuyết A²/2). Đây là đặc điểm của tín hiệu công suất.

## Bài tập 2.4: Kiểm tra Tính chất của Hệ thống (Tuyến tính & Bất biến thời gian)
## Mục tiêu: Định nghĩa một hệ thống rời rạc đơn giản dưới dạng hàm Python và kiểm tra hai thuộc tính quan trọng: tuyến tính (superposition) và bất biến theo thời gian.
## Tham chiếu: Mục 2.4.1 Hệ thống tuyến tính & 2.4.2 Hệ thống bất biến theo thời gian.
Code Python: Trong thư mục
    
##Kết quả:
	• Chương trình sẽ kiểm tra và in ra kết luận. Đối với hệ thống trung bình trượt, cả hai bài kiểm tra đều cho kết quả là "Có".
	• Tuyến tính: Điều này chứng tỏ hệ thống tuân thủ nguyên lý chồng chập.
	• Bất biến thời gian: Điều này cho thấy đáp ứng của hệ thống không phụ thuộc vào thời điểm tín hiệu đầu vào được áp dụng, mà chỉ phụ thuộc vào hình dạng của tín hiệu đó.

## Bài tập 2.5: 
Tìm Đáp ứng xung và Đáp ứng bước (Convolution)
## Mục tiêu: Minh họa mối quan hệ cốt lõi trong hệ thống LTI (Tuyến tính, Bất biến thời gian): đầu ra y[n] là kết quả của phép chập (convolution) giữa đầu vào x[n] và đáp ứng xung của hệ thống h[n]. Chúng ta cũng sẽ tìm đáp ứng bước từ đáp ứng xung.
## Tham chiếu: 
Mục 2.5 Đáp ứng xung, đáp ứng bước.
Code Python: Trong thư mục
    
## Kết quả:
	• Đồ thị cho thấy h[n] là đáp ứng đặc trưng của hệ thống.
	• Khi tín hiệu đầu vào x[n] đi qua hệ thống, đầu ra y[n] được tạo ra. Hình dạng của y[n] là sự "trải" hoặc "làm mờ" của x[n] bởi h[n]. Đây chính là bản chất của phép chập.
	• Đồ thị đáp ứng bước s[n] cho thấy hệ thống phản ứng như thế nào với một tín hiệu bật lên và giữ nguyên. s[n] bắt đầu từ 0 và tăng dần đến một giá trị ổn định, thể hiện quá trình "nạp" của hệ thống. Đây là một khái niệm rất quan trọng trong phân tích hệ thống điều khiển.

