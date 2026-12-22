"""BƯỚC 334 — câu tranh luận trên app không được nói ngược con số của chính nó.

Người dùng 22/12/2026: *"Sửa, chỉ đổi chữ (Recommended)"* — câu đi theo dấu của con số; thiếu số thì ghi "chưa có số
liệu"; điểm số giữ nguyên. Ba thứ gác ở đây:

1. CHỮ theo đúng con số và dữ liệu (mỗi nhánh dấu, mỗi ca thiếu số).
2. ĐIỂM từng lời (`score_impact`) không đổi theo chữ.
3. PHÉP DÒ CHUỖI giữa hai phe: vòng 2 của mỗi phe đọc chữ vòng 1 của phe kia ("rủi ro", "giảm", "dòng tiền",
   "hỗ trợ", "mua") để chọn nhánh. Đổi một chữ có thể đổi nhánh mà không ai thấy, nên mỗi câu vòng 1 được ghim
   đúng tập chữ dò nó mang (chép từ câu trước BƯỚC 334).

Offline, không đọc cache giá. Phép so 962 hàng trên cache thật làm một lần ở BƯỚC 334 (`docs/STATE.md`).
"""
import itertools
import math
import pathlib
import re
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from debate_agents import (CHUA_CO, BearAdvocateAgent, BullAdvocateAgent,  # noqa: E402
                           DebateArgument, DebateModerator, DevilsAdvocateAgent)

#: Thứ KHÔNG phải số để in. `None` đi cùng "không có khoá" ở các ca dựng dưới.
KHONG_PHAI_SO = (None, float("nan"), float("inf"), float("-inf"), np.float64("nan"), True, "1.2", "")


def _phan_tich(trend="SIDEWAYS", suc_manh="YẾU", dong_luong="NEUTRAL 🟡", khoi_luong="NEUTRAL 🟡",
               vi_tri="TRUNG GIAN - Quan sát", tin="", diem_rui_ro=50, ty_le_kl=1.0, rsi=50.0, s1=20.27,
               so_do=None, adx=28.0):
    so_do = {"sharpe_ratio": 0.8, "max_drawdown": 26.3, "volatility_annual": 22.7} if so_do is None else so_do
    return {
        "trend": {"trend": trend, "trend_strength": suc_manh, "details": {"adx": adx}},
        "momentum": {"momentum_signal": dong_luong, "indicators_summary": {"RSI": rsi}},
        "volume": {"volume_signal": khoi_luong, "stats": {"vol_ratio_vs_ma20": ty_le_kl}},
        "support_resistance": {"position": vi_tri, "levels": {"support_1": s1}},
        "risk": {"risk_score": diem_rui_ro, "metrics": so_do, "recommendations": {}},
        "news": {"overall_sentiment": tin, "total_articles": 20},
    }


def _so_do(**doi):
    """Ba số đo rủi ro; một khoá mang chuỗi "VẮNG" thì bỏ hẳn khỏi dict."""
    goc = {"sharpe_ratio": 0.8, "max_drawdown": 26.3, "volatility_annual": 22.7}
    goc.update(doi)
    return {k: v for k, v in goc.items() if not (isinstance(v, str) and v == "VẮNG")}


def _bull(a, vong, bear_prev=()):
    return BullAdvocateAgent().argue(a, vong, list(bear_prev))


def _bear(a, vong, bull_prev=()):
    return BearAdvocateAgent().argue(a, vong, list(bull_prev))


def _loi(chu):
    return [DebateArgument("x", "x", 1, chu, 0.0)]


def _cau(loi_noi, dau_cau):
    """Đúng MỘT câu con mở đầu bằng `dau_cau` trong một lời."""
    kq = [c for c in loi_noi.statement.split(" | ") if c.startswith(dau_cau)]
    assert len(kq) == 1, f"mong đúng một câu '{dau_cau}', thấy {kq} trong {loi_noi.statement!r}"
    return kq[0]


def _sharpe(gia_tri):
    ra = _bull(_phan_tich(so_do=_so_do(sharpe_ratio=gia_tri)), 2, _loi("xu hướng giảm"))
    return ra, _cau(ra, "🔄 Phản bác Bear về xu hướng:")


# ── 1. Sharpe theo dấu ─────────────────────────────────────────────────────
@pytest.mark.parametrize("gia_tri,in_ra", [(0.01, "0.01"), (1.2, "1.20"), (np.float64(0.35), "0.35"), (2, "2.00")])
def test_sharpe_duong_noi_duong_so_voi_lai_phi_rui_ro(gia_tri, in_ra):
    ra, cau = _sharpe(gia_tri)
    assert cau == (f"🔄 Phản bác Bear về xu hướng: Sharpe Ratio = {in_ra}. Dù ngắn hạn có biến động, lịch sử dài hạn "
                   "cho thấy hiệu suất sinh lời dương so với lãi suất phi rủi ro.")
    assert ra.score_impact == 1.5          # +1,0 (Sharpe) + 0,5 (cơ hội), như trước


@pytest.mark.parametrize("gia_tri,in_ra", [(-0.63, "-0.63"), (0.0, "0.00"), (-0.0, "-0.00"), (0.004, "0.00"),
                                           (-12.5, "-12.50")])
def test_sharpe_khong_duong_thi_noi_lich_su_KHONG_ung_ho(gia_tri, in_ra):
    ra, cau = _sharpe(gia_tri)
    assert cau == (f"🔄 Phản bác Bear về xu hướng: Sharpe Ratio = {in_ra}: lịch sử KHÔNG ủng hộ phe mua; "
                   "phe mua chỉ còn dựa vào khả năng hồi phục.")
    assert "sinh lời" not in cau and ra.score_impact == 1.5


@pytest.mark.parametrize("gia_tri", KHONG_PHAI_SO + ("VẮNG",))
def test_sharpe_thieu_thi_noi_chua_co_so_lieu_va_khong_in_so(gia_tri):
    ra, cau = _sharpe(gia_tri)
    assert cau == ("🔄 Phản bác Bear về xu hướng: Chưa có số liệu Sharpe Ratio nên không nói được gì về hiệu suất "
                   "trong quá khứ.")
    assert not re.search(r"\d", cau) and ra.score_impact == 1.5


@pytest.mark.parametrize("so_do", [{}, None])
def test_khong_co_metrics_thi_moi_cau_deu_noi_thieu_so_khong_in_so_mac_dinh(so_do):
    a = _phan_tich(diem_rui_ro=70)
    a["risk"]["metrics"] = so_do
    v = DebateModerator().run_debate(a, 50.0)
    chu = " || ".join(x.statement for vong in v.rounds for x in vong)
    assert f"Max Drawdown lịch sử: {CHUA_CO}" in chu and f"Biến động hàng năm: {CHUA_CO}" in chu
    assert f"Black Swan Risk: Biến động {CHUA_CO}; MaxDD {CHUA_CO}." in chu
    assert not re.search(r"(Drawdown lịch sử = |hàng năm |Biến động |MaxDD )-?\d", chu)


# ── 2. Kết luận BULL theo số lý do và xu hướng ─────────────────────────────
#: (tên, đối số dựng) — mỗi lý do vòng 1 của phe mua, bật riêng được. `uptrend` đi qua trend.
LY_DO = {
    "uptrend": {"trend": "UPTREND MẠNH"},
    "dong_luong": {"dong_luong": "BUY 🟢"},
    "khoi_luong": {"khoi_luong": "VOLUME CONFIRM ✅"},
    "ho_tro": {"vi_tri": "GẦN VÙNG HỖ TRỢ - Cơ hội mua"},
    "tin": {"tin": "POSITIVE"},
}
CAU_KHONG_LY_DO = ("🏁 Kết luận BULL: Phe mua không có chỉ báo nào xác nhận; lập trường mua lúc này không có cơ sở "
                   "từ số liệu.")


def _ket_luan(n_ly_do_khong_xu_huong, trend):
    doi = {"trend": trend, "suc_manh": "MẠNH"}
    for ten in ("dong_luong", "khoi_luong", "ho_tro", "tin")[:n_ly_do_khong_xu_huong]:
        doi.update(LY_DO[ten])
    ra = _bull(_phan_tich(**doi), 3)
    assert ra.score_impact == 1.0
    return ra.statement


def _mau(n, trend, nhan_dinh):
    return (f"🏁 Kết luận BULL: Phe mua nêu được {n} lý do ở vòng 1; xu hướng hiện tại {trend} (sức mạnh: MẠNH). "
            f"{nhan_dinh} Nếu mua, chỉ mua từng phần (scale-in) và quản lý vốn chặt chẽ.")


@pytest.mark.parametrize("trend", ["SIDEWAYS", "DOWNTREND", "DOWNTREND MẠNH"])
def test_ket_luan_khi_vong_1_khong_co_ly_do_nao(trend):
    assert _ket_luan(0, trend) == CAU_KHONG_LY_DO


@pytest.mark.parametrize("k,trend,n,nhan_dinh", [
    (1, "SIDEWAYS", 1, "Cơ sở còn mỏng."),
    (0, "UPTREND", 1, "Cơ sở còn mỏng."),
    (2, "SIDEWAYS", 2, "Phe mua giữ lập trường MUA."),
    (1, "UPTREND MẠNH", 2, "Phe mua giữ lập trường MUA."),
    (4, "UPTREND", 5, "Phe mua giữ lập trường MUA."),
    (1, "DOWNTREND", 1, "Mua lúc này là mua ngược xu hướng."),      # DOWN thắng "còn mỏng"
    (3, "DOWNTREND MẠNH", 3, "Mua lúc này là mua ngược xu hướng."),
])
def test_ket_luan_theo_so_ly_do_va_xu_huong(k, trend, n, nhan_dinh):
    assert _ket_luan(k, trend) == _mau(n, trend, nhan_dinh)


def test_so_ly_do_o_ket_luan_bang_so_cau_vong_1_tren_moi_to_hop():
    khoa = list(LY_DO)
    for bat in itertools.product((False, True), repeat=len(khoa)):
        doi = {}
        for ten, co in zip(khoa, bat):
            if co:
                doi.update(LY_DO[ten])
        a = _phan_tich(**doi)
        v1, v3 = _bull(a, 1), _bull(a, 3).statement
        n = sum(bat)
        if n == 0:
            assert v1.score_impact == 0 and v3 == CAU_KHONG_LY_DO
        else:
            assert len(v1.statement.split(" | ")) == n and f"nêu được {n} lý do ở vòng 1" in v3


@pytest.mark.parametrize("adx,suc_manh,in_ra", [
    (28.0, "MẠNH", "MẠNH"), (np.float64(18.0), "TRUNG BÌNH", "TRUNG BÌNH"), (9.5, "YẾU", "YẾU"),   # có ADX: nhãn đo được
    (None, "YẾU", CHUA_CO), (0, "YẾU", CHUA_CO), (0.0, "YẾU", CHUA_CO), (float("nan"), "YẾU", CHUA_CO),
    (True, "YẾU", CHUA_CO), ("25", "YẾU", CHUA_CO),
    (28.0, "", CHUA_CO), (28.0, None, CHUA_CO),            # có ADX mà nhãn rỗng: không in chỗ trống
])
def test_suc_manh_chi_in_khi_co_ADX(adx, suc_manh, in_ra):
    cau = _bull(_phan_tich(dong_luong="BUY 🟢", suc_manh=suc_manh, adx=adx), 3).statement
    assert f"xu hướng hiện tại SIDEWAYS (sức mạnh: {in_ra}). " in cau


@pytest.mark.parametrize("details", [{}, None, "VẮNG"])
def test_suc_manh_khong_co_details_thi_noi_chua_co_so_lieu(details):
    a = _phan_tich(dong_luong="BUY 🟢", suc_manh="YẾU")
    if details == "VẮNG":
        del a["trend"]["details"]
    else:
        a["trend"]["details"] = details
    assert f"(sức mạnh: {CHUA_CO})" in _bull(a, 3).statement


def test_suc_manh_tren_dau_ra_THAT_cua_TrendAnalysisAgent():
    """Đường thật: agent xu hướng khởi tạo "YẾU" rồi chỉ đổi nhãn khi có ADX."""
    from types import SimpleNamespace

    from analysis_agents import TrendAnalysisAgent
    for tv, in_ra in (({}, CHUA_CO), ({"ADX": 30.0}, "MẠNH"), ({"ADX": 8.0}, "YẾU")):
        a = _phan_tich(dong_luong="BUY 🟢")
        a["trend"] = TrendAnalysisAgent().analyze(SimpleNamespace(tv_indicators=tv, ohlcv_df=None))
        assert f"(sức mạnh: {in_ra})" in _bull(a, 3).statement, tv


def test_ket_luan_thieu_xu_huong_thi_noi_chua_co_so_lieu():
    a = _phan_tich(dong_luong="BUY 🟢")
    a["trend"] = {}
    assert f"xu hướng hiện tại {CHUA_CO} (sức mạnh: {CHUA_CO}). Cơ sở còn mỏng." in _bull(a, 3).statement


# ── 3. Bear: kết luận, Max Drawdown, S1 ────────────────────────────────────
@pytest.mark.parametrize("doi,n", [
    ({"trend": "UPTREND"}, 0),
    ({"trend": "SIDEWAYS"}, 1),
    ({"trend": "DOWNTREND", "ty_le_kl": 0.4}, 2),
    ({"trend": "DOWNTREND", "ty_le_kl": 0.4, "diem_rui_ro": 70, "tin": "NEGATIVE"}, 4),
])
def test_ket_luan_BEAR_noi_dung_so_ly_do(doi, n):
    ra = _bear(_phan_tich(**doi), 3)
    assert ra.score_impact == -0.8
    if n:
        assert ra.statement == (
            f"🏁 Kết luận BEAR: Biến động hàng năm 22.7%; phe bán nêu được {n} lý do ở vòng 1. Chiến lược thận trọng "
            "(chờ đợi / giảm tỷ trọng) là tối ưu hơn là mua mới. Kiên nhẫn là lợi thế cạnh tranh của nhà đầu tư cá nhân.")
    else:
        assert ra.statement == (
            "🏁 Kết luận BEAR: Biến động hàng năm 22.7%; phe bán không nêu được lý do cụ thể nào ở vòng 1. Chờ đợi lúc "
            "này chỉ là thận trọng chung, không phải kết luận từ số liệu.")


@pytest.mark.parametrize("gia_tri", KHONG_PHAI_SO + ("VẮNG",))
def test_ket_luan_BEAR_thieu_bien_dong(gia_tri):
    ra = _bear(_phan_tich(so_do=_so_do(volatility_annual=gia_tri)), 3)
    assert ra.statement.startswith(f"🏁 Kết luận BEAR: Biến động hàng năm: {CHUA_CO}; phe bán")
    assert "%" not in ra.statement and ra.score_impact == -0.8


@pytest.mark.parametrize("gia_tri,phan", [(26.3, "Max Drawdown lịch sử = -26.3%"),
                                          (0.0, "Max Drawdown lịch sử = -0.0%")]     # 0 THẬT vẫn là số
                         + [(x, f"Max Drawdown lịch sử: {CHUA_CO}") for x in KHONG_PHAI_SO + ("VẮNG",)])
def test_max_drawdown_co_so_thi_in_thieu_thi_noi_thieu(gia_tri, phan):
    ra = _bear(_phan_tich(trend="UPTREND", diem_rui_ro=70, so_do=_so_do(max_drawdown=gia_tri)), 1)
    assert ra.statement == f"🔴 Điểm rủi ro = 70/100. {phan}. Rủi ro quá cao so với cơ hội."
    assert ra.score_impact == -1.5


def _s1(gia_tri, bo_levels=False):
    a = _phan_tich(s1=gia_tri, rsi=40.0)
    if bo_levels:
        a["support_resistance"].pop("levels")
    ra = _bear(a, 2, _loi("vùng hỗ trợ"))
    assert ra.score_impact == -1.0
    return ra.statement


@pytest.mark.parametrize("gia_tri,in_ra", [(20.27, "20.27"), (np.float64(7.33), "7.33"), (20270.0, "20,270.00")])
def test_S1_in_con_so_khong_gan_don_vi(gia_tri, in_ra):
    assert _s1(gia_tri) == (
        f"🔄 Phản bác Bull về vùng hỗ trợ: Mức hỗ trợ S1 = {in_ra} có thể bị phá vỡ nếu áp lực bán gia tăng. "
        "Hỗ trợ kỹ thuật không phải bức tường bất khả xâm phạm.")


@pytest.mark.parametrize("gia_tri", KHONG_PHAI_SO)
def test_S1_thieu_thi_noi_thieu(gia_tri):
    assert _s1(gia_tri) == (f"🔄 Phản bác Bull về vùng hỗ trợ: {CHUA_CO} mức S1. "
                            "Hỗ trợ kỹ thuật không phải bức tường bất khả xâm phạm.")


def test_S1_khong_co_levels_thi_noi_thieu():
    assert f"{CHUA_CO} mức S1." in _s1(1.0, bo_levels=True) and "0.00" not in _s1(1.0, bo_levels=True)


# ── 4. Devil: Black Swan ───────────────────────────────────────────────────
DUOI = "Mô hình kỹ thuật thường thất bại trước các sự kiện đuôi (tail events)."


@pytest.mark.parametrize("vol,dd,mong", [
    (22.7, 26.3, f"Biến động 22.7%/năm và MaxDD -26.3% cho thấy tài sản này có thể giảm mạnh bất ngờ. {DUOI}"),
    ("VẮNG", 26.3, f"Biến động {CHUA_CO}; MaxDD -26.3%. {DUOI}"),
    (22.7, None, f"Biến động 22.7%/năm; MaxDD {CHUA_CO}. {DUOI}"),
    (float("nan"), "VẮNG", f"Biến động {CHUA_CO}; MaxDD {CHUA_CO}. {DUOI}"),
])
def test_black_swan_khong_bao_gio_in_so_mac_dinh(vol, dd, mong):
    ra = DevilsAdvocateAgent().challenge(_phan_tich(so_do=_so_do(volatility_annual=vol, max_drawdown=dd)), [], [])
    assert _cau(ra, "❓ Black Swan Risk:") == f"❓ Black Swan Risk: {mong}"
    assert ra.score_impact == -0.2
    assert "30.0" not in ra.statement and "15.0" not in ra.statement


# ── 5. Ba câu chữ ngoài bảng số (khối lượng, động lượng, dự phòng) ─────────
def test_cau_khoi_luong_khong_khang_dinh_huong_gia():
    ra = _bull(_phan_tich(trend="DOWNTREND", khoi_luong="STRONG VOLUME CONFIRM 🚀"), 1)
    assert ra.statement == ("📊 Tín hiệu khối lượng (STRONG VOLUME CONFIRM 🚀): khối lượng đang tăng. Riêng khối lượng "
                            "chưa cho biết dòng tiền nghiêng về hướng nào.")
    assert ra.score_impact == 1.0


def test_cau_dong_luong_khong_noi_TAT_CA():
    ra = _bull(_phan_tich(dong_luong="STRONG BUY 🟢"), 1)
    assert ra.statement == "⚡ Tổng hợp chỉ báo động lượng cho tín hiệu MUA (STRONG BUY 🟢)."
    assert ra.score_impact == 1.5


def test_cau_du_phong_cua_BEAR_khong_noi_thi_truong_khong_ro_rang():
    ra = _bear(_phan_tich(trend="UPTREND MẠNH"), 1)
    assert ra.statement == ("⚠️ Phe bán không tìm thấy điểm bất lợi cụ thể nào ở vòng này; đứng ngoài quan sát chỉ là "
                            "lựa chọn thận trọng chung, không phải kết luận từ số liệu.")
    assert ra.score_impact == -0.2


# ── 6. Phép dò chuỗi giữa hai phe ──────────────────────────────────────────
def _do_bull(chu):
    """Hai phép dò mà vòng 2 của BEAR làm trên lời vòng 1 của BULL."""
    c = chu.lower()
    return ("dòng tiền" in c or "volume" in c, "hỗ trợ" in c or "mua" in c)


def _do_bear(chu):
    """Hai phép dò mà vòng 2 của BULL làm trên lời vòng 1 của BEAR."""
    c = chu.lower()
    return ("rủi ro" in c or "risk" in c, "giảm" in c or "downtrend" in c)


@pytest.mark.parametrize("doi,dau_cau,mong", [
    ({"trend": "UPTREND"}, "📈", (False, True)),
    ({"dong_luong": "BUY 🟢"}, "⚡", (False, True)),
    ({"khoi_luong": "VOLUME CONFIRM ✅"}, "📊", (True, False)),
    ({"vi_tri": "GẦN VÙNG HỖ TRỢ - Cơ hội mua"}, "📍", (False, True)),
    ({"tin": "POSITIVE"}, "📰", (False, True)),
    ({}, "📊", (False, False)),                                     # câu dự phòng
])
def test_cau_vong_1_cua_BULL_giu_dung_chu_do(doi, dau_cau, mong):
    a = _phan_tich(**doi)
    cau = _cau(_bull(a, 1), dau_cau)
    assert _do_bull(cau) == mong, cau
    # và BEAR vòng 2 rẽ đúng theo đó
    tra = _bear(a, 2, [_bull(a, 1)]).statement
    assert ("Phản bác Bull về khối lượng" in tra, "Phản bác Bull về vùng hỗ trợ" in tra) == mong


@pytest.mark.parametrize("doi,dau_cau,mong", [
    ({"trend": "DOWNTREND"}, "📉", (False, True)),
    ({"trend": "SIDEWAYS"}, "📉", (False, False)),
    ({"trend": "UPTREND", "ty_le_kl": 0.4}, "📊", (False, True)),
    ({"trend": "UPTREND", "diem_rui_ro": 70}, "🔴", (True, False)),
    ({"trend": "UPTREND", "diem_rui_ro": 70, "so_do": {}}, "🔴", (True, False)),     # thiếu Max Drawdown
    ({"trend": "UPTREND", "tin": "NEGATIVE"}, "📰", (False, False)),
    ({"trend": "UPTREND"}, "⚠️", (False, False)),                   # câu dự phòng
])
def test_cau_vong_1_cua_BEAR_giu_dung_chu_do(doi, dau_cau, mong):
    a = _phan_tich(**doi)
    cau = _cau(_bear(a, 1), dau_cau)
    assert _do_bear(cau) == mong, cau
    tra = _bull(a, 2, [_bear(a, 1)]).statement
    assert ("Sharpe" in tra) == mong[1]


def test_khong_cau_nao_con_noi_dieu_da_bi_bac():
    cu = ("hiệu suất sinh lời ổn định", "lập trường MUA là hợp lý", "nhiều chỉ báo kỹ thuật", "nhiều yếu tố rủi ro",
          "Tất cả chỉ báo", "xác nhận xu hướng tăng", "trạng thái không rõ ràng", "VNĐ")
    for trend, sh, ly_do in itertools.product(("UPTREND", "SIDEWAYS", "DOWNTREND"), (-0.6, 0.0, 0.9, None),
                                              itertools.product((False, True), repeat=3)):
        a = _phan_tich(trend=trend, diem_rui_ro=70, so_do=_so_do(sharpe_ratio=sh))
        if ly_do[0]:
            a["momentum"]["momentum_signal"] = "BUY 🟢"
        if ly_do[1]:
            a["volume"]["volume_signal"] = "VOLUME CONFIRM ✅"
        if ly_do[2]:
            a["support_resistance"]["position"] = "GẦN VÙNG HỖ TRỢ - Cơ hội mua"
        v = DebateModerator().run_debate(a, 50.0)
        chu = " || ".join(x.statement for vong in v.rounds for x in vong)
        con = [c for c in cu if c.lower() in chu.lower()]
        assert not con, f"{trend} · Sharpe {sh} · {ly_do}: còn {con}"
        if sh is not None and not math.isnan(sh) and sh <= 0:
            assert "sinh lời dương" not in chu
