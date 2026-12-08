"""BƯỚC 322 — khoá `paper_runner._ANALYZE_CACHE` phải mang NỘI DUNG giá (và sàn, và cờ Fibonacci).

Lỗi (BƯỚC 292, quan sát (a)): khoá cũ là `(mã, số dòng, ngày cuối, ngày phiên)` + dấu vân bộ nhớ. Hai chuỗi giá KHÁC nhau
cùng mã, cùng độ dài, cùng ngày cuối nhận CHUNG một kết quả — ví dụ nguồn viết lại các nến cũ sau ngày giao dịch không
hưởng quyền (GDKHQ) mà giữ nguyên số nến và ngày cuối; hay hai thị trường giả cùng tên mã `GIA01`… Lỗi đo thật
(`vibe_logs_322/chan_doan_va_cham.py`, ACB, 701 nến, nến cũ nhân 0,90): điểm cuối ghi nhớ 47, tính thật 61.

Đường chạy thật (`run_daily.py` → `run_session` → `_analyze`, mỗi tiến trình quét mỗi mã MỘT lần) hôm nay KHÔNG chạm va chạm
này: rủi ro ở đó là TIỀM ẨN. Người chạm thật là thị trường giả Tầng 2 (C4), tránh bằng cách xoá cache sau mỗi lần chấm.

Các phép thử đi qua CHÍNH `_analyze` (hàm đang phán), không qua hàm trích khoá. Phép thử 1, 3, 4, 5 phải ĐỎ trên khoá cũ;
phép thử 2 và 6 canh chiều ngược lại (khoá không được quá nhạy: cùng nội dung phải trúng cache, kẻo mất tốc độ vô ích).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))

import paper_runner as pr  # noqa: E402
import paper_trading as pt  # noqa: E402
import post_mortem_learning as pml  # noqa: E402

N = 300
NGAY = "2026-06-30"


def _chuoi(he_so_cu: float = 1.0) -> pd.DataFrame:
    """Bước đi ngẫu nhiên có hạt, N nến kết thúc ở NGAY. `he_so_cu` nhân giá của mọi nến trừ 10 nến cuối: đúng hình dạng
    của một đợt điều chỉnh GDKHQ (nến cũ viết lại, số nến và ngày cuối không đổi)."""
    rng = np.random.default_rng(322)
    close = 20.0 * np.exp(np.cumsum(rng.normal(0.0008, 0.015, N)))
    f = np.where(np.arange(N) < N - 10, he_so_cu, 1.0)
    close = close * f
    return pd.DataFrame({
        "time": pd.bdate_range(end=NGAY, periods=N).strftime("%Y-%m-%d"),
        "open": close * 0.998, "high": close * 1.01, "low": close * 0.99, "close": close,
        "volume": rng.integers(800_000, 3_000_000, N)})


@pytest.fixture(autouse=True)
def moi_truong(monkeypatch):
    """Bộ nhớ hậu nghiệm TẮT, trỏ vào đường không có file (khỏi đọc `sl_pattern_memory.json`); cache rỗng riêng của test;
    cờ Fibonacci và bộ đếm của nó được trả về như cũ."""
    engine_cu = pml._ENGINE_CACHE
    pml.dat_lai_engine(".khong-co-bo-nho-khoa-322.json", enabled=False)
    monkeypatch.setattr(pr, "_ANALYZE_CACHE", {})
    monkeypatch.setattr(pt, "DUNG_MUC_FIBONACCI", False)
    dem_cu = dict(pr.DEM_MUC)
    try:
        yield
    finally:
        pr.DEM_MUC.clear()
        pr.DEM_MUC.update(dem_cu)
        pml._ENGINE_CACHE = engine_cu


def test_1_hai_chuoi_gia_khac_nhau_cung_ma_do_dai_ngay_cuoi_KHONG_chung_ket_qua():
    a_df, b_df = _chuoi(1.0), _chuoi(0.90)
    assert len(a_df) == len(b_df) and a_df["time"].iloc[-1] == b_df["time"].iloc[-1]
    assert not a_df.equals(b_df)
    a = pr._analyze("TST", a_df, "HOSE", NGAY)
    b = pr._analyze("TST", b_df, "HOSE", NGAY)            # KHÔNG xoá cache giữa hai lần
    assert b is not a, "hai chuỗi giá khác nhau nhận CHUNG một kết quả: khoá cache không mang nội dung giá"
    pr._ANALYZE_CACHE.clear()
    b_that = pr._analyze("TST", b_df, "HOSE", NGAY)
    assert b["score_breakdown"] == b_that["score_breakdown"] and b["final_score"] == b_that["final_score"]
    assert b_that["score_breakdown"] != a["score_breakdown"], "mẫu thử phải thật sự cho điểm khác (không thì phép thử 1 vô nghĩa)"


def test_2_cung_noi_dung_dung_cache_du_la_ban_sao_khac_chi_so():
    a_df = _chuoi(1.0)
    b_df = a_df.copy()
    b_df.index = b_df.index + 1000                         # chỉ số khác, nội dung y hệt
    a = pr._analyze("TST", a_df, "HOSE", NGAY)
    assert pr._analyze("TST", a_df, "HOSE", NGAY) is a
    assert pr._analyze("TST", b_df, "HOSE", NGAY) is a, "cùng nội dung mà trượt cache: khoá quá nhạy, mất tốc độ vô ích"
    assert len(pr._ANALYZE_CACHE) == 1


@pytest.mark.parametrize("cot", ["open", "high", "low", "close", "volume"])
def test_3_doi_MOT_o_o_giua_chuoi_cua_tung_cot_la_khoa_khac(cot):
    """Một nến ở GIỮA (không phải nến cuối, không phải nến sát cuối) đổi một cột: khoá phải thấy. Bắt cả phép băm chỉ
    lấy vài dòng cuối hay chỉ một cột."""
    a_df = _chuoi(1.0)
    b_df = a_df.copy()
    b_df.loc[N // 3, cot] = b_df.loc[N // 3, cot] * 1.5
    a = pr._analyze("TST", a_df, "HOSE", NGAY)
    b = pr._analyze("TST", b_df, "HOSE", NGAY)
    assert b is not a, f"đổi một ô của cột {cot} ở nến giữa mà khoá không đổi"


def test_4_cung_lich_su_khac_san_KHONG_chung_ket_qua():
    df = _chuoi(1.0)
    a = pr._analyze("TST", df, "HOSE", NGAY)
    b = pr._analyze("TST", df, "HNX", NGAY)
    assert b is not a, "hai sàn khác nhau nhận CHUNG một kết quả (`exchange` vào gói dữ liệu và cổng chất lượng)"


def test_5_cung_lich_su_co_va_tat_muc_fibonacci_KHONG_chung_ket_qua(monkeypatch):
    """Cờ `paper_trading.DUNG_MUC_FIBONACCI` đổi kết quả (`_ap_muc_fibonacci` ghi đè SL/TP) mà không nằm ở lịch sử: phải
    nằm ở khoá, đọc LÚC GỌI (không phải lúc nạp module)."""
    df = _chuoi(1.0)
    tat = pr._analyze("TST", df, "HOSE", NGAY)
    monkeypatch.setattr(pt, "DUNG_MUC_FIBONACCI", True)
    bat = pr._analyze("TST", df, "HOSE", NGAY)
    assert bat is not tat, "bật cờ Fibonacci mà vẫn nhận kết quả đã ghi nhớ lúc cờ TẮT"
    monkeypatch.setattr(pt, "DUNG_MUC_FIBONACCI", False)
    assert pr._analyze("TST", df, "HOSE", NGAY) is tat, "tắt lại cờ thì phải trúng lại mục của lúc TẮT"
    assert pr._analyze("TST", df, "HOSE", NGAY) is not bat


def test_7_cung_gia_tri_khac_TEN_cot_phu_la_khoa_khac():
    """Tên cột nằm trong khoá: hai bảng cùng giá trị từng ô, chỉ khác tên một cột phụ, không chung kết quả."""
    a_df = _chuoi(1.0).assign(phu=1.0)
    b_df = a_df.rename(columns={"phu": "phu_khac"})
    a = pr._analyze("TST", a_df, "HOSE", NGAY)
    assert pr._analyze("TST", b_df, "HOSE", NGAY) is not a


def test_6_khoa_van_mang_ma_do_dai_ngay_cuoi_va_ngay_phien():
    """Các phần cũ không được rơi mất khi thêm phần mới (mỗi phần đổi một mình là một khoá mới). Dấu vân bộ nhớ có
    test riêng ở `tests/test_bo_nho_rieng.py` và `tests/test_optimize_tai_lap.py`."""
    df = _chuoi(1.0)
    goc = pr._analyze("TST", df, "HOSE", NGAY)
    assert pr._analyze("TST", df, "HOSE", NGAY) is goc
    assert pr._analyze("KHAC", df, "HOSE", NGAY) is not goc, "mã khác"
    assert pr._analyze("TST", df.iloc[1:], "HOSE", NGAY) is not goc, "độ dài khác"
    assert pr._analyze("TST", df, "HOSE", "2026-07-01") is not goc, "ngày phiên khác"
    dai = pd.concat([df, df.iloc[[-1]].assign(time="2026-07-01")], ignore_index=True)
    assert pr._analyze("TST", dai.iloc[:N], "HOSE", NGAY) is goc, "cắt về cùng nội dung thì trúng"
