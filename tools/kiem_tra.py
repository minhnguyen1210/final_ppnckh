#!/usr/bin/env python3
"""Kiểm tra nội dung các báo cáo trước khi biên dịch.

Cách dùng (chạy ở thư mục gốc của repo):
    python tools/kiem_tra.py                    kiểm tra tất cả
    python tools/kiem_tra.py paper_01           chỉ một báo cáo
    python tools/kiem_tra.py --nop-bai          chế độ nghiêm: cảnh báo cũng tính là lỗi
    python tools/kiem_tra.py --bang-diem        ghi điểm vào docs/BANG_DIEM.md
    python tools/kiem_tra.py --pr origin/main HEAD   kiểm tra thêm file và commit của một PR

LỖI thì không merge được. CẢNH BÁO là việc còn phải làm.
Script không biết nhận xét đúng hay sai về chuyên môn; phần đó vẫn phải đọc chéo.
"""
import json
import os
import re
import subprocess
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
BC = GOC / "bao_cao"
TV = json.loads((GOC / "tools/thanh_vien.json").read_text(encoding="utf-8"))
GOI = {k: v for k, v in TV.items() if k in "ABCD"}
BAI = {"paper_01": ("Bài 1, Shen", "C"), "paper_02": ("Bài 2, Archana", "B"),
       "paper_03": ("Bài 3, OrdCon", "A"), "paper_04": ("Bài 4, FedAU", "D")}
LV_GOI = {"1": "B", "2": "B", "3": "D", "5": "D", "6": "C", "4.1": "D", "4.2": "C", "4.3": "C", "4.4": "D",
          "7.1": "C", "7.2": "C", "7.3": "C", "7": "A"}
MUC = {"5": "Tốt", "4": "Khá", "3": "Trung bình", "2": "Yếu", "1": "Kém"}
NHAN = re.compile(r"\\(?:dat|chuadat|goiy|y)(?![a-zA-Z])")
HAN_CHE = re.compile(r"\\nhan\{(?:Hạn chế|Thiếu|Còn thiếu|Chưa|Không|Rủi ro|Nhược|Lỗi|Điểm yếu)")
VI_TRI = re.compile(r"\btr\.|\btrang\b|Table|Bảng|Fig|Hình|\bEq|Section|\bmục\b|[Cc]ông thức|Theorem|Định lý|toàn văn", re.I)


class KetQua:
    def __init__(self, ten):
        self.ten, self.loi, self.canh_bao, self.goi_y = ten, [], [], []


def doc(p):
    return p.read_text(encoding="utf-8")


def bo_chu_thich(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def cau_truc(ten_file):
    t = bo_chu_thich(doc(BC / "chung" / ten_file))
    tc = re.findall(r"\\KhaiTieuChi(?:\[[^\]]*\])?\{([^}]*)\}", t)
    phan = re.findall(r"\\KhaiPhan\{([^}]*)\}\{([^}]*)\}", t)
    nhom = re.findall(r"\\KhaiNhom\{([^}]*)\}", t)
    return tc, phan, nhom


def tb(ds):
    if not ds:
        return None
    return (Decimal(sum(ds)) / Decimal(len(ds))).quantize(Decimal("0.01"), ROUND_HALF_UP)


def so(x):
    return "" if x is None else f"{x:.2f}".replace(".", ",")


def loai(x):
    if x is None:
        return ""
    for nguong, ten in ((Decimal("4.5"), "Tốt"), (Decimal("3.5"), "Khá"), (Decimal("2.5"), "Trung bình"), (Decimal("1.5"), "Yếu")):
        if x >= nguong:
            return ten
    return "Kém"


def rong(than):
    return not NHAN.sub("", than).strip()


def sau_nhan(than, nhan):
    """Phần chữ đi sau một nhãn, tính đến nhãn chính kế tiếp."""
    m = re.search(r"\\" + nhan + r"(?![a-zA-Z])(.*?)(?=\\(?:dat|chuadat|goiy)(?![a-zA-Z])|\Z)", than, re.S)
    return NHAN.sub("", m.group(1)).strip() if m else ""


def ky_tu_dac_biet(kq, duong_dan, tho):
    """Bắt lỗi gõ hay gặp: % & _ # chưa thêm dấu gạch chéo ngược."""
    for i, d in enumerate(tho.splitlines(), 1):
        if d.lstrip().startswith("%"):
            continue
        if re.search(r"\d\s?(?<!\\)%", d):
            kq.loi.append(f"`{duong_dan}` dòng {i}: dấu % phải gõ là `\\%`, nếu không phần sau của dòng sẽ mất.")
        if re.search(r"\\(?:url|href)\{[^}]*(?<!\\)%", d):
            kq.loi.append(f"`{duong_dan}` dòng {i}: dấu % trong đường link cũng phải gõ là `\\%`.")
            continue
        if "**" in d:
            kq.loi.append(f"`{duong_dan}` dòng {i}: `**` là cú pháp Markdown; chữ đậm trong LaTeX là `\\textbf{{...}}`.")
        s = re.sub(r"(?<!\\)%.*", "", d)
        s = re.sub(r"(?<!\\)\$[^$]*\$", "", s)
        s = re.sub(r"\\(?:url|cite|input|label|ref|includegraphics|nguon|href)(?:\[[^\]]*\])?\{[^}]*\}", "", s)
        for kt in "&_#":
            if re.search(r"(?<!\\)" + kt, s):
                kq.loi.append(f"`{duong_dan}` dòng {i}: ký tự {kt} trong câu phải gõ là `\\{kt}`.")


def chu_goi_lv(ma):
    return LV_GOI.get(ma) or LV_GOI[ma.split(".")[0]]


def kiem_bao_cao(ten):
    la_lv = ten == "luan_van"
    kq = KetQua("Luận văn" if la_lv else BAI[ten][0])
    tc, phan, nhom = cau_truc("tieu_chi_luan_van.tex" if la_lv else "tieu_chi_bai_bao.tex")
    goc = BC / ten
    files = sorted(p for p in goc.rglob("*.tex") if "build" not in p.parts and not p.name.startswith("BaoCao_"))
    diem, than_tc, nx, noi, ngan = {}, {}, {}, {}, {}
    tat_ca = ""
    for p in files:
        rel = p.relative_to(GOC).as_posix()
        tho = doc(p)
        ky_tu_dac_biet(kq, rel, tho)
        t = bo_chu_thich(tho)
        tat_ca += "\n" + t
        for m in re.finditer(r"\\begin\{(tieuchi|nhanxet|viecsua)\}", t):
            if not re.match(r"\\begin\{" + m[1] + r"\}\{[^{}]*\}" + (r"\{[^{}]*\}" if m[1] == "tieuchi" else ""), t[m.start():]):
                kq.loi.append(f"`{rel}`: có `\\begin{{{m[1]}}}` thiếu cặp ngoặc mã hoặc điểm.")
        for mt in ("tieuchi", "nhanxet", "viecsua"):
            if len(re.findall(r"\\begin\{%s\}" % mt, t)) != len(re.findall(r"\\end\{%s\}" % mt, t)):
                kq.loi.append(f"`{rel}`: số `\\begin{{{mt}}}` và `\\end{{{mt}}}` không bằng nhau.")
        for ma, d, ngan_tc, than in re.findall(r"\\begin\{tieuchi\}\{([^{}]*)\}\{([^{}]*)\}(?:\[([^\]]*)\])?(.*?)\\end\{tieuchi\}", t, re.S):
            if ma not in tc:
                kq.loi.append(f"`{rel}`: không có tiêu chí mang mã {ma}.")
                continue
            if ma in than_tc:
                kq.loi.append(f"`{rel}`: tiêu chí {ma} được điền hai lần (đã có ở `{noi[ma]}`).")
                continue
            d = d.strip().replace("KĐG", "KDG")
            than_tc[ma], noi[ma], ngan[ma] = than, rel, ngan_tc.strip()
            if d and d not in ("1", "2", "3", "4", "5", "KDG"):
                kq.loi.append(f"`{rel}`: điểm '{d}' của tiêu chí {ma} không hợp lệ, chỉ dùng 1 đến 5 hoặc KDG.")
                continue
            if la_lv:
                g = chu_goi_lv(ma)
                if GOI[g]["thu_muc"][2] not in rel:
                    kq.loi.append(f"`{rel}`: tiêu chí {ma} là phần của {GOI[g]['ten']}, không nằm trong file này.")
            if d:
                diem[ma] = d
        for loai_mt, ma, than in re.findall(r"\\begin\{(nhanxet|viecsua)\}\{([^{}]*)\}(.*?)\\end\{\1\}", t, re.S):
            if not la_lv:
                kq.loi.append(f"`{rel}`: báo cáo bài báo không dùng `{loai_mt}`; điểm của phần và nhóm tự tính.")
            elif ma not in [x[0] for x in phan]:
                kq.loi.append(f"`{rel}`: `{loai_mt}` có mã {ma} không tồn tại.")
            if (loai_mt, ma) in nx:
                kq.loi.append(f"`{rel}`: `{loai_mt}` của {ma} được viết hai lần.")
            nx[(loai_mt, ma)] = than
    thieu = [m for m in tc if m not in than_tc]
    if thieu:
        kq.loi.append("Khung của các tiêu chí sau đã bị xóa khỏi file: " + ", ".join(thieu) + ".")

    def ds(ma):
        return ", ".join(ma)
    w = kq.canh_bao
    chua = [m for m in tc if m in than_tc and m not in diem]
    if chua:
        w.append("Chưa chấm tiêu chí nào." if len(chua) == 39 else f"Còn {len(chua)}/39 tiêu chí chưa chấm: {ds(chua)}.")
    co = [m for m in tc if m in diem]
    kieu = [
        ("Có điểm nhưng chưa có lý giải", [m for m in co if rong(than_tc[m])]),
        ("Lý giải quá ngắn (dưới 80 ký tự)", [m for m in co if not rong(than_tc[m]) and len(NHAN.sub("", than_tc[m]).strip()) < 80 and diem[m] != "KDG"]),
        ("Chưa có dẫn chứng vị trí (trang, mục, bảng, công thức)", [m for m in co if not rong(than_tc[m]) and diem[m] != "KDG" and not VI_TRI.search(than_tc[m])]),
        ("Điểm từ 3 trở xuống nhưng chưa nêu hạn chế (`\\chuadat`)", [m for m in co if diem[m] in "123" and not sau_nhan(than_tc[m], "chuadat") and not HAN_CHE.search(than_tc[m])]),
        ("Điểm 5 nhưng lại nêu hạn chế, xem lại cho khớp", [m for m in co if diem[m] == "5" and sau_nhan(than_tc[m], "chuadat")]),
        ("Có đoạn quá dài (trên 1500 ký tự), nên tách bằng dòng trống", [m for m in co if any(len(x) > 1500 for x in re.split(r"\n\s*\n", than_tc[m]))]),
    ]
    nhac = ("quá ngắn", "Điểm 5 nhưng", "quá dài")
    if la_lv:
        kieu.append(("Điểm từ 3 trở xuống nhưng chưa có đề xuất (`\\goiy`)", [m for m in co if diem[m] in "123" and not sau_nhan(than_tc[m], "goiy")]))
    for ten_loi, ma in kieu:
        if ma:
            (kq.goi_y if any(x in ten_loi for x in nhac) else w).append(f"{ten_loi}: {ds(ma)}.")
    kieu_ngan = [m for m in co if not ngan[m]]
    if kieu_ngan:
        w.append(f"Chưa có nhận xét ngắn trong ngoặc vuông: {ds(kieu_ngan)}.")
    dai = [m for m in co if len(ngan[m].split()) > 12]
    if dai:
        kq.goi_y.append(f"Nhận xét ngắn quá dài (trên 12 từ): {ds(dai)}.")
    cn = [m for m in [x[0] for x in phan] if la_lv and rong(nx.get(("nhanxet", m), ""))]
    if cn:
        w.append(f"Bước chưa có nhận xét chung: {ds(cn)}.")
    if la_lv:
        cs = [x[0] for x in phan if rong(nx.get(("viecsua", x[0]), ""))]
        if cs:
            w.append(f"Bước chưa có nội dung cần chỉnh sửa (`viecsua`): {ds(cs)}.")
    so_nguyen = [int(d) for d in diem.values() if d != "KDG"]
    if len(so_nguyen) >= 20 and max(map(so_nguyen.count, set(so_nguyen))) / len(so_nguyen) > 0.8:
        kq.goi_y.append("Trên 80% tiêu chí có cùng một điểm; xem lại mức phân hóa.")
    n = len(re.findall(r"\\candien\{", tat_ca))
    if n:
        w.append(f"Còn {n} chỗ chữ đỏ (`\\candien`) phải điền ngoài bảng tiêu chí.")
    for cum in ("theo slide", "theo mẫu đánh giá", "file mẫu"):
        if cum.lower() in tat_ca.lower():
            w.append(f'Có cụm "{cum}" trong nội dung, không nên để trong báo cáo.')
    if not re.search(r"\\khaibaoai\{\s*[^{}\s]", tat_ca):
        w.append("Chưa khai báo việc dùng AI (`\\khaibaoai`).")
    kn = re.search(r"\\newcommand\\KhuyenNghi\{(.*)\}", tat_ca)
    kn = "" if not kn or "candien" in kn[1] else kn[1]
    bang = []
    for ma, ten_phan in phan:
        thuoc = [m for m in tc if m.split(".")[0] == ma]
        d = [int(diem[m]) for m in thuoc if diem.get(m, "KDG") != "KDG"]
        bang.append((ma, ten_phan, len(d), len(thuoc), sum(d), tb(d)))
    kdg = len(diem) - len(so_nguyen)
    da_cham = f"{len(diem)}/39" + (f" ({kdg} KĐG)" if kdg else "")
    return kq, bang, (da_cham, sum(so_nguyen), tb(so_nguyen)), kn


def kiem_chung():
    kq = KetQua("Phần chung")
    n = doc(BC / "chung/thong_tin_chung.tex").count("\\candien{")
    if n:
        kq.canh_bao.append(f"Còn {n} chỗ phải điền ở `bao_cao/chung/thong_tin_chung.tex` (tên trường, giảng viên).")
    n = len(re.findall(r"HoanThanh\w+\}?\{\\candien", doc(BC / "bang_phan_cong/BangPhanCong.tex")))
    if n:
        kq.canh_bao.append(f"Bảng phân công còn {n} người chưa có tỷ lệ hoàn thành.")
    return kq


def git(*a):
    return subprocess.run(["git", "-c", "core.quotepath=false", *a], cwd=GOC, capture_output=True, check=True).stdout.decode("utf-8", "replace")


AI = r"co-authored-by:.*(claude|anthropic|openai|chatgpt|copilot|gemini|cursor|codex)|generated (with|by) .*(claude|chatgpt|copilot|gemini|cursor|codex)"


def kiem_pr(goc, dinh):
    kq = KetQua("Pull request")
    if re.search(AI, os.environ.get("PR_NOI_DUNG", ""), re.I):
        kq.loi.append("Phần mô tả PR ghi AI là tác giả. Bấm Edit và xóa dòng đó.")
    files = [f for f in git("diff", "--name-only", f"{goc}...{dinh}").splitlines() if f]
    tac_gia = os.environ.get("PR_AUTHOR", "").lower()
    biet = {v["github"].lower(): k for k, v in GOI.items() if v["github"]}
    goi = biet.get(tac_gia)
    truong = goi and GOI[goi].get("nhom_truong")
    chung_ok = ("docs/SO_PHAT_HIEN.md",)

    def chu(f):
        return next((k for k, v in GOI.items() if any(f.startswith(d) for d in v["thu_muc"])), None)
    if not truong:
        ngoai = [f for f in files if chu(f) is None and f not in chung_ok]
        if ngoai:
            kq.loi.append("File dùng chung chỉ Minh được sửa: " + ", ".join(f"`{f}`" for f in ngoai[:8]) + ".")
        cac_goi = {chu(f) for f in files} - {None}
        if goi and cac_goi - {goi}:
            kq.loi.append("Đã sửa file của người khác: " + ", ".join(f"`{f}`" for f in files if chu(f) not in (None, goi)) + ".")
        elif not goi and len(cac_goi) > 1:
            kq.loi.append("Một PR chỉ nên có file của một người, PR này đụng tới: " + ", ".join(GOI[g]["ten"] for g in sorted(cac_goi)) + ".")
    tam = [f for f in files if re.search(r"\.(aux|log|toc|out|fls|fdb_latexmk|xdv|synctex.*)$", f) or "/build/" in f]
    if tam:
        kq.loi.append("Có file tạm của LaTeX: " + ", ".join(f"`{f}`" for f in tam[:5]) + ".")
    for khoi in git("log", "--format=%h%x00%B%x01", f"{goc}..{dinh}").split("\x01"):
        if "\x00" in khoi:
            ma, nd = khoi.strip().split("\x00", 1)
            if re.search(AI, nd, re.I):
                kq.loi.append(f"Commit {ma} ghi AI là đồng tác giả. Xóa dòng đó khỏi lời commit.")
    return kq


def ghi_bang_diem(kq):
    p = GOC / "docs/BANG_DIEM.md"
    t = doc(p)
    a = ["| Bài | Người chấm | Đã chấm | Phần I | Phần II | Phần III | Phần IV | **Chung** | Thang 10 | Xếp loại | Khuyến nghị |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for k, (ten, g) in BAI.items():
        _, bang, (n, _t, c), kn = kq[k]
        a.append(f"| {ten} | {GOI[g]['ten']} | {n} | " + " | ".join(so(b[5]) for b in bang) + f" | **{so(c)}** | {so(c * 2 if c is not None else None)} | {loai(c)} | {kn} |".replace("****", ""))
    b = ["| Bước | Có điểm | Tổng điểm | Điểm TB | Xếp loại |", "| --- | --- | --- | --- | --- |"]
    _, bang, (n, tong, c), _ = kq["luan_van"]
    for ma, ten, da, sl, t2, x in bang:
        b.append(f"| {ma}. {ten} | {da}/{sl} | {t2 if da else ''} | {so(x)} | {loai(x)} |")
    b.append(f"| **Chung** | **{n}** | {tong or ''} | {so(c)} | {loai(c)} |")
    moi = "<!-- BAT_DAU_TU_SINH -->\n\n## Bài báo\n\n" + "\n".join(a) + "\n\n## Luận văn\n\n" + "\n".join(b) + "\n\n<!-- KET_THUC_TU_SINH -->"
    t = re.sub(r"<!-- BAT_DAU_TU_SINH -->.*<!-- KET_THUC_TU_SINH -->", lambda _: moi, t, flags=re.S)
    p.write_text(t, encoding="utf-8", newline="\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ds = sys.argv[1:]
    pr = None
    if "--pr" in ds:
        i = ds.index("--pr")
        pr = ds[i + 1:i + 3]
        del ds[i:i + 3]
    ra = None
    if "--bao-cao" in ds:
        i = ds.index("--bao-cao")
        ra = ds[i + 1]
        del ds[i:i + 2]
    nghiem = "--nop-bai" in ds
    chon = [x for x in ds if not x.startswith("--")] or [*BAI, "luan_van"]
    sai = [c for c in chon if c not in BAI and c != "luan_van"]
    if sai:
        sys.exit(f"Không có báo cáo: {', '.join(sai)}")
    kq = {c: kiem_bao_cao(c) for c in chon}
    if "--bang-diem" in ds:
        ghi_bang_diem(kq)
    muc = ([kiem_pr(*pr)] if pr else []) + [v[0] for v in kq.values()]
    if len(chon) == 5:
        muc.append(kiem_chung())
    if nghiem:
        for m in muc:
            m.loi, m.canh_bao = m.loi + m.canh_bao, []
    n_loi = sum(len(m.loi) for m in muc)
    o = ["## Kết quả kiểm tra", "", f"**{'Có ' + str(n_loi) + ' lỗi phải sửa' if n_loi else 'Không có lỗi'}**" + (" (chế độ nộp bài)." if nghiem else "."), "",
         "| Báo cáo | Đã chấm | Điểm chung | Xếp loại |", "| --- | --- | --- | --- |"]
    for k, (m, bang, (n, _t, c), _kn) in kq.items():
        o.append(f"| {m.ten} | {n} | {so(c)} | {loai(c)} |")
    for tieu_de, thuoc in (("Lỗi", "loi"), ("Cảnh báo: việc còn phải làm", "canh_bao"),
                           ("Gợi ý xem lại (không chặn)", "goi_y")):
        co = [m for m in muc if getattr(m, thuoc)]
        if co:
            o += ["", f"### {tieu_de}"]
            for m in co:
                o += ["", f"**{m.ten}**", ""] + [f"- {x}" for x in getattr(m, thuoc)]
    o += ["", "_Script chỉ kiểm tra hình thức và độ đầy đủ, không đánh giá nhận xét đúng hay sai về chuyên môn._"]
    if ra:
        Path(ra).write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))
    sys.exit(1 if n_loi else 0)


if __name__ == "__main__":
    main()
