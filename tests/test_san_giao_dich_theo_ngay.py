"""BƯỚC 326 — sàn của mã phụ thuộc NGÀY: HUT · MBS · PVS · SHS từ HNX sang HOSE ngày 28/12/2026.

Nguồn (lãnh đạo đọc bản gốc 19/12/2026): HOSE 11/12/2026 15:51 "Các quy định giao dịch đối với các cổ
phiếu chuyển sàn từ HNX sang HOSE" (cơ sở Thông tư 139/2025/TT-BTC) và SGGP 11/12/2026 17:30: phiên HOSE đầu
tiên 28/12/2026, phiên HNX cuối 23/12, không giao dịch 24 và 25/12; giờ giao dịch · loại lệnh · biên độ ±7% ·
bước giá giống cổ phiếu HOSE ngay từ phiên đầu; chỉ cổ phiếu NIÊM YẾT HNX chuyển (UPCoM không).

Năm nhóm gác:

1. bảng `san_giao_dich.CHUYEN_SAN` + `tra_san` · `san_cua` (hàm thuần): đúng ranh giới, đúng bốn mã, 67 mã còn lại
   KHÔNG đổi, và một ngày không đọc được thì NỔ (không rơi về một thời kỳ nào);
2. gác AST: mọi nơi gọi `san_cua` · `tra_san` ở mã sản xuất đều truyền NGÀY, và ngày ấy không phải hằng số cũng
   không phải "hôm nay" (bộ kiểm là hàm thuần trên văn bản nguồn nên đột biến được);
3. đường quét 23/12 → 24/12 → 25/12 → 28/12 qua các hàm THẬT của `run_daily` trên nến giả lập;
4. khớp lệnh ngày 28/12: bước giá và biên độ của HOSE; vị thế mở bên HNX giữ nguyên cắt lỗ/chốt lời, đóng bên
   HOSE, và không bị đọc thành sự kiện quyền;
5. công cụ: `kiem_san_giao_dich` so bảng Ở NGÀY HÔM NAY; công cụ đo cũ vẫn tra ra HNX cho dữ liệu cũ.
"""
from __future__ import annotations

import ast
import datetime as dt
import inspect
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.insert(0, str(GOC / "tools"))

import chinh_thang_gia as ct  # noqa: E402
import data_quality  # noqa: E402
import duyet_repo  # noqa: E402
import kiem_san_giao_dich as ks  # noqa: E402
import market_filter  # noqa: E402
import paper_runner as pr  # noqa: E402
import paper_trading as pt  # noqa: E402
import run_daily as rd  # noqa: E402
import san_giao_dich as sg  # noqa: E402
import su_kien_quyen as skq  # noqa: E402
import truot_gia  # noqa: E402
from paper_trading import PaperTradingJournal, Status  # noqa: E402

BON_MA = ("HUT", "MBS", "PVS", "SHS")
NGAY_CHUYEN = "2026-12-28"
NGAY_CHOT_HNX = "2026-12-23"          # phiên HNX cuối cùng


# ─────────────────────────────────────────────────────────────────────
# 1 · bảng chuyển sàn và hàm tra
# ─────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("ma", BON_MA)
@pytest.mark.parametrize("ngay, mong", [
    ("2026-09-29", "HNX"), ("2026-12-22", "HNX"), (NGAY_CHOT_HNX, "HNX"), ("2026-12-27", "HNX"),
    (NGAY_CHUYEN, "HOSE"), ("2026-12-29", "HOSE"), ("2027-06-30", "HOSE"),
])
def test_bon_ma_HNX_sang_HOSE_dung_ranh_gioi_28_12_2026(ma, ngay, mong):
    assert sg.tra_san(ma, ngay) == mong and sg.san_cua(ma, ngay) == mong


def test_67_ma_con_lai_KHONG_DOI_o_moi_ngay_ke_ca_ba_ma_UPCoM():
    for ma, san in sg.BANG_SAN.items():
        if ma in BON_MA:
            continue
        for ngay in ("2026-09-29", NGAY_CHOT_HNX, NGAY_CHUYEN, "2027-06-30"):
            assert sg.tra_san(ma, ngay) == san, (ma, ngay)
    assert [sg.tra_san(m, "2027-06-30") for m in ("ACV", "MSR", "OIL")] == ["UPCOM"] * 3, (
        "UPCoM KHÔNG chuyển: chỉ cổ phiếu niêm yết HNX chuyển sang HOSE")
    assert len(sg.BANG_SAN) - len(BON_MA) == 67


@pytest.mark.parametrize("ngay", [
    "2026-12-27", "2026-12-27 23:59:59", dt.date(2026, 12, 27), dt.datetime(2026, 12, 27, 23, 59),
    pd.Timestamp("2026-12-27 15:00"),
])
def test_moi_kieu_ngay_truoc_28_12_deu_HNX(ngay):
    assert sg.san_cua("PVS", ngay) == "HNX"


@pytest.mark.parametrize("ngay", [
    "2026-12-28", "2026-12-28 00:00:00", dt.date(2026, 12, 28), dt.datetime(2026, 12, 28, 0, 0),
    pd.Timestamp("2026-12-28"), pd.Timestamp("2026-12-28 09:15"),
])
def test_moi_kieu_ngay_tu_28_12_deu_HOSE(ngay):
    assert sg.san_cua("PVS", ngay) == "HOSE"


@pytest.mark.parametrize("hong", [None, pd.NaT, float("nan"), "", "   ", "abc", "2026-13-40",
                                  "2026-12-2", 20261228, np.datetime64("2026-12-28"), b"2026-12-28", []])
def test_ngay_khong_doc_duoc_thi_NO_khong_roi_ve_mot_thoi_ky(hong):
    for ham in (sg.tra_san, sg.san_cua):
        with pytest.raises(ValueError):
            ham("PVS", hong)
    with pytest.raises(ValueError):
        sg.tra_san("ZZZ", hong)           # ngày được kiểm TRƯỚC mã: mã ngoài bảng cũng nổ
    with pytest.raises(ValueError):
        sg.chuan_hoa_ngay(hong)


def test_ngay_la_doi_so_BAT_BUOC_khong_co_mac_dinh():
    for ham in (sg.tra_san, sg.san_cua):
        p = inspect.signature(ham).parameters
        assert list(p) == ["ma", "ngay"] and p["ngay"].default is inspect.Parameter.empty
        with pytest.raises(TypeError):
            ham("PVS")


def test_ma_ngoai_bang_giu_hanh_vi_cu_o_moi_ngay():
    assert sg.tra_san("ZZZ", NGAY_CHUYEN) is None
    assert sg.san_cua("ZZZ", NGAY_CHUYEN) == "HOSE" == sg.san_cua("ZZZ", "2026-01-01")


def test_bang_chuyen_san_co_ngay_nguon_va_noi_voi_bang_chup_khong_mau_thuan():
    ds = sg.CHUYEN_SAN
    assert sorted(c.ma for c in ds) == sorted(BON_MA) and all(c.tu_ngay == NGAY_CHUYEN for c in ds)
    assert [c.tu_ngay for c in ds] == sorted(c.tu_ngay for c in ds), "xếp theo ngày tăng dần"
    hien = dict(sg.BANG_SAN)                       # chạy bảng theo thứ tự: mỗi dòng phải NỐI với sàn ngay trước nó
    for c in ds:
        assert c.ma in sg.BANG_SAN, c
        assert dt.date.fromisoformat(c.tu_ngay).isoformat() == c.tu_ngay
        assert c.tu_san == hien[c.ma], f"{c.ma}: dòng nói chuyển TỪ {c.tu_san} nhưng ngay trước đó là {hien[c.ma]}"
        assert c.den_san in sg.SAN_HOP_LE and c.den_san != c.tu_san
        assert "139/2025/TT-BTC" in c.nguon and "28/12/2026" in c.nguon, "dòng phải mang nguồn"
        hien[c.ma] = c.den_san


def test_ban_chup_BANG_SAN_khong_bi_sua_vi_no_la_anh_chup_29_09():
    assert sg.NGAY_CHUP == "2026-09-29"
    assert [m for m, s in sg.BANG_SAN.items() if s == "HNX"] == ["HUT", "MBS", "PVS", "SHS"]


# ─────────────────────────────────────────────────────────────────────
# 2 · gác AST: mọi nơi gọi đều truyền NGÀY của dữ kiện đang xử lý
# ─────────────────────────────────────────────────────────────────────

TEN_HAM_TRA = {"san_cua", "tra_san"}
#: ngày "hôm nay" dưới mọi dạng: hàm đồng hồ và các tên biến quen dùng cho nó
NGUON_HOM_NAY = {"today", "now", "utcnow", "now_vn", "today_vn", "fromtimestamp"}
TEN_BIEN_HOM_NAY = {"hom_nay", "today", "bay_gio", "now_time"}


def _ten_goi(node: ast.Call) -> str | None:
    f = node.func
    return f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else None)


def _la_hom_nay(a: ast.AST) -> bool:
    for n in ast.walk(a):
        if isinstance(n, ast.Call) and _ten_goi(n) in NGUON_HOM_NAY:
            return True
        if isinstance(n, ast.Name) and n.id in TEN_BIEN_HOM_NAY:
            return True
    return False


def soat_loi_goi(nguon: str, ten_file: str = "<nguon>") -> list[str]:
    """Hàm THUẦN trên văn bản. Mọi lời gọi `san_cua(...)` / `tra_san(...)` phải có ĐÚNG hai đối số vị trí,
    và đối số thứ hai không phải hằng số, không phải "hôm nay"."""
    loi = []
    cay = ast.parse(nguon)
    for n in ast.walk(cay):
        if not (isinstance(n, ast.Call) and _ten_goi(n) in TEN_HAM_TRA):
            continue
        if len(n.args) != 2 or n.keywords or any(isinstance(a, ast.Starred) for a in n.args):
            loi.append(f"{ten_file}:{n.lineno}: {_ten_goi(n)}() không có đúng HAI đối số vị trí (mã, ngày)")
            continue
        ngay = n.args[1]
        if isinstance(ngay, ast.Constant):
            loi.append(f"{ten_file}:{n.lineno}: {_ten_goi(n)}() nhận HẰNG SỐ {ngay.value!r} làm ngày")
        elif _la_hom_nay(ngay):
            loi.append(f"{ten_file}:{n.lineno}: {_ten_goi(n)}() nhận 'hôm nay' làm ngày — phải là ngày "
                       f"của nến/lệnh/cửa sổ đang xử lý")
    return loi


def _ma_san_xuat() -> list[Path]:
    bo = {"tests", ".venv", ".git", "node_modules", "__pycache__", "scratch"}
    return [p for p in duyet_repo.duyet(GOC, "*.py") if not (set(p.relative_to(GOC).parts) & bo)]


def test_moi_noi_goi_san_cua_tra_san_o_ma_san_xuat_deu_truyen_ngay_cua_du_kien():
    loi, so_goi = [], 0
    for p in _ma_san_xuat():
        if p.name == "san_giao_dich.py":
            continue
        nguon = p.read_text(encoding="utf-8")
        so_goi += sum(1 for n in ast.walk(ast.parse(nguon))
                      if isinstance(n, ast.Call) and _ten_goi(n) in TEN_HAM_TRA)
        loi += soat_loi_goi(nguon, p.relative_to(GOC).as_posix())
    assert so_goi >= 25, f"tiền đề gãy: chỉ thấy {so_goi} lời gọi (đang quét đúng cây?)"
    assert not loi, "\n".join(loi)


@pytest.mark.parametrize("nguon, ten", [
    ("san_cua(sym)", "không có đúng HAI"),
    ("tra_san(ma)", "không có đúng HAI"),
    ("san_cua(sym, '2026-12-28')", "HẰNG SỐ"),
    ("san_cua(sym, NGAY)", None),                        # Name khác: hợp lệ
    ("san_cua(sym, date.today())", "hôm nay"),
    ("san_cua(sym, datetime.now())", "hôm nay"),
    ("san_cua(sym, now_vn().strftime('%Y-%m-%d'))", "hôm nay"),
    ("san_cua(sym, pd.Timestamp.now())", "hôm nay"),
    ("san_cua(sym, hom_nay)", "hôm nay"),
    ("san_cua(sym, ngay=d)", "không có đúng HAI"),
    ("san_cua(sym, d, e)", "không có đúng HAI"),
    ("sg.san_cua(sym, d)", None),
    ("sg.tra_san(sym, str(row['time'])[:10])", None),
])
def test_bo_soat_bat_dung_loi_goi(nguon, ten):
    loi = soat_loi_goi(nguon)
    if ten is None:
        assert loi == [], loi
    else:
        assert len(loi) == 1 and ten in loi[0], loi


def _ham(cay: ast.Module, ten: str) -> ast.FunctionDef:
    r = [n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == ten]
    assert len(r) == 1, f"tiền đề gãy: {ten} xuất hiện {len(r)} lần"
    return r[0]


def _goi(cay: ast.AST, ten: str) -> list[ast.Call]:
    return [n for n in ast.walk(cay) if isinstance(n, ast.Call) and _ten_goi(n) == ten]


def _doi_so(call: ast.Call, ten: str | None, i: int | None = None) -> ast.AST | None:
    kw = next((k.value for k in call.keywords if k.arg == ten), None) if ten else None
    return kw if kw is not None else (call.args[i] if i is not None and len(call.args) > i else None)


def test_vong_quet_run_daily_tra_san_theo_NGAY_CUA_NEN_va_collect_theo_NGAY_QUET():
    cay = ast.parse((GOC / "run_daily.py").read_text(encoding="utf-8"))
    ham = _ham(cay, "execute_daily_scan")
    gan = [n for n in ast.walk(ham) if isinstance(n, ast.Assign) and any(
        isinstance(t, ast.Name) and t.id == "ngay_nen" for t in n.targets)]
    assert len(gan) == 1 and ast.unparse(gan[0].value) == "str(df['time'].iloc[-1])[:10]", (
        "ngay_nen phải là NGÀY của nến cuối sau khi đã bỏ nến dở, tính một lần")

    def la_sc(node, ngay):
        return (isinstance(node, ast.Call) and _ten_goi(node) == "san_cua" and len(node.args) == 2
                and isinstance(node.args[0], ast.Name) and node.args[0].id == "sym"
                and isinstance(node.args[1], ast.Name) and node.args[1].id == ngay)
    assert any(la_sc(_doi_so(c, "exchange"), "end_date") for c in _goi(ham, "collect")), (
        "collect(exchange=) chưa biết nến cuối: dùng ngày CUỐI CỬA SỔ (end_date)")
    for ten, i, kw in (("run_session", 5, None), ("ghi_ke_hoach_tin_hieu", 4, None),
                       ("chinh_thang_mot_ma", None, "san")):
        goi = _goi(ham, ten)
        assert len(goi) == 1, f"tiền đề gãy: {ten} xuất hiện {len(goi)} lần"
        assert la_sc(_doi_so(goi[0], kw, i), "ngay_nen"), (
            f"{ten}(…, san_cua(sym, ngay_nen), …): sàn phải tra theo ngày của NẾN đang xử lý")


# ─────────────────────────────────────────────────────────────────────
# 3 · đường quét 23/12 → 24/12 → 25/12 → 28/12 qua các hàm THẬT của run_daily
# ─────────────────────────────────────────────────────────────────────

DOI_CHUNG = ("ACB", "FPT", "MSR")        # HOSE · HOSE · UPCoM: có nến mọi phiên
CA_RO = BON_MA + DOI_CHUNG
THANG_GIAO_DICH = [d for d in pd.bdate_range("2026-10-01", "2026-12-31").strftime("%Y-%m-%d")]
MO_28 = 20.03                              # nghìn đồng: hợp lệ trên lưới 10đ/50đ của HOSE, KHÔNG hợp lệ ở 100đ HNX


def _khung(ma: str, mo_28: float = MO_28, dong_28: float = 20.2, thap_28: float = 19.9,
           cao_28: float = 20.6) -> pd.DataFrame:
    """Nến nghìn đồng như cache: phẳng ở 20.0 tới hết 23/12, phiên 28/12 theo tham số.
    Bốn mã chuyển sàn KHÔNG có nến 24 và 25/12 (không giao dịch); mọi mã khác có nến mọi phiên."""
    ngay = [d for d in THANG_GIAO_DICH if d <= NGAY_CHUYEN
            and not (ma in BON_MA and d in ("2026-12-24", "2026-12-25"))]
    n = len(ngay)
    o, h, l, c = [20.0] * n, [20.0] * n, [20.0] * n, [20.0] * n
    o[-1], h[-1], l[-1], c[-1] = mo_28, cao_28, thap_28, dong_28
    return pd.DataFrame({"time": ngay, "open": o, "high": h, "low": l, "close": c,
                         "volume": [3_000_000.0] * n})


def _kq_diem(diem: float = 70.0, gia: float = 20_000.0) -> dict:
    return {"final_score": diem, "recommendation": "MUA", "data_quality": "OK",
            "score_breakdown": {}, "key_reasons": [],
            "analyses": {"risk": {"recommendations": {
                "entry_price": gia, "stop_loss_price": gia * 0.95, "take_profit_price": gia * 1.2}}}}


@pytest.fixture
def moi_truong(monkeypatch):
    monkeypatch.setattr(market_filter, "is_vni_bullish", lambda *a, **k: True)
    monkeypatch.setattr(market_filter, "get_vni_df", lambda: None)
    monkeypatch.setattr(pt, "CHO_PHEP_MO_LENH_MOI", True)
    monkeypatch.setattr(pt, "MO_PHONG_TRUOT_GIA", True)
    monkeypatch.setattr(pr, "_analyze", lambda *a, **k: _kq_diem())


def _quet(so: PaperTradingJournal, ngay: str, khung: dict[str, pd.DataFrame]) -> dict:
    """MỘT lượt quét sau đóng cửa ngày `ngay` trên khung giả — CÙNG các hàm với vòng của
    `run_daily.execute_daily_scan` (gác AST ở trên canh rằng vòng thật có đúng hình dạng này)."""
    now_time = dt.datetime.fromisoformat(f"{ngay}T16:00:00")
    ra = {"da_xu_ly": [], "quet_duoc": 0, "ke_hoach": {}, "nen_cuoi": {}, "san": {}}
    for sym, day in khung.items():
        df = day[day["time"] <= ngay].reset_index(drop=True)
        if (len(df) and data_quality.nen_cuoi_dang_do(df["time"].iloc[-1], now_time)):
            df = df.iloc[:-1]
        ngay_nen = str(df["time"].iloc[-1])[:10]
        row = df.iloc[-1]
        bar = {k: float(row[k]) for k in ("open", "high", "low", "close", "volume")}
        ct.chinh_thang_mot_ma(so, sym, df, ngay, nguon="gia-lap", san=sg.san_cua(sym, ngay_nen),
                              ghi=lambda s: None)
        s = rd.tra_nen_da_xu_ly(so, sym, str(row["time"]))
        if s is None:
            s = pr.run_session(so, sym, df, bar, str(row["time"]), sg.san_cua(sym, ngay_nen), 62.0)
        else:
            ra["da_xu_ly"].append(sym)
        kh = rd.ghi_ke_hoach_tin_hieu(so, sym, df, s.get("final_score"), sg.san_cua(sym, ngay_nen),
                                      now_time, ngay_nen)
        ra["ke_hoach"][sym] = kh[0]
        ra["nen_cuoi"][sym] = ngay_nen
        ra["san"][sym] = sg.san_cua(sym, ngay_nen)
        ra["quet_duoc"] += 1
    return ra


def _so_that() -> PaperTradingJournal:
    return PaperTradingJournal(":memory:", cho_phep_so_that=True)


def _dem_quyet_dinh(so: PaperTradingJournal) -> dict[str, int]:
    return {r["symbol"]: r["n"] for r in so.db.execute(
        "SELECT symbol, COUNT(*) AS n FROM decisions GROUP BY symbol")}


def _anh_chup(so: PaperTradingJournal, ma: str) -> dict:
    return {"trades": [dict(r) for r in so.db.execute("SELECT * FROM trades WHERE symbol=? ORDER BY id", (ma,))],
            "decisions": [dict(r) for r in so.db.execute(
                "SELECT * FROM decisions WHERE symbol=? ORDER BY seq", (ma,))],
            "nhat_ky": [dict(r) for r in so.db.execute("SELECT * FROM nhat_ky WHERE symbol=? ORDER BY trade_id", (ma,))]}


def test_24_va_25_12_bon_ma_khong_co_nen_moi_nen_khong_co_quyet_dinh_thu_hai_va_67_ma_con_lai_chay_binh_thuong(
        moi_truong):
    khung = {m: _khung(m) for m in CA_RO}
    so = _so_that()
    l23 = _quet(so, NGAY_CHOT_HNX, khung)
    assert {l23["nen_cuoi"][m] for m in CA_RO} == {NGAY_CHOT_HNX} and l23["da_xu_ly"] == []
    assert {l23["san"][m] for m in BON_MA} == {"HNX"}, "23/12 còn là phiên HNX"
    pvs_23 = _anh_chup(so, "PVS")
    assert len(pvs_23["decisions"]) == 1 and [t["status"] for t in pvs_23["trades"]] == ["PENDING"], (
        "tiền đề gãy: tín hiệu 23/12 phải sinh MỘT lệnh chờ cho PVS")
    assert pvs_23["trades"][0]["exchange"] == "HNX"
    truoc = _dem_quyet_dinh(so)
    cu = {m: _anh_chup(so, m) for m in BON_MA}

    for ngay in ("2026-12-24", "2026-12-25"):
        lan = _quet(so, ngay, khung)
        # bốn mã: nến cuối vẫn là 23/12 (HNX) — đã xử lý, bỏ qua; KHÔNG quyết định thứ hai, KHÔNG kế hoạch thứ hai
        assert lan["da_xu_ly"] == list(BON_MA), (ngay, lan["da_xu_ly"])
        assert {lan["nen_cuoi"][m] for m in BON_MA} == {NGAY_CHOT_HNX}
        assert {lan["ke_hoach"][m] for m in BON_MA} == {"trung"}, lan["ke_hoach"]
        for m in BON_MA:
            assert _anh_chup(so, m) == cu[m], f"{m} {ngay}: lượt quét không có nến mới KHÔNG được đổi sổ"
        # các mã còn lại có nến 24 và 25/12 nên được xử lý như mọi phiên
        assert all(lan["nen_cuoi"][m] == ngay for m in DOI_CHUNG), lan["nen_cuoi"]
        assert not set(DOI_CHUNG) & set(lan["da_xu_ly"])
        # chuông "quét được bao nhiêu mã": bốn mã vẫn được đếm là quét được (nến đã xử lý), không rơi vào bo_qua
        assert lan["quet_duoc"] == len(CA_RO)
        assert rd.canh_bao_nguon(lan["quet_duoc"], {}, len(CA_RO)) == ""
    sau = _dem_quyet_dinh(so)
    assert all(sau[m] == truoc[m] for m in BON_MA), (truoc, sau)
    assert all(sau[m] == truoc[m] + 2 for m in DOI_CHUNG), "mã còn lại: thêm đúng hai quyết định (24 và 25/12)"


def test_24_va_25_12_khong_co_chuong_nao_doc_mot_ma_le_cua_bon_ma():
    # `chuong_nguon_dung` · `lich_giao_dich.chan_doan` đọc chuỗi VN-INDEX, không đọc mã nào của rổ
    cay = ast.parse((GOC / "tools" / "chuong_nguon_dung.py").read_text(encoding="utf-8"))
    chuoi = {n.value for n in ast.walk(cay) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    ten = {n.id for n in ast.walk(cay) if isinstance(n, ast.Name)} | {
        n.attr for n in ast.walk(cay) if isinstance(n, ast.Attribute)}
    assert "VNINDEX" in chuoi
    assert not ({"san_giao_dich", "BANG_SAN", "CUSTOM_WATCHLIST_SYMBOLS", "san_cua", "tra_san"} & (ten | chuoi))
    # `chan_doan` nhận (nến VN-INDEX mới nhất, hôm nay): hai chuỗi ngày, không biết mã nào
    assert list(inspect.signature(__import__("lich_giao_dich").chan_doan).parameters) == ["nen_moi_nhat", "hom_nay"]


@pytest.mark.parametrize("as_of", ["2026-12-24", "2026-12-25"])
def test_nen_cuoi_23_12_chua_bi_bao_STALE_o_hai_ngay_quet_24_va_25_12(as_of):
    """Hai ngày quét của lịch cron (thứ Hai–Sáu). Cuối tuần 26–27/12 không quét; `STALE` ở ngưỡng 4 ngày lịch
    là WARN và là ngưỡng sẵn của `data_quality` (cuối tuần + một ngày lễ), không do bài này đặt."""
    df = _khung("PVS")
    df = df[df["time"] <= NGAY_CHOT_HNX]
    rep = data_quality.validate_ohlcv(df, "PVS", sg.san_cua("PVS", NGAY_CHOT_HNX), as_of=as_of)
    assert "STALE" not in {i.code for i in rep.issues}, [(i.code, i.message) for i in rep.issues]


def test_nen_28_12_sau_hai_phien_nghi_khong_bi_PRICE_JUMP_o_ca_hai_cach_goi_san():
    for san in ("HNX", "HOSE"):
        rep = data_quality.validate_ohlcv(_khung("PVS"), "PVS", san, as_of="2026-12-28")
        assert "PRICE_JUMP" not in {i.code for i in rep.issues}, san


# ─────────────────────────────────────────────────────────────────────
# 4 · khớp lệnh ngày 28/12: bước giá và biên độ của HOSE; vị thế mang sang
# ─────────────────────────────────────────────────────────────────────

def _lenh_cho(so, tin_hieu, ma="PVS"):
    tid = so.consider_entry(ma, tin_hieu, _kq_diem(), exchange=sg.san_cua(ma, tin_hieu), buy_threshold=50.0)
    assert tid is not None, "TIỀN ĐỀ gãy: consider_entry không mở lệnh chờ"
    return tid


NEN_KHOP = {"high": 20_600.0, "low": 19_900.0, "volume": 30_000_000.0, "tham_chieu": 20_000.0}


def test_lenh_dat_o_tin_hieu_23_12_khop_o_28_12_theo_BUOC_GIA_HOSE_con_lenh_cung_hinh_o_23_12_theo_HNX(moi_truong):
    """Cùng nến, cùng giá mở 20.030đ: trên lưới HNX (100đ) làm tròn lên 20.100đ, trên lưới HOSE (50đ) 20.050đ."""
    gia = {}
    for tin_hieu, phien in (("2026-12-22", NGAY_CHOT_HNX), (NGAY_CHOT_HNX, NGAY_CHUYEN)):
        so = PaperTradingJournal(":memory:")
        _lenh_cho(so, tin_hieu)
        assert so.fill_pending("PVS", phien, 20_030.0, dict(NEN_KHOP)) == 1
        t = so.all_trades()[0]
        assert t.status == Status.OPEN
        gia[phien] = float(t.entry_price)
    assert gia[NGAY_CHOT_HNX] == 20_100.0 and gia[NGAY_CHUYEN] == 20_050.0, gia
    assert gia[NGAY_CHOT_HNX] % 100 == 0 and gia[NGAY_CHUYEN] % 50 == 0 and gia[NGAY_CHUYEN] % 100 != 0


def test_khoa_bien_theo_BIEN_DO_cua_san_o_ngay_cua_nen_nen_mot_gia_cong_6_5_phan_tram():
    """+6,5% một giá so với tham chiếu: 0,9 × 7% = 6,3% nên là KỊCH TRẦN ở HOSE; 0,9 × 10% = 9% nên KHÔNG ở HNX."""
    nen = {"open": 21_300.0, "high": 21_300.0, "low": 21_300.0, "close": 21_300.0, "volume": 50_000.0,
           "tham_chieu": 20_000.0}
    khoa = PaperTradingJournal._khoa_bien
    assert khoa("PVS", nen, NGAY_CHOT_HNX) is None and khoa("PVS", nen, "2026-12-27") is None
    assert khoa("PVS", nen, NGAY_CHUYEN) == "KICH_TRAN" and khoa("PVS", nen, "2027-01-04") == "KICH_TRAN"
    assert khoa("ACB", nen, NGAY_CHOT_HNX) == "KICH_TRAN", "mã HOSE sẵn: không đổi"


def test_lenh_mua_dat_o_23_12_gap_kich_tran_HOSE_ngay_28_12_bi_HUY(moi_truong):
    nen = {"open": 21_300.0, "high": 21_300.0, "low": 21_300.0, "close": 21_300.0, "volume": 50_000.0,
           "tham_chieu": 20_000.0}
    so = PaperTradingJournal(":memory:")
    _lenh_cho(so, NGAY_CHOT_HNX)
    assert so.fill_pending("PVS", NGAY_CHUYEN, 21_300.0, nen) == 0
    t = so.all_trades()[0]
    assert t.status == Status.HUY and t.exit_reason == pt.LY_DO_KICH_TRAN
    so2 = PaperTradingJournal(":memory:")
    _lenh_cho(so2, "2026-12-22")
    assert so2.fill_pending("PVS", NGAY_CHOT_HNX, 21_300.0, dict(nen)) == 1, "cùng nến ở phiên HNX: không khoá"


def test_moi_boi_100d_la_gia_hop_le_tren_luoi_HOSE_nen_cat_lo_chot_loi_lam_tron_100d_o_HNX_van_dung_sau_khi_sang():
    for p in range(100, 400_000, 100):
        assert p % truot_gia.buoc_gia(p, "HOSE") == 0, p
    assert [truot_gia.buoc_gia(p, "HOSE") for p in (9_990, 10_000, 49_950, 50_000)] == [10, 50, 50, 100]


def _vi_the_hnx_mo(so: PaperTradingJournal) -> pt.Trade:
    """Lệnh MỞ bên HNX: tín hiệu 21/12, khớp 22/12 ở 20.000; cắt lỗ 19.000, chốt lời 24.000."""
    so.db.execute(
        "INSERT INTO trades (id, symbol, exchange, signal_date, entry_date, entry_price, stop_loss, take_profit,"
        " size_pct, status, entry_score) VALUES (1,'PVS','HNX','2026-12-21','2026-12-22',20000.0,19000.0,"
        "24000.0,5.0,'OPEN',70)")
    so.db.commit()
    return so.all_trades()[0]


def test_vi_the_mo_o_HNX_giu_nguyen_cat_lo_chot_loi_khi_sang_HOSE_va_dong_o_28_12_theo_gia_HOSE(moi_truong):
    so = _so_that()
    t0 = _vi_the_hnx_mo(so)
    bien_dong = _khung("PVS", mo_28=20.0, dong_28=20.0, thap_28=19.8, cao_28=20.2)
    _quet(so, NGAY_CHOT_HNX, {"PVS": bien_dong})
    _quet(so, NGAY_CHUYEN, {"PVS": bien_dong})
    t = so.all_trades()[0]
    assert (t.status, float(t.stop_loss), float(t.take_profit)) == (Status.OPEN, 19_000.0, 24_000.0), (
        "đổi sàn KHÔNG được chạm cắt lỗ / chốt lời của vị thế đang mở")
    assert float(t.entry_price) == float(t0.entry_price) == 20_000.0
    for gia in (t.stop_loss, t.take_profit):
        assert float(gia) % truot_gia.buoc_gia(float(gia), "HOSE") == 0, "giá bội 100đ vẫn nằm trên lưới HOSE"


def test_vi_the_HNX_dong_o_28_12_gia_nam_tren_luoi_HOSE_va_khong_bi_doc_thanh_su_kien_quyen(moi_truong):
    so = _so_that()
    _vi_the_hnx_mo(so)
    # nến 28/12 chạm cắt lỗ 19.000 bên trong biên độ HOSE (tham chiếu 20.000 → sàn 18.600): mở 19.5, thấp 18.9
    khung = _khung("PVS", mo_28=19.5, dong_28=19.2, thap_28=18.9, cao_28=19.6)
    _quet(so, NGAY_CHOT_HNX, {"PVS": khung})
    ev = ct.chinh_thang_mot_ma(so, "PVS", khung, NGAY_CHUYEN, nguon="gia-lap",
                               san=sg.san_cua("PVS", NGAY_CHUYEN), ghi=lambda s: None)
    assert [e["trang_thai"] for e in ev] == [ct.BINH_THUONG] and not ev[0]["canh_bao"], (
        "chuyển sàn là chuyển NHÃN sàn, giá không đổi thang: f = 1")
    _quet(so, NGAY_CHUYEN, {"PVS": khung})
    t = so.all_trades()[0]
    assert t.status == Status.CLOSED and str(t.exit_date)[:10] == NGAY_CHUYEN
    assert float(t.exit_price) % 50 == 0 and float(t.exit_price) <= 19_000.0
    # nhãn sự kiện quyền của máy: giá vào 20.000 ở nến 22/12 (mở 20.0), giá ra trong nến 28/12 → SẠCH
    nen = skq.dung_nen(khung["time"], khung["open"], khung["low"], khung["high"], 1000.0)
    lenh = {"entry_date": "2026-12-22", "entry_price": 20_000.0, "exit_date": NGAY_CHUYEN,
            "exit_price": float(t.exit_price)}
    kq = skq.kiem_lenh(lenh, nen, da_dong=True)
    assert kq.trang_thai == skq.SACH, kq
    # máy dò "chưa điều chỉnh" không kêu ở nến 28/12 (cao 19.600 ≫ 20.000 × 0,93 × 0,98 = 18.228)
    assert ct.may_do_chua_dieu_chinh(khung, 1000.0, "HOSE", NGAY_CHUYEN) == []


def _khung_kich_san(ngay_cuoi: str) -> pd.DataFrame:
    """Phẳng ở 20.0 rồi MỘT phiên một giá 18.7 (−6,5% so tham chiếu 20.0) ở `ngay_cuoi`."""
    ngay = [d for d in THANG_GIAO_DICH if d <= ngay_cuoi and not (d in ("2026-12-24", "2026-12-25"))]
    n = len(ngay)
    g = [20.0] * (n - 1) + [18.7]
    return pd.DataFrame({"time": ngay, "open": g, "high": g, "low": g, "close": g, "volume": [50_000.0] * n})


def test_cat_lo_o_phien_kich_san_mot_gia_chi_bi_khoa_khi_ngay_cua_nen_la_HOSE(moi_truong):
    """−6,5% một giá: kịch sàn ở HOSE (0,9 × 7% = 6,3%) nên lệnh cắt lỗ KHÔNG khớp; ở HNX (9%) thì khớp."""
    ra = {}
    for ngay in (NGAY_CHOT_HNX, NGAY_CHUYEN):
        so = _so_that()
        _vi_the_hnx_mo(so)
        _quet(so, ngay, {"PVS": _khung_kich_san(ngay)})
        ra[ngay] = so.all_trades()[0].status
    assert ra == {NGAY_CHOT_HNX: Status.CLOSED, NGAY_CHUYEN: Status.OPEN}, ra


def test_lenh_ban_theo_tin_hieu_CLOSING_o_phien_kich_san_chi_bi_khoa_khi_ngay_cua_nen_la_HOSE(moi_truong):
    nen = {"open": 18_700.0, "high": 18_700.0, "low": 18_700.0, "close": 18_700.0, "volume": 50_000.0,
           "tham_chieu": 20_000.0}
    ra = {}
    for tin_hieu, phien in (("2026-12-22", NGAY_CHOT_HNX), (NGAY_CHOT_HNX, NGAY_CHUYEN)):
        so = _so_that()
        _vi_the_hnx_mo(so)
        so.db.execute("UPDATE trades SET status='CLOSING', exit_date=? WHERE id=1", (tin_hieu,))
        so.db.commit()
        ra[phien] = so.fill_closing("PVS", phien, 18_700.0, dict(nen))
    assert ra == {NGAY_CHOT_HNX: 1, NGAY_CHUYEN: 0}, ra


@pytest.mark.parametrize("den, mong", [(NGAY_CHOT_HNX, "HNX"), (NGAY_CHUYEN, "HOSE")])
def test_cac_duong_tai_gia_truyen_san_theo_NGAY_CUOI_cua_cua_so(monkeypatch, den, mong):
    """`collect(exchange=)` của bốn nơi tải giá ngoài vòng quét: sàn tra ở ngày cuối cửa sổ tải."""
    import importlib.util

    import data_collectors
    import nen_su_kien_quyen

    def nap(duong, ten):
        # `keo_bang_gia` · `hau_kiem_loi` · `cham_xac_nhan` có HAI bản trùng tên (gốc repo và `tools/`), và thứ tự
        # `sys.path` do file test khác quyết định: nạp đúng bản theo ĐƯỜNG DẪN, và đặt gốc repo lên đầu để
        # `import cham_xac_nhan` bên trong nó cũng trúng bản gốc (hoàn tra bằng `monkeypatch`).
        monkeypatch.syspath_prepend(str(GOC))
        monkeypatch.delitem(sys.modules, "cham_xac_nhan", raising=False)
        dac = importlib.util.spec_from_file_location(ten, GOC / duong)
        mo = importlib.util.module_from_spec(dac)
        dac.loader.exec_module(mo)
        return mo
    keo_bang_gia = nap("keo_bang_gia.py", "keo_bang_gia_goc")
    hau_kiem_loi = nap("tools/hau_kiem_loi.py", "hau_kiem_loi_dung_cu")
    hoi = []

    def collect(self, ma, tu, den_, exchange="HOSE", **k):
        hoi.append(exchange)
        return {"status": "OK", "df": _khung(ma), "source": "gia-lap"}
    monkeypatch.setattr(data_collectors.VNStockCollectorAgent, "collect", collect)
    keo_bang_gia.lay_mac_dinh("PVS", "2026-10-01", den)
    nen_su_kien_quyen.tai_that("PVS", "2026-10-01", den)
    tai = hau_kiem_loi._tai_gia_that("2026-10-01", den)
    tai("PVS")
    assert hoi == [mong] * 3, hoi


def test_ngay_hong_o_duong_khop_NO_khong_bi_nuot_thanh_khong_khop_hay_khong_truot_gia(moi_truong):
    so = PaperTradingJournal(":memory:")
    nen = dict(NEN_KHOP)
    for hong in (None, "", "khong-phai-ngay"):
        with pytest.raises(ValueError):
            so._khop_that("PVS", 20_030.0, 5.0, nen, hong)
        with pytest.raises(ValueError):
            so._gia_ban_that(20_000.0, 5.0, {"volume": 3e6, "high": 20.6e3, "low": 19.9e3}, "PVS", hong)
        with pytest.raises(ValueError):
            so._khoa_bien("PVS", nen, hong)


# ─────────────────────────────────────────────────────────────────────
# 4b · bộ phát lại của sân đấu (`san_dau`): sàn tra theo NGÀY của phiên, lệnh mang sang theo ngày tín hiệu
# ─────────────────────────────────────────────────────────────────────

def _cau_hinh_khong_cong():
    return pt.CauHinhVao(cho_phep_mo_lenh_moi=True, buy_threshold=62, tran_von_cam_ket_pct=100.0,
                         cong_vni_bat=False, do_rong_nguong=0, nghi_sau_lo_ngay=0, loc_imom_phan_vi=0,
                         chot_sut_giam_nguong=0, chot_sut_giam_phien=20, exit_signal_threshold=45,
                         max_hold_sessions=60, chot_loi_cung=False, t2_tu_ngay=pt.T2_TU_NGAY)


def test_phat_lai_truyen_san_theo_NGAY_cua_tung_phien_PVS_HNX_tu_21_toi_23_12_roi_HOSE_28_12(monkeypatch):
    import san_dau as sd
    ghi = []

    def gia_buoc(nk, ma, ls, nen, ngay, san, ch, cham, **k):
        ghi.append((ma, ngay, san))
        return {"opened": 0}
    monkeypatch.setattr(pr, "buoc_phien", gia_buoc)
    qd = [{"seq": 1, "at": 1.0, "symbol": "PVS", "signal_date": "2026-12-22", "score": 50,
           "recommendation": "GIỮ", "acted": 0, "skip_reason": "", "components": "{}", "reasons": "[]",
           "data_quality": "OK"}]
    tk = sd.phat_lai(_cau_hinh_khong_cong(), qd, {"PVS": _khung("PVS"), "ACB": _khung("ACB")}, None,
                     ngay_bat_dau="2026-12-21", ngay_ket_thuc=NGAY_CHUYEN)
    tk.dong()
    assert {n: s for m, n, s in ghi if m == "PVS"} == {
        "2026-12-21": "HNX", "2026-12-22": "HNX", NGAY_CHOT_HNX: "HNX", NGAY_CHUYEN: "HOSE"}, ghi
    assert not any(n in ("2026-12-24", "2026-12-25") for m, n, s in ghi if m == "PVS"), (
        "PVS không có nến 24 và 25/12 nên không có bước nào")


def test_luat_khop_ke_hoach_hoi_san_o_NGAY_PHIEN_KHOP_khong_phai_ngay_tin_hieu():
    import san_dau as sd
    ngay = ["2026-12-21", "2026-12-22", NGAY_CHOT_HNX, NGAY_CHUYEN, "2026-12-29"]
    df = pd.DataFrame({"time": ngay, "open": 20.0, "high": 20.5, "low": 19.5, "close": 20.0, "volume": 1.0})
    hoi = []

    def san_cua(ma, d):
        hoi.append((ma, d))
        return sg.san_cua(ma, d)
    kh = {"seq": 1, "symbol": "PVS", "signal_date": NGAY_CHOT_HNX, "phan_quyet": "CHO_VUNG", "vung_day": 19_500.0,
          "vung_tran": 20_000.0, "gia_dong": 20_000.0, "so_phien_cho": 3}
    luat = sd.LuatKhopKeHoach([kh], sd._chuan_hoa_gia({"PVS": df}), san_cua)
    luat.ghi[("PVS", NGAY_CHOT_HNX)] = "CHO_VUNG"
    luat.xet({"symbol": "PVS", "signal_date": NGAY_CHOT_HNX}, NGAY_CHUYEN, {"open": 20_000.0, "low": 19_500.0})
    assert hoi == [("PVS", NGAY_CHUYEN)], hoi


def test_vi_the_mang_sang_ghi_nhan_san_theo_NGAY_TIN_HIEU_cua_no():
    import san_dau as sd
    so = PaperTradingJournal(":memory:")
    v = {"symbol": "PVS", "signal_date": NGAY_CHOT_HNX, "entry_date": None, "entry_price": None, "exit_date": None,
         "exit_price": None, "exit_reason": None, "stop_loss": 19_000.0, "take_profit": 24_000.0, "size_pct": 5.0,
         "entry_score": 70, "status": "PENDING"}
    w = dict(v, signal_date=NGAY_CHUYEN)
    assert sd._gieo_mang_sang(so, [v, w], sd._san_mac_dinh) == 2
    assert [r["exchange"] for r in so.db.execute("SELECT exchange FROM trades ORDER BY id")] == ["HNX", "HOSE"]


# ─────────────────────────────────────────────────────────────────────
# 5 · công cụ
# ─────────────────────────────────────────────────────────────────────

def _listing(san_bon_ma: str) -> dict:
    d = {m: ("HSX" if s == "HOSE" else s) for m, s in sg.BANG_SAN.items()}
    d.update({m: san_bon_ma for m in BON_MA})
    return {"vci": dict(d), "kbs": {m: ("HOSE" if s == "HSX" else s) for m, s in d.items()}}


@pytest.mark.parametrize("hom_nay, listing, ma_thoat", [
    ("2026-12-27", "HNX", 0), ("2026-12-28", "HOSE", 0),
    ("2026-12-27", "HOSE", 1), ("2026-12-28", "HNX", 1),
])
def test_kiem_san_giao_dich_so_bang_O_NGAY_HOM_NAY_khong_phai_anh_chup_tran(monkeypatch, capsys, hom_nay, listing, ma_thoat):
    monkeypatch.setattr(ks, "_tai_nguon", lambda: _listing(listing))
    assert ks.main(hom_nay) == ma_thoat
    if ma_thoat:
        assert "PVS" in capsys.readouterr().out


def test_bang_tai_ngay_khop_tra_san_va_main_mac_dinh_la_hom_nay_cua_may():
    assert ks.bang_tai_ngay("2026-12-27")["SHS"] == "HNX" and ks.bang_tai_ngay("2026-12-28")["SHS"] == "HOSE"
    cay = ast.parse((GOC / "tools" / "kiem_san_giao_dich.py").read_text(encoding="utf-8"))
    main = _ham(cay, "main")
    assert [a.arg for a in main.args.args] == ["hom_nay"]
    assert any(_ten_goi(c) == "today" for c in _goi(main, "today"))


def test_cong_cu_do_cu_van_tra_ra_HNX_cho_dulieu_cu_cua_chung():
    """Các dụng cụ đo đã xong phải TÁI LẬP số cũ: dữ liệu của chúng nằm trước 28/12/2026 nên vẫn HNX."""
    import do35_chinh_thang_gia as d35
    assert d35.NGAY_CUOI < NGAY_CHUYEN
    assert [sg.san_cua(m, d35.NGAY_CUOI) for m in BON_MA] == ["HNX"] * 4
    import do22_doc_ket_qua as d22
    assert d22._khac_san("PVS", "2026-08-05") is True and d22._khac_san("PVS", NGAY_CHUYEN) is False
    assert d22._khac_san("ACB", "2026-08-05") is False and d22._khac_san("MSR", NGAY_CHUYEN) is True


def test_do28_phan_loai_khoa_bien_theo_TUNG_NEN_nen_HNX_cu_giu_bien_do_10_phan_tram(tmp_path):
    import do28_khoa_bien as d28
    dong = ["time,open,high,low,close,volume"]
    for ngay, gia in (("2026-12-22", 20.0), ("2026-12-23", 20.0), ("2026-12-28", 21.3),
                      ("2026-12-29", 21.3), ("2027-01-04", 21.3)):
        dong.append(f"{ngay},{gia},{gia},{gia},{gia},1000")
    (tmp_path / "PVS.csv").write_text("\n".join(dong), encoding="utf-8")
    ngay, khoa = d28.nap_khoa(tmp_path, "PVS")
    assert khoa == {"2026-12-28": "KICH_TRAN"}, khoa      # 28/12: +6,5% so tham chiếu 20,0 → HOSE; 29/12 và sau: 0%
    (tmp_path / "HUT.csv").write_text(
        "\n".join(dong[:3] + ["2026-12-24,21.3,21.3,21.3,21.3,1000", "2026-12-28,21.3,21.3,21.3,21.3,1000"]),
        encoding="utf-8")
    assert d28.nap_khoa(tmp_path, "HUT")[1] == {}, "nến 24/12 +6,5% vẫn là nến HNX (ngưỡng 9%) dù mã đã tới HOSE sau đó"
