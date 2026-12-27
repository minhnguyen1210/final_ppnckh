#!/usr/bin/env python3
"""Biên dịch các báo cáo LaTeX.

Cách dùng (chạy ở thư mục gốc của repo):
    python tools/build.py                 biên dịch tất cả
    python tools/build.py paper_01        chỉ một báo cáo
    python tools/build.py luan_van paper_02
    python tools/build.py --xuat          (Minh) biên dịch tất cả, cập nhật bao_cao/pdf,
                                          docs/BANG_DIEM.md và gói nộp bài submission/

PDF nằm trong thư mục build/ của từng báo cáo và không đẩy lên GitHub.
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GOC = REPO / "bao_cao"
BAO_CAO = {
    "paper_01": "paper_01/BaoCao_Paper01.tex",
    "paper_02": "paper_02/BaoCao_Paper02.tex",
    "paper_03": "paper_03/BaoCao_Paper03.tex",
    "paper_04": "paper_04/BaoCao_Paper04.tex",
    "luan_van": "luan_van/BaoCao_LuanVan.tex",
    "bang_phan_cong": "bang_phan_cong/BangPhanCong.tex",
    "mau_bai_bao": "template/Template_BaiBao.tex",
    "mau_luan_van": "template/Template_LuanVan.tex",
}
NOP = [k for k in BAO_CAO if not k.startswith("mau_")]


def bien_dich(ten):
    tex = GOC / BAO_CAO[ten]
    lenh = ["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", "-outdir=build", tex.name]
    kq = subprocess.run(lenh, cwd=tex.parent, capture_output=True)
    log = tex.parent / "build" / (tex.stem + ".log")
    nd = log.read_text(encoding="utf-8", errors="replace") if log.exists() else kq.stdout.decode("utf-8", "replace")
    dong = nd.splitlines()
    loi = []
    for i, d in enumerate(dong):
        if d.startswith("! ") or (".tex:" in d and d.split(".tex:")[1][:1].isdigit()):
            loi += dong[i:i + 4]
        if len(loi) > 12:
            break
    tran = [d for d in dong if d.startswith("Overfull \\vbox") and float(d.split("(")[1].split("pt")[0]) > 20]
    if tran and not kq.returncode:
        loi = ["Có nội dung tràn khỏi trang nên bị mất chữ. Tách đoạn quá dài bằng dòng trống."]
        return ten, 1, loi, [], tex.parent / "build" / (tex.stem + ".pdf")
    canh_bao = [d for d in dong if "undefined" in d and "Warning" in d or "Missing character" in d]
    return ten, kq.returncode, loi, canh_bao, tex.parent / "build" / (tex.stem + ".pdf")


def co_dinh_gio():
    """Cố định thời gian trong PDF để file chỉ đổi khi nội dung đổi."""
    gio = subprocess.run(["git", "log", "-1", "--format=%ct", "--", "bao_cao", ":!bao_cao/pdf"],
                         cwd=REPO, capture_output=True, text=True).stdout.strip()
    os.environ.update(SOURCE_DATE_EPOCH=gio or "0", FORCE_SOURCE_DATE="1")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    xuat = "--xuat" in sys.argv
    chon = [a.strip("/\\") for a in sys.argv[1:] if not a.startswith("--")] or list(BAO_CAO)
    sai = [c for c in chon if c not in BAO_CAO]
    if sai:
        sys.exit(f"Không có báo cáo: {', '.join(sai)}. Chọn trong: {', '.join(BAO_CAO)}")
    if not shutil.which("latexmk"):
        sys.exit("Chưa cài LaTeX (không thấy lệnh latexmk). Xem docs/HUONG_DAN_LATEX.md.")
    if xuat:
        co_dinh_gio()
    hong = 0
    with ThreadPoolExecutor(max_workers=3) as nhom:
        for ten, ma, loi, cb, pdf in nhom.map(bien_dich, chon):
            if ma:
                hong += 1
                print(f"[LỖI] {ten}")
                print("      " + "\n      ".join(loi or ["Không đọc được lỗi, xem file .log trong build/"]))
                continue
            print(f"[OK]  {ten}: {pdf.relative_to(GOC.parent).as_posix()}")
            for d in sorted(set(cb))[:5]:
                print(f"      Cảnh báo: {d.strip()}")
            if xuat and ten in NOP:
                (GOC / "pdf").mkdir(exist_ok=True)
                shutil.copyfile(pdf, GOC / "pdf" / pdf.name)
    if xuat and not hong:
        subprocess.run([sys.executable, str(GOC.parent / "tools/kiem_tra.py"), "--bang-diem"], stdout=subprocess.DEVNULL)
        print("Đã cập nhật bao_cao/pdf/ và docs/BANG_DIEM.md", flush=True)
        # Tạo lại gói nộp để submission/ luôn cùng phiên bản; mã 2 nghĩa là nội dung còn thiếu
        if subprocess.run([sys.executable, str(GOC.parent / "tools/dong_goi.py")]).returncode == 1:
            hong = 1
    sys.exit(1 if hong else 0)


if __name__ == "__main__":
    main()
