# Hướng dẫn dùng repo

Nhóm làm trực tiếp trên nhánh `main`. Mỗi người chỉ sửa file của mình nên hầu như không xung đột.

## Cách 1: sửa ngay trên web, không cần cài gì

Hợp với các file `.md` và sửa nhỏ.

1. Mở file trên GitHub, bấm biểu tượng bút chì.
2. Sửa nội dung; bấm **Preview** để xem trước.
3. Bấm **Commit changes**, ghi ngắn việc đã làm, chọn **Commit directly to the main branch**.

Để đánh dấu việc đã xong trong `TIEN_DO.md`, đổi `- [ ]` thành `- [x]`.

## Cách 2: làm trên máy

Lần đầu:

```bash
git clone https://github.com/minhnguyen1210/final_ppnckh.git
cd final_ppnckh
```

Mỗi lần làm việc:

```bash
git pull --rebase                      # 1. lấy bản mới nhất TRƯỚC khi sửa
# ... sửa file của mình ...
git status                             # 2. xem đã sửa những file nào
git add thanh_vien/A_DucAnh bao_cao/paper_03   # 3. chỉ thêm file của mình (ví dụ gói A)
git commit -m "Bài 3: viết xong phần I"        # 4. ghi ngắn việc đã làm
git pull --rebase                      # 5. lấy bản mới lần nữa
git push                               # 6. đẩy lên
```

Đẩy lên thường xuyên, ít nhất sau mỗi phần làm xong, để không mất bài và cả nhóm thấy tiến độ.

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| `push` bị từ chối, báo `fetch first` | Chạy `git pull --rebase` rồi `git push` lại |
| Báo `CONFLICT` | Chạy `git rebase --abort` để quay về trước đó, rồi nhắn Minh. Đừng dùng `git push --force` |
| Lỡ sửa file của người khác, chưa commit | `git restore <đường dẫn file>` (mất phần vừa sửa ở file đó) |
| `push` báo không có quyền | Chưa được mời, hoặc chưa bấm nhận lời mời trong email của GitHub |

## Quy ước

- Lời ghi commit: ngắn, tiếng Việt, nói rõ phần nào. Ví dụ `Luận văn: điền 5.1–5.6`.
- Không ghi AI là đồng tác giả. Nếu công cụ AI tự thêm dòng `Co-Authored-By` thì xóa trước khi commit. Việc dùng AI đã được khai báo trong báo cáo.
- Tên file và thư mục: không dấu, không khoảng trắng.
- Không sửa `tai_lieu/`, `bao_cao/template/` và `docs/PHAN_CONG.md`. Cần đổi thì báo Minh.

## Viết LaTeX

Báo cáo biên dịch bằng XeLaTeX. Cách biên dịch trên máy và trên Overleaf sẽ nằm trong [bao_cao/README.md](../bao_cao/README.md) khi template xong.
