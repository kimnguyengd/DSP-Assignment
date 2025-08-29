# BÀI TẬP CHƯƠNG 1
## Bài tập 1: Lấy Mẫu Tín Hiệu Cơ Bản
## Chủ đề: Mục 1.1.1 - Giới thiệu về quá trình lấy mẫu.
## Mục tiêu: Hiểu cách một tín hiệu liên tục được biểu diễn bởi các điểm rời rạc sau khi lấy mẫu.
- Đề bài: Tạo một tín hiệu hình sin x(t) = sin(2 * pi * f * t) với tần số f = 5 Hz trong khoảng thời gian 1 giây.
	Thực hiện lấy mẫu tín hiệu này với hai tần số lấy mẫu khác nhau:
		1.	Fs1 = 100 Hz (lấy mẫu nhiều)
		2.	Fs2 = 20 Hz (lấy mẫu ít hơn, nhưng vẫn thỏa mãn Nyquist)
	Vẽ đồ thị tín hiệu gốc (liên tục) và các điểm lấy mẫu trên cùng một hệ trục cho mỗi trường hợp để so sánh.
# Hướng dẫn:
	1.	Sử dụng numpy để tạo các mảng thời gian và tín hiệu.
	2.	Để mô phỏng tín hiệu "liên tục", hãy tạo một mảng thời gian có rất nhiều điểm (ví dụ: tần số 1000 Hz).
	3.	Để tạo các điểm lấy mẫu, hãy tạo các mảng thời gian mới với bước nhảy T = 1/Fs.
	4.	Sử dụng matplotlib.pyplot.plot() để vẽ tín hiệu liên tục và matplotlib.pyplot.stem() để vẽ các điểm rời rạc.
    
	Nhận xét: Cả hai tần số lấy mẫu đều cao hơn tần số Nyquist (2 * 5Hz = 10Hz) nên đều có thể biểu diễn được tín hiệu gốc. Tuy nhiên, Fs = 100Hz cho ra một chuỗi điểm dày đặc, mô tả hình dạng sóng sin rõ ràng hơn so với Fs = 20Hz.

## Bài tập 2: Định Lý Nyquist và Hiện Tượng Chồng Phổ (Aliasing)
## Chủ đề: Mục 1.1.2 & 1.2.1 - Định lý Nyquist-Shannon và khái niệm chồng phổ.
## Mục tiêu: Minh họa hiện tượng chồng phổ xảy ra khi vi phạm định lý Nyquist.
- Đề bài:
	Cho một tín hiệu x(t) là tổng của hai tín hiệu sin: x(t) = sin(2*pi*f1*t) + 0.5*sin(2*pi*f2*t) với f1 = 20 Hz và f2 = 80 Hz.
	Tần số cao nhất của tín hiệu là f_max = 80 Hz. Do đó, tần số Nyquist là f_N = 2 * f_max = 160 Hz.
		1.	Lấy mẫu tín hiệu với Fs = 200 Hz (thỏa mãn Fs > f_N).
		2.	Lấy mẫu tín hiệu với Fs = 100 Hz (vi phạm Fs < f_N).
	Với mỗi trường hợp, hãy tính và vẽ phổ tần số (sử dụng FFT) của tín hiệu đã lấy mẫu để quan sát.
# Hướng dẫn:
	1.	Tạo tín hiệu tổng hợp.
	2.	Lấy mẫu tín hiệu ở hai tần số Fs.
	3.	Sử dụng scipy.fft.fft để tính Biến đổi Fourier Nhanh và scipy.fft.fftfreq để lấy các tần số tương ứng.
	4.	Vẽ biên độ của phổ. Chú ý rằng phổ sẽ đối xứng, ta chỉ cần quan sát nửa dương.
	5.	Quan sát tần số "ảo" xuất hiện trong trường hợp chồng phổ. Tần số ảo f_alias = |f_original - k*Fs|. Ở đây, |80 - 100| = 20 Hz.
    
#Nhận xét:
	• Trường hợp 1 (Fs=200Hz): Phổ tín hiệu có hai đỉnh rõ rệt tại 20 Hz và 80 Hz, đúng như tín hiệu gốc.
	• Trường hợp 2 (Fs=100Hz): Tần số lấy mẫu không đủ cao. Thành phần 20 Hz vẫn được giữ nguyên. Tuy nhiên, thành phần 80 Hz đã bị "gấp" xuống và xuất hiện như một thành phần có tần số |80 - 100| = 20 Hz. Kết quả là phổ chỉ có một đỉnh tại 20 Hz với biên độ lớn hơn, gây mất mát thông tin và sai lệch tín hiệu.

## Bài tập 3: Bộ Lọc Chống Chồng Phổ (Anti-Aliasing Filter)
## Chủ đề: Mục 1.3 - Bộ tiền lọc chống chồng phổ.
## Mục tiêu: Hiểu vai trò và cách sử dụng một bộ lọc thông thấp để ngăn chặn hiện tượng chồng phổ.
- Đề bài:
	Sử dụng lại tín hiệu từ Bài tập 2 (f1=20Hz, f2=80Hz) và tần số lấy mẫu không đủ cao Fs = 100 Hz.
## Mục tiêu của chúng ta là chỉ giữ lại thông tin dưới 50 Hz. Trước khi lấy mẫu, hãy thiết kế và áp dụng một bộ lọc thông thấp (Butterworth) để loại bỏ thành phần tần số 80 Hz.
	1.	Thiết kế bộ lọc Butterworth thông thấp với tần số cắt (cutoff) là 45 Hz.
	2.	Áp dụng bộ lọc này lên tín hiệu "liên tục" gốc.
	3.	Lấy mẫu tín hiệu đã được lọc với Fs = 100 Hz.
	4.	Vẽ phổ của tín hiệu cuối cùng và so sánh với kết quả bị chồng phổ ở Bài tập 2.
##Hướng dẫn:
	1.	Tạo tín hiệu "liên tục" với tần số rất cao (ví dụ 1000 Hz) để việc lọc được chính xác.
	2.	Sử dụng scipy.signal.butter để thiết kế bộ lọc. Hàm này trả về các hệ số của bộ lọc (b, a).
	3.	Sử dụng scipy.signal.lfilter để áp dụng bộ lọc lên tín hiệu.
	4.	Lấy mẫu tín hiệu đã lọc.
	5.	Tính và vẽ phổ như Bài tập 2.
    
## Nhận xét: Đồ thị phổ cho thấy thành phần 80 Hz đã bị bộ lọc loại bỏ gần như hoàn toàn. Do đó, khi lấy mẫu với Fs = 100 Hz, không còn thành phần tần số cao nào để gây ra hiện tượng chồng phổ. Phổ cuối cùng chỉ còn lại đỉnh ở 20 Hz, bảo toàn được thông tin mà chúng ta mong muốn.

## Bài tập 4: Khôi Phục Tín Hiệu (Reconstruction)
## Chủ đề: Mục 1.5.1 - Các phương pháp khôi phục.
## Mục tiêu: So sánh các phương pháp khôi phục tín hiệu đơn giản từ các điểm lấy mẫu.
- Đề bài:
	Cho một tín hiệu sin f = 3 Hz.
		1.	Lấy mẫu tín hiệu với Fs = 20 Hz.
		2.	Từ các điểm mẫu, khôi phục lại tín hiệu bằng hai phương pháp:
			o	Giữ bậc không (Zero-Order Hold - ZOH).
			o	Nội suy tuyến tính (Linear Interpolation).
		3.	Vẽ tín hiệu gốc, các điểm lấy mẫu, và hai tín hiệu được khôi phục trên cùng một đồ thị để so sánh chất lượng.
## Hướng dẫn:
	1.	Thực hiện lấy mẫu như các bài trước.
	2.	ZOH: Phương pháp này giữ nguyên giá trị của một mẫu cho đến khi mẫu tiếp theo xuất hiện. Hàm matplotlib.pyplot.step(..., where='post') rất phù hợp để vẽ ZOH.
	3.	Nội suy tuyến tính: Phương pháp này nối các điểm mẫu bằng các đoạn thẳng. matplotlib.pyplot.plot() với marker và line style sẽ tự động làm điều này.
	4.	Vẽ tất cả trên cùng một hệ trục với legend rõ ràng.
Bài giải và Code Python:
    
## Nhận xét:
	• ZOH (đường màu đỏ) tạo ra tín hiệu dạng bậc thang, có độ trễ và không mượt.
	• Nội suy tuyến tính (đường màu xanh lá) mượt hơn ZOH nhưng vẫn bị "gãy khúc" tại các điểm lấy mẫu.
	• Cả hai phương pháp đều là các phép xấp xỉ đơn giản. Để khôi phục tín hiệu một cách lý tưởng, cần sử dụng một bộ lọc thông thấp lý tưởng (nội suy sinc), vốn phức tạp hơn trong thực tế.

## Bài tập 5: Lợi Ích của Lấy Mẫu Quá Mức (Oversampling)
## Chủ đề: Mục 1.4 - Lấy mẫu quá mức.
## Mục tiêu: Hiểu rằng việc lấy mẫu ở tần số cao hơn nhiều so với yêu cầu của Nyquist giúp đơn giản hóa thiết kế bộ lọc chống chồng phổ.
- Đề bài:
	Giả sử một tín hiệu có các thành phần hữu ích lên đến f_pass = 40 Hz và có nhiễu ở f_stop = 60 Hz. Chúng ta cần thiết kế bộ lọc chống chồng phổ để loại bỏ nhiễu trước khi lấy mẫu.
	So sánh yêu cầu về bộ lọc trong hai trường hợp:
		1.	Lấy mẫu tới hạn: Fs = 100 Hz. Tần số Nyquist là 50 Hz. Vùng chuyển tiếp của bộ lọc rất hẹp (từ 40 Hz đến 50 Hz).
		2.	Lấy mẫu quá mức (Oversampling): Fs = 400 Hz. Tần số Nyquist là 200 Hz. Vùng chuyển tiếp của bộ lọc rộng hơn nhiều (từ 40 Hz đến 200 Hz).
	Thiết kế bộ lọc Butterworth cho cả hai trường hợp sao cho nó có độ suy giảm ít nhất 40dB tại f_stop. So sánh bậc (độ phức tạp) của hai bộ lọc này và vẽ đáp ứng tần số của chúng.
## Hướng dẫn:
	1.	Sử dụng scipy.signal.buttord để tìm bậc bộ lọc tối thiểu và tần số cắt tự nhiên cần thiết để đáp ứng yêu cầu.
	2.	Sử dụng scipy.signal.butter để tạo các hệ số của bộ lọc với bậc đã tìm được.
	3.	Sử dụng scipy.signal.freqz để tính đáp ứng tần số của hai bộ lọc.
	4.	Vẽ đáp ứng tần số (theo dB) và so sánh.
Bài giải và Code Python:
    
## Nhận xét:
	•	Kết quả: Chương trình sẽ in ra bậc bộ lọc cần thiết cho mỗi trường hợp. Rõ ràng, bậc N1 (lấy mẫu tới hạn) sẽ lớn hơn rất nhiều so với N2 (lấy mẫu quá mức). Ví dụ, N1 có thể là 7 trong khi N2 chỉ là 3.
	•	Đồ thị: Đồ thị đáp ứng tần số cho thấy bộ lọc của trường hợp 1 (màu xanh) có độ dốc (roll-off) rất lớn để đi từ dải thông sang dải chặn trong một khoảng tần số hẹp. Ngược lại, bộ lọc của trường hợp 2 (màu đỏ) có độ dốc thoải hơn nhiều.
	•	Kết luận: Lấy mẫu quá mức cho phép sử dụng một bộ lọc chống chồng phổ có bậc thấp hơn, đơn giản hơn và rẻ hơn để triển khai trong phần cứng, đây chính là lợi ích lớn nhất của nó.
---