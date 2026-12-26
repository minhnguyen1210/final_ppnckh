# Hướng dẫn dùng repo

**Không ai push thẳng lên `main`.** Mỗi người tự tạo một nhánh mới, viết trên nhánh đó, xong một phần thì tự mở **pull request** (viết tắt PR, nghĩa là xin gộp phần của mình vào bản chung). GitHub kiểm tra, Minh đọc lại rồi mới merge.

| Người | Tên nhánh |
| --- | --- |
| Đức Anh | `ducanh` |
| Minh | `minh` |
| Linh | `linh` |
| Loan | `loan` |

Chọn **một** trong hai cách dưới đây và dùng xuyên suốt; làm lẫn cả hai dễ bị lệch bản.

## Trước khi bắt đầu

1. Tạo tài khoản [GitHub](https://github.com/signup), gửi tên tài khoản cho Minh.
2. Mở email mời của GitHub và bấm nhận lời.

## Cách 1: làm trên web, không cần cài gì

Lần đầu, tạo nhánh của mình:

1. Mở trang repo, bấm ô chọn nhánh đang ghi `main`.
2. Gõ tên nhánh của bạn (ví dụ `linh`), bấm **Create branch linh from main**.

Mỗi lần làm việc:

1. Kiểm tra ô chọn nhánh **đang là nhánh của bạn**, không phải `main`.
2. Mở file cần viết, bấm biểu tượng bút chì, sửa nội dung.
3. Bấm **Commit changes**, ghi ngắn việc đã làm, chọn **Commit directly to the ... branch** (nhánh của bạn).
4. Sửa xong các file thì mở tab **Pull requests**, bấm **New pull request**, chọn `base: main` và `compare:` nhánh của bạn, rồi **Create pull request**.

PR đang mở tự cập nhật mỗi khi bạn sửa thêm trên nhánh đó, không cần mở PR mới.

Sau khi PR được merge, cứ viết tiếp trên nhánh đó rồi mở PR mới. Đừng xóa nhánh.

## Cách 2: làm trên máy

Cài [Git](https://git-scm.com/downloads). Lần đầu:

```bash
git clone https://github.com/minhnguyen1210/final_ppnckh.git
cd final_ppnckh
git switch -c ducanh            # thay bằng tên nhánh của bạn
```

Mỗi lần làm việc:

```bash
git pull --rebase origin main   # 1. lấy bản mới nhất TRƯỚC khi sửa
# ... sửa file của mình ...
git status                      # 2. xem đã sửa những file nào, và đang ở nhánh nào
git add thanh_vien/A_DucAnh bao_cao/paper_03 bao_cao/luan_van/A_DucAnh   # 3. chỉ thêm file của mình
git commit -m "Bài 3: viết xong phần I"                                  # 4. ghi ngắn việc đã làm
git push -u origin ducanh --force-with-lease                             # 5. đẩy NHÁNH CỦA MÌNH lên
```

Bước 3, thay bằng thư mục của bạn:

| Người | Lệnh |
| --- | --- |
| Đức Anh | `git add thanh_vien/A_DucAnh bao_cao/paper_03 bao_cao/luan_van/A_DucAnh docs/SO_PHAT_HIEN.md` |
| Minh | `git add thanh_vien/B_Minh bao_cao/paper_02 bao_cao/luan_van/B_Minh docs/SO_PHAT_HIEN.md` |
| Linh | `git add thanh_vien/C_Linh bao_cao/paper_01 bao_cao/luan_van/C_Linh docs/SO_PHAT_HIEN.md` |
| Loan | `git add thanh_vien/D_Loan bao_cao/paper_04 bao_cao/luan_van/D_Loan docs/SO_PHAT_HIEN.md` |

Sau đó mở trang repo trên GitHub, bấm **Compare & pull request**, rồi **Create pull request**. PR đang mở tự cập nhật mỗi khi bạn đẩy thêm.

`--force-with-lease` cần thiết vì `rebase` viết lại các commit của bạn. Chỉ dùng trên nhánh của mình, **không bao giờ dùng trên `main`**.

## Đọc kết quả kiểm tra trên PR

Khoảng 2 phút sau khi mở PR, cuối trang PR hiện kết quả **Kiểm tra và build PDF**. Bấm vào đó, chọn **Summary** ở góc trái: trang này có bảng kết quả, danh sách lỗi và file **PDF** để tải về ở cuối trang.

- Dấu ✅: không có lỗi. Cảnh báo vẫn có thể còn, đó là việc chưa làm xong.
- Dấu ❌: xem mục **Lỗi** và **Biên dịch**, sửa rồi đẩy lại trên cùng nhánh.

## Dành cho Minh: cách merge

1. Mở PR: phải có dấu xanh. Đọc tab **Files changed** và PDF trong phần Summary.
2. Bấm **Review changes**, chọn **Approve**. Cần sửa thì chọn **Request changes** và ghi rõ.
3. Bấm mũi tên cạnh nút merge, chọn **Create a merge commit**. Không dùng *Squash* hay *Rebase*, vì nhánh của người viết sẽ lệch với `main` và lần sau dễ xung đột.

Minh cũng làm trên nhánh `minh` và mở PR như mọi người. GitHub không cho tự duyệt PR của mình, nên với PR của Minh thì tích ô cho phép bỏ qua duyệt rồi merge.

Khi muốn cập nhật PDF và bảng điểm chung, chạy trên nhánh `minh` rồi mở PR:

```bash
git pull --rebase origin main
python tools/build.py --xuat
git add bao_cao/pdf docs/BANG_DIEM.md
git commit -m "Cập nhật PDF và bảng điểm"
```

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| Báo `CONFLICT` | Chạy `git rebase --abort` để quay về trước đó, rồi nhắn Minh |
| `cannot pull with rebase: You have unstaged changes` | Commit phần đang làm trước, rồi pull lại |
| `push` bị từ chối, báo `stale info` | Nhánh của bạn trên GitHub có thay đổi mà máy chưa có, thường do sửa cả trên web. Nhắn Minh trước khi làm gì tiếp |
| Lỡ commit khi đang ở `main`, chưa push | `git switch -c <nhánh của bạn>` nếu chưa có nhánh, rồi push nhánh đó. Đã có nhánh thì nhắn Minh |
| Lỡ sửa file của người khác, chưa commit | `git restore <đường dẫn file>` (mất phần vừa sửa ở file đó) |
| `push` báo không có quyền | Chưa được mời, hoặc chưa nhận lời mời trong email của GitHub |

## Quy ước

- Lời ghi commit: ngắn, tiếng Việt, nói rõ phần nào. Ví dụ `Luận văn: điền 5.1 đến 5.6`.
- **Không ghi AI là đồng tác giả** trong commit và mô tả PR. Cách sửa khi lỡ ghi: [CONTRIBUTING.md](../CONTRIBUTING.md).
- Tên file và thư mục: không dấu, không khoảng trắng.
- Không sửa file dùng chung: `docs/` (trừ sổ phát hiện), `tai_lieu/`, `bao_cao/chung/`, `bao_cao/template/`, file khung `BaoCao_*.tex`. Cần đổi thì báo Minh.
