"""BƯỚC 337 — bảy chỗ câu chữ còn sót cùng lớp lỗi của BƯỚC 334: câu nói điều số liệu của nó không cho thấy.

Người dùng 22/12/2026 chọn *"Ghi "chưa có số liệu""*: *"Chỉ đổi chữ, áp từ lượt quét sau; dòng cũ trong sổ giữ
nguyên. Điểm số không đổi. Sửa luôn ba câu chữ còn lại cùng loại."* Sau đó, cho ba câu tìm thêm, *"Sửa luôn"*:
*"Ghi "lượt quét không hỏi TradingView", "lượt quét không thu tin", và "tăng giá lúc khối lượng thấp thì thiếu xác
nhận". Điểm số không đổi, dòng cũ trong sổ giữ nguyên."*

1. Dòng "Xu hướng" của `master_agent` (vào cột `reasons` của sổ) không còn in "YẾU" khi không có ADX.
2. Phe bán vòng 2 không còn phản bác một "dòng tiền vào" mà phe mua không nói, không bịa chuyện quỹ tái cơ cấu.
3. S1 in ra VNĐ; hệ số giá đi theo `levels` và KHÔNG được vào điểm số hay sổ.
4. `key_opportunities` không còn "được xác nhận bởi nhiều chỉ báo".
5. Đường không hỏi TradingView không còn ghi "NEUTRAL"; đường hỏi rồi thì giữ nguyên dòng cũ.
6. Đường không thu tin không còn ghi "0 bài"; đường thu rồi thì giữ nguyên dòng cũ.
7. Phe bán không còn nói mọi đợt tăng giá thiếu khối lượng đều là "bẫy tăng".

Offline, không đọc cache giá. Phép so 962 hàng trên cache thật làm một lần ở BƯỚC 337 (`docs/STATE.md`).
"""
import ast
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))

import analysis_agents  # noqa: E402
import market_filter  # noqa: E402
import news_collectors  # noqa: E402
import paper_runner  # noqa: E402
import paper_trading  # noqa: E402
from analysis_agents import RiskManagementAgent, SupportResistanceAgent  # noqa: E402
from data_collectors import (NHAN_TIN_TUC, NHAN_TRADINGVIEW, DataOrchestrator,  # noqa: E402
                             MarketDataPacket)
from debate_agents import (CHUA_CO, BearAdvocateAgent, BullAdvocateAgent,  # noqa: E402
                           DebateArgument, DebateModerator, suc_manh_de_in)
from master_agent import MasterConsensusAgent  # noqa: E402

DAU_S1 = "🔄 Phản bác Bull về vùng hỗ trợ:"
DUOI_S1 = "Hỗ trợ kỹ thuật không phải bức tường bất khả xâm phạm."


def _bang(gia_dau=20.0, buoc=1.004, n=120):
    """Chuỗi tăng đều; `gia_dau` dưới 1.000 là bảng tính theo NGHÌN đồng, trên đó là đồng."""
    close = gia_dau * np.power(buoc, np.arange(n))
    return pd.DataFrame({
        "time": pd.date_range("2026-01-01", periods=n, freq="B").strftime("%Y-%m-%d"),
        "open": close * 0.999, "high": close * 1.005, "low": close * 0.995, "close": close,
        "volume": np.full(n, 3_000_000),
    })


def _goi(df=None, tv=None):
    return MarketDataPacket(symbol="TEST", exchange="HOSE", ohlcv_df=_bang() if df is None else df,
                            tv_indicators=dict(tv or {}), data_quality="OK")


def _loi(chu):
    return [DebateArgument("x", "x", 1, chu, 0.0)]


def _cau(chu, dau_cau):
    kq = [c for c in chu.split(" | ") if c.startswith(dau_cau)]
    assert len(kq) == 1, f"mong đúng một câu '{dau_cau}', thấy {kq} trong {chu!r}"
    return kq[0]


# ── 1. Sức mạnh xu hướng ở dòng lý do của master_agent ─────────────────────
@pytest.mark.parametrize("tv,in_ra", [
    ({}, CHUA_CO), ({"ADX": 0.0}, CHUA_CO), ({"ADX": float("nan")}, CHUA_CO),
    ({"ADX": 30.0}, "MẠNH"), ({"ADX": 20.0}, "TRUNG BÌNH"), ({"ADX": 8.0}, "YẾU"),     # "YẾU" đo được thì vẫn in
])
def test_dong_xu_huong_va_ket_luan_phe_mua_cung_mot_nhan(tv, in_ra):
    kq = MasterConsensusAgent().run(_goi(tv=tv))
    xu_huong = kq["analyses"]["trend"]["trend"]
    assert kq["key_reasons"][0] == f"📈 Xu hướng: {xu_huong} (Sức mạnh: {in_ra})"
    ket_luan = BullAdvocateAgent().argue(kq["analyses"], 3, []).statement
    assert f"xu hướng hiện tại {xu_huong} (sức mạnh: {in_ra}). " in ket_luan
    assert suc_manh_de_in(kq["analyses"]["trend"]) == in_ra


@pytest.mark.parametrize("nhan", ["", None, "VẮNG"])
def test_co_ADX_ma_khong_co_nhan_thi_khong_in_cho_trong(nhan):
    trend = {"trend": "UPTREND", "details": {"adx": 28.0}}
    if nhan != "VẮNG":
        trend["trend_strength"] = nhan
    assert suc_manh_de_in(trend) == CHUA_CO


def test_duong_quet_that_ghi_vao_so_chua_co_so_lieu(monkeypatch):
    """`run_daily` → `paper_runner._analyze`: đường ấy không bao giờ có ADX, và chữ này là chữ nằm lại trong sổ."""
    monkeypatch.setattr(paper_runner, "_ANALYZE_CACHE", {})
    kq = paper_runner._analyze("TEST", _bang())
    assert kq["analyses"]["trend"]["details"]["adx"] is None
    so = paper_trading.PaperTradingJournal(":memory:")
    so.record_decision("TEST", "2026-06-17", kq, acted=False)
    ly_do = json.loads(so.db.execute("SELECT reasons FROM decisions").fetchone()[0])
    assert ly_do[0].endswith(f"(Sức mạnh: {CHUA_CO})")
    assert "Sức mạnh: YẾU" not in " ".join(ly_do)


def _ham_chua_hang(ten_tep, hang):
    """Tên các hàm (hoặc "<module>") trong `ten_tep` có chuỗi hằng đúng bằng `hang`."""
    cay = ast.parse((GOC / ten_tep).read_text(encoding="utf-8"))
    ra = []

    def di(nut, ham):
        if isinstance(nut, (ast.FunctionDef, ast.AsyncFunctionDef)):
            ham = nut.name
        if isinstance(nut, ast.Constant) and nut.value == hang:
            ra.append(ham)
        for con in ast.iter_child_nodes(nut):
            di(con, ham)

    di(cay, "<module>")
    return ra


def test_chi_MOT_dinh_nghia_doc_nhan_suc_manh_de_in():
    """Ai đọc `trend_strength` để in mà không qua `suc_manh_de_in` sẽ in lại "YẾU" mặc định."""
    assert set(_ham_chua_hang("debate_agents.py", "trend_strength")) == {"suc_manh_de_in"}
    assert _ham_chua_hang("master_agent.py", "trend_strength") == []
    goi = [n.func.id for n in ast.walk(ast.parse((GOC / "master_agent.py").read_text(encoding="utf-8")))
           if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
    assert "suc_manh_de_in" in goi


# ── 2. Phe bán đáp câu khối lượng ──────────────────────────────────────────
CAU_DAP = ("🔄 Phản bác Bull về khối lượng: Khối lượng tăng có thể đến từ lực mua lẫn lực bán, nên riêng nó chưa phải "
           "lý do để mua. Cần xem các phiên sau trước khi dựa vào nó.")


@pytest.mark.parametrize("tin_hieu", ["VOLUME CONFIRM ✅", "STRONG VOLUME CONFIRM 🚀"])
def test_phe_ban_dap_dung_cau_khoi_luong_cua_phe_mua(tin_hieu):
    a = {"volume": {"volume_signal": tin_hieu}, "momentum": {"indicators_summary": {"RSI": 40.0}}}
    mua = BullAdvocateAgent().argue(a, 1, [])
    assert "chưa cho biết dòng tiền nghiêng về hướng nào" in mua.statement
    dap = BearAdvocateAgent().argue(a, 2, [mua])
    assert dap.statement == CAU_DAP
    assert dap.score_impact == -1.0                 # như trước
    for chu in ("quỹ", "rebalanc", "dòng tiền"):
        assert chu not in dap.statement.lower()


def test_khong_co_cau_khoi_luong_thi_khong_dap():
    a = {"volume": {"volume_signal": "NEUTRAL 🟡"}, "momentum": {"indicators_summary": {}}}
    ra = BearAdvocateAgent().argue(a, 2, _loi("📍 Giá đang ở gần vùng kỹ thuật"))
    assert "khối lượng" not in ra.statement.lower() and ra.score_impact == 0


# ── 3. S1 ra VNĐ ───────────────────────────────────────────────────────────
def _s1(levels):
    a = {"support_resistance": {"levels": levels}, "momentum": {"indicators_summary": {}}}
    ra = BearAdvocateAgent().argue(a, 2, _loi("vùng hỗ trợ"))
    assert ra.score_impact == -1.0
    return _cau(ra.statement, DAU_S1)


@pytest.mark.parametrize("levels,in_ra", [
    ({"support_1": 12.83, "price_multiplier": 1000.0}, "12,830 VNĐ"),
    ({"support_1": np.float64(7.33), "price_multiplier": 1000.0}, "7,330 VNĐ"),
    ({"support_1": 20270.0, "price_multiplier": 1.0}, "20,270 VNĐ"),
    # Vắng hệ số (hoặc hệ số không phải số): giữ con số thô, KHÔNG gắn đơn vị.
    ({"support_1": 12.83}, "12.83"),
    ({"support_1": 12.83, "price_multiplier": None}, "12.83"),
    ({"support_1": 12.83, "price_multiplier": float("nan")}, "12.83"),
])
def test_S1_doi_ra_VND_khi_co_he_so(levels, in_ra):
    assert _s1(levels) == f"{DAU_S1} Mức hỗ trợ S1 = {in_ra} có thể bị phá vỡ nếu áp lực bán gia tăng. {DUOI_S1}"


def test_S1_thieu_so_van_noi_thieu_du_co_he_so():
    assert _s1({"price_multiplier": 1000.0}) == f"{DAU_S1} {CHUA_CO} mức S1. {DUOI_S1}"


@pytest.mark.parametrize("gia_dau,he_so", [(20.0, 1000.0), (20_000.0, 1.0)])
def test_he_so_trong_levels_la_he_so_ma_khuyen_nghi_rui_ro_dung(gia_dau, he_so):
    goi = _goi(_bang(gia_dau))
    muc = SupportResistanceAgent().analyze(goi)["levels"]
    assert muc["price_multiplier"] == he_so
    gia_vao = RiskManagementAgent().analyze(goi)["recommendations"]["entry_price"]
    assert gia_vao == round(goi.ohlcv_df["close"].iloc[-1] * he_so, 0)


@pytest.mark.parametrize("buoc", [1.004, 0.996, 1.0005])
def test_diem_ho_tro_khang_cu_khong_phu_thuoc_don_vi_gia(buoc):
    """Cùng một đồ thị tính theo nghìn đồng hay đồng: chỉ hệ số trong `levels` được khác, điểm và vị trí thì không."""
    nghin, dong = (SupportResistanceAgent().analyze(_goi(_bang(g, buoc))) for g in (20.0, 20_000.0))
    assert (nghin["score"], nghin["position"]) == (dong["score"], dong["position"])
    assert nghin["levels"]["pct_from_low"] == dong["levels"]["pct_from_low"]
    assert (nghin["levels"]["price_multiplier"], dong["levels"]["price_multiplier"]) == (1000.0, 1.0)


def test_S1_tren_ca_duong_that_la_so_VND():
    kq = MasterConsensusAgent().run(_goi())
    muc = kq["analyses"]["support_resistance"]["levels"]
    assert muc["price_multiplier"] == 1000.0
    cau = [c for vong in kq["debate"]["rounds"] for x in vong for c in x["statement"].split(" | ")
           if c.startswith(DAU_S1)]
    assert cau == [f"{DAU_S1} Mức hỗ trợ S1 = {muc['support_1'] * 1000:,.0f} VNĐ có thể bị phá vỡ nếu áp lực bán "
                   f"gia tăng. {DUOI_S1}"]


def _cham_va_ghi(monkeypatch, sua_muc):
    """Chấm MỘT gói qua `MasterConsensusAgent` sau khi `sua_muc(levels)` sửa đầu ra của agent hỗ trợ, rồi ghi quyết
    định và mở lệnh vào một sổ trong bộ nhớ. Trả (kết quả, mọi dòng của hai bảng, trừ cột giờ)."""
    goc = SupportResistanceAgent.analyze

    def da_sua(self, packet):
        ra = goc(self, packet)
        sua_muc(ra["levels"])
        return ra

    with monkeypatch.context() as m:
        m.setattr(analysis_agents.SupportResistanceAgent, "analyze", da_sua)
        m.setattr(market_filter, "is_vni_bullish", lambda _ngay: True)
        m.setattr(paper_trading, "CHO_PHEP_MO_LENH_MOI", True)
        kq = MasterConsensusAgent().run(_goi())
        so = paper_trading.PaperTradingJournal(":memory:")
        so.record_decision("TEST", "2026-06-17", kq, acted=True)
        assert so.consider_entry("TEST", "2026-06-17", kq, buy_threshold=0) is not None
        dong = {}
        for bang in ("decisions", "trades"):
            con_tro = so.db.execute(f"SELECT * FROM {bang}")
            cot = [c[0] for c in con_tro.description]
            dong[bang] = [{k: v for k, v in zip(cot, d) if k not in ("at", "created_at")} for d in con_tro]
            assert dong[bang], bang
    return kq, dong


def _so_hoc(kq):
    """Mọi thứ của một kết quả mà một luật chấm hoặc một dòng sổ có thể đọc."""
    return {k: kq[k] for k in ("final_score", "pre_debate_score", "recommendation", "score_breakdown", "safety",
                              "key_reasons")} | {
        "loi": [(x["stance"], x["impact"]) for vong in kq["debate"]["rounds"] for x in vong],
        "phan_quyet": {k: v for k, v in kq["debate"].items() if k != "rounds"},
    }


@pytest.mark.parametrize("sua", [
    lambda lv: lv.pop("price_multiplier"),
    lambda lv: lv.update(price_multiplier=7_777.0),
    lambda lv: lv.update(price_multiplier=0.0),
])
def test_he_so_trong_levels_khong_toi_diem_so_va_khong_toi_so(monkeypatch, sua):
    goc_kq, goc_so = _cham_va_ghi(monkeypatch, lambda lv: None)
    doi_kq, doi_so = _cham_va_ghi(monkeypatch, sua)
    assert _so_hoc(doi_kq) == _so_hoc(goc_kq)
    assert doi_so == goc_so
    chu = lambda kq: [c for vong in kq["debate"]["rounds"] for x in vong for c in x["statement"].split(" | ")]
    khac = [(a, b) for a, b in zip(chu(goc_kq), chu(doi_kq)) if a != b]
    assert len(khac) == 1 and khac[0][0].startswith(DAU_S1)        # phép sửa CÓ tới câu, chỉ tới câu
    assert "price_multiplier" not in json.dumps(doi_so) + json.dumps(goc_so)


def test_chi_cau_S1_doc_he_so_trong_levels():
    """Khoá `levels["price_multiplier"]`: một chỗ ghi, một chỗ đọc. Thêm người đọc là thêm một đường vào điểm số."""
    co = {}
    for tep in sorted(GOC.glob("*.py")) + sorted((GOC / "tools").glob("*.py")):
        ham = _ham_chua_hang(tep.relative_to(GOC), "price_multiplier")
        if ham:
            co[tep.name] = ham
    assert co == {"analysis_agents.py": ["analyze"], "debate_agents.py": ["argue"]}


# ── 4. Cơ hội ──────────────────────────────────────────────────────────────
@pytest.mark.parametrize("xu_huong", ["UPTREND", "UPTREND MẠNH", "SIDEWAYS", "DOWNTREND"])
def test_co_hoi_chi_noi_pha_cua_xu_huong(xu_huong):
    co_hoi = DebateModerator().run_debate({"trend": {"trend": xu_huong}, "momentum": {"indicators_summary": {}},
                                           "news": {"total_articles": 20}}, 50.0).key_opportunities
    mong = [f"Xu hướng giá đang ở pha {xu_huong}"] if "UPTREND" in xu_huong else []
    assert [c for c in co_hoi if "Xu hướng" in c] == mong
    assert not [c for c in co_hoi if "xác nhận" in c or "nhiều chỉ báo" in c]
    assert len(co_hoi) == len(mong) + 2


# ── 5, 6. Nguồn không được hỏi thì không ghi số của nó ─────────────────────
KHONG_HOI_TV = "📡 TradingView MCP: lượt quét không hỏi TradingView"
KHONG_THU_TIN = "📰 Tin tức: lượt quét không thu tin"
TV_TRUNG_TINH = "📡 TradingView MCP: NEUTRAL (Osc: NEUTRAL | MA: NEUTRAL)"


def _hai_dong(kq):
    tv = [d for d in kq["key_reasons"] if d.startswith("📡 ")]
    tin = [d for d in kq["key_reasons"] if d.startswith("📰 ")]
    assert len(tv) == 1 and len(tin) == 1, kq["key_reasons"]
    return tv[0], tin[0]


def _goi_cua_app(monkeypatch, tv="OK", tin="0 bài", thu_tin=True):
    """Gói đi ĐÚNG `collect_and_handoff` của app, ba nguồn thay bằng đồ giả (không chạm mạng)."""
    bang = _bang()
    khuyen = "STRONG_BUY" if tv == "STRONG_BUY" else "NEUTRAL"
    ket_qua_tv = ({"status": "FAILED", "note": "Không kết nối được TradingView"} if tv == "HONG" else
                  {"status": "OK", "note": "Lấy dữ liệu từ sàn HOSE", "summary": {"RECOMMENDATION": khuyen},
                   "indicators": {}, "oscillators": "NEUTRAL", "moving_averages": "NEUTRAL",
                   "recommendation": khuyen, "exchange_found": "HOSE"})

    class NguonTin:
        def __init__(self, ma):
            self.ma = ma

        def collect_and_handoff(self):
            if tin == "HONG":
                raise RuntimeError("het gio")
            return news_collectors.NewsPacket(symbol=self.ma)

    monkeypatch.setattr(news_collectors, "NewsOrchestrator", NguonTin)
    dieu_phoi = DataOrchestrator("TEST", "2026-01-01", "2026-06-17", "HOSE", collect_news=thu_tin)
    monkeypatch.setattr(dieu_phoi.vnstock_agent, "collect",
                        lambda *a, **k: {"status": "OK", "df": bang, "note": "giả"})
    monkeypatch.setattr(dieu_phoi.tv_agent, "collect", lambda *a, **k: ket_qua_tv)
    return dieu_phoi.collect_and_handoff()


@pytest.mark.parametrize("tv,dong_tv", [
    ("OK", TV_TRUNG_TINH),                  # NEUTRAL THẬT đọc được thì vẫn in
    ("STRONG_BUY", "📡 TradingView MCP: STRONG_BUY (Osc: NEUTRAL | MA: NEUTRAL)"),
    ("HONG", TV_TRUNG_TINH),                # đã hỏi mà hỏng: giữ dòng cũ (ngoài phạm vi BƯỚC 337)
])
def test_app_da_hoi_TradingView_thi_giu_dong_cu(monkeypatch, tv, dong_tv):
    kq = MasterConsensusAgent().run(_goi_cua_app(monkeypatch, tv=tv))
    assert _hai_dong(kq)[0] == dong_tv


@pytest.mark.parametrize("tin", ["0 bài", "HONG"])
def test_app_da_thu_tin_thi_giu_dong_cu(monkeypatch, tin):
    goi = _goi_cua_app(monkeypatch, tin=tin)
    assert (goi.news_packet is None) == (tin == "HONG")
    dong = _hai_dong(MasterConsensusAgent().run(goi))[1]
    assert dong.startswith("📰 Tin tức: ") and dong.endswith(" (0 bài)") and "lượt quét" not in dong


def test_app_tat_thu_tin_thi_noi_khong_thu_ma_TradingView_van_da_hoi(monkeypatch):
    kq = MasterConsensusAgent().run(_goi_cua_app(monkeypatch, thu_tin=False))
    assert _hai_dong(kq) == (TV_TRUNG_TINH, KHONG_THU_TIN)


def test_goi_tin_dua_thang_vao_thi_khong_noi_la_khong_thu():
    goi = _goi()
    goi.news_packet = news_collectors.NewsPacket(symbol="TEST")
    assert _hai_dong(MasterConsensusAgent().run(goi))[1].endswith(" (0 bài)")


def test_duong_quet_that_ghi_vao_so_rang_no_khong_hoi_hai_nguon(monkeypatch):
    monkeypatch.setattr(paper_runner, "_ANALYZE_CACHE", {})
    kq = paper_runner._analyze("TEST", _bang())
    so = paper_trading.PaperTradingJournal(":memory:")
    so.record_decision("TEST", "2026-06-17", kq, acted=False)
    ly_do = json.loads(so.db.execute("SELECT reasons FROM decisions").fetchone()[0])
    assert KHONG_HOI_TV in ly_do and KHONG_THU_TIN in ly_do
    assert not [d for d in ly_do if "NEUTRAL (Osc" in d or "(0 bài)" in d]


@pytest.mark.parametrize("nhan", [[NHAN_TRADINGVIEW], [NHAN_TIN_TUC], [NHAN_TRADINGVIEW, NHAN_TIN_TUC]])
def test_dau_da_hoi_khong_toi_diem_so(nhan):
    """`source_notes` chỉ chọn CHỮ của hai dòng ấy: mọi số và mọi dòng khác giữ nguyên."""
    goc = MasterConsensusAgent().run(_goi())
    goi = _goi()
    goi.source_notes = [f"{n} x" for n in nhan]
    khac = MasterConsensusAgent().run(goi)
    bo_hai_dong = lambda kq: {**_so_hoc(kq), "key_reasons": [d for d in kq["key_reasons"] if d[:1] not in "📡📰"]}
    assert bo_hai_dong(khac) == bo_hai_dong(goc)
    assert khac["debate"]["rounds"] == goc["debate"]["rounds"]
    assert _hai_dong(khac) != _hai_dong(goc)


# ── 7. Khối lượng sụt ──────────────────────────────────────────────────────
def test_khoi_luong_sut_chi_noi_tang_gia_thi_thieu_xac_nhan():
    a = {"trend": {"trend": "UPTREND"}, "volume": {"stats": {"vol_ratio_vs_ma20": 0.4}}}
    ra = BearAdvocateAgent().argue(a, 1, [])
    assert ra.statement == ("📊 Khối lượng sụt giảm (chỉ 0.4x trung bình) — thiếu sự xác nhận từ dòng tiền. "
                            "Tăng giá lúc khối lượng thấp thì thiếu xác nhận.")
    assert ra.score_impact == -1.5
    chu = ra.statement.lower()
    assert "giảm" in chu and "rủi ro" not in chu and "risk" not in chu      # phép dò vòng 2 của phe mua
