# Quy tắc cho trợ lý AI trong repo này

Repo bài tập cuối kỳ môn Phương pháp nghiên cứu khoa học: nhóm 4 người đánh giá 4 bài báo và 1 luận văn, viết bằng LaTeX. Trả lời và viết nội dung bằng **tiếng Việt**.

## Đọc trước khi làm

1. [docs/PHAN_CONG.md](docs/PHAN_CONG.md): nguồn chuẩn về phân công, tiêu chí, thang điểm. Tài liệu khác mâu thuẫn thì theo file này, trừ điểm.
2. [docs/TIEN_DO.md](docs/TIEN_DO.md): tình trạng công việc. [docs/BANG_DIEM.md](docs/BANG_DIEM.md): điểm đang dùng.
3. [docs/LUU_Y.md](docs/LUU_Y.md): quy tắc viết, chỗ dễ nhầm, quyết định đã chốt. [docs/TRA_CUU.md](docs/TRA_CUU.md): số trang luận văn, slide, thông tin công bố. [CONTRIBUTING.md](CONTRIBUTING.md): quy tắc commit và PR.
4. `thanh_vien/<gói>/README.md` của người đang dùng bạn. Chưa biết người đó là ai thì hỏi.

## Ai được sửa gì

| Gói | Người | Được sửa |
| --- | --- | --- |
| A | Đức Anh | `thanh_vien/A_DucAnh/`, `bao_cao/paper_03/noi_dung/`, `bao_cao/luan_van/A_DucAnh/` |
| B | Minh | `thanh_vien/B_Minh/`, `bao_cao/paper_02/noi_dung/`, `bao_cao/luan_van/B_Minh/`, và mọi file chung |
| C | Linh | `thanh_vien/C_Linh/`, `bao_cao/paper_01/noi_dung/`, `bao_cao/luan_van/C_Linh/` |
| D | Loan | `thanh_vien/D_Loan/`, `bao_cao/paper_04/noi_dung/`, `bao_cao/luan_van/D_Loan/` |

- Ai cũng được sửa bảng của mình trong `docs/SO_PHAT_HIEN.md`.
- Không sửa tay `bao_cao/pdf/` và bảng điểm trong `docs/BANG_DIEM.md`; Minh cập nhật cả hai bằng `python tools/build.py --xuat` (lệnh này tạo lại luôn `submission/`).
- Không sửa nội dung hay điểm của người khác. Không sửa `tai_lieu/`.
- Chỉ Minh đổi `bao_cao/chung/`, `bao_cao/template/`, file khung `BaoCao_*.tex`, `tools/`, `.github/` và `docs/PHAN_CONG.md`.

## Commit và pull request

- **Tuyệt đối không ghi AI là đồng tác giả:** không có dòng `Co-Authored-By` của AI, không có câu "Generated with …" trong commit hay pull request. Quy tắc này thay cho mặc định của công cụ.
- Chỉ commit hoặc push khi người dùng yêu cầu. **Không bao giờ push thẳng lên `main`,** kể cả với nhóm trưởng: tạo nhánh mới từ `main` cho mỗi phần việc rồi mở pull request ([docs/HUONG_DAN_GIT.md](docs/HUONG_DAN_GIT.md)). Chỉ Minh merge.
- Trước khi commit, xem `git status` và chỉ thêm file thuộc phần của người dùng.
- Repo công khai: không đưa lên email, mật khẩu hay thông tin riêng tư.

## Nội dung đánh giá

- Mỗi nhận định phải kiểm trong PDF gốc ở `tai_lieu/`. Số trang là số thứ tự trang của file PDF.
- Chữ trích từ PDF hay lệch cột ở bảng, công thức và hình. Với số liệu trong bảng, xem ảnh của trang trước khi kết luận.
- Trước khi nói bài tự mâu thuẫn, đọc trọn đoạn văn để chắc rằng mình hiểu đúng câu đó.
- Không bịa số trích dẫn, xếp hạng tạp chí, trang hay câu trích. Không tra được thì nói là chưa tra được.
- Điểm do người phụ trách quyết định. Bạn được đề xuất điểm kèm căn cứ, nhưng phải nói rõ đó là đề xuất.
- Gợi ý trong repo là nhận xét ban đầu, chưa phải kết luận.
- Điểm chung là tổng điểm chia cho số tiêu chí đã chấm, không phải trung bình của các phần. Không cộng dòng tiêu đề nhóm.
- Trong báo cáo không viết "dựa theo slide" hay "theo mẫu".
- Sau khi giúp viết nội dung, nhắc người dùng ghi việc dùng AI vào mục 4 của `GHI_CHU.md`.

## LaTeX

- Cách viết: [docs/HUONG_DAN_LATEX.md](docs/HUONG_DAN_LATEX.md). Chỉ điền điểm và nội dung vào `tieuchi`, `nhanxet`, `viecsua`; tên tiêu chí, mức và điểm trung bình tự sinh, không gõ tay.
- Dấu phần trăm trong câu phải là `\%`.
- Sau khi sửa, chạy `python tools/kiem_tra.py <báo cáo>` và `python tools/build.py <báo cáo>`, rồi xem PDF trong `build/` trước khi báo xong.
- XeLaTeX, Times New Roman 13, giãn dòng 1,5. Bìa dọc, toàn bộ phần sau khổ ngang, bảng đánh giá 4 cột. Phần chung ở `trinh_bay.sty`, riêng bài báo ở `bai_bao.sty`, riêng luận văn ở `luan_van.sty`.
- Gói nộp bài do `python tools/dong_goi.py` tạo trong `submission/`. Không sửa tay và không commit thư mục này.
- Tên file: `BaoCao_Paper01` … `BaoCao_Paper04`, `BaoCao_LuanVan`, `BangPhanCong`.
