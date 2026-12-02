"""`mo-ta-dow-hai-chi-so` — DỤNG CỤ ĐO của ĐO 39 (BƯỚC 309, Dow phần 2, Lát 3a; mốc B7). LƯỢT CHẠY CHÍNH THỨC là BƯỚC 311.

ĐO 39 (`docs/TIEU-CHI-DOC-TRUOC.md`) là phép đo MÔ TẢ hai chuỗi chỉ số VN30 – VNMidcap (và VN30 – VN100 làm đối chứng):
số lật (M1), đoạn và độ trễ ở năm ô `w` (M2), tỷ lệ hàng theo trạng thái (M3), dồn quanh ngày đổi rổ (M4), cặp VN30–VN100 (M5).
KHÔNG lợi nhuận, KHÔNG kết cục K0/A/B/C. Dụng cụ này gọi lại phần 1 (`cau_truc_gia`, chế độ chỉ số), hàm ghép (`dow_hai_chi_so`)
và dữ liệu sạch (`chuoi_chi_so`); nó không nhập `tools/do_dow_cau_truc.py` hay đường chấm điểm (gác AST ở test).

Ở BƯỚC 309 dụng cụ CHƯA từng chạy trên dữ liệu thật. Chế độ chính thức bị khoá bởi cửa `kiem_cong`; cửa ĐỎ theo thiết kế cho tới khi
`docs/TIEU-CHI-DOC-TRUOC.md` ở `origin/main` nêu lệnh (điều 3): BƯỚC 310 thêm đoạn "Làm rõ 28/11/2026" kèm lệnh, và luật nguồn của M4
(người dùng 28/11/2026, phương án (a)): xem `NGUON_DUOC_DEM`. Lượt chạy chính thức là BƯỚC 311.

CỬA (`kiem_cong`) — chế độ chính thức chỉ chạy khi TẤT CẢ đúng, đọc bằng git lúc chạy (khuôn `tools/chay_chinh_thuc_thi_truong_gia.py`):
  1. `git fetch origin main` thành công;
  2. `docs/TIEU-CHI-DOC-TRUOC.md` ở `origin/main` CÓ mục `## ĐO 39 —`;
  3. thân ĐO 39 ở `origin/main` NÊU nguyên văn `LENH_CHINH_THUC`;
  4. thân ĐO 39 ở cây làm việc BẰNG thân ở `origin/main`, và mọi file của `FILE_GHIM` ở cây làm việc BẰNG `origin/main` VÀ có
     ở `origin/main` (`git diff` một mình không thấy file chưa theo dõi mà `origin/main` không có);
  5. `origin/main` là tổ tiên của `HEAD`;
  6. một lần: `docs/do39-ket-qua.json` CHƯA có ở cây làm việc VÀ CHƯA có ở `origin/main`.
Thiếu một điều: mã thoát 3, in HẾT các điều thiếu, KHÔNG kéo một dòng dữ liệu nào.

CHẠY (lệnh nằm nguyên văn trong ĐO 39 sau BƯỚC 310):
    ./.venv/Scripts/python.exe -X utf8 tools/mo_ta_dow_hai_chi_so.py --chinh-thuc
    ./.venv/Scripts/python.exe -X utf8 tools/mo_ta_dow_hai_chi_so.py --kiem-cua        # chỉ đọc cửa, không kéo dữ liệu

Mã thoát: 0 xong · 2 lỗi đối số · 3 cửa từ chối · 4 đối chứng (i)–(v) trượt hay không kiểm được (KHÔNG ghi file) ·
5 dữ liệu không dùng được: không đủ ba chuỗi từ VNDirect với đủ cửa sổ ghim (KHÔNG ghi file).

CHẠY THỬ: `chay_thu(kq, ky, duong_ra)` — HÀM, không cờ dòng lệnh; chỉ dùng bảng tổng hợp do người gọi (test) truyền vào, chỉ ghi
vào đường người gọi chỉ, và TỪ CHỐI đường `docs/do39-ket-qua.json`. Lõi đo `do_tren_bang` là MỘT hàm cho cả hai chế độ.

Định nghĩa chốt ở BƯỚC 309 (QUYẾT ĐỊNH CỦA LEADER 28/11/2026; phải vào "Làm rõ 28/11" của ĐO 39 ở BƯỚC 310 TRƯỚC lượt chạy; danh sách
đầy đủ ở `docs/STATE.md` BƯỚC 309):
  * ghim nguồn: cả ba chuỗi từ VNDirect, đủ cửa sổ ghim (`kiem_ghim_nguon`);
  * M4, quy tắc hai láng giềng: một hàng/lật/đổi trạng thái chỉ được GIỮ khi cả khe kỳ rà soát gần nhất TRƯỚC và SAU nó đều ĐẾM ĐƯỢC;
  * "đổi trạng thái" = `gia_tri` (bốn giá trị) khác giữa hàng t−1 và t;
  * đọc ký trước: n lật < 5 thì chỉ liệt kê; M3 không in tỷ lệ hàng của cặp nếu MỘT trong hai chuỗi có < 5 lật;
  * đối chứng không có gì để kiểm thì KHÔNG xanh suông (mã thoát 4); (iv) máy kiểm MỌI lật, người đọc ba lật cố định; (vi) chỉ báo.
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import pandas as pd

for _luong_ra in (sys.stdout, sys.stderr):
    try:
        _luong_ra.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import cau_truc_gia as C  # noqa: E402
import chuoi_chi_so as CC  # noqa: E402
import data_quality  # noqa: E402
import dow_hai_chi_so as D  # noqa: E402
import nguon_gia_cong_khai as ng  # noqa: E402
import va_an_toan  # noqa: E402

SO_DO = 39
TEN_DUNG_CU = "tools/mo_ta_dow_hai_chi_so.py"
LENH_CHINH_THUC = f"{TEN_DUNG_CU} --chinh-thuc"
DUONG_TIEU_CHI = "docs/TIEU-CHI-DOC-TRUOC.md"
TEN_KET_QUA = "docs/do39-ket-qua.json"
DUONG_KET_QUA = GOC / "docs" / "do39-ket-qua.json"
DUONG_NGAY_RA_SOAT = GOC / "docs" / "ngay-ra-soat-ro-hose.json"
#: File lượt chạy ĐỌC hay CHẠY: ở cây làm việc phải bằng `origin/main`. Năm file của đề bài, và hai file (quyết định của leader,
#: BƯỚC 309) quyết định dữ liệu nào đến và thế nào là nến đã đóng.
FILE_GHIM = (TEN_DUNG_CU, "dow_hai_chi_so.py", "chuoi_chi_so.py", "cau_truc_gia.py", "docs/ngay-ra-soat-ro-hose.json",
             "nguon_gia_cong_khai.py", "data_quality.py")

LUOI_W = (0, 5, 10, 21, None)
TEN_W = {0: "0", 5: "5", 10: "10", 21: "21", None: "khong_gioi_han"}
CUA_SO_M4 = (1, 3, 5)
NGAY_V4 = "2025-03-01"                    # từ ngày này luật v4.0 của HOSE: `tinh_theo_luat` đếm được
NGUON_LOAI = ("hose", "thu_cap", "thu_cap_du_bao", "tinh_theo_luat", "khong_tim_duoc")
#: LUẬT NGUỒN của M4 (BƯỚC 310; NGƯỜI DÙNG 28/11/2026, phương án (a): *"tính ngày lấy từ bài báo đưa tin kết quả, bỏ 3 bài dự báo; M4 ghi
#: nhãn 'nguồn thứ cấp'"*). `thu_cap` (bài báo đưa tin KẾT QUẢ) đếm ở MỌI ngày; `thu_cap_du_bao` (bài chỉ DỰ BÁO ngày) và `khong_tim_duoc`
#: KHÔNG BAO GIỜ đếm; `tinh_theo_luat` đếm từ `NGAY_V4`. Thay cho cách đọc chặt của leader (BƯỚC 309: chỉ `hose` trước 2025-03-01).
NGUON_DUOC_DEM = {"truoc_v4": ("hose", "thu_cap"), "tu_v4": ("hose", "thu_cap", "tinh_theo_luat")}
#: Nhãn M4 khi bất kỳ khe nào được đếm có ngày lấy từ bài báo (`thu_cap`).
NHAN_NGUON_THU_CAP = "nguồn thứ cấp"
RO_HOP_LE = ("VN30", "VNMidcap", "VN100")
#: Khoá bắt buộc của mỗi dòng `ky` (đề bài của nghiên cứu); khoá thêm (`ky_ten`, `url_goc`, `ghi_chu`, ...) được dung thứ.
KHOA_BAT_BUOC = ("ngay_hieu_luc", "loai", "ro", "doi_thanh_phan", "nguon_loai", "url", "tieu_de", "ngay_thong_bao", "trich")
RO_CUA_M4 = ("VN30", "VNMidcap")
DUNG_SAI_CHI_SO = 0.005                   # nửa của 2 chữ số thập phân nguồn trả; cùng giá trị với chế độ `la_chi_so` của phần 1
NGUONG_LAT = 5                            # n < 5: chỉ liệt kê (đọc ký trước)

CAC_CAP = {"VN30-VNMidcap": ("VN30", "VNMidcap"), "VN30-VN100": ("VN30", "VN100")}
CAP_CHINH = "VN30-VNMidcap"
CAP_DOI_CHUNG = "VN30-VN100"
CHUOI = CC.CHUOI

THOAT_OK, THOAT_DOI_SO, THOAT_CUA, THOAT_DOI_CHUNG, THOAT_DU_LIEU = 0, 2, 3, 4, 5


# ═════════════════════════════ LỖI ═══════════════════════════════════════════════════════════
class CongTu(Exception):
    """Cửa từ chối. `ly_do` là DANH SÁCH mọi điều thiếu (không dừng ở điều đầu)."""

    def __init__(self, ly_do):
        self.ly_do = [ly_do] if isinstance(ly_do, str) else list(ly_do)
        super().__init__("; ".join(self.ly_do))


class DoiChungTruot(Exception):
    """Đối chứng (i)–(v) trượt hay không kiểm được. `that_bai`: tên đối chứng -> các lý do; `ket`: kết quả dở (KHÔNG ghi)."""

    def __init__(self, ket: dict, that_bai: dict):
        self.ket, self.that_bai = ket, that_bai
        super().__init__("; ".join(f"({k}) " + " | ".join(v) for k, v in that_bai.items()))


class DuLieuKhongDung(Exception):
    """Dữ liệu không đủ điều kiện ghim (nguồn khác VNDirect, thiếu chuỗi, cửa sổ ngắn hơn)."""


# ═════════════════════════════ CỬA ═══════════════════════════════════════════════════════════
def chuan_hoa(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def cat_muc_do(van: str, so: int = SO_DO) -> str | None:
    """Thân của mục `## ĐO <so> —` (tới tiêu đề `## ĐO` kế hay hết file); None nếu không có."""
    m = re.search(rf"^##\s+ĐO\s+{so}\s*—.*$", van, re.M)
    if not m:
        return None
    tiep = re.search(r"^##\s+ĐO\s", van[m.end():], re.M)
    return van[m.start(): m.end() + tiep.start()] if tiep else van[m.start():]


def git_that(*doi) -> tuple[int, str]:
    """Chạy `git` ở gốc repo, trả (mã thoát, stdout). Không có git thì (127, '')."""
    try:
        r = subprocess.run(["git", *doi], cwd=str(GOC), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=180)
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""
    return r.returncode, r.stdout


def _tem(sha_do: str, head: str, goc_main: str) -> str:
    return hashlib.sha256(f"do39-309|{sha_do}|{head}|{goc_main}".encode()).hexdigest()


@dataclass(frozen=True)
class PhepChay:
    """Giấy phép MỘT lượt chính thức. Chỉ `kiem_cong` dựng nó (tem băm)."""
    sha_do: str
    head: str
    goc_main: str
    tem: str

    def hop_le(self) -> bool:
        return self.tem == _tem(self.sha_do, self.head, self.goc_main)


def kiem_cong(git=git_that, van_ban_cay: str | None = None, ton_tai_cay=None) -> PhepChay:
    """Cửa. Trả `PhepChay` nếu TẤT CẢ điều ở docstring đầu file đúng; ngược lại nổ `CongTu` với MỌI điều thiếu.
    `git`, `van_ban_cay` (văn bản `docs/TIEU-CHI-DOC-TRUOC.md` ở cây làm việc) và `ton_tai_cay` (bool hay hàm: file kết quả có ở
    cây làm việc không) tiêm được để thử."""
    thieu: list[str] = []
    rc, _ = git("fetch", "origin", "main", "--quiet")
    if rc != 0:
        thieu.append(f"git fetch origin main that bai (khong kiem duoc ĐO {SO_DO} o origin/main)")
    rc, van_main = git("show", f"origin/main:{DUONG_TIEU_CHI}")
    do_main = cat_muc_do(van_main, SO_DO) if rc == 0 else None
    if do_main is None:
        thieu.append(f"origin/main:{DUONG_TIEU_CHI} khong co muc '## ĐO {SO_DO} —'")
    else:
        if chuan_hoa(LENH_CHINH_THUC) not in chuan_hoa(do_main):
            thieu.append(f"ĐO {SO_DO} o origin/main khong neu nguyen van lenh: {LENH_CHINH_THUC}")
        if van_ban_cay is None:
            duong = GOC / DUONG_TIEU_CHI
            van_ban_cay = duong.read_text(encoding="utf-8") if duong.is_file() else ""
        do_cay = cat_muc_do(van_ban_cay, SO_DO)
        if do_cay is None or chuan_hoa(do_cay) != chuan_hoa(do_main):
            thieu.append(f"ĐO {SO_DO} o cay lam viec khac origin/main (khong ai duoc sua tieu chi sau khi ky)")
    rc, _ = git("merge-base", "--is-ancestor", "origin/main", "HEAD")
    if rc != 0:
        thieu.append("origin/main khong phai to tien cua HEAD")
    for f in FILE_GHIM:
        rc, _ = git("diff", "--quiet", "origin/main", "--", f)
        if rc != 0:
            thieu.append(f"{f} o cay lam viec khac origin/main (hoac khong kiem duoc)")
        # `git diff` không thấy file CHƯA THEO DÕI mà origin/main không có: file ghim phải CÓ ở origin/main (điều 4c, siết thêm).
        rc, _ = git("cat-file", "-e", f"origin/main:{f}")
        if rc != 0:
            thieu.append(f"{f} khong co o origin/main (file ghim phai co o origin/main)")
    co = DUONG_KET_QUA.exists() if ton_tai_cay is None else (ton_tai_cay() if callable(ton_tai_cay) else bool(ton_tai_cay))
    if co:
        thieu.append(f"{TEN_KET_QUA} da co o cay lam viec (mot lan, khong chay lai)")
    rc, _ = git("cat-file", "-e", f"origin/main:{TEN_KET_QUA}")
    if rc == 0:
        thieu.append(f"{TEN_KET_QUA} da co o origin/main (mot lan, khong chay lai)")
    if thieu:
        raise CongTu(thieu)
    rc, head = git("rev-parse", "HEAD")
    rc2, goc_main = git("rev-parse", "origin/main")
    if rc != 0 or rc2 != 0:
        raise CongTu(["khong doc duoc HEAD hay origin/main"])
    sha_do = hashlib.sha256(chuan_hoa(do_main).encode("utf-8")).hexdigest()
    return PhepChay(sha_do, head.strip(), goc_main.strip(), _tem(sha_do, head.strip(), goc_main.strip()))


# ═════════════════════════════ KỲ RÀ SOÁT RỔ (M4) ═════════════════════════════════════════════
_RE_NGAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _ngay_hop_le(s) -> bool:
    if not isinstance(s, str) or not _RE_NGAY.match(s):
        return False
    try:
        date.fromisoformat(s)
    except ValueError:
        return False
    return True


def kiem_ky(ky: dict) -> None:
    """Schema của `docs/ngay-ra-soat-ro-hose.json`. Nổ `ValueError` ở chỗ sai đầu tiên."""
    if not isinstance(ky, dict):
        raise ValueError("ky phải là dict")
    for khoa in ("cap_nhat", "ghi_chu", "ky"):
        if khoa not in ky:
            raise ValueError(f"thiếu khoá {khoa!r}")
    if not _ngay_hop_le(ky["cap_nhat"]):
        raise ValueError(f"cap_nhat không phải ngày YYYY-MM-DD: {ky['cap_nhat']!r}")
    if not isinstance(ky["ky"], list):
        raise ValueError("`ky` phải là danh sách")
    truoc = None
    truoc_ten = None
    for i, e in enumerate(ky["ky"]):
        for khoa in KHOA_BAT_BUOC:
            if khoa not in e:
                raise ValueError(f"dòng {i}: thiếu khoá {khoa!r}")
        khong_tim = e["nguon_loai"] == "khong_tim_duoc"
        if e["ngay_hieu_luc"] is None:
            if not khong_tim:
                raise ValueError(f"dòng {i}: ngay_hieu_luc null chỉ hợp lệ khi nguon_loai là 'khong_tim_duoc'")
        elif not _ngay_hop_le(e["ngay_hieu_luc"]):
            raise ValueError(f"dòng {i}: ngay_hieu_luc không phải ngày YYYY-MM-DD: {e['ngay_hieu_luc']!r}")
        if e["loai"] not in ("dinh_ky", "ngoai_ky"):
            raise ValueError(f"dòng {i}: loai lạ {e['loai']!r}")
        ten = e.get("ky_ten")
        if ten is not None and e["loai"] == "dinh_ky":              # dòng ngoài kỳ không nằm trong thứ tự kỳ
            if not isinstance(ten, str):
                raise ValueError(f"dòng {i}: ky_ten phải là chuỗi")
            if truoc_ten is not None and ten < truoc_ten:
                raise ValueError(f"dòng {i}: không xếp theo kỳ ({truoc_ten} rồi {ten})")
            truoc_ten = ten
        ro = e["ro"]
        if ro is None:
            if not khong_tim:
                raise ValueError(f"dòng {i}: ro null chỉ hợp lệ khi nguon_loai là 'khong_tim_duoc'")
        elif not isinstance(ro, list) or not ro or not set(ro) <= set(RO_HOP_LE):
            raise ValueError(f"dòng {i}: ro phải là danh sách không rỗng trong {RO_HOP_LE}, nhận {ro!r}")
        if e["nguon_loai"] not in NGUON_LOAI:
            raise ValueError(f"dòng {i}: nguon_loai lạ {e['nguon_loai']!r}")
        if e["nguon_loai"] in ("hose", "thu_cap", "thu_cap_du_bao") and not (isinstance(e.get("url"), str) and e["url"].startswith("http")):
            raise ValueError(f"dòng {i}: nguon_loai {e['nguon_loai']!r} phải kèm url")
        if isinstance(e.get("trich"), str) and len(e["trich"].split()) > 15:
            raise ValueError(f"dòng {i}: trích dài hơn 15 từ")
        if e["ngay_hieu_luc"] is not None:
            if truoc is not None and e["ngay_hieu_luc"] < truoc:
                raise ValueError(f"dòng {i}: không xếp theo ngay_hieu_luc ({truoc} rồi {e['ngay_hieu_luc']})")
            truoc = e["ngay_hieu_luc"]


def dem_duoc(nguon_loai: str, ngay_hieu_luc: str) -> bool:
    """Luật nguồn của người dùng (BƯỚC 310, phương án (a)): `hose` và `thu_cap` đếm ở mọi ngày; `tinh_theo_luat` đếm từ `NGAY_V4`;
    `thu_cap_du_bao` và `khong_tim_duoc` KHÔNG BAO GIỜ đếm (đọc từ `NGUON_DUOC_DEM`)."""
    if nguon_loai not in NGUON_LOAI:
        raise ValueError(f"nguon_loai lạ {nguon_loai!r}")
    return nguon_loai in NGUON_DUOC_DEM["tu_v4" if ngay_hieu_luc >= NGAY_V4 else "truoc_v4"]


@dataclass(frozen=True)
class Khe:
    """Một khe kỳ rà soát đã đặt lên bảng: `row` = hàng đầu tiên có ngày ≥ ngày hiệu lực; `dem_duoc` theo luật nguồn;
    `sau_co_thieu` = giữa khe này và khe có ngày KẾ TIẾP (theo thứ tự kỳ) còn một kỳ KHÔNG CÓ NGÀY (`ngay_hieu_luc` null).
    `thu_cap` (BƯỚC 310) = khe ĐẾM ĐƯỢC mà có một dòng đếm được là `thu_cap` (ngày lấy từ bài báo, không phải thông báo HOSE): căn cứ của
    nhãn `NHAN_NGUON_THU_CAP`. Khe không đếm được không bao giờ mang cờ."""
    row: int
    ngay: str
    dem_duoc: bool
    sau_co_thieu: bool = False
    thu_cap: bool = False


def _dong_ky_cua_m4(ky: dict):
    """Các dòng `dinh_ky` thuộc M4: `ro` chứa VN30 hay VNMidcap, hoặc `ro` null (kỳ không tìm được: phủ rổ nào không biết, nên
    coi là thiếu một khe)."""
    for e in ky["ky"]:
        if e["loai"] == "dinh_ky" and (e["ro"] is None or set(e["ro"]) & set(RO_CUA_M4)):
            yield e


def tom_tat_khe(ky: dict) -> dict:
    """Đếm các kỳ định kỳ của M4: tổng, đếm được (có ngày và theo luật nguồn), thiếu ngày, có ngày nhưng không đếm theo luật nguồn."""
    ds = list(_dong_ky_cua_m4(ky))
    thieu = sum(1 for e in ds if e["ngay_hieu_luc"] is None)
    dem = sum(1 for e in ds if e["ngay_hieu_luc"] is not None and dem_duoc(e["nguon_loai"], e["ngay_hieu_luc"]))
    return {"tong": len(ds), "dem_duoc": dem, "thieu_ngay": thieu, "khong_dem_theo_luat_nguon": len(ds) - thieu - dem}


def khe_hang(ngay: list[str], ky: dict) -> list[Khe]:
    """Các khe đặt lên bảng, theo THỨ TỰ KỲ của tệp. Dòng không có ngày KHÔNG có hàng nhưng đánh dấu `sau_co_thieu` lên khe có ngày
    đứng trước nó (mọi hàng nằm giữa hai khe có ngày ấy bị bỏ: láng giềng thật có thể là kỳ thiếu). Khe có ngày ngoài [ngày đầu,
    ngày cuối] của bảng không có hàng: bỏ. Cùng một NGÀY: đếm nếu có ít nhất một dòng đếm được. Hai ngày rơi cùng một hàng:
    đếm chỉ khi cả hai đếm."""
    if not ngay:
        return []
    kho: list[list] = []                     # [ngày | None, đếm được, thiếu-sau, có dòng thu_cap ĐẾM ĐƯỢC]
    for e in _dong_ky_cua_m4(ky):
        d = e["ngay_hieu_luc"]
        if d is None:
            kho.append([None, False, False, False])
            continue
        dem = dem_duoc(e["nguon_loai"], d)
        tc = dem and e["nguon_loai"] == "thu_cap"
        gop = next((x for x in kho if x[0] == d), None)
        if gop is not None:
            gop[1] = gop[1] or dem
            gop[3] = gop[3] or tc
        else:
            kho.append([d, dem, False, tc])
    cuoi_co_ngay = None
    for x in kho:
        if x[0] is None:
            if cuoi_co_ngay is not None:
                cuoi_co_ngay[2] = True
        else:
            cuoi_co_ngay = x
    theo_hang: dict[int, tuple[str, bool, bool, bool]] = {}
    for d, dem, thieu, tc in kho:
        if d is None or d < ngay[0] or d > ngay[-1]:
            continue
        row = next(i for i, x in enumerate(ngay) if x >= d)
        cu = theo_hang.get(row)
        theo_hang[row] = (cu[0] if cu else d, (cu[1] if cu else True) and dem, (cu[2] if cu else False) or thieu,
                          (cu[3] if cu else False) or tc)
    return [Khe(row=r, ngay=theo_hang[r][0], dem_duoc=theo_hang[r][1], sau_co_thieu=theo_hang[r][2],
                thu_cap=theo_hang[r][1] and theo_hang[r][3]) for r in sorted(theo_hang)]


def giu_hang(t: int, khe: list[Khe]) -> tuple[bool, int | None]:
    """Quy tắc HAI LÁNG GIỀNG: giữ hàng `t` khi khe gần nhất ≤ t VÀ khe gần nhất ≥ t đều có và đều đếm được, và khi `t` nằm giữa hai
    khe khác nhau thì giữa chúng không có kỳ thiếu ngày. Trả (giữ, khoảng cách tới khe gần nhất)."""
    truoc = next((k for k in reversed(khe) if k.row <= t), None)
    sau = next((k for k in khe if k.row >= t), None)
    if truoc is None or sau is None or not truoc.dem_duoc or not sau.dem_duoc:
        return False, None
    if truoc is not sau and truoc.sau_co_thieu:
        return False, None
    return True, min(t - truoc.row, sau.row - t)


def _doan_lien_tiep(hang: list[int]) -> list[tuple[int, int]]:
    ra: list[tuple[int, int]] = []
    for h in sorted(hang):
        if ra and h == ra[-1][1] + 1:
            ra[-1] = (ra[-1][0], h)
        else:
            ra.append((h, h))
    return ra


def khoang_bo(n: int, khe: list[Khe]) -> list[tuple[int, int]]:
    """Các đoạn hàng liền nhau của bảng `n` hàng bị BỎ khỏi M4."""
    return _doan_lien_tiep([t for t in range(n) if not giu_hang(t, khe)[0]])


def m4_tap(hang, khe: list[Khe], ngay: list[str]) -> dict:
    """M4 cho một tập hàng (các lật, các lần đổi trạng thái, hay MỌI hàng của bảng làm nền): giữ/bỏ theo hai láng giềng,
    khoảng cách tới khe gần nhất, đếm trong ±1/±3/±5 hàng. Tỷ lệ chỉ in khi n_giu ≥ `NGUONG_LAT` (đọc ký trước)."""
    giu, bo = [], []
    for t in hang:
        ok, d = giu_hang(t, khe)
        (giu if ok else bo).append((t, d))
    so_trong = {str(k): sum(1 for _, d in giu if d <= k) for k in CUA_SO_M4}
    du = len(giu) >= NGUONG_LAT
    return {
        "n_giu": len(giu), "n_bo": len(bo),
        "khoang_bo": [{"tu_hang": a, "den_hang": b, "tu_ngay": ngay[a], "den_ngay": ngay[b]}
                      for a, b in _doan_lien_tiep([t for t, _ in bo])],
        "khoang_cach": [{"hang": t, "ngay": ngay[t], "d": d} for t, d in sorted(giu)],
        "so_trong": so_trong,
        "ty_le_trong": {k: v / len(giu) for k, v in so_trong.items()} if du else None,
        "cach_doc": "dem_va_liet_ke" if du else "chi_liet_ke",
    }


def _loc_cua_so(r: dict, ks) -> dict:
    ks = {str(k) for k in ks}
    ra = dict(r)
    ra["so_trong"] = {k: v for k, v in r["so_trong"].items() if k in ks}
    ra["ty_le_trong"] = None if r["ty_le_trong"] is None else {k: v for k, v in r["ty_le_trong"].items() if k in ks}
    return ra


# ═════════════════════════════ TRẠNG THÁI THEO HÀNG ═══════════════════════════════════════════
def gia_tri_tung_hang(doan, n: int) -> list[str]:
    """`gia_tri` (bốn giá trị) của trạng thái cặp ở từng hàng 0..n−1."""
    return [D.trang_thai_cap_tai(doan, t).gia_tri for t in range(n)]


def doi_trang_thai(gia_tri: list[str]) -> list[int]:
    """Các hàng t ≥ 1 mà `gia_tri` khác hàng t−1. Đổi `chieu`/`lead` mà `gia_tri` giữ nguyên KHÔNG tính."""
    return [t for t in range(1, len(gia_tri)) if gia_tri[t] != gia_tri[t - 1]]


def khoang_trang_thai(gia_tri: list[str], ngay: list[str]) -> list[dict]:
    ra: list[dict] = []
    for t, g in enumerate(gia_tri):
        if ra and ra[-1]["trang_thai"] == g:
            ra[-1].update(den_hang=t, den_ngay=ngay[t], so_hang=ra[-1]["so_hang"] + 1)
        else:
            ra.append({"trang_thai": g, "tu_hang": t, "den_hang": t, "tu_ngay": ngay[t], "den_ngay": ngay[t], "so_hang": 1})
    return ra


def chon_ba_lat(n: int) -> tuple[int, ...]:
    """Chỉ số của (tối đa) ba lật cho phần "kiểm tay": đầu, giữa (n // 2), cuối. CỐ ĐỊNH, không chọn sau khi thấy số."""
    if n <= 0:
        return ()
    return tuple(sorted({0, n // 2, n - 1}))


def bam_bang(df: pd.DataFrame) -> str:
    """SHA-256 của văn bản CSV chuẩn của bảng (dụng cụ không ghi CSV nào: đây là bản trong bộ nhớ)."""
    return hashlib.sha256(df.to_csv(index=False, lineterminator="\n").encode("utf-8")).hexdigest()


def _ngay_chuoi(df: pd.DataFrame) -> list[str]:
    return [pd.Timestamp(x).strftime("%Y-%m-%d") for x in df["time"]]


def _cach_doc(n: int) -> str:
    return "dem_va_liet_ke" if n >= NGUONG_LAT else "chi_liet_ke"


def _trung_vi(x: list) -> float | int | None:
    if not x:
        return None
    x = sorted(x)
    n = len(x)
    return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2


# ═════════════════════════════ ĐỌC MỘT CẶP ═══════════════════════════════════════════════════
@dataclass
class _Cap:
    ten: str
    a: str
    b: str
    cap: object            # chuoi_chi_so.CapDaCan
    ngay: list
    cs_a: object
    cs_b: object
    lat_a: tuple
    lat_b: tuple
    doan: dict
    gia_tri: dict
    bam_a: str
    bam_b: str


def _doc_cap(kq: dict, ten: str) -> _Cap:
    a, b = CAC_CAP[ten]
    cap = CC.can_theo_giao(kq[a], kq[b])
    ngay = _ngay_chuoi(cap.df_a)
    bam_a, bam_b = bam_bang(cap.df_a), bam_bang(cap.df_b)
    cs_a = C.doc_cau_truc(cap.df_a, la_chi_so=True)
    cs_b = C.doc_cau_truc(cap.df_b, la_chi_so=True)
    la, lb = D.lat_tu_cau_truc(cs_a), D.lat_tu_cau_truc(cs_b)
    doan = {w: D.ghep_cap(la, lb, w, ngay=ngay) for w in LUOI_W}
    gt = {w: gia_tri_tung_hang(doan[w], len(ngay)) for w in LUOI_W}
    return _Cap(ten, a, b, cap, ngay, cs_a, cs_b, la, lb, doan, gt, bam_a, bam_b)


def _lat_json(lat) -> list[dict]:
    return [{"k": x.k, "ngay_biet": x.ngay, "chieu": x.chieu} for x in lat]


def _m1(c: _Cap) -> dict:
    return {ten: {"n": len(lat), "cach_doc": _cach_doc(len(lat)), "lat": _lat_json(lat)}
            for ten, lat in ((c.a, c.lat_a), (c.b, c.lat_b))}


def _ten_lead(c: _Cap, lead: str) -> str:
    return {D.LEAD_A: c.a, D.LEAD_B: c.b}.get(lead, lead)


def _m2(c: _Cap) -> dict:
    du = min(len(c.lat_a), len(c.lat_b)) >= NGUONG_LAT
    ra = {}
    for w in LUOI_W:
        ds = c.doan[w]
        xn = [d for d in ds if d.ket_qua == D.XAC_NHAN]
        ra[TEN_W[w]] = {
            "n_doan": len(ds), "xac_nhan": len(xn),
            "khong_xac_nhan": sum(1 for d in ds if d.ket_qua == D.KHONG_XAC_NHAN),
            # QUYẾT ĐỊNH CỦA LEADER 28/11/2026: đoạn "trái chiều" (chieu None, tre 0) tính vào khong_xac_nhan như người dùng duyệt, nhưng
            # M2 tách thêm khong_xac_nhan theo `ly_do` và đếm riêng trái chiều trong `ben_kia_nguoc`; danh sách `tre` chỉ của xac_nhan.
            "khong_xac_nhan_theo_ly_do": {ly: sum(1 for d in ds if d.ket_qua == D.KHONG_XAC_NHAN and d.ly_do == ly)
                                           for ly in (D.HET_HAN, D.LEAD_DAO_CHIEU, D.BEN_KIA_NGUOC)},
            "trai_chieu": sum(1 for d in ds if d.chieu is None),
            "dang_cho": sum(1 for d in ds if d.ket_qua == D.DANG_CHO),
            "tre_xac_nhan": [d.tre for d in xn],
            "cach_doc": "dem_va_liet_ke" if du else "chi_liet_ke",
            "ty_le_xac_nhan": len(xn) / len(ds) if du and ds else None,
            "trung_vi_tre": _trung_vi([d.tre for d in xn]) if du else None,
            "doan": [{"lead": _ten_lead(c, d.lead), "chieu": d.chieu, "k_mo": d.k_mo, "ngay_mo": d.ngay_mo,
                      "ket_qua": d.ket_qua, "k_ket": d.k_ket, "ngay_ket": d.ngay_ket,
                      "tre": d.tre if d.ket_qua == D.XAC_NHAN else None, "ly_do": d.ly_do}
                     for d in ds]}
    return ra


def _m3(c: _Cap) -> dict:
    du = min(len(c.lat_a), len(c.lat_b)) >= NGUONG_LAT
    n = len(c.ngay)
    ra = {}
    for w in LUOI_W:
        gt = c.gia_tri[w]
        dem = {g: gt.count(g) for g in (D.XAC_NHAN, D.KHONG_XAC_NHAN, D.DANG_CHO, D.CHUA_DU)}
        doi = doi_trang_thai(gt)
        ra[TEN_W[w]] = {
            "so_hang": n, "n_doan": len(c.doan[w]), "cach_doc": "dem_va_liet_ke" if du else "chi_liet_ke",
            "so_hang_theo_trang_thai": dem if du else None,
            "ty_le_hang": {g: v / n for g, v in dem.items()} if du else None,
            "khoang": khoang_trang_thai(gt, c.ngay), "so_lan_doi": len(doi), "doi_o_hang": doi}
    return ra


def _ly_do_m4_rong(tom_tat: dict) -> str:
    return ("không có hàng nào của bảng mà cả hai khe kỳ rà soát láng giềng đều đếm được theo luật nguồn "
            f"(kỳ định kỳ: {tom_tat['tong']} tổng, {tom_tat['dem_duoc']} đếm được, {tom_tat['thieu_ngay']} không có ngày, "
            f"{tom_tat['khong_dem_theo_luat_nguon']} có ngày nhưng không đếm theo luật nguồn)")


def _m4(c: _Cap, khe: list[Khe], ky: dict) -> dict:
    n = len(c.ngay)
    nen = m4_tap(range(n), khe, c.ngay)
    tom_tat = tom_tat_khe(ky)
    so_tc = sum(1 for k in khe if k.dem_duoc and k.thu_cap)
    return {
        "khe": [{"hang": k.row, "ngay_hieu_luc": k.ngay, "dem_duoc": k.dem_duoc, "sau_co_thieu": k.sau_co_thieu, "thu_cap": k.thu_cap}
                for k in khe],
        "nguon_thu_cap": so_tc > 0, "so_khe_thu_cap": so_tc, "nhan_nguon": NHAN_NGUON_THU_CAP if so_tc > 0 else None,
        "tom_tat_khe": tom_tat,
        "khong_bao_duoc": _ly_do_m4_rong(tom_tat) if nen["n_giu"] == 0 else None,
        "mau_nen": nen,
        "lat": {ten: m4_tap([x.k for x in lat], khe, c.ngay) for ten, lat in ((c.a, c.lat_a), (c.b, c.lat_b))},
        "doi_trang_thai": {TEN_W[w]: m4_tap(doi_trang_thai(c.gia_tri[w]), khe, c.ngay) for w in LUOI_W}}


def _loc_m4(m4: dict, ks) -> dict:
    return {"khe": m4["khe"], "nguon_thu_cap": m4["nguon_thu_cap"], "so_khe_thu_cap": m4["so_khe_thu_cap"],
            "nhan_nguon": m4["nhan_nguon"], "tom_tat_khe": m4["tom_tat_khe"], "khong_bao_duoc": m4["khong_bao_duoc"],
            "mau_nen": _loc_cua_so(m4["mau_nen"], ks),
            "lat": {k: _loc_cua_so(v, ks) for k, v in m4["lat"].items()},
            "doi_trang_thai": {k: _loc_cua_so(v, ks) for k, v in m4["doi_trang_thai"].items()}}


# ═════════════════════════════ ĐỐI CHỨNG ═════════════════════════════════════════════════════
def _khong_kiem_duoc(ly: str) -> str:
    return f"không kiểm được: {ly}"


def _doi_chung_i(caps: dict) -> dict:
    c = caps[CAP_CHINH]
    loi, theo_w, tong = [], {}, 0
    if not c.lat_a:
        loi.append(_khong_kiem_duoc(f"{c.a} không có lật nào để tự ghép"))
    else:
        for w in LUOI_W:
            ds = D.ghep_cap(c.lat_a, c.lat_a, w, ngay=c.ngay)
            tot = len(ds) == len(c.lat_a) and all(d.ket_qua == D.XAC_NHAN and d.tre == 0 for d in ds)
            theo_w[TEN_W[w]] = {"so_doan": len(ds), "tat_ca_xac_nhan_tre_0": tot}
            tong += len(ds)
            if not tot:
                loi.append(f"w={TEN_W[w]}: {len(c.lat_a)} lật nhưng {len(ds)} đoạn, không phải mọi đoạn xac_nhan với tre 0")
    return {"dat": not loi, "so_doan": tong, "theo_w": theo_w, "loi": loi}


def _khoa_doan(d, doi_lead: bool) -> tuple:
    lead = {D.LEAD_A: D.LEAD_B, D.LEAD_B: D.LEAD_A}.get(d.lead, d.lead) if doi_lead else d.lead
    return (lead, d.chieu, d.k_mo, d.ket_qua, d.k_ket, d.tre, d.ly_do)


def _doi_chung_ii(caps: dict) -> dict:
    loi, so_sanh, tong = [], 0, 0
    c0 = caps[CAP_CHINH]
    if not c0.lat_a:
        loi.append(_khong_kiem_duoc(f"{c0.a} không có lật nào"))
    for c in caps.values():
        for w in LUOI_W:
            xuoi = D.ghep_cap(c.lat_a, c.lat_b, w, ngay=c.ngay)
            nguoc = D.ghep_cap(c.lat_b, c.lat_a, w, ngay=c.ngay)
            so_sanh += 1
            tong += len(xuoi) + len(nguoc)
            if [_khoa_doan(d, True) for d in xuoi] != [_khoa_doan(d, False) for d in nguoc]:
                loi.append(f"{c.ten} w={TEN_W[w]}: đổi A↔B ra đoạn khác (ngoài nhãn lead)")
    if tong == 0 and not loi:
        loi.append(_khong_kiem_duoc("không có đoạn nào ở cả hai chiều"))
    return {"dat": not loi, "so_so_sanh": so_sanh, "loi": loi}


def _doi_chung_iii(caps: dict) -> dict:
    """Bất biến khi cắt (đặc tả 3.4), KHÔNG dung sai: với MỌI hàng t, cắt bảng ĐÃ CĂN ở t, chạy lại phần 1 RỒI `ghep_cap`, phải ra
    đúng trạng thái như chạy đủ rồi đọc ở t, ở MỌI ô w. Phần 1 chạy lại trên từng đoạn đầu của bảng (O(n²)); không thu hẹp tập t."""
    loi, so_sanh, theo_cap, cache = [], 0, {}, {}

    def lat_tien_to(df, bam, t):
        khoa = (bam, t)
        if khoa not in cache:
            cache[khoa] = D.lat_tu_cau_truc(C.doc_cau_truc(df.iloc[:t + 1].reset_index(drop=True), la_chi_so=True))
        return cache[khoa]

    for c in caps.values():
        n = len(c.ngay)
        if n == 0:
            loi.append(_khong_kiem_duoc(f"{c.ten}: bảng rỗng, không có hàng t nào để cắt"))
            continue
        if not c.lat_a and not c.lat_b:
            loi.append(_khong_kiem_duoc(f"{c.ten}: không có lật nào ở cả hai chuỗi"))
        so_cap = 0
        for t in range(n):
            la = lat_tien_to(c.cap.df_a, c.bam_a, t)
            lb = lat_tien_to(c.cap.df_b, c.bam_b, t)
            for w in LUOI_W:
                cat = D.ghep_cap(la, lb, w, ngay=c.ngay[:t + 1])
                so_cap += 1
                if D.trang_thai_cap_tai(cat, t) != D.trang_thai_cap_tai(c.doan[w], t):
                    loi.append(f"{c.ten} w={TEN_W[w]} t={t}: cắt rồi chạy lại ra trạng thái khác chạy đủ rồi đọc ở t")
        so_sanh += so_cap
        theo_cap[c.ten] = {"so_t": n, "so_so_sanh": so_cap}
    return {"dat": not loi, "so_t": len(caps[CAP_CHINH].ngay), "so_so_sanh": so_sanh, "theo_cap": theo_cap, "loi": loi[:20]}


def _su_kien_lat(cs):
    return [e for e in cs.su_kien if e.cap == C.CAP_SWING and e.loai == C.CHOCH]


def _kiem_may_mot_lat(e, df: pd.DataFrame, ngay: list[str], ten: str) -> list[str]:
    """Phần MÁY của (iv): từ bảng giá một mình, kiểm một lật (SuKienPha CHOCH swing). Không dựng lại phần 1."""
    loi, k = [], e.chi_so_biet
    ma = f"{ten} lật ở hàng {k}"
    if e.chi_so_biet != e.chi_so_xay_ra or not 0 <= k < len(ngay) or e.ngay_biet != ngay[k]:
        return [f"{ma}: hàng/ngày biết không khớp bảng (ngay_biet {e.ngay_biet!r} so với {ngay[k] if 0 <= k < len(ngay) else None!r})"]
    dong = float(df["close"].iloc[k])
    if abs(dong - e.gia_dong) > 1e-9:
        loi.append(f"{ma}: gia_dong {e.gia_dong!r} không bằng close của bảng {dong!r}")
    p = e.pivot_bi_pha
    dinh = p.loai == C.DINH
    if not ((e.chieu == C.TANG and dinh) or (e.chieu == C.GIAM and p.loai == C.DAY)):
        loi.append(f"{ma}: chieu {e.chieu} không khớp loại mốc bị phá ({p.loai})")
    elif not ((dong - p.gia > DUNG_SAI_CHI_SO) if dinh else (p.gia - dong > DUNG_SAI_CHI_SO)):
        loi.append(f"{ma}: close {dong!r} không phá mốc {p.gia!r} quá {DUNG_SAI_CHI_SO} theo chieu {e.chieu}")
    if 0 <= p.chi_so_xay_ra < len(df):
        # Phần 1 chọn cực trị và mốc theo ĐÓNG CỬA (`_cuc_tri` so `.dong`; `Pivot.gia = c.dong`), không theo high/low.
        gia_bang = float(df["close"].iloc[p.chi_so_xay_ra])
        if abs(gia_bang - p.gia) > 1e-9:
            loi.append(f"{ma}: giá pivot {p.gia!r} không bằng close của bảng ở hàng {p.chi_so_xay_ra} ({gia_bang!r})")
    else:
        loi.append(f"{ma}: pivot ở hàng {p.chi_so_xay_ra} nằm ngoài bảng")
    return loi


def _doi_chung_iv(c: _Cap) -> dict:
    """Đối chứng (iv). Máy: kiểm MỌI lật của cả hai chuỗi bằng bảng giá. Người: ba lật CỐ ĐỊNH (đầu · giữa · cuối của chuỗi thứ nhất)
    được in kèm `close` quanh ngày biết để đọc tay; việc đọc ấy KHÔNG phải cổng mã (không mã hoá được) và kết quả chỉ vào STATE
    sau khi một NGƯỜI đã đọc và thấy khớp."""
    loi: list[str] = []
    ev_a, ev_b = _su_kien_lat(c.cs_a), _su_kien_lat(c.cs_b)
    for ten, ev, df in ((c.a, ev_a, c.cap.df_a), (c.b, ev_b, c.cap.df_b)):
        if not ev:
            loi.append(_khong_kiem_duoc(f"{ten} không có lật nào"))
        for e in ev:
            loi += _kiem_may_mot_lat(e, df, c.ngay, ten)
    kiem_tay = []
    for i in chon_ba_lat(len(c.lat_a)):
        lat = c.lat_a[i]
        quanh = [{"hang": h, "ngay": c.ngay[h], "close": float(c.cap.df_a["close"].iloc[h])}
                 for h in range(max(0, lat.k - 3), min(len(c.ngay), lat.k + 2))]
        kiem_tay.append({"chuoi": c.a, "lat": {"k": lat.k, "ngay_biet": lat.ngay, "chieu": lat.chieu}, "hang_quanh": quanh})
    ghi_chu = f"chỉ có {len(c.lat_a)} lật" if 0 < len(c.lat_a) < 3 else ""
    return {"dat": not loi, "nhan": "kiểm tay", "can_nguoi_doc_truoc_khi_vao_STATE": True,
            "so_lat_kiem_may": len(ev_a) + len(ev_b), "kiem_tay": kiem_tay, "ghi_chu": ghi_chu, "loi": loi}


def _bam_dau_vao(kq: dict, caps: dict) -> dict:
    ra = {ten: bam_bang(kq[ten].df) for ten in CHUOI}
    for c in caps.values():
        ra[f"{c.ten}:{c.a}"] = bam_bang(c.cap.df_a)
        ra[f"{c.ten}:{c.b}"] = bam_bang(c.cap.df_b)
    return ra


def _doi_chung_vi(vn30_vndirect, ib) -> dict:
    """(vi) = B2, CHỈ BÁO: lật VN30 từ iBoard và từ VNDirect đặt cạnh nhau trên các ngày chung. Không bao giờ chặn."""
    ra = {"dung_duoc": False, "ly_do": None, "so_hang_chung": 0, "khop": [], "chi_vndirect": [], "chi_iboard": []}
    if ib is None:
        ra["ly_do"] = "không có bảng iBoard được truyền vào (chạy thử)"
    elif ib.df is None:
        ra["ly_do"] = ib.thong_bao()
    else:
        chung = pd.Index(vn30_vndirect.df["time"]).intersection(pd.Index(ib.df["time"]))
        a = vn30_vndirect.df[vn30_vndirect.df["time"].isin(chung)].reset_index(drop=True)
        b = ib.df[ib.df["time"].isin(chung)].reset_index(drop=True)
        la = D.lat_tu_cau_truc(C.doc_cau_truc(a, la_chi_so=True))
        lb = D.lat_tu_cau_truc(C.doc_cau_truc(b, la_chi_so=True))
        ka = {(x.ngay, x.chieu) for x in la}
        kb = {(x.ngay, x.chieu) for x in lb}
        mot = lambda s: [{"ngay_biet": n, "chieu": ch} for n, ch in sorted(s)]  # noqa: E731
        ra.update(dung_duoc=True, so_hang_chung=len(chung), khop=mot(ka & kb), chi_vndirect=mot(ka - kb), chi_iboard=mot(kb - ka))
    return ra


# ═════════════════════════════ LÕI ĐO ════════════════════════════════════════════════════════
def kiem_ghim_nguon(kq: dict) -> None:
    """Cấu hình ghim: cả ba chuỗi từ VNDirect, đủ cửa sổ `TU_NGAY`. `chuoi_chi_so.lay_chuoi` rơi xuống iBoard/VPS khi VNDirect hỏng;
    lượt chính thức KHÔNG được đo trên nguồn khác (ĐO 39 *Cấu hình ghim*). Nổ `DuLieuKhongDung`."""
    loi = []
    for ten in CHUOI:
        r = kq[ten]
        if r.df is None:
            loi.append(r.thong_bao())
        elif r.nguon != "vndirect":
            loi.append(f"{ten}: nguồn {r.nguon}, không phải nguồn ghim vndirect")
        elif r.lich_su_ngan_hon:
            loi.append(f"{ten}: lịch sử ngắn hơn cửa sổ ghim (bắt đầu muộn hơn {CC.TU_NGAY})")
    if loi:
        raise DuLieuKhongDung("; ".join(loi))


def _ban_dau(kq: dict, caps: dict) -> dict:
    nguon = {}
    for ten in CHUOI:
        r = kq[ten]
        nguon[ten] = {"nguon": r.nguon, "ma": r.ma, "hang": len(r.df), "dau": _ngay_chuoi(r.df)[0], "cuoi": _ngay_chuoi(r.df)[-1],
                      "bam": bam_bang(r.df), "lich_su_ngan_hon": r.lich_su_ngan_hon, "bo_nen_cuoi_dang_do": r.bo_nen_cuoi_dang_do}
    cap = {c.ten: {"so_hang": c.cap.so_hang, "ngay_cuoi_chung": c.cap.ngay_cuoi_chung.isoformat(), "ghi_chu": c.cap.ghi_chu,
                   "thua": c.cap.thua, "bam_a": c.bam_a, "bam_b": c.bam_b} for c in caps.values()}
    return {"nguon": nguon, "cap": cap, "git": None}


def do_tren_bang(kq: dict, ky: dict, vn30_iboard=None) -> dict:
    """LÕI ĐO, dùng chung cho chạy thử và chạy chính thức. `kq`: {VN30, VNMidcap, VN100} -> `chuoi_chi_so.KetQuaChuoi`; `ky`: nội dung
    `docs/ngay-ra-soat-ro-hose.json`; `vn30_iboard`: VN30 từ iBoard cho (vi), hay None. Không mạng, không đĩa, không đồng hồ.
    Đối chứng (i)–(v) trượt hay không kiểm được -> nổ `DoiChungTruot` (người gọi KHÔNG ghi file)."""
    kiem_ky(ky)
    bam_truoc = _bam_dau_vao_truoc = {ten: bam_bang(kq[ten].df) for ten in CHUOI}
    caps = {ten: _doc_cap(kq, ten) for ten in CAC_CAP}
    chinh, doi = caps[CAP_CHINH], caps[CAP_DOI_CHUNG]
    khe = khe_hang(chinh.ngay, ky)
    m4 = _m4(chinh, khe, ky)
    vi = _doi_chung_vi(kq["VN30"], vn30_iboard)

    dc = {"i": _doi_chung_i(caps), "ii": _doi_chung_ii(caps), "iii": _doi_chung_iii(caps), "iv": _doi_chung_iv(chinh)}
    sau = _bam_dau_vao(kq, caps)
    truoc = dict(bam_truoc)
    for c in caps.values():
        truoc[f"{c.ten}:{c.a}"], truoc[f"{c.ten}:{c.b}"] = c.bam_a, c.bam_b
    loi_v = [f"{k}: băm đầu vào đổi trong lúc đo" for k in truoc if truoc[k] != sau.get(k)]
    dc["v"] = {"dat": not loi_v, "truoc": truoc, "sau": sau, "loi": loi_v}
    dc["vi"] = {"dat": True, "chi_bao": True}

    ket = {
        "do": SO_DO, "che_do": None, "lenh": LENH_CHINH_THUC,
        "ban_dau": _ban_dau(kq, caps),
        "da_khai": {
            "M1": {CAP_CHINH: _m1(chinh)},
            "M2": {CAP_CHINH: _m2(chinh)},
            "M3": {CAP_CHINH: _m3(chinh)},
            "M4": {CAP_CHINH: _loc_m4(m4, (3,))},
            "M5": {CAP_DOI_CHUNG: {"M1": _m1(doi), "M2": _m2(doi), "M3": _m3(doi)}}},
        "bao_kem": {"B1": {CAP_CHINH: _loc_m4(m4, (1, 5))}, "B2": vi, "B3": CC.dong_du_kien(kq)},
        "sau_khi_nhin": {"lat_vn30_hai_cap_giong_nhau": [_lat_json(chinh.lat_a), None][0] == _lat_json(doi.lat_a),
                         "ghi_chu": []},
        "doi_chung": dc,
    }
    that_bai = {ten: dc[ten]["loi"] for ten in ("i", "ii", "iii", "iv", "v") if not dc[ten]["dat"]}
    if that_bai:
        raise DoiChungTruot(ket, that_bai)
    return ket


# ═════════════════════════════ GHI VÀ IN ═════════════════════════════════════════════════════
def _json(ket: dict) -> str:
    return json.dumps(ket, ensure_ascii=False, indent=2) + "\n"


def chay_thu(kq: dict, ky: dict, duong_ra, vn30_iboard=None) -> dict:
    """Chạy khô: bảng do người gọi truyền vào, ghi CHỈ vào `duong_ra`. TỪ CHỐI đường chính thức (`DUONG_KET_QUA`), kể cả viết vòng."""
    ra = Path(duong_ra).resolve()
    if ra == Path(DUONG_KET_QUA).resolve():
        raise ValueError(f"chạy thử KHÔNG được ghi đường chính thức {TEN_KET_QUA}")
    ket = do_tren_bang(kq, ky, vn30_iboard=vn30_iboard)
    ket["che_do"] = "thu"
    ra.parent.mkdir(parents=True, exist_ok=True)
    va_an_toan.ghi(ra, _json(ket))
    return ket


def http_chi_nguon(http, nguon):
    """Bọc `http` để CHỈ cho qua URL của `nguon` (đối chứng (vi) ép dùng iBoard mà không sửa `chuoi_chi_so`). URL nguồn khác:
    lỗi CỨNG `NguonGiaLoi` (không phải lỗi tạm nên không bị thử lại), `http` thật không được gọi."""
    tien_to = nguon.url("chi_so", "X", 0, 0).split("?")[0]
    # `http=None` = "dùng mạng thật": cùng đường lui `nguon_gia_cong_khai.lay_ohlcv` dùng (`http or _http_json`). Thiếu dòng này,
    # `chay_chinh_thuc` ngoài pytest nổ `TypeError: 'NoneType' object is not callable` (BƯỚC 314, lượt chạy 02/12/2026).
    http = ng._http_json if http is None else http

    def bao(url, accept="*/*"):
        if not url.startswith(tien_to):
            raise ng.NguonGiaLoi(f"đối chứng (vi) chỉ dùng {nguon.ten}; bỏ qua {url.split('?')[0]}")
        return http(url, accept)
    return bao


def _doc_ky() -> dict:
    return json.loads(DUONG_NGAY_RA_SOAT.read_text(encoding="utf-8"))


def chay_chinh_thuc(*, git=git_that, http=None, bay_gio=None, ky=None, van_ban_cay=None, ton_tai_cay=None, nghi=None,
                    ngu=None) -> dict:
    """LƯỢT CHÍNH THỨC: cửa -> kéo ba chuỗi (VNDirect) và VN30 iBoard -> ghim nguồn -> lõi đo -> ghi MỘT file. Dưới pytest từ chối
    dùng `git`/`http` thật (test luôn tiêm cả hai)."""
    if "pytest" in sys.modules and (git is git_that or http is None):
        raise CongTu(["chay chinh thuc duoi pytest phai tiem ca git va http gia (khong dung git hay mang that)"])
    phep = kiem_cong(git=git, van_ban_cay=van_ban_cay, ton_tai_cay=ton_tai_cay)
    bay_gio = data_quality.now_vn() if bay_gio is None else bay_gio
    den = bay_gio.date()
    kq = CC.lay_ba_chuoi(den, bay_gio, http=http, ngu=ngu, nghi=nghi, dong_ho=None)
    kiem_ghim_nguon(kq)
    iboard = CC.lay_chuoi("VN30", den, bay_gio, http=http_chi_nguon(http, ng.NGUON_IBOARD), ngu=ngu, nghi=nghi)
    ket = do_tren_bang(kq, _doc_ky() if ky is None else ky, vn30_iboard=iboard)
    ket["che_do"] = "chinh_thuc"
    ket["ban_dau"]["git"] = {"head": phep.head, "origin_main": phep.goc_main}
    duong = Path(DUONG_KET_QUA)
    if duong.exists():
        raise CongTu([f"{TEN_KET_QUA} da co o cay lam viec (mot lan, khong chay lai)"])
    duong.parent.mkdir(parents=True, exist_ok=True)
    va_an_toan.ghi(duong, _json(ket))
    return ket


def _tom_cap(ten: str, m: dict) -> list[str]:
    ra = []
    for chuoi, v in m.items():
        ra.append(f"  - {chuoi}: {v['n']} lật ({v['cach_doc']}): " +
                  (", ".join(f"{x['ngay_biet']} {x['chieu']}" for x in v["lat"]) or "không có"))
    return ra


def _nhan_nguon_m4(m4: dict) -> str:
    """Nhãn của M4/B1 khi có khe đếm được mà ngày lấy từ bài báo (BƯỚC 310); rỗng khi không có."""
    if not m4["nguon_thu_cap"]:
        return ""
    return (f" [{m4['nhan_nguon']}: ngày đổi rổ của {m4['so_khe_thu_cap']} khe lấy từ bài báo đưa tin kết quả, "
            "không phải thông báo của HOSE]")


def _dong_m4(ten: str, r: dict) -> str:
    kc = ", ".join(f"{x['ngay']} (d={x['d']})" for x in r["khoang_cach"]) or "không có"
    bo = "; ".join(f"{x['tu_ngay']}→{x['den_ngay']}" for x in r["khoang_bo"]) or "không có"
    ty = "không in tỷ lệ (n < 5)" if r["ty_le_trong"] is None else ", ".join(f"±{k}: {v:.4f}" for k, v in r["ty_le_trong"].items())
    return (f"  - {ten}: giữ {r['n_giu']}, BỎ {r['n_bo']} (phần mẫu bỏ: {bo}); đếm trong cửa sổ {r['so_trong']}; {ty}; "
            f"khoảng cách: {kc}")


def ve_ba_khoi(ket: dict) -> str:
    """Ba khối của STATE theo BƯỚC 299 (`### Đã khai` · `### Báo kèm` · `### Sau khi nhìn`), dựng CHỈ từ dict kết quả (một hàm)."""
    dk, bk, sk = ket["da_khai"], ket["bao_kem"], ket["sau_khi_nhin"]
    d = ["### Đã khai (M1, M2, M3, M4, M5)"]
    d.append(f"- **M1** số lật mỗi chuỗi (CHoCH cấp swing, ATR (2, 4), `la_chi_so=True`) và từng lật, cặp {CAP_CHINH}:")
    d += _tom_cap(CAP_CHINH, dk["M1"][CAP_CHINH])
    d.append(f"- **M2** đoạn ở từng `w`, cặp {CAP_CHINH}:")
    for w, v in dk["M2"][CAP_CHINH].items():
        ly = v["khong_xac_nhan_theo_ly_do"]
        d.append(f"  - w={w}: {v['n_doan']} đoạn (xac_nhan {v['xac_nhan']}, khong_xac_nhan {v['khong_xac_nhan']} = het_han {ly['het_han']} · "
                 f"lead_dao_chieu {ly['lead_dao_chieu']} · ben_kia_nguoc {ly['ben_kia_nguoc']} trong đó trái chiều {v['trai_chieu']}, "
                 f"dang_cho {v['dang_cho']}); cách đọc {v['cach_doc']}; trễ của xac_nhan {v['tre_xac_nhan']}; "
                 f"tỷ lệ xác nhận {v['ty_le_xac_nhan']}; trung vị trễ {v['trung_vi_tre']}")
        for x in v["doan"]:
            chieu = "trái chiều" if x["chieu"] is None else x["chieu"]
            them = f"trễ {x['tre']}" if x["ket_qua"] == D.XAC_NHAN else f"lý do {x['ly_do']}"
            d.append(f"    - {x['lead']} {chieu} mở {x['ngay_mo']} → {x['ket_qua']} {x['ngay_ket']} ({them})")
    d.append(f"- **M3** hàng theo trạng thái ở từng `w`, cặp {CAP_CHINH}:")
    for w, v in dk["M3"][CAP_CHINH].items():
        d.append(f"  - w={w}: {v['so_hang']} hàng, {v['n_doan']} đoạn, {v['so_lan_doi']} lần đổi trạng thái (hàng {v['doi_o_hang']}); "
                 f"cách đọc {v['cach_doc']}")
        if v["ty_le_hang"] is None:
            for x in v["khoang"]:
                d.append(f"    - {x['trang_thai']}: hàng {x['tu_hang']}–{x['den_hang']} ({x['tu_ngay']}→{x['den_ngay']}), {x['so_hang']} hàng")
        else:
            d.append("    - tỷ lệ hàng: " + ", ".join(f"{g} {p:.4f}" for g, p in v["ty_le_hang"].items()) + f" (bên cạnh {v['n_doan']} đoạn)")
    m4 = dk["M4"][CAP_CHINH]
    if m4["khong_bao_duoc"]:
        d.append(f"- **M4** — không báo được vì {m4['khong_bao_duoc']}")
    else:
        d.append(f"- **M4** dồn quanh ngày đổi rổ ở cửa sổ ±3 hàng, cặp {CAP_CHINH}{_nhan_nguon_m4(m4)}; khe trong bảng: "
                 + (", ".join(f"{k['ngay_hieu_luc']}{'' if k['dem_duoc'] else ' (KHÔNG đếm)'}{' (còn kỳ thiếu ngày sau)' if k['sau_co_thieu'] else ''}"
                              for k in m4["khe"]) or "không có"))
        d.append(_dong_m4("nền (mọi hàng)", m4["mau_nen"]))
        for ten, r in m4["lat"].items():
            d.append(_dong_m4(f"lật {ten}", r))
        for w, r in m4["doi_trang_thai"].items():
            d.append(_dong_m4(f"đổi trạng thái w={w}", r))
    m5 = dk["M5"][CAP_DOI_CHUNG]
    d.append(f"- **M5** cặp {CAP_DOI_CHUNG} (M1 · M2 · M3, đặt cạnh, không so bằng phép nào):")
    d += _tom_cap(CAP_DOI_CHUNG, m5["M1"])
    for w, v in m5["M2"].items():
        d.append(f"  - M2 w={w}: {v['n_doan']} đoạn, xac_nhan {v['xac_nhan']}, khong_xac_nhan {v['khong_xac_nhan']}, dang_cho {v['dang_cho']}")
    for w, v in m5["M3"].items():
        d.append(f"  - M3 w={w}: {v['so_lan_doi']} lần đổi; cách đọc {v['cach_doc']}")
    b = ["### Báo kèm (B1, B2, B3)"]
    b1 = bk["B1"][CAP_CHINH]
    if b1["khong_bao_duoc"]:
        b.append(f"- **B1** — không báo được vì M4 không báo được: {b1['khong_bao_duoc']}")
    else:
        b.append(f"- **B1** M4 ở ±1 và ±5 hàng, cặp {CAP_CHINH}{_nhan_nguon_m4(b1)}:")
        b.append(_dong_m4("nền", b1["mau_nen"]))
        for ten, r in b1["lat"].items():
            b.append(_dong_m4(f"lật {ten}", r))
    b2 = bk["B2"]
    b.append("- **B2** lật VN30 từ iBoard và từ VNDirect đặt cạnh nhau: " + (
        f"{b2['so_hang_chung']} hàng chung; khớp {len(b2['khop'])}, chỉ VNDirect {len(b2['chi_vndirect'])}, chỉ iBoard {len(b2['chi_iboard'])}"
        if b2["dung_duoc"] else f"không dùng được: {b2['ly_do']}"))
    for x in b2["chi_vndirect"]:
        b.append(f"  - chỉ VNDirect: {x['ngay_biet']} {x['chieu']}")
    for x in b2["chi_iboard"]:
        b.append(f"  - chỉ iBoard: {x['ngay_biet']} {x['chieu']}")
    b.append("- **B3** dữ kiện của dữ liệu lúc chạy:")
    b += [f"  - {x}" for x in bk["B3"]]
    dc = ket["doi_chung"]
    s = ["### Sau khi nhìn"]
    s.append("- đối chứng (i)–(v): " + ", ".join(f"({k}) {'đạt' if dc[k]['dat'] else 'TRƯỢT'}" for k in ("i", "ii", "iii", "iv", "v")))
    iv = dc["iv"]
    s.append(f"- (iv) máy kiểm {iv['so_lat_kiem_may']} lật; phần kiểm tay (CẦN MỘT NGƯỜI đọc và thấy khớp TRƯỚC KHI vào STATE) {iv['ghi_chu']}:")
    for x in iv["kiem_tay"]:
        s.append(f"  - {x['chuoi']} lật hàng {x['lat']['k']} ({x['lat']['ngay_biet']}, {x['lat']['chieu']}): " +
                 "; ".join(f"{r['ngay']} close {r['close']}" for r in x["hang_quanh"]))
    s.append(f"- lật VN30 ở hai cặp giống nhau: {sk['lat_vn30_hai_cap_giong_nhau']}")
    return "\n".join(d + b + s) + "\n"


# ═════════════════════════════ DÒNG LỆNH ═════════════════════════════════════════════════════
def main(argv: list[str] | None = None, **kw) -> int:
    """`kw` (git, http, bay_gio, ky, van_ban_cay, ton_tai_cay, nghi, ngu) chỉ để test tiêm; dòng lệnh thật không đưa gì."""
    p = argparse.ArgumentParser(prog=TEN_DUNG_CU, add_help=True)
    nhom = p.add_mutually_exclusive_group(required=True)
    nhom.add_argument("--chinh-thuc", action="store_true", help="lượt chạy chính thức (qua cửa)")
    nhom.add_argument("--kiem-cua", action="store_true", help="chỉ đọc cửa, không kéo dữ liệu")
    try:
        a = p.parse_args(argv)
    except SystemExit as e:
        return THOAT_OK if e.code in (0, None) else THOAT_DOI_SO
    try:
        if a.kiem_cua:
            git = kw.get("git", git_that)
            if "pytest" in sys.modules and git is git_that:
                raise CongTu(["kiem cua duoi pytest phai tiem git gia"])
            kiem_cong(git=git, van_ban_cay=kw.get("van_ban_cay"), ton_tai_cay=kw.get("ton_tai_cay"))
            print(f"CỬA MỞ (ĐO {SO_DO}): đủ sáu điều. Lệnh chính thức: {LENH_CHINH_THUC}")
            return THOAT_OK
        ket = chay_chinh_thuc(**kw)
    except CongTu as e:
        print(f"CỬA TỪ CHỐI (ĐO {SO_DO}) — không kéo dòng dữ liệu nào:", file=sys.stderr)
        for ly in e.ly_do:
            print(f"  - {ly}", file=sys.stderr)
        return THOAT_CUA
    except DoiChungTruot as e:
        print(f"ĐỐI CHỨNG TRƯỢT (ĐO {SO_DO}) — KHÔNG ghi file kết quả:", file=sys.stderr)
        for ten, ly in e.that_bai.items():
            for x in ly:
                print(f"  - ({ten}) {x}", file=sys.stderr)
        return THOAT_DOI_CHUNG
    except DuLieuKhongDung as e:
        print(f"DỮ LIỆU KHÔNG DÙNG ĐƯỢC (ĐO {SO_DO}) — KHÔNG ghi file kết quả: {e}", file=sys.stderr)
        return THOAT_DU_LIEU
    print(ve_ba_khoi(ket))
    print(f"Đã ghi {TEN_KET_QUA}. KHÔNG vào STATE trước khi một người đọc phần kiểm tay (iv) và thấy khớp.")
    return THOAT_OK


if __name__ == "__main__":
    sys.exit(main())
