# Ghi chú của Linh (gói C)

Những phần không nằm trong báo cáo LaTeX.

## 1. Tóm tắt Bài 1 để ôn vấn đáp

- **Bài nói gì:** Bài tổng quan năm 2017 của Shen, Wu và Suk về học sâu trong phân tích ảnh y khoa. Ý chính: thay vì chuyên gia tự thiết kế đặc trưng, máy tự học đặc trưng từ dữ liệu. Bài giải thích các mô hình (SAE, DBN, DBM, CNN), rồi tổng hợp ứng dụng theo 5 nhóm: đăng ký ảnh, phát hiện cấu trúc giải phẫu, phân đoạn, hỗ trợ phát hiện (CADe) và hỗ trợ chẩn đoán (CADx).
- **Ba điểm mạnh:** (1) trình bày nền tảng học sâu có hệ thống (tr. 4–10); (2) tổng hợp ứng dụng rõ theo 5 nhóm và nêu 4 hướng phát triển cụ thể (tr. 10–22); (3) đăng ở tạp chí Q1, tài liệu cập nhật, 55/121 tài liệu thuộc năm 2015–2016.
- **Ba điểm yếu lớn nhất:** (1) không nói cách tìm và chọn tài liệu, không so với các bài tổng quan khác (tr. 2–4); (2) không có bảng nào để so sánh các nghiên cứu (tr. 10–22); (3) nghiêng về nhóm tác giả: ít nhất 17/121 tài liệu là tự trích dẫn, Hình 4–10 đều từ công trình có tác giả tham gia (tr. 11–21).
- **Điểm trung bình và kết luận:** 3,54/5, xếp loại Khá (phần I 3,07; II 3,79; III 3,78; IV 5,00). Khuyến nghị: sửa nhỏ, vì chỉ cần bổ sung cách chọn tài liệu và bảng so sánh, không phải đổi cấu trúc bài.

## 2. Câu hỏi vấn đáp kèm đáp án (5 câu)

Ít nhất một câu dạng "Vì sao nhóm chấm tiêu chí này … điểm?".

| # | Câu hỏi | Đáp án ngắn |
| --- | --- | --- |
| 1 | Bài 1 không đề xuất phương pháp mới, không có thực nghiệm, vậy sao vẫn được 3,54? | Đây là bài tổng quan, nên nhóm chấm theo nghĩa tương đương: xem bài tổng hợp có hệ thống, có so sánh và có rút ra nhận định không. Bài mạnh ở phần nền tảng, cấu trúc và nơi đăng, nên phần II, III, IV đạt từ 3,78 trở lên. Bài yếu ở phương pháp tổng quan và so sánh kết quả, nên phần I chỉ 3,07. |
| 2 | Vì sao nhóm chấm I.4 (cơ sở dữ liệu chuẩn, thực nghiệm) chỉ 2 điểm? | Với bài tổng quan, phần này xét cách tìm, chọn và so sánh các nghiên cứu. Bài không nói tìm tài liệu ở đâu, chọn theo tiêu chí nào, và không có bảng tổng hợp dữ liệu hay chỉ số đánh giá. Không chấm 1 vì bài vẫn nhắc các bộ dữ liệu chuẩn như ImageNet (tr. 3), ICPR (tr. 15), BRATS 2013 (tr. 18). |
| 3 | Nhóm có phát hiện sai sót cụ thể nào trong Bài 1 không? | Có. Ở tr. 15, bài ghi 7.489 lát cắt CT, nhưng ba tập cộng lại là 2.413 + 656 + 4.043 = 7.112, lệch 377. Tài liệu số 38 và 50 nhiều khả năng là một bài bị liệt kê hai lần (tr. 24–25). Số lát cắt có thể đã lệch từ bài gốc, nên nhóm chỉ kết luận là số liệu trong bài không khớp. |
| 4 | Vì sao nhóm chấm tiêu chí 6.2 của luận văn (phân tích thống kê) chỉ 2 điểm? | Mỗi kết quả chỉ là một con số từ một lần đánh giá, không có độ lệch chuẩn hay kiểm định. Nhiều chênh lệch rất nhỏ: Accuracy của SNN-T hơn Diffusion có 0,005 trên PPG-DaLiA (tr. 51), nên chưa chắc mô hình nào hơn thật. Không chấm 1 vì luận văn có tính mức giảm EER tương đối (tr. 57) và tác giả tự nêu hạn chế này (tr. 64). |
| 5 | Trong luận văn, SNN-T hay Diffusion tốt hơn? | Tùy nhiệm vụ. Nhận dạng (người này là ai?) thì SNN-T có Accuracy cao nhất: 0,908 và 0,960. Xác thực (có đúng là người đã khai không?) thì Diffusion tốt nhất: EER 0,096 và 0,061, càng thấp càng tốt (tr. 51). Đổi lại, Diffusion chậm hơn khoảng 70,7 lần (tr. 59). Đây là kết quả của một lần đánh giá trên 14 và 16 người, nên chưa thể khái quát rộng. |

## 3. Góp ý đọc chéo: Bài 4 của Loan

Tự chấm lại ít nhất 10 tiêu chí, ưu tiên chỗ được 1, 2 hoặc 5 điểm. Lệch từ 2 điểm trở lên thì hai người trao đổi để thống nhất. Góp ít nhất 3 ý, trong đó ít nhất 1 ý về điểm chưa khớp với lý giải hoặc thiếu dẫn chứng.

| Tiêu chí | Điểm của người viết | Điểm bạn chấm lại | Góp ý | Đã xử lý chưa |
| --- | --- | --- | --- | --- |
| 1.1 | 5 | 4 | **Điểm chưa khớp lý giải:** tiêu chí hỏi cả "ít người làm", nhưng báo cáo chưa đánh giá ý này mà còn ghi đã có sẵn các hướng huấn luyện lại, cập nhật mô hình và cắt tỉa. Bài gốc cũng dẫn một khảo sát riêng về quên máy liên kết (Liu 2023, tr. 1, 9). Nên bổ sung ý này hoặc chấm 4. | Chưa |
| 1.5.3 | 3 | 3 | Đồng ý; đã xem lại Hình 3 và phép tính 1,53 và 1,12. **Nên thêm:** tr. 6 nói độ chính xác tập cần quên của FedAU "less than 1% compared to retraining methods". Nếu hiểu là chênh lệch thì chưa đúng: trên CIFAR10 là 1,55 điểm khi quên mẫu (1,90 và 0,35) và 1,28 điểm khi quên client (1,80 và 0,52). | Chưa |
| 1.5.6 | 3 | 3 | **Nên thêm một bất thường có thật:** Hình 4 (tr. 7) ghi Retrain, IID trên tập cần quên là 1,6, còn Bảng 1 (tr. 6) ghi 1,90 ± 0,20. Bốn số IID còn lại của Hình 4 (87,77; 87,36; 86,24; 0,35) đều khớp dòng quên mẫu trong Bảng 1. Cũng nên gọi rõ tên "thiết lập mô phỏng" là backdoor (tr. 6). | Chưa |
| 1.6.1 | 5 | 5 | Đồng ý; mục 3.1 chia rõ ba trường hợp quên và tr. 3 nêu hai yêu cầu R1, R2. | Chưa |
| 2.1 | 5 | 5 | Đồng ý; nơi đăng và số trang khớp với trang đầu bài báo, hạng A* có dẫn nguồn. | Chưa |
| 2.2.1 | 5 | 5 | Đồng ý; nêu được nhóm người đọc và lợi ích cụ thể. | Chưa |
| 2.5 | 3 | 3 | Đồng ý; đã thấy các lỗi về Class-dis (tr. 6), "two conclusions" nhưng liệt kê ba (tr. 7) và FMU bị khai triển khác (tr. 7). Có thể thêm lỗi tiêu đề mục 2 "Relate Work" (tr. 2). | Chưa |
| 2.8.2.2 | 4 | 3 | **Điểm chưa khớp lý giải:** báo cáo dẫn NAFU cho thấy khi tính cả huấn luyện mô-đun phụ thì FedAU chậm hơn huấn luyện lại, trong khi lợi thế chính được chấm là tốc độ. Cùng Bảng 4 của NAFU còn ghi độ chính xác của FedAU là 24,0% so với 65,4%, và tỷ lệ backdoor còn 91,6% so với 0,11%; báo cáo chưa nêu hai số này. Để cân bằng, nên ghi thêm tác giả FedAU nói chi phí huấn luyện thêm chỉ khoảng 2 giây với AlexNet-CIFAR10 (tr. 7). | Chưa |
| 2.9 | 5 | 5 | Đồng ý; các thí nghiệm đều phục vụ một câu hỏi về quên trong học liên kết. | Chưa |
| 3.3 | 5 | 4 | Phần giới thiệu mạch lạc, nhưng mục 3.3.1 của báo cáo ghi phần động cơ nhận định khá rộng và thiếu đối chiếu định lượng. Bài nói các phương pháp hiện có "not feasible in practice" (tr. 2) mà không kèm số liệu ở phần này. Đây là thiếu sót nhỏ nên 4 hợp hơn. | Chưa |
| 3.6 | 3 | 2 | Tiêu chí hỏi hạn chế và hướng phát triển. Kết luận của bài (tr. 7) không nêu hạn chế nào, và câu cuối chỉ là hy vọng chung "a promising tool for future developments". Báo cáo nên ghi thẳng là thiếu cả hai; nếu giữ 3 thì cần giải thích thêm. | Chưa |
| IV | 5 | 5 | Đồng ý; đã công bố chính thức, có DOI và bản PDF công khai. | Chưa |

## 4. Nhật ký dùng AI

Ghi ngay khi dùng. Sau đó chép vào `\khaibaoai` trong `6_tai_lieu_ai.tex` (bài báo) và `nguon_ai.tex` (luận văn). Nếu bạn dùng các gợi ý có sẵn trong repo thì cũng ghi vào.

| Ngày | Công cụ | Dùng vào việc gì | Đã tự kiểm lại thế nào |
| --- | --- | --- | --- |
| 27/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Bài 1: tóm lược bài, chỉ phần cần đọc, gợi ý ý chính cho từng tiêu chí (có dùng gợi ý sẵn trong repo) | Linh tự viết nhận xét và cho điểm từ 1.1 đến 1.5.6 |
| 27/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Bài 1: đối chiếu nhận xét với PDF gốc, sửa chỗ chưa khớp, bổ sung ý, biên tập và soạn LaTeX cho 39 tiêu chí và phần kết luận | Linh đọc lại bản PDF của báo cáo, so với bảng điểm của mình và yêu cầu sửa các chỗ chưa đúng ý |
| 27/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Bài 1: đề xuất điểm cho 29 tiêu chí từ I.6.1 đến IV; góp ý điểm I.1, I.5.2, I.5.4 | Linh đã chốt điểm ngày 28/12/2026 |
| 27/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Bài 1: tra hạng tạp chí, quy trình phản biện, bài tổng quan cùng chủ đề (qua kết quả tìm kiếm) | Linh đã mở trang SCImago và Annual Reviews ngày 28/12/2026: xác nhận Q1 năm 2017; sửa II.3 vì trang không nói về phản biện ẩn danh |
| 27/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Luận văn: soạn nháp nhận xét và đề xuất điểm cho 10 tiêu chí, nhận xét chung Bước 4 và Bước 6 (có dùng gợi ý sẵn trong repo và bản nháp H1–H3) | Linh đã chốt điểm ngày 28/12/2026 |
| 28/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Rà soát lại Bài 1 và phần luận văn; soạn nháp tóm tắt và 5 câu hỏi vấn đáp | Linh đọc lại từng nhận xét, hỏi lại các chỗ chưa rõ (1.4, 1.5.2, 1.5.3, 1.6.4), yêu cầu sửa 1.5.2 và thêm đề xuất ở 1.5.3 |
| 28/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Đọc chéo Bài 4: đọc bài gốc và báo cáo, đề xuất điểm chấm lại cho 12 tiêu chí và soạn nháp góp ý; đối chiếu Bảng 4 của NAFU trên arXiv | Linh xem bản tóm tắt góp ý và đồng ý với các điểm đề xuất ngày 28/12/2026 |
| 30/12/2026 | Claude (Claude Code, Claude Opus 5.6) | Bài 1 và phần luận văn của Linh: thêm 70 câu trích nguyên văn; thêm câu về hạng tạp chí năm 2025 ở mục IV | Linh cung cấp ảnh SCImago; chờ Linh xem lại bản PDF |

## 5. Nguồn đã tra ngoài repo

Số trích dẫn, xếp hạng tạp chí, quy trình phản biện, bài báo liên quan.

| Thông tin | Nguồn (link) | Ngày tra |
| --- | --- | --- |
| Hạng Q1 năm 2017, ngành Kỹ thuật y sinh, SJR 4,251 | [SCImago](https://www.scimagojr.com/journalrank.php?category=2204) | 28/12/2026 |
| Quy trình mời viết và phản biện | [Annual Reviews](https://www.annualreviews.org/page/authors/editorial-policies) | 28/12/2026 |
| Tổng quan của Litjens và cộng sự (2017) | [arXiv 1702.05747](https://arxiv.org/abs/1702.05747) | 27/12/2026 |
| Tổng quan của Greenspan và cộng sự (2016) | [IUCC](https://cris.iucc.ac.il/en/publications/guest-editorial-deep-learning-in-medical-imaging-overview-and-fut/) | 27/12/2026 |
