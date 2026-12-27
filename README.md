# Bài tập cuối kỳ PPNCKH: đánh giá 4 bài báo và 1 luận văn

Repo làm việc chung của nhóm, môn Phương pháp nghiên cứu khoa học. Mọi thứ cần để làm bài đều nằm ở đây: tài liệu gốc, tiêu chí, phân công và nơi viết báo cáo.

**Hạn nộp: 28 tháng 12, 2026.** Tình trạng hiện tại: [docs/TIEN_DO.md](docs/TIEN_DO.md).

## Bắt đầu từ đây

Mở trang của bạn trong bảng dưới. Trang đó ghi đủ việc cần làm, tài liệu cần đọc và file cần điền.

| Gói | Thành viên | MSSV | Bài báo | Phần luận văn | Trang của bạn |
| --- | --- | --- | --- | --- | --- |
| A | Lê Đức Anh | 24127013 | Bài 3, OrdCon | 7.4–7.10 | [Mở trang của Đức Anh](thanh_vien/A_DucAnh/README.md) |
| B | Nguyễn Hữu Gia Minh (nhóm trưởng) | 24127078 | Bài 2, Archana và Jeevaraj | 1.1–1.6, 2.1–2.5 | [Mở trang của Minh](thanh_vien/B_Minh/README.md) |
| C | Nguyễn Khánh Linh | 24127197 | Bài 1, Shen và cộng sự | 4.2, 4.3, 6.1–6.5, 7.1–7.3 | [Mở trang của Linh](thanh_vien/C_Linh/README.md) |
| D | Bùi Thị Bích Loan | 24127072 | Bài 4, FedAU | 3.1–3.3, 4.1, 4.4, 5.1–5.6; tóm tắt và kết luận | [Mở trang của Loan](thanh_vien/D_Loan/README.md) |

Cách viết: [docs/HUONG_DAN_LATEX.md](docs/HUONG_DAN_LATEX.md). Cách lấy bài và đẩy lên: [docs/HUONG_DAN_GIT.md](docs/HUONG_DAN_GIT.md), có cả cách sửa ngay trên web. Bản PDF chung: [bao_cao/pdf](bao_cao/pdf/).

## Bảy điều phải nhớ

1. **Tự tạo nhánh và tự mở pull request, không push thẳng lên `main`.** Minh đọc lại rồi mới merge. Xem [CONTRIBUTING.md](CONTRIBUTING.md).
2. **Không ghi AI là đồng tác giả** trong commit và pull request (`Co-Authored-By: Claude`, `Generated with ...`). Công cụ AI hay tự thêm, nhớ xóa trước khi đẩy lên.
3. **Chỉ sửa file của mình.** Danh sách file: [bao_cao/README.md](bao_cao/README.md). Muốn góp ý phần người khác thì ghi vào `GHI_CHU.md` của bạn, mục đọc chéo.
4. **Tiêu chí nào cũng có điểm** nguyên từ 1 đến 5, hoặc KĐG kèm lý do. Điểm từ 3 trở xuống phải chỉ ra thiếu sót cụ thể và vị trí.
5. **Nhận xét nào cũng có dẫn chứng:** trang, mục, bảng hoặc công thức. Số trang là số thứ tự trang của file PDF.
6. **Gợi ý trong repo có dùng AI hỗ trợ,** nên phải tự kiểm lại trong bản gốc trước khi đưa vào báo cáo. Điểm do bạn quyết định và bạn phải giải thích được khi vấn đáp.
7. **Ghi lại mỗi lần dùng AI** vào `GHI_CHU.md`, vì báo cáo nào cũng phải khai báo.

Quy tắc viết và các lỗi dễ mắc: [docs/LUU_Y.md](docs/LUU_Y.md). Tìm trang trong luận văn, slide và thông tin công bố của 4 bài: [docs/TRA_CUU.md](docs/TRA_CUU.md).

## Trong repo có gì

```text
final_ppnckh/
├── README.md               Trang này
├── CONTRIBUTING.md         Quy tắc commit và pull request, đọc trước khi commit
├── docs/
│   ├── PHAN_CONG.md        Nguồn chuẩn: phân công, tiêu chí, thang điểm, gợi ý
│   ├── TIEN_DO.md          Tình trạng cả nhóm
│   ├── LUU_Y.md            Quy tắc viết, lỗi dễ mắc, quyết định đã chốt
│   ├── TRA_CUU.md          Số trang luận văn, slide; thông tin 4 bài báo
│   ├── BANG_DIEM.md        Điểm của 5 báo cáo
│   ├── SO_PHAT_HIEN.md     Lỗi tìm thấy trong luận văn (dùng chung)
│   ├── HUONG_DAN_LATEX.md  Cách điền điểm, nhận xét, xem PDF
│   └── HUONG_DAN_GIT.md    Cách lấy bài, sửa, mở pull request
├── thanh_vien/             Mỗi người một thư mục
│   └── A_DucAnh/, B_Minh/, C_Linh/, D_Loan/
│       ├── README.md       Việc của bạn và gợi ý
│       ├── TIEN_DO.md      Bạn tự đánh dấu việc đã xong
│       └── GHI_CHU.md      Tóm tắt, câu hỏi, đọc chéo, khai báo AI
├── bao_cao/                Nơi viết báo cáo LaTeX
│   ├── chung/              Kiểu trình bày, tiêu chí, thang điểm
│   ├── template/           Hai template mẫu có ví dụ
│   ├── paper_01/ … paper_04/   Viết trong noi_dung/
│   ├── luan_van/           Mỗi người một thư mục riêng
│   ├── bang_phan_cong/     Bảng phân công nộp giảng viên
│   └── pdf/                Bản PDF chung
├── tai_lieu/               Tài liệu gốc, chỉ đọc
│   ├── bai_bao/            4 bài báo
│   ├── luan_van/           Luận văn được đánh giá
│   ├── huong_dan/          Đề bài, slide, 2 file mẫu
│   └── goc/                File zip gốc giảng viên gửi
├── submission/             Gói nộp bài, tự sinh, không sửa tay
├── tools/                  Script build, kiểm tra và đóng gói nộp bài
├── .github/                Tự động kiểm tra, build PDF và tạo gói nộp
└── AGENTS.md, CLAUDE.md    Quy tắc cho trợ lý AI làm việc trong repo
```

## Nộp bài gì

- 4 báo cáo đánh giá bài báo, 1 báo cáo đánh giá luận văn, 1 bảng phân công có tỷ lệ hoàn thành.
- Mỗi báo cáo có bản `.pdf`, kèm mã nguồn LaTeX.
- Tất cả đặt trong thư mục tên là 4 MSSV nối bằng dấu gạch ngang, rồi nén thành một file `.zip`. Minh tạo bằng `python tools/dong_goi.py`, hoặc tải bản `submission` mới nhất ở tab Actions; kết quả nằm trong [submission](submission/). File `.zip` chỉ được tạo khi cả 5 báo cáo và bảng phân công đã đủ nội dung.
