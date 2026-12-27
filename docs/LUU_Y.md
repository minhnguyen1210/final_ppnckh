# Lưu ý khi viết và chấm

Bản rút gọn để tra nhanh. Quy định đầy đủ ở [PHAN_CONG.md](PHAN_CONG.md).

## Chấm điểm

| Điểm | Mức | Khi nào |
| --- | --- | --- |
| 5 | Tốt | Đáp ứng đầy đủ, có dẫn chứng rõ, không có thiếu sót đáng kể |
| 4 | Khá | Đáp ứng phần lớn, thiếu sót nhỏ sửa nhanh được |
| 3 | Trung bình | Đáp ứng một phần, còn thiếu sót quan trọng |
| 2 | Yếu | Phần lớn chưa đáp ứng, hoặc sai sót nghiêm trọng |
| 1 | Kém | Hoàn toàn không có, hoặc sai |
| KĐG | Không đánh giá | File không chứa phần cần chấm; ghi lý do và không tính vào trung bình |

- Chỉ dùng điểm nguyên. Dùng hết thang khi có căn cứ; đừng cho "Tốt" ở mọi dòng như file mẫu bài báo.
- **Thiếu khác với KĐG.** Công trình đáng lẽ phải có mà không có thì chấm điểm thấp.
- Điểm phải khớp với lý giải: điểm 5 không đi kèm hạn chế lớn.
- Với luận văn, mỗi điểm từ 3 trở xuống kèm một đề xuất cụ thể.

## Viết lý giải

- Mỗi tiêu chí khoảng 3–8 dòng, nêu cả ưu điểm và hạn chế.
- Trích tối đa 1–2 câu ngắn, rồi diễn giải bằng lời của mình. Không dịch hay tóm tắt lại bài.
- Con số nào tính lại thì ghi luôn cách tính.
- Số trích dẫn, xếp hạng tạp chí, quy trình phản biện: ghi nguồn và ngày tra.
- Hạn chế tác giả đã tự nêu thì ghi rõ là tác giả đã nêu.
- Không viết các câu kiểu "dựa theo slide", "theo mẫu".

## Dễ nhầm

- **Số trang** là số thứ tự trang của file PDF, không phải số in trên trang. Ví dụ trang 9 của `paper_01.pdf` in số 229.
- **Mã tiêu chí trùng dạng với số mục luận văn.** "5.2" là tiêu chí; mục 5.2 của luận văn thì viết "LV 5.2" trong ghi chú và "mục 5.2 của luận văn" trong báo cáo.
- **Số thứ tự bài không theo thứ tự gói:** gói A làm Bài 3, B làm Bài 2, C làm Bài 1, D làm Bài 4.
- **Bài 1 và Bài 2 là bài tổng quan.** Vẫn chấm đủ 39 tiêu chí, nhưng hiểu theo nghĩa tương đương. Xem [cuối Mục 4.1](PHAN_CONG.md#41-tiêu-chí-đánh-giá-bài-báo-39-tiêu-chí).
- **Bài 4 không có phụ lục trong file.** Chỗ nào dẫn sang phụ lục thì ghi "không kiểm chứng được vì file không có phụ lục".
- **Hai file mẫu chỉ để xem bố cục.** Cả hai đều không có điểm số; không chép câu chữ.

## Dùng AI

- Kiểm lại mọi nhận định của AI trong bản gốc, nhất là số trang, con số và câu trích. AI có thể đọc nhầm bảng hoặc hiểu sai một câu.
- Không để AI tự quyết định điểm. Giảng viên có thể hỏi vì sao bạn chấm như vậy.
- Ghi công cụ và việc đã dùng vào mục 4 của `GHI_CHU.md` ngay khi dùng xong.

## Repo đang công khai

Ai cũng xem được repo. Không đưa lên email, số điện thoại, mật khẩu hay tin nhắn riêng.

## Quyết định đã chốt

| Ngày | Quyết định | Ai chốt |
| --- | --- | --- |
| 26/12/2026 | Nộp PDF và mã nguồn LaTeX, không cần `.docx` như đề ghi | Giảng viên đồng ý, Minh báo lại |
| 26/12/2026 | Repo để công khai | Minh |
| 27/12/2026 | Báo cáo bài báo: bìa dọc, phần sau nằm ngang, bảng 4 cột, giãn dòng 1,5; bỏ mục tóm tắt và nhận xét chung từng phần | Minh |
| 27/12/2026 | Báo cáo luận văn: cùng bố cục với bài báo (bìa dọc, phần sau nằm ngang, bảng 4 cột, giãn dòng 1,5); giữ mục tóm tắt, nhận xét chung từng bước; không có mục câu hỏi phản biện vì đề bài và file mẫu không yêu cầu | Minh |
| 26/12/2026 | CI không tự commit. Minh cập nhật PDF chung trong `bao_cao/pdf/` | Minh |
| 27/12/2026 | Đưa thư mục `submission/` lên repo để cả nhóm xem; Minh cập nhật cùng lúc với `bao_cao/pdf/` | Minh |
| 27/12/2026 | Mỗi PR và mỗi lần merge, CI build lại toàn bộ PDF và tạo gói `submission`, tải ở mục Artifacts | Minh |
| 26/12/2026 | Commit và pull request không ghi AI là đồng tác giả | Minh |
| 26/12/2026 | Mỗi phần việc một nhánh mới và một PR; Minh đọc lại rồi mới merge; không ai push thẳng lên `main` | Minh |
| 26/12/2026 | Bài 3 đã đăng chính thức trên IEEE TIFS, không còn là bản thảo ([TRA_CUU.md](TRA_CUU.md)) | Đã đối chiếu Crossref và arXiv |
| 26/12/2026 | Sửa gợi ý Bài 2: DFT-Net có được mô tả trong bài, dưới tên "DR-Net" (tr. 8) | Đã đối chiếu bản gốc |
