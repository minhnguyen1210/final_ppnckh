# Viết báo cáo bằng LaTeX

Bạn không cần biết nhiều LaTeX. Chỉ cần điền điểm và nhận xét vào các ô có sẵn; tên tiêu chí, mức đánh giá, điểm trung bình và bảng tổng hợp đều tự sinh.

## Bài báo: điền một tiêu chí

Báo cáo có bìa dọc, phần còn lại nằm ngang; bảng 4 cột: STT, tiêu chí, lý giải, đánh giá.

```latex
\begin{tieuchi}{I.5.3}{3}[Nhất quán một phần]
\dat kết luận về chéo tập dữ liệu khớp với bảng số liệu \cite[Table 3]{baibao}.

\chuadat tóm tắt khẳng định \trich{state-of-the-art} nhưng tác giả chỉ xếp thứ 3 \cite[tr. 9]{baibao}.

\goiy báo cáo thêm độ lệch chuẩn qua nhiều lần chạy.
\end{tieuchi}
```

| Phần | Ý nghĩa |
| --- | --- |
| `{I.5.3}` | Mã tiêu chí, có sẵn, đừng đổi. Trong PDF in là 1.5.3 |
| `{3}` | Điểm: `1`, `2`, `3`, `4`, `5`, hoặc `KDG` nếu không đủ căn cứ. Mức tự in dưới điểm |
| `[Nhất quán một phần]` | Nhận xét ngắn, dưới 10 từ, in nghiêng dưới mức |
| `\dat`, `\chuadat`, `\goiy` | In ra "Ưu điểm:", "Hạn chế:", "Đề xuất:". Chữ ngay sau nhãn viết thường |
| `\nhan{Dữ liệu}` | Nhãn tự đặt, in đậm: "Dữ liệu:" |
| `\y` | Ý nhỏ bên trong, đặt ở đầu đoạn |
| `\trich{...}` | Trích nguyên văn, tự có ngoặc kép và in nghiêng |
| `\cite[tr. 9]{baibao}` | Dẫn vị trí, in ra [1, tr. 9] |
| `\anhgoc{ten-anh.png}{chú thích}` | Chỉ dùng cho Bài 2. Các bài khác và luận văn: xem [Chèn ảnh minh chứng](#chèn-ảnh-minh-chứng) |

Mỗi đoạn tự thành một gạch đầu dòng; cách nhau bằng một dòng trống. Dòng tiêu đề nhóm (1.5, 1.6, 2.2, 2.6, 2.8) không phải viết gì, điểm tự tính.

**Văn phong:** câu trọn vẹn, khách quan, có dẫn chứng. Viết "bài báo chưa công bố mã nguồn" thay vì "không thấy code đâu"; viết "tính lại từ Table 4 được 1,09" thay vì "số này sai".

**Kết luận** (`5_ket_luan.tex`): điền sáu dòng Nhận định chung, Ưu điểm, Hạn chế, Đề xuất, Giá trị tham khảo, Khuyến nghị; dòng Kết quả đánh giá tự lấy điểm. Mỗi ý bắt đầu bằng `\muc`. Chỉ nêu lại điều đã đánh giá trong bảng, không đưa nhận định mới. **Đề mục và câu chữ cố định** của cả 4 báo cáo nằm trong `bao_cao/chung/`, chỉ Minh sửa.

## Luận văn: điền phần của mình

Đầu mỗi file có khung ghi **người viết**, **việc phải viết trong file đó** và **ranh giới với người khác**. Tiêu chí điền giống bài báo, mã là số bước và số thứ tự, dẫn chứng dùng khóa `luanvan`:

```latex
\begin{tieuchi}{6.4}{3}[Một số liệu chưa khớp]
\dat các con số 27,8\% và 57,5 lần tính lại đều khớp \cite[tr. 57, 59]{luanvan}.

\chuadat mức giảm EER ghi 39,8\%, tính lại là 40,8\% \cite[tr. 57, 62]{luanvan}.

\goiy sửa con số ở cả hai trang và ghi cách tính.
\end{tieuchi}
```

Điểm từ 3 trở xuống bắt buộc có `\goiy`. Khi nhắc mục của luận văn, viết rõ "mục 5.2" để không nhầm với tiêu chí 5.2.

Các ô chỉ có ở luận văn:

| Ô | Viết gì | In ở đâu |
| --- | --- | --- |
| `\begin{nhanxet}{6}` | Nhận xét chung của bước, 1–2 câu | Dưới tên bước trong bảng đánh giá |
| `\begin{viecsua}{6}` | Nội dung cần chỉnh sửa của bước, 1–2 câu | Bảng tổng hợp điểm |

## Chèn ảnh minh chứng

Để ảnh trong thư mục mình được sửa. Để ở chỗ khác, ví dụ `bao_cao/paper_03/hinh/`, thì PR bị báo lỗi. Tên file không dấu, không có `_`.

| Báo cáo | Để ảnh ở | Đường dẫn trong `\includegraphics` |
| --- | --- | --- |
| Bài 1, 3, 4 | `bao_cao/paper_0X/noi_dung/hinh/` | `noi_dung/hinh/ten-anh.png` |
| Luận văn | `bao_cao/luan_van/<thư mục của mình>/hinh/` | `A_DucAnh/hinh/ten-anh.png` (ví dụ của Đức Anh) |

Đặt ngay dưới đoạn nhận xét mà ảnh chứng minh, chừa một dòng trống ở trên và ở dưới:

```latex
\[
\parbox{.96\hsize}{%
  \centering
  \includegraphics[width=.95\linewidth,height=130pt,keepaspectratio]{noi_dung/hinh/ten-anh.png}\\[3pt]
  {\small\itshape Trích Table IV của bài báo \cite[tr. 10]{baibao}}
}
\]
```

Chú thích ghi rõ trang gốc; luận văn dùng khóa `luanvan`. Ghép hai đoạn ở hai trang khác nhau thì thêm đường kẻ giữa hai ảnh để không đọc nhầm thành một đoạn: `\\[2pt]\rule{.96\linewidth}{.4pt}\\[4pt]`.

## Chỗ chưa điền

Chỗ chưa điền hiện **chữ đỏ** trong PDF; ở luận văn còn ghi luôn ai viết và viết ở file nào. Gặp `\candien{...}` thì thay cả lệnh bằng nội dung thật. Nhãn nào không dùng thì để trống, sẽ không in ra.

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
