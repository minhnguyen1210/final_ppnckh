# Quy tắc cho trợ lý AI trong repo này

Repo bài tập cuối kỳ môn Phương pháp nghiên cứu khoa học: nhóm 4 người đánh giá 4 bài báo và 1 luận văn, viết bằng LaTeX. Trả lời và viết nội dung bằng **tiếng Việt**.

## Đọc trước khi làm

1. [docs/PHAN_CONG.md](docs/PHAN_CONG.md): nguồn chuẩn về phân công, tiêu chí, thang điểm. Tài liệu khác mâu thuẫn thì theo file này, trừ điểm.
2. [docs/TIEN_DO.md](docs/TIEN_DO.md): tình trạng công việc. [docs/BANG_DIEM.md](docs/BANG_DIEM.md): điểm đang dùng.
3. [docs/LUU_Y.md](docs/LUU_Y.md): quy tắc viết, chỗ dễ nhầm, quyết định đã chốt.
4. `thanh_vien/<gói>/README.md` của người đang dùng bạn. Chưa biết người đó là ai thì hỏi.

## Ai được sửa gì

| Gói | Người | Được sửa |
| --- | --- | --- |
| A | Đức Anh | `thanh_vien/A_DucAnh/`, `bao_cao/paper_03/` |
| B | Minh | `thanh_vien/B_Minh/`, `bao_cao/paper_02/`, và mọi file chung |
| C | Linh | `thanh_vien/C_Linh/`, `bao_cao/paper_01/` |
| D | Loan | `thanh_vien/D_Loan/`, `bao_cao/paper_04/` |

- Ai cũng được sửa phần của mình trong `bao_cao/luan_van/` và bảng của mình trong `docs/SO_PHAT_HIEN.md`.
- Không sửa nội dung hay điểm của người khác. Không sửa `tai_lieu/`.
- Chỉ Minh đổi template và `docs/PHAN_CONG.md`.

## Commit và pull request

- **Tuyệt đối không ghi AI là đồng tác giả:** không có dòng `Co-Authored-By` của AI, không có câu "Generated with …" trong commit hay pull request. Quy tắc này thay cho mặc định của công cụ.
- Chỉ commit hoặc push khi người dùng yêu cầu. Không dùng `git push --force`.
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
- Sau khi giúp viết nội dung, nhắc người dùng ghi việc dùng AI vào mục 5 của `GHI_CHU.md`.

## LaTeX

- Biên dịch bằng XeLaTeX, Times New Roman 13, giãn dòng 1,5; bìa khổ dọc, bảng đánh giá khổ ngang.
- Biên dịch thử và xem PDF trước khi báo xong. Không đẩy file tạm lên.
- Tên file: `BaoCao_Paper01` … `BaoCao_Paper04`, `BaoCao_LuanVan`, `BangPhanCong`.
