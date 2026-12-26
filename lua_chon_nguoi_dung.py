"""Lệnh mua/bán ẢO do người dùng tự ghi — tab "🆚 Bạn so với agent" (D4, BƯỚC 343).

Không đặt lệnh thật. Module chỉ giữ LUẬT: không đọc hay ghi gì, không gọi mạng, không hỏi đồng
hồ. Dòng sổ tab `lua_chon`, nến và giờ đều do bên gọi đưa vào. Đọc/ghi tab nằm ở
`sheets_store`; hàm ghi ở đó tự từ chối khi máy chưa bật khoá ghi.

SỔ CHỈ LƯU QUYẾT ĐỊNH, KHÔNG LƯU GIÁ: mỗi dòng là (`seq`, `ghi_luc`, `symbol`, `hanh_dong`).
Giá suy lúc ĐỌC, từ MỘT chuỗi đã điều chỉnh cho mỗi mã, nên hai đầu của một lệnh cùng một hệ số
và một sự kiện quyền trong lúc giữ không thành lỗ giả.

KHÔNG NHÌN TRỘM: phiên khớp là phiên đầu tiên có giờ mở cửa (09:00 ICT) SAU `ghi_luc`
(`phien_khop`). HUỶ chỉ nhận TRƯỚC giờ mở cửa ấy, không thì chọn được sau khi đã thấy giá.

KHỚP NHƯ AGENT: không chép luật nào. Mỗi lệnh đi qua `PaperTradingJournal.fill_pending` và
`fill_closing` trên một sổ tạm trong bộ nhớ, nên trượt giá, lô chẵn, khớp một phần, sàn từ chối,
phiên kịch trần/sàn một giá và phí là ĐÚNG bản của sổ lệnh. Luật T+2 cũng của sổ lệnh (BƯỚC
347): lệnh mua khớp từ mốc `t2_tu_ngay` thì lệnh bán bạn bấm chờ tới phiên T+3 (`CAU_T2`); HUỶ
nhận tới 09:00 của phiên lệnh bán khớp thật.

Đường giao dịch, chấm điểm, đo, `run_daily` và `sheets_store` KHÔNG nhập file này (gác AST ở
`tests/test_lua_chon_nguoi_dung.py`); chỉ `app.py`, bảng so `so_voi_agent` (BƯỚC 344) và công cụ gửi
bản tin Telegram (BƯỚC 346, khối `khoi_ban_tin`) nhập.
"""
from __future__ import annotations

import threading
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
from typing import Callable, Optional

from data_quality import VN_TZ, nen_cuoi_dang_do, price_multiplier
from lich_giao_dich import co_phien
from paper_trading import (CO_MUC_TIEU_PCT, T2_PHIEN_BAN, PaperTradingJournal, Status, Trade,
                           dung_cau_hinh, phien_thu)
from san_giao_dich import san_cua
from vn100_symbols import CUSTOM_WATCHLIST_SYMBOLS

MUA = "MUA"
BAN = "BAN"
HUY = "HUY"
HANH_DONG = (MUA, BAN, HUY)
TEN_HANH_DONG = {MUA: "Mua", BAN: "Bán", HUY: "Huỷ"}

#: Cỡ MỌI lệnh mua của người dùng, % của `paper_trading.VON_DANH_MUC_VND`: cỡ vị thế TRUNG
#: BÌNH mục tiêu của agent, làm tròn một số lẻ như `consider_entry` làm tròn cỡ của nó. Chỉ quyết
#: định số cổ phiếu (trượt giá, lô chẵn, trần 10% khối lượng nến); lãi/lỗ tính theo phần trăm.
CO_LENH_PCT = round(CO_MUC_TIEU_PCT, 1)

#: Giờ mở cửa (giờ, phút, ICT). Dòng ghi từ đúng giờ này trở đi khớp ở phiên SAU.
GIO_MO_CUA = (9, 0)

#: Giây app được giữ một lượt tải giá trong đệm (`load_stock_data`; gác khớp hai số). Nến hôm nay
#: chỉ được coi là đã đóng khi nó đã đóng từ TRƯỚC chừng này: nến trong đệm có thể tải từ lúc đó.
DEM_GIA_GIAY = 300

#: Tải lùi trước lần ghi đầu của một mã chừng này ngày lịch, để phiên khớp luôn có nến liền trước.
NGAY_LUI_TAI_GIA = 60

# ── Trạng thái của một lệnh ──────────────────────────────────────────
CHO_MUA = "CHO_MUA"          # lệnh mua chưa khớp
DANG_GIU = "DANG_GIU"        # đã mua, chưa có lệnh bán
CHO_BAN = "CHO_BAN"          # đang giữ, lệnh bán chưa khớp
DA_BAN = "DA_BAN"            # xong một vòng mua–bán
CHUA_RO = "CHUA_RO"          # không tải được giá: không biết đã khớp chưa

CAU_LENH_AO = ("Đây là lệnh ẢO, không có lệnh thật nào được đặt. Giá khớp là giá mở cửa của phiên đầu tiên "
               "mở cửa SAU giờ bạn ghi, cộng trượt giá mô phỏng như sổ của agent. Lệnh bán còn phải chờ cổ "
               "phiếu về (xem dòng dưới).")
CAU_T2 = ("Lệnh mua khớp từ 28/12/2026 theo luật T+2, ở đây và ở sổ của agent như nhau: cổ phiếu về chiều T+2, "
          "nên lệnh bán bạn bấm khớp sớm nhất khi mở cửa phiên T+3. Riêng cắt lỗ của agent bán được từ phiên "
          "T+2. Lệnh mua khớp trước ngày đó theo luật cũ, bán được từ phiên T+1.")
CAU_CHI_XEM = "Chế độ chỉ xem: nút ghi lệnh chỉ hiện trên máy đã bật khoá ghi."
CAU_CHUA_TAI_GIA = ("Chưa tải giá, nên dưới đây là các dòng đã ghi, chưa biết lệnh nào đã khớp. Bấm “📥 Tải giá” "
                    "để xem lệnh chờ khớp, đang giữ và đã bán.")


class TuChoi(RuntimeError):
    """Không nhận hành động này; thông điệp là câu nói cho người dùng."""


@dataclass(frozen=True)
class Lenh:
    """Một lệnh mua và, nếu có, lệnh bán của nó. Ô chưa biết là None, không bao giờ là số thay thế."""
    ma: str
    trang_thai: str
    mua_luc: datetime
    phien_mua: str
    ngay_vao: Optional[str] = None
    gia_vao: Optional[float] = None
    co_khop_pct: Optional[float] = None
    ban_luc: Optional[datetime] = None
    phien_ban: Optional[str] = None
    ngay_ra: Optional[str] = None
    gia_ra: Optional[float] = None
    lai_rong_pct: Optional[float] = None
    cho_co_phieu: bool = False          # lệnh bán bị luật T+2 đẩy sang phiên sau phiên khớp thường
    han_huy_ban: Optional[str] = None   # HUỶ lệnh bán nhận tới 09:00 của phiên này


@dataclass(frozen=True)
class KhongKhop:
    """Một hành động đã huỷ, hoặc một lệnh mua sàn không nhận."""
    ma: str
    hanh_dong: str
    ghi_luc: datetime
    phien: str
    ly_do: str


@dataclass(frozen=True)
class KetQua:
    lenh: tuple = ()
    khong_khop: tuple = ()
    bo_qua: tuple = ()          # câu về dòng sổ không dùng được (sửa tay, dữ liệu đổi)


# ── Lịch ─────────────────────────────────────────────────────────────
def mo_cua(phien: str) -> datetime:
    """Giờ mở cửa của phiên `phien` (YYYY-MM-DD)."""
    d = date.fromisoformat(phien)
    return datetime(d.year, d.month, d.day, *GIO_MO_CUA, tzinfo=VN_TZ)


def phien_khop(luc: datetime) -> Optional[str]:
    """Phiên đầu tiên có giờ mở cửa SAU `luc` (nghiêm ngặt); None khi ra ngoài bảng lịch."""
    ngay = luc.astimezone(VN_TZ).date()
    while True:
        chuoi = ngay.isoformat()
        co = co_phien(chuoi)
        if co is None:
            return None
        if co and luc < mo_cua(chuoi):
            return chuoi
        ngay += timedelta(days=1)


# ── Dòng sổ ──────────────────────────────────────────────────────────
def _doc_dong(dong: list[dict]) -> tuple[list[dict], list[str]]:
    """(dòng dùng được, theo `seq`; câu về dòng bỏ). Thêm `luc` (datetime) và `phien` (phiên khớp)."""
    tot, bo = [], []
    for d in sorted(dong, key=lambda x: (x.get("seq") is None, x.get("seq") or 0)):
        nhan = f"dòng seq={d.get('seq')} ({d.get('symbol')} {d.get('hanh_dong')})"
        try:
            luc = datetime.fromisoformat(str(d.get("ghi_luc")))
        except ValueError:
            bo.append(f"{nhan}: giờ ghi không đọc được")
            continue
        if luc.tzinfo is None:
            bo.append(f"{nhan}: giờ ghi thiếu múi giờ")
            continue
        if d.get("hanh_dong") not in HANH_DONG or d.get("symbol") not in CUSTOM_WATCHLIST_SYMBOLS:
            bo.append(f"{nhan}: hành động hoặc mã không nhận")
            continue
        phien = phien_khop(luc)
        if phien is None and d["hanh_dong"] != HUY:
            bo.append(f"{nhan}: ngoài bảng lịch giao dịch")
            continue
        tot.append(dict(d, luc=luc, phien=phien))
    return tot, bo


def _phien_ban_duoc(phien_mua: str, phien_ban: str) -> Optional[str]:
    """Phiên lệnh bán khớp được sớm nhất với một lệnh mua ở phiên `phien_mua`; None khi lịch không phủ.

    Cùng luật T+2 với `fill_closing` (BƯỚC 347), chỉ bằng lịch: lệnh mua trước mốc thì giữ `phien_ban`.
    """
    if phien_mua < dung_cau_hinh(None).t2_tu_ngay:
        return phien_ban
    ve = phien_thu(phien_mua, T2_PHIEN_BAN)
    return None if ve is None else max(ve, phien_ban)


def _hieu_luc(dong_ma: list[dict]) -> tuple[list[dict], list[dict], list[str]]:
    """Áp HUỶ, chỉ bằng lịch. Trả (lệnh MUA/BÁN còn hiệu lực, lệnh đã huỷ, câu về HUỶ bỏ).

    Mỗi dòng còn lại có thêm `phien_huy`: phiên lệnh ấy khớp, HUỶ nhận tới 09:00 của nó. Với lệnh
    bán, đó là phiên cổ phiếu đã về (`_phien_ban_duoc`).
    """
    con, huy, bo = [], [], []
    for d in dong_ma:
        if d["hanh_dong"] == HUY:
            if con and d["luc"] < mo_cua(con[-1]["phien_huy"]):
                huy.append(con.pop())
            else:
                bo.append(f"dòng seq={d.get('seq')} ({d['symbol']} HUY): không có lệnh chờ nào huỷ được lúc đó")
            continue
        phien = d["phien"]
        mua = next((x for x in reversed(con) if x["hanh_dong"] == MUA), None)
        if d["hanh_dong"] == BAN and mua is not None:
            phien = _phien_ban_duoc(mua["phien"], phien)
            if phien is None:
                bo.append(f"dòng seq={d.get('seq')} ({d['symbol']} BAN): ngoài bảng lịch giao dịch")
                continue
        con.append(dict(d, phien_huy=phien))
    return con, huy, bo


def tu_ngay_tai_gia(dong: list[dict], ma: str) -> Optional[str]:
    """Ngày đầu cửa sổ giá cần tải cho `ma`; None khi sổ không có dòng nào của mã."""
    cac = [d["luc"] for d in _doc_dong(dong)[0] if d["symbol"] == ma]
    if not cac:
        return None
    return (min(cac).astimezone(VN_TZ).date() - timedelta(days=NGAY_LUI_TAI_GIA)).isoformat()


def ngay_mua_dau(dong: list[dict]) -> Optional[str]:
    """Ngày (giờ VN) ghi lệnh MUA đầu tiên CHƯA bị huỷ; None khi chưa có. Kỳ so với agent bắt đầu từ đây (BƯỚC 344).

    Lệnh sàn không nhận (kịch trần, chưa đủ một lô) vẫn là lệnh đã ghi. Dòng sổ không dùng được thì không tính.
    """
    tot, _ = _doc_dong(dong)
    ngay = []
    for ma in {d["symbol"] for d in tot}:
        con, _, _ = _hieu_luc([d for d in tot if d["symbol"] == ma])
        ngay += [d["luc"].astimezone(VN_TZ).date().isoformat() for d in con if d["hanh_dong"] == MUA]
    return min(ngay, default=None)


def nen_da_dong(df, bay_gio: datetime) -> list[dict]:
    """Khung giá của nguồn (nghìn đồng) → nến ĐÃ ĐÓNG, giá VNĐ, tăng dần theo ngày.

    Đơn vị qua `price_multiplier` (không nhân `volume`), như `paper_runner.buoc_phien`. Nến đang
    dở của hôm nay bị bỏ, tính ở giờ lùi `DEM_GIA_GIAY`: khung có thể nằm trong đệm từ lúc đó.
    """
    if df is None or len(df) == 0:
        return []
    he_so = price_multiplier(df)
    luc_tai = bay_gio.astimezone(VN_TZ) - timedelta(seconds=DEM_GIA_GIAY)
    ra = []
    for _, r in df.iterrows():
        if nen_cuoi_dang_do(r["time"], luc_tai):
            continue
        ra.append({"ngay": str(r["time"])[:10], "open": float(r["open"]) * he_so,
                   "high": float(r["high"]) * he_so, "low": float(r["low"]) * he_so,
                   "close": float(r["close"]) * he_so, "volume": float(r["volume"])})
    return ra


# ── Khớp: đi qua đúng hàm của sổ lệnh ─────────────────────────────────
def _nen_khop(nen: list[dict], i: int) -> dict:
    """Nến khớp đúng hình `paper_runner.buoc_phien` truyền: tham chiếu là giá đóng phiên trước."""
    return {"high": nen[i]["high"], "low": nen[i]["low"], "volume": nen[i]["volume"],
            "tham_chieu": nen[i - 1]["close"]}


def _truoc(ngay: str) -> str:
    return (date.fromisoformat(ngay) - timedelta(days=1)).isoformat()


def _khop_mua(lenh: Lenh, nen: list[dict]):
    """Lệnh mua khớp ở nến đầu tiên từ phiên khớp trở đi (mã tạm ngừng thì nến kế, như agent).

    Trả `Lenh` (đang giữ hoặc còn chờ) hoặc chuỗi lý do sàn không nhận.
    """
    i = next((k for k, n in enumerate(nen) if n["ngay"] >= lenh.phien_mua), None)
    if i is None:
        return lenh
    if i == 0:                  # không có phiên liền trước để làm tham chiếu: không đoán
        return replace(lenh, trang_thai=CHUA_RO)
    so = PaperTradingJournal(":memory:")
    try:
        so.db.execute("INSERT INTO trades (symbol, signal_date, size_pct, stop_loss, take_profit, status)"
                      " VALUES (?,?,?,0,0,?)",
                      (lenh.ma, _truoc(nen[i]["ngay"]), CO_LENH_PCT, Status.PENDING))
        so.fill_pending(lenh.ma, nen[i]["ngay"], nen[i]["open"], _nen_khop(nen, i))
        r = so.db.execute("SELECT * FROM trades").fetchone()
    finally:
        so.db.close()
    if r["status"] == Status.HUY:
        return str(r["exit_reason"])
    return replace(lenh, trang_thai=DANG_GIU, ngay_vao=nen[i]["ngay"], gia_vao=float(r["entry_price"]),
                   co_khop_pct=float(r["size_pct"]))


def _khop_ban(lenh: Lenh, nen: list[dict]) -> Lenh:
    """Lệnh bán khớp ở nến đầu tiên từ phiên khớp trở đi VÀ sau phiên mua; phiên kịch sàn thì chờ."""
    so = PaperTradingJournal(":memory:")
    try:
        so.db.execute("INSERT INTO trades (symbol, entry_date, entry_price, size_pct, stop_loss, take_profit,"
                      " status) VALUES (?,?,?,?,0,0,?)",
                      (lenh.ma, lenh.ngay_vao, lenh.gia_vao, lenh.co_khop_pct, Status.CLOSING))
        for i in range(1, len(nen)):
            if nen[i]["ngay"] < lenh.phien_ban or nen[i]["ngay"] <= lenh.ngay_vao:
                continue
            if so.fill_closing(lenh.ma, nen[i]["ngay"], nen[i]["open"], _nen_khop(nen, i)):
                t = so.all_trades()[0]
                return replace(lenh, trang_thai=DA_BAN, ngay_ra=nen[i]["ngay"], gia_ra=float(t.exit_price),
                               lai_rong_pct=t.net_return_pct())
    finally:
        so.db.close()
    return replace(lenh, trang_thai=CHO_BAN)


def _dien_bien_ma(con: list[dict], nen: Optional[list[dict]]) -> tuple[list[Lenh], list[KhongKhop], list[str]]:
    """Diễn lại các lệnh còn hiệu lực của MỘT mã: mỗi lúc nhiều nhất một lệnh."""
    lenh, khong, bo = [], [], []
    mo: Optional[Lenh] = None
    for d in con:
        if d["hanh_dong"] == MUA:
            if mo is not None and nen is not None:
                if mo.trang_thai != DA_BAN or d["phien"] <= mo.ngay_ra:
                    bo.append(f"dòng seq={d.get('seq')} ({d['symbol']} MUA): mã đang có lệnh chưa xong")
                    continue
            if mo is not None:
                lenh.append(mo)
            mo = Lenh(ma=d["symbol"], trang_thai=CHUA_RO if nen is None else CHO_MUA,
                      mua_luc=d["luc"], phien_mua=d["phien"])
            if nen is None:
                continue
            kq = _khop_mua(mo, nen)
            if isinstance(kq, str):
                khong.append(KhongKhop(d["symbol"], MUA, d["luc"], d["phien"], kq))
                mo = None
            else:
                mo = kq
        else:
            if mo is None or mo.ban_luc is not None:
                bo.append(f"dòng seq={d.get('seq')} ({d['symbol']} BAN): không có lệnh mua nào để bán")
                continue
            phien_ban = d["phien_huy"]
            if mo.trang_thai == DANG_GIU:   # mã tạm ngừng: lệnh mua khớp muộn thì cổ phiếu cũng về muộn
                muon = _phien_ban_duoc(mo.ngay_vao, phien_ban)
                phien_ban = phien_ban if muon is None else muon
            mo = replace(mo, ban_luc=d["luc"], phien_ban=phien_ban, han_huy_ban=d["phien_huy"],
                         cho_co_phieu=phien_ban > d["phien"])
            if mo.trang_thai == DANG_GIU:
                mo = _khop_ban(mo, nen)
    if mo is not None:
        lenh.append(mo)
    return lenh, khong, bo


def dien_bien(dong: list[dict], nen_theo_ma: dict) -> KetQua:
    """Toàn sổ → các lệnh. `nen_theo_ma[mã]` là `nen_da_dong(...)`, hoặc None / vắng khi không có giá."""
    tot, bo = _doc_dong(dong)
    lenh, khong = [], []
    for ma in sorted({d["symbol"] for d in tot}):
        con, huy, bo_huy = _hieu_luc([d for d in tot if d["symbol"] == ma])
        a, b, c = _dien_bien_ma(con, nen_theo_ma.get(ma) or None)
        lenh += a
        khong += b + [KhongKhop(ma, d["hanh_dong"], d["luc"], d["phien_huy"], "bạn đã huỷ trước giờ mở cửa")
                      for d in huy]
        bo += bo_huy + c
    return KetQua(tuple(sorted(lenh, key=lambda x: (x.mua_luc, x.ma))),
                  tuple(sorted(khong, key=lambda x: (x.ghi_luc, x.ma))), tuple(bo))


# ── Ghi ──────────────────────────────────────────────────────────────
def kiem_hanh_dong(dong: list[dict], hanh_dong: str, ma: str, luc: datetime,
                   nen: Optional[list[dict]]) -> None:
    """Ném `TuChoi` khi không được ghi `hanh_dong` cho `ma` lúc `luc`. `nen` None = chưa có giá.

    HUỶ chỉ cần lịch. MUA và BÁN cần giá khi trạng thái của mã tuỳ vào việc một lệnh trước đã
    khớp hay chưa; không có giá thì từ chối chứ không đoán.
    """
    if hanh_dong not in HANH_DONG:
        raise TuChoi(f"Không có hành động {hanh_dong!r}.")
    if ma not in CUSTOM_WATCHLIST_SYMBOLS:
        raise TuChoi(f"{ma} không nằm trong {len(CUSTOM_WATCHLIST_SYMBOLS)} mã được chọn.")
    if hanh_dong != HUY and phien_khop(luc) is None:
        raise TuChoi("Bảng lịch giao dịch không phủ tới phiên khớp, nên chưa ghi được.")
    con, _, _ = _hieu_luc([d for d in _doc_dong(dong)[0] if d["symbol"] == ma])
    cuoi = con[-1] if con else None
    dang_cho = cuoi is not None and luc < mo_cua(cuoi["phien_huy"])
    if hanh_dong == HUY:
        if not dang_cho:
            raise TuChoi(f"{ma} không có lệnh chờ nào huỷ được (huỷ phải trước 09:00 của phiên khớp).")
        return
    if cuoi is None:
        if hanh_dong == BAN:
            raise TuChoi(f"Bạn không đang giữ {ma}.")
        return
    if dang_cho:
        if hanh_dong == BAN and cuoi["hanh_dong"] == MUA:
            raise TuChoi(f"Lệnh mua {ma} chưa khớp, chưa bán được (huỷ được trước giờ mở cửa).")
        raise TuChoi(f"{ma} đang có lệnh {TEN_HANH_DONG[cuoi['hanh_dong']].lower()} chờ khớp.")
    if not nen:
        raise TuChoi(f"Cần giá của {ma} để biết lệnh trước đã khớp chưa: bấm “📥 Tải giá” rồi thử lại. Nếu đã "
                     "bấm thì lượt tải giá mã này đang lỗi.")
    lenh, _, _ = _dien_bien_ma(con, nen)
    mo = lenh[-1] if lenh and lenh[-1].trang_thai != DA_BAN else None
    if hanh_dong == MUA:
        if mo is not None:
            raise TuChoi(f"Bạn đang có lệnh {ma} chưa xong (chờ khớp hoặc đang giữ).")
        return
    if mo is None:
        raise TuChoi(f"Bạn không đang giữ {ma}.")
    if mo.trang_thai == CHO_BAN:
        raise TuChoi(f"{ma} đã có lệnh bán chờ khớp.")
    if mo.trang_thai != DANG_GIU:
        raise TuChoi(f"Lệnh mua {ma} chưa khớp: chỉ bán được khi phiên khớp đã đóng cửa và có giá.")


_KHOA_GHI = threading.Lock()


def ghi(doc: Callable[[], list], them: Callable[[dict], None], hanh_dong: str, ma: str,
        dong_ho: Callable[[], datetime], lay_nen: Callable[[str, str], Optional[list]]) -> dict:
    """Đọc sổ MỚI → kiểm → thêm MỘT dòng, dưới một khoá (bấm đúp không thành hai dòng).

    `lay_nen(mã, từ_ngày)` chỉ được gọi khi sổ đã có dòng của mã. Giờ ghi lấy SAU khi tải giá:
    muộn hơn chỉ đẩy phiên khớp ra xa, không kéo lại.
    """
    with _KHOA_GHI:
        dong = doc()
        tu = tu_ngay_tai_gia(dong, ma)
        nen = None if tu is None else lay_nen(ma, tu)
        luc = dong_ho().astimezone(VN_TZ)
        kiem_hanh_dong(dong, hanh_dong, ma, luc, nen)
        moi = {"seq": max((d.get("seq") or 0 for d in dong), default=0) + 1,
               "ghi_luc": luc.isoformat(timespec="seconds"), "symbol": ma, "hanh_dong": hanh_dong}
        them(moi)
        if hanh_dong == BAN:    # câu báo phải nói phiên khớp THẬT khi cổ phiếu chưa về
            con, _, _ = _hieu_luc([d for d in _doc_dong(dong + [moi])[0] if d["symbol"] == ma])
            lenh, _, _ = _dien_bien_ma(con, nen)
            if lenh and lenh[-1].cho_co_phieu:
                return dict(moi, phien_ban_duoc=lenh[-1].phien_ban)
    return moi


def cau_da_ghi(moi: dict) -> str:
    """Câu báo sau khi ghi một dòng."""
    if moi["hanh_dong"] == HUY:
        return f"Đã huỷ lệnh chờ của {moi['symbol']}."
    muon = moi.get("phien_ban_duoc")
    if muon is not None:
        return (f"Đã ghi lệnh bán ảo {moi['symbol']}; cổ phiếu chưa về nên khớp khi mở cửa phiên "
                f"{_ngay_vn(muon)} (T+{T2_PHIEN_BAN}).")
    phien = phien_khop(datetime.fromisoformat(moi["ghi_luc"]))
    return (f"Đã ghi lệnh {TEN_HANH_DONG[moi['hanh_dong']].lower()} ảo {moi['symbol']}; khớp khi mở cửa phiên "
            f"{_ngay_vn(phien)}.")


# ── Khối trong bản tin Telegram (BƯỚC 346) ───────────────────────────
CAU_GIA_KHOP = "Giá khớp là giá mở cửa cộng trượt giá mô phỏng, như sổ của agent."
CAU_KHONG_CO_LENH = "Không có lệnh nào khớp, đang giữ hay đang chờ."
CAU_DONG_HONG = "Có dòng trong sổ không dùng được; xem tab 🆚 trên app."


def _ghi_sau(d: dict, ngay: str) -> bool:
    """Dòng ghi SAU ngày `ngay` (giờ VN). Giờ không đọc được thì KHÔNG tính là sau: `_doc_dong` nói nó hỏng."""
    try:
        luc = datetime.fromisoformat(str(d.get("ghi_luc")))
    except ValueError:
        return False
    return luc.astimezone(VN_TZ).date().isoformat() > ngay


def _ngay_ngan(ngay: str) -> str:
    return date.fromisoformat(ngay).strftime("%d/%m")


def _dong_giu(x: Lenh, nen_cuoi: dict, ngay: str) -> str:
    """Lệnh đang giữ: lãi tạm tính bằng ĐÚNG công thức ròng của lệnh đã bán, giá ra là giá đóng của nến cuối."""
    tam = Trade(id=0, symbol=x.ma, signal_date="", entry_date=x.ngay_vao, entry_price=x.gia_vao,
                exit_date=nen_cuoi["ngay"], exit_price=nen_cuoi["close"], exit_reason=None, stop_loss=0.0,
                take_profit=0.0, size_pct=x.co_khop_pct, entry_score=0, status=Status.OPEN)
    phien = "" if nen_cuoi["ngay"] == ngay else f" (phiên {_ngay_ngan(nen_cuoi['ngay'])})"
    return (f"• {x.ma}: mua {_ngay_ngan(x.ngay_vao)} giá {_gia(x.gia_vao)} · đóng {_gia(nen_cuoi['close'])}{phien}"
            f" · tạm tính, sau phí: {tam.net_return_pct():+.2f}%")


def _dong_cho_tin(ma: str, hanh_dong: str, phien: str, ngay: str, cho_co_phieu: bool = False) -> str:
    tu = "từ " if phien <= ngay else ""
    ve = " (chờ cổ phiếu về)" if cho_co_phieu and phien > ngay else ""
    return f"• {ma}: lệnh {TEN_HANH_DONG[hanh_dong].lower()}, {tu}phiên {_ngay_ngan(phien)}{ve}"


def khoi_ban_tin(dong: list[dict], ngay: str,
                 lay_nen: Callable[[str, str], Optional[list]]) -> tuple[str, bool]:
    """Khối "Lệnh ảo của bạn" là bức tranh CUỐI ngày `ngay`: chỉ dòng ghi tới `ngay` và nến tới `ngay`.

    `lay_nen(mã, từ_ngày)` trả `nen_da_dong(...)` hoặc None. Trả (khối, có mã thiếu giá); khối rỗng khi sổ chưa có
    dòng nào tới `ngay`. Mọi số lấy từ `dien_bien`; "sàn không nhận trong ngày" là lệnh có trong kết quả tới `ngay`
    mà chưa có trong kết quả tới trước `ngay`, nên không chép luật khớp nào.
    """
    dong = [d for d in dong if not _ghi_sau(d, ngay)]
    if not dong:
        return "", False
    nen = {}
    for ma in sorted({str(d.get("symbol")) for d in dong}):
        tu = tu_ngay_tai_gia(dong, ma)
        if tu:
            nen[ma] = [n for n in lay_nen(ma, tu) or [] if n["ngay"] <= ngay]
    ket = dien_bien(dong, nen)
    truoc = dien_bien(dong, {m: [n for n in v if n["ngay"] < ngay] for m, v in nen.items()})
    thieu = sorted({m for m, v in nen.items() if not v} | {x.ma for x in ket.lenh if x.trang_thai == CHUA_RO})

    mua = [f"• {x.ma}: {_gia(x.gia_vao)}" for x in ket.lenh if x.ngay_vao == ngay]
    giu = [_dong_giu(x, nen[x.ma][-1], ngay) for x in ket.lenh if x.trang_thai in (DANG_GIU, CHO_BAN)]
    ban = [f"• {x.ma}: mua {_ngay_ngan(x.ngay_vao)} giá {_gia(x.gia_vao)} · bán {_gia(x.gia_ra)} · sau phí: "
           f"{x.lai_rong_pct:+.2f}%" for x in ket.lenh if x.ngay_ra == ngay]
    cho = []
    for x in ket.lenh:
        if x.trang_thai == CHO_MUA:
            cho.append(_dong_cho_tin(x.ma, MUA, x.phien_mua, ngay))
        if x.trang_thai in (CHO_MUA, CHO_BAN) and x.phien_ban is not None:
            cho.append(_dong_cho_tin(x.ma, BAN, x.phien_ban, ngay, x.cho_co_phieu))
    khong = [f"• {k.ma}: lệnh {TEN_HANH_DONG[k.hanh_dong].lower()}, {k.ly_do}"
             for k in ket.khong_khop if k not in truoc.khong_khop]

    ra = [f"🧾 Lệnh ảo của bạn, ngày {_ngay_vn(ngay)}:"]
    for ten, cac in (("Vừa khớp mua:", mua), ("Đang giữ:", giu), ("Vừa bán:", ban), ("Chờ khớp:", cho),
                     ("Sàn không nhận:", khong)):
        if cac:
            ra += [ten, *cac]
    if thieu:
        ra.append(f"Chưa tải được giá của {len(thieu)} mã ({', '.join(thieu)}), nên lệnh của mã ấy không có trong "
                  "khối này.")
    if ket.bo_qua:
        ra.append(CAU_DONG_HONG)
    if len(ra) == 1:
        ra.append(CAU_KHONG_CO_LENH)
    if mua or giu or ban:
        ra.append(CAU_GIA_KHOP)
    return "\n".join(ra), bool(thieu)


# ── Bảng hiện ────────────────────────────────────────────────────────
def _ngay_vn(ngay: Optional[str]) -> str:
    return "—" if ngay is None else date.fromisoformat(ngay).strftime("%d/%m/%Y")


def _gio_vn(luc: datetime) -> str:
    return luc.astimezone(VN_TZ).strftime("%d/%m/%Y %H:%M:%S")


def _gia(x: Optional[float]) -> str:
    return "—" if x is None else f"{x:,.0f}"


def bang_dong_tho(dong: list[dict]) -> list[dict]:
    """Các dòng đã ghi, nguyên như sổ — dùng khi CHƯA tải giá."""
    return [{"Mã": d.get("symbol"), "Hành động": TEN_HANH_DONG.get(d.get("hanh_dong"), d.get("hanh_dong")),
             "Giờ ghi": d.get("ghi_luc")} for d in sorted(dong, key=lambda x: x.get("seq") or 0)]


def cac_bang(ket: KetQua, bay_gio: datetime) -> dict:
    """{"cho_khop", "dang_giu", "da_ban", "khong_khop"} → dòng chữ cho app. Không có giá thì gạch."""
    cho, giu, ban = [], [], []
    for x in ket.lenh:
        ban_cho = x.ban_luc is not None and x.trang_thai != DA_BAN
        if x.trang_thai in (CHO_MUA, CHUA_RO):
            cho.append(_dong_cho(x.ma, MUA, x.mua_luc, x.phien_mua, x.trang_thai, bay_gio))
        if ban_cho:
            cho.append(_dong_cho(x.ma, BAN, x.ban_luc, x.phien_ban, x.trang_thai, bay_gio,
                                 han_huy=x.han_huy_ban, cho_co_phieu=x.cho_co_phieu))
        if x.trang_thai in (DANG_GIU, CHO_BAN):
            giu.append({"Mã": x.ma, "Phiên mua": _ngay_vn(x.ngay_vao), "Giá mua": _gia(x.gia_vao),
                        "Ghi chú": "đang chờ bán" if x.trang_thai == CHO_BAN else ""})
        if x.trang_thai == DA_BAN:
            ban.append({"Mã": x.ma, "Phiên mua": _ngay_vn(x.ngay_vao), "Giá mua": _gia(x.gia_vao),
                        "Phiên bán": _ngay_vn(x.ngay_ra), "Giá bán": _gia(x.gia_ra),
                        "Lãi ròng (sau phí)": "—" if x.lai_rong_pct is None else f"{x.lai_rong_pct:+.2f}%"})
    khong = [{"Mã": k.ma, "Lệnh": TEN_HANH_DONG[k.hanh_dong], "Giờ ghi": _gio_vn(k.ghi_luc),
              "Phiên khớp": _ngay_vn(k.phien), "Lý do": k.ly_do} for k in ket.khong_khop]
    return {"cho_khop": cho, "dang_giu": giu, "da_ban": ban, "khong_khop": khong}


def _dong_cho(ma: str, hanh_dong: str, luc: datetime, phien: str, trang_thai: str, bay_gio: datetime,
              *, han_huy: Optional[str] = None, cho_co_phieu: bool = False) -> dict:
    if bay_gio < mo_cua(phien):
        tinh_trang = (f"chờ cổ phiếu về (bán từ phiên T+{T2_PHIEN_BAN})" if cho_co_phieu else "chờ mở cửa")
        if bay_gio < mo_cua(phien if han_huy is None else han_huy):
            tinh_trang += "; còn huỷ được"
    elif trang_thai == CHUA_RO:
        tinh_trang = "chưa tải được giá, không biết đã khớp chưa"
    elif hanh_dong == BAN and trang_thai == CHO_MUA:
        tinh_trang = "chờ lệnh mua khớp trước"
    elif hanh_dong == BAN:
        tinh_trang = "chờ giá đóng cửa; mã tạm ngừng hoặc kịch sàn một giá thì sang phiên sau"
    else:
        tinh_trang = "chờ giá đóng cửa; mã tạm ngừng thì sang phiên mã giao dịch lại"
    return {"Mã": ma, "Lệnh": TEN_HANH_DONG[hanh_dong], "Giờ ghi": _gio_vn(luc), "Phiên khớp": _ngay_vn(phien),
            "Tình trạng": tinh_trang}
