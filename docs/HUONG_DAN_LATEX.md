# Viết báo cáo bằng LaTeX

Bạn không cần biết nhiều LaTeX. Chỉ cần điền điểm và nhận xét vào các ô có sẵn; tên tiêu chí, mức đánh giá, điểm trung bình và bảng tổng hợp đều tự sinh.

## Điền một tiêu chí

```latex
\begin{tieuchi}{6.4}{3}
\dat Các con số 27,8\% và 57,5 lần tính lại đều khớp (tr. 57, 59).

\chuadat Mức giảm EER ghi 39,8\%, tính lại là 40,8\% (tr. 57, 62).

\goiy Sửa con số ở cả hai trang và ghi cách tính.
\end{tieuchi}
```

| Phần | Ý nghĩa |
| --- | --- |
| `{6.4}` | Mã tiêu chí, có sẵn, đừng đổi |
| `{3}` | Điểm: `1`, `2`, `3`, `4`, `5`, hoặc `KDG` nếu không đủ căn cứ |
| `\dat` | In ra "Đạt được:" |
| `\chuadat` | In ra "Chưa đạt:" |
| `\goiy` | In ra "Gợi ý sửa:". Luận văn bắt buộc có khi điểm từ 3 trở xuống |
| `\y` | Gạch đầu dòng, đặt ở đầu đoạn |

Nhãn nào không dùng thì để trống, sẽ không in ra. Chỗ chưa điền hiện **chữ đỏ** trong PDF.

Các ô khác:

- `\begin{nhanxet}{...}`: nhận xét chung của phần, nhóm hoặc bước, 1–2 câu.
- `\begin{viecsua}{...}`: việc cần sửa chính của bước, chỉ có ở luận văn.
- `\candien{...}`: chỗ còn phải điền. Thay cả lệnh này bằng nội dung thật.

Xem ví dụ đầy đủ ở [Template_BaiBao.tex](../bao_cao/template/Template_BaiBao.tex) và [Template_LuanVan.tex](../bao_cao/template/Template_LuanVan.tex).

## Lỗi hay gặp

| Muốn viết | Phải gõ |
| --- | --- |
| 27,8% | `27,8\%`. Quên dấu `\` thì phần sau của dòng **biến mất** |
| R&D, PPG_DaLiA | `R\&D`, `PPG\_DaLiA` |
| Đoạn mới | Để một dòng trống. Đoạn dài quá một trang sẽ **bị cắt mất chữ**, CI báo lỗi; hãy tách ra |
| Chữ đậm, nghiêng | `\textbf{đậm}`, `\emph{nghiêng}`. Không dùng `**đậm**` |
| Đường link có dấu % | `\url{https://a.com/b\%20c}` |
| Dấu ngoặc kép | Gõ `"..."` bình thường, tự thành “...” |
| Khoảng số trang | `tr. 57--59` |
| Công thức | Đặt giữa hai dấu `$`, ví dụ `$(0{,}103-0{,}061)/0{,}103$` |
| Trích tài liệu | Khai bằng `\nguon{khóa}{...}`, dẫn bằng `\cite{khóa}` |

## Xem PDF

**Không cài gì:** mở pull request, đợi khoảng 2 phút rồi tải PDF trong phần Summary của lần kiểm tra ([cách xem](HUONG_DAN_GIT.md#đọc-kết-quả-kiểm-tra-trên-pr)).

**Trên máy** (nhanh hơn, nên dùng nếu viết nhiều):

1. Cài [MiKTeX](https://miktex.org/download) hoặc TeX Live. Với MiKTeX, chọn cho phép tự tải gói còn thiếu và cài thêm [Strawberry Perl](https://strawberryperl.com).
2. Mở **thư mục gốc của repo** bằng VS Code và cài tiện ích LaTeX Workshop khi được gợi ý. Cấu hình đã có sẵn.
3. Mở file của mình, lưu lại là tự build. Bấm biểu tượng xem PDF ở góc phải trên.

Hoặc dùng dòng lệnh ở thư mục gốc (cần [Python](https://www.python.org/downloads/) 3.9 trở lên):

```bash
python tools/build.py paper_03      # một báo cáo
python tools/build.py               # tất cả
```

**Overleaf:** tải thư mục `bao_cao` lên, chọn Compiler là XeLaTeX và Main document là file `BaoCao_...` của mình. Viết xong phải chép nội dung về repo.

## Tự kiểm tra trước khi đẩy lên

```bash
python tools/kiem_tra.py paper_03
python tools/kiem_tra.py luan_van
```

- **Lỗi:** phải sửa, nếu không PR sẽ báo đỏ.
- **Cảnh báo:** việc còn phải làm, không chặn khi đang viết.
- **Gợi ý xem lại:** chỗ có thể chưa hợp lý, bạn tự quyết định.

Script chỉ xem hình thức và độ đầy đủ. Nhận xét đúng hay sai vẫn phải nhờ người đọc chéo.
