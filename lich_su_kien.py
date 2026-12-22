"""Lịch sự kiện của mã: ngày giao dịch không hưởng quyền (GDKHQ) sắp tới (BƯỚC 339 và 340) và cổ phiếu
mới về sàn (BƯỚC 342), mốc D1.

CHỈ ĐỂ HIỆN. Không vào điểm, lệnh ảo, backtest hay phép đo: chỉ `app.py` (dòng của MỘT mã đang
xem) và `tools/gui_ban_tin_telegram.py` (khối trong bản tin, MỘT lượt đọc cho cả rổ; BƯỚC 340)
được nhập module này (gác AST ở `tests/test_lich_su_kien.py`).

NGUỒN — MỘT nguồn, không trộn: điểm cuối công khai `v4/events` của VNDirect, không khoá, không
đăng nhập, User-Agent là tên dự án (`nguon_gia_cong_khai.USER_AGENT`). `effectiveDate` của nó là
ngày GDKHQ (khớp ba sự kiện đã biết từ nơi khác: HDB 09/10/2026, TCB 29/10/2026, BID 08/12/2026,
leader đo 22/12/2026). Đây là API riêng của web công ty chứng khoán, có thể đổi hoặc chặn bất cứ
lúc nào; khi đó chữ hiện ra nói "chưa đọc được", không bao giờ nói "không có sự kiện".

BỐN LOẠI làm đổi giá (người dùng chốt 22/12/2026): cổ tức tiền (`DIVIDEND`), cổ tức cổ phiếu
(`STOCKDIV`), cổ phiếu thưởng (`KINDDIV`), quyền mua (`ISSUE`). Loại khác bị bỏ qua có chủ đích.

VÌ SAO QUYỀN MUA NÓI "CÓ THỂ": quy chế giao dịch HOSE (QĐ 352/QĐ-SGDHCM, Điều 10; đọc ở BƯỚC
274) KHÔNG điều chỉnh giá tham chiếu khi giá phát hành không thấp hơn giá đóng cửa. Quy tắc ấy
đọc cho HOSE; HNX và UPCoM dùng cùng câu vì câu nói "có thể".

LUẬT
  1. Không bịa: thiếu số tiền, tỷ lệ hay giá thì nói nguồn chưa ghi.
  2. Một dòng không đọc được (thiếu ngày, sai kiểu, mã không hỏi, danh sách bị cắt) làm CẢ dòng
     chữ (hay CẢ khối) thành trạng thái lỗi. Không bao giờ lặng lẽ bỏ một dòng.
  3. Lỗi không bao giờ trông giống "chưa có sự kiện".

CỔ PHIẾU MỚI VỀ SÀN (📦, BƯỚC 342): loại `LISTED` ("GD bổ sung"), `effectiveDate` là PHIÊN GIAO DỊCH
ĐẦU TIÊN của số cổ phiếu thêm (đối chiếu CTG 30/01/2026, HPG 15/07/2026, VHM 09/09/2026 với nguồn khác;
CTG: hiệu lực niêm yết 20/01, giao dịch 30/01; cổ phiếu hết hạn chế: DXG 28/12/2026, thông báo HOSE
1203/TB-SGDHCM). Hỏi bằng yêu cầu RIÊNG, chặn cả hai đầu ngày, nên một
dòng `LISTED` hỏng không đụng tới dòng 📅. Các đợt cùng ngày được CỘNG; dòng số ÂM (giảm cổ phiếu) bỏ
trước khi cộng; `numberOfShares` vắng, 0 hay không phải số hữu hạn là dòng không đọc được. Chữ chỉ nói
NGÀY và SỐ: dự án chưa đo tác động giá. Không có đợt nào thì app không vẽ dòng, nên LỖI phải có chữ.

Không đọc/ghi đĩa, không đọc khoá. `requests` chỉ nhập bên trong hàm gọi mạng.
"""
from __future__ import annotations

import math
import re
import time
from dataclasses import dataclass
from datetime import date, timedelta
from itertools import groupby

import lich_giao_dich as _lgd
from nguon_gia_cong_khai import USER_AGENT

NGUON = "VNDirect"
URL = "https://api-finfo.vndirect.com.vn/v4/events"
LOAI = ("DIVIDEND", "STOCKDIV", "KINDDIV", "ISSUE")     # cũng là thứ tự hiện trong một ngày
LOAI_CP_MOI = "LISTED"                                  # "GD bổ sung": cổ phiếu thêm được giao dịch
CO_TRANG = 100
TIMEOUT_GIAY = 4                    # cho mỗi lần kết nối/đọc của `requests`
SO_LAN_THU = 2                      # 1 lần đầu + 1 lần thử lại
NGHI_GIUA_LAN_THU_GIAY = 0.5
TTL_DUOC_GIAY = 3600                # app đệm kết quả ĐỌC ĐƯỢC
TTL_LOI_GIAY = 300                  # app đệm trạng thái LỖI, ngắn hơn
SO_PHIEN_TOI = 5                    # khối trong bản tin: số phiên SAU ngày bản tin
SO_PHIEN_CP_MOI_APP = 20            # dòng 📦 trên app: số phiên SAU hôm nay (hôm nay cũng tính)
MA_HOP_LE = re.compile(r"[A-Z0-9]{3,10}")
_NGAY = re.compile(r"\d{4}-\d{2}-\d{2}")

SAI_DANG = "phản hồi không đúng dạng"
MA_SAI_DANG = "mã không đúng dạng"

CO = "CO"
KHONG_CO = "KHONG_CO"
LOI = "LOI"
HET_LICH = "HET_LICH"               # chỉ dòng 📦: bảng lịch không đủ phiên để biết khoảng cần hỏi

CAU_GIAM = "Giá sẽ giảm kỹ thuật vào ngày này."
CAU_GIAM_HOM_NAY = "Giá giảm kỹ thuật trong hôm nay."
CAU_QUYEN_MUA = ("Giá tham chiếu có thể được điều chỉnh giảm: quyền mua chỉ điều chỉnh "
                 "khi giá phát hành thấp hơn giá thị trường.")
CAU_KHOI_GIAM = "Giá sẽ giảm kỹ thuật vào ngày ghi ở mỗi dòng."
CAU_KHOI_HON_HOP = ("Giá sẽ giảm kỹ thuật vào ngày ghi ở mỗi dòng; riêng dòng chỉ có quyền mua thì "
                    "giá tham chiếu chỉ được điều chỉnh giảm khi giá phát hành thấp hơn giá thị trường.")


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
class CoPhieuMoi:
    ngay: str                       # YYYY-MM-DD, phiên đầu tiên được giao dịch
    so_cp: float                    # tổng mọi đợt của mã trong ngày ấy


@dataclass(frozen=True)
class KetQua:
    trang_thai: str                 # CO | KHONG_CO | LOI | HET_LICH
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


def _cac_dong(du_lieu) -> list:
    """Danh sách dòng của phản hồi; ném khi sai dạng hoặc bị cắt."""
    if not isinstance(du_lieu, dict) or not isinstance(du_lieu.get("data"), list):
        raise LichSuKienLoi(SAI_DANG)
    cac_dong = du_lieu["data"]
    tong = du_lieu.get("totalElements")
    if isinstance(tong, int) and tong > len(cac_dong):
        raise LichSuKienLoi(SAI_DANG)
    return cac_dong


def phan_tich(du_lieu, ma: str, hom_nay: str) -> tuple[SuKien, ...]:
    """Phản hồi thô -> sự kiện làm đổi giá từ `hom_nay` trở đi, ngày gần trước.

    Ném `LichSuKienLoi` khi BẤT KỲ dòng nào không đọc được hoặc danh sách bị cắt.
    """
    hom_nay = _ngay_iso(hom_nay)
    cac_dong = _cac_dong(du_lieu)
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


def _tham_so(cac_code: str, tu_ngay: str, toi_ngay: str | None = None, loai: tuple = LOAI) -> dict:
    """`cac_code` là một mã hoặc nhiều mã nối bằng dấu phẩy; hai đầu ngày đều tính cả."""
    q = f"locale:VN~code:{cac_code}~type:{','.join(loai)}~effectiveDate:gte:{tu_ngay}"
    if toi_ngay is not None:
        q += f"~effectiveDate:lte:{toi_ngay}"
    return {"q": q, "sort": "effectiveDate:asc", "size": CO_TRANG}


def _tai(tham_so: dict, http, ngu):
    """Gọi nguồn; lỗi tạm thì thử lại, hết lượt thì ném."""
    http = http or _goi_mot_lan
    ngu = ngu or time.sleep
    for lan in range(SO_LAN_THU):
        try:
            return http(tham_so)
        except _LoiTam as e:
            if lan == SO_LAN_THU - 1:
                raise LichSuKienLoi(f"{e} sau {SO_LAN_THU} lần thử") from e
            ngu(NGHI_GIUA_LAN_THU_GIAY)


def lay(ma: str, hom_nay: str, *, http=None, ngu=None) -> KetQua:
    """Đọc lịch của `ma` từ `hom_nay`. Trả `CO` hoặc `KHONG_CO`; hỏng thì NÉM `LichSuKienLoi`.

    Ném (không trả trạng thái lỗi) để lớp đệm của app không giữ một lỗi lâu như một kết quả.
    """
    if not MA_HOP_LE.fullmatch(ma):
        raise LichSuKienLoi(MA_SAI_DANG)
    du_lieu = _tai(_tham_so(ma, _ngay_iso(hom_nay)), http, ngu)
    su_kien = phan_tich(du_lieu, ma, hom_nay)
    return KetQua(CO if su_kien else KHONG_CO, su_kien)


def _doc_theo_ma(cac_ma, sau_ngay: str, toi_ngay: str, loai: tuple, http,
                 ngu) -> tuple[str, str, dict[str, list]]:
    """MỘT lượt đọc cho nhiều mã trong (`sau_ngay`, `toi_ngay`]: (ngày đầu, ngày cuối, {mã: dòng thô}).

    Ném `LichSuKienLoi` khi rổ sai dạng, danh sách bị cắt hay có dòng của mã không hỏi.
    """
    cac_ma = tuple(cac_ma)
    if not cac_ma or not all(MA_HOP_LE.fullmatch(m) for m in cac_ma):
        raise LichSuKienLoi(MA_SAI_DANG)
    tu_ngay = (date.fromisoformat(_ngay_iso(sau_ngay)) + timedelta(days=1)).isoformat()
    toi_ngay = _ngay_iso(toi_ngay)
    du_lieu = _tai(_tham_so(",".join(cac_ma), tu_ngay, toi_ngay, loai), http, ngu)
    theo_ma: dict[str, list] = {}
    for d in _cac_dong(du_lieu):
        ma = d.get("code") if isinstance(d, dict) else None
        if ma not in cac_ma:
            raise LichSuKienLoi(SAI_DANG)
        theo_ma.setdefault(ma, []).append(d)
    return tu_ngay, toi_ngay, theo_ma


def lay_nhieu(cac_ma, sau_ngay: str, toi_ngay: str, *, http=None,
              ngu=None) -> dict[str, tuple[SuKien, ...]]:
    """MỘT lượt đọc cho nhiều mã: sự kiện có `sau_ngay` < ngày GDKHQ <= `toi_ngay`, theo mã.

    Mã không có sự kiện thì không có trong dict. Dòng của mã không hỏi, dòng không đọc được hay danh
    sách bị cắt làm CẢ lượt đọc thành lỗi (ném `LichSuKienLoi`); dòng ngoài khoảng ngày chỉ bị lọc.
    """
    tu_ngay, toi_ngay, theo_ma = _doc_theo_ma(cac_ma, sau_ngay, toi_ngay, LOAI, http, ngu)
    ra = {}
    for ma, cac_dong in theo_ma.items():
        trong = tuple(s for s in phan_tich({"data": cac_dong}, ma, tu_ngay) if s.ngay <= toi_ngay)
        if trong:
            ra[ma] = trong
    return ra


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


# ──────────────────────────── Khối trong bản tin Telegram (BƯỚC 340) ────────────────────────────

def cac_phien_toi(ngay: str, so_phien: int = SO_PHIEN_TOI) -> tuple[str, ...] | None:
    """`so_phien` phiên đầu tiên SAU `ngay` (không tính `ngay`); None khi bảng lịch không đủ."""
    d = date.fromisoformat(ngay)
    ra = []
    while len(ra) < so_phien:
        d += timedelta(days=1)
        co = _lgd.co_phien(d.isoformat())
        if co is None:
            return None
        if co:
            ra.append(d.isoformat())
    return tuple(ra)


def _chu_khoi(theo_ma: dict, so_ma: int) -> str:
    """Một dòng chữ cho mỗi (ngày, mã), ngày gần trước rồi tới mã."""
    if not theo_ma:
        return (f"📅 Trong {SO_PHIEN_TOI} phiên tới, chưa có sự kiện làm đổi giá (cổ tức, cổ phiếu "
                f"thưởng, quyền mua) được công bố cho mã nào trong {so_ma} mã theo dõi "
                f"(nguồn: {NGUON}).")
    cac_dong = sorted((ngay, ma, tuple(nhom))
                      for ma, su_kien in theo_ma.items()
                      for ngay, nhom in groupby(su_kien, key=lambda s: s.ngay))
    chi_quyen_mua = [all(s.loai == "ISSUE" for s in nhom) for _, _, nhom in cac_dong]
    if all(chi_quyen_mua):
        cau = CAU_QUYEN_MUA
    elif any(chi_quyen_mua):
        cau = CAU_KHOI_HON_HOP
    else:
        cau = CAU_KHOI_GIAM
    dau = (f"📅 Ngày không hưởng quyền trong {SO_PHIEN_TOI} phiên tới "
           f"({so_ma} mã theo dõi, nguồn: {NGUON}):")
    than = [f"• {date.fromisoformat(ngay):%d/%m} {ma}: {' + '.join(_mo_ta(s) for s in nhom)}"
            for ngay, ma, nhom in cac_dong]
    return "\n".join([dau, *than, cau])


def khoi_ban_tin(cac_ma, ngay: str, *, http=None, ngu=None) -> tuple[str, str]:
    """(khối chữ cho bản tin ngày `ngay`, lý do MỘT DÒNG nếu khối báo lỗi, không thì ""). KHÔNG NÉM.

    Khối này là phần phụ của bản tin: hỏng kiểu gì cũng chỉ được thành một câu "chưa đọc được".
    """
    try:
        cac_ma = tuple(cac_ma)
        phien = cac_phien_toi(ngay)
        if phien is None:
            chu = (f"📅 Chưa xác định được {SO_PHIEN_TOI} phiên tới sau {_ngay_vn(ngay)} (bảng lịch "
                   f"giao dịch phủ tới {_ngay_vn(_lgd.PHU_TOI)}), nên chưa tra ngày không hưởng quyền.")
            return chu, f"bảng lịch giao dịch không đủ {SO_PHIEN_TOI} phiên sau {ngay}"
        theo_ma = lay_nhieu(cac_ma, ngay, phien[-1], http=http, ngu=ngu)
        return _chu_khoi(theo_ma, len(cac_ma)), ""
    except Exception as e:
        ly_do = " ".join(ket_qua_loi(e).ly_do.split())
        return f"📅 Chưa đọc được lịch sự kiện từ {NGUON}: {ly_do}.", ly_do


# ──────────────────────────── Cổ phiếu mới về sàn (BƯỚC 342) ────────────────────────────

def _so_cp(x) -> float:
    """`numberOfShares`. Vắng, 0 hay không phải số hữu hạn = không đọc được; số ÂM được trả nguyên."""
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x == 0:
        raise LichSuKienLoi(SAI_DANG)
    return float(x)


def phan_tich_cp_moi(du_lieu, ma: str, tu_ngay: str, toi_ngay: str) -> tuple[CoPhieuMoi, ...]:
    """Phản hồi thô -> số cổ phiếu thêm theo ngày, `tu_ngay` <= ngày <= `toi_ngay`, ngày gần trước.

    Nhiều đợt cùng ngày được CỘNG. Dòng số ÂM là giảm cổ phiếu, không phải cổ phiếu mới: bỏ có chủ
    đích TRƯỚC khi cộng (dòng thật VHM 03/01/2025). Ném `LichSuKienLoi` như `phan_tich`.
    """
    tu_ngay, toi_ngay = _ngay_iso(tu_ngay), _ngay_iso(toi_ngay)
    theo_ngay: dict[str, float] = {}
    for d in _cac_dong(du_lieu):
        if not isinstance(d, dict) or d.get("code") != ma:
            raise LichSuKienLoi(SAI_DANG)
        loai = d.get("type")
        if not isinstance(loai, str) or not loai:
            raise LichSuKienLoi(SAI_DANG)
        if loai != LOAI_CP_MOI:
            continue
        ngay = _ngay_iso(d.get("effectiveDate"))
        if not tu_ngay <= ngay <= toi_ngay:
            continue
        so = _so_cp(d.get("numberOfShares"))
        if so > 0:
            theo_ngay[ngay] = theo_ngay.get(ngay, 0.0) + so
    return tuple(CoPhieuMoi(n, theo_ngay[n]) for n in sorted(theo_ngay))


def lay_cp_moi(ma: str, hom_nay: str, *, http=None, ngu=None) -> KetQua:
    """Cổ phiếu mới của `ma` từ `hom_nay` tới hết phiên thứ `SO_PHIEN_CP_MOI_APP` sau đó.

    Hỏng thì NÉM `LichSuKienLoi` như `lay`; bảng lịch không đủ phiên thì `HET_LICH`, không gọi mạng.
    """
    if not MA_HOP_LE.fullmatch(ma):
        raise LichSuKienLoi(MA_SAI_DANG)
    phien = cac_phien_toi(_ngay_iso(hom_nay), SO_PHIEN_CP_MOI_APP)
    if phien is None:
        return KetQua(HET_LICH)
    du_lieu = _tai(_tham_so(ma, hom_nay, phien[-1], (LOAI_CP_MOI,)), http, ngu)
    cp_moi = phan_tich_cp_moi(du_lieu, ma, hom_nay, phien[-1])
    return KetQua(CO if cp_moi else KHONG_CO, cp_moi)


def dong_cp_moi(ma: str, kq: KetQua, hom_nay: str) -> str:
    """Dòng 📦 dưới dòng 📅 (chữ thuần, chưa escape HTML).

    "" = không có đợt nào sắp về, app không vẽ dòng; không đọc được thì LUÔN có chữ.
    """
    if kq.trang_thai == LOI:
        return f"📦 Chưa đọc được lịch cổ phiếu mới về sàn của {ma} từ {NGUON}: {kq.ly_do}."
    if kq.trang_thai == HET_LICH:
        return (f"📦 Chưa xác định được {SO_PHIEN_CP_MOI_APP} phiên tới sau {_ngay_vn(hom_nay)} (bảng lịch "
                f"giao dịch phủ tới {_ngay_vn(_lgd.PHU_TOI)}), nên chưa tra cổ phiếu mới về sàn.")
    if kq.trang_thai == KHONG_CO:
        return ""
    dau, *sau = kq.su_kien
    khi = (f"Hôm nay ({_ngay_vn(dau.ngay)})" if dau.ngay == hom_nay
           else f"{_ngay_vn(dau.ngay)}{_con_phien(hom_nay, dau.ngay)}")
    chu = f"📦 {khi}: thêm {_so(dau.so_cp)} cp được giao dịch."
    if sau:
        cac_sau = [f"{_ngay_vn(c.ngay)}{_con_phien(hom_nay, c.ngay)} — thêm {_so(c.so_cp)} cp" for c in sau]
        chu += f" Sau đó: {'; '.join(cac_sau)}."
    return chu


def khoi_cp_moi(cac_ma, ngay: str, *, http=None, ngu=None) -> tuple[str, str]:
    """(khối 📦 cho bản tin ngày `ngay`, lý do MỘT DÒNG nếu khối báo lỗi, không thì ""). KHÔNG NÉM."""
    try:
        cac_ma = tuple(cac_ma)
        phien = cac_phien_toi(ngay)
        if phien is None:
            chu = (f"📦 Chưa xác định được {SO_PHIEN_TOI} phiên tới sau {_ngay_vn(ngay)} (bảng lịch "
                   f"giao dịch phủ tới {_ngay_vn(_lgd.PHU_TOI)}), nên chưa tra cổ phiếu mới về sàn.")
            return chu, f"bảng lịch giao dịch không đủ {SO_PHIEN_TOI} phiên sau {ngay}"
        tu_ngay, toi_ngay, theo_ma = _doc_theo_ma(cac_ma, ngay, phien[-1], (LOAI_CP_MOI,), http, ngu)
        cac_dong = sorted((c.ngay, ma, c.so_cp) for ma, dong_tho in theo_ma.items()
                          for c in phan_tich_cp_moi({"data": dong_tho}, ma, tu_ngay, toi_ngay))
        if not cac_dong:
            return (f"📦 Trong {SO_PHIEN_TOI} phiên tới, chưa có đợt cổ phiếu mới nào được công bố cho "
                    f"{len(cac_ma)} mã theo dõi (nguồn: {NGUON})."), ""
        dau = (f"📦 Cổ phiếu mới được giao dịch trong {SO_PHIEN_TOI} phiên tới "
               f"({len(cac_ma)} mã theo dõi, nguồn: {NGUON}):")
        than = [f"• {date.fromisoformat(n):%d/%m} {ma}: thêm {_so(so_cp)} cp" for n, ma, so_cp in cac_dong]
        return "\n".join([dau, *than]), ""
    except Exception as e:
        ly_do = " ".join(ket_qua_loi(e).ly_do.split())
        return f"📦 Chưa đọc được lịch cổ phiếu mới về sàn từ {NGUON}: {ly_do}.", ly_do
