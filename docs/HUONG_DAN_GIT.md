# Hướng dẫn dùng repo

Mỗi người làm trên **nhánh của mình**, xong một phần thì mở **pull request** (PR) vào `main`. GitHub tự kiểm tra và build PDF, rồi Minh merge. Vì mỗi người chỉ sửa file của mình nên hầu như không xung đột.

| Người | Tên nhánh |
| --- | --- |
| Đức Anh | `ducanh` |
| Minh | `minh` |
| Linh | `linh` |
| Loan | `loan` |

## Cách 1: làm trên máy

Lần đầu:

```bash
git clone https://github.com/minhnguyen1210/final_ppnckh.git
cd final_ppnckh
git switch -c ducanh            # thay bằng tên nhánh của bạn
```

Mỗi lần làm việc:

```bash
git pull --rebase origin main   # 1. lấy bản mới nhất TRƯỚC khi sửa
# ... sửa file của mình ...
git status                      # 2. xem đã sửa những file nào
git add thanh_vien/A_DucAnh bao_cao/paper_03 bao_cao/luan_van/A_DucAnh   # 3. chỉ thêm file của mình
git commit -m "Bài 3: viết xong phần I"                                  # 4. ghi ngắn việc đã làm
git push -u origin ducanh --force-with-lease                             # 5. đẩy nhánh của mình lên
```

Sau đó mở trang repo trên GitHub, bấm **Compare & pull request**, rồi **Create pull request**. PR đang mở sẽ tự cập nhật mỗi khi bạn đẩy thêm.

`--force-with-lease` cần thiết vì `rebase` viết lại các commit của bạn. Chỉ dùng trên nhánh của mình, **không bao giờ dùng trên `main`**.

## Cách 2: sửa ngay trên web

1. Mở file trên GitHub, bấm biểu tượng bút chì, sửa nội dung.
2. Bấm **Commit changes**, chọn **Create a new branch**, rồi mở pull request.

Để đánh dấu việc đã xong trong `TIEN_DO.md`, đổi `- [ ]` thành `- [x]`.

## Đọc kết quả kiểm tra trên PR

Vài phút sau khi mở PR, GitHub bình luận bảng kết quả và link tải PDF.

- Dấu ✅: không có lỗi, Minh merge được. Cảnh báo vẫn có thể còn, đó là việc chưa làm xong.
- Dấu ❌: xem mục **Lỗi** trong bình luận, sửa rồi đẩy lại.

Sau khi merge, PDF trong `bao_cao/pdf/` và `docs/BANG_DIEM.md` tự cập nhật bằng một commit của `github-actions[bot]`. Vì vậy luôn chạy bước 1 trước khi làm tiếp.

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| Báo `CONFLICT` | Chạy `git rebase --abort` để quay về trước đó, rồi nhắn Minh |
| `cannot pull with rebase: You have unstaged changes` | Commit phần đang làm trước, rồi pull lại |
| Lỡ sửa file của người khác, chưa commit | `git restore <đường dẫn file>` (mất phần vừa sửa ở file đó) |
| `push` báo không có quyền | Chưa được mời, hoặc chưa nhận lời mời trong email của GitHub |

## Quy ước

- Lời ghi commit: ngắn, tiếng Việt, nói rõ phần nào. Ví dụ `Luận văn: điền 5.1 đến 5.6`.
- Không ghi AI là đồng tác giả. Công cụ AI tự thêm dòng `Co-Authored-By` thì xóa trước khi commit; PR có dòng này sẽ báo lỗi. Việc dùng AI đã được khai báo trong báo cáo.
- Tên file và thư mục: không dấu, không khoảng trắng.
- Không sửa file dùng chung: `docs/` (trừ sổ phát hiện), `tai_lieu/`, `bao_cao/chung/`, `bao_cao/template/`, file khung `BaoCao_*.tex`. Cần đổi thì báo Minh.
