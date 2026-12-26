# Nơi viết báo cáo

Cách viết và biên dịch: [docs/HUONG_DAN_LATEX.md](../docs/HUONG_DAN_LATEX.md).

## Mỗi người sửa file nào

**Không có file nào hai người cùng sửa.** File khung `BaoCao_*.tex` tự lấy nội dung từ các file dưới đây và xếp đúng thứ tự.

### Bài báo

| Người viết | Thư mục |
| --- | --- |
| Linh | [paper_01/noi_dung](paper_01/noi_dung/) |
| Minh | [paper_02/noi_dung](paper_02/noi_dung/) |
| Đức Anh | [paper_03/noi_dung](paper_03/noi_dung/) |
| Loan | [paper_04/noi_dung](paper_04/noi_dung/) |

Trong mỗi thư mục:

| File | Nội dung |
| --- | --- |
| `1_thong_tin_tom_tat.tex` | Thông tin công trình, tóm tắt |
| `2_phan_I.tex` | Phần I, 15 tiêu chí |
| `3_phan_II.tex` | Phần II, 14 tiêu chí |
| `4_phan_III_IV.tex` | Phần III, 9 tiêu chí, và phần IV, 1 tiêu chí |
| `5_ket_luan.tex` | Điểm mạnh, hạn chế, khuyến nghị |
| `6_tai_lieu_ai.tex` | Tài liệu tham khảo, khai báo AI |

### Luận văn

| Người viết | File | Có gì trong đó |
| --- | --- | --- |
| Đức Anh | [A_DucAnh/buoc7.tex](luan_van/A_DucAnh/buoc7.tex) | 7.4–7.10, nhận xét chung Bước 7 |
| Minh | [B_Minh/buoc1.tex](luan_van/B_Minh/buoc1.tex) | 1.1–1.6, nhận xét chung Bước 1 |
| Minh | [B_Minh/buoc2.tex](luan_van/B_Minh/buoc2.tex) | 2.1–2.5, nhận xét chung Bước 2 |
| Linh | [C_Linh/buoc4.tex](luan_van/C_Linh/buoc4.tex) | 4.2, 4.3, nhận xét chung Bước 4 |
| Linh | [C_Linh/buoc6.tex](luan_van/C_Linh/buoc6.tex) | 6.1–6.5, nhận xét chung Bước 6 |
| Linh | [C_Linh/buoc7.tex](luan_van/C_Linh/buoc7.tex) | 7.1–7.3 |
| Loan | [D_Loan/buoc3.tex](luan_van/D_Loan/buoc3.tex) | 3.1–3.3, nhận xét chung Bước 3 |
| Loan | [D_Loan/buoc4.tex](luan_van/D_Loan/buoc4.tex) | 4.1, 4.4 |
| Loan | [D_Loan/buoc5.tex](luan_van/D_Loan/buoc5.tex) | 5.1–5.6, nhận xét chung Bước 5 |
| Loan | [D_Loan/phan_I.tex](luan_van/D_Loan/phan_I.tex), [phan_V.tex](luan_van/D_Loan/phan_V.tex) | Tóm tắt luận văn; kết luận |
| Mỗi người | `cau_hoi.tex`, `nguon_ai.tex` trong thư mục của mình | Câu hỏi phản biện; nguồn và khai báo AI |

Bước 4 và Bước 7 có hai người chấm nên tách thành hai file ở hai thư mục.

## Chỉ Minh sửa

| Đường dẫn | Nội dung |
| --- | --- |
| [chung](chung/) | Kiểu trình bày, tên tiêu chí, thang điểm, thông tin trang bìa |
| [template](template/) | Hai template mẫu có ví dụ, để xem cách viết |
| [bang_phan_cong](bang_phan_cong/) | Bảng phân công nộp giảng viên |
| File `BaoCao_*.tex`, `luan_van/phan_II.tex` | Khung của từng báo cáo |

## PDF

[bao_cao/pdf](pdf/) chứa bản PDF mới nhất, do GitHub tự build mỗi khi `main` có thay đổi. **Không sửa hay đẩy file vào đây.** PDF bạn build trên máy nằm trong thư mục `build/` và không bị đẩy lên.
