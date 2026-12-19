"""Sàn giao dịch của từng mã trong rổ — BẢNG CHỤP có ngày và nguồn (BƯỚC 143).

Vì sao có file này. Bước giá và biên độ khác nhau theo sàn (HOSE 10/50/100đ
tuỳ mức giá, HNX và UPCoM 100đ mọi mức), mà `run_daily` từng ghim cứng
`"HOSE"` cho mọi mã, nên 4 mã HNX và 3 mã UPCoM của rổ bị làm tròn giá theo
lưới HOSE — có giá không thể tồn tại trên sàn thật, và trượt giá bị tính
THẤP (chiều làm số đẹp lên). Đo và phương án: `docs/STATE.md` BƯỚC 143.

Vì sao là BẢNG CHỤP trong repo chứ không tra `Listing` lúc chạy. Mạng nằm
trong đường quyết định thì backtest hết tái lập (bất biến 2), và hai nguồn
gọi cùng một sàn bằng hai nhãn khác nhau (VCI `HSX`, KBS `HOSE`). Đổi lại
bảng có thể cũ đi khi một mã chuyển sàn — `tools/kiem_san_giao_dich.py` so lại
với hai nguồn và nói ra từng mã lệch (mã thoát 2 khi mất mạng).

Rổ không được rơi im lặng về HOSE: bảng phải có ĐỦ mọi mã của rổ, kể cả 64
mã HOSE, và `tests/test_san_giao_dich.py` bắt điều đó. `san_cua()` trả `HOSE`
cho mã NGOÀI bảng — hành vi cũ, cần cho test và công cụ dòng lệnh — nên nhánh
ấy chỉ được phép chạm mã ngoài rổ; `tra_san()` trả `None` để người gọi phân
biệt được.

SÀN PHỤ THUỘC NGÀY (BƯỚC 326). Từ 28/12/2026 bốn cổ phiếu HNX của rổ (HUT, MBS,
PVS, SHS) giao dịch trên HOSE; nến TRƯỚC ngày ấy vẫn là nến HNX (biên độ ±10%,
bước giá 100đ), nên phát lại, backtest và công cụ đo trên nến cũ phải tra ra
HNX. Vì vậy `tra_san` và `san_cua` BẮT BUỘC nhận `ngay` — không có mặc định, vì
"hôm nay" làm kết quả đổi theo ngày chạy (bất biến 2) và "sàn mới nhất" làm mọi
phát lại cũ sai âm thầm. Ngày thiếu hay đọc không ra (None, NaT, chuỗi rỗng,
không phải ngày) thì NỔ `ValueError`, không rơi về một thời kỳ nào. Nguồn của
bảng chuyển sàn: `CHUYEN_SAN` (một dòng một lần chuyển, có ngày và nguồn).
"""
from __future__ import annotations

import datetime as _dt
from typing import NamedTuple

NGAY_CHUP = "2026-09-29"
NGUON = ("Listing(source='vci').symbols_by_exchange() = "
         "Listing(source='kbs').symbols_by_exchange(), khớp từng mã của rổ "
         "sau khi chuẩn hoá nhãn (HSX -> HOSE)")

SAN_HOP_LE = ("HOSE", "HNX", "UPCOM")
SAN_MAC_DINH = "HOSE"

# Nhãn của từng nguồn -> tên sàn của dự án. Nhãn KHÔNG có ở đây (DELISTED,
# BOND, XHNF, NAN…) cho None: một mã không xác định được sàn phải hiện ra là
# chưa biết, không được lặng lẽ thành HOSE.
NHAN_NGUON = {"HSX": "HOSE", "HOSE": "HOSE", "HNX": "HNX", "UPCOM": "UPCOM"}

# 71 mã của `vn100_symbols.CUSTOM_WATCHLIST_SYMBOLS`, đo 2026-09-29.
BANG_SAN: dict[str, str] = {
    "AAA": "HOSE", "ACB": "HOSE", "ACV": "UPCOM", "BAF": "HOSE",
    "BCM": "HOSE", "BID": "HOSE", "BSR": "HOSE", "CII": "HOSE",
    "CTG": "HOSE", "DCL": "HOSE", "DCM": "HOSE", "DHG": "HOSE",
    "DIG": "HOSE", "DPM": "HOSE", "DXG": "HOSE", "FPT": "HOSE",
    "FRT": "HOSE", "GAS": "HOSE", "GEL": "HOSE", "GEX": "HOSE",
    "GIL": "HOSE", "GVR": "HOSE", "HAG": "HOSE", "HAX": "HOSE",
    "HCM": "HOSE", "HDB": "HOSE", "HHP": "HOSE", "HHV": "HOSE",
    "HPG": "HOSE", "HSG": "HOSE", "HUT": "HNX", "HVN": "HOSE",
    "KDH": "HOSE", "LPB": "HOSE", "MBB": "HOSE", "MBS": "HNX",
    "MSN": "HOSE", "MSR": "UPCOM", "MWG": "HOSE", "NAF": "HOSE",
    "NKG": "HOSE", "NLG": "HOSE", "NVL": "HOSE", "OIL": "UPCOM",
    "PC1": "HOSE", "PDR": "HOSE", "PLX": "HOSE", "PNJ": "HOSE",
    "POW": "HOSE", "PVD": "HOSE", "PVS": "HNX", "PVT": "HOSE",
    "SHB": "HOSE", "SHS": "HNX", "SSI": "HOSE", "STB": "HOSE",
    "TCB": "HOSE", "VCB": "HOSE", "VCG": "HOSE", "VCI": "HOSE",
    "VCK": "HOSE", "VHM": "HOSE", "VIC": "HOSE", "VIX": "HOSE",
    "VJC": "HOSE", "VND": "HOSE", "VNM": "HOSE", "VPL": "HOSE",
    "VRE": "HOSE", "VSC": "HOSE", "VTP": "HOSE",
}


def chuan_hoa_nhan(nhan: object) -> str | None:
    """Nhãn sàn của một nguồn -> HOSE | HNX | UPCOM, hoặc None nếu lạ."""
    return NHAN_NGUON.get(str(nhan).strip().upper())


class ChuyenSan(NamedTuple):
    """Một lần chuyển sàn: từ ngày `tu_ngay` (ngày giao dịch ĐẦU TIÊN trên sàn mới)."""
    ma: str
    tu_ngay: str
    tu_san: str
    den_san: str
    nguon: str


NGUON_CHUYEN_HNX_HOSE = (
    "HOSE 11/12/2026 15:51 'Các quy định giao dịch đối với các cổ phiếu chuyển sàn "
    "từ HNX sang HOSE' (cơ sở: Thông tư 139/2025/TT-BTC): phiên HOSE đầu tiên 28/12/2026, "
    "chỉ cổ phiếu NIÊM YẾT HNX chuyển (UPCoM không); đối chiếu SGGP 11/12/2026 17:30 "
    "(phiên HNX cuối 23/12, không giao dịch 24 và 25/12)")

#: Bảng chuyển sàn, xếp theo `tu_ngay` tăng dần. Tra: lấy sàn của `BANG_SAN` rồi áp mọi dòng của mã có
#: `tu_ngay <= ngay` theo thứ tự. Thêm một lần chuyển = thêm MỘT dòng (không sửa `BANG_SAN`: nó là ảnh chụp
#: có ngày). Gác: `tests/test_san_giao_dich_theo_ngay.py`.
CHUYEN_SAN: tuple[ChuyenSan, ...] = tuple(
    ChuyenSan(m, "2026-12-28", "HNX", "HOSE", NGUON_CHUYEN_HNX_HOSE)
    for m in ("HUT", "MBS", "PVS", "SHS"))


def chuan_hoa_ngay(ngay: object) -> str:
    """Ngày -> `YYYY-MM-DD`. Nổ `ValueError` nếu không đọc ra một ngày thật.

    Nhận chuỗi (`2026-12-28` hay `2026-12-28 00:00:00`), `date`, `datetime`, `pandas.Timestamp`.
    None · NaT · NaN · số · chuỗi rỗng · chuỗi không phải ngày đều NỔ: không có "ngày mặc định".
    """
    if ngay is None or ngay != ngay or not isinstance(ngay, (str, _dt.date)):
        # None; NaT và NaN không bằng chính chúng; số (20261228) và kiểu lạ không phải một ngày
        raise ValueError(f"ngày không đọc được: {ngay!r} — tra sàn cần MỘT ngày thật")
    chuoi = ngay.isoformat() if isinstance(ngay, _dt.date) else ngay
    try:
        return _dt.date.fromisoformat(chuoi.strip()[:10]).isoformat()
    except ValueError:
        raise ValueError(f"ngày không đọc được: {ngay!r} — tra sàn cần MỘT ngày thật") from None


def tra_san(ma: str, ngay: object) -> str | None:
    """Sàn của `ma` Ở NGÀY `ngay`; None nếu mã không có trong bảng.

    Ngày được kiểm TRƯỚC khi tra mã: gọi thiếu ngày hay ngày hỏng nổ ngay cả với mã ngoài bảng.
    """
    n = chuan_hoa_ngay(ngay)
    m = str(ma).strip().upper()
    san = BANG_SAN.get(m)
    if san is None:
        return None
    for c in CHUYEN_SAN:
        if c.ma == m and c.tu_ngay <= n:
            san = c.den_san
    return san


def san_cua(ma: str, ngay: object) -> str:
    """Sàn của `ma` ở ngày `ngay`; mã NGOÀI bảng trả `SAN_MAC_DINH` (hành vi trước BƯỚC 143).

    Rổ luôn nằm trong bảng (có gác), nên nhánh mặc định chỉ chạm mã ngoài
    rổ. Cần biết mã có trong bảng không thì dùng `tra_san`.
    """
    return tra_san(ma, ngay) or SAN_MAC_DINH
