# Sổ phát hiện chung (luận văn)

Ghi mọi lỗi tìm thấy trong luận văn vào đây để không ai viết trùng.

- **Ghi vào bảng của mình.** Tách riêng từng người để không xung đột khi đẩy lên cùng lúc.
- Đọc lướt bảng của người khác trước khi ghi. Lỗi đã có thì **không ghi lại**; báo người ghi thêm tên bạn vào cột "Liên quan".
- Mã: chữ cái gói và số thứ tự, ví dụ `A-01`. Ba dòng `VD` có sẵn từ file phân công.
- Loại: Nội dung / Phương pháp / Số liệu / Trích dẫn / Hình thức. Mức độ: Nghiêm trọng / Trung bình / Nhỏ.

## A – Đức Anh (7.4–7.10)

| Mã | Tiêu chí | Vị trí (trang, mục, bảng) | Mô tả | Loại | Mức độ | Liên quan |
| --- | --- | --- | --- | --- | --- | --- |
| A-01 | 7.6 | tr. 3–10, 27–49, 67–70 | Thiếu trang Tóm tắt độc lập và Phụ lục; Chương 3 chiếm 23/56 trang nội dung chính (gồm 4 trang cho hai mô-đun tùy chọn không thực nghiệm) và Mở đầu lặp nhiều ý với Chương 1 | Hình thức | Trung bình | D (4.4, 5.2) |
| A-02 | 7.7 | tr. 5, 56, 58 | Đánh số tiểu mục Chương 4 bị lặp (4.1 và 4.2 xuất hiện hai lần ở cả Mục lục lẫn thân bài) | Hình thức | Trung bình | C (Bước 6) |
| A-03 | 7.7 | tr. 7–10, 52–54, 67 | Bảng 4.3, 4.4, 4.6 thực chất là biểu đồ, ma trận nhầm lẫn và đường cong ROC (Danh mục hình chỉ còn 1 hình); tiêu đề đầu trang 67 ghi nhầm "CHƯƠNG 4. MÔ HÌNH ĐỀ XUẤT VÀ THỰC NGHIỆM"; danh mục viết tắt thiếu nhiều ký hiệu (TCN, SNN, EER, FAR, FRR, SVM, GMM, PCA...) và ghi nhầm "Alx" | Hình thức | Trung bình | C (6.3) |
| A-04 | 7.8 | tr. 5–10, 15, 22, 27–28, 33, 38, 49–67 | Nhiều lỗi chính tả, thuật ngữ và dấu thập phân: "PPG-Dialia", "tính hiệu", "quan học", "Kết luân", "Regresion", "Triple Loss", "Contrasitve", "Kariman [4]", "Tỷ lệ chấp nhận đúng (FAR)" (tr. 49), "được được accepted" (tr. 67); Chương 4 dùng dấu chấm còn Chương 5 dùng dấu phẩy | Hình thức | Trung bình | B (1.3), C (6.1) |
| A-05 | 7.9 | tr. 68–70 | Nhiều lỗi hình thức TLTK: [15] và [18] trùng nhau; [10] sót mã LaTeX `Garc\'\ia`; [14] thiếu ngoặc kép mở; [27] ghi "and others"; [33] ghép nhầm ScientISST MOVE với tạp chí `Circulation, vol. 101, pp. e215-e220` của bài PhysioNet (Goldberger, 2000) và ghi sai tác giả đầu `A. Saraiva`; [34], [35] khác định dạng IEEE | Trích dẫn | Trung bình | B (2.5) |
| A-06 | 7.10 | tr. 43–46, 67 | Công bố FDSE 2025 liệt kê ở tr. 67 đề cập mô hình lai CNN-LSTM nhưng 13 mô hình thực nghiệm trong luận văn không có mô hình này và không giải thích mối liên hệ giữa hai công trình | Nội dung | Trung bình | C (4.2) |

## B – Minh (1.1–1.6, 2.1–2.5)

| Mã | Tiêu chí | Vị trí (trang, mục, bảng) | Mô tả | Loại | Mức độ | Liên quan |
| --- | --- | --- | --- | --- | --- | --- |
| B-01 | 2.4 | tr. 26, mục 2.5; tr. 42 | Khoảng trống về lỗi tái tạo chưa đối chiếu với tài liệu [1] (Ghorbani, 2024), vốn đã dùng lỗi tái tạo PCA để phân biệt người dùng trên PPG-DaLiA | Nội dung | Nghiêm trọng | C (7.2) |
| B-02 | 2.4 | tr. 29, 34, 37 | Loại đối tượng số 6, dải lọc 0,1–10 Hz và 0,35–20 Hz, cửa sổ 8 giây trùng với [1] nhưng không dẫn nguồn tại chỗ trình bày | Trích dẫn | Trung bình | D (5.4), A (7.9, 7.10) |
| B-03 | 1.6 | toàn văn | Không có câu hỏi nghiên cứu; báo cáo đề xuất ba câu, cần khớp với H1–H3 | Nội dung | Nghiêm trọng | D (3.1), C (7.1) |
| B-04 | 2.5 | tr. 20, 21, 25 | Bốn trích dẫn không khớp nội dung bài gốc: [9], [10], [18], [29]; [11] khớp một phần (đo nhịp tim bằng học sâu nhưng từ video) | Trích dẫn | Trung bình | A (7.9) |
| B-05 | 2.3 | tr. 18 | Dẫn [8] cho tính ổn định theo thời gian nhưng không nêu bài này có độ chính xác giảm từ 98% xuống 87,1% khi đo hai phiên | Nội dung | Trung bình | D (5.3) |
| B-06 | 1.3 | tr. 7, 8, 14, 15, 18, 27, 50, 61 | Thuật ngữ PPG và metric learning không thống nhất; "nhận dạng" bị đồng nhất với "biometric recognition" | Nội dung | Nhỏ | A (7.8) |
| B-07 | 2.1 | tr. 22–26, 68–70 | Mục 2.4 không nêu kết quả bằng số; thiếu nền tảng của TCN, Siamese, autoencoder, diffusion | Nội dung | Trung bình | C (4.2) |

## C – Linh (4.2, 4.3, 6.1–6.5, 7.1–7.3)

| Mã | Tiêu chí | Vị trí (trang, mục, bảng) | Mô tả | Loại | Mức độ | Liên quan |
| --- | --- | --- | --- | --- | --- | --- |
| VD-01 | 6.4 | tr. 51, Bảng 4.2; tr. 57; tr. 62 | Tỷ lệ giảm EER ghi 39,8%, tính lại ≈ 40,8% | Số liệu | Nhỏ | A (7.4) |
| C-01 | | | | | | |

## D – Loan (3.1–3.3, 4.1, 4.4, 5.1–5.6)

| Mã | Tiêu chí | Vị trí (trang, mục, bảng) | Mô tả | Loại | Mức độ | Liên quan |
| --- | --- | --- | --- | --- | --- | --- |
| VD-02 | 5.5 | tr. 36, công thức 3.1–3.4 | Z-score theo từng đoạn mâu thuẫn với câu "ước lượng từ tập huấn luyện" | Phương pháp | Trung bình | |
| VD-03 | 5.5 | tr. 27, Hình 3.1; tr. 37 | Hình vẽ phân đoạn trước khi chia tập, phần chữ nói phân đoạn riêng từng tập | Phương pháp | Trung bình | |
| D-01 | 5.3 | tr. 29–30 và 63–64, mục 3.1.1 và 5.2 | Có lý do loại mẫu và mô tả chia theo thời gian, nhưng thiếu tỷ lệ hoặc số cửa sổ theo tập và cách lập tập xác thực để chỉnh ngưỡng | Phương pháp | Trung bình | C (7.1), A (7.5) |
| D-02 | 4.4 | tr. 14–15, 27, 41–42 và 51, mục 1.2, Hình 3.1, mục 3.1.5–3.1.6, Bảng 4.1–4.2 | Đã thực hiện quy trình lõi và báo kết quả trên hai bộ PPG. Người đọc phải dò thêm hình và phần phương pháp để xác định hai mô-đun tùy chọn nằm ngoài cấu hình đã chạy | Phương pháp | Nhỏ | C (Bước 4) |
| D-03 | 5.2 | tr. 42–46 và 63–64, Bảng 3.1, mục 5.2 | Nêu kiểu mô hình và thư viện nhưng thiếu cấu hình huấn luyện đủ chi tiết và chưa đánh giá qua nhiều lần khởi tạo | Phương pháp | Trung bình | C (Bước 6), A (7.5) |
| D-04 | 3.1–3.2 | tr. 14–15, 26 và 46–49, mục 1.2, 2.5 và 3.1.8 | Có mục tiêu và độ đo, nhưng chưa phát biểu giả thiết có thể kiểm định, chưa xác định biến độc lập và biến kết quả cho từng giả thiết | Phương pháp | Trung bình | C (7.1) |
| D-05 | 5.4 | tr. 33–35, mục 3.1.2 | Có tần số cắt và lý do chọn dải thông, nhưng thiếu bậc lọc Butterworth và cách xử lý pha khi lọc | Phương pháp | Trung bình | A (7.5) |
| D-06 | 5.6 | tr. 28–31, 66, mục 3.1.1 và 5.3 | Có nhắc bước ẩn danh và hướng bảo vệ mẫu sinh trắc. Cần dẫn điều khoản cấp phép của PPG-DaLiA và ScientISST MOVE, cùng cách bảo quản mẫu trong thực nghiệm | Nội dung | Trung bình | A (7.5) |
