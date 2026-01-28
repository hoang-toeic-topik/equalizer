Chủ đề: 
Thiết kế bộ cân bằng số (equalizer) cho âm thanh và phân loại dòng nhạc
Kịch bản:
Xây dựng ứng dụng (app hoặc mobile apps, hoặc web apps) để cân bằng âm thanh (bộ equalizer).


Dataset để trainning: https://drive.google.com/drive/folders/1sXTT3df9ylSe7X5OxDFiT0TAposE7WzW?usp=sharing 
Sản phẩm đầu ra: 
Báo cáo trình bày trên file word thuyết minh sản phẩm do nhóm thực hiện. 
Slide trình bày. 
Mã nguồn chương trình thực hiện: 
Phần thực hiện xử lý tín hiệu số được viết bằng python.
Phần phân loại dòng nhạc  
Các thành phần khác như GUI, Web, v.v… có thể viết bằng các ngôn ngữ khác.    
   
Yêu cầu của báo cáo thuyết minh:
Báo cáo thuyết minh bao gồm (15 trang - cỡ chữ 12pts): 
Tóm tắt báo cáo (1/4 trang):
Nêu tóm tắt bối cảnh
Kết quả đạt được
Kết quả chưa đạt được
Tỷ lệ đóng góp của từng thành viên, vai trò của từng thành viên trong nhóm
Giới thiệu:
Lựa chọn và định hướng thiết kế của nhóm
Giới thiệu về các chỉ tiêu kỹ thuật mà nhóm mong muốn hướng đến
Ví dụ:
Hướng đến ứng dụng realtime, có khả năng mở rộng đến phiên bản nhúng đến phần cứng
Hoặc chỉ dừng ở thử nghiệm trên máy tính 
Môi trường hoạt động: 
Mở và chơi nhạc từ file .wav hoặc .mp3 trên máy tính
Có thể cân bằng âm thanh thu từ soundcard ra thẳng speaker
hoặc chỉ dừng ở các tín hiệu mô phỏng
Có giao diện người dùng:
Các slider điều chỉnh độ lợi của từng bands
Có dropbox lựa chọn các phương pháp lọc khác nhau
Có visualize các âm thanh nhảy theo cường độ đầu vào.
v.v….
Tính năng phân loại âm nhạc, độ tin cậy kèm theo, lựa chọn giải thuật
Cơ sở lý thuyết;
Nêu cơ sở lý thuyết của phương pháp lọc mà nhóm lựa chọn (FIR, IIR, hay FFT). 
Ví dụ: nếu dùng FIR thì dùng cửa sổ gì, chọn bao nhiêu hệ số trong bộ lọc FIR, tần số lấy mẫu được chọn là bao nhiêu, số bit được encode là bao nhiêu, …. 
Nhóm chia ra bao nhiêu băng, phương pháp chia, …. 
Cơ sở lý thuyết của sử dụng Machine Learning
Thiết kế:
Thiết kế bộ lọc cho các băng
Thiết kế GUI
Tổ chức chương trình
Phương pháp test ứng dụng:
Test module lõi (lọc âm thanh)
Test các module khác 
Kết quả thực hiện:
Show và giải thích các đoạn code thực hiện module lõi 
Show kết quả test được module lõi (chụp hình, giải thích)
Biện luận kết quả đạt được, không đạt được. 
Phản ánh kết quả của phần công việc của cá nhân được nhóm giao:
Kết luận:
Yêu cầu chương trình đầu ra
Ngôn ngữ: 
Phần xử lý tín hiệu số được viết bằng Python *.py hoặc *.ipynb
Các phần khác như 
Module: 
Module lõi: Lọc số
Chọn 1 trong 3 phương pháp lọc: FIR, IIR, FFT
Tính năng: 
Xử lý equalizer trên file audio: bắt buộc 
Xử lý realtime tín hiệu audio với giải pháp phù hợp: điểm cộng
Thể hiện được dạng sóng thời gian của tín hiệu (waveform) chưa cân bằng, đã cân bằng : bắt buộc
Thể hiện được phổ tín hiệu của tín hiệu ra và tín hiệu vào: điểm cộng
Có GUI: điểm cộng 
		Module Machine learning xử lý phần nhận dạng âm thanh. 
Phương pháp chấm điểm
Mã nguồn chương trình: chiếm 60% tổng điểm
Báo cáo thuyết minh (tối đa 25 trang): 40%, 
Báo cáo theo nhóm. 
Tham khảo 
Mã nguồn một bộ equalizer
https://drive.google.com/drive/folders/1MkwDOhkN9KBYBuBI3aitL4iznpyVcpg6?usp=sharing 
https://github.com/mayank12gt/Audio-Equalizer/tree/master 


