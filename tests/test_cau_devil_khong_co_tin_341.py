"""BƯỚC 341 — khi lượt phân tích không đọc được bài tin nào, Devil's Advocate không còn nói "tin quá ít".

Người dùng 22/12/2026 chọn *"Đổi chữ"*: *"Chỉ đổi chữ trên app khi nguồn bị lỗi. Điểm số và lệnh ảo giữ nguyên. Sửa
kèm câu "Số lượng tin tức quá ít" khi app không hề thu tin."* Số 0 bài ra từ ba đường (không thu tin, mọi nguồn hỏng,
nguồn trả lời mà không có bài) và cùng một câu đúng cho cả ba; 1–9 bài giữ câu cũ. Ngưỡng bật (< 10), mức trừ -0,3 và
mọi lời của hai phe giữ nguyên.

Offline: nguồn tin thay `requests.get`, không chạm mạng, không đọc cache giá.
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))

import news_collectors as nc  # noqa: E402
import paper_runner  # noqa: E402
import paper_trading  # noqa: E402
from data_collectors import MarketDataPacket  # noqa: E402
from debate_agents import DebateArgument, DebateModerator, DevilsAdvocateAgent  # noqa: E402
from master_agent import MasterConsensusAgent  # noqa: E402

DAU = "❓ Thách thức về dữ liệu tin tức: "
DUOI = "Liệu có thông tin nội bộ hay sự kiện sắp diễn ra mà chúng ta chưa nắm được không?"
KHONG_DOC = f"{DAU}Lượt này không có tin nào được đọc. {DUOI}"
QUA_IT = f"{DAU}Số lượng tin tức quá ít. {DUOI}"


def _cau_tin(chu):
    return [c for c in chu.split(" | ") if c.startswith(DAU)]


# ── Câu và mức trừ theo số bài ─────────────────────────────────────────────
# Gói chỉ có tin: hai câu "thiên nga đen" (-0,2) và "timing" (0) luôn có; câu về tin trừ thêm 0,3.
@pytest.mark.parametrize("tin,cau,muc_tru", [
    ({"total_articles": 0}, [KHONG_DOC], -0.5),
    ({"total_articles": 1}, [QUA_IT], -0.5),
    ({"total_articles": 9}, [QUA_IT], -0.5),
    ({"total_articles": 10}, [], -0.2),
    ({}, [KHONG_DOC], -0.5),        # có khối `news` mà không có số bài: vẫn bật như trước
    (None, [KHONG_DOC], -0.5),      # không có khối `news`: vẫn bật như trước
])
def test_cau_ve_tin_va_muc_tru_theo_so_bai(tin, cau, muc_tru):
    ra = DevilsAdvocateAgent().challenge({} if tin is None else {"news": tin}, [], [])
    assert _cau_tin(ra.statement) == cau
    assert ra.score_impact == muc_tru


# ── Lời của hai phe và phán quyết không phụ thuộc câu này ──────────────────
def _phan_tich(so_bai):
    return {"trend": {"trend": "UPTREND", "details": {"adx": 30.0}, "trend_strength": "MẠNH"},
            "momentum": {"momentum_signal": "BUY", "indicators_summary": {"RSI": 68.0}},
            "volume": {"volume_signal": "VOLUME CONFIRM ✅", "stats": {"vol_ratio_vs_ma20": 0.4}},
            "support_resistance": {"position": "GẦN HỖ TRỢ", "levels": {"support_1": 12.0}},
            "risk": {"risk_score": 70, "metrics": {"max_drawdown": 30.0, "volatility_annual": 40.0},
                     "recommendations": {"stop_loss_pct": 5, "take_profit_pct": 20, "risk_reward_ratio": 4.0}},
            "news": {"total_articles": so_bai}}


def _hai_phe(vq):
    return [(a.agent_name, a.statement, a.score_impact) for vong in vq.rounds for a in vong
            if a.stance != "NEUTRAL"]


def _so(vq):
    return (vq.bull_score, vq.bear_score, vq.final_adjustment, vq.confidence_level, vq.verdict_summary,
            vq.key_risks, vq.key_opportunities)


@pytest.mark.parametrize("so_bai", [0, 1, 9])
def test_phan_quyet_va_loi_hai_phe_khong_doi_theo_cau_ve_tin(so_bai):
    goc = DebateModerator().run_debate(_phan_tich(9), 55.0)
    kq = DebateModerator().run_debate(_phan_tich(so_bai), 55.0)
    assert len(_hai_phe(goc)) == 6 and _hai_phe(kq) == _hai_phe(goc)
    assert _so(kq) == _so(goc)


TU_KHOA = "rủi ro risk giảm downtrend dòng tiền volume hỗ trợ mua"


def test_loi_devil_khong_vao_phep_do_tu_khoa_cua_hai_phe(monkeypatch):
    """Hai phe dò chữ trong lời nhau ở vòng 2. Lời Devil mang đủ mọi chữ dò cũng không được đổi lời nào của họ."""
    # Gói "im lặng": vòng 1 của hai phe không mang chữ dò nào, mà số liệu để đáp thì đủ.
    a = {**_phan_tich(0), "trend": {"trend": "N/A"}, "momentum": {"indicators_summary": {}}, "volume": {},
         "support_resistance": {"levels": {"support_1": 12.0}},
         "risk": {"risk_score": 40, "recommendations": _phan_tich(0)["risk"]["recommendations"]}}
    goc = DebateModerator().run_debate(a, 55.0)
    mau = DebateArgument("x", "x", 2, TU_KHOA, 0.0)
    for phe, khoa in ((DebateModerator().bull, "bear_prev"), (DebateModerator().bear, "bull_prev")):
        # ca đối chứng: chữ dò mà tới được phe này thì lời của nó ĐỔI
        assert phe.argue(a, 2, **{khoa: [mau]}).statement != phe.argue(a, 2, **{khoa: []}).statement

    that = DevilsAdvocateAgent.challenge

    def day_tu_khoa(self, analyses, bull_args, bear_args):
        ra = that(self, analyses, bull_args, bear_args)
        return DebateArgument(ra.agent_name, ra.stance, ra.round_num, TU_KHOA, ra.score_impact)

    monkeypatch.setattr(DevilsAdvocateAgent, "challenge", day_tu_khoa)
    kq = DebateModerator().run_debate(a, 55.0)
    assert _hai_phe(kq) == _hai_phe(goc) and _so(kq) == _so(goc)


# ── Đường thật ─────────────────────────────────────────────────────────────
def _bang(n=260):
    close = 20.0 * np.power(1.004, np.arange(n))
    return pd.DataFrame({"time": pd.date_range("2025-01-01", periods=n, freq="B").strftime("%Y-%m-%d"),
                         "open": close * 0.999, "high": close * 1.005, "low": close * 0.995, "close": close,
                         "volume": np.full(n, 3_000_000)})


def _loi_devil(kq):
    ra = [x["statement"] for vong in kq["debate"]["rounds"] for x in vong if x["stance"] == "NEUTRAL"]
    assert len(ra) == 1
    return ra[0]


class _PhanHoiRong:
    """Nguồn trả lời một RSS hợp lệ mà không có bài nào."""
    headers = {"Content-Type": "application/rss+xml; charset=utf-8"}

    def __init__(self, url):
        self.url = url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def iter_content(self, n):
        yield b'<?xml version="1.0"?><rss version="2.0"><channel><title>t</title></channel></rss>'


def _mat_mang(url, **k):
    raise ConnectionError("mat mang")


@pytest.fixture
def _bo_nho_tin_sach():
    nc.xoa_bo_nho_tin()
    yield
    nc.xoa_bo_nho_tin()


@pytest.mark.parametrize("get", [_mat_mang, lambda url, **k: _PhanHoiRong(url)],
                         ids=["moi_nguon_hong", "nguon_tra_rong"])
def test_bo_thu_tin_that_ra_0_bai_thi_devil_noi_khong_doc_duoc(monkeypatch, _bo_nho_tin_sach, get):
    monkeypatch.setattr(nc.requests, "get", get)
    tin = nc.NewsOrchestrator("TEST").collect_and_handoff()
    assert tin.total_articles == 0
    goi = MarketDataPacket(symbol="TEST", exchange="HOSE", ohlcv_df=_bang(), news_packet=tin)
    assert _cau_tin(_loi_devil(MasterConsensusAgent().run(goi))) == [KHONG_DOC]


def test_duong_quet_noi_khong_doc_duoc_va_cau_ay_khong_vao_so(monkeypatch):
    """`run_daily` → `paper_runner._analyze` không thu tin. Lời tranh luận không nằm trong cột nào của sổ."""
    monkeypatch.setattr(paper_runner, "_ANALYZE_CACHE", {})
    kq = paper_runner._analyze("TEST", _bang())
    assert _cau_tin(_loi_devil(kq)) == [KHONG_DOC]
    so = paper_trading.PaperTradingJournal(":memory:")
    so.record_decision("TEST", "2026-06-17", kq, acted=False)
    dong = so.db.execute("SELECT * FROM decisions").fetchall()
    chu = json.dumps([[str(o) for o in d] for d in dong], ensure_ascii=False)
    assert "📈 Xu hướng" in chu          # sổ có dòng lý do, nên khẳng định dưới không rỗng
    assert "Thách thức" not in chu and "tin nào được đọc" not in chu
