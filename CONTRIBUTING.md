# Quy tắc đóng góp

Đọc trang này trước khi commit lần đầu.

## 1. Mọi thay đổi đều qua pull request

- **Không push thẳng lên `main`.** Kể cả nhóm trưởng, kể cả sửa một chữ.
- Mỗi lần làm một phần: tự tạo **nhánh mới** từ `main` (ví dụ `linh-bai1-phan1`), đẩy lên, rồi tự mở pull request vào `main`.
- GitHub tự kiểm tra PR. **Phải có dấu xanh.**
- Minh đọc lại rồi mới merge, sau đó xóa nhánh. Không ai tự merge PR của mình.

Từng bước: [docs/HUONG_DAN_GIT.md](docs/HUONG_DAN_GIT.md).

## 2. Không ghi AI là đồng tác giả

Lời commit và mô tả pull request **không được có** những dòng như:

```text
Co-Authored-By: Claude <noreply@anthropic.com>
Generated with Claude Code
```

Quy tắc này áp dụng cho mọi công cụ: Claude, ChatGPT, Copilot, Gemini, Cursor, Codex...

- Nhiều công cụ **tự thêm** dòng này. Đọc lại lời commit trước khi đẩy lên.
- PR có dòng này sẽ báo đỏ.
- Lỡ ghi ở commit mới nhất: chạy `git commit --amend`, xóa dòng đó, lưu lại, rồi `git push --force-with-lease` lên nhánh của mình.
- Lỡ ghi ở commit cũ hơn: nhắn Minh.

Việc dùng AI **vẫn phải khai báo**, nhưng khai trong báo cáo (`\khaibaoai`) và trong `GHI_CHU.md`, không phải trong commit.

## 3. Chỉ sửa file của mình

Danh sách ai sửa file nào: [bao_cao/README.md](bao_cao/README.md). PR đụng vào file dùng chung hoặc file của người khác sẽ báo đỏ.

## 4. Repo công khai

Không đưa lên email, số điện thoại, mật khẩu hay tin nhắn riêng.
