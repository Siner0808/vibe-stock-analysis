"""Lịch sự kiện quyền của MỘT mã: ngày giao dịch không hưởng quyền (GDKHQ) sắp tới (BƯỚC 339, mốc D1).

CHỈ ĐỂ HIỆN. Không vào điểm, lệnh ảo, backtest hay phép đo: chỉ `app.py` được nhập module
này (gác AST ở `tests/test_lich_su_kien.py`).

NGUỒN — MỘT nguồn, không trộn: điểm cuối công khai `v4/events` của VNDirect, không khoá, không
đăng nhập, User-Agent là tên dự án (`nguon_gia_cong_khai.USER_AGENT`). `effectiveDate` của nó là
ngày GDKHQ (khớp ba sự kiện đã biết từ nơi khác: HDB 09/10/2026, TCB 29/10/2026, BID 08/12/2026,
leader đo 22/12/2026). Đây là API riêng của web công ty chứng khoán, có thể đổi hoặc chặn bất cứ
lúc nào; khi đó dòng trên app nói "chưa đọc được", không bao giờ nói "không có sự kiện".

BỐN LOẠI làm đổi giá (người dùng chốt 22/12/2026): cổ tức tiền (`DIVIDEND`), cổ tức cổ phiếu
(`STOCKDIV`), cổ phiếu thưởng (`KINDDIV`), quyền mua (`ISSUE`). Loại khác bị bỏ qua có chủ đích.

VÌ SAO QUYỀN MUA NÓI "CÓ THỂ": quy chế giao dịch HOSE (QĐ 352/QĐ-SGDHCM, Điều 10; đọc ở BƯỚC
274) KHÔNG điều chỉnh giá tham chiếu khi giá phát hành không thấp hơn giá đóng cửa. Quy tắc ấy
đọc cho HOSE; HNX và UPCoM dùng cùng câu vì câu nói "có thể".

LUẬT
  1. Không bịa: thiếu số tiền, tỷ lệ hay giá thì nói nguồn chưa ghi.
  2. Một dòng không đọc được (thiếu ngày, sai kiểu, mã khác, danh sách bị cắt) làm CẢ dòng chữ
     thành trạng thái lỗi. Không bao giờ lặng lẽ bỏ một dòng.
  3. Lỗi không bao giờ trông giống "chưa có sự kiện".

Không đọc/ghi đĩa, không đọc khoá. `requests` chỉ nhập bên trong hàm gọi mạng.
"""
from __future__ import annotations

import math
import re
import time
from dataclasses import dataclass
from datetime import date
from itertools import groupby

import lich_giao_dich as _lgd
from nguon_gia_cong_khai import USER_AGENT

NGUON = "VNDirect"
URL = "https://api-finfo.vndirect.com.vn/v4/events"
LOAI = ("DIVIDEND", "STOCKDIV", "KINDDIV", "ISSUE")     # cũng là thứ tự hiện trong một ngày
CO_TRANG = 100
TIMEOUT_GIAY = 4                    # cho mỗi lần kết nối/đọc của `requests`
SO_LAN_THU = 2                      # 1 lần đầu + 1 lần thử lại
NGHI_GIUA_LAN_THU_GIAY = 0.5
TTL_DUOC_GIAY = 3600                # app đệm kết quả ĐỌC ĐƯỢC
TTL_LOI_GIAY = 300                  # app đệm trạng thái LỖI, ngắn hơn
MA_HOP_LE = re.compile(r"[A-Z0-9]{3,10}")
_NGAY = re.compile(r"\d{4}-\d{2}-\d{2}")

SAI_DANG = "phản hồi không đúng dạng"
MA_SAI_DANG = "mã không đúng dạng"

CO = "CO"
KHONG_CO = "KHONG_CO"
LOI = "LOI"

CAU_GIAM = "Giá sẽ giảm kỹ thuật vào ngày này."
CAU_GIAM_HOM_NAY = "Giá giảm kỹ thuật trong hôm nay."
CAU_QUYEN_MUA = ("Giá tham chiếu có thể được điều chỉnh giảm: quyền mua chỉ điều chỉnh "
                 "khi giá phát hành thấp hơn giá thị trường.")


class LichSuKienLoi(RuntimeError):
    """Không đọc được lịch. Thông điệp là LÝ DO NGẮN hiện lên app."""


class _LoiTam(LichSuKienLoi):
    """Đáng thử lại."""


@dataclass(frozen=True)
class SuKien:
    ngay: str                       # YYYY-MM-DD, ngày GDKHQ
    loai: str                       # một trong `LOAI`
    so_tien: float | None = None    # đ/cp, cổ tức tiền
    ty_le: float | None = None      # số cổ phiếu trên 100 cổ phiếu đang giữ
    gia: float | None = None        # đ/cp, giá phát hành quyền mua


@dataclass(frozen=True)
class KetQua:
    trang_thai: str                 # CO | KHONG_CO | LOI
    su_kien: tuple = ()
    ly_do: str = ""


# ──────────────────────────── Phân tích (hàm thuần) ────────────────────────────

def _ngay_iso(x) -> str:
    if not isinstance(x, str) or not _NGAY.fullmatch(x):
        raise LichSuKienLoi(SAI_DANG)
    try:
        date.fromisoformat(x)
    except ValueError as e:
        raise LichSuKienLoi(SAI_DANG) from e
    return x


def _so_duong(x) -> float | None:
    """Số dương của nguồn. Vắng hoặc 0 = nguồn chưa ghi; kiểu lạ hay số âm = không đọc được."""
    if x is None:
        return None
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0:
        raise LichSuKienLoi(SAI_DANG)
    return float(x) if x > 0 else None


def phan_tich(du_lieu, ma: str, hom_nay: str) -> tuple[SuKien, ...]:
    """Phản hồi thô -> sự kiện làm đổi giá từ `hom_nay` trở đi, ngày gần trước.

    Ném `LichSuKienLoi` khi BẤT KỲ dòng nào không đọc được hoặc danh sách bị cắt.
    """
    hom_nay = _ngay_iso(hom_nay)
    if not isinstance(du_lieu, dict) or not isinstance(du_lieu.get("data"), list):
        raise LichSuKienLoi(SAI_DANG)
    cac_dong = du_lieu["data"]
    tong = du_lieu.get("totalElements")
    if isinstance(tong, int) and tong > len(cac_dong):
        raise LichSuKienLoi(SAI_DANG)
    ra = []
    for d in cac_dong:
        if not isinstance(d, dict) or d.get("code") != ma:
            raise LichSuKienLoi(SAI_DANG)
        loai = d.get("type")
        if not isinstance(loai, str) or not loai:
            raise LichSuKienLoi(SAI_DANG)
        if loai not in LOAI:
            continue
        ngay = _ngay_iso(d.get("effectiveDate"))
        if ngay < hom_nay:
            continue
        ra.append(SuKien(
            ngay=ngay,
            loai=loai,
            so_tien=_so_duong(d.get("dividend")) if loai == "DIVIDEND" else None,
            ty_le=_so_duong(d.get("ratio")) if loai != "DIVIDEND" else None,
            gia=_so_duong(d.get("price")) if loai == "ISSUE" else None,
        ))
    ra.sort(key=lambda s: (s.ngay, LOAI.index(s.loai)))
    return tuple(ra)


# ──────────────────────────── Mạng ────────────────────────────

def _goi_mot_lan(tham_so: dict):
    import requests                       # bên trong hàm: module nhập được khi chưa có `requests`
    try:
        r = requests.get(URL, params=tham_so, timeout=TIMEOUT_GIAY,
                         headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    except requests.exceptions.RequestException as e:
        raise _LoiTam(type(e).__name__) from e
    if r.status_code == 429 or r.status_code >= 500:
        raise _LoiTam(f"HTTP {r.status_code}")
    if r.status_code != 200:
        raise LichSuKienLoi(f"HTTP {r.status_code}")
    try:
        return r.json()
    except ValueError as e:
        raise LichSuKienLoi(SAI_DANG) from e


def lay(ma: str, hom_nay: str, *, http=None, ngu=None) -> KetQua:
    """Đọc lịch của `ma` từ `hom_nay`. Trả `CO` hoặc `KHONG_CO`; hỏng thì NÉM `LichSuKienLoi`.

    Ném (không trả trạng thái lỗi) để lớp đệm của app không giữ một lỗi lâu như một kết quả.
    """
    if not MA_HOP_LE.fullmatch(ma):
        raise LichSuKienLoi(MA_SAI_DANG)
    http = http or _goi_mot_lan
    ngu = ngu or time.sleep
    tham_so = {
        "q": f"locale:VN~code:{ma}~type:{','.join(LOAI)}~effectiveDate:gte:{_ngay_iso(hom_nay)}",
        "sort": "effectiveDate:asc",
        "size": CO_TRANG,
    }
    for lan in range(SO_LAN_THU):
        try:
            du_lieu = http(tham_so)
            break
        except _LoiTam as e:
            if lan == SO_LAN_THU - 1:
                raise LichSuKienLoi(f"{e} sau {SO_LAN_THU} lần thử") from e
            ngu(NGHI_GIUA_LAN_THU_GIAY)
    su_kien = phan_tich(du_lieu, ma, hom_nay)
    return KetQua(CO if su_kien else KHONG_CO, su_kien)


def ket_qua_loi(e: BaseException) -> KetQua:
    ly_do = str(e) if isinstance(e, LichSuKienLoi) else type(e).__name__
    return KetQua(LOI, ly_do=ly_do)


# ──────────────────────────── Chữ hiện trên app (hàm thuần) ────────────────────────────

def _so(x: float) -> str:
    return f"{x:,.4f}".rstrip("0").rstrip(".")


def _ngay_vn(ngay: str) -> str:
    return date.fromisoformat(ngay).strftime("%d/%m/%Y")


def _mo_ta(s: SuKien) -> str:
    if s.loai == "DIVIDEND":
        if s.so_tien is None:
            return "cổ tức tiền (nguồn chưa ghi số tiền)"
        return f"cổ tức tiền {_so(s.so_tien)} đ/cp"
    if s.loai == "ISSUE":
        if s.ty_le is None and s.gia is None:
            return "quyền mua (nguồn chưa ghi tỷ lệ và giá)"
        if s.ty_le is None:
            return f"quyền mua (nguồn chưa ghi tỷ lệ), giá {_so(s.gia)} đ/cp"
        if s.gia is None:
            return f"quyền mua tỷ lệ 100:{_so(s.ty_le)} (nguồn chưa ghi giá)"
        return f"quyền mua tỷ lệ 100:{_so(s.ty_le)}, giá {_so(s.gia)} đ/cp"
    ten = "cổ tức cổ phiếu" if s.loai == "STOCKDIV" else "cổ phiếu thưởng"
    if s.ty_le is None:
        return f"{ten} (nguồn chưa ghi tỷ lệ)"
    return f"{ten} tỷ lệ 100:{_so(s.ty_le)}"


def _con_phien(hom_nay: str, ngay: str) -> str:
    """Chuỗi rỗng khi lịch của repo không nói được: ngày ngoài bảng hoặc không phải phiên."""
    if _lgd.co_phien(ngay) is not True:
        return ""
    so_phien = _lgd.so_phien_giua(hom_nay, ngay)
    return "" if so_phien is None else f" (còn {so_phien} phiên)"


def dong_chu(ma: str, kq: KetQua, hom_nay: str) -> str:
    """Một dòng chữ thuần cho app (chưa escape HTML)."""
    if kq.trang_thai == LOI:
        return f"📅 Chưa đọc được lịch sự kiện của {ma} từ {NGUON}: {kq.ly_do}."
    if kq.trang_thai == KHONG_CO:
        return ("📅 Chưa có sự kiện nào làm đổi giá (cổ tức, cổ phiếu thưởng, quyền mua) "
                f"được công bố cho {ma} (nguồn: {NGUON}).")
    theo_ngay = [(n, list(g)) for n, g in groupby(kq.su_kien, key=lambda s: s.ngay)]
    ngay, nhom = theo_ngay[0]
    viec = " + ".join(_mo_ta(s) for s in nhom)
    hom = ngay == hom_nay
    if all(s.loai == "ISSUE" for s in nhom):
        cau = CAU_QUYEN_MUA
    else:
        cau = CAU_GIAM_HOM_NAY if hom else CAU_GIAM
    dau = (f"Hôm nay ({_ngay_vn(ngay)})" if hom
           else f"{_ngay_vn(ngay)}{_con_phien(hom_nay, ngay)}")
    chu = f"📅 {dau}: ngày không hưởng quyền, {viec}. {cau}"
    sau = [f"{_ngay_vn(n)}{_con_phien(hom_nay, n)} — {' + '.join(_mo_ta(s) for s in g)}"
           for n, g in theo_ngay[1:]]
    if sau:
        chu += f" Sau đó: {'; '.join(sau)}."
    return chu
