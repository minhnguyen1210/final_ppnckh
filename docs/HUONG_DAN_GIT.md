# Hướng dẫn dùng repo

**Không ai push thẳng lên `main`** (GitHub đã khóa). Mỗi lần làm một phần, bạn đi đúng một vòng:

> Tạo nhánh mới từ `main` → viết → mở **pull request** (PR) → GitHub kiểm tra → Minh đọc và merge → xóa nhánh

PR nghĩa là xin gộp phần của mình vào bản chung. Vòng sau lại tạo nhánh mới.

**Tên nhánh:** tên bạn, gạch ngang, việc đang làm; không dấu, không khoảng trắng. Ví dụ `linh-bai1-phan1`, `ducanh-luanvan-buoc7`.

**Nên chia nhỏ:** mỗi PR một phần, ví dụ một phần của bài báo hoặc một bước của luận văn. PR nhỏ thì Minh đọc nhanh, và bạn không mất bài nếu máy hỏng.

## Trước khi bắt đầu

1. Tạo tài khoản [GitHub](https://github.com/signup), gửi tên tài khoản cho Minh.
2. Mở email mời của GitHub và bấm nhận lời.

## Cách 1: làm trên web, không cần cài gì

1. Mở [trang repo](https://github.com/minhnguyen1210/final_ppnckh), bấm ô chọn nhánh đang ghi `main`, gõ tên nhánh mới, bấm **Create branch ... from main**.
2. Kiểm tra ô chọn nhánh **đang là nhánh của bạn**. Mở file cần viết, bấm biểu tượng bút chì, sửa nội dung.
3. Bấm **Commit changes**, ghi ngắn việc đã làm, chọn **Commit directly to the ... branch**. Lặp lại bước 2 và 3 cho các file khác.
4. Mở tab **Pull requests**, bấm **New pull request**, chọn `base: main` và `compare:` nhánh của bạn, rồi **Create pull request**.

## Cách 2: làm trên máy

Cài [Git](https://git-scm.com/downloads). Lần đầu tiên:

```bash
git clone https://github.com/minhnguyen1210/final_ppnckh.git
cd final_ppnckh
```

Mỗi vòng làm việc:

```bash
git switch main                 # 1. về main
git pull                        # 2. lấy bản mới nhất
git switch -c linh-bai1-phan1   # 3. tạo nhánh mới (đổi thành tên của bạn)

# ... viết, lưu file ...

git status                      # 4. xem đã sửa những file nào
git add thanh_vien/C_Linh bao_cao/paper_01      # 5. chỉ thêm file của mình
git commit -m "Bài 1: viết xong phần I"         # 6. ghi ngắn việc đã làm
git push -u origin linh-bai1-phan1              # 7. đẩy nhánh lên
```

Sau đó mở trang repo trên GitHub, bấm **Compare & pull request**, rồi **Create pull request**.

Cần sửa thêm khi PR đang mở thì vẫn ở nhánh đó: sửa, `git add`, `git commit`, `git push`. PR tự cập nhật.

Thư mục của từng người, dùng cho bước 5:

| Người | Lệnh |
| --- | --- |
| Đức Anh | `git add thanh_vien/A_DucAnh bao_cao/paper_03 bao_cao/luan_van/A_DucAnh docs/SO_PHAT_HIEN.md` |
| Minh | `git add thanh_vien/B_Minh bao_cao/paper_02 bao_cao/luan_van/B_Minh docs/SO_PHAT_HIEN.md` |
| Linh | `git add thanh_vien/C_Linh bao_cao/paper_01 bao_cao/luan_van/C_Linh docs/SO_PHAT_HIEN.md` |
| Loan | `git add thanh_vien/D_Loan bao_cao/paper_04 bao_cao/luan_van/D_Loan docs/SO_PHAT_HIEN.md` |

## Đọc kết quả kiểm tra trên PR

Mỗi lần mở PR hoặc đẩy thêm commit, GitHub tự kiểm tra và **build lại toàn bộ PDF**. Khoảng 2 phút sau, cuối trang PR hiện kết quả **Kiểm tra và build PDF**. Bấm vào đó, chọn **Summary** ở góc trái: trang này có bảng kết quả và danh sách lỗi; cuối trang, mục **Artifacts** có hai file tải về:

- **PDF**: tất cả báo cáo, bảng phân công và hai bản mẫu.
- **submission**: gói nộp bài mới nhất. Còn thiếu nội dung thì có thêm `CHUA_NOP_DUOC.txt` ghi rõ thiếu gì.

- Dấu ✅: không có lỗi. Cảnh báo vẫn có thể còn, đó là việc chưa làm xong.
- Dấu ❌: xem mục **Lỗi** và **Build PDF**, sửa rồi đẩy lại trên cùng nhánh.

## Dành cho Minh: cách merge

1. Mở PR: phải có dấu xanh. Đọc tab **Files changed** và PDF trong phần Summary.
2. Bấm **Review changes**, chọn **Approve**. Cần sửa thì chọn **Request changes** và ghi rõ.
3. Bấm mũi tên cạnh nút merge, chọn **Create a merge commit**, rồi bấm **Delete branch**.

GitHub không cho tự duyệt PR của mình, nên với PR của Minh thì tích ô cho phép bỏ qua duyệt rồi merge.

Sau khi merge, GitHub build lại một lần nữa trên `main`, nên bản mới nhất luôn có ở tab **Actions**, lần chạy trên cùng của `main`. Nếu `bao_cao/pdf` hoặc `submission` cũ hơn nội dung thì trang đó sẽ nhắc.

Cập nhật PDF, bảng điểm chung và gói nộp trên máy: tạo nhánh mới như trên, chạy hai lệnh này, rồi commit và mở PR.

```bash
python tools/build.py --xuat
git add bao_cao/pdf submission docs/BANG_DIEM.md
```

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| `push` báo `Changes must be made through a pull request` | Bạn đang ở `main`. Chạy `git switch -c <tên nhánh mới>` rồi push nhánh đó; bài đã commit vẫn còn |
| `git switch main` báo `would be overwritten` | Đang có phần chưa commit. Commit vào nhánh hiện tại trước |
| `git pull` ở `main` báo xung đột hoặc `diverged` | Nhắn Minh, đừng tự xử lý |
| Lỡ sửa file của người khác, chưa commit | `git restore <đường dẫn file>` (mất phần vừa sửa ở file đó) |
| PR báo `This branch has conflicts` | Nhắn Minh |
| `push` báo không có quyền | Chưa được mời, hoặc chưa nhận lời mời trong email của GitHub |

## Quy ước

- Lời ghi commit: ngắn, tiếng Việt, nói rõ phần nào. Ví dụ `Luận văn: điền 5.1 đến 5.6`.
- **Không ghi AI là đồng tác giả** trong commit và mô tả PR. Cách sửa khi lỡ ghi: [CONTRIBUTING.md](../CONTRIBUTING.md).
- Tên file và thư mục: không dấu, không khoảng trắng.
- Không sửa file dùng chung: `docs/` (trừ sổ phát hiện), `submission/`, `tai_lieu/`, `bao_cao/chung/`, `bao_cao/template/`, file khung `BaoCao_*.tex`. Cần đổi thì báo Minh.
