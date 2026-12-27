# Tiến độ dự án

Minh cập nhật trang này dựa trên trang tiến độ của từng người. Cập nhật lần cuối: **27 tháng 12, 2026**.

**Hạn chung: 28 tháng 12, 2026.** Không có mốc trung gian. Thứ tự công việc: [PHAN_CONG.md, Mục 11](PHAN_CONG.md#11-trình-tự-làm-việc).

## Việc còn lại để nộp bài

Ghi lúc tối 27/12. Làm tiếp ngày 28/12, xong việc nào thì đánh dấu `[x]`.

### Loan: kết luận chung của luận văn 🟡

Viết trong [ket_luan.tex](../bao_cao/luan_van/D_Loan/ket_luan.tex), hiện còn 11 chỗ chữ đỏ. Bài 4, 11 tiêu chí và tóm tắt luận văn đã xong.

Viết nháp được ngay từ Bước 1–5:

- [ ] 3 ưu điểm, kèm dẫn chứng
- [ ] 3 hạn chế, kèm dẫn chứng
- [ ] 2 đề xuất, gắn với hạn chế đã nêu
- [ ] Tính lặp của quy trình nghiên cứu
- [ ] Giá trị tham khảo

Phải chờ Linh và Đức Anh xong Bước 4, 6 và 7:

- [ ] Nhận định chung, viết theo điểm cuối cùng của cả 7 bước
- [ ] Bổ sung ý quan trọng từ Bước 6 và 7
- [ ] Cả nhóm họp chốt, rồi Loan mở PR

Gợi ý, lấy từ các bước đã chấm; Loan chọn lại và cả nhóm quyết định:

- **Ưu điểm:** so sánh 13 mô hình trên cùng quy trình và hai bộ dữ liệu công khai (1.1, 1.4); Diffusion xác thực tốt nhất, AUC 0,967 và 0,985 (tr. 51); tác giả tự nêu hạn chế ở mục 5.2 (tr. 63–64).
- **Hạn chế:** không có câu hỏi và giả thiết nghiên cứu (1.6, 3.1); chưa đối chiếu với Ghorbani và cộng sự (2024), bài đã dùng lỗi tái tạo PCA trên PPG-DaLiA (2.4); thiếu cấu hình huấn luyện và chưa đánh giá khác phiên đo (5.2, 5.3).
- **Đề xuất:** bổ sung câu hỏi và giả thiết kèm độ đo; công bố cấu hình và đánh giá trên phiên đo độc lập.

### Linh ⬜

- [ ] Bài 1: 39 tiêu chí, thông tin bài, kết luận, tài liệu tham khảo và khai báo AI
- [ ] Luận văn: 4.2, 4.3, 6.1–6.5, 7.1–7.3 và nhận xét chung Bước 4, 6. Giả thiết H1–H3 để viết 7.1 đã có trong [buoc3.tex](../bao_cao/luan_van/D_Loan/buoc3.tex)

### Đức Anh ⬜

- [ ] Bài 3: 39 tiêu chí, thông tin bài, kết luận, tài liệu tham khảo và khai báo AI
- [ ] Luận văn: 7.4–7.10 và nhận xét chung Bước 7

### Minh

- [ ] Hỏi giảng viên: công trình là luận văn thạc sĩ hay khóa luận tốt nghiệp; có ghi tên tác giả vào tài liệu tham khảo không
- [ ] Kiểm tra và merge PR của Linh, Đức Anh, rồi PR kết luận của Loan
- [ ] Chủ trì buổi họp chốt kết luận luận văn
- [ ] Xem lại tỷ lệ hoàn thành trong bảng phân công
- [ ] Chạy `python tools/build.py --xuat`, mở xem từng PDF rồi nộp

Trước khi làm tiếp, lấy `main` mới nhất và tạo nhánh mới ([HUONG_DAN_GIT.md](HUONG_DAN_GIT.md)).

## Tình trạng từng người

Ký hiệu: ⬜ chưa có trong repo · 🟡 đang làm · ✅ xong

| Gói | Thành viên | Báo cáo bài báo | Phần luận văn | Đọc chéo | Câu hỏi vấn đáp | Chi tiết |
| --- | --- | --- | --- | --- | --- | --- |
| A | Đức Anh | ⬜ Bài 3 | ⬜ 7 tiêu chí | ⬜ Bài 2 | ⬜ | [Xem](../thanh_vien/A_DucAnh/TIEN_DO.md) |
| B | Minh | ✅ Bài 2 | ✅ 11 tiêu chí | ⬜ Bài 1 | ⬜ | [Xem](../thanh_vien/B_Minh/TIEN_DO.md) |
| C | Linh | ⬜ Bài 1 | ⬜ 10 tiêu chí | ⬜ Bài 4 | ⬜ | [Xem](../thanh_vien/C_Linh/TIEN_DO.md) |
| D | Loan | ✅ Bài 4 | 🟡 11 tiêu chí và tóm tắt đã xong; **chưa xong kết luận chung** | ⬜ Bài 3 | ⬜ | [Xem](../thanh_vien/D_Loan/TIEN_DO.md) |

## Việc chung (Minh)

| Việc | Tình trạng | Ghi chú |
| --- | --- | --- |
| Dựng repo và tài liệu hướng dẫn | ✅ | 26/12, rà soát lại 27/12 |
| Template 1, bài báo | ✅ | [Template_BaiBao.tex](../bao_cao/template/Template_BaiBao.tex) và 4 bộ file cho từng người |
| Template 2, luận văn | ✅ | [Template_LuanVan.tex](../bao_cao/template/Template_LuanVan.tex), chia file theo từng người |
| CI: kiểm tra PR, build PDF, tạo gói nộp | ✅ | [bao-cao.yml](../.github/workflows/bao-cao.yml) |
| Trang bìa: trường, giảng viên, nhóm, lớp | ✅ | [thong_tin_chung.tex](../bao_cao/chung/thong_tin_chung.tex) |
| Mời cả nhóm vào repo | ✅ | Cả nhóm đã vào repo |
| Khai báo dùng AI | 🟡 | Câu mở đầu có sẵn trong template; mỗi người khai công cụ của mình, Minh rà lại |
| Chủ trì buổi họp chốt luận văn | ⬜ | |
| Soát điểm trung bình | ⬜ | [BANG_DIEM.md](BANG_DIEM.md) |
| Soát báo cáo luận văn đã ghép | ⬜ | File khung tự ghép phần của 4 người |
| Tổng hợp câu hỏi vấn đáp | ⬜ | |
| Bảng phân công cuối kỳ | 🟡 | [BangPhanCong.tex](../bao_cao/bang_phan_cong/BangPhanCong.tex); đã ghi 100% cho cả nhóm, xem lại cho đúng thực tế trước khi nộp |
| Soát hình thức, đóng gói, nộp | 🟡 | Gói hiện tại ở [submission](../submission/), mới là bản nháp; còn chờ nội dung. Xem [checklist trước khi nộp](PHAN_CONG.md#13-checklist-trước-khi-nộp) |
