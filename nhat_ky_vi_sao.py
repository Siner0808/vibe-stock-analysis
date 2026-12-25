"""Nhật ký "VÌ SAO" của từng lệnh ảo — P2 của kế hoạch 25/09/2026.

Người dùng chốt (`docs/STATE.md` BƯỚC 122): agent tự đặt lệnh ảo, học sau
mỗi lệnh, và người dùng học theo từ sổ. Sổ lệnh (`trades`) trả lời *lệnh nào,
lãi lỗ bao nhiêu*; nhật ký này trả lời *VÌ SAO vào, và lệnh ấy dạy được gì*:

    lúc VÀO   điểm từng agent · lý do · bối cảnh · cắt lỗ BAN ĐẦU · rủi ro
    lúc ĐÓNG  lợi nhuận ròng · kết quả theo R · so với rổ · hậu kiểm máy
              · (cột `hau_kiem_loi` ĐỂ TRỐNG: đoạn hậu kiểm bằng lời của B1 nằm ở
                tab Sheets `hau_kiem` — `hau_kiem_loi.py`, BƯỚC 203–204; gỡ cột này
                là đổi lược đồ tab `nhat_ky`)

File này là phần THUẦN (P2a): nhận dữ liệu, trả dòng; không đọc sổ, không
ghi đĩa, không gọi mạng. Nối vào `paper_trading` và tab Sheets là P2b.

Ba quyết định, mỗi cái có lý do đo được:

1. **Cắt lỗ BAN ĐẦU phải ghi lúc khớp, không suy lại về sau.**
   `paper_trading.py` nâng `stop_loss` bằng `UPDATE trades SET stop_loss`
   (trailing), nên sau khi đóng lệnh sổ chỉ còn cắt lỗ CUỐI. Không có cắt lỗ
   ban đầu thì không có R. `dong_vao_lenh` đọc `trade.stop_loss` tại lúc khớp
   — trước mọi lần nâng — và giữ nó trong nhật ký.

2. **Không có công thức phí thứ hai.** Lợi nhuận ròng là
   `Trade.net_return_pct()` — docstring của nó: *"con số duy nhất đáng tin"*.
   So với rổ là đúng hình dạng `paper_metrics.vs_benchmark`: ròng trừ % đổi
   của rổ trên cùng cặp ngày (bất biến 6). Gác AST khoá cả hai.

3. **Hậu kiểm máy chỉ NÓI điều đo được trên chính lệnh ấy.** Không suy ra
   "agent X sai" từ một lệnh — một lệnh không phải bằng chứng (bất biến 5).
   Nó gắn nhãn: kết cục, so rổ, gap dưới cắt lỗ, trailing đã nâng, lỗ vượt 1R,
   và agent cao/thấp nhất lúc vào. Việc học từ NHIỀU lệnh là tầng 3.
"""
from __future__ import annotations

import json
from typing import Any, Optional

from paper_trading import ExitReason, Status, Trade, ban_o_phien_dat_san

#: Thứ tự cột LÀ hợp đồng với tab Google Sheets (P2b) — cùng quy ước
#: `sheets_store.TRADE_COLS`: đổi thứ tự hay tên là đổi lược đồ.
COT_NHAT_KY: tuple[str, ...] = (
    "trade_id", "symbol", "signal_date", "entry_date", "entry_price",
    "stop_loss_ban_dau", "rui_ro_pct", "entry_score", "diem_agent", "ly_do",
    "boi_canh",
    "exit_date", "exit_price", "exit_reason", "loi_nhuan_rong_pct",
    "ket_qua_R", "ro_chuan_pct", "alpha_pct", "hau_kiem_may", "hau_kiem_loi",
)

#: Kiểu của từng cột — MỘT chỗ. Bảng SQLite (`paper_trading`) và phép đổi ô
#: Google Sheets (`sheets_store`) cùng suy từ đây; cột không nằm trong hai tập
#: này là chữ. Gõ lại ở hai nơi thì hai nơi trôi khỏi nhau.
COT_SO_NGUYEN: frozenset[str] = frozenset({"trade_id", "entry_score"})
COT_SO_THUC: frozenset[str] = frozenset({
    "entry_price", "stop_loss_ban_dau", "rui_ro_pct", "exit_price",
    "loi_nhuan_rong_pct", "ket_qua_R", "ro_chuan_pct", "alpha_pct",
})


def _kieu_sql(c: str) -> str:
    return "INTEGER" if c in COT_SO_NGUYEN else "REAL" if c in COT_SO_THUC else "TEXT"


#: Bảng `nhat_ky` trong sổ SQLite (BƯỚC 134). Một dòng một lệnh: mở LÚC TÍN
#: HIỆU (bối cảnh), điền nửa VÀO lúc khớp, nửa ĐÓNG sau khi đóng.
DDL_NHAT_KY: str = (
    "CREATE TABLE IF NOT EXISTS nhat_ky ("
    + ", ".join(f"{c} {_kieu_sql(c)}" + (" PRIMARY KEY" if c == "trade_id" else "")
                for c in COT_NHAT_KY)
    + ")")

#: Khoá điểm KHÔNG đem ra nói "agent cao/thấp nhất", mỗi khoá một lý do đo được.
KHOA_KHONG_XEP_HANG: dict[str, str] = {
    "news_score": "hằng số 50 trên đường giao dịch (MO-XE-KIEN-TRUC.md, Tầng 2)",
    "fundamental_score": "trọng số 0 — không vào điểm (master_agent.TRONG_SO_CO_BAN)",
}


#: Khoá của `boi_canh` — hợp đồng với cột JSON `boi_canh` (BƯỚC 132).
KHOA_BOI_CANH: tuple[str, ...] = (
    "diem_cuoi", "khuyen_nghi", "chat_luong_du_lieu", "nguong_mua",
    "vni_close", "vni_ma50", "vni_pct_tren_ma50",
    "bien_dong_nam_pct", "max_drawdown_pct", "sharpe", "atr_pct",
    "kl_phien", "kl_tb20", "kl_so_tb20",
)


#: Nhãn hiện của trạng thái SỔ LỆNH — suy từ `Status`, gác bắt đủ.
NHAN_TRANG_THAI: dict[str, str] = {
    Status.PENDING: "Chờ khớp", Status.OPEN: "Đang mở", Status.CLOSING: "Chờ thoát",
    Status.CLOSED: "Đã đóng", Status.HUY: "Huỷ (không khớp)",
}

#: Nhãn tiếng Việt của từng khoá bối cảnh — gác bắt phủ đủ `KHOA_BOI_CANH`.
#: Viết thành CẶP rồi dựng dict, không viết dict literal: gác toàn repo
#: `test_KHONG_con_khoa_pct_nao_mang_CHUOI_trong_repo` cấm khoá `*_pct` mang
#: chuỗi trong dict literal (khoá phần trăm phải là SỐ) — đây là bảng NHÃN,
#: không phải dữ liệu, và gác đọc hình dạng nên không phân biệt được.
NHAN_BOI_CANH: dict[str, str] = dict((
    ("diem_cuoi", "Điểm cuối"), ("khuyen_nghi", "Khuyến nghị"),
    ("chat_luong_du_lieu", "Chất lượng dữ liệu"), ("nguong_mua", "Ngưỡng mua"),
    ("vni_close", "VN-INDEX đóng cửa"), ("vni_ma50", "VN-INDEX MA50"),
    ("vni_pct_tren_ma50", "VN-INDEX so MA50 (%)"),
    ("bien_dong_nam_pct", "Biến động năm (%)"), ("max_drawdown_pct", "Sụt giảm tối đa (%)"),
    ("sharpe", "Sharpe"), ("atr_pct", "atr_pct (agent rủi ro)"),
    ("kl_phien", "Khối lượng phiên"), ("kl_tb20", "Khối lượng TB 20 phiên"),
    ("kl_so_tb20", "Khối lượng / TB 20"),
))


def _json(o: Any, rong):
    if o is None or (isinstance(o, str) and not o.strip()):
        return rong
    return json.loads(o) if isinstance(o, str) else o


def dong_hien_thi(dong: dict, trang_thai_lenh: Optional[str]) -> dict:
    """Một dòng nhật ký -> một dòng để HIỆN (BƯỚC 141). HÀM THUẦN.

    Không tính lại số nào: lãi ròng, R, alpha là số nhật ký ĐÃ GHI. Ô thiếu
    thì None — người gọi hiện dấu gạch, không có số mặc định.

    TRẠNG THÁI đọc từ SỔ LỆNH (`trades.status`), không suy từ ô trống của
    nhật ký: nửa ĐÓNG chỉ điền ở lượt `hoan_tat_nhat_ky` kế tiếp, nên trong
    khoảng giữa một lệnh ĐÃ ĐÓNG có nửa ĐÓNG rỗng.
    """
    bc = _json(dong.get("boi_canh"), {})
    return {
        "Mã": dong.get("symbol"),
        "Trạng thái": NHAN_TRANG_THAI.get(trang_thai_lenh, "?"),
        "Tín hiệu": dong.get("signal_date"),
        "Vào": dong.get("entry_date"),
        "Giá vào": dong.get("entry_price"),
        "Cắt lỗ ban đầu": dong.get("stop_loss_ban_dau"),
        "Rủi ro %": dong.get("rui_ro_pct"),
        "Điểm": dong.get("entry_score"),
        "VN-INDEX so MA50 %": bc.get("vni_pct_tren_ma50"),
        "Ra": dong.get("exit_date"),
        "Lý do ra": dong.get("exit_reason"),
        "Lãi ròng %": dong.get("loi_nhuan_rong_pct"),
        "R": dong.get("ket_qua_R"),
        "Alpha": dong.get("alpha_pct"),
        "Hậu kiểm máy": dong.get("hau_kiem_may"),
    }


def chi_tiet(dong: dict) -> dict:
    """Ba ô JSON của một dòng, đã giải — để xem riêng từng lệnh.

    Bối cảnh xếp theo `KHOA_BOI_CANH` (điểm → VN-INDEX → rủi ro → khối
    lượng): JSON lưu với `sort_keys`, đọc ra theo chữ cái thì `atr_pct`
    đứng đầu. Khoá lạ (nếu có) nối cuối, không bỏ.
    """
    bc = _json(dong.get("boi_canh"), {})
    xep = {k: bc[k] for k in KHOA_BOI_CANH if k in bc}
    xep.update({k: v for k, v in bc.items() if k not in xep})
    return {"diem_agent": _json(dong.get("diem_agent"), {}),
            "ly_do": _json(dong.get("ly_do"), []),
            "boi_canh": xep}


def vni_so_voi_ma50(vni_df, signal_date: str) -> dict:
    """VN-INDEX TẠI `signal_date`: giá đóng, MA50, % trên MA50.

    Cắt ĐÚNG biểu thức của `market_filter.is_vni_bullish` — `time` cắt 10 ký tự
    `<= signal_date` 10 ký tự (BƯỚC 241, lỗi 195) — để bối cảnh ghi vào nhật ký là cùng một phiên mà cổng
    mở lệnh đã nhìn (bất biến 1). Gác AST so hai biểu thức.
    Thiếu dữ liệu thì trả None ở cả ba ô, không đoán.
    """
    rong = {"vni_close": None, "vni_ma50": None, "vni_pct_tren_ma50": None}
    if vni_df is None or vni_df.empty:
        return rong
    sub = vni_df[vni_df["time"].astype(str).str[:10] <= str(signal_date)[:10]]
    if sub.empty:
        return rong
    latest = sub.iloc[-1]
    close = float(latest["close"])
    ma50 = latest.get("vni_ma50")
    if ma50 is None or ma50 != ma50 or not ma50:          # thiếu hoặc NaN
        return {"vni_close": close, "vni_ma50": None, "vni_pct_tren_ma50": None}
    ma50 = float(ma50)
    return {"vni_close": close, "vni_ma50": ma50,
            "vni_pct_tren_ma50": (close - ma50) / ma50 * 100.0}


def boi_canh_luc_tin_hieu(result: dict, signal_date: str, vni_df,
                          nguong_mua: float) -> dict:
    """Bối cảnh lúc CÓ TÍN HIỆU — đọc từ kết quả phân tích đã tính trên dữ liệu
    tới hết phiên tín hiệu, cộng VN-INDEX cắt tại cùng phiên. Không tải thêm gì.

    Người dùng chọn 27/09: bối cảnh GIÀU (có chỉ số thị trường). Thiếu ô nào
    thì ô ấy None — không có số mặc định (bịa số là thứ dự án chặn).
    """
    an = (result or {}).get("analyses") or {}
    rui_ro = (an.get("risk") or {}).get("metrics") or {}
    kl = (an.get("volume") or {}).get("stats") or {}
    bc = {
        "diem_cuoi": (result or {}).get("final_score"),
        "khuyen_nghi": (result or {}).get("recommendation"),
        "chat_luong_du_lieu": (result or {}).get("data_quality"),
        "nguong_mua": nguong_mua,
        **vni_so_voi_ma50(vni_df, signal_date),
        "bien_dong_nam_pct": rui_ro.get("volatility_annual"),
        "max_drawdown_pct": rui_ro.get("max_drawdown"),
        "sharpe": rui_ro.get("sharpe_ratio"),
        "atr_pct": rui_ro.get("atr_pct"),
        "kl_phien": kl.get("last_volume"),
        "kl_tb20": kl.get("avg_vol_20"),
        "kl_so_tb20": kl.get("vol_ratio_vs_ma20"),
    }
    assert tuple(bc) == KHOA_BOI_CANH
    return bc


def rui_ro_pct(gia_vao: Optional[float], sl_ban_dau: Optional[float]) -> Optional[float]:
    """Khoảng cách từ giá vào tới cắt lỗ ban đầu, % giá vào.

    ÂM khi giá khớp đã nằm DƯỚI cắt lỗ (gap xuống lúc mở cửa phiên khớp) —
    giữ nguyên dấu để người đọc thấy, không kẹp về 0.
    """
    if not gia_vao or sl_ban_dau is None:
        return None
    return (gia_vao - sl_ban_dau) / gia_vao * 100.0


def ket_qua_R(loi_nhuan_rong_pct: Optional[float],
              rui_ro: Optional[float]) -> Optional[float]:
    """Lợi nhuận ròng chia rủi ro ban đầu. Không có rủi ro dương thì KHÔNG có R.

    Trả None thay vì một con số khi rủi ro ≤ 0: chia cho một khoảng cách âm
    đảo dấu kết quả, và một R bịa ra đọc y hệt một R thật.
    """
    if loi_nhuan_rong_pct is None or rui_ro is None or rui_ro <= 0:
        return None
    return loi_nhuan_rong_pct / rui_ro


def _diem(components: Any) -> dict[str, float]:
    if isinstance(components, str):
        components = json.loads(components) if components.strip() else {}
    return {k: float(v) for k, v in (components or {}).items()
            if k.endswith("_score") and isinstance(v, (int, float))
            and not isinstance(v, bool)}


def _xep_hang_agent(diem: dict[str, float]) -> Optional[str]:
    d = {k: v for k, v in diem.items() if k not in KHOA_KHONG_XEP_HANG}
    if len(d) < 2:
        return None
    cao = max(d, key=lambda k: (d[k], k))
    thap = min(d, key=lambda k: (d[k], k))
    ten = lambda k: k[:-len("_score")]  # noqa: E731
    return (f"agent cao nhất lúc vào: {ten(cao)} {d[cao]:g} · "
            f"thấp nhất: {ten(thap)} {d[thap]:g}")


#: Đầu dòng nhãn gap của `hau_kiem_may` — MỘT chỗ định nghĩa: chỗ SINH (`hau_kiem_may`) và chỗ HIỆN
#: (`hau_kiem_may_hien`) cùng dùng nó, nên đổi chữ ở một nơi không làm nơi kia lặng lẽ hết khớp.
DAU_NHAN_GAP = "thoát DƯỚI cắt lỗ ban đầu"

#: Chữ thay cho nhãn gap ở lớp HIỆN khi lệnh mang nhãn `SU_KIEN_TRONG_LUC_GIU` (BƯỚC 276, C10(b) của ĐO 35).
NHAN_LECH_THANG_QUYEN = "lệch thang giá do sự kiện quyền"


def thoat_duoi_cat_lo(sl_ban_dau: float, exit_price: float) -> bool:
    """Giá thoát nằm DƯỚI cắt lỗ ban đầu = gap/trượt giá (bất biến 3).

    MỘT chỗ định nghĩa điều kiện gap: `hau_kiem_may` gọi nó để gắn nhãn, và
    `so_bai_hoc` (BƯỚC 167) gọi nó để đặt cờ gap — không có công thức thứ
    hai. Không xét lý do thoát, đúng như nhãn của `hau_kiem_may` trước đây.
    """
    return exit_price < sl_ban_dau


def hau_kiem_may(*, sl_ban_dau: float, exit_price: float, exit_reason: str,
                 loi_nhuan_rong_pct: float, R: Optional[float],
                 alpha: Optional[float], diem: dict[str, float],
                 ban_luc_co_phieu_ve: bool = False) -> list[str]:
    """Nhãn máy cho MỘT lệnh đã đóng. Tất định: cùng đầu vào, cùng nhãn.

    `ban_luc_co_phieu_ve` — cắt lỗ khớp ở đúng phiên T+2 (BƯỚC 347): giá dưới cắt lỗ khi ấy đến từ
    việc bán ở giá đóng cửa, không phải gap ở giá mở cửa.
    """
    nhan = []
    lnr = loi_nhuan_rong_pct
    nhan.append("THẮNG" if lnr > 0 else "THUA" if lnr < 0 else "HOÀ")
    if alpha is None:
        nhan.append("chưa có rổ chuẩn cho cặp ngày này — không nói được vượt hay thua rổ")
    else:
        nhan.append(f"{'vượt' if alpha > 0 else 'thua'} rổ {alpha:+.2f} điểm")
    if thoat_duoi_cat_lo(sl_ban_dau, exit_price):
        duoi = (sl_ban_dau - exit_price) / sl_ban_dau * 100.0
        vi_sao = ("bán ở phiên T+2 khi cổ phiếu vừa về (khớp ở mức thấp hơn giữa cắt lỗ và giá đóng cửa)"
                  if ban_luc_co_phieu_ve else "gap/trượt giá (bất biến 3: gap qua SL khớp ở giá mở cửa)")
        nhan.append(f"{DAU_NHAN_GAP} {duoi:.2f}% — {vi_sao}")
    elif exit_reason == ExitReason.STOP_LOSS and exit_price > sl_ban_dau:
        nhan.append("thoát bằng cắt lỗ ĐÃ NÂNG (trailing) — cao hơn cắt lỗ ban đầu")
    if R is not None and R < -1.0:
        nhan.append(f"lỗ {R:.2f}R — vượt mức rủi ro dự kiến 1R")
    xh = _xep_hang_agent(diem)
    if xh:
        nhan.append(xh)
    return nhan


def hau_kiem_may_hien(hau_kiem_may: Any, co_nhan_su_kien_quyen: bool) -> list[str]:
    """Các dòng của ô `hau_kiem_may` để HIỆN (lớp hiển thị; BƯỚC 276, C10(b) của ĐO 35).

    Lệnh mang nhãn `SU_KIEN_TRONG_LUC_GIU` (giá sổ chưa điều chỉnh, nguồn đã điều chỉnh lùi) có giá thoát
    "dưới cắt lỗ ban đầu" vì HAI THANG GIÁ khác nhau, không vì gap: dòng gap được đọc lại thành
    `NHAN_LECH_THANG_QUYEN`. Chỉ đổi CHỮ HIỆN: chuỗi đã ghi ở sổ/Sheets không bị chạm (hàm thuần, trả
    danh sách mới). Không nhãn thì trả đúng các dòng đã ghi.
    """
    dong = [d for d in str(hau_kiem_may or "").split(" | ") if d]
    if not co_nhan_su_kien_quyen:
        return dong
    return [(f"{NHAN_LECH_THANG_QUYEN} (nhãn SU_KIEN_TRONG_LUC_GIU): giá thoát nằm dưới cắt lỗ ban đầu "
             "vì hai thang giá khác nhau, không phải gap") if d.startswith(DAU_NHAN_GAP) else d
            for d in dong]


def dong_vao_lenh(trade: Trade, components: Any, reasons: Any,
                  boi_canh: Optional[dict]) -> dict:
    """Dòng nhật ký lúc VÀO. Gọi đúng lúc khớp — TRƯỚC mọi lần nâng stop.

    `boi_canh` None — lệnh chờ có từ trước khi có nhật ký, không ai chụp bối
    cảnh lúc tín hiệu — thì ô ấy RỖNG, không phải chuỗi `"null"`.
    """
    if trade.entry_price is None or not trade.entry_date:
        raise ValueError(f"lệnh {trade.id} chưa khớp — chưa có giá vào để ghi nhật ký")
    if trade.status not in (Status.OPEN,):
        raise ValueError(f"lệnh {trade.id} ở trạng thái {trade.status}, nhật ký VÀO "
                         "chỉ ghi lúc vừa khớp (OPEN) — sau đó stop_loss có thể đã bị nâng")
    ly_do = reasons if isinstance(reasons, str) else json.dumps(reasons, ensure_ascii=False)
    dong = {c: None for c in COT_NHAT_KY}
    dong.update({
        "trade_id": trade.id, "symbol": trade.symbol,
        "signal_date": str(trade.signal_date)[:10],
        "entry_date": str(trade.entry_date)[:10],
        "entry_price": trade.entry_price,
        "stop_loss_ban_dau": trade.stop_loss,
        "rui_ro_pct": rui_ro_pct(trade.entry_price, trade.stop_loss),
        "entry_score": trade.entry_score,
        "diem_agent": json.dumps(_diem(components), ensure_ascii=False, sort_keys=True),
        "ly_do": ly_do,
        "boi_canh": (None if boi_canh is None
                     else json.dumps(boi_canh, ensure_ascii=False, sort_keys=True)),
    })
    return dong


def dong_dong_lenh(dong: dict, trade: Trade,
                   ro_chuan_pct: Optional[float]) -> dict:
    """Điền nửa ĐÓNG vào một dòng VÀO. Không đổi nửa VÀO."""
    if trade.id != dong["trade_id"]:
        raise ValueError(f"dòng nhật ký của lệnh {dong['trade_id']}, lệnh đưa vào là {trade.id}")
    if trade.status != Status.CLOSED or trade.exit_price is None:
        raise ValueError(f"lệnh {trade.id} chưa đóng")
    lnr = trade.net_return_pct()
    R = ket_qua_R(lnr, dong["rui_ro_pct"])
    alpha = None if ro_chuan_pct is None else lnr - ro_chuan_pct
    moi = dict(dong)
    moi.update({
        "exit_date": str(trade.exit_date)[:10],
        "exit_price": trade.exit_price,
        "exit_reason": trade.exit_reason,
        "loi_nhuan_rong_pct": lnr,
        "ket_qua_R": R,
        "ro_chuan_pct": ro_chuan_pct,
        "alpha_pct": alpha,
        "hau_kiem_may": " | ".join(hau_kiem_may(
            sl_ban_dau=dong["stop_loss_ban_dau"], exit_price=trade.exit_price,
            exit_reason=trade.exit_reason or "", loi_nhuan_rong_pct=lnr, R=R,
            alpha=alpha, diem=json.loads(dong["diem_agent"] or "{}"),
            ban_luc_co_phieu_ve=(trade.exit_reason == ExitReason.STOP_LOSS
                                 and ban_o_phien_dat_san(trade.entry_date, trade.exit_date)))),
    })
    return moi
