# PPNCKH Final – Phân công công việc nhóm (Đánh giá 4 bài báo + 1 luận văn)

> **Đây là nguồn chuẩn của nhóm.** File nào trong repo nói khác file này thì theo file này. Riêng **tình trạng công việc** xem ở [TIEN_DO.md](TIEN_DO.md) và **điểm** ở [BANG_DIEM.md](BANG_DIEM.md).
>
> **Cập nhật ngày 27 tháng 12, 2026:** hai template có bố cục mới (Mục 8), bỏ câu hỏi phản biện, tên các tiêu chí luận văn viết lại cho rõ (mã và ý nghĩa giữ nguyên), thêm lệnh đóng gói nộp bài. **Ngày 26 tháng 12:** điền họ tên và MSSV cả nhóm (Mục 2); giảng viên đã đồng ý cho nộp LaTeX (`.pdf` và mã nguồn, không cần `.docx`); cập nhật đường dẫn file theo repo; sửa gợi ý về DFT-Net ở Bài 2 (Mục 7, gói B); bỏ các mốc ngày trung gian, cả nhóm chỉ còn một hạn chung là 28/12.

> **Đề bài:** đọc hiểu, phân tích và đánh giá 04 bài báo khoa học và 01 luận văn theo bộ tiêu chí giảng viên đã hướng dẫn.\
> **Sản phẩm:** 4 báo cáo đánh giá bài báo, 1 báo cáo đánh giá luận văn và 1 bảng phân công (ghi rõ nhiệm vụ, tỷ lệ hoàn thành của từng người). Báo cáo viết bằng **LaTeX**; nộp **file `.pdf`** và **mã nguồn LaTeX** (không cần `.docx`).\
> **Cách nộp:** thư mục tên `24127013-24127072-24127078-24127197`, nén thành `.zip`; tạo bằng `python tools/dong_goi.py`.\
> **Hạn nộp:** 28 tháng 12, 2026. Đây là hạn duy nhất, không có mốc trung gian.\
> **Đóng góp:** 25% mỗi người.\
> **Hai bộ tiêu chí khác nhau:** bài báo dùng **mẫu đánh giá bài báo** (phần I–IV); luận văn dùng **quy trình nghiên cứu khoa học 7 bước** trong slide bài giảng.\
> **Điểm số bắt buộc:** mỗi tiêu chí có điểm 1–5, mỗi phần hoặc bước có điểm trung bình, mỗi báo cáo có điểm trung bình chung.\
> **Lưu ý của thầy:** báo cáo phải thể hiện tư duy phản biện, không chỉ dịch hay tóm tắt; trích dẫn đầy đủ; khai báo việc dùng AI; thầy có thể vấn đáp từng người.

> **Mới mở trang thì làm theo thứ tự này**
>
> 1. **Mục 1 và 2:** xem bài báo và phần luận văn của mình.
> 2. **Mục 3:** đọc phần giới thiệu bài của mình, rồi đọc file gốc.
> 3. **Mục 4:** đọc tiêu chí bài báo (4.1), thang điểm và cách tính trung bình (4.2), tiêu chí luận văn (4.4).
> 4. **Mục 7:** mở gói của mình để xem nhiệm vụ và các điểm cần soi. Đây chỉ là gợi ý, phải tự kiểm lại trong bản gốc.
> 5. **Mục 8:** cấu trúc hai template. File của từng người đã có sẵn ở [bao_cao](../bao_cao/README.md); cách điền ở [HUONG_DAN_LATEX.md](HUONG_DAN_LATEX.md).
>
> **Việc chung** (điều phối, tổng hợp điểm, bảng phân công, bộ câu hỏi vấn đáp, soát hình thức, xuất file, nộp) do Minh làm, không tính vào 25% (Mục 5.3).

## 1. Tổng quan phân công (đọc trong 1 phút)

- Mỗi người nhận **1 gói nội dung** gồm 2 phần, bằng 25% nội dung của cả nhóm:
    1. **1 bài báo**: tự viết trọn báo cáo, chấm đủ 39 tiêu chí của mẫu đánh giá (Mục 4.1) và tính điểm trung bình.
    2. **1 phần của bảng đánh giá luận văn**: bộ tiêu chí luận văn có 39 tiêu chí theo 7 bước (Mục 4.4); mỗi người viết lý giải và chấm điểm các tiêu chí của mình, cùng nhận xét chung cho các bước được giao.
- Vì 4 báo cáo bài báo dùng cùng một bảng tiêu chí nên độ dài tương đương; chỗ khác nhau là độ khó của bài. **Bài khó đi kèm phần luận văn nhẹ, bài dễ đi kèm phần luận văn nặng.** Khối lượng nội dung của 4 gói nằm trong khoảng 24,7–25,3% (Mục 5).
- **Đã chốt người nhận:** A là Đức Anh, B là Minh, C là Linh, D là Loan. Việc của từng người ở Mục 2.
- **Ngoài 4 gói, không tính vào 25%:** Minh dựng hai template và làm toàn bộ việc chung (Mục 5.3).

| Gói | Người nhận | Bài báo | Phần luận văn | Số tiêu chí luận văn | Viết thêm trong báo cáo luận văn | Tỷ trọng nội dung |
| --- | --- | --- | --- | --- | --- | --- |
| **A** | **Đức Anh** | Bài 3 – OrdCon (ước lượng tuổi, nhận dạng khuôn mặt) | Bước 7 (7.4–7.10): đóng góp, hạn chế, cấu trúc, hình thức, TLTK, trung thực khoa học | 7 | Nhận xét chung Bước 7 | **25,0%** |
| **B** | **Minh** | Bài 2 – Tổng quan xử lý ảnh số | Bước 1, 2: vấn đề nghiên cứu, tổng quan tài liệu | 11 | Nhận xét chung Bước 1, 2 | **25,3%** |
| **C** | **Linh** | Bài 1 – Tổng quan ảnh y tế | Bước 4 (4.2, 4.3), Bước 6, Bước 7 (7.1–7.3): mô hình, phân tích số liệu, giải thích kết quả | 10 | Nhận xét chung Bước 4, 6 | **24,7%** |
| **D** | **Loan** | Bài 4 – FedAU (federated unlearning) | Bước 3, Bước 4 (4.1, 4.4), Bước 5: giả thiết, khung phân tích, dữ liệu, tiền xử lý | 11 | Nhận xét chung Bước 3, 5; tóm tắt luận văn và kết luận chung | **25,0%** |

## 2. Thành viên và phần việc đã chốt

> Đã đủ họ tên và MSSV của cả nhóm. Dùng đúng cách viết trong bảng dưới cho bảng phân công nộp giảng viên. Trang bìa chỉ ghi nhóm 02 và lớp 24KHMT.

| Gói | Họ tên | MSSV | Bài báo | Tiêu chí luận văn |
| --- | --- | --- | --- | --- |
| **A** | Lê Đức Anh | 24127013 | Bài 3 – OrdCon | 7.4–7.10 |
| **B** | Nguyễn Hữu Gia Minh (nhóm trưởng) | 24127078 | Bài 2 – Archana và Jeevaraj | 1.1–1.6, 2.1–2.5 |
| **C** | Nguyễn Khánh Linh | 24127197 | Bài 1 – Shen và cộng sự | 4.2, 4.3, 6.1–6.5, 7.1–7.3 |
| **D** | Bùi Thị Bích Loan | 24127072 | Bài 4 – FedAU | 3.1–3.3, 4.1, 4.4, 5.1–5.6 |

Việc chung: Minh phụ trách toàn bộ, ngoài gói nội dung của mình (Mục 5.3).

**Mỗi người phải làm gì, theo thứ tự nào**

| Thứ tự | A – Đức Anh | B – Minh | C – Linh | D – Loan |
| --- | --- | --- | --- | --- |
| 1 | Báo cáo Bài 3, đủ 39 điểm | Báo cáo Bài 2, đủ 39 điểm | Báo cáo Bài 1, đủ 39 điểm | Báo cáo Bài 4, đủ 39 điểm; gửi Linh các giả thiết H1–H3 |
| 2 | 7 tiêu chí luận văn; nhận xét chung Bước 7 | 11 tiêu chí luận văn; nhận xét chung Bước 1, 2 | 10 tiêu chí luận văn; nhận xét chung Bước 4, 6 | 11 tiêu chí luận văn; nhận xét chung Bước 3, 5 |
| 3 | Đọc chéo Bài 2 của Minh | Đọc chéo Bài 1 của Linh | Đọc chéo Bài 4 của Loan | Đọc chéo Bài 3 của Đức Anh |
| 4 | Sửa báo cáo Bài 3 theo góp ý | Sửa báo cáo Bài 2 theo góp ý | Sửa báo cáo Bài 1 theo góp ý | Sửa báo cáo Bài 4 theo góp ý; phần tóm tắt và kết luận của báo cáo luận văn |

Trước khi ghép, cả 4 người họp chốt luận văn; mỗi người gửi 5 câu hỏi vấn đáp kèm đáp án cho Minh.

## 3. Giới thiệu nhanh 5 công trình

**File gốc** (đã giải nén sẵn trong repo): [Bài 1](../tai_lieu/bai_bao/paper_01.pdf), [Bài 2](../tai_lieu/bai_bao/paper_02.pdf), [Bài 3](../tai_lieu/bai_bao/paper_03.pdf), [Bài 4](../tai_lieu/bai_bao/paper_04.pdf), [luận văn](../tai_lieu/luan_van/bao_cao_luan_van.pdf). Slide, đề bài và hai file mẫu nằm ở [tai_lieu/huong_dan](../tai_lieu/huong_dan/). Số trang (tr.) ghi trong trang này là **số thứ tự trang của file PDF**, có thể khác số trang in trên tạp chí.

### Bài 1 – Deep Learning in Medical Image Analysis (gói C)

- **Thông tin:** Shen, Wu, Suk. Annual Review of Biomedical Engineering 19:221–48, 2017. Bài tổng quan dạng tường thuật, 28 trang, 121 tài liệu tham khảo.
- **Chủ đề:** học sâu trong phân tích ảnh y tế (CT, MRI, PET, X-quang, ảnh mô bệnh học).
- **Nội dung:**
    - Phần nền tảng: mạng nơ-ron truyền thẳng; các mô hình học đặc trưng không giám sát (stacked auto-encoder, deep belief network, deep Boltzmann machine); CNN; các kỹ thuật chống overfitting (dropout, batch normalization, ReLU…).
    - Phần ứng dụng: học đặc trưng để đăng ký ảnh não; định vị cơ quan và phát hiện tế bào; phân đoạn mô não, tách hộp sọ, phân đoạn khối u; phát hiện tổn thương (nốt phổi, hạch bạch huyết, vi xuất huyết não); chẩn đoán bệnh (Alzheimer và suy giảm nhận thức nhẹ, tâm thần phân liệt từ MRI, PET, fMRI).
- **Kết luận của tác giả:** cần bộ dữ liệu y tế lớn và công khai, cần đưa tri thức chuyên ngành vào mô hình, cần xử lý được ảnh từ nhiều giao thức chụp, và mô hình còn khó giải thích.
- **Độ khó:** dễ đọc, ít toán. Thách thức là áp mẫu tiêu chí (vốn viết cho bài đề xuất phương pháp) lên một bài tổng quan.
- **Hợp với bạn nếu:** thích ảnh y tế, muốn ôn lại nền tảng học sâu, thích viết phần lập luận.

### Bài 2 – Deep learning models for digital image processing: a review (gói B)

- **Thông tin:** Archana, Jeevaraj. Artificial Intelligence Review 57:11, Springer, 2024. Bài tổng quan, 33 trang.
- **Chủ đề:** các mô hình học sâu cho 5 tác vụ xử lý ảnh số: khôi phục và khử nhiễu, tăng cường ảnh, phân đoạn (semantic, instance), trích xuất đặc trưng, phân loại.
- **Nội dung:** giới thiệu các độ đo (MSE, PSNR, SSIM, IoU, Dice, Accuracy, F1…); với mỗi tác vụ, nêu ngắn các phương pháp truyền thống, rồi lập bảng tóm tắt các nghiên cứu khoảng 2019–2023 (phương pháp, bộ dữ liệu, độ đo, kết quả, ưu điểm, hạn chế). Ứng dụng trải rộng từ ảnh y tế, viễn thám, nông nghiệp đến rác thải.
- **Độ khó:** nội dung dễ hiểu nhưng bảng trình bày rối và có **nhiều lỗi** (công thức, xếp nhóm, trích dẫn), nên có rất nhiều chỗ để phản biện.
- **Hợp với bạn nếu:** thích xử lý ảnh, cẩn thận, thích soi lỗi và đối chiếu chi tiết.

### Bài 3 – OrdCon: từ ước lượng tuổi đến nhận dạng khuôn mặt bất biến theo tuổi (gói A)

- **Thông tin:** Wang, Sanchez, Li, Clarke. *From Age Estimation to Age-Invariant Face Recognition: Generalized Age Feature Extraction Using Order-Enhanced Contrastive Learning*, bản arXiv 2501.01760v2, 2025; đã đăng chính thức trên IEEE Transactions on Information Forensics and Security, 2025 ([TRA_CUU.md](TRA_CUU.md)). Bài đề xuất phương pháp, 16 trang.
- **Chủ đề:** trích xuất đặc trưng tuổi có khả năng tổng quát cao, dùng cho hai bài toán: ước lượng tuổi từ ảnh khuôn mặt và nhận dạng một người qua các độ tuổi khác nhau (AIFR).
- **Phương pháp:** một khung học tương phản (contrastive learning) có hai mục tiêu:
    - **Order learning:** ép hướng của vector nối hai đặc trưng trùng với chiều "già đi" hoặc "trẻ lại".
    - **Soft proxy matching loss:** mỗi tuổi có một tâm (proxy); đặc trưng bị kéo về tâm của tuổi mình và bị đẩy khỏi tâm tuổi khác, càng xa tuổi càng đẩy mạnh.
    - Với AIFR: thêm nhánh đặc trưng danh tính, dùng GAN sinh ảnh của cùng người ở các nhóm tuổi, và lớp đảo gradient (GRL) để danh tính không phụ thuộc tuổi.
- **Thực nghiệm:** bộ dữ liệu MORPH II, FG-NET, AgeDB; mạng ResNet-50. Kết quả ngang các phương pháp tốt nhất khi huấn luyện và kiểm tra trên cùng bộ dữ liệu, và tốt hơn khi huấn luyện trên bộ này, kiểm tra trên bộ khác.
- **Độ khó:** cao nhất: 26 công thức, 10 bảng, phải tự tính lại số liệu.
- **Hợp với bạn nếu:** thích thị giác máy tính, contrastive learning, không ngại toán.

### Bài 4 – FedAU: Unlearning during Learning (gói D)

- **Thông tin:** Gu, Zhu, Zhang, Zhao, Han, Fan, Yang. IJCAI 2024 (hội nghị hạng A*). 9 trang.
- **Chủ đề:** machine unlearning trong học liên kết (federated learning): làm sao để mô hình chung "quên" dữ liệu của một người dùng khi họ yêu cầu xóa (quyền được lãng quên theo GDPR), mà không phải huấn luyện lại.
- **Phương pháp:** trong lúc huấn luyện, client có nhu cầu xóa dữ liệu học thêm một **mô-đun phụ** nhẹ (lớp cuối) trên dữ liệu đã đổi nhãn. Khi có yêu cầu xóa, chỉ cần **một phép tuyến tính** giữa trọng số mô-đun chính và mô-đun phụ (trung bình có trọng số để quên mẫu, phép trừ để quên cả lớp), nên việc "quên" gần như tức thì. Phương pháp hỗ trợ quên mẫu, quên lớp, quên cả một client, và nhiều client cùng lúc; có định lý đảm bảo tồn tại hệ số phù hợp.
- **Thực nghiệm:** bảng chính dùng MNIST (LeNet) và CIFAR-10 (AlexNet); so với huấn luyện lại, FedEraser, Amnesiac, Class-dis; đo độ chính xác trên dữ liệu bị quên, trên dữ liệu còn lại, và thời gian.
- **Độ khó:** bài ngắn nhưng cô đọng, cần hiểu federated learning; phụ lục không có trong file.
- **Hợp với bạn nếu:** thích quyền riêng tư, federated learning, học máy có lý thuyết.

### Luận văn – Nhận dạng sinh trắc học dựa trên tín hiệu nhịp tim quang học (cả nhóm)

- **Thông tin:** luận văn thạc sĩ, Trường ĐH Công nghệ Thông tin (ĐHQG-HCM), tháng 08/2026. Tiếng Việt, 70 trang, 5 chương, 35 tài liệu tham khảo. Tác giả có 1 bài hội nghị FDSE 2025 liên quan.
- **Chủ đề:** dùng tín hiệu PPG (cảm biến nhịp tim quang học trên đồng hồ hoặc vòng đeo tay) để **nhận dạng** người dùng (1:N) và **xác thực** người dùng (1:1).
- **Cách làm:** quy trình gồm lọc Butterworth, chuẩn hóa Z-score, cắt cửa sổ 8 giây. So sánh 13 mô hình: học máy truyền thống (KNN, Logistic Regression, SVM đa lớp, SVM một lớp, Isolation Forest, GMM, PCA), học sâu (TCN), học độ đo (mạng Siamese với triplet loss và contrastive loss) và mô hình sinh có điều kiện (Autoencoder, GAN, Diffusion). Ý tưởng chính: dùng **lỗi tái tạo** của mô hình sinh làm điểm xác thực danh tính.
- **Dữ liệu:** PPG-DaLiA (14 người) và ScientISST MOVE (16 người), PPG đo ở cổ tay.
- **Kết quả:** Siamese triplet nhận dạng tốt nhất (Accuracy 0,908 và 0,960); Diffusion xác thực tốt nhất (AUC 0,967 và 0,985; EER 0,096 và 0,061) nhưng chậm hơn khoảng 70 lần.

## 4. Bộ tiêu chí đánh giá và cách chấm điểm

|  | Bài báo (4 báo cáo) | Luận văn (1 báo cáo) |
| --- | --- | --- |
| **Bộ tiêu chí** | Mẫu đánh giá bài báo: phần I–IV | Quy trình NCKH 7 bước trong slide bài giảng |
| **Số tiêu chí chấm điểm** | 39 (I: 15, II: 14, III: 9, IV: 1) | 39 (Bước 1: 6, 2: 5, 3: 3, 4: 4, 5: 6, 6: 5, 7: 10) |
| **Các cột trong bảng** | STT · Tiêu chí · Lý giải · Đánh giá (gồm **điểm**, mức, nhận xét ngắn) | Mã · Tiêu chí · Đối chiếu với nội dung luận văn · Đánh giá (gồm **điểm**, mức, nhận xét ngắn) |
| **Điểm trung bình** | Từng phần I–IV và chung | Từng bước 1–7 và chung |

### 4.1 Tiêu chí đánh giá bài báo (39 tiêu chí)

Giữ đúng số thứ tự và tên tiêu chí của mẫu. Cột "Lý giải" viết theo gợi ý dưới đây, tức là làm tốt hơn mẫu (xem Mục 4.3). Các dòng tiêu đề nhóm (I.5, I.6, II.2, II.6, II.8) không chấm tay, điểm lấy trung bình các mục con. Trong PDF, phần La Mã đổi thành số: I.5.1 in là 1.5.1.

| STT | Tiêu chí | Cần làm gì để đánh giá tốt |
| --- | --- | --- |
| **I** | **Nghiên cứu tốt** | **15 tiêu chí chấm điểm** |
| 1 | Lựa chọn chủ đề hứa hẹn: vấn đề thách thức, ít người làm | Nêu bài toán, vì sao khó, đã nhiều hay ít người làm (dẫn mục Introduction). Nhận xét tính thời sự của chủ đề ở thời điểm công bố và hiện nay. |
| 2 | Đọc những khảo sát liên quan | Phần Related Work có đủ các hướng chính, có phân tích ưu và nhược điểm, hay chỉ liệt kê? |
| 3 | Tốn nhiều thời gian cho tham khảo | Số lượng, độ cập nhật và chất lượng tài liệu tham khảo; có bỏ sót hướng quan trọng nào không; tỷ lệ tự trích dẫn. |
| 4 | Phát biểu bài toán, thiết lập cơ sở dữ liệu chuẩn và tiến hành thực nghiệm | Bài toán có phát biểu rõ (đầu vào, đầu ra, giả định) không; bộ dữ liệu có phải chuẩn, có phù hợp không; cài đặt có đủ chi tiết để làm lại không. |
| 5 | Phân tích sâu kết quả thực nghiệm | Tiêu đề nhóm: điểm = trung bình 5.1–5.6; điểm tự tính, không phải viết gì. |
| 5.1 | Bài báo có phân tích đủ chi tiết các trường hợp thực nghiệm chưa? | Liệt kê các trường hợp đã thử và chỉ ra trường hợp còn thiếu. |
| 5.2 | Những lựa chọn nào được xem xét ở các điểm khác nhau của thí nghiệm? Vì sao chọn thí nghiệm này? | Nêu lựa chọn về dữ liệu, cách chia, baseline, độ đo; tác giả có giải thích lý do không; lựa chọn đó có hợp lý không. |
| 5.3 | Kết quả thực nghiệm có nhất quán với kết luận không? | **Tự tính lại** các con số tác giả nêu ở tóm tắt và kết luận, đối chiếu với bảng. |
| 5.4 | Có thể tinh chỉnh thông số chính để kết quả tốt hơn hoặc tệ hơn không? | Có ablation, phân tích độ nhạy siêu tham số không; dẫn bảng hoặc hình cụ thể. |
| 5.5 | Kết quả thực nghiệm có tương ứng với mục tiêu bài báo không? | Đối chiếu từng đóng góp tác giả tuyên bố với bằng chứng thực nghiệm tương ứng. |
| 5.6 | Điều gì bất thường nên tránh trong thực nghiệm? | Chỉ ra điểm bất thường **có thật trong bài** (baseline yếu, thiếu độ lệch chuẩn, nghi rò rỉ dữ liệu, số liệu lệch nhau), không viết chung chung như mẫu. Càng ít bất thường, điểm càng cao. |
| 6 | Tìm ra trường hợp thuyết phục | Tiêu đề nhóm: điểm = trung bình 6.1–6.5; điểm tự tính, không phải viết gì. |
| 6.1 | Vấn đề cần giải quyết chính xác là gì? | Phát biểu lại bằng lời mình, trong 2–3 câu; chấm theo mức độ rõ ràng mà bài báo nêu vấn đề. |
| 6.2 | Ý tưởng đang xem xét có hiệu quả đáng kể không? | Mức cải thiện cụ thể; có độ lệch chuẩn, kiểm định thống kê hay chạy lặp nhiều lần không (trung bình, độ lệch chuẩn, t-test, mức độ ảnh hưởng). |
| 6.3 | Chất lượng của những bài báo tham chiếu thế nào? | Nơi đăng của các tài liệu chính, độ cập nhật; có dựa nhiều vào preprint hay tự trích dẫn không. |
| 6.4 | Việc so sánh với các nghiên cứu trước có tốt, có hiệu quả không? | So sánh có công bằng không (cùng dữ liệu, cùng backbone, cùng điều kiện); baseline có đủ mạnh và đủ mới không. |
| 6.5 | Hệ thống đã được kiểm tra chưa, có thể thành ứng dụng thực tế không? | Chi phí tính toán; giả định nào cản trở triển khai thực tế; đã thử trong điều kiện thật chưa. |
| **II** | **Đánh giá chất lượng đóng góp bài báo** | **14 tiêu chí chấm điểm** |
| 1 | Xác định tạp chí, hội nghị quốc tế uy tín để đăng bài | Tên nơi đăng, nhà xuất bản, xếp hạng (Q, IF hoặc CORE), có phản biện hay không. Nếu là preprint thì nói rõ và đánh giá hệ quả. |
| 2 | Luôn nghĩ về người đọc | Tiêu đề nhóm: điểm = trung bình 2.1–2.2; điểm tự tính, không phải viết gì. |
| 2.1 | Đề tài viết cho ai? Tại sao họ phải đọc? | Nêu nhóm người đọc cụ thể và lợi ích cụ thể với họ. |
| 2.2 | Người đọc rút ra được gì? | Những kiến thức, phương pháp, bộ dữ liệu, bài học cụ thể. |
| 3 | Tìm hiểu về người phản biện | Quy trình phản biện của nơi đăng (single-blind hay double-blind…), lĩnh vực của ban biên tập hoặc hội đồng chương trình. Ghi nguồn tra cứu. |
| 4 | Kiểm tra việc tuân thủ quy định theo mẫu bài | **Tự kiểm tra** template, cấu trúc, độ dài, cách trình bày bảng và hình; không suy ra từ việc bài đã được đăng. |
| 5 | Đánh giá kỹ năng ngôn ngữ viết | Nêu ví dụ cụ thể về câu rõ hoặc khó hiểu, lỗi chữ, dùng thuật ngữ sai. |
| 6 | Hai thành phần chính trong bài báo | Tiêu đề nhóm: điểm = trung bình 6.1–6.2; điểm tự tính, không phải viết gì. |
| 6.1 | Định nghĩa rõ ràng đóng góp của vấn đề nghiên cứu | Liệt kê các đóng góp tác giả tuyên bố; đóng góp nào thật sự mới. |
| 6.2 | Minh chứng hỗ trợ nghiên cứu đầy đủ | Bằng chứng thực nghiệm hoặc lý thuyết cho từng đóng góp (không dùng "đã đăng ở tạp chí X" làm minh chứng như mẫu). |
| 7 | Bài báo không chỉ thiết kế hệ thống mà thiếu đánh giá thuyết phục | Phần đánh giá có đủ sức thuyết phục không; nếu chưa thì thiếu gì. Đánh giá càng thuyết phục, điểm càng cao. |
| 8 | Đánh giá chất lượng đóng góp nghiên cứu | Tiêu đề nhóm: điểm = trung bình 8.1, 8.2, 8.2.1, 8.2.2; điểm tự tính, không phải viết gì. |
| 8.1 | Minh chứng cho việc nâng cao kiến thức | Số trích dẫn (ghi rõ nguồn và ngày tra, ví dụ Google Scholar, ngày tra 27/12/2026), ảnh hưởng tới các nghiên cứu sau. |
| 8.2 | Ý tưởng dễ truy xuất, dễ sử dụng | Có mở mã nguồn, dữ liệu công khai không; ý tưởng có dễ áp dụng lại không. |
| 8.2.1 | Kỹ thuật nghiên cứu là đầu tiên | Kiểm tra tuyên bố "đầu tiên": có công trình nào làm trước không. |
| 8.2.2 | Kỹ thuật tốt hơn ở một hay nhiều khía cạnh | Nêu cụ thể khía cạnh nào (độ chính xác, tốc độ, khả năng tổng quát…), kèm số liệu. |
| 9 | Nghiên cứu sâu theo một hướng | Bài có tập trung một hướng không, hay dàn trải. |
| **III** | **Đánh giá cấu trúc bài báo** | **9 tiêu chí chấm điểm** |
| 1 | Tựa đề cô đọng, chỉ rõ đóng góp | Tựa có phản ánh đúng nội dung và đóng góp không; có quá dài hoặc quá rộng không. |
| 2 | Tóm tắt: tổng quan vấn đề, khẳng định và minh chứng | Kiểm từng con số trong tóm tắt có khớp với phần thân không. |
| 3 | Giới thiệu: lĩnh vực, mục tiêu, động cơ nghiên cứu | Phần Introduction có dẫn dắt từ lĩnh vực đến mục tiêu mạch lạc không (chấm riêng, không lấy trung bình 3.1–3.3). |
| 3.1 | Bài tham khảo chính hỗ trợ động cơ nghiên cứu | Nêu các tài liệu then chốt mà động cơ của bài dựa vào. |
| 3.2 | Công việc đang tồn tại là gì? Khác đóng góp sáng tạo riêng thế nào? | Chỉ rõ điểm khác biệt cụ thể so với công trình gần nhất. |
| 3.3 | Nhắc lại thông tin tóm tắt hiệu quả và dàn ý bài báo | Có đoạn giới thiệu cấu trúc bài không; dàn ý có hợp lý không. |
| 4 | Phát biểu bài toán, thiết kế thuật toán: giải thích chi tiết ý tưởng | Thuật toán mới có chứng minh tính đúng đắn, phân tích hiệu suất (thời gian, bộ nhớ) và so với thuật toán đã có không. Kiểm cả tính nhất quán của ký hiệu và công thức. |
| 5 | Kết quả: minh chứng hỗ trợ đóng góp | Bảng và hình có rõ không, có đủ để thuyết phục không. |
| 6 | Kết luận: tóm tắt đóng góp, thảo luận hiệu quả, chỉ ra hướng phát triển | Có nêu hạn chế và hướng phát triển không; kết luận có vượt quá bằng chứng không. |
| **IV** | **Đăng báo** | **1 tiêu chí chấm điểm:** tình trạng công bố, nơi đăng, khả năng truy cập. |
| **⇨** | **Kết luận chung** | Điểm trung bình từng phần và chung, xếp loại, điểm mạnh, hạn chế chính, khuyến nghị (chấp nhận / sửa nhỏ / sửa lớn / từ chối). |

> **Với hai bài tổng quan (Bài 1, Bài 2):** mẫu tiêu chí viết cho bài đề xuất phương pháp. Vẫn chấm đủ 39 tiêu chí theo nghĩa tương đương và ghi rõ cách hiểu, để điểm trung bình của 4 bài so sánh được với nhau:
>
> - I.4, I.5.x → **phương pháp tổng quan**: có nêu cách tìm và chọn tài liệu không, cách phân loại, có bảng so sánh định lượng không, có tự rút ra nhận định không.
> - I.5.4 (tinh chỉnh thông số) → bài có phân tích ảnh hưởng của các yếu tố (dữ liệu, kiến trúc…) qua các nghiên cứu được điểm không.
> - III.4 (thiết kế thuật toán) → khung phân loại và cách tổ chức nội dung của bài tổng quan.
> - II.8.2.1 (kỹ thuật đầu tiên) → tính mới của góc nhìn hoặc cách hệ thống hóa so với các bài tổng quan trước.

### 4.2 Thang điểm và cách tính điểm trung bình (dùng chung cho cả 5 báo cáo)

**Thang điểm 1–5.** Cột Đánh giá ghi điểm số, mức chữ và một nhận xét ngắn. Dùng điểm nguyên.

| Điểm | Mức | Khi nào chấm mức này |
| --- | --- | --- |
| **5** | Tốt | Đáp ứng đầy đủ, có dẫn chứng rõ, không có thiếu sót đáng kể |
| **4** | Khá | Đáp ứng phần lớn, còn thiếu sót nhỏ có thể sửa nhanh |
| **3** | Trung bình | Đáp ứng một phần, còn thiếu sót quan trọng cần bổ sung |
| **2** | Yếu | Phần lớn chưa đáp ứng, hoặc có sai sót nghiêm trọng |
| **1** | Kém | Hoàn toàn không có, hoặc sai |
| **KĐG** | Không đánh giá | File không chứa phần cần chấm nên không đủ căn cứ (ví dụ: phụ lục của Bài 4). Ghi rõ lý do và **không tính vào điểm trung bình** |

**Phân biệt "thiếu" với "KĐG":** nếu công trình đáng lẽ phải có mà không có (ví dụ luận văn không có câu hỏi nghiên cứu) thì chấm điểm thấp, không ghi KĐG.

**Cách tính**

- **Điểm trung bình phần (hoặc bước)** = tổng điểm các tiêu chí trong phần ÷ số tiêu chí đã chấm trong phần.
- **Điểm trung bình chung** = tổng điểm của **tất cả** tiêu chí ÷ tổng số tiêu chí đã chấm. Không lấy trung bình của các điểm phần, vì số tiêu chí mỗi phần khác nhau (phần IV chỉ có 1 tiêu chí, phần I có 15).
- Dòng tiêu đề nhóm (I.5, I.6, II.2, II.6, II.8) ghi trung bình các mục con để tham khảo, **không cộng thêm** vào tổng để khỏi tính hai lần.
- Làm tròn 2 chữ số thập phân. Quy đổi thang 10: nhân 2.

| Điểm trung bình | Xếp loại |
| --- | --- |
| 4,50 – 5,00 | Tốt |
| 3,50 – 4,49 | Khá |
| 2,50 – 3,49 | Trung bình |
| 1,50 – 2,49 | Yếu |
| 1,00 – 1,49 | Kém |

**Ví dụ cách tính** (số minh họa, không phải điểm của bài nào):

| Phần | Số tiêu chí | Tổng điểm | Trung bình |
| --- | --- | --- | --- |
| I | 15 | 57 | 3,80 |
| II | 14 | 52 | 3,71 |
| III | 9 | 34 | 3,78 |
| IV | 1 | 4 | 4,00 |
| **Chung** | **39** | **147** | **147 ÷ 39 = 3,77 (Khá; 7,54/10)** |

**Giữ điểm nhất quán giữa 4 người**

- Mỗi điểm phải khớp với lý giải: điểm 5 không đi kèm hạn chế lớn; điểm từ 3 trở xuống phải chỉ ra thiếu sót cụ thể kèm vị trí.
- Khi đọc chéo, người đọc tự chấm lại **ít nhất 10 tiêu chí**, ưu tiên những chỗ được 1, 2 hoặc 5 điểm. Lệch từ 2 điểm trở lên thì hai người trao đổi và thống nhất.
- Điểm trung bình do template LaTeX tự tính, không cộng tay.

### 4.3 Làm tốt hơn hai file mẫu như thế nào

Hai file mẫu chỉ để tham khảo bố cục, chưa phải bài đánh giá tốt nhất và đều **thiếu điểm số**. Không chép câu chữ từ file mẫu. Nhóm thống nhất:

- **Có điểm và điểm trung bình:** theo Mục 4.2.
- **Phân hóa mức đánh giá:** mẫu bài báo chấm "Tốt" ở mọi tiêu chí. Nhóm dùng hết thang điểm khi có căn cứ; mỗi tiêu chí nêu cả ưu điểm lẫn hạn chế.
- **Trích ngắn, chỉ rõ vị trí:** mẫu bài báo trích nguyên văn nhiều đoạn dài. Nhóm trích tối đa 1–2 câu ngắn, ghi rõ mục, trang, bảng, phương trình, rồi diễn giải bằng lời mình.
- **Tự kiểm chứng:** mẫu bài báo suy ra "ngôn ngữ tốt" và "đúng mẫu" từ việc tạp chí uy tín. Nhóm phải tự kiểm và nêu ví dụ cụ thể.
- **Tính lại số liệu:** con số nào tính lại thì ghi cách tính.
- **Minh chứng có nguồn:** số trích dẫn, xếp hạng tạp chí, quy trình phản biện đều ghi nguồn và ngày tra.
- **Có gợi ý sửa:** mẫu theo 7 bước làm tốt điểm này: mỗi thiếu sót đi kèm gợi ý sửa cụ thể, cuối bài có bảng "Việc cần sửa chính". Báo cáo luận văn nên giữ cách làm này.
- **Kết luận có nội dung:** điểm trung bình, xếp loại, điểm mạnh, hạn chế, khuyến nghị; không chỉ ghi "đây là một bài báo tốt".

### 4.4 Tiêu chí đánh giá luận văn (39 tiêu chí theo 7 bước)

Khung chính là quy trình NCKH 7 bước (slide Bài 2). Số trang slide của từng căn cứ nằm ở [TRA_CUU.md](TRA_CUU.md). Các tiêu chí con lấy thêm từ phần tổng quan tài liệu (Bài 3), cách viết đề cương (Bài 4), mô hình toán và thuật toán (Bài 5, 5.1), đánh giá kết quả bằng thống kê (Bài 5, 5.2) và cấu trúc báo cáo chuẩn (Bài 5, 5.3).

> **Khác gì so với file mẫu đánh giá theo 7 bước?** File mẫu đó chấm một **đề cương**, còn ta chấm một **luận văn đã hoàn thành**, nên có điều chỉnh:
>
> - **Bước 4** chấm bản thiết kế nghiên cứu thể hiện trong luận văn (khung phân tích, phương pháp, thiết kế so sánh, mức độ thực hiện đúng kế hoạch).
> - **Bước 5–7** chấm trên kết quả thật, không phải kế hoạch. Bước 7 có nhiều tiêu chí nhất vì gồm cả phần viết báo cáo.
> - **Không chấm** lịch trình dự kiến và giới thiệu người nghiên cứu, vì hai mục này chỉ thuộc về đề cương.
> - Đặt vấn đề, lý thuyết liên quan và giả thiết chỉ chấm một lần ở Bước 1–3, không lặp lại ở Bước 4, để điểm trung bình không bị tính hai lần.
> - **Dữ liệu thứ cấp** là hai bộ dữ liệu công khai; **dữ liệu sơ cấp** là kết quả thực nghiệm do tác giả tự chạy.

| Mã | Tiêu chí | Căn cứ trong slide | Vị trí trong luận văn | Gói |
| --- | --- | --- | --- | --- |
| **Bước 1** | **Xác định vấn đề nghiên cứu** (6 tiêu chí) |  | **Mở đầu, Chương 1** | **B** |
| 1.1 | Xác định loại vấn đề: tình trạng thực tế hay mối liên hệ giữa các biến số | Bài 2 – Bước 1 | Mở đầu, 1.1 | B |
| 1.2 | Thu hẹp từ lĩnh vực xuống một vấn đề cụ thể, không quá rộng; tên đề tài phản ánh đúng nội dung | Bài 2 – Bước 1; Bài 4 – Đặt vấn đề | Tên đề tài, Mở đầu, 1.1 | B |
| 1.3 | Am hiểu vấn đề và các khái niệm liên quan; dùng thuật ngữ thống nhất | Bài 2 – Bước 1 | Mở đầu, 2.1–2.2 | B |
| 1.4 | Vấn đề có ý nghĩa thực tiễn và đóng góp; thu thập được dữ liệu; rút ra được kết luận; trình bày rõ ràng, chính xác, ngắn gọn | Bài 2 – Bước 1 (lưu ý) | Mở đầu, 1.1, 1.3 | B |
| 1.5 | Mục tiêu, đối tượng, phạm vi nghiên cứu rõ, cụ thể, kiểm tra được | Bài 4 – Đặt vấn đề | 1.2, 1.3 | B |
| 1.6 | Câu hỏi nghiên cứu được phát biểu rõ ràng, gắn với mục tiêu | Bài 4 – Câu hỏi NC | (không có) | B |
| **Bước 2** | **Tìm hiểu các khái niệm, lý thuyết và nghiên cứu liên quan** (5 tiêu chí) |  | **Chương 2** | **B** |
| 2.1 | Tóm tắt đủ lý thuyết và nghiên cứu trước: ai làm, phương pháp, mô hình, kết luận | Bài 2 – Bước 2; Bài 4 – Tổng quan | 2.1–2.4 | B |
| 2.2 | Chỉ dùng lý thuyết thật sự liên quan; sắp xếp từ tổng thể đến chi tiết | Bài 2 – Bước 2; Bài 3 – 3.3 | 2.3 | B |
| 2.3 | Đánh giá ưu, nhược điểm và rút bài học về phương pháp, không chỉ liệt kê | Bài 2 – Bước 2; Bài 3 – 3.3 | 2.3–2.4 | B |
| 2.4 | Chỉ ra điều đã biết, điều chưa biết; khoảng trống nghiên cứu dẫn đến mục tiêu | Bài 3 – 3.3, 3.4 | 2.5 | B |
| 2.5 | Chất lượng nguồn (mục tiêu, phạm vi, tác giả, người đọc, định dạng); độ cập nhật; khai thác tài liệu tiếng nước ngoài; trích dẫn đúng ngữ cảnh | Bài 2 – Bước 2; Bài 3 – 3.8 | Chương 2, TLTK | B |
| **Bước 3** | **Xây dựng giả thiết nghiên cứu** (3 tiêu chí) |  | **Không có mục riêng** | **D** |
| 3.1 | Có giả thiết dựa trên vấn đề và lý thuyết, xác định tiêu điểm, kiểm định được | Bài 2 – Bước 3 | (không có) | D |
| 3.2 | Phân loại giả thiết (mô tả, tương quan, giải thích); xác định biến độc lập (IV) và biến phụ thuộc (DV) | Bài 2 – Bước 3 | Suy ra từ 1.2, 2.5 | D |
| 3.3 | Giả thiết mạnh: phù hợp mục tiêu, kiểm định được, tốt hơn giả thiết cạnh tranh | Bài 2 – Bước 3 | Suy ra từ 1.2, 2.5 | D |
| **Bước 4** | **Xây dựng đề cương – thiết kế nghiên cứu** (4 tiêu chí) |  | **Chương 3** | **C, D** |
| 4.1 | Khung phân tích: từ khái niệm, lý thuyết tìm ra các biến thực tế; quy trình (framework) mạch lạc | Bài 2 – Bước 4 | 3.1, Hình 3.1 | D |
| 4.2 | Phương pháp nghiên cứu: mô hình, thuật toán mô tả đủ chi tiết, có cơ sở, so sánh với phương pháp đã có | Bài 4 – PPNC; Bài 5 – 5.1 | 3.1.7, Bảng 3.1 | C |
| 4.3 | Thiết kế so sánh công bằng giữa các mô hình (mô hình cơ sở, cùng điều kiện) | Bài 4 – PPNC; Bài 5 – 5.2 | 3.1.7, Chương 4 | C |
| 4.4 | Thực hiện đúng kế hoạch: các bước nêu trong mục tiêu và quy trình đề xuất được thực hiện đầy đủ | Bài 2 – Bước 4 | 1.2, 3.1.5, 3.1.6 | D |
| **Bước 5** | **Thu thập dữ liệu** (6 tiêu chí) |  | **Chương 3, mục 5.2** | **D** |
| 5.1 | Dữ liệu thứ cấp: nguồn phù hợp, mô tả đầy đủ bộ dữ liệu | Bài 2 – Bước 5; Bài 4 – PPNC | 3.1.1 | D |
| 5.2 | Dữ liệu sơ cấp (kết quả thực nghiệm): chuẩn bị cẩn thận, nêu đủ cấu hình để làm lại | Bài 2 – Bước 5 | 3.1.7, 4.3 | D |
| 5.3 | Cách chọn mẫu, loại dữ liệu, cách chia tập huấn luyện, xác thực và kiểm tra | Bài 4 – PPNC | 3.1.1, 5.2 | D |
| 5.4 | Tiền xử lý (lọc, chuẩn hóa, phân đoạn): tham số có căn cứ | Bài 4 – PPNC | 3.1.2–3.1.4 | D |
| 5.5 | Kiểm soát rò rỉ dữ liệu giữa tập huấn luyện và tập kiểm tra | Bài 5 – 5.2 | Hình 3.1, 3.1.3, 3.1.4, 5.2 | D |
| 5.6 | Đạo đức dữ liệu: dữ liệu sinh trắc, giấy phép bộ dữ liệu, quyền riêng tư | Bài 1 – đạo đức khoa học | 3.1.1, 5.3 | D |
| **Bước 6** | **Phân tích dữ liệu** (5 tiêu chí) |  | **3.1.8, Chương 4** | **C** |
| 6.1 | Kỹ thuật phân tích và độ đo phù hợp với dữ liệu và mục tiêu, định nghĩa đúng | Bài 2 – Bước 6; Bài 4 – PPNC | 3.1.8 | C |
| 6.2 | Phân tích thống kê: trung bình, độ lệch chuẩn, kiểm định (t-test), mức độ ảnh hưởng | Bài 2 – Bước 6; Bài 5 – 5.2 | Chương 4, 5.2 | C |
| 6.3 | Mô tả và so sánh kết quả đầy đủ, rõ ràng qua bảng và hình | Bài 5 – 5.3, mục 8 | 4.1 | C |
| 6.4 | Số liệu nhất quán giữa bảng, phần chữ và các chương; tính lại được | Bài 5 – 5.2 | Chương 4, 5.1 | C |
| 6.5 | Phân tích chi phí tính toán (thời gian, bộ nhớ) và khả năng triển khai | Bài 5 – 5.1 | 4.3, Bảng 4.5 | C |
| **Bước 7** | **Giải thích kết quả và viết báo cáo cuối cùng** (10 tiêu chí) |  | **Chương 4, 5, toàn văn** | **A, C** |
| 7.1 | Kết luận về giả thiết và mục tiêu; ý nghĩa với vấn đề nghiên cứu | Bài 2 – Bước 7 | 4.4, 5.1 | C |
| 7.2 | Lý giải phát hiện, so sánh với nghiên cứu trước và với lý thuyết | Bài 5 – 5.3, mục 8 | Chương 4 (phần thảo luận) | C |
| 7.3 | Phân biệt kết quả với kết luận, không khái quát quá mức | Bài 5 – 5.2 | 4.4, 5.1 | C |
| 7.4 | Ý nghĩa học thuật và thực tiễn; đóng góp rõ, có giá trị với người nghiên cứu tiếp và người làm thực tiễn | Bài 2 – Bước 7 | 5.1 | A |
| 7.5 | Hạn chế trung thực, đầy đủ; đề xuất và hướng phát triển nhất quán với kết quả | Bài 5 – 5.3, mục 9 | 5.2, 5.3 | A |
| 7.6 | Đủ thành phần báo cáo chuẩn, cấu trúc hợp lý, cân đối giữa các chương | Bài 5 – 5.3 | Toàn văn; đối chiếu Mục 4.5 của trang này | A |
| 7.7 | Danh sách viết tắt, mục lục, danh sách bảng và hình: đủ, đúng số thứ tự, đúng loại | Bài 5 – 5.3, mục 3–4 | tr. 5–10, Chương 4 | A |
| 7.8 | Ngôn ngữ, chính tả, văn phong khoa học | Bài 5 – 5.3 | Toàn văn | A |
| 7.9 | Tài liệu tham khảo và trích dẫn đúng chuẩn, không trùng, đủ thông tin | Bài 3 – 3.9, 3.10; Bài 5 – 5.3, mục 10 | tr. 68–70 | A |
| 7.10 | Trung thực khoa học: lời cam đoan; công bố liên quan gắn với luận văn | Bài 1 – đạo đức khoa học | tr. 4, 67 | A |

**Tránh nhầm số:** mã tiêu chí (ví dụ 5.2) trùng dạng với số mục trong luận văn. Trên trang này, "LV 5.2" là mục 5.2 của luận văn; số đứng một mình ở đầu dòng gợi ý hoặc trong cột Mã là tiêu chí. Khi viết báo cáo cũng ghi rõ "mục 5.2 của luận văn".

Sau 7 bước là phần **tổng hợp và kết luận chung** do cả nhóm chốt: điểm trung bình từng bước và chung, xếp loại, nội dung cần chỉnh sửa của mỗi bước, tính lặp của quy trình nghiên cứu.

#### Chỉ dành cho ai đã viết theo mã tiêu chí cũ (I–VIII, trước 22/12): bảng quy đổi sang mã mới

| Mã cũ | Mã mới | Mã cũ | Mã mới |
| --- | --- | --- | --- |
| I.1, I.7, I.8 | 1.4 | IV.1 | 6.3 |
| I.2, I.3 | 1.2 | IV.2 | 6.2 |
| I.4, I.5 | 1.5 | IV.3 | 7.1 |
| I.6 | 1.6 | IV.4 | 7.2 |
| II.1 | 1.3, 2.1 | IV.5 | 7.3 |
| II.2 | 2.1 | IV.6 | 6.4 |
| II.3 | 2.3 | IV.7 | 6.5 |
| II.4 | 2.3, 2.4 | V.1 | 7.1, 7.4 |
| II.5 | 2.4 | V.2 | 7.4 |
| II.6 | 2.2 | V.3, V.4 | 7.5 |
| II.7 | 2.5 | VI.1 | 7.6 |
| III.1 | 3.1–3.3 | VI.2 | 7.6 |
| III.2 | 4.1 | VI.3, VI.4 | 7.7 |
| III.3 | 5.1 | VI.5 | 7.8 |
| III.4 | 5.3 | VII.1–VII.3 | 7.9 |
| III.5 | 5.4 | VIII.1, VIII.3 | 7.10 |
| III.6 | 4.4, 5.2, 5.5 | VIII.2 | 5.6 |
| III.7 | 4.2 | IX | Kết luận chung |
| III.8 | 6.1 | 1.1 (mới) | Không có mã cũ |
| III.9 | 4.3 |  |  |

### 4.5 Đối chiếu cấu trúc luận văn với cấu trúc báo cáo chuẩn trong slide

Luận văn có 5 chương, slide quy định Đặt vấn đề + 4 chương. Dùng bảng này khi chấm tiêu chí 7.6 và để định vị khi đọc. Cột "Nhận xét sơ bộ" là phát hiện ban đầu, mỗi người phải tự kiểm lại.

| Cấu trúc chuẩn (slide Bài 5, 5.3) | Luận văn | Nhận xét sơ bộ | Tiêu chí liên quan |
| --- | --- | --- | --- |
| Lời cảm tạ | Lời cảm ơn, tr. 3 | Có | 7.6 |
| Tóm tắt (1 trang) | Không có | Thiếu; Mở đầu chỉ thay thế được một phần | 7.6 |
| Danh sách thuật ngữ viết tắt | tr. 7–8 | Xếp theo ABC, có giải nghĩa tiếng Việt; nhưng thiếu nhiều từ dùng trong bài (TCN, SNN, EER, FAR, FRR, GMM, SVM…) | 7.7 |
| Mục lục, danh sách bảng, biểu đồ, hình | tr. 5–10 | Danh sách hình chỉ có 1 hình; Bảng 4.3, 4.4, 4.6 thực chất là hình; đánh số mục Chương 4 bị trùng | 7.7 |
| Đặt vấn đề | Mở đầu + Chương 1 | Không có câu hỏi nghiên cứu | 1.6 |
| Chương 1. Tổng quan tài liệu và cơ sở lý thuyết | Chương 2 | LV 2.3 dài, ít liên quan; LV 2.4 thiếu bảng tổng hợp | 2.1–2.3 |
| Chương 2. Phương pháp nghiên cứu | Chương 3 | Không có giả thiết nghiên cứu; cách chia dữ liệu chỉ được nói ở LV 5.2 | 3.1, 5.3 |
| Chương 3. Kết quả và thảo luận | Chương 4 | Không có độ lệch chuẩn hay kiểm định; không so sánh với nghiên cứu trước | 6.2, 7.2 |
| Chương 4. Kết luận và đề nghị | Chương 5 | Có hạn chế và hướng phát triển khá đầy đủ | 7.4, 7.5 |
| Tài liệu tham khảo | tr. 68–70 | Đánh số kiểu IEEE, không theo ABC; [15] và [18] trùng nhau | 7.9 |
| Phụ lục | Không có | Không có siêu tham số hay kết quả chi tiết | 5.2, 7.6 |

### 4.6 Bảng tổng hợp điểm (Minh cập nhật)

**Bảng điểm: [BANG_DIEM.md](BANG_DIEM.md), lấy từ các file LaTeX.** Muốn đổi điểm thì sửa trong file `.tex` của mình.

## 5. Bảng cân đối khối lượng nội dung

Chỉ tính việc **đọc, phân tích, chấm điểm và viết nội dung**. Việc chung không tính vào 25% (Mục 5.3). Điểm khối lượng là ước lượng tương đối, không liên quan đến điểm đánh giá ở Mục 4.

### 5.1 Kết quả

| Gói | Người nhận | Bài báo | Tiêu chí luận văn | Viết phần tóm tắt và kết luận của báo cáo luận văn | **Tổng** | **Tỷ trọng** |
| --- | --- | --- | --- | --- | --- | --- |
| **A** | Đức Anh | Bài 3: 58 | 7 tiêu chí: 15 | — | **73** | **25,0%** |
| **B** | Minh | Bài 2: 52 | 11 tiêu chí: 22 | — | **74** | **25,3%** |
| **C** | Linh | Bài 1: 48 | 10 tiêu chí: 24 | — | **72** | **24,7%** |
| **D** | Loan | Bài 4: 46 | 11 tiêu chí: 21 | 6 | **73** | **25,0%** |
| **Cộng** |  | 204 | 39 tiêu chí: 82 | 6 | **292** | **100%** |

**Vì sao số tiêu chí luận văn không bằng nhau:** ai nhận bài báo khó hơn thì phần luận văn nhẹ hơn, và mỗi tiêu chí luận văn nặng nhẹ khác nhau (Mục 5.2).

Đây là ước lượng. Ai thấy phần mình nặng hơn hẳn thì báo nhóm sớm để chuyển 1–2 tiêu chí luận văn.

### 5.2 Cách tính

**Bài báo.** Cả 4 bài đều chấm 39 tiêu chí nên phần chấm và viết bằng nhau; khác nhau ở độ dài, độ khó và lượng việc phải kiểm chứng.

| Bài | Chấm và viết 39 tiêu chí | Đọc | Độ khó và kiểm chứng | Tổng |
| --- | --- | --- | --- | --- |
| Bài 3 – OrdCon (A) | 30 | 11 | 17: 26 công thức, 10 bảng, tính lại số liệu | **58** |
| Bài 2 – Archana (B) | 30 | 11 | 11: sai công thức, bảng và chữ không khớp, phải chuyển tiêu chí cho bài tổng quan | **52** |
| Bài 1 – Shen (C) | 30 | 12 | 6: ít toán, phải chuyển tiêu chí cho bài tổng quan, kiểm một số phát biểu | **48** |
| Bài 4 – FedAU (D) | 30 | 6 | 10: khái niệm federated learning, định lý, bảng và chữ không khớp, thiếu phụ lục | **46** |

**Luận văn.** Mỗi tiêu chí tính 1 (kiểm một chỗ), 2 (đọc và lập luận trên một mục) hoặc 3 (đối chiếu nhiều chỗ, tính lại, đọc toàn văn).

| Gói | Mức 1 | Mức 2 | Mức 3 | Tổng |
| --- | --- | --- | --- | --- |
| **A** (7) | — | 7.4, 7.5, 7.6, 7.7, 7.9, 7.10 | 7.8 | **15** |
| **B** (11) | 1.1, 1.6 | 1.2, 1.3, 1.4, 1.5, 2.1, 2.2, 2.3 | 2.4, 2.5 | **22** |
| **C** (10) | — | 6.2, 6.3, 6.5, 7.1, 7.2, 7.3 | 4.2, 4.3, 6.1, 6.4 | **24** |
| **D** (11) | 3.2, 5.6 | 3.1, 3.3, 4.1, 4.4, 5.1, 5.2, 5.3, 5.4 | 5.5 | **21** |

Những việc ai cũng làm như nhau thì không đưa vào bảng: đọc chéo 1 báo cáo, viết nhận xét chung cho bước của mình, gửi câu hỏi vấn đáp, sửa theo góp ý.

### 5.3 Việc chung do Minh phụ trách (không tính vào 25%)

| Việc | Làm khi nào |
| --- | --- |
| Dựng Template 1 (bài báo) | Đầu tiên |
| Dựng Template 2 (luận văn) và tạo file luận văn dùng chung | Đầu tiên |
| Soạn câu mở đầu phần khai báo AI, rà lại khai báo của cả nhóm | Trong lúc cả nhóm viết |
| Nhắc tiến độ, chủ trì buổi họp chốt luận văn | Khi đủ 39 tiêu chí luận văn |
| Nhập và kiểm điểm trung bình cả 5 báo cáo (Mục 4.6) | Sau khi có đủ điểm |
| Ghép báo cáo luận văn từ phần của 4 người | Sau buổi họp chốt |
| Tổng hợp bộ câu hỏi vấn đáp | Sau khi mỗi người gửi câu hỏi |
| Bảng phân công cuối kỳ (nhiệm vụ, tỷ lệ hoàn thành) | Trước khi nộp |
| Soát hình thức, chạy `python tools/dong_goi.py` để tạo gói nộp, nộp | Cuối cùng, trong ngày 28/12 |

Ở các việc chung, Minh chỉ ghép và soát hình thức. Nội dung và điểm của phần nào thì người phụ trách phần đó chịu trách nhiệm.

## 6. Cách phối hợp phần luận văn

### 6.1 Ranh giới (tránh làm trùng hoặc bỏ sót)

| Nội dung | Ai phụ trách | Ghi chú |
| --- | --- | --- |
| Trích dẫn trong Chương 2 có đúng ngữ cảnh không | B (2.5) | Kiểm nội dung: tài liệu được trích có thật sự nói điều luận văn viết không |
| Định dạng TLTK, tài liệu trùng lặp, thông tin xuất bản | A (7.9) | Kiểm hình thức danh mục TLTK |
| Cách chia dữ liệu và rủi ro rò rỉ (kể cả phần nằm ở mục 5.2 luận văn) | D (5.3, 5.5) | Khi viết 7.5 về hạn chế, A chỉ dẫn chiếu sang phát hiện của D |
| Khoảng trống và giả thiết nghiên cứu | B (2.4), D (3.1–3.3), C (7.1) | B đánh giá khoảng trống nghiên cứu ở LV 2.5. D rút ra các giả thiết ngầm từ mục tiêu và khoảng trống; C dùng đúng các giả thiết đó để nhận xét kết quả xác nhận hay bác bỏ điều gì. **D làm phần này trước và gửi C**, vì C cần để viết 7.1 |
| Nhận xét chung của từng bước | B (Bước 1, 2), D (Bước 3, 5), C (Bước 4, 6), A (Bước 7) | 1–2 câu nhận xét và nội dung cần chỉnh sửa của bước. Với Bước 4 và 7 có hai người chấm, người viết hỏi ý người còn lại |
| Mục tiêu so với kết quả | B (1.5), D (4.4), C (7.1) | B: mục tiêu viết thế nào. D: bước nào nêu ra mà không làm. C: kết quả có đạt mục tiêu không |
| Thiếu siêu tham số | D (5.2), C (4.2) | D chấm khả năng làm lại thí nghiệm; C chấm phần mô tả kiến trúc mô hình |
| Dùng từ quá mạnh trong LV 5.1 | C (7.3) | A viết 7.4 về đóng góp thì dẫn chiếu sang C |

### 6.2 Sản phẩm của mỗi người cho phần luận văn

1. Ghi mọi phát hiện vào **Sổ phát hiện chung** (Mục 9).
2. Điền **các dòng tiêu chí của mình** trong bảng đánh giá luận văn: lý giải có dẫn chứng trang, mục, bảng hoặc công thức; mức đánh giá; **điểm 1–5**.
3. Mỗi điểm từ 3 trở xuống kèm **một đề xuất cụ thể**.
4. Đọc lướt toàn bộ luận văn (Mở đầu, phần mở của mỗi chương, LV 4.4 và LV 5.1) để đi vấn đáp.

### 6.3 Khung báo cáo luận văn (Minh ghép trên Template 2)

| Phần trong báo cáo | Người viết |
| --- | --- |
| Trang bìa, tiêu chí đánh giá, thang điểm đánh giá | Có sẵn trong Template 2 |
| Thông tin luận văn, tóm tắt luận văn | D, file `thong_tin_tom_tat.tex` |
| Bảng đánh giá chi tiết: 39 tiêu chí theo 7 bước | 4 người điền tiêu chí của mình; nhận xét chung của bước theo Mục 6.1 |
| Tổng hợp điểm đánh giá | Điểm tự tính; người viết nhận xét chung của bước ghi nội dung cần chỉnh sửa |
| Kết luận chung | Cả nhóm chốt ở buổi họp luận văn, D viết vào `ket_luan.tex` |
| Tài liệu tham khảo, khai báo sử dụng công cụ AI | Mỗi người ghi vào `nguon_ai.tex` của mình |

## 7. Nhiệm vụ chi tiết từng gói

> Các "gợi ý điểm cần soi" dưới đây là nhận xét ban đầu, có dùng AI hỗ trợ đọc tài liệu. Mỗi người **phải tự kiểm lại trong bản gốc** trước khi đưa vào báo cáo, tự quyết định điểm, và ghi việc dùng AI vào mục khai báo.

### A (Đức Anh) – Bài 3 (OrdCon) + Luận văn 7.4–7.10

**Nhiệm vụ**

- Viết trọn báo cáo đánh giá Bài 3: 39 tiêu chí có điểm (Mục 4.1), điểm trung bình (Mục 4.2).
- Chấm và viết lý giải 7 tiêu chí luận văn: 7.4–7.10.
- Viết nhận xét chung và nội dung cần chỉnh sửa cho Bước 7 (hỏi thêm ý C về 7.1–7.3).
- Đọc chéo: báo cáo Bài 2 (của B).

**Gợi ý điểm cần soi – Bài 3**

- I.5.3, III.2: tóm tắt nói OrdCon giảm MAE khoảng 1,38 khi đánh giá chéo bộ dữ liệu, nhưng tính lại từ Bảng IV chỉ được khoảng 1,09 (so với đối thủ tốt nhất từng cột) hoặc 1,28 (so với RNC). Con số +1,87% cho AIFR (Bảng VII) thì khớp.
- I.6.4: phần AIFR dùng GAN sinh ảnh ở mọi nhóm tuổi, trong khi nhiều baseline không dùng, nên so sánh có thể chưa công bằng.
- I.6.2: không có độ lệch chuẩn hay kiểm định thống kê. I.5.4: ablation (Bảng IX, X) chỉ chạy trên AgeDB.
- III.4: ký hiệu trong công thức (13)–(16) thiếu nhất quán (dùng x thay cho z, L_proxy thiếu log); độ đo mới được gọi là "matrix" thay cho "metric" ở nhiều chỗ (tr. 2, 7, 13); tác giả tự nói phần chứng minh lý thuyết nằm ngoài phạm vi bài (tr. 2).
- III.4: ở AIFR, λ_grl được nói là "tăng dần" sau epoch 500 theo công thức (26); nhưng với γ = 10 và t là epoch thì giá trị gần như bằng 1 ngay (tr. 8).
- I.6.5: chi phí huấn luyện lớn: ở bước pre-training, batch 4096, 400 epoch cho ước lượng tuổi và 1000 epoch cho AIFR; có dùng nhiều GPU nhưng không nêu loại GPU hay thời gian chạy (tr. 8). II.8.2: không nói có công bố mã nguồn của OrdCon.
- II.1, II.3, IV: file được giao là bản arXiv dùng template "Journal of LaTeX Class Files", nhưng bài đã được đăng trên IEEE Transactions on Information Forensics and Security, tập 20, 2025 ([TRA_CUU.md](TRA_CUU.md)). Đừng chấm như một bài chưa công bố.
- II.8.2.1: tuyên bố "đầu tiên" (tr. 2, "To the best of our knowledge…") cần kiểm lại.
- III.6: có một đoạn ngắn về quyền riêng tư của thông tin tuổi (tr. 13), nhưng không bàn về nguy cơ giám sát, nguồn ảnh căn cước của MORPH II hay mất cân bằng giới tính, chủng tộc.

**Gợi ý điểm cần soi – Luận văn**

- 7.4: đóng góp tác giả nêu là khung đánh giá nhiều mô hình và dùng lỗi tái tạo của mô hình sinh để xác thực (LV 5.1, tr. 61–63). Tác giả tự giới hạn đúng mức khi nói chưa đủ cơ sở triển khai trên thiết bị đeo (điểm mạnh).
- 7.5: LV 5.2 nêu 7 hạn chế, viết thẳng thắn (điểm mạnh), gồm cả việc chưa chạy lặp và chưa kiểm định; nhưng cách chia dữ liệu lẽ ra phải nằm ở Chương 3. Hướng phát triển ở LV 5.3 bám sát các hạn chế.
- 7.6: không có trang Tóm tắt, không có Phụ lục (đối chiếu Mục 4.5).
- 7.7: đánh số mục Chương 4 bị trùng (4.1, 4.2, 4.1, 4.2, 4.3, 4.4); Bảng 4.3, 4.4, 4.6 thực chất là hình; danh sách hình chỉ có 1 hình; tiêu đề đầu trang của trang 67 (Danh mục công bố) ghi nhầm "CHƯƠNG 4. MÔ HÌNH ĐỀ XUẤT VÀ THỰC NGHIỆM"; danh mục viết tắt thiếu nhiều từ.
- 7.8: lỗi chính tả "PPG-Dialia" (tr. 9, 50, 51), "tính hiệu" (tr. 10, 27, 64), "quan học" (tr. 10, 27), "Contrasitve", "Triple Loss", "Regresion" (tr. 15), "bộ dữ được giới thiệu" (tr. 28), "được được accepted" (tr. 67); dấu thập phân lúc chấm (Chương 4) lúc phẩy (Chương 5).
- 7.9: điểm đạt là cả 35 tài liệu đều được trích trong bài. Điểm chưa đạt: [15] và [18] trùng nhau; [10] còn sót ký tự LaTeX; [33] ghi nơi đăng là "Circulation, vol. 101" (có vẻ là trích dẫn chung của PhysioNet, không phải của bộ dữ liệu, cần kiểm); [34], [35] khác định dạng với phần còn lại.
- 7.10: có lời cam đoan (tr. 4). Bài FDSE 2025 nói về mô hình lai CNN–LSTM, nhưng luận văn không có mô hình này và không giải thích quan hệ giữa hai công trình.

### B (Minh) – Bài 2 (Archana) + Luận văn Bước 1, 2

**Nhiệm vụ**

- Viết trọn báo cáo đánh giá Bài 2: 39 tiêu chí có điểm (Mục 4.1, chuyển tiêu chí cho bài tổng quan), điểm trung bình (Mục 4.2).
- Chấm và viết lý giải 11 tiêu chí luận văn: 1.1–1.6, 2.1–2.5.
- Viết nhận xét chung và nội dung cần chỉnh sửa cho Bước 1 và Bước 2.
- Đọc chéo: báo cáo Bài 1 (của C).

**Gợi ý điểm cần soi – Bài 2**

- I.4: không có phương pháp tổng quan: không nêu cơ sở dữ liệu tìm kiếm, từ khóa, tiêu chí chọn hay loại bài.
- III.4, II.5: sai công thức ở Mục 2: IoU bị đảo tử và mẫu, Dice dùng phép hợp ở tử số trong khi phần chữ lúc nói "false positives and false negatives", lúc nói "true positives and false positives" (tr. 5); SSIM đặt ngoặc sai; chỉ số ở MSSIM không thống nhất; IoU chỉ được mô tả cho bounding box.
- I.2: xếp nhóm lẫn lộn: Shankar (GLCM, GLRM, LBP + ANN) không phải học sâu; Zhou (chẩn đoán lỗi ổ trục, tr. 8) không phải xử lý ảnh.
- III.5: bảng và phần chữ không khớp: MPR-CNN (Jiang 2021) được nêu ở tóm tắt (tr. 1), trong bảng (tr. 10) và phần thảo luận (tr. 27), nhưng không được mô tả trong phần chữ của mục khử nhiễu. Mô hình của Sori và cộng sự (2021) thì có được mô tả, nhưng mang ba tên khác nhau: "DR-Net" (tr. 8), "DFT-Net" (tr. 1, 10, 27) và "DFD-Net" trong danh mục tài liệu (tr. 33). Phần thảo luận chủ yếu lặp lại bảng.
- I.5.6, I.6.2: phần chữ khen các kết quả 99–100% mà không bình luận về overfitting (Table 5, tr. 17 có cảnh báo cho kết quả 100%); không so sánh trên benchmark chung.
- I.3, I.1: bài đăng năm 2024 nhưng không bàn về ViT, Transformer hay mô hình diffusion; TLTK chủ yếu từ 2020–2022.
- II.5: lỗi trích dẫn "Chunwei Tiana", "Peng et al. March 2020" (tr. 8), "et al. et al." (tr. 26); văn phong nhiều từ sáo rỗng.
- II.1: tạp chí uy tín nhưng chất lượng bài thấp. Đây là điểm đáng bàn trong kết luận; điểm II.1 cao không kéo theo các tiêu chí khác cao.

**Gợi ý điểm cần soi – Luận văn, Bước 1**

- 1.1: thực chất là nghiên cứu mối liên hệ giữa loại mô hình và hiệu năng nhận dạng, xác thực, nhưng luận văn không tự nêu.
- 1.2: tên đề tài là "xây dựng mô hình nhận dạng", nhưng đóng góp thực tế là một benchmark nhiều mô hình và ý tưởng dùng lỗi tái tạo cho xác thực.
- 1.3: phân biệt rõ nhận dạng 1:N và xác thực 1:1 (điểm mạnh); nhưng PPG lúc gọi "cảm biến nhịp tim quang học", lúc gọi "quang thể tích đồ", lúc gọi "quang thể tích".
- 1.5: năm mục tiêu ở LV 1.2 mô tả việc sẽ làm hơn là kết quả đo được; LV 1.3 phần lớn lặp lại LV 1.2.
- 1.6: toàn văn không có câu hỏi nghiên cứu.

**Gợi ý điểm cần soi – Luận văn, Bước 2**

- 2.1, 2.3: LV 2.4 kể từng nghiên cứu, thường chỉ nói "độ chính xác cao", "vượt trội" mà không nêu con số; không có bảng tổng hợp (bộ dữ liệu, số người, phương pháp, kết quả).
- 2.2: LV 2.3 dài về các ứng dụng y sinh của PPG, ít liên quan trực tiếp đến sinh trắc học.
- 2.4: khoảng trống ở LV 2.5 nói mô hình sinh chưa được dùng trực tiếp cho định danh; cần so với [1] (Ghorbani), vốn đã dùng PCA-Reconstruction cho nhận dạng như chính luận văn kể ở tr. 42. Điểm mới nằm ở *mô hình sinh có điều kiện*, chưa phải ở ý tưởng lỗi tái tạo nói chung.
- 2.5: [18] được trích cho ảnh hưởng của tuổi tác (tr. 21) nhưng là bài đo huyết áp; [29] được mô tả là "tái tạo PPG từ tín hiệu cảm biến nhịp tim quang học" (tr. 25), tức là từ PPG ra PPG, trong khi tên bài là GAN tăng cường dữ liệu để phát hiện rung nhĩ.

### C (Linh) – Bài 1 (Shen) + Luận văn 4.2, 4.3, Bước 6, 7.1–7.3

**Nhiệm vụ**

- Viết trọn báo cáo đánh giá Bài 1: 39 tiêu chí có điểm (Mục 4.1, chuyển tiêu chí cho bài tổng quan), điểm trung bình (Mục 4.2).
- Chấm và viết lý giải 10 tiêu chí luận văn: 4.2, 4.3, 6.1–6.5, 7.1–7.3.
- Viết nhận xét chung và nội dung cần chỉnh sửa cho Bước 4 (hỏi thêm ý D về 4.1, 4.4) và Bước 6.
- Đọc chéo: báo cáo Bài 4 (của D).

**Gợi ý điểm cần soi – Bài 1**

- I.4: tổng quan tường thuật, không nêu cách tìm và chọn tài liệu.
- I.3, I.6.3: tự trích dẫn nhiều: có ít nhất 17/121 tài liệu do chính các tác giả viết; nhiều ví dụ ứng dụng là công trình của nhóm tác giả.
- I.1, I.3: đến nay đã lỗi thời: dành nhiều trang cho SAE, DBN, DBM; hầu như không nói về U-Net, không có ResNet. Khi chấm nên tách hai góc nhìn: giá trị lúc công bố (2017) và giá trị hiện nay.
- III.4, II.5: một số phát biểu thiếu chính xác:
    - "sâu" nghĩa là hơn hai lớp (tr. 5);
    - phát biểu định lý xấp xỉ vạn năng (tr. 5);
    - nhận định kiến trúc sâu ít tham số hơn nên huấn luyện được với dữ liệu nhỏ (tr. 5);
    - mô hình của Dou và cộng sự bị gọi là "3D fully connected network" (tr. 18–19, đúng ra là fully convolutional).
- I.5.x: không có bảng tổng hợp định lượng giữa các nghiên cứu được điểm.
- III.6: có nhắc tính "hộp đen" của mô hình (tr. 22) nhưng rất ngắn; ít bàn về kiểm định lâm sàng, thiên lệch và rò rỉ dữ liệu.
- Điểm mạnh: phần nền tảng viết rõ, tạp chí uy tín, có công bố xung đột lợi ích.

**Gợi ý điểm cần soi – Luận văn, Bước 4 và 6**

- 4.2: Bảng 3.1 mô tả kiến trúc TCN, cAE, cGAN, Diffusion ở mức khái quát; các mô hình học máy chỉ ghi tên hàm của scikit-learn; không đưa công thức của triplet loss, contrastive loss hay cách tính lỗi tái tạo (cơ chế triplet loss chỉ được giải thích bằng lời ở tr. 55).
- 4.3: các baseline học máy chạy thẳng trên 512 điểm tín hiệu, không trích đặc trưng, nên rất yếu (LR chỉ 0,104, gần mức ngẫu nhiên 0,071); các mô hình một lớp có AUC khoảng 0,51–0,63. So sánh với học sâu vì thế chưa công bằng.
- 6.1: Precision, Recall, F1 được định nghĩa cho từng người dùng nhưng không nói cách gộp thành một số. Cột Accuracy và Recall giống hệt nhau ở mọi mô hình, là dấu hiệu của weighted recall (luôn bằng Accuracy), nên cột Recall không thêm thông tin.
- 6.2: chỉ chạy 1 lần, không có độ lệch chuẩn, kiểm định hay khoảng tin cậy; Diffusion và SNN-T chỉ chênh 0,005 Accuracy trên PPG-DaLiA thì chưa đủ để kết luận. Lưu ý: tác giả **tự thừa nhận** điều này ở LV 5.2 (tr. 64), nên ghi nhận sự trung thực nhưng vẫn chấm theo việc chưa làm.
- 6.4: tính lại: EER của Diffusion giảm so với SNN-T trên ScientISST MOVE là (0,103 − 0,061)/0,103 ≈ **40,8%**, trong khi luận văn ghi 39,8% (tr. 57 và 62). Các con số 27,8%, 57,5 lần và 70,7 lần thì khớp.
- 6.5: có so sánh tham số, FLOPs, độ trễ (điểm mạnh); nhưng Bảng 4.5 thiếu đơn vị ở dòng Parameters (triệu) và không nêu tên CPU.

**Gợi ý điểm cần soi – Luận văn, Bước 7**

- 7.1: không có giả thiết tường minh nên không thể nói kết quả xác nhận hay bác bỏ điều gì; dùng H1–H3 của D để nhận xét.
- 7.2: phần thảo luận có lý giải theo cơ chế mô hình (điểm mạnh), nhưng **Chương 4 và 5 không có trích dẫn nào**, tức là không so sánh với các nghiên cứu đã tổng quan ở Chương 2.
- 7.3: LV 5.1 dùng từ "chứng minh" (tr. 62, 63) trong khi chỉ chạy 1 lần. Xác thực mới thử với người giả mạo là người dùng khác trong cùng bộ dữ liệu; tác giả có nêu ở LV 5.2 và LV 5.3. Ngược lại, tr. 59 viết thận trọng, không khái quát quá mức về hai bộ dữ liệu (điểm mạnh).

### D (Loan) – Bài 4 (FedAU) + Luận văn Bước 3, 4.1, 4.4, Bước 5 + Phần tóm tắt và kết luận của báo cáo luận văn

**Nhiệm vụ**

- Viết trọn báo cáo đánh giá Bài 4: 39 tiêu chí có điểm (Mục 4.1), điểm trung bình (Mục 4.2).
- Chấm và viết lý giải 11 tiêu chí luận văn: 3.1–3.3, 4.1, 4.4, 5.1–5.6. Làm Bước 3 trước và gửi C các giả thiết H1–H3 ngay khi xong.
- Viết nhận xét chung và nội dung cần chỉnh sửa cho Bước 3 và Bước 5.
- Viết hai phần nội dung của báo cáo luận văn (`thong_tin_tom_tat.tex`, `ket_luan.tex`): **thông tin và tóm tắt luận văn**, và **kết luận chung** (theo ý cả nhóm chốt ở buổi họp luận văn).
- Đọc chéo: báo cáo Bài 3 (của A).

**Gợi ý điểm cần soi – Bài 4**

- I.4, I.6.5: giả định mạnh: phải biết trước dữ liệu nào sẽ bị yêu cầu "quên" để huấn luyện mô-đun phụ trong lúc học, khác với thực tế khi yêu cầu xóa đến bất ngờ.
- I.6.2, II.6.2: chỉ "quên" ở lớp cuối; bộ trích xuất đặc trưng vẫn đã học từ dữ liệu cần xóa, nên có thể vẫn lộ thông tin qua đặc trưng.
- III.4: Định lý 1 chỉ khẳng định *tồn tại* α, β, không cho cách chọn; chứng minh nằm ở phụ lục không có trong file.
- I.5.1, I.5.3: tóm tắt và phần cài đặt nói có CIFAR100 nhưng Bảng 1 không có; FedRecovery có ở Bảng 2 nhưng không có ở Bảng 1; kết quả MIA không có trong phần chính.
- II.5: mâu thuẫn và lỗi chữ: Class-dis vừa "excel in unlearning classes" vừa "not suitable for unlearning samples and entire classes" (tr. 6); nói "two conclusions" nhưng liệt kê ba; FMU bị gọi là "Finetuning Model Update" và FedAU là "Federated Adaptive Unlearning" (tr. 7).
- I.5.6: unlearning mẫu chỉ được mô phỏng bằng backdoor; chỉ 10 client; bài không nêu phần cứng khi báo cáo thời gian.
- Về phụ lục: chỗ nào bài dẫn sang phụ lục thì ghi rõ "không kiểm chứng được vì file không có phụ lục"; chỉ dùng KĐG khi cả tiêu chí phụ thuộc vào phụ lục.
- Điểm mạnh: ý tưởng đơn giản, chi phí unlearning rất thấp, Bảng 1 có độ lệch chuẩn, đăng ở IJCAI (hạng A*).

**Gợi ý điểm cần soi – Luận văn, Bước 3**

- 3.1: toàn văn không xuất hiện từ "giả thiết" hay "giả thuyết" nghiên cứu. Có thể rút ra ba giả thiết ngầm (D kiểm lại và viết theo cách của mình):
    - H1: mô hình học sâu nhận dạng, xác thực tốt hơn học máy truyền thống trên PPG cổ tay.
    - H2: lỗi tái tạo có điều kiện theo danh tính phân biệt được mẫu hợp lệ với mẫu giả mạo.
    - H3: học độ đo hợp với nhận dạng, mô hình sinh hợp với xác thực.
- 3.2: cả ba đều là giả thiết giải thích. IV là loại mô hình; DV là Accuracy, F1, AUC, EER.
- 3.3: giả thiết cạnh tranh chưa được xét: học sâu hơn vì baseline không được trích đặc trưng; kết quả cao vì dữ liệu huấn luyện và kiểm tra cùng phiên đo.

**Gợi ý điểm cần soi – Luận văn, Bước 4**

- 4.1: framework ở Hình 3.1 mạch lạc, theo mô-đun; nhưng không nối các biến đo với giả thiết hay câu hỏi nào.
- 4.4: mục tiêu thứ hai ở LV 1.2 nêu quy trình gồm "trích xuất đặc trưng", nhưng LV 3.1.6 nói bước này không được khai thác; LV 3.1.5 (tăng cường dữ liệu) cũng không áp dụng. Hình 3.1 có ghi "tùy chọn" và tác giả nói rõ là không dùng (điểm cộng về trung thực), song hai mục này vẫn chiếm khoảng 4 trang.

**Gợi ý điểm cần soi – Luận văn, Bước 5**

- 5.1: mô tả hai bộ dữ liệu khá kỹ (thiết bị, hoạt động, số người, 64 Hz). Đối chiếu tần số lấy mẫu, thời lượng với bài công bố gốc.
- 5.2: không có epoch, learning rate, batch size, margin, seed hay phần cứng huấn luyện ở bất kỳ đâu; không công bố mã nguồn.
- 5.3: loại ID06 và 93JD vì thiếu dữ liệu, còn 14 và 16 người (có lý do, điểm đạt). Cách chia theo thời gian chỉ xuất hiện ở LV 5.2 (tr. 63), không nêu tỷ lệ; tập xác thực để chọn ngưỡng không được mô tả ở Chương 3.
- 5.4: hai bộ dữ liệu dùng dải lọc khác nhau (0,1–10 Hz và 0,35–20 Hz), có giải thích bằng lời nhưng không có thí nghiệm so sánh; không nêu bậc bộ lọc Butterworth, cũng không nói lọc một chiều hay zero-phase. Cửa sổ 8 giây có lập luận hợp lý.
- 5.5: ba chỗ cần đối chiếu với nhau:
    - Công thức 3.1–3.4 (tr. 36) tính Z-score trên từng đoạn tín hiệu, nhưng cùng trang lại viết tham số "chỉ được ước lượng từ tập huấn luyện".
    - Phần chữ (tr. 37) nói cửa sổ trượt áp dụng độc lập trên từng tập, nhưng **Hình 3.1** vẽ chuẩn hóa và phân đoạn **trước** khi tách tập huấn luyện và kiểm tra.
    - Hai tập lấy từ cùng một chuỗi ghi (tr. 63) nên kết quả có thể lạc quan; tác giả có thừa nhận.
- 5.6: chỉ nhắc một lần việc ẩn danh dữ liệu của ScientISST MOVE (tr. 30) và bảo vệ mẫu sinh trắc ở hướng phát triển (tr. 66); không nói về giấy phép hai bộ dữ liệu hay đồng thuận của người tham gia.

## 8. Hai template báo cáo độc lập (Minh dựng)

Hai loại công trình có hai bộ tiêu chí khác nhau, nên dùng **hai file template riêng**, không gộp và không chép bảng từ file này sang file kia. Phần dùng chung chỉ gồm thang điểm (Mục 4.2) và định dạng (Mục 8.3).

|  | **Template 1 – Bài báo** | **Template 2 – Luận văn** |
| --- | --- | --- |
| Tên file (trong [bao_cao/template](../bao_cao/template/)) | `Template_BaiBao.tex` | `Template_LuanVan.tex` |
| Dùng cho | 4 báo cáo, mỗi người một thư mục | 1 báo cáo, chia file riêng cho từng người ([bao_cao/README.md](../bao_cao/README.md)) |
| Tiêu chí | 39 tiêu chí, phần I–IV (Mục 4.1) | 39 tiêu chí, 7 bước (Mục 4.4) |
| Các cột | STT · Tiêu chí đánh giá · Lý giải dựa vào nội dung của bài báo · Đánh giá (điểm, mức, nhận xét ngắn) | Mã · Tiêu chí đánh giá · Đối chiếu với nội dung luận văn · Đánh giá (điểm, mức, nhận xét ngắn) |
| Dòng đặc biệt | Dòng tên phần và 5 dòng tiêu đề nhóm (I.5, I.6, II.2, II.6, II.8) ghi điểm trung bình | 7 dòng tên bước, có nhận xét chung và điểm trung bình bước |
| Bảng tổng hợp | 4 phần + điểm trung bình chung | 7 bước + điểm trung bình chung + nội dung cần chỉnh sửa |
| Phần riêng | Thông tin công bố; khuyến nghị (chấp nhận / sửa nhỏ / sửa lớn / từ chối) | Tóm tắt luận văn; nhận xét chung từng bước; tính lặp của quy trình |

### 8.1 Template 1: báo cáo bài báo (`BaoCao_Paper01` … `BaoCao_Paper04`)

**Bìa khổ dọc, toàn bộ phần sau khổ ngang.**

1. **Trang bìa:** trường, khoa, logo, tên báo cáo, tên bài báo, môn học, giảng viên, nhóm và lớp. Danh sách thành viên nằm ở bảng phân công.
2. **Thông tin bài báo:** tên bài, tác giả, nơi công bố, xếp hạng, loại bài báo, lượt trích dẫn (có nguồn trong tài liệu tham khảo).
3. **Thang điểm đánh giá** (ngắn, lấy từ Mục 4.2).
4. **Bảng đánh giá chi tiết**, 4 cột: STT | Tiêu chí đánh giá | Lý giải dựa vào nội dung của bài báo | **Đánh giá**. Cột Đánh giá ghi điểm (ví dụ 4/5), mức và một nhận xét ngắn. Dòng tên phần và dòng tiêu đề nhóm ghi điểm trung bình.
5. **Tổng hợp điểm đánh giá:** Phần | Nội dung đánh giá | Số tiêu chí | Điểm trung bình | Xếp loại; dòng cuối là điểm toàn bài.
6. **Kết luận chung:** bảng gồm kết quả đánh giá, nhận định chung, ưu điểm, hạn chế, đề xuất, giá trị tham khảo và khuyến nghị.
7. **Tài liệu tham khảo.**
8. **Khai báo sử dụng công cụ AI.**

### 8.2 Template 2: báo cáo luận văn (`BaoCao_LuanVan`)

**Bìa khổ dọc, toàn bộ phần sau khổ ngang.** Bố cục giống Template 1, còn tiêu chí và cách đánh giá là riêng cho luận văn.

1. **Trang bìa:** như Template 1, tên báo cáo là "BÁO CÁO ĐÁNH GIÁ LUẬN VĂN".
2. **Thông tin luận văn:** tên đề tài, loại công trình, cơ sở đào tạo, thời gian hoàn thành, quy mô, công bố liên quan.
3. **Tóm tắt luận văn** bằng lời của nhóm: bài toán, mục tiêu, dữ liệu, phương pháp, kết quả, đóng góp.
4. **Tiêu chí đánh giá:** bảng 7 bước và trọng tâm đánh giá của từng bước.
5. **Thang điểm đánh giá** (lấy từ Mục 4.2).
6. **Bảng đánh giá chi tiết**, 4 cột: Mã | Tiêu chí đánh giá | Đối chiếu với nội dung luận văn | **Đánh giá**. Cột Đánh giá ghi điểm, mức và một nhận xét ngắn. Mỗi bước mở đầu bằng dòng ghi tên bước, 1–2 câu nhận xét chung và **điểm trung bình bước**.
7. **Tổng hợp điểm đánh giá:** Bước | Nội dung đánh giá | Số tiêu chí | Điểm trung bình | Xếp loại | Nội dung cần chỉnh sửa; dòng cuối là điểm toàn luận văn.
8. **Kết luận chung:** bảng gồm kết quả đánh giá, nhận định chung, ưu điểm, hạn chế, đề xuất, tính lặp của quy trình và giá trị tham khảo.
9. **Tài liệu tham khảo.**
10. **Khai báo sử dụng công cụ AI.**

Ai viết phần nào: xem Mục 6.3.

### 8.3 Định dạng chung cho cả hai template

- Times New Roman 13, giãn dòng 1,5; trang bìa khổ dọc, toàn bộ phần sau khổ ngang.
- Mỗi dòng tiêu chí có lý giải khoảng 3–8 dòng, kèm vị trí dẫn chứng.
- Điểm căn giữa, in đậm; điểm trung bình ghi 2 chữ số thập phân, dùng dấu phẩy.
- Mỗi bảng có đề mục riêng, tự sinh từ template; thuật ngữ thống nhất trong cả 5 báo cáo.
- Không ghi các câu kiểu "dựa theo slide" hay "theo mẫu" trong nội dung báo cáo.

### 8.4 Kiểm tra template trước khi gửi nhóm (đã xong)

- [x] Template 1 đủ 39 dòng chấm điểm (I: 15, II: 14, III: 9, IV: 1) và 5 dòng tiêu đề nhóm
- [x] Template 2 đủ 39 dòng chấm điểm (6, 5, 3, 4, 6, 5, 10) và 7 dòng tên bước
- [x] Cả hai có điểm trong cột Đánh giá, dòng điểm trung bình, bảng tổng hợp và bảng thang điểm
- [x] Dòng tiêu đề của bảng tự lặp lại khi sang trang; bìa khổ dọc, bảng khổ ngang
- [x] Mỗi file luận văn ghi rõ người phụ trách ở phần chú thích đầu file (không in ra PDF)
- [x] Đã xuất thử PDF, không vỡ bảng hay lỗi font tiếng Việt

## 9. Sổ phát hiện chung (luận văn)

Mỗi phát hiện chỉ ghi **một lần**. Nếu người khác thấy trùng thì ghi thêm tên mình vào cột "Liên quan", không tạo dòng mới.

**Sổ đang dùng: [SO_PHAT_HIEN.md](SO_PHAT_HIEN.md).** Các dòng VD-01 đến VD-03 đã chuyển sang đó.

Loại: Nội dung / Phương pháp / Số liệu / Trích dẫn / Hình thức. Mức độ: Nghiêm trọng / Trung bình / Nhỏ.

## 10. Quy ước chung

- 4 báo cáo bài báo dùng **Template 1**, báo cáo luận văn dùng **Template 2** (Mục 8). Cả 5 báo cáo dùng chung **một thang điểm** (Mục 4.2).
- Không tự sửa cấu trúc template. Cần đổi thì báo Minh để sửa một lần cho cả nhóm.
- Mỗi nhận xét phản biện phải có **dẫn chứng cụ thể**: trang, mục, bảng hoặc công thức. Không dịch hay tóm tắt lại bài.
- Không để trống điểm. Tiêu chí không chấm được thì ghi KĐG và nêu lý do.
- Hạn chế nào tác giả đã tự thừa nhận thì ghi rõ là tác giả đã nêu, không trình bày như phát hiện của nhóm.
- Đầu mỗi báo cáo ghi đầy đủ thông tin trích dẫn của công trình được đánh giá.
- Cuối mỗi báo cáo có **mục khai báo dùng AI** (công cụ, dùng vào việc gì, đã kiểm chứng thế nào). Câu mở đầu có sẵn trong template.
- Tên file: `BaoCao_Paper01` … `BaoCao_Paper04`, `BaoCao_LuanVan`, `BangPhanCong`; mỗi báo cáo có mã nguồn .tex và bản .pdf.
- Không tự sửa phần hay điểm của người khác; góp ý trong `GHI_CHU.md` của mình hoặc bình luận trên PR.

## 11. Trình tự làm việc

Hạn duy nhất là **28 tháng 12, 2026**. Các việc dưới đây xếp theo thứ tự; việc nào không phụ thuộc nhau thì làm song song.

| Thứ tự | Việc | Ai làm | Đầu ra |
| --- | --- | --- | --- |
| 1 | Dựng hai template và file luận văn dùng chung (**đã xong**) | Minh | Template 1, Template 2 |
| 2 | Đọc Mục 1, 2, 4 và gói của mình ở Mục 7; đọc kỹ bài báo; viết báo cáo bài báo trên Template 1, chấm đủ 39 tiêu chí | Mỗi người | Báo cáo bài báo có điểm |
| 3 | Rút ra các giả thiết ngầm H1–H3 và gửi C | D | Giả thiết cho tiêu chí 7.1 |
| 4 | Đọc kỹ phần luận văn của mình, đọc lướt phần còn lại; ghi Sổ phát hiện; điền lý giải, điểm và nhận xét chung cho bước được giao | Mỗi người | Bảng luận văn đủ 39 dòng có điểm |
| 5 | Họp chốt luận văn (khoảng 1 giờ): rà điểm từng bước, điểm trung bình chung, xếp loại, điểm mạnh, hạn chế | Cả nhóm | Điểm luận văn đã chốt |
| 6 | Đọc chéo báo cáo bài báo, chấm lại ít nhất 10 tiêu chí; gửi câu hỏi vấn đáp cho Minh | Cả nhóm | Góp ý đọc chéo |
| 7 | Sửa báo cáo và điểm theo góp ý; D viết phần tóm tắt và kết luận của báo cáo luận văn | Cả nhóm | Bản sửa cuối |
| 8 | Ghép báo cáo luận văn, hoàn thành bảng điểm, bảng phân công, soát hình thức, xuất file, nén zip và **nộp** | Minh | File .zip đã nộp |

Vòng đọc chéo: A (Đức Anh) đọc báo cáo của B (Minh), B đọc của C (Linh), C đọc của D (Loan), D đọc của A. Mỗi người góp ít nhất 3 ý, trong đó ít nhất 1 ý về một tiêu chí có điểm chưa khớp với lý giải hoặc thiếu dẫn chứng.

## 12. Chuẩn bị vấn đáp

- Nắm sâu bài báo và phần luận văn của mình; nắm được nội dung chính (Mục 3), điểm trung bình và kết luận đánh giá của 4 công trình còn lại.
- Giải thích được **vì sao chấm điểm đó**, nhất là các tiêu chí 1, 2 và 5 điểm.
- Hiểu hai bộ tiêu chí: bài báo theo phần I–IV, luận văn theo quy trình 7 bước, và vì sao hai loại công trình được đánh giá khác nhau.
- Mỗi người viết **1 trang tóm tắt** cho bài báo của mình vào `GHI_CHU.md`: bài nói gì, 3 điểm mạnh, 3 điểm yếu lớn nhất, điểm trung bình và kết luận.
- Buổi họp ôn vấn đáp: mỗi người trình bày 5 phút về bài báo và 3 phút về phần luận văn; các bạn còn lại đặt câu hỏi.
- Mỗi người viết **5 câu hỏi kèm đáp án ngắn** về bài báo và phần luận văn của mình vào `GHI_CHU.md`, có ít nhất 1 câu dạng "Vì sao nhóm chấm tiêu chí này … điểm?".
- Dùng bộ câu hỏi Minh tổng hợp để tự kiểm tra.

## 13. Checklist trước khi nộp

- [ ] Đủ 5 báo cáo, mỗi báo cáo có bản .pdf và mã nguồn LaTeX; mã nguồn sau khi giải nén biên dịch lại được
- [ ] Mỗi báo cáo bài báo chấm đủ 39 tiêu chí của phần I–IV
- [ ] Báo cáo luận văn chấm đủ 39 tiêu chí của 7 bước, có bảng tổng hợp và kết luận chung
- [ ] Mọi tiêu chí đều có mức đánh giá và điểm (hoặc KĐG kèm lý do)
- [ ] Có điểm trung bình từng phần/bước và điểm trung bình chung; đã kiểm lại phép tính
- [ ] Điểm trong báo cáo khớp với bảng tổng hợp ở Mục 4.6
- [ ] Điểm có phân hóa, khớp với lý giải; mọi nhận xét đều có dẫn chứng vị trí
- [ ] Số liệu đã tính lại được ghi rõ cách tính
- [ ] 4 báo cáo bài báo đúng Template 1, báo cáo luận văn đúng Template 2; cùng kiểu trích dẫn, cùng thang điểm
- [ ] Cả 5 báo cáo và bảng phân công không còn chữ đỏ; `python tools/kiem_tra.py --nop-bai` không báo lỗi
- [ ] Mỗi báo cáo có mục khai báo dùng AI
- [ ] Có bảng phân công ghi rõ nhiệm vụ và tỷ lệ hoàn thành từng người
- [ ] Tên file đúng quy ước; thư mục đặt tên `24127013-24127072-24127078-24127197`
- [ ] `python tools/dong_goi.py` báo "SẴN SÀNG NỘP"; đã mở xem từng PDF trong `submission/`
- [ ] Đã nộp file .zip trước hạn
