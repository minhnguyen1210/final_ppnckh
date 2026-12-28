# Ghi chú của Đức Anh (gói A)

Những phần không nằm trong báo cáo LaTeX.

## 1. Tóm tắt Bài 3 để ôn vấn đáp

- **Bài nói gì:** Wang, Sanchez, Li và Clarke (IEEE TIFS 2025; bản đánh giá là arXiv:2501.01760v2) đề xuất khung học tương phản **OrdCon** (*Order-Enhanced Contrastive Learning*) nhằm trích xuất đặc trưng tuổi có tính tổng quát hóa cao cho hai tác vụ: ước lượng tuổi và nhận dạng khuôn mặt bất biến theo tuổi (AIFR). Thay vì chỉ ánh xạ ảnh vào nhãn tuổi, OrdCon kết hợp hai mục tiêu: (1) *order learning* căn chỉnh vector hướng giữa các cặp đặc trưng theo chiều tiến triển/đảo ngược của lão hóa và (2) *soft proxy matching loss* kéo đặc trưng về tâm tuổi tương ứng đồng thời đẩy xa các tâm khác tỷ lệ theo hiệu tuổi. Với AIFR, bài mở rộng từ công trình tiền nhiệm CACon bằng kiến trúc đa nhiệm, dùng GAN sinh ảnh ở mọi nhóm tuổi khác và lớp đảo gradient (GRL) để tách thông tin tuổi khỏi đặc trưng danh tính. Thực nghiệm tiến hành trên MORPH II, FG-NET và AgeDB với backbone ResNet-50.
- **Ba điểm mạnh:**
  1. **Vượt trội ở đánh giá chéo bộ dữ liệu:** dẫn đầu cả 6 cặp chéo tập ở ước lượng tuổi (giảm trung bình 1,09 MAE so với đối thủ tốt nhất từng cột và 1,28 MAE so với RNC, Table IV) lẫn cả 6 cặp chéo tập ở AIFR (tăng trung bình 1,87% Rank-1, Table VII), đồng thời đạt chỉ số Align (0,40) và Div (0,56) tốt nhất (Table VIII).
  2. **Khung phương pháp thống nhất và trực quan:** giải quyết đồng thời hai bài toán liên quan trên ba bộ dữ liệu chuẩn, kèm trực quan hóa không gian đặc trưng thuyết phục (Fig. 1, 4–6) và tự nhận định thẳng thắn một số hạn chế kỹ thuật ở mục V.B.
  3. **Nơi công bố và nền tảng tài liệu rất tốt:** đã đăng chính thức trên tạp chí Q1 đầu ngành *IEEE Transactions on Information Forensics and Security* (tập 20, tr. 8525–8540, 2025; IF 8; SJR 2,193), trích dẫn 95 nguồn chủ yếu từ các hội nghị/tạp chí hàng đầu, chỉ 1 preprint arXiv và tỷ lệ tự trích dẫn thấp (5,26%).
- **Ba điểm yếu lớn nhất:**
  1. **Nhiều lỗi ký hiệu và công thức toán học nghiêm trọng:** công thức (3) trùng chỉ số $i$; công thức (13)–(16) dùng nhầm ảnh $x^{(i)}$ thay cho đặc trưng $z_{age}^{(i)}$ và thiếu hàm $\log$ khiến $\mathcal{L}_{proxy}$ không bị chặn dưới; công thức (20) viết sai mẫu số; công thức (26) dùng trực tiếp $t$ là epoch với $\gamma = 10$ khiến $\lambda_{grl} \approx 1$ ngay lập tức thay vì tăng dần.
  2. **Số liệu tóm tắt và nhận định không khớp bảng gốc:** tóm tắt ghi giảm MAE chéo tập khoảng 1,38 nhưng tính lại từ Table IV chỉ được 1,09 (so với đối thủ tốt nhất từng cột) hoặc 1,28 (so với RNC); mục IV.C.2 nhận định MAE chéo tập trên MORPH II chỉ "slightly higher" trong khi thực tế tăng gấp 2,7–5,2 lần so với cùng tập (6,37 và 10,72 so với 2,07–2,36).
  3. **Khả năng tái lập, tính công bằng thực nghiệm và chi phí chưa thuyết phục:** chưa công bố mã nguồn, thiếu nhiều siêu tham số ($\tau$, tốc độ học), không có độ lệch chuẩn hay kiểm định thống kê trên cả 10 bảng, không báo cáo thời gian/GPU dù pre-training dùng batch 4.096 trong 400–1.000 epoch, và nhánh AIFR dùng thêm ảnh sinh từ GAN mà phần lớn baseline không có.
- **Điểm trung bình và kết luận:** **3,54/5** (7,08/10) — Xếp loại **Khá** (Phần I: 3,40; Phần II: 3,57; Phần III: 3,56; Phần IV: 5,00). Khuyến nghị: **Sửa nhỏ** (công trình có ý tưởng và bằng chứng chéo tập tốt, nhưng bản thảo cần hiệu đính chính xác công thức, số liệu tóm tắt, lỗi thuật ngữ "matrix/metric" và bổ sung điều kiện tái lập).

## 2. Câu hỏi vấn đáp kèm đáp án (5 câu)

Ít nhất một câu dạng "Vì sao nhóm chấm tiêu chí này … điểm?".

| # | Câu hỏi | Đáp án ngắn |
| --- | --- | --- |
| 1 | Vì sao nhóm chỉ chấm tiêu chí I.5.3 (tính nhất quán giữa kết quả và kết luận) 2 điểm dù mức tăng +1,87% cho AIFR là khớp? | Vì phần ước lượng tuổi có hai sai lệch nghiêm trọng: tóm tắt ghi giảm MAE trung bình ~1,38 (tr. 1) nhưng tính lại 6 cặp từ Table IV (tr. 10) chỉ được 1,09 so với đối thủ tốt nhất từng cột (FaRL+MLP đạt 9,82 ở MO⇒AG) và 1,28 so với RNC; ngoài ra, tr. 9 viết MAE chéo tập trên MORPH II chỉ "slightly higher" dù thực tế tăng gấp 2,7–5,2 lần (6,37 và 10,72 so với 2,07–2,36 ở Table II). |
| 2 | Vì sao nhóm chấm tiêu chí III.4 (phát biểu bài toán và thiết kế thuật toán) 2 điểm? | Dù trực giác ở Fig. 2–3 rõ, phần công thức có nhiều lỗi cốt lõi: trùng chỉ số ở công thức (3) và không định nghĩa hàm $v(\cdot,\cdot)$; công thức (13)–(16) dùng nhầm $x^{(i)}$ thay vì $z_{age}^{(i)}$ và thiếu $\log$ trước tỷ số hàm mũ; công thức (20) sai mẫu số; công thức (26) không chuẩn hóa $t \in [0,1]$ nên với $\gamma=10$ thì $\lambda_{grl} \approx 1$ ngay sau epoch 500; đồng thời bài thiếu phân tích độ phức tạp thời gian, bộ nhớ và chứng minh lý thuyết. |
| 3 | Bài báo đã được đăng trên tạp chí Q1 uy tín là IEEE TIFS (II.1 đạt 5 điểm), vì sao bản đánh giá vẫn còn nhiều lỗi công thức, chính tả và dòng "Journal of LaTeX Class Files"? | Tệp giao đánh giá là bản arXiv v2 (nộp ngày 03/08/2025, ngay sau khi bài được chấp nhận ngày 30/07/2025 và trước bản dàn trang cuối của nhà xuất bản ngày 08/08/2025), nên còn sót header mẫu IEEEtran và lỗi biên tập bản thảo. Nhóm tách bạch uy tín nơi công bố (II.1, IV.1 đạt 5 điểm) với chất lượng kỹ thuật thực tế của bản thảo đang chấm (II.4, II.5 đạt 3 điểm; III.4 đạt 2 điểm) thay vì suy diễn chất lượng từ uy tín tạp chí. |
| 4 | Vì sao nhóm nhận xét việc so sánh ở bài toán AIFR (I.6.4) chưa hoàn toàn công bằng? | Vì ở mục III.C (tr. 7), OrdCon dùng một mô hình GAN huấn luyện sẵn [58] để sinh thêm ảnh nhân tạo ở tất cả các nhóm tuổi khác cho mỗi ảnh đầu vào, tạo ra lượng dữ liệu huấn luyện mở rộng đáng kể. Trong khi đó, các baseline phân lớp (OE-CNN, DAL, IEFP) và học tương phản (SimCLR, SupCon, ngay cả CACon chỉ sinh 1 nhóm ngẫu nhiên) không có lợi thế dữ liệu tổng hợp này. |
| 5 | Điểm mới thực sự của OrdCon so với RNC, GOL và CACon là gì, và vì sao tuyên bố "đầu tiên" ở tr. 2 bị chấm 3 điểm (II.8.2.1)? | OrdCon kết hợp ưu điểm của GOL (tương phản vector hướng theo thứ tự) với soft proxy matching loss có trọng số theo hiệu tuổi (khắc phục việc RNC bỏ qua chiều thứ tự và GOL đẩy các cụm như nhau) và mở rộng CACon sang học đa nhiệm theo tiến trình lão hóa. Tuy nhiên, tuyên bố là công trình đầu tiên nghiên cứu và định lượng tổng quát hóa cho dữ liệu thứ tự (tr. 2) là quá mạnh vì chính bài đã trích dẫn Akbari và cộng sự [17], [18] và Paplhám, Franc [51] về tổng quát hóa chéo tập cho ước lượng tuổi. |

## 3. Góp ý đọc chéo: Bài 2 của Minh

Tự chấm lại ít nhất 10 tiêu chí, ưu tiên chỗ được 1, 2 hoặc 5 điểm. Lệch từ 2 điểm trở lên thì hai người trao đổi để thống nhất. Góp ít nhất 3 ý, trong đó ít nhất 1 ý về điểm chưa khớp với lý giải hoặc thiếu dẫn chứng.

| Tiêu chí | Điểm của người viết | Điểm bạn chấm lại | Góp ý | Đã xử lý chưa |
| --- | --- | --- | --- | --- |
| | | | | |

## 4. Nhật ký dùng AI

Ghi ngay khi dùng. Sau đó chép vào `\khaibaoai` trong `6_tai_lieu_ai.tex` (bài báo) và `nguon_ai.tex` (luận văn). Nếu bạn dùng các gợi ý có sẵn trong repo thì cũng ghi vào.

| Ngày | Công cụ | Dùng vào việc gì | Đã tự kiểm lại thế nào |
| --- | --- | --- | --- |
| 28/12/2026 | Gemini (Google) và gợi ý AI trong repo | Bài 3 – Thông tin bài báo và Phần IV: tra cứu xếp hạng tạp chí IEEE TIFS, quy trình phản biện, hồ sơ xuất bản và chuẩn hóa định dạng nguồn tham khảo | Mở đối chiếu trực tiếp trang IEEE SPS, kho PEARL Đại học Plymouth, arXiv, dữ liệu SCImago 2025, Crossref và OpenAlex; kiểm lại tập, trang và DOI |
| 28/12/2026 | Gemini (Google) và gợi ý AI trong repo | Bài 3 – Phần I: tính lại chênh lệch MAE và Rank-1 ở Table IV, VII, thống kê 95 tài liệu tham khảo (năm, tự trích dẫn), đề xuất điểm và soạn nháp nhận xét | Tự mở `paper_03.pdf` đối chiếu từng số liệu ở Table I–X, kiểm lại phép tính trung bình 6 cặp chéo tập và tự quyết định điểm cho toàn bộ 15 tiêu chí |
| 28/12/2026 | Gemini (Google) và gợi ý AI trong repo | Bài 3 – Phần II, Phần III, Kết luận và ôn vấn đáp: rà lỗi công thức (2)–(26), lỗi thuật ngữ/ngữ pháp, kiểm tuyên bố tính mới, soạn nháp nhận xét, tóm tắt và 5 câu hỏi vấn đáp | Kiểm trực tiếp từng công thức, Fig. 1–6, lỗi chữ và tài liệu [17], [18], [51] trên PDF gốc; chạy `kiem_tra.py` và biên dịch kiểm tra PDF trước khi tạo PR |

## 5. Nguồn đã tra ngoài repo

Số trích dẫn, xếp hạng tạp chí, quy trình phản biện, bài báo liên quan.

| Thông tin | Nguồn (link) | Ngày tra |
| --- | --- | --- |
| Bản tiền ấn phẩm arXiv v2 của Bài 3 (`arXiv:2501.01760v2`, 03/08/2025) | https://arxiv.org/abs/2501.01760 | 28/12/2026 |
| Hồ sơ xuất bản chính thức trên IEEE TIFS (chấp nhận 30/07/2025, công bố 08/08/2025, tập 20, tr. 8525–8540, Green OA) | https://pearl.plymouth.ac.uk/secam-research/2166/ | 28/12/2026 |
| Thông tin IEEE TIFS: Impact Factor = 8, phạm vi sinh trắc học và hướng dẫn tính tái lập cho bài học sâu | https://signalprocessingsociety.org/publications-resources/ieee-transactions-information-forensics-and-security/about-transactions | 28/12/2026 |
| Quy trình phản biện IEEE SPS (single-blind, tối thiểu 2 phản biện độc lập, kiểm tra đạo văn) | https://signalprocessingsociety.org/publications-resources/guidelines-editors-chief | 28/12/2026 |
| Quy định độ dài tối đa 16 trang cho bản chỉnh sửa của tạp chí IEEE SPS | https://signalprocessingsociety.org/publications-resources/guest-editor-responsibilities | 28/12/2026 |
| Xếp hạng SCImago 2025 của IEEE TIFS (Q1 cả 2 lĩnh vực, SJR 2,193, hạng 4/221 và 19/423, mô hình thuê bao) | https://scienceaijournal.com/journals/ieee-transactions-on-information-forensics-and-security-1556-6013 | 28/12/2026 |
| Số trích dẫn Crossref (13 lượt) | https://api.crossref.org/works/10.1109/TIFS.2025.3597187 | 26/12/2026 |
| Số trích dẫn OpenAlex (15 lượt) | https://api.openalex.org/works/doi:10.1109/TIFS.2025.3597187 | 26/12/2026 |
