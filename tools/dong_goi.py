#!/usr/bin/env python3
"""(Minh) Tạo thư mục nộp bài theo yêu cầu cuối kỳ.

    python tools/dong_goi.py

Kết quả nằm trong submission/. Lệnh python tools/build.py --xuat cũng chạy script này.
    submission/MSSV1-MSSV2-MSSV3-MSSV4/        6 file PDF và thư mục Ma_nguon_LaTeX
    submission/MSSV1-MSSV2-MSSV3-MSSV4.zip     file để nộp, chỉ tạo khi bài đã đủ
    submission/CHUA_NOP_DUOC.txt               danh sách việc còn thiếu, nếu có

PDF được biên dịch từ chính mã nguồn đem nộp, nên hai bên luôn khớp nhau.
Mỗi lần chạy sẽ tạo lại toàn bộ; đừng sửa tay trong submission/.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
RA = REPO / "submission"
THU_MUC = ["chung", "paper_01", "paper_02", "paper_03", "paper_04", "luan_van", "bang_phan_cong"]
DUOI = {".tex", ".sty", ".png", ".jpg", ".jpeg", ".pdf"}
DOC_TRUOC = """MÃ NGUỒN LATEX CỦA 5 BÁO CÁO VÀ BẢNG PHÂN CÔNG

chung/            Kiểu trình bày, danh sách tiêu chí, thông tin trang bìa, logo
paper_01/ đến paper_04/  Báo cáo đánh giá 4 bài báo (BaoCao_Paper01.tex đến BaoCao_Paper04.tex)
luan_van/         Báo cáo đánh giá luận văn (BaoCao_LuanVan.tex)
bang_phan_cong/   Bảng phân công công việc cuối kỳ (BangPhanCong.tex)

Biên dịch bằng XeLaTeX, giữ nguyên cấu trúc thư mục. Ví dụ:

    cd paper_01
    latexmk -xelatex BaoCao_Paper01.tex

Phông chữ: Times New Roman. Máy không có phông này sẽ tự dùng phông tương đương.
"""


def lam_sach(nd, duoi):
    """Bỏ ghi chú nội bộ của nhóm; giữ dòng % !TEX để trình soạn thảo nhận đúng file."""
    if duoi == ".sty":
        return re.sub(r"(?m)^%%.*Chỉ Minh sửa.*\n", "", nd)
    nd = re.sub(r"(?m)^[ \t]*%(?!\s*!TEX).*\n?", "", nd)
    return re.sub(r"\n{3,}", "\n\n", nd).strip() + "\n"


def chep_ma_nguon(dich):
    for ten in THU_MUC:
        for f in sorted((build.GOC / ten).rglob("*")):
            rel = f.relative_to(build.GOC)
            if not f.is_file() or "build" in rel.parts or f.suffix.lower() not in DUOI:
                continue
            (dich / rel).parent.mkdir(parents=True, exist_ok=True)
            if f.suffix in (".tex", ".sty"):
                nd = lam_sach(f.read_text(encoding="utf-8"), f.suffix)
                (dich / rel).write_text(nd, encoding="utf-8", newline="\n")
            else:
                shutil.copyfile(f, dich / rel)
    (dich / "DOC_TRUOC.txt").write_text(DOC_TRUOC, encoding="utf-8-sig", newline="\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not shutil.which("latexmk"):
        sys.exit("Chưa cài LaTeX (không thấy lệnh latexmk). Xem docs/HUONG_DAN_LATEX.md.")
    tv = json.loads((REPO / "tools/thanh_vien.json").read_text(encoding="utf-8"))
    ten = "-".join(sorted(tv[g]["mssv"] for g in "ABCD"))

    build.co_dinh_gio()
    kt = subprocess.run([sys.executable, str(REPO / "tools/kiem_tra.py"), "--nop-bai"], capture_output=True)
    thieu = kt.stdout.decode("utf-8", "replace").replace("\r\n", "\n") if kt.returncode else ""

    # Đường dẫn cố định: đổi thư mục tạm thì mã định danh trong PDF cũng đổi dù nội dung giữ nguyên
    tam = Path(tempfile.gettempdir()) / "ppnckh_dong_goi"
    shutil.rmtree(tam, ignore_errors=True)
    try:
        goi = tam / ten
        nguon = goi / "Ma_nguon_LaTeX"
        chep_ma_nguon(nguon)
        thu = tam / "bien_dich"
        shutil.copytree(nguon, thu)
        build.GOC = thu
        hong = False
        with ThreadPoolExecutor(max_workers=3) as nhom:
            for bc, ma, loi, _, pdf in nhom.map(build.bien_dich, build.NOP):
                print(f"[{'LỖI' if ma else 'OK'}] {bc}")
                if ma:
                    hong = True
                    print("      " + "\n      ".join(loi))
                else:
                    shutil.copyfile(pdf, goi / pdf.name)
        if hong:
            sys.exit("Có báo cáo không biên dịch được. Thư mục submission/ giữ nguyên như cũ.")

        RA.mkdir(exist_ok=True)
        co_san = [x.name for x in RA.iterdir() if x.name not in (ten, ten + ".zip", "CHUA_NOP_DUOC.txt")]
        shutil.rmtree(RA / ten, ignore_errors=True)
        (RA / f"{ten}.zip").unlink(missing_ok=True)
        (RA / "CHUA_NOP_DUOC.txt").unlink(missing_ok=True)
        shutil.copytree(goi, RA / ten, dirs_exist_ok=True)
    finally:
        shutil.rmtree(tam, ignore_errors=True)

    print(f"\nĐã tạo submission/{ten}/")
    if co_san:
        print("File khác trong submission/, không thuộc gói nộp: " + ", ".join(co_san))
    if thieu:
        (RA / "CHUA_NOP_DUOC.txt").write_text(
            "BÀI CHƯA ĐỦ ĐỂ NỘP. Các file PDF trong thư mục bên cạnh mới là bản nháp.\n"
            "Hoàn thành các việc dưới đây rồi chạy lại: python tools/dong_goi.py\n\n" + thieu,
            encoding="utf-8-sig", newline="\n")
        print("CHƯA NỘP ĐƯỢC: xem submission/CHUA_NOP_DUOC.txt. File .zip chỉ tạo khi bài đã đủ.")
        sys.exit(2)
    shutil.make_archive(str(RA / ten), "zip", RA, ten)
    print(f"SẴN SÀNG NỘP: submission/{ten}.zip")


if __name__ == "__main__":
    main()
