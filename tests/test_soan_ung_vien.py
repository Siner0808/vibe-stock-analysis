"""Gác MÁY SOẠN ỨNG VIÊN — `soan_ung_vien.py` và `tools/soan_ung_vien.py` (BƯỚC 317, ĐO 40, C3 Lát 1).

Tiêu chí ký trước: `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 40 (commit riêng, đẩy lên GitHub TRƯỚC khi file này tồn tại).
Chạy trên dữ liệu TỔNG HỢP: không chạm `backtest/cache` thật, không chạm sổ thật, không gọi `paper_runner._analyze`
(máy chấm thật được thay bằng hàm giả). Một lượt chạy tay duy nhất trên dữ liệu thật là việc của BƯỚC 317, không phải của test.

Bảy thứ phải đúng (mỗi thứ là một chỗ một máy soạn có thể tự khen mình):
 (a) rào = 0,0586 ở c = 1,22, σ = 10,10 (ca đã biết của ĐO 21), và σ ra đơn vị % (≈ 10, không ≈ 0,10);
 (b) c đọc từ `paper_metrics.ROUND_TRIP_COST_PCT` bằng NHẬP TÊN, không gõ số, không gọi `rao_hoa_von` (gõ cứng 0,89);
 (c) KHÔNG rò dữ liệu ≥ `MOC_DA_NHIN`: nến gai cấy ở ≥ mốc không đổi nhãn nào và không đổi M nào; nhãn của các phiên cuối
     trước mốc là NaN (không điền từ nến sau mốc) và số phiên mất được in;
 (d) hai cổng ở ca biên: bằng thì QUA (≤ ở cổng khả thi, ≥ ở cổng lực);
 (e) băm tiền đăng ký đổi khi đổi MỖI khoá;
 (f) sổ họ giữ MỌI phiếu kể cả bị loại, chỉ thêm, băm tính lại khớp;
 (g) gác nhập hẹp: hai file không nhập `chay_vong` · `nang_cap` · `khai_ung_vien`, không nhập `thi_truong_gia`.
"""
import ast
import copy
import importlib.util
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd
import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))     # gốc repo ĐỨNG TRƯỚC: `soan_ung_vien` phải là mô-đun gốc, không phải file trong tools/

import cham_bong as cb  # noqa: E402
import cham_xac_nhan as cx  # noqa: E402
import experiment_tran_dac_trung as E  # noqa: E402
import kiem_de_xuat as KD  # noqa: E402
import soan_ung_vien as SU  # noqa: E402
import thi_truong_gia as T  # noqa: E402

FILE_LIB = GOC / "soan_ung_vien.py"
FILE_TOOL = GOC / "tools" / "soan_ung_vien.py"
FILE_SO_HO = GOC / "docs" / "ho-de-xuat.json"

_spec = importlib.util.spec_from_file_location("soan_tool_317", FILE_TOOL)
TOOL = importlib.util.module_from_spec(_spec)
sys.modules["soan_tool_317"] = TOOL
_spec.loader.exec_module(TOOL)
S = TOOL.S          # tools/sang_ung_vien.py, nơi `MOC_DA_NHIN` được ký ở ĐO 23

N_MA, N_PRE, N_POST = 45, 420, 6
BAT_DAU = 20


# ── dữ liệu tổng hợp ─────────────────────────────────────────────────────────────────────────────────────

def _ma():
    return [f"T{j:02d}" for j in range(N_MA)]


def _ngay(n_pre=N_PRE, n_post=0):
    pre = [d.strftime("%Y-%m-%d") for d in pd.bdate_range(end="2026-08-07", periods=n_pre)]
    post = [d.strftime("%Y-%m-%d") for d in pd.bdate_range("2026-08-10", periods=n_post)]
    return pre, post


def _gia(hat=7, n_post=0, gai=False):
    """{mã: DataFrame} dạng `E.nap_gia`: chỉ số `ngay`, cột `time` + OHLCV. `n_post` nến ≥ mốc, `gai` nhân giá ×10."""
    pre, post = _ngay(N_PRE, n_post)
    ngay = pre + post
    kh = {}
    for j, m in enumerate(_ma()):
        # luồng riêng cho phần TRƯỚC mốc: thêm nến sau mốc KHÔNG được đổi một giá nào trước mốc
        c = 50 * np.exp(np.cumsum(np.random.default_rng((hat, j)).normal(0, 0.02, len(pre))))
        if n_post:
            sau = c[-1] * np.exp(np.cumsum(np.random.default_rng((hat, j, 1)).normal(0, 0.02, n_post)))
            c = np.concatenate([c, sau * (10.0 if gai else 1.0)])
        kh[m] = pd.DataFrame({"time": ngay, "open": c, "high": c * 1.01, "low": c * 0.99, "close": c,
                              "volume": 1e6}, index=pd.Index(ngay, name="ngay"))
    return kh


def _phan_tich(ma, lich_su, ngay):
    """Máy chấm GIẢ: năm thành phần là hàm của lịch sử tới hết phiên `ngay` (không nhìn trước)."""
    c = lich_su["close"].to_numpy(float)

    def r(k):
        return c[-1] / c[-1 - k] - 1.0 if len(c) > k else 0.0
    vol = float(np.std(np.diff(np.log(c[-21:])))) if len(c) > 21 else 0.0
    tp = {"trend_score": 50 + 50 * math.tanh(10 * r(20)), "momentum_score": 50 + 50 * math.tanh(10 * r(5)),
          "volume_score": 50 + 50 * math.tanh(30 * vol), "sr_score": 50 + 50 * math.tanh(8 * r(10)),
          "risk_score": 50 - 50 * math.tanh(15 * vol)}
    diem = 0.25 * tp["trend_score"] + 0.25 * tp["momentum_score"] + 0.20 * tp["volume_score"] \
        + 0.15 * tp["sr_score"] + 0.15 * tp["risk_score"]
    return tp, diem


def _so_uv(k=1):
    uv = {}
    for i in range(k):
        uv[f"UV-{i + 1:03d}"] = {"khai_ngay": f"2026-{10 + i:02d}-02", "mo_ta": "x", "ly_do": "y", "qua_sang": None,
                                 "spec": {"loai": "trong_so",
                                          "trong_so": {"trend_score": 0.2941, "momentum_score": 0.2941,
                                                       "volume_score": 0.2353, "sr_score": 0.1765}}}
    return {"ung_vien": uv}


def _bo_giay(kq):
    return {k: v for k, v in kq.items() if k != "giay"}


@pytest.fixture(scope="module")
def kq_a():
    return TOOL.chay(_gia(), _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)


# ── (a) rào, đơn vị ──────────────────────────────────────────────────────────────────────────────────────

def test_a_rao_ca_da_biet_cua_DO_21():
    """c = 1,22 (0,46 + 0,76), σ = 10,10% ⇒ 0,0586: số của ĐO 21 (BƯỚC 142)."""
    assert round(SU.rao_tai_chi_phi(10.10, 1.22), 4) == 0.0586
    assert round(SU.rao_tai_chi_phi(10.10, 0.46), 4) == 0.0221
    assert round(SU.rao_tai_chi_phi(10.10, 0.89), 4) == 0.0427
    assert SU.P_TOP == 0.05 and round(E.e_z_tren(SU.P_TOP), 4) == 2.0627


def test_a_ba_muc_c_chi_hien_tai_phan():
    m = SU.cac_muc_c()
    assert set(m) == {"hien_tai", "do21", "buoc7"}
    assert m["hien_tai"] == SU.ROUND_TRIP_COST_PCT
    assert round(m["do21"], 6) == 1.22 and round(m["buoc7"], 6) == 0.89


def test_a_sigma_ra_don_vi_phan_tram(kq_a):
    """σ ≈ 10 (%), không ≈ 0,10: giá tổng hợp biến động ngày 2% ⇒ nhãn 21 phiên ≈ 0,02·√21·100 ≈ 9."""
    assert 6.0 < kq_a["sigma"] < 13.0, kq_a["sigma"]
    assert abs(kq_a["rao"]["hien_tai"] - SU.rao_tai_chi_phi(kq_a["sigma"], SU.ROUND_TRIP_COST_PCT)) < 1e-12


def test_a_rao_cung_mot_ham_voi_e_z_tren_khong_goi_rao_hoa_von_cu():
    """HÌNH DẠNG: thân `rao_tai_chi_phi` gọi `e_z_tren`; KHÔNG file nào của máy soạn nhắc `rao_hoa_von` (gõ cứng 0,89)."""
    cay = ast.parse(FILE_LIB.read_text(encoding="utf-8"))
    ham = next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == "rao_tai_chi_phi")
    goi = {n.func.attr for n in ast.walk(ham) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert "e_z_tren" in goi and "rao_hoa_von" not in goi
    for f in (FILE_LIB, FILE_TOOL):
        c = ast.parse(f.read_text(encoding="utf-8"))
        ten = {n.attr for n in ast.walk(c) if isinstance(n, ast.Attribute)} | {n.id for n in ast.walk(c)
                                                                               if isinstance(n, ast.Name)}
        assert "rao_hoa_von" not in ten, f.name


def test_a_unit_chung_minh_ban_hai_chieu():
    """Hai phép thử cùng một ca: ĐÚNG σ ⇒ rào 0,0586; σ lệch 100 lần (đơn vị sai) ⇒ rào 5,86 / 0,000586 — phải KHÁC."""
    assert round(SU.rao_tai_chi_phi(10.10, 1.22), 4) == 0.0586
    assert round(SU.rao_tai_chi_phi(0.1010, 1.22), 2) == 5.86
    assert round(SU.rao_tai_chi_phi(1010.0, 1.22), 6) == 0.000586


# ── (b) c từ ROUND_TRIP_COST_PCT ─────────────────────────────────────────────────────────────────────────

def test_b_c_duoc_NHAP_TEN_tu_paper_metrics_khong_go_so():
    cay = ast.parse(FILE_LIB.read_text(encoding="utf-8"))
    nhap = [(n.module, a.name) for n in ast.walk(cay) if isinstance(n, ast.ImportFrom) for a in n.names]
    assert ("paper_metrics", "ROUND_TRIP_COST_PCT") in nhap
    ham = next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == "cong_kha_thi")
    assert "ROUND_TRIP_COST_PCT" in {n.id for n in ast.walk(ham) if isinstance(n, ast.Name)}
    so = {round(n.value, 4) for f in (FILE_LIB, FILE_TOOL) for n in ast.walk(ast.parse(f.read_text(encoding="utf-8")))
          if isinstance(n, ast.Constant) and isinstance(n.value, float)}
    assert not so & {0.46, 0.89, 1.22}, f"chi phi GO TAY trong may soan: {so & {0.46, 0.89, 1.22}}"


def test_b_c_doi_thi_cong_khong_goi_theo(monkeypatch):
    monkeypatch.setattr(SU, "ROUND_TRIP_COST_PCT", 0.5)
    kt = SU.cong_kha_thi(0.1, 10.0)
    assert kt["c"] == 0.5 and kt["rao"] == SU.rao_tai_chi_phi(10.0, 0.5)
    assert SU.cac_muc_c()["hien_tai"] == 0.5


# ── (c) cửa sổ: không rò dữ liệu ≥ mốc ───────────────────────────────────────────────────────────────────

def _ghi_cache(thu_muc: Path, kh: dict, monkeypatch):
    thu_muc.mkdir(parents=True, exist_ok=True)
    for m, d in kh.items():
        d.reset_index(drop=True).to_csv(thu_muc / f"{m}.csv", index=False)
    f = thu_muc / "moc.json"
    f.write_text(json.dumps({"moc_theo_ma": {m: "2000-01-01" for m in kh}}), encoding="utf-8")
    monkeypatch.setattr(E, "FILE_MOC", f)


def test_c_nap_cat_nen_ge_moc_ngay_luc_nap(tmp_path, monkeypatch):
    _ghi_cache(tmp_path / "c", _gia(n_post=N_POST, gai=True), monkeypatch)
    gia, n_tho, n_cat = TOOL.nap_gia(tmp_path / "c")
    assert n_cat == N_POST * N_MA and n_tho == (N_PRE + N_POST) * N_MA
    assert all(str(d.index[-1]) < S.MOC_DA_NHIN for d in gia.values())


def test_c_nen_gai_ge_moc_khong_doi_nhan_nao_va_khong_doi_M_nao(tmp_path, monkeypatch, kq_a):
    """Cùng giá trước mốc; một cache có thêm nến SAU mốc với giá nhân 10. Mọi số phải giống từng chữ số."""
    _ghi_cache(tmp_path / "gai", _gia(n_post=N_POST, gai=True), monkeypatch)
    gia, _, n_cat = TOOL.nap_gia(tmp_path / "gai")
    assert n_cat > 0
    kq_b = TOOL.chay(gia, _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)
    assert _bo_giay(kq_b) == _bo_giay(kq_a)
    na = S.nhan_sach(_gia())
    nb = S.nhan_sach(gia)
    pd.testing.assert_frame_equal(na, nb)


def test_c_loi_NO_neu_con_nen_ge_moc_chu_khong_im_lang(tmp_path, monkeypatch):
    _ghi_cache(tmp_path / "g", _gia(n_post=N_POST), monkeypatch)
    tho = E.nap_gia(tmp_path / "g")
    with pytest.raises(ValueError, match="RO du lieu"):
        TOOL.chay(tho, _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)


def test_c_de_xuat_den_moc_tu_cat_lop_thu_hai():
    """Lớp cắt THỨ HAI (`cat_den_phien`): đưa vào bảng điểm và giá CÓ hàng ≥ mốc thì kết quả vẫn bằng bản không có."""
    gia_pre, gia_cao = _gia(), _gia(n_post=N_POST, gai=True)
    nhan = S.nhan_sach(gia_pre)
    bang = S.diem_day(gia_pre, nhan, _phan_tich, None, bat_dau_hang=BAT_DAU)
    close_pre = pd.DataFrame({m: d["close"] for m, d in gia_pre.items()}).sort_index()
    close_cao = pd.DataFrame({m: d["close"] for m, d in gia_cao.items()}).sort_index()
    bang_cao = pd.concat([bang, bang.assign(ngay="2026-08-11", score=1e6)], ignore_index=True)
    xa = SU.de_xuat_den_moc(bang, close_pre, S.MOC_DA_NHIN)
    xb = SU.de_xuat_den_moc(bang_cao, close_cao, S.MOC_DA_NHIN)
    assert xa == xb and len(xa) == 11


def test_c_lop_cat_gia_mot_minh_du_chan_nhan_ngoai_moc():
    """Cô lập lớp cắt GIÁ: bảng điểm có hàng ở phiên cuối trước mốc (chưa có nhãn nếu giá bị cắt), giá có nến >= mốc
    nhân 10. Không cắt giá thì hàng ấy mượn giá sau mốc để có nhãn ⇒ kết quả đổi."""
    gia_pre, gia_cao = _gia(), _gia(n_post=N_POST, gai=True)
    bang = S.diem_day(gia_pre, S.nhan_sach(gia_pre), _phan_tich, None, bat_dau_hang=BAT_DAU)
    phien = sorted(gia_pre["T00"].index.astype(str).str.slice(0, 10))
    cuoi_bang = str(bang["ngay"].max())
    sau = [d for d in phien if d > cuoi_bang]
    assert len(sau) >= cb.NHIP, "bảng điểm thật phải dừng trước các phiên cuối (nhãn NaN ở đó)"
    mau = bang[bang["ngay"] == cuoi_bang]
    b2 = pd.concat([bang] + [mau.assign(ngay=d) for d in sau], ignore_index=True)
    close_pre = pd.DataFrame({m: d["close"] for m, d in gia_pre.items()}).sort_index()
    close_cao = pd.DataFrame({m: d["close"] for m, d in gia_cao.items()}).sort_index()
    assert SU.de_xuat_den_moc(b2, close_cao, S.MOC_DA_NHIN) == SU.de_xuat_den_moc(b2, close_pre, S.MOC_DA_NHIN)


def test_c_lop_cat_dong_mot_minh_bo_hang_ge_moc_ke_ca_giua_phien_cuoi_va_moc():
    gia_pre = _gia()
    bang = S.diem_day(gia_pre, S.nhan_sach(gia_pre), _phan_tich, None, bat_dau_hang=BAT_DAU)
    close_pre = pd.DataFrame({m: d["close"] for m, d in gia_pre.items()}).sort_index()
    xa = SU.de_xuat_den_moc(bang, close_pre, S.MOC_DA_NHIN)
    gai = bang[bang["ngay"] == bang["ngay"].max()]
    for ngay in ("2026-08-09", "2026-08-10", "2026-08-11"):
        b2 = pd.concat([bang, gai.assign(ngay=ngay, score=1e6)], ignore_index=True)
        assert SU.de_xuat_den_moc(b2, close_pre, S.MOC_DA_NHIN) == xa, ngay


def test_c_nhan_cac_phien_cuoi_la_NaN_va_so_phien_mat_duoc_dem(kq_a):
    """Nhãn cần giá tới T+h+1: `h + 1` phiên cuối trước mốc có nhãn NaN. Số ấy được tính ra và IN."""
    gia = _gia()
    nhan = S.nhan_sach(gia)
    mat = TOOL.so_phien_mat_chan_troi(nhan)
    assert mat == cb.NHIP + 1 == kq_a["du_lieu"]["so_phien_mat_chan_troi"]
    assert nhan.iloc[-mat:].isna().all().all() and nhan.iloc[-mat - 1].notna().any()
    assert TOOL.so_phien_mat_chan_troi(pd.DataFrame(np.nan, index=range(5), columns=["a"])) == 5


# ── (d) hai cổng: ca biên ────────────────────────────────────────────────────────────────────────────────

def test_d_cong_kha_thi_BANG_thi_QUA_va_nhu_nhat_thi_LOAI():
    sigma = 9.5
    rao = SU.rao_tai_chi_phi(sigma, SU.ROUND_TRIP_COST_PCT)
    assert SU.cong_kha_thi(rao, sigma)["qua"] is True
    assert SU.cong_kha_thi(rao * (1 - 1e-9), sigma)["qua"] is False
    assert SU.cong_kha_thi(rao * (1 + 1e-9), sigma)["qua"] is True


def test_d_cong_luc_BANG_thi_QUA_va_khong_do_duoc_thi_KHONG_qua():
    mde = SU.mde80(0.012, 13)
    assert SU.cong_luc(mde, mde)["qua"] is True
    assert SU.cong_luc(mde * (1 - 1e-9), mde)["qua"] is False
    kh = SU.cong_luc(0.5, None)
    assert kh["qua"] is False and kh["khong_doc_duoc"] is True and kh["mde80"] is None


def test_d_trang_thai_va_ket_cuc():
    qua, loai = {"qua": True}, {"qua": False}
    L = lambda q: {"qua": q, "khong_doc_duoc": False}  # noqa: E731
    assert SU.trang_thai_phieu(qua, L(True)) == "QUA_HAI_CONG"
    assert SU.trang_thai_phieu(loai, L(True)) == "LOAI_KHA_THI"
    assert SU.trang_thai_phieu(qua, L(False)) == "LOAI_LUC"
    assert SU.trang_thai_phieu(loai, L(False)) == "LOAI_CA_HAI"
    assert SU.trang_thai_phieu(qua, {"qua": False, "khong_doc_duoc": True}) == "KHONG_DOC_DUOC"
    p = lambda t: {"trang_thai": t, "qua_ca_hai": t == "QUA_HAI_CONG"}  # noqa: E731
    assert SU.ket_cuc([p("LOAI_CA_HAI"), p("LOAI_LUC")]) == "KHONG DAT"
    assert SU.ket_cuc([p("LOAI_CA_HAI"), p("QUA_HAI_CONG")]) == "CO PHIEU QUA"
    assert SU.ket_cuc([p("KHONG_DOC_DUOC"), p("KHONG_DOC_DUOC")]) == "KHONG DOC DUOC"
    assert SU.ket_cuc([]) == "KHONG DAT"


def test_sigma_nhan_la_numpy_ddof_0_va_cac_hang_so_ky():
    assert SU.sigma_nhan([1.0, 2.0, 3.0, 4.0]) == float(np.std([1.0, 2.0, 3.0, 4.0])) != float(np.std([1, 2, 3, 4], ddof=1))
    assert SU.BUOC_CUA_SO == 21 == cb.NHIP and SU.TRAN_BUOC7_H20 == 0.0071 and SU.DO_LECH_B2 == 0.02
    assert TOOL.NHIP_B2 == 20 != cb.NHIP and SU.PHAN_VI_SAN == 0.95 and SU.K_THEM == 12
    assert SU.CHI_PHI_THUC_THI_ODO21 == 0.76 and SU.LUC == 0.80 and SU.HE_SO_LUC == 0.842
    assert SU.HAT == 20261203, "hạt sàn nhiễu: đổi nó là đổi số B1 đã in; nằm trong băm"


def test_lap_hang_NO_khi_hang_khong_co_nhan_huu_han_hay_khong_co_trong_bang_nhan():
    gia = _gia()
    nhan = S.nhan_sach(gia)
    bang = S.diem_day(gia, nhan, _phan_tich, None, bat_dau_hang=BAT_DAU)
    X, y, chi_so = SU.lap_hang(bang.head(200), nhan)
    assert len(y) == 200 and np.isfinite(y).all() and X.shape == (200, 5) and sum(len(v) for v in chi_so.values()) == 200
    cuoi = sorted(nhan.index)[-1]
    xau = bang.head(5).assign(ngay=cuoi)          # phiên cuối: nhãn NaN
    with pytest.raises(ValueError, match="khong co nhan huu han"):
        SU.lap_hang(xau, nhan)
    la = bang.head(5).assign(ngay="1999-01-01")   # ngày không có trong bảng nhãn
    with pytest.raises(ValueError, match="khong co trong bang nhan"):
        SU.lap_hang(la, nhan)


def test_b2_tran_h20_khac_tran_h21_va_co_nghi_ro_theo_dung_nguong(kq_a):
    assert kq_a["tran_h20"] != kq_a["tran"]
    assert kq_a["lech_b2"] == abs(kq_a["tran_h20"] - SU.TRAN_BUOC7_H20)
    assert kq_a["nghi_ro"] == (kq_a["lech_b2"] > SU.DO_LECH_B2)


def test_b2_va_M1_tinh_lai_doc_lap_tu_bang_diem_voi_nhan_dung_nhip(kq_a):
    """Tái dựng trần ở h = 21 và h = 20 bằng đường KHÁC (vòng lặp thô, nhãn tự lấy), phải khớp số của `chay`."""
    gia = _gia()
    bang = S.diem_day(gia, S.nhan_sach(gia), _phan_tich, None, bat_dau_hang=BAT_DAU)
    X = bang[list(cb.THANH_PHAN)].to_numpy(float)
    for h, khoa in ((21, "tran"), (20, "tran_h20")):
        nh = E.nhan_vuot_ro(gia, h)
        nh.index = nh.index.astype(str).str.slice(0, 10)
        y = np.array([nh.loc[n, m] for n, m in zip(bang["ngay"], bang["symbol"])])
        assert abs(E.khop_va_rho(X, y) - kq_a[khoa]) < 1e-9, (h, khoa)
        if h == 21:
            assert abs(float(np.std(y)) - kq_a["sigma"]) < 1e-9


def test_d_K_phay_la_K_cong_12_va_he_so_luc_3_733():
    assert SU.k_phay(_so_uv(1)) == 13 and SU.k_phay(_so_uv(2)) == 14
    assert round(SU.he_so_luc(13), 3) == 3.733 and round(SU.he_so_luc(2), 3) == 3.083
    ref = NormalDist().inv_cdf(1 - 0.025 / 13) + 0.842
    assert SU.mde80(0.01, 13) == 0.01 * ref and SU.mde80(None, 13) is None
    assert abs(NormalDist().inv_cdf(SU.LUC) - SU.HE_SO_LUC) < 1e-3


def test_d_may_do_bat_ca_BIET_TRUOC_va_cong_kha_thi_TRUOT_khi_nhan_xao():
    """Điều khiển dương/âm của trần: tiêm một cột có IC biết trước ⇒ trần thấy nó; nhãn xáo ⇒ trần về ~0."""
    rng = np.random.default_rng(11)
    n = 60000
    y = rng.normal(0, 10, n)
    X = rng.normal(0, 1, (n, 5))
    X[:, 2] = 0.35 * (y / 10) + math.sqrt(1 - 0.35 ** 2) * rng.normal(0, 1, n)
    assert SU.tran_ic(X, y) > 0.30
    xao = rng.permutation(y)
    assert abs(SU.tran_ic(X, xao)) < 0.03
    assert SU.cong_kha_thi(SU.tran_ic(X, y), 10.0)["qua"] is True
    assert SU.cong_kha_thi(SU.tran_ic(X, xao), 10.0)["qua"] is False


# ── σ_null ở cỡ 252 ──────────────────────────────────────────────────────────────────────────────────────

def test_cua_so_252_buoc_21_va_tom_tat_null(kq_a):
    gia = _gia()
    nhan = S.nhan_sach(gia)
    bang = S.diem_day(gia, nhan, _phan_tich, None, bat_dau_hang=BAT_DAU)
    cs = SU.cac_cua_so(bang, nhan)
    phien = sorted(set(bang["ngay"]))
    assert len(cs) == (len(phien) - cb.MOC_DOC) // 21 + 1 == kq_a["so_cua_so_252"]
    assert cs[0] == (phien[0], phien[cb.MOC_DOC - 1]) and cs[1][0] == phien[21]
    sds = SU.sigma_null_cac_cua_so(bang, nhan, T.ho_spec_f()["deu"], cs)
    assert len(sds) == len(cs) and all(x is not None and x > 0 for x in sds)
    tt = SU.tom_tat_null([0.3, None, 0.1, 0.2, 0.4])
    assert tt == {"n_cua_so": 4, "n_cua_so_tong": 5, "min": 0.1, "trung_vi": 0.25, "max": 0.4}
    lech = SU.tom_tat_null([0.1, 0.2, 0.9])
    assert lech["trung_vi"] == 0.2 and lech["min"] == 0.1 and lech["max"] == 0.9, "số phán là TRUNG VỊ, không phải trung bình"
    assert SU.tom_tat_null([None, None])["trung_vi"] is None
    # cửa sổ có ít hơn MIN_MA mã đủ ⇒ None, không số
    it = bang[bang["symbol"].isin(_ma()[: cb.MIN_MA - 1])]
    assert all(x is None for x in SU.sigma_null_cac_cua_so(it, nhan, T.ho_spec_f()["deu"], cs))


# ── toàn đường (một đường) ──────────────────────────────────────────────────────────────────────────────

def test_chay_toan_duong_11_phieu_nhat_quan(kq_a):
    kq = kq_a
    assert kq["k"] == 1 and kq["k_phay"] == 13 and kq["so_ma_du"] == N_MA
    assert [p["ten"] for p in kq["phieu"]].__len__() == 11 == len(T.ho_spec_f())
    assert {p["ten"] for p in kq["phieu"]} == set(T.ho_spec_f())
    for p in kq["phieu"]:
        assert p["m"] == 11 and p["trang_thai"] in SU.TRANG_THAI and len(p["bam"]) == 64
        assert p["cong_kha_thi"]["qua"] == kq["kha_thi"]["qua"], "cổng khả thi phán ở mức NGUỒN"
        assert p["qua_ca_hai"] == (p["cong_kha_thi"]["qua"] and p["cong_luc"]["qua"])
        assert p["sigma_null_252"]["n_cua_so"] == kq["so_cua_so_252"]
        assert p["kiem_phieu"] in (KD.PASS, KD.REVISE, KD.REJECT)
    assert kq["ket_cuc"] == SU.ket_cuc(kq["phieu"]) in SU.TEN_KET_CUC
    assert kq["kha_thi"]["tran"] == kq["tran"] and kq["kha_thi"]["sigma"] == kq["sigma"]
    uv1 = {p["ten"]: p["kiem_phieu"] for p in kq["phieu"]}["bo_risk_score"]
    assert uv1 == KD.REJECT, "bo_risk_score trùng UV-001: bảng kiểm BƯỚC 305 gắn REJECT (chỉ in, không loại)"


def test_chay_khong_du_ma_thi_KHONG_DOC_DUOC():
    kh = {m: d for m, d in list(_gia().items())[: cb.MIN_MA - 1]}
    kq = TOOL.chay(kh, _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)
    assert kq["ket_cuc"] == "KHONG DOC DUOC" and kq["phieu"] == []


def test_in_ket_qua_so_lieu_tho_truoc_nhan_sau_va_du_nhan(kq_a):
    dong = []
    TOOL.in_ket_qua(kq_a, dong.append)
    van = "\n".join(dong)
    assert van.index("DU LIEU") < van.index("[Da khai M1]") < van.index("[Da khai M3]")
    for nhan in ("M1", "M2", "M3", "M4-M6", "M7", "B1", "B2", "B3", "B4", "B5", "B6", "KET CUC (M8)", "diem tinh lai"):
        assert nhan in van, nhan
    assert "so_phien_mat_chan_troi = 22" in van


# ── (e) băm tiền đăng ký ─────────────────────────────────────────────────────────────────────────────────

KHOA_HANG_SO = {"alpha", "luc", "he_so_luc", "p", "c", "h", "k_phay", "moc_doc", "min_ma", "moc_da_nhin",
                "bien_khai_ngay", "buoc_cua_so", "hat", "so_hoan_vi", "phan_vi_san"}


def _bam(hs=None, spec=None, dx=None):
    ho = T.ho_spec_f()["mono_trend_score"]
    return SU.bam_tieu_chi(spec or ho, dx or SU.dan_xuat_tu_ten("mono_trend_score"),
                           hs or SU.hang_so_tieu_chi(1, "2026-08-10"))


def test_e_bam_co_DUNG_cac_khoa_da_ky_va_la_sha256_xac_dinh():
    hs = SU.hang_so_tieu_chi(1, "2026-08-10")
    assert set(hs) == KHOA_HANG_SO
    assert hs["k_phay"] == 13 and hs["c"] == SU.ROUND_TRIP_COST_PCT and hs["h"] == 21 and hs["moc_doc"] == 252
    b = _bam()
    assert len(b) == 64 and set(b) <= set("0123456789abcdef") and b == _bam()
    dao = dict(reversed(list(hs.items())))
    assert _bam(hs=dao) == b, "thứ tự khoá không được đổi băm (JSON chuẩn tắc, khoá sắp)"


@pytest.mark.parametrize("khoa", sorted(KHOA_HANG_SO))
def test_e_doi_MOI_khoa_hang_so_thi_bam_DOI(khoa):
    hs = SU.hang_so_tieu_chi(1, "2026-08-10")
    sua = dict(hs)
    sua[khoa] = "doi" if isinstance(hs[khoa], str) else hs[khoa] + 1
    assert _bam(hs=sua) != _bam(hs=hs), khoa


def test_e_bam_mac_dinh_khop_gia_tri_vang():
    """GHIM từng byte của gói băm (khoá, thứ tự, `n_can`, `cua_so_doc`, mọi hằng số ký). Giá trị vàng tính bằng
    `python -c "import test_soan_ung_vien as T; print(T._bam())"` ở phiên 03/12/2026; ai đổi cấu trúc gói phải đổi cả dòng này."""
    assert _bam() == "c57c4d7cd7ede5a8e762742fb92c6a576516d7b862ee431d75b2721cfd01b8c3"


def test_e_doi_spec_hay_dan_xuat_thi_bam_doi():
    ho = T.ho_spec_f()
    assert _bam(spec=ho["mono_sr_score"]) != _bam()
    assert _bam(dx={"loai": "bo_mot", "tham_so": ["trend_score"]}) != _bam()
    assert _bam(dx={"loai": "mono", "tham_so": ["sr_score"]}) != _bam()


def test_e_HANG_SO_SONG_doi_thi_hang_so_tieu_chi_doi(monkeypatch):
    """Đổi hằng số ĐANG ĐỌC (không đổi tham số của hàm) ⇒ băm đổi: ai sửa `MOC_DOC`/α sau lượt chạy làm gác đỏ."""
    goc = SU.hang_so_tieu_chi(1, "2026-08-10")
    for mod, ten in ((cb, "MOC_DOC"), (cb, "ALPHA"), (cb, "MIN_MA"), (cb, "NHIP"), (cx, "BIEN_KHAI_NGAY"),
                     (SU, "ROUND_TRIP_COST_PCT"), (SU, "P_TOP"), (SU, "K_THEM"), (SU, "HE_SO_LUC"), (SU, "LUC"),
                     (SU, "HAT"), (SU, "SO_HOAN_VI"), (SU, "BUOC_CUA_SO"), (SU, "PHAN_VI_SAN")):
        cu = getattr(mod, ten)
        monkeypatch.setattr(mod, ten, ">=!" if isinstance(cu, str) else cu + 1)
        try:
            assert SU.hang_so_tieu_chi(1, "2026-08-10") != goc, ten
        finally:
            monkeypatch.setattr(mod, ten, cu)
    assert SU.hang_so_tieu_chi(2, "2026-08-10")["k_phay"] == 14 and SU.hang_so_tieu_chi(1, "2026-08-11") != goc


def test_e_dan_xuat_suy_tu_ten_va_bang_kiem_nhan_ca_11():
    ho = T.ho_spec_f()
    so = {"ung_vien": {}}
    for ten, spec in ho.items():
        dx = SU.dan_xuat_tu_ten(ten)
        kq = KD.kiem_phieu({"spec": spec, "dan_xuat": dx, "da_doc_ket_qua_som": False}, so)
        assert kq["muc"][0]["ket_qua"] == KD.PASS, (ten, kq["muc"][0])
    with pytest.raises(ValueError):
        SU.dan_xuat_tu_ten("tay_x")
    with pytest.raises(ValueError):
        SU.dan_xuat_tu_ten("mono_news_score")


# ── (f) sổ họ ────────────────────────────────────────────────────────────────────────────────────────────

def _khoi(lan_k=1):
    return {"ngay": "2026-12-03", "commit_ky": "a" * 40, "commit_ma": "b" * 40, "bam_cache": "c" * 64, "cache": "x",
            "cua_so_s": "2025-01-01", "sigma": 9.0, "tran": 0.01, "tran_h20": 0.01, "rao": {}, "k": lan_k,
            "k_phay": lan_k + 12, "so_cua_so_252": 3, "ket_cuc": "KHONG DAT"}


def test_f_so_ho_giu_MOI_phieu_ke_ca_bi_loai_va_chi_them(kq_a):
    ps = kq_a["phieu"]
    assert any(not p["qua_ca_hai"] for p in ps)
    so0 = SU.so_ho_rong()
    so1 = SU.them_vao_so(so0, _khoi(), ps)
    assert so0 == SU.so_ho_rong(), "không được sửa đầu vào"
    assert len(so1["phieu"]) == 11 == so1["lan_chay"][0]["so_phieu"]
    assert [p["ten"] for p in so1["phieu"]] == [p["ten"] for p in ps]
    assert all(p["lan"] == 1 for p in so1["phieu"])
    so2 = SU.them_vao_so(so1, _khoi(), ps)
    assert len(so2["phieu"]) == 22 and so2["lan_chay"][1]["lan"] == 2 and so2["phieu"][-1]["lan"] == 2
    assert SU.kiem_chi_them(so1, so2) == [] and SU.kiem_chi_them(so0, so1) == []


def test_f_kiem_chi_them_bat_sua_va_xoa(kq_a):
    so1 = SU.them_vao_so(SU.so_ho_rong(), _khoi(), kq_a["phieu"])
    so2 = SU.them_vao_so(so1, _khoi(), kq_a["phieu"])
    sua = copy.deepcopy(so2)
    sua["phieu"][3]["delta"] += 1
    assert SU.kiem_chi_them(so1, sua)
    xoa = copy.deepcopy(so2)
    del xoa["phieu"][0]
    assert SU.kiem_chi_them(so1, xoa)
    sua2 = copy.deepcopy(so2)
    sua2["lan_chay"][0]["ngay"] = "2020-01-01"
    assert SU.kiem_chi_them(so1, sua2)


def _phieu_that(kq):
    """Phiếu mang băm tính từ hằng số HIỆN TẠI (như tool ghi)."""
    hs = SU.hang_so_tieu_chi(kq["k"], S.MOC_DA_NHIN)
    return [dict(p, bam=SU.bam_tieu_chi(p["spec"], p["dan_xuat"], hs)) for p in kq["phieu"]]


def test_f_kiem_so_ho_tinh_lai_bam_khop_va_bat_bam_hong(kq_a):
    so = SU.them_vao_so(SU.so_ho_rong(), _khoi(kq_a["k"]), _phieu_that(kq_a))
    assert SU.kiem_so_ho(so, S.MOC_DA_NHIN) == []
    hong = copy.deepcopy(so)
    hong["phieu"][2]["bam"] = "0" * 64
    assert any("bam luu" in x for x in SU.kiem_so_ho(hong, S.MOC_DA_NHIN))
    sai_m = copy.deepcopy(so)
    sai_m["phieu"][1]["m"] = 10
    assert any(" m " in x for x in SU.kiem_so_ho(sai_m, S.MOC_DA_NHIN))
    thieu = copy.deepcopy(so)
    del thieu["phieu"][-1]
    assert any("so_phieu" in x for x in SU.kiem_so_ho(thieu, S.MOC_DA_NHIN))
    # đổi hằng số SAU lượt chạy: băm tính lại lệch ⇒ gác ĐỎ
    assert SU.kiem_so_ho(so, "2026-08-11"), "đổi MOC_DA_NHIN sau lượt chạy phải làm băm lệch"


def test_f_hang_so_doi_sau_luot_chay_lam_gac_do(kq_a, monkeypatch):
    so = SU.them_vao_so(SU.so_ho_rong(), _khoi(kq_a["k"]), _phieu_that(kq_a))
    assert SU.kiem_so_ho(so, S.MOC_DA_NHIN) == []
    monkeypatch.setattr(cb, "MOC_DOC", cb.MOC_DOC + 1)
    assert SU.kiem_so_ho(so, S.MOC_DA_NHIN), "ai sửa MOC_DOC sau lượt chạy phải làm gác ĐỎ"


def test_f_ghi_so_ho_chi_ghi_mot_tep_va_chi_them(kq_a, tmp_path):
    f = tmp_path / "ho-de-xuat.json"
    khoi = TOOL.khoi_lan_chay(kq_a, "2026-12-03", "a" * 40, "b" * 40, "c" * 64, "x")
    kq = dict(kq_a, phieu=_phieu_that(kq_a))
    TOOL.ghi_so_ho(f, kq, khoi)
    d1 = json.loads(f.read_text(encoding="utf-8"))
    assert sorted(p.name for p in tmp_path.iterdir()) == ["ho-de-xuat.json"], "tệp tạm phải được đổi tên, không để lại"
    assert len(d1["phieu"]) == 11 and len(d1["lan_chay"]) == 1 and d1["lan_chay"][0]["k"] == 1
    TOOL.ghi_so_ho(f, kq, khoi)
    d2 = json.loads(f.read_text(encoding="utf-8"))
    assert len(d2["phieu"]) == 22 and d2["phieu"][:11] == d1["phieu"] and d2["lan_chay"][0] == d1["lan_chay"][0]
    hong = dict(kq, phieu=[dict(p, bam="0" * 64) for p in kq["phieu"]])
    with pytest.raises(ValueError, match="so ho khong hop le"):
        TOOL.ghi_so_ho(f, hong, khoi)
    assert json.loads(f.read_text(encoding="utf-8")) == d2, "ghi hỏng không được làm đổi tệp"


def test_f_so_ho_that_neu_da_ghi_thi_hop_le():
    """Sổ họ THẬT ở HEAD (có sau lượt chạy tay của BƯỚC 317): băm tính lại từ hằng số ở HEAD phải khớp."""
    if not FILE_SO_HO.exists():
        return
    so = json.loads(FILE_SO_HO.read_text(encoding="utf-8"))
    assert SU.kiem_so_ho(so, S.MOC_DA_NHIN) == []
    assert so["lan_chay"] and all(k["so_phieu"] == 11 for k in so["lan_chay"])


def test_chay_phieu_qua_ma_vuot_tran_thang_thi_trang_thai_TRAN_THANG(monkeypatch):
    """Cả hai cổng qua (ép bằng thay hai hàm nhỏ). Hôm nay cùng THÁNG với một dòng đã khai ⇒ TRAN_THANG; khác tháng thì không."""
    import datetime as dt
    from types import SimpleNamespace as NS
    monkeypatch.setattr(SU, "cong_kha_thi", lambda tran, sigma: {"c": 0.46, "sigma": sigma, "rao": 0.0, "tran": 1.0, "qua": True})
    monkeypatch.setattr(SU, "mde80", lambda sd, kp: -1.0)
    for ngay, mong in ((dt.date(2026, 10, 20), "TRAN_THANG"), (dt.date(2026, 12, 3), "QUA_HAI_CONG")):
        monkeypatch.setattr(TOOL, "datetime", NS(date=NS(today=lambda ngay=ngay: ngay)))
        kq = TOOL.chay(_gia(), _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)
        assert {p["trang_thai"] for p in kq["phieu"]} == {mong}, (ngay, {p["trang_thai"] for p in kq["phieu"]})


def test_chay_phieu_bi_loai_khong_bao_gio_mang_TRAN_THANG(monkeypatch, kq_a):
    """Trần tháng chỉ xét phiếu ĐÃ qua cả hai cổng; phiếu loại giữ nguyên trạng thái dù hôm nay cùng tháng với dòng đã khai."""
    import datetime as dt
    from types import SimpleNamespace as NS
    assert not any(p["qua_ca_hai"] for p in kq_a["phieu"]), "dữ liệu tổng hợp phải cho toàn phiếu loại"
    monkeypatch.setattr(TOOL, "datetime", NS(date=NS(today=lambda: dt.date(2026, 10, 20))))
    kq = TOOL.chay(_gia(), _phan_tich, _so_uv(1), bat_dau_hang=BAT_DAU, so_hoan_vi=30)
    assert [p["trang_thai"] for p in kq["phieu"]] == [p["trang_thai"] for p in kq_a["phieu"]]
    assert "TRAN_THANG" not in {p["trang_thai"] for p in kq["phieu"]}


def test_tran_thang_chi_dem_dong_da_khai():
    so = _so_uv(1)       # UV-001 khai 2026-10-02
    spec = T.ho_spec_f()["deu"]
    assert SU.kiem_tran_thang(so, spec, "2026-10-20") == "TRAN_THANG"
    assert SU.kiem_tran_thang(so, spec, "2026-12-03") is None


# ── (g) nhập hẹp + ranh giới ─────────────────────────────────────────────────────────────────────────────

CHO_PHEP = {"cat_den_phien", "de_xuat", "thong_ke_null"}
CAM = {"chay_vong", "nang_cap", "khai_ung_vien"}


def _nhap_vong_hoc_gia(cay) -> set:
    ra = set()
    for n in ast.walk(cay):
        if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] == "vong_hoc_gia":
            ra |= {a.name for a in n.names}
    return ra


def test_g_hai_file_chi_nhap_ba_ham_cua_vong_hoc_gia_va_khong_nhap_thi_truong_gia():
    for f in (FILE_LIB, FILE_TOOL):
        cay = ast.parse(f.read_text(encoding="utf-8"))
        assert _nhap_vong_hoc_gia(cay) <= CHO_PHEP, f.name
        nhac = {n.attr for n in ast.walk(cay) if isinstance(n, ast.Attribute)} | {n.id for n in ast.walk(cay)
                                                                                 if isinstance(n, ast.Name)}
        assert not nhac & CAM, (f.name, nhac & CAM)
        for n in ast.walk(cay):
            if isinstance(n, ast.Import):
                assert not {a.name.split(".")[0] for a in n.names} & {"vong_hoc_gia", "thi_truong_gia"}, f.name
            if isinstance(n, ast.ImportFrom):
                assert (n.module or "").split(".")[0] != "thi_truong_gia", f.name
    assert _nhap_vong_hoc_gia(ast.parse(FILE_LIB.read_text(encoding="utf-8"))) == CHO_PHEP


def test_g_phep_thu_nhap_bat_duoc_hai_chieu():
    xau = ["from vong_hoc_gia import chay_vong", "from vong_hoc_gia import de_xuat, nang_cap",
           "from vong_hoc_gia import khai_ung_vien as k"]
    for m in xau:
        assert _nhap_vong_hoc_gia(ast.parse(m)) - CHO_PHEP, m
    tot = ["from vong_hoc_gia import de_xuat, thong_ke_null, cat_den_phien", "import numpy"]
    for m in tot:
        assert not _nhap_vong_hoc_gia(ast.parse(m)) - CHO_PHEP, m


BI_CAM_NHAP = {"requests", "urllib", "http", "httpx", "socket", "gspread", "sheets_store", "google", "anthropic",
               "openai", "paper_runner", "paper_trading", "run_daily", "walkforward", "hau_kiem_loi", "ban_tin",
               "gui_ban_tin_telegram", "san_dau"}


def test_g_khong_mang_khong_sheets_khong_api_tra_tien_khong_duong_that():
    for f in (FILE_LIB, FILE_TOOL):
        cay = ast.parse(f.read_text(encoding="utf-8"))
        goc = set()
        for n in ast.walk(cay):
            if isinstance(n, ast.Import):
                goc |= {a.name.split(".")[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                goc.add((n.module or "").split(".")[0])
        assert not goc & BI_CAM_NHAP, (f.name, goc & BI_CAM_NHAP)


def test_g_chi_mot_cho_ghi_dia_la_ghi_so_ho():
    """Lõi thuần KHÔNG ghi đĩa; tool chỉ ghi trong `ghi_so_ho` (một tệp, qua tệp tạm)."""
    ghi = {"write_text", "write_bytes", "open", "to_csv", "to_json", "to_parquet", "dump", "replace", "rename"}

    def goi(cay):
        return [(n.lineno, getattr(n.func, "attr", getattr(n.func, "id", ""))) for n in ast.walk(cay)
                if isinstance(n, ast.Call) and getattr(n.func, "attr", getattr(n.func, "id", "")) in ghi]
    assert goi(ast.parse(FILE_LIB.read_text(encoding="utf-8"))) == []
    cay = ast.parse(FILE_TOOL.read_text(encoding="utf-8"))
    ham = next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == "ghi_so_ho")
    trong = set(goi(ham))
    assert trong and set(goi(cay)) == trong, "có chỗ ghi đĩa ngoài `ghi_so_ho`"


def test_g_khong_goi_khoa_CLI_cua_sang_ung_vien_va_khong_sang_ai():
    """`diem_day` là hàm thư viện được cho phép (chỉ đo trần); lệnh khoá `bang-day`/`sang` KHÔNG được gọi."""
    cay = ast.parse(FILE_TOOL.read_text(encoding="utf-8"))
    ten = {n.attr for n in ast.walk(cay) if isinstance(n, ast.Attribute)}
    assert "diem_day" in ten and not ten & {"sang", "sang_mot", "_lenh_bang_day", "_lenh_sang", "ghi_bang_day",
                                            "_cho_phep_chay"}


# ── dòng lệnh ────────────────────────────────────────────────────────────────────────────────────────────

def test_main_ghi_thieu_commit_ky_thi_ma_thoat_2(capsys):
    assert TOOL.main(["--ghi"]) == 2


def test_main_cache_rong_thi_ma_thoat_2_va_khong_ghi_gi(tmp_path, monkeypatch, capsys):
    (tmp_path / "moc.json").write_text(json.dumps({"moc_theo_ma": {"AAA": "2000-01-01"}}), encoding="utf-8")
    monkeypatch.setattr(E, "FILE_MOC", tmp_path / "moc.json")
    truoc = FILE_SO_HO.exists()
    assert TOOL.main(["--cache", str(tmp_path), "--ghi", "--commit-ky", "a" * 40]) == 2
    assert FILE_SO_HO.exists() == truoc


def test_tool_nap_ten_goc_khong_nham_voi_chinh_no():
    """`soan_ung_vien` trong tool phải là mô-đun GỐC (có `rao_tai_chi_phi`), không phải chính `tools/soan_ung_vien.py`."""
    assert TOOL.SU is SU and hasattr(TOOL.SU, "rao_tai_chi_phi") and TOOL.SU.__file__ == str(FILE_LIB)
