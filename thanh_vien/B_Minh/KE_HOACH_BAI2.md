# Kế hoạch viết báo cáo Bài 2

Bài: Archana, Jeevaraj (2024), *Deep learning models for digital image processing: a review*, 33 trang. File gốc: [paper_02.pdf](../../tai_lieu/bai_bao/paper_02.pdf).

Kế hoạch có dùng AI hỗ trợ. **Điểm dưới đây là đề xuất, Minh quyết định.** "tr." là số trang của file PDF.

## 1. Luận điểm chính của báo cáo

> Bài chọn chủ đề hữu ích, bao quát năm tác vụ và được trích dẫn nhiều, nhưng là một bản liệt kê hơn là một tổng quan có phương pháp. Bài không nêu cách chọn tài liệu, không tổng hợp chéo các nghiên cứu, và có nhiều lỗi về công thức, số liệu, trích dẫn.

Mọi tiêu chí đều phục vụ luận điểm này. Ba ý phải nhất quán từ đầu đến cuối:

1. **Nơi đăng uy tín không đồng nghĩa với bài tốt.** II.1 và IV điểm cao, các tiêu chí về nội dung thì không.
2. **Trích dẫn nhiều không đồng nghĩa với chính xác.** II.8.1 điểm cao, nhưng phải nêu lỗi đi kèm.
3. **Công bằng:** nêu đủ ưu điểm có thật, và không trách bài vì thiếu thực nghiệm, do đây là bài tổng quan.

## 2. Hồ sơ dẫn chứng

Đã đọc đủ 33 trang; bảng và công thức xem trên ảnh trang. Khi viết, mỗi tiêu chí lấy dẫn chứng theo mã.

### Ưu điểm

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| U1 | Năm tác vụ theo trình tự hợp lý: khôi phục, tăng cường, phân đoạn, trích đặc trưng, phân loại | tr. 2–3, mục 3–6 |
| U2 | Năm bảng cùng khuôn (phương pháp, dữ liệu, độ đo, kết quả, ưu, nhược), tổng 51 dòng: 9 + 8 + 12 + 10 + 12 | Table 1–5, tr. 10–18 |
| U3 | Có mục riêng giới thiệu độ đo cho từng nhóm tác vụ | mục 2, tr. 3–7 |
| U4 | Đoạn dẫn cấu trúc bài nêu đủ các mục | tr. 3 |
| U5 | Mỗi tác vụ đều đối chiếu phương pháp truyền thống với học sâu | tr. 7–9, 20, 23, 25, 27 |
| U6 | Tài liệu mới so với lúc viết: 69/79 (87%) thuộc 2020–2022 | tr. 30–33 |
| U7 | Có nêu nhược điểm của từng nghiên cứu, kể cả "Potential overfitting, dataset bias" cho kết quả 100% | Table 5, tr. 17 |

### Hạn chế về phương pháp tổng quan

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| P1 | Không nêu cơ sở dữ liệu tìm kiếm, từ khóa, khoảng thời gian, tiêu chí chọn hay loại bài | toàn văn, đáng lẽ ở mục 1–2 |
| P2 | Phần Giới thiệu không có trích dẫn nào | tr. 2–3 |
| P3 | Không so với các bài tổng quan trước. Chỉ nhắc một bài của Tian; hai bài tổng quan khác (Cheng 2020, Tang 2023) nằm trong danh mục nhưng không được trích | tr. 8, 30, 33 |
| P4 | Không có câu hỏi nghiên cứu hay danh sách đóng góp; kết luận chỉ nói chung là "nuanced understanding" | tr. 2–3, 29 |
| P5 | Phần thảo luận chủ yếu nhắc lại bảng, không xếp hạng, không rút ra xu hướng | tr. 27–29 |
| P6 | Không có hình nào, dù chủ đề là xử lý ảnh | toàn văn |
| P7 | Không bàn về Transformer, GAN, diffusion hay YOLO (tìm trong phần thân tr. 1–29 không thấy các từ này). Bài có nhắc pix2pixHD, vốn là mô hình GAN, nhưng không giới thiệu GAN như một hướng | toàn văn; tr. 11, 19 |
| P8 | Kết luận nêu thách thức nhưng không đưa hướng nghiên cứu cụ thể | tr. 29 |
| P9 | Không trích bài gốc của các kiến trúc được dùng làm trục: U-Net, Mask R-CNN, ResNet | tr. 30–33 |

### Lỗi công thức (mục 2)

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| C1 | **IoU bị đảo:** tử là phép hợp, mẫu là phép giao, nên giá trị luôn từ 1 trở lên. Hai vùng tách rời cho giá trị vô hạn | tr. 5 |
| C2 | **Dice dùng phép hợp ở tử.** Hai vùng trùng khớp cho 1, tách rời lại cho 2, trái với chính câu "DSC ranges from 0 to 1" ngay bên dưới. Ví dụ hai vùng bằng nhau chồng 50%: công thức bài cho 1,5; đúng phải là 0,5 | tr. 5 |
| C3 | SSIM thiếu ngoặc ở mẫu, nên tính đúng thứ tự phép toán thì hai ảnh giống hệt nhau không cho giá trị 1 | tr. 4 |
| C4 | MSSIM dùng ba chỉ số I, i, j; chỉ số j không được giải thích | tr. 4 |
| C5 | AA định nghĩa mẫu số là số pixel trong lớp, nhưng tử cộng cả True Negative là pixel ngoài lớp, nên tỷ số có thể vượt 1 | tr. 6 |
| C6 | IoU chỉ được mô tả cho bounding box, dù đặt trong mục phân đoạn | tr. 5 |
| C7 | Nhiều độ đo có trong bảng nhưng không được định nghĩa: FOM, MSAM, MFSIM, NIQMC, CPCQI, BAC, G-mean. CCE và BCE là hàm mất mát lại nằm ở cột độ đo | tr. 10, 11, 13 |

### Số liệu và nội dung mâu thuẫn

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| S1 | SSIM của Quan ghi "27.38/7990", mất dấu thập phân | Table 2, tr. 11 |
| S2 | Cột Accuracy ghi chữ "Impressive" thay cho con số | Table 5, tr. 17 |
| S3 | Nurmaini: bảng ghi DSC 70%, phần chữ nêu mAP khoảng 99,48%. Park: ô kết quả để trống, phần chữ có 52,2% | tr. 13 và 22 |
| S4 | Zhang 97% và 97,6%; Aggarwal bảng ghi 92,42% trong khi mô hình tốt nhất đạt 96,36% | tr. 15, 17 và 24, 26 |
| S5 | Simon bị ghi là "(Review Paper)" và bỏ trống kết quả, nhưng phần chữ mô tả thực nghiệm đạt 85–95%. Tóm tắt của bài gốc cũng xác nhận đó là bài thực nghiệm | tr. 15 và 24 |
| S6 | Ahammad: Accuracy 0,9894 và Error rate 0,019 cộng lại 1,0084. Con số có sẵn trong tóm tắt bài gốc; lỗi của bài tổng quan là chép lại mà không nhận xét | Table 3, tr. 12 |
| S7 | Hai dòng cùng dùng BSD68 là Quan (PSNR 37,52) và Meng (26,44), nhưng không ghi mức nhiễu, nên người đọc không so sánh được | Table 1, tr. 10 |
| S8 | Bảng và phần chữ lệch nhau. Chỉ có trong bảng: Jiang (MPR-CNN), Picon (PSPNet), Ashraf. Chỉ có trong chữ: Zhou 2022, Mehranian, Lorenzoni, Bouteldja, Sharma 2022, Yang. MPR-CNN và PSPNet còn được nêu ở tóm tắt | tr. 1, 8–13, 19, 21, 26 |
| S9 | Mô hình của Sori mang ba tên: DFT-Net, DR-Net và DFD-Net (tên trong danh mục) | tr. 1, 8, 10, 27, 33 |
| S10 | Cột nhược điểm chứa thứ không phải nhược điểm: "Dataset Expansion", "Reliability and effectiveness in real-time waste collection" | tr. 14, 16 |

### Phân loại không nhất quán

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| L1 | Khử mờ được định nghĩa thuộc khôi phục ảnh, nhưng hai nghiên cứu khử mờ (Quan, Kim) lại xếp vào tăng cường ảnh. Table 1 chỉ có khử nhiễu; inpainting được hứa ở phần Giới thiệu rồi không nhắc lại | tr. 2, 7 và 11, 19 |
| L2 | R2R ở tóm tắt thuộc tăng cường, HLF-DIP thuộc trích đặc trưng; Table 1 xếp cả hai vào khử nhiễu | tr. 1 và 10 |
| L3 | AFD-UNet là Semantic trong bảng, thành instance segmentation ở phần thảo luận | tr. 12 và 28 |
| L4 | Shankar và Ahmad là Texture và Color trong bảng, thành pattern-based ở phần thảo luận | tr. 16 và 28 |
| L5 | Cột Type của Table 5 trộn hai hệ phân loại: Multi class, Binary và Pattern | tr. 17 |
| L6 | Đưa vào nghiên cứu lệch chủ đề: Zhou (chẩn đoán lỗi ổ trục), Shankar (GLCM, GLRM, LBP là đặc trưng thủ công) | tr. 8, 16, 24 |

### Lỗi trích dẫn và ngôn ngữ

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| T1 | **16/79 tài liệu (20%) không được trích hay nhắc đến ở phần thân**, dò theo liên kết trích dẫn của PDF và tìm tên tác giả. Có 18 bài không có liên kết, nhưng hai bài trong đó (Quan 2021, Ma 2022) thật ra bị trích sai, xem T2 và T3. Ví dụ Kasongo (phát hiện xâm nhập mạng), Mahmoudi (bộ gen nấm men), Yoshimura (lưu lượng mạng) | tr. 30–33 |
| T2 | Trích nhầm bài: "Quan et al. (2020)" cho CV-CNN trỏ tới bài Self2Self, đúng ra là Quan 2021; "Liu et al. (2020)" cho nhận dạng mống mắt trỏ tới Liu D., đúng ra là Liu M. 2019. Riêng "Gao et al. (2022)" ở tr. 9 chỉ sai liên kết trong PDF, phần chữ vẫn đúng nên không đưa vào báo cáo | tr. 9, 11, 19 |
| T3 | Kết quả 93,4% của Kong bị ghi tên "Ma et al. (2022)" | tr. 17 và 26 |
| T4 | Bài dự báo tốc độ gió (Peng 2020) được dẫn cho kỹ thuật khử nhiễu ảnh | tr. 8 và 32 |
| T5 | Meng và Zhang mang trùng DOI với Mehranian | tr. 31, 32 |
| T6 | Gọi tác giả bằng tên riêng: "Vikas et al." là Khullar, "Xiaowei et al." là Xu, "Ketao et al." là Yan | tr. 10, 17, 18 |
| N1 | Lỗi thuật ngữ, chính tả: "Order Static", "Weiner", "Principle Components Analysis", "Affects of Acquisition Conditions" | tr. 7, 8, 13, 23, 24 |
| N2 | Lỗi biên tập: "et al. et al.", ô bảng bị cắt "blur han", câu thiếu động từ mở đầu phần thảo luận | tr. 11, 26, 27 |
| N3 | Văn phong hoa mỹ, ít thông tin: "embarked on a deep learning journey", "Impressively", "remarkable" | tr. 26 |

### Đối chiếu với bài gốc (bổ sung khi viết bản chuyên sâu)

Đối chiếu bằng tóm tắt trên OpenAlex; riêng Mehranian, Ashraf, Saood, Kong, Gao, Zhang, Jiang, Jalali, Jin, Liu L. và Shankar đã tra trong toàn văn trên Europe PMC.

| Mã | Dẫn chứng | Vị trí |
| --- | --- | --- |
| G1 | 21/24 mục tra được ghi đúng con số: Ahammad, Ahmad, Ahmed, Jalali, Jin, Liu L., Magsi, Munadi, Xu, Hussain, Sharif, Ismael, Ibrahim, Abdar, Picon, Saood, Kong, Gao, Zhang, Jiang, Shankar. Ba mục có vấn đề: Ashraf, Simon, Park. Không tính Nurmaini vì chưa mở được toàn văn để kiểm DSC 70% | tr. 10–18 |
| G2 | Abdar: bảng ghi AUC, bài gốc là accuracy | Table 5, tr. 17 |
| G3 | Ashraf: không nêu độ đo; thứ tự hai bộ dữ liệu ngược với bài gốc (Jaccard 80,73% trên ISIC-2017, 90,02% trên ISIC-2016) | Table 3, tr. 13 |
| G4 | Niresi: HLF bị giải thích là "Half-Quadratic Lagrange Function", bài gốc là Huber loss function | tr. 8 |
| G5 | Mehranian: bài tổng quan nói đo bằng SSIM và FID; toàn văn bài gốc không nhắc hai độ đo này, mà dùng SUV và điểm của ba bác sĩ | tr. 19 |
| G6 | Xu (2020) bị rút ngày 13/5/2024, sau khi bài tổng quan đăng nên không phải lỗi của tác giả | Table 5, tr. 17 |
| G7 | Devulapalli (2021) thuộc nhóm bài hội nghị có thông báo quan ngại năm 2023 | Table 4, tr. 15 |
| G8 | Mô tả NIQE không đúng với bài gốc của Mittal (2013) | tr. 5 |
| G9 | 17/20 mục có số liệu ở Table 4 và 5 đạt từ 90% trở lên; có thể do thiên lệch chọn bài | tr. 15–18 |
| G11 | Saood: năm giá trị trong bảng là của U-Net; SegNet ở bài gốc có Dice cao hơn (0,749 so với 0,733) | Table 3, tr. 13 |
| G12 | Shankar: phần thảo luận gọi 95,1% và 95,7% là accuracy; toàn văn bài gốc: 95,10% là sensitivity trung bình (phân loại hai lớp), 95,70% là accuracy (nhiều lớp) | tr. 28 |
| G10 | mIoU của Wang là 0,4026 và 0,7826, trái với khoảng 80–86% nêu ở phần thảo luận | tr. 12, 28 |

## 3. Kế hoạch cho 39 tiêu chí

"Hiểu theo bài tổng quan" ghi trong ngoặc ở tiêu chí cần chuyển nghĩa. Báo cáo sẽ nêu cách hiểu này ngay trong ô, để người đọc không thắc mắc.

### Phần I. Nghiên cứu tốt (đề xuất 37 điểm, trung bình 2,47)

| Mã | Điểm | Ý chính sẽ viết | Dẫn chứng |
| --- | --- | --- | --- |
| I.1 | 3 | Chủ đề thời sự, nhiều ứng dụng; nhưng rất rộng, đã có nhiều người làm và bài không chỉ ra khoảng trống | U1, P3 |
| I.2 | 2 | Không có mục về các bài tổng quan trước; hai bài tổng quan có trong danh mục mà không dùng | P3 |
| I.3 | 2 | Danh mục 79 tài liệu, phần lớn mới; nhưng 20% không được trích, có bài lạc đề, thiếu bài gốc của kiến trúc chính | U6, T1, P9 |
| I.4 | 2 | (Phương pháp tổng quan) Có nêu phạm vi năm tác vụ; hoàn toàn không có quy trình tìm và chọn bài | U1, P1 |
| I.5.1 | 3 | (Độ bao phủ) 51 dòng, nhiều lĩnh vực; thiếu các hướng mới, inpainting bị bỏ, 22/51 dòng là ảnh y tế | U2, P7, L1 |
| I.5.2 | 2 | (Vì sao chọn nghiên cứu này) Không giải thích lựa chọn bài, dữ liệu, độ đo | P1, L6 |
| I.5.3 | 2 | (Bảng, chữ, kết luận có khớp) Nhiều chỗ lệch; nêu 3 chỗ rõ nhất | S3, S4, S5, S9 |
| I.5.4 | 2 | (Phân tích yếu tố ảnh hưởng) Có cột ưu, nhược; không phân tích ảnh hưởng của dữ liệu hay kiến trúc | U7, P5 |
| I.5.5 | 3 | (Đạt mục tiêu đặt ra) Điểm đủ năm tác vụ như hứa; phần "so sánh" không được thực hiện | U1, P5, S7 |
| I.5.6 | 2 | (Điểm bất thường khi tổng hợp) Số liệu sai định dạng, ô chữ thay số, chép số không nhận xét; ghi nhận bảng có cảnh báo overfitting, trong khi phần chữ lại khen | S1, S2, S6, S10, U7 |
| I.6.1 | 3 | Nêu được mục đích tổng quan; không phát biểu thành câu hỏi cụ thể | P4 |
| I.6.2 | 3 | (Giá trị của việc tổng hợp) Bảng cùng khuôn tiện tra cứu; không tổng hợp định lượng | U2, S7 |
| I.6.3 | 3 | Có nguồn mạnh (CVPR, IEEE) lẫn nguồn khó kiểm chứng; có bài sai chủ đề | T2, T3, T4, T6 |
| I.6.4 | 2 | (So sánh giữa các nghiên cứu) Khác dữ liệu, khác độ đo, không ghi điều kiện nên không so được | S7, P5 |
| I.6.5 | 3 | Nhiều ứng dụng thực tế; không so chi phí tính toán hay điều kiện triển khai | U1, P5 |

### Phần II. Chất lượng đóng góp (đề xuất 38 điểm, trung bình 2,71)

| Mã | Điểm | Ý chính sẽ viết | Dẫn chứng |
| --- | --- | --- | --- |
| II.1 | 5 | Tạp chí Springer có bình duyệt, hạng Q1, JIF 18,8 (2025) | Nguồn ngoài, mục 5 |
| II.2.1 | 3 | Người mới học và người làm ứng dụng cần bản đồ tác vụ; bài không nói rõ viết cho ai | tr. 1–3, 29 |
| II.2.2 | 3 | Nắm được các tác vụ và mô hình tiêu biểu; người mới có thể học sai công thức | U2, U3, U5, C1, C2 |
| II.3 | 3 | Nêu quy trình bình duyệt của nơi đăng; lỗi còn sót cho thấy khâu kiểm tra số liệu chưa kỹ | Nguồn ngoài, C1, S1 |
| II.4 | 3 | Đúng khuôn tạp chí, đủ mục; bảng bị cắt chữ, danh mục nhiều lỗi định dạng | N2, T1, T5 |
| II.5 | 2 | Đọc trôi chảy; lỗi thuật ngữ, câu sai ngữ pháp, từ ngữ khoa trương | N1, N2, N3 |
| II.6.1 | 2 | Không liệt kê đóng góp, không nói khác gì bài trước | P4 |
| II.6.2 | 2 | Có bảng làm minh chứng, nhưng độ tin cậy giảm vì số liệu và trích dẫn sai | U2, S3, T2 |
| II.7 | 2 | (Phần đánh giá, so sánh có thuyết phục) Chủ yếu mô tả, thiếu phân tích | P5, S7 |
| II.8.1 | 4 | 679 lượt theo Crossref, 910 theo OpenAlex sau khoảng 3 năm; số lượt trích không bảo đảm độ chính xác | Nguồn ngoài |
| II.8.2 | 3 | Đọc miễn phí, dễ hiểu; không kèm dữ liệu bảng để dùng lại | Nguồn ngoài, U2 |
| II.8.2.1 | 2 | (Tính mới của góc nhìn) Bài không tuyên bố là đầu tiên và không chứng minh góc nhìn mới | P3, P4 |
| II.8.2.2 | 2 | Điểm hơn là gom năm tác vụ vào một bài; đổi lại thiếu chiều sâu | U1, P5 |
| II.9 | 2 | Dàn trải năm tác vụ và nhiều lĩnh vực, mỗi nghiên cứu chỉ vài câu | U1, L6 |

### Phần III. Cấu trúc bài báo (đề xuất 20 điểm, trung bình 2,22)

| Mã | Điểm | Ý chính sẽ viết | Dẫn chứng |
| --- | --- | --- | --- |
| III.1 | 3 | Ngắn, đúng loại bài; quá rộng, không gợi ra đóng góp | Tựa bài |
| III.2 | 2 | Nêu đủ năm tác vụ; không có số liệu, không nói số bài được khảo sát, xếp nhầm hai phương pháp | L2, S8, S9 |
| III.3 | 3 | Dẫn dắt từ AI đến năm tác vụ; động cơ chung chung | tr. 2–3 |
| III.3.1 | 1 | Phần Giới thiệu không dựa vào tài liệu nào | P2 |
| III.3.2 | 1 | Không nêu bài khác gì các bài tổng quan đã có | P3 |
| III.3.3 | 4 | Đoạn cấu trúc bài rõ ràng, đủ mục | U4 |
| III.4 | 2 | (Khung phân loại, công thức) Trình tự tác vụ hợp lý; ranh giới lẫn lộn, công thức IoU và Dice sai | U1, L1, L3, L4, L5, C1–C7 |
| III.5 | 2 | Bảng cùng khuôn; không có hình, nhiều ô sai hoặc trống | U2, P6, S1, S2, S8 |
| III.6 | 2 | Tóm lại được thách thức; chủ yếu lặp lại, không có hướng phát triển và không nêu hạn chế của chính bài | P8 |

### Phần IV. Đăng báo

| Mã | Điểm | Ý chính sẽ viết | Dẫn chứng |
| --- | --- | --- | --- |
| IV.1 | 5 | Đăng chính thức ngày 7/1/2024, có DOI, đọc miễn phí trên trang nhà xuất bản | tr. 1, Crossref |

**Tổng đề xuất: 100/39 = 2,56, xếp loại Trung bình (5,12/10). Khuyến nghị: Sửa lớn.** Mức này sát ngưỡng 2,50: bớt 3 điểm là thành Yếu, nên các điểm dưới đây cần Minh cân nhắc kỹ.

## 4. Các điểm cần Minh quyết định

| Tiêu chí | Đề xuất | Vì sao cần cân nhắc |
| --- | --- | --- |
| I.4 | 2 | Có thể cho 1, vì hoàn toàn không có phương pháp tổng quan |
| I.5.6 | 2 | Có thể cho 1, nếu coi số lượng lỗi là nghiêm trọng |
| II.3 | 3 | Quy trình bình duyệt đã xác nhận (ẩn danh một chiều); có thể cho 4 nếu chỉ xét quy trình, không xét lỗi còn sót trong bản đăng |
| II.5 | 2 | Có thể cho 3, vì tiếng Anh nhìn chung vẫn dễ đọc |
| III.3.1, III.3.2 | 1 | Hai điểm 1 duy nhất; khi vấn đáp phải giải thích được bằng P2 và P3 |

## 5. Nguồn ngoài bài

| Dùng cho | Nguồn | Tình trạng |
| --- | --- | --- |
| II.8.1, IV.1 | Crossref: 679 lượt trích, 79 tài liệu, ghi "Free to read" | Đã tra lại 27/12/2026 |
| II.8.1 | OpenAlex: 910 lượt trích | Đã tra lại 27/12/2026 |
| II.1 | SCImago: Q1, SJR 3,010 năm 2024 | Đọc qua công cụ tìm kiếm ngày 27/12/2026; trùng với bảng của ĐH Comillas |
| II.1, II.3 | Trang tạp chí của Springer: JIF 18,8 (2025), tổng biên tập Derong Liu | Đọc qua công cụ tìm kiếm ngày 27/12/2026; JIF trùng với ĐH Comillas |
| II.3 | Trang Ethics & disclosures của tạp chí: bình duyệt ẩn danh một chiều | Đọc qua công cụ tìm kiếm ngày 27/12/2026, hai lượt cho cùng kết quả |
| S5, S6 | Tóm tắt bài gốc của Simon (2020) và Ahammad (2020) | Đã đối chiếu qua OpenAlex |

Link nên mở lại một lần trên trình duyệt trước khi vấn đáp: [SCImago](https://www.scimagojr.com/journalsearch.php?q=24141&tip=sid), [hình thức bình duyệt](https://link.springer.com/journal/10462/ethics-and-disclosures), [trang tạp chí](https://link.springer.com/journal/10462).

## 6. Quy tắc khi viết

- Báo cáo dài 20–25 trang. Mỗi tiêu chí trả lời thẳng câu hỏi của tiêu chí đó bằng nội dung cụ thể trong bài (mục, bảng, câu trích), sau đó chỉ ra chỗ chưa đạt kèm trang. Nhãn đặt theo nội dung, không dùng chung một khung nhãn. Đề xuất tập trung ở phần kết luận; căn cứ chấm điểm ở mục 8.
- **Mỗi lỗi chỉ phân tích kỹ ở một nơi**, chỗ khác dẫn lại ngắn gọn: công thức ở III.4, số liệu ở I.5.3 và I.5.6, trích dẫn ở I.3 và I.6.3, ngôn ngữ ở II.5, phân loại ở III.4.
- Phân biệt lỗi của bài tổng quan với lỗi có sẵn trong bài gốc (S6).
- Viết "tìm trong phần thân không thấy", không viết "tác giả không biết".
- Kết luận chung chỉ nhắc lại điều đã chấm: 3 ưu điểm (U1, U2, U6), 4 hạn chế (P1, C1–C2, S3–S4, T1–T2), 4 đề xuất tương ứng.

## 7. Trình tự thực hiện

1. Minh duyệt luận điểm, bảng điểm và mục 4.
2. Minh mở lại các link ở mục 5.
3. Viết phần III trước (nhiều dẫn chứng gốc nhất), rồi phần I, II, IV.
4. Viết thông tin bài, kết luận chung, tài liệu tham khảo, khai báo AI.
5. Chạy `python tools/kiem_tra.py paper_02` và `python tools/build.py paper_02`, đọc lại PDF.
6. Minh mở bản gốc kiểm ít nhất các mã C1, C2, S1, S2, S5, T1, T2, T3, rồi mở PR để Đức Anh đọc chéo.

## 8. Căn cứ chấm điểm để ôn vấn đáp

Trả lời câu "vì sao nhóm chấm tiêu chí này … điểm?".

| Mã | Điểm | Căn cứ |
| --- | --- | --- |
| I.1 | 3 | Vế "hứa hẹn" đạt, vế "ít người làm" chưa đạt và bài không tự lập luận về khoảng trống, nên tiêu chí mới đáp ứng một phần. |
| I.2 | 2 | Bốn trong năm tác vụ không có tổng quan nào được bàn đến; bài duy nhất được nhắc chỉ được tóm tắt, không được phân tích ưu và nhược điểm. |
| I.3 | 2 | Số lượng và độ mới đạt yêu cầu, nhưng một phần năm danh mục không được dùng và các công trình nền tảng đều vắng mặt là sai sót nghiêm trọng đối với một bài tổng quan. |
| I.4 | 2 | Phần phạm vi có, nhưng toàn bộ quy trình tìm và chọn, tức phần cốt lõi giúp người khác làm lại, đều thiếu. PRISMA dành cho tổng quan hệ thống nên chỉ được dùng làm mốc tham chiếu; ngay cả với tổng quan tường thuật, bài vẫn cần nêu cách chọn tài liệu. |
| I.5.1 | 3 | Số mục phân bổ khá đều giữa các tác vụ là ưu điểm thật; tuy nhiên, bỏ qua hẳn Transformer là thiếu sót quan trọng ở thời điểm cuối năm 2023. |
| I.5.2 | 2 | Bài có ghi lại lựa chọn nhưng không giải thích lý do, trong khi lý do chính là điều tiêu chí này hỏi. |
| I.5.3 | 2 | Tỷ lệ 21/24 cho thấy số liệu không bị sai tràn lan. Tuy vậy, bảng là sản phẩm chính của bài, và năm trường hợp trên khiến người đọc không thể dùng bảng mà không tra lại bài gốc. |
| I.5.4 | 2 | Yếu tố ảnh hưởng mới được nhắc rời rạc trong từng nghiên cứu; không có bảng hay hình nào cho thấy kết quả thay đổi theo một yếu tố như tiêu chí yêu cầu. |
| I.5.5 | 3 | Trong ba mục tiêu là trình bày, so sánh và hỗ trợ lựa chọn, chỉ mục tiêu đầu được thực hiện trọn vẹn. |
| I.5.6 | 2 | Bất thường xuất hiện ở ba trong năm bảng, và có lỗi nhận ra được ngay từ khoảng giá trị của độ đo. Cảnh báo về quá khớp ở Table 5 là lý do bài không bị chấm mức thấp nhất. |
| I.6.1 | 3 | Người đọc hiểu được bài muốn làm gì, nhưng phải tự ghép vấn đề từ phần tóm tắt, phần Giới thiệu và phần Kết luận. |
| I.6.2 | 3 | Việc tập hợp có ích thật cho người tra cứu, nhưng mức độ hiệu quả chưa được đo và cũng không có thông tin về độ dao động để tự đánh giá. |
| I.6.3 | 3 | Chất lượng nguồn nhìn chung khá; điểm bị hạ vì lỗi nằm ở cách trích, không phải ở bản thân nguồn. Trường hợp rút bài không bị tính vào điểm. |
| I.6.4 | 2 | Phần so sánh duy nhất được thực hiện là so sánh định tính; các điều kiện của một so sánh công bằng như cùng dữ liệu, cùng độ đo và cùng thiết lập đều chưa có. |
| I.6.5 | 3 | Vế ứng dụng thực tế được minh họa tốt; vế kiểm tra và chi phí triển khai gần như chưa có dữ liệu. |
| II.1 | 5 | Tạp chí đúng chuyên ngành, có bình duyệt và giữ hạng Q1 trong năm bài được đăng, nên đáp ứng đầy đủ tiêu chí. |
| II.2.1 | 3 | Lợi ích cho người đọc là có thật, nhưng người đánh giá phải tự suy ra đối tượng, và mức giải thích không nhất quán với một nhóm nào. |
| II.2.2 | 3 | Phần thông tin tra cứu có ích, nhưng bài học tổng hợp còn thiếu và có kiến thức nền sai. |
| II.3 | 3 | Quy trình của tạp chí rõ ràng và phổ biến; điểm không cao hơn vì hiệu quả thể hiện trên chính bài này còn hạn chế. |
| II.4 | 3 | Khung bài đầy đủ, nhưng lỗi trình bày lặp lại ở nhiều chỗ, vượt quá mức thiếu sót nhỏ. |
| II.5 | 2 | Văn bản đọc được, nhưng sai cả tên của những khái niệm cơ bản trong ngành là sai sót nghiêm trọng đối với một tài liệu mang tính nhập môn. |
| II.6.1 | 2 | Tiêu chí yêu cầu định nghĩa rõ ràng, trong khi đóng góp chỉ có thể suy ra. |
| II.6.2 | 2 | Minh chứng có về số lượng, nhưng có trường hợp minh chứng không nói điều mà bài gán cho nó, nên chưa đủ để đỡ cho nhận định. |
| II.7 | 2 | Phần thảo luận có tồn tại và đủ phạm vi, nhưng nhận định định lượng hiếm hoi của nó lại không được bảng ủng hộ. |
| II.8.1 | 4 | Mức ảnh hưởng rất cao, nhưng ảnh hưởng này đến từ vai trò tài liệu nhập môn hơn là từ tri thức mới, nên chưa đạt mức tối đa. |
| II.8.2 | 3 | Vế dễ truy xuất đạt tốt; vế sử dụng lại chưa đạt vì thiếu cả tệp dữ liệu lẫn giấy phép mở. |
| II.8.2.1 | 2 | Có mầm mống của một góc nhìn riêng nhưng chưa được phát triển; phần còn lại dựa trên khung phân chia sẵn có. |
| II.8.2.2 | 2 | Bài tốt hơn ở một khía cạnh là độ rộng, nhưng lợi thế này do người đánh giá nhận ra, không được bài chứng minh. |
| II.9 | 2 | Điểm thấp không phải vì phạm vi rộng, mà vì không có hướng nào trong năm hướng được phân tích sâu. |
| III.1 | 3 | Yêu cầu cô đọng đạt tốt; yêu cầu chỉ rõ đóng góp chưa đạt. |
| III.2 | 2 | Tiêu chí gồm ba yếu tố là tổng quan vấn đề, khẳng định và minh chứng. Yếu tố đầu có, yếu tố thứ hai chung chung và có chỗ sai, yếu tố thứ ba không có. |
| III.3 | 3 | Trong ba yêu cầu, giới thiệu lĩnh vực đạt tốt, mục tiêu có nêu ở mức mô tả, động cơ còn thiếu. |
| III.3.1 | 1 | Tiêu chí yêu cầu chỉ ra công trình then chốt hỗ trợ động cơ nghiên cứu, và bài không có công trình nào như vậy. Đây là trường hợp thiếu hoàn toàn nên chấm mức thấp nhất. |
| III.3.2 | 1 | Tiêu chí có hai câu hỏi. Câu về công trình gần nhất không được trả lời, nên câu về điểm khác biệt cũng không có cơ sở để trả lời. |
| III.3.3 | 4 | Vế dàn ý đạt đầy đủ; vế nhắc lại thông tin tóm tắt còn thiếu nhưng có thể sửa nhanh. |
| III.4 | 2 | Khung năm tác vụ và các độ đo phân loại đúng nên bài không ở mức thấp nhất; năm lỗi độ đo cùng ba chỗ phân loại mâu thuẫn là sai sót nghiêm trọng nên không thể cao hơn mức 2. |
| III.5 | 2 | Hình thức bảng tốt, nhưng độ tin cậy của nội dung bảng thấp và loại minh chứng quan trọng nhất của lĩnh vực là hình ảnh lại vắng mặt. |
| III.6 | 2 | Trong ba yêu cầu của tiêu chí, chỉ phần tóm tắt nội dung đạt; phần thảo luận hiệu quả còn chung chung và phần hướng phát triển không có đề xuất cụ thể. |
| IV.1 | 5 | Tiêu chí chỉ xét tình trạng công bố và khả năng truy cập, cả hai đều đạt đầy đủ. Chất lượng nội dung đã được chấm ở các phần trên. |
