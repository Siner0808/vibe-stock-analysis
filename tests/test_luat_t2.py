"""Gác LUẬT T+2 Ở SỔ ẢO (BƯỚC 347; tiêu chí ĐO 41): cổ phiếu mua chỉ bán được khi đã về.

Bảng (T = phiên lệnh mua khớp), chỉ với lệnh mua khớp từ mốc `t2_tu_ngay`:

| phiên | cắt lỗ / chốt lời cứng            | bán theo tín hiệu, trần giữ, người dùng |
|-------|-----------------------------------|------------------------------------------|
| T+1   | không thể                         | không thể                                |
| T+2   | `min(SL, giá đóng)` / `min(TP, …)` | không thể                               |
| T+3   | như cũ: `min(SL, giá mở)`         | như cũ: giá mở                           |

Lịch 2026–2027 dùng ở dưới là `lich_giao_dich` thật: thứ Hai 28/12/2026 = T; 29/12 = T+1; 30/12 = T+2; 31/12 = T+3;
01/01/2027 nghỉ; 04/01 và 05/01 là hai phiên tiếp theo. Mọi test offline.
"""
from __future__ import annotations

import ast
import dataclasses
import pathlib
import sys
from datetime import datetime

import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))

import ban_tin as bt  # noqa: E402
import lua_chon_nguoi_dung as lc  # noqa: E402
import nhat_ky_vi_sao as nkv  # noqa: E402
import paper_runner as pr  # noqa: E402
import paper_trading as pt  # noqa: E402
import walkforward as wf  # noqa: E402

T = "2026-12-28"                 # phiên mua của hầu hết ca: đúng mốc
T1, T2, T3 = "2026-12-29", "2026-12-30", "2026-12-31"
T4, T5 = "2027-01-04", "2027-01-05"


@pytest.fixture(autouse=True)
def _tat_hoc(monkeypatch):
    """Cắt lỗ ghi vào bộ máy học là chuyện khác; ở đây tắt."""
    import post_mortem_learning as pml

    class _Tat:
        enabled = False

    monkeypatch.setattr(pml, "get_learning_engine", lambda *a, **k: _Tat())


def _cfg(**kw) -> pt.CauHinhVao:
    co = dict(cho_phep_mo_lenh_moi=True, buy_threshold=62, tran_von_cam_ket_pct=100.0, cong_vni_bat=False,
              do_rong_nguong=0, nghi_sau_lo_ngay=0, loc_imom_phan_vi=0, chot_sut_giam_nguong=0,
              chot_sut_giam_phien=20, exit_signal_threshold=45, max_hold_sessions=60, chot_loi_cung=False,
              t2_tu_ngay=T)
    co.update(kw)
    return pt.CauHinhVao(**co)


def _so(status=pt.Status.OPEN, ngay_vao=T, sl=28_000.0, tp=33_000.0, ngay_tin_hieu=None, lich=None):
    so = pt.PaperTradingJournal(":memory:")
    so.lich_phien = lich
    so.db.execute(
        "INSERT INTO trades (symbol, exchange, signal_date, entry_date, entry_price, stop_loss, take_profit,"
        " size_pct, entry_score, exit_date, status) VALUES ('FPT','HOSE','2026-12-25',?,30000.0,?,?,10.0,70,?,?)",
        (ngay_vao, sl, tp, ngay_tin_hieu, status))
    so.db.commit()
    return so


def _nen(mo=30_000.0, cao=30_500.0, thap=29_500.0, dong=30_000.0, **kw):
    """Nến không khối lượng: trượt giá không áp, giá khớp là giá mô hình nói."""
    return dict(open=mo, high=cao, low=thap, close=dong, **kw)


def _xet(so, ngay, nen, cau=None, diem=70):
    so.evaluate_open("FPT", ngay, nen, current_score=diem, cau_hinh=cau or _cfg())
    return so.all_trades()[0]


# ── 1. Đếm phiên ─────────────────────────────────────────────────────
def test_dem_phien_theo_lich_cong_bo_nhay_qua_ngay_nghi():
    assert [pt.so_phien_sau(T, n) for n in (T, T1, T2, T3, T4)] == [0, 1, 2, 3, 4]
    assert pt.so_phien_sau("2026-12-30", "2027-01-04") == 2            # 31/12 · (01/01 nghỉ) · 04/01
    assert pt.phien_thu(T, 3) == T3 and pt.phien_thu("2026-12-30", 3) == T5
    assert pt.phien_thu("2026-12-30", 2) == T4
    assert pt.phien_thu("2027-12-30", 3) is None                       # lịch hết ở 31/12/2027: không đoán


def test_dem_phien_theo_lich_cua_luot_chay():
    lich = ("2022-01-04", "2022-01-05", "2022-01-07", "2022-01-10")
    assert pt.so_phien_sau("2022-01-04", "2022-01-07", lich) == 2
    assert pt.so_phien_sau("2022-01-05 07:00:00", "2022-01-10", lich) == 2
    for a, b in (("2022-01-03", "2022-01-05"), ("2022-01-05", "2022-01-11")):
        with pytest.raises(pt.LichKhongPhu):
            pt.so_phien_sau(a, b, lich)
    with pytest.raises(pt.LichKhongPhu):
        pt.so_phien_sau("2022-01-04", "2022-01-05", ())


def test_ngoai_lich_cong_bo_thi_NO_va_noi_ten_bang():
    with pytest.raises(pt.LichKhongPhu, match="NGAY_NGHI"):
        pt.so_phien_sau("2027-12-30", "2028-01-03")
    so = _so(ngay_vao="2027-12-30")
    with pytest.raises(pt.LichKhongPhu):
        _xet(so, "2028-01-03", _nen(thap=27_000.0))


def test_khong_cham_SL_thi_khong_can_dem():
    so = _so(ngay_vao="2027-12-30")
    assert _xet(so, "2028-01-03", _nen(dong=29_600.0, cao=29_900.0)).status == pt.Status.OPEN


# ── 2. Lệnh đặt sẵn: ba ô của cột cắt lỗ / chốt lời ──────────────────
def test_T1_khong_cat_lo_duoc():
    t = _xet(_so(), T1, _nen(mo=27_000.0, thap=26_800.0, cao=27_600.0, dong=27_500.0))
    assert t.status == pt.Status.OPEN and t.exit_price is None


@pytest.mark.parametrize("dong,gia_ra", [(27_500.0, 27_500.0),      # đóng dưới SL: giá đóng
                                         (29_000.0, 28_000.0)])     # đóng trên SL: chính SL
def test_T2_cat_lo_o_so_NHO_HON_giua_SL_va_gia_dong(dong, gia_ra):
    t = _xet(_so(), T2, _nen(mo=27_000.0, thap=26_800.0, cao=29_200.0, dong=dong))
    assert (t.status, t.exit_reason, t.exit_price) == (pt.Status.CLOSED, "STOP_LOSS", gia_ra)


def test_T3_cat_lo_nhu_cu_o_gia_mo():
    t = _xet(_so(), T3, _nen(mo=27_000.0, thap=26_800.0, cao=29_200.0, dong=29_000.0))
    assert (t.exit_reason, t.exit_price) == ("STOP_LOSS", 27_000.0)


@pytest.mark.parametrize("ngay,dong,gia_ra", [(T2, 32_000.0, 32_000.0), (T2, 33_800.0, 33_000.0),
                                              (T3, 32_000.0, 33_000.0)])
def test_chot_loi_cung_T2_lay_so_NHO_HON_giua_TP_va_gia_dong(ngay, dong, gia_ra):
    t = _xet(_so(), ngay, _nen(mo=30_200.0, cao=34_000.0, thap=30_000.0, dong=dong), cau=_cfg(chot_loi_cung=True))
    assert (t.exit_reason, t.exit_price) == ("TAKE_PROFIT", gia_ra)


def test_chot_loi_cung_T1_khong_duoc():
    t = _xet(_so(), T1, _nen(cao=34_000.0, thap=30_000.0, dong=32_000.0), cau=_cfg(chot_loi_cung=True))
    assert t.status == pt.Status.OPEN


def test_ca_hai_cung_cham_o_T2_thi_lay_cat_lo():
    t = _xet(_so(), T2, _nen(cao=34_000.0, thap=27_000.0, dong=31_000.0), cau=_cfg(chot_loi_cung=True))
    assert (t.exit_reason, t.exit_price) == ("STOP_LOSS", 28_000.0)


def test_phien_kich_san_o_T2_thi_cho_nhu_cu():
    so = _so()
    san = _nen(mo=27_900.0, cao=27_900.0, thap=27_900.0, dong=27_900.0, tham_chieu=30_000.0)
    assert _xet(so, T2, san).status == pt.Status.OPEN
    t = _xet(so, T3, _nen(mo=27_400.0, cao=27_800.0, thap=27_000.0, dong=27_500.0, tham_chieu=27_900.0))
    assert (t.exit_reason, t.exit_price) == ("STOP_LOSS", 27_400.0)


def test_phien_chi_khop_cua_walkforward_cung_mot_luat():
    so = _so()
    cham = _nen(mo=27_000.0, thap=26_800.0, cao=27_600.0, dong=27_500.0)
    assert so.xet_lenh_dat_san("FPT", T1, cham, cau_hinh=_cfg()) == []
    assert [x["exit_price"] for x in so.xet_lenh_dat_san("FPT", T2, cham, cau_hinh=_cfg())] == [27_500.0]


def test_ma_tam_ngung_thi_van_dem_theo_phien_thi_truong():
    """Đếm phiên THỊ TRƯỜNG: mã không có nến 29, 30, 31/12, có lại ở 05/01 (T+5) thì bán như cũ."""
    t = _xet(_so(), T5, _nen(mo=26_000.0, thap=25_800.0, cao=26_500.0, dong=26_200.0))
    assert (t.exit_reason, t.exit_price) == ("STOP_LOSS", 26_000.0)


def test_ngay_nghi_giua_chung_khong_duoc_dem():
    """Mua 30/12: 31/12 là T+1 (không bán), 04/01 là T+2 (giá đóng) — 01/01 không phải phiên."""
    so = _so(ngay_vao="2026-12-30")
    cham = _nen(mo=27_000.0, thap=26_800.0, cao=27_600.0, dong=27_500.0)
    assert _xet(so, "2026-12-31", cham).status == pt.Status.OPEN
    assert _xet(so, T4, cham).exit_price == 27_500.0


def test_lenh_mua_TRUOC_moc_giu_luat_cu_ban_duoc_o_T1():
    so = _so(ngay_vao="2026-12-24")           # trước mốc; T+1 = 25/12, một phiên bình thường
    t = _xet(so, "2026-12-25", _nen(mo=27_000.0, thap=26_800.0, cao=27_600.0, dong=27_500.0))
    assert (t.exit_reason, t.exit_price) == ("STOP_LOSS", 27_000.0)


def test_lenh_mua_dung_moc_thi_da_theo_luat_moi():
    assert pt.T2_TU_NGAY == T and pt.T2_MOI_LENH < "2000" and pt.T2_TAT > "3000"


def test_luat_TAT_thi_nhu_cu():
    t = _xet(_so(), T1, _nen(mo=27_000.0, thap=26_800.0, cao=27_600.0, dong=27_500.0),
             cau=_cfg(t2_tu_ngay=pt.T2_TAT))
    assert t.exit_price == 27_000.0


# ── 3. Bán theo tín hiệu / trần giữ ──────────────────────────────────
def test_tin_hieu_o_T1_thanh_CLOSING_nhung_khop_o_gia_mo_T3():
    so = _so()
    t = _xet(so, T1, _nen(dong=29_600.0), diem=20)
    assert (t.status, t.exit_reason) == (pt.Status.CLOSING, "SIGNAL_REVERSED")
    assert so.fill_closing("FPT", T2, 29_100.0, _nen(), cau_hinh=_cfg()) == 0
    assert so.all_trades()[0].status == pt.Status.CLOSING
    assert so.fill_closing("FPT", T3, 29_200.0, _nen(), cau_hinh=_cfg()) == 1
    t = so.all_trades()[0]
    assert (t.status, t.exit_date, t.exit_price) == (pt.Status.CLOSED, T3, 29_200.0)


def test_CLOSING_truoc_moc_khop_ngay_phien_sau():
    so = _so(status=pt.Status.CLOSING, ngay_vao="2026-12-24", ngay_tin_hieu="2026-12-24")
    assert so.fill_closing("FPT", "2026-12-25", 29_000.0, _nen(), cau_hinh=_cfg()) == 1


def test_fill_closing_thieu_cau_hinh_dung_luat_dang_chay():
    so = _so(status=pt.Status.CLOSING, ngay_tin_hieu=T1)
    assert so.fill_closing("FPT", T2, 29_000.0, _nen()) == 0
    assert so.fill_closing("FPT", T3, 29_000.0, _nen()) == 1


def _lich_su():
    return pd.DataFrame({"time": [T1, T2], "open": [29.0, 29.0], "high": [29.5, 29.5], "low": [28.5, 28.5],
                         "close": [29.0, 29.0], "volume": [3e6, 3e6]})


@pytest.mark.parametrize("moc,con_cho", [(T, True), (pt.T2_TAT, False)])
def test_buoc_phien_truyen_cau_hinh_xuong_fill_closing(moc, con_cho):
    so = _so(status=pt.Status.CLOSING, ngay_tin_hieu=T1)
    nen = {"open": 29.0, "high": 29.5, "low": 28.5, "close": 29.0, "volume": 3e6}
    kq = {"final_score": 70, "recommendation": "GIỮ", "data_quality": "OK", "score_breakdown": {},
          "key_reasons": [], "analyses": {}}
    pr.buoc_phien(so, "FPT", _lich_su(), nen, T2, "HOSE", _cfg(t2_tu_ngay=moc), lambda: kq)
    assert (so.all_trades()[0].status == pt.Status.CLOSING) == con_cho


# ── 4. Hằng và chỗ đọc ───────────────────────────────────────────────
def test_tu_module_mang_moc_28_12_va_chi_tu_module_doc_hang():
    assert pt.CauHinhVao.tu_module().t2_tu_ngay == "2026-12-28"
    cay = ast.parse((GOC / "paper_trading.py").read_text(encoding="utf-8"))
    cha = {id(c): n for n in ast.walk(cay) for c in ast.iter_child_nodes(n)}
    doc = []
    for n in ast.walk(cay):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id == "T2_TU_NGAY":
            p = n
            while not isinstance(p, ast.FunctionDef):
                p = cha[id(p)]
            doc.append(p.name)
    assert doc == ["tu_module"]


def test_thi_truong_gia_tat_luat_T2():
    import thi_truong_gia_tang2 as G
    assert G.cau_hinh_mac_dinh().t2_tu_ngay == pt.T2_TAT


# ── 5. Walk-forward và ĐO 1 ──────────────────────────────────────────
def _df_wf(n=70):
    ngay = pd.bdate_range("2022-01-03", periods=n)
    return pd.DataFrame({"time": [d.strftime("%Y-%m-%d") for d in ngay], "open": 30.0, "high": 30.5, "low": 29.5,
                         "close": 30.0, "volume": 3e6})


@pytest.mark.parametrize("co_t2,moc", [(True, pt.T2_MOI_LENH), (False, pt.T2_TAT)])
@pytest.mark.parametrize("theo_ngay", [False, True])
def test_walkforward_dua_moc_va_lich_xuong_tung_phien(co_t2, moc, theo_ngay, tmp_path, monkeypatch):
    thay = []
    monkeypatch.setattr(pr, "run_session",
                        lambda so, *a, **k: thay.append((k["cau_hinh"].t2_tu_ngay, so.lich_phien,
                                                         k["cau_hinh"].cho_phep_mo_lenh_moi)))
    a, b = _df_wf(70), _df_wf(64)
    wf._mo_phong({"AAA": a, "BBB": b}, 50.0, str(tmp_path / "w.db"), che_do_hoc="tat", theo_ngay=theo_ngay,
                 co_t2=co_t2)
    assert thay and {t[0] for t in thay} == {moc}
    assert {t[1] for t in thay} == {tuple(a["time"])}          # hợp ngày nến của MỌI mã
    assert {t[2] for t in thay} == {True}                      # cấu hình chụp SAU khi bật cờ mở lệnh


@pytest.mark.parametrize("co_t2", [True, False])
def test_walkforward_chay_chuyen_co_t2_cho_CA_luot_chon_nguong_lan_OOS(co_t2, monkeypatch):
    import backtest.data as bd
    nhan = []
    monkeypatch.setattr(bd, "load_all", lambda ma: {"AAA": _df_wf(70)})
    monkeypatch.setattr(wf, "nap_moc_sach", lambda: {"AAA": None})
    monkeypatch.setattr(wf, "chia_vung", lambda df, moc: (df, df))
    monkeypatch.setattr(wf, "chon_nguong", lambda ket: 50.0)
    monkeypatch.setattr(wf, "_mo_phong", lambda du_lieu, ng, db, *a, **k: nhan.append((db, k["co_t2"])) or {})
    wf.chay(symbols=["AAA"], dai_nguong=[45.0], co_t2=co_t2)
    assert nhan == [("wf_is_45.db", co_t2), ("wf_oos.db", co_t2)]


def test_walkforward_mac_dinh_phu_moi_lenh_mua():
    import inspect
    assert inspect.signature(wf._mo_phong).parameters["co_t2"].default is True
    assert inspect.signature(wf.chay).parameters["co_t2"].default is True


@pytest.mark.parametrize("co,cho", [([], True), (["--khong-t2"], False)])
def test_walkforward_main_truyen_co_t2(co, cho, monkeypatch):
    nhan = {}
    monkeypatch.setattr(wf, "chay", lambda **k: nhan.update(k) or {
        "is": [], "nguong_chon": None, "oos": None, "so_ma_is": 0, "so_ma_oos": 0})
    monkeypatch.setattr(sys, "argv", ["walkforward.py", *co])
    wf.main()
    assert nhan["co_t2"] is cho


@pytest.mark.parametrize("khong_t2", [False, True])
def test_do1_chuyen_co_khong_t2_cho_walkforward(khong_t2, monkeypatch):
    import do1_chi_phi_thuc_thi as do1
    nhan = []
    monkeypatch.setattr(wf, "main", lambda: nhan.append(list(sys.argv)) or 0)
    monkeypatch.setattr(sys, "argv", ["do1"])
    do1.chay_mot_luot(2, khong_t2=khong_t2)
    assert ("--khong-t2" in nhan[0]) is khong_t2 and "--theo-ngay" in nhan[0]


def test_do1_xep_lich_chuyen_co_xuong_tien_trinh_con(tmp_path, monkeypatch):
    import do1_chi_phi_thuc_thi as do1
    lenh = []

    class _Ket:
        returncode = 0

    monkeypatch.setattr(do1.subprocess, "run", lambda l, **k: lenh.append(l) or _Ket())
    do1.xep_lich(tmp_path, khong_t2=True)
    assert len(lenh) == 4 and all("--khong-t2" in l for l in lenh)
    lenh.clear()
    do1.xep_lich(tmp_path)
    assert len(lenh) == 4 and not any("--khong-t2" in l for l in lenh)


# ── 6. Sổ của người dùng ─────────────────────────────────────────────
def _luc(ngay, gio="08:00:00"):
    return datetime.fromisoformat(f"{ngay}T{gio}+07:00")


def _dong(*hang):
    return [{"seq": i, "ghi_luc": f"{n}T{g}+07:00", "symbol": "ACB", "hanh_dong": hd}
            for i, (hd, n, g) in enumerate(hang, 1)]


def _nen_nd(ngay, mo=20_000.0):
    return {"ngay": ngay, "open": mo, "high": mo + 200, "low": mo - 200, "close": mo, "volume": 1_000_000}


NEN = [_nen_nd("2026-12-25"), _nen_nd(T), _nen_nd(T1, 20_200.0), _nen_nd(T2, 20_400.0), _nen_nd(T3, 21_000.0)]
MUA_BAN_T1 = _dong(("MUA", T, "08:00:00"), ("BAN", T, "16:00:00"))       # bán bấm tối T: khớp thường là T+1


def _mot(dong, nen):
    ket = lc.dien_bien(dong, {"ACB": nen})
    assert len(ket.lenh) == 1, ket
    return ket.lenh[0]


def test_nguoi_dung_ban_o_T1_thi_lenh_cho_toi_T3():
    cho = _mot(MUA_BAN_T1, NEN[:4])                  # có nến tới T+2: vẫn chưa bán
    assert (cho.trang_thai, cho.phien_ban, cho.cho_co_phieu) == (lc.CHO_BAN, T3, True)
    xong = _mot(MUA_BAN_T1, NEN)
    assert (xong.trang_thai, xong.ngay_ra) == (lc.DA_BAN, T3)
    assert xong.gia_ra == 20_950.0                  # giá mở T+3 trừ trượt giá


def test_nguoi_dung_ban_binh_thuong_o_T3_khong_bi_coi_la_cho():
    d = _dong(("MUA", T, "08:00:00"), ("BAN", T2, "16:00:00"))       # phiên khớp thường đã là T+3
    x = _mot(d, NEN[:4])
    assert (x.phien_ban, x.cho_co_phieu) == (T3, False)


def test_lenh_mua_truoc_moc_cua_nguoi_dung_ban_duoc_T1():
    d = _dong(("MUA", "2026-12-24", "08:00:00"), ("BAN", "2026-12-24", "16:00:00"))
    x = _mot(d, [_nen_nd("2026-12-23"), _nen_nd("2026-12-24"), _nen_nd("2026-12-25")])
    assert (x.trang_thai, x.ngay_ra, x.cho_co_phieu) == (lc.DA_BAN, "2026-12-25", False)


def test_lenh_mua_khop_muon_thi_co_phieu_ve_muon():
    """Mã tạm ngừng phiên 28/12, khớp 30/12: T+3 của nó là 05/01, không phải 31/12."""
    nen = [_nen_nd("2026-12-25"), _nen_nd(T2), _nen_nd(T3), _nen_nd(T4), _nen_nd(T5, 21_000.0)]
    cho = _mot(MUA_BAN_T1, nen[:4])
    assert (cho.ngay_vao, cho.phien_ban, cho.han_huy_ban) == (T2, T5, T3)
    assert _mot(MUA_BAN_T1, nen).ngay_ra == T5


def test_cau_da_ghi_noi_phien_khop_that():
    kho = []
    nen = lambda ma, tu: NEN[:2]
    moi = lc.ghi(lambda: list(MUA_BAN_T1[:1]), kho.append, "BAN", "ACB", lambda: _luc(T, "16:00:00"), nen)
    assert lc.cau_da_ghi(moi) == ("Đã ghi lệnh bán ảo ACB; cổ phiếu chưa về nên khớp khi mở cửa phiên "
                                  "31/12/2026 (T+3).")
    assert set(kho[0]) == {"seq", "ghi_luc", "symbol", "hanh_dong"}      # dòng ghi vào sổ không thêm cột
    moi = lc.ghi(lambda: list(MUA_BAN_T1[:1]), kho.append, "BAN", "ACB", lambda: _luc(T2, "16:00:00"), nen)
    assert lc.cau_da_ghi(moi) == "Đã ghi lệnh bán ảo ACB; khớp khi mở cửa phiên 31/12/2026."


def test_huy_lenh_ban_nhan_toi_09h_cua_phien_khop_THAT():
    huy_ok = _dong(("MUA", T, "08:00:00"), ("BAN", T, "16:00:00"), ("HUY", T3, "08:59:59"))
    x = _mot(huy_ok, NEN)
    assert x.ban_luc is None and x.trang_thai == lc.DANG_GIU
    huy_tre = _dong(("MUA", T, "08:00:00"), ("BAN", T, "16:00:00"), ("HUY", T3, "09:00:00"))
    ket = lc.dien_bien(huy_tre, {"ACB": NEN})
    assert ket.lenh[0].ngay_ra == T3 and any("HUY" in c for c in ket.bo_qua)
    for gio, duoc in (("08:59:59", True), ("09:00:00", False)):
        try:
            lc.kiem_hanh_dong(MUA_BAN_T1, "HUY", "ACB", _luc(T3, gio), NEN[:4])
            assert duoc, gio
        except lc.TuChoi:
            assert not duoc, gio


def test_bang_cho_khop_noi_cho_co_phieu_ve():
    ket = lc.dien_bien(MUA_BAN_T1, {"ACB": NEN[:3]})
    (h,) = lc.cac_bang(ket, _luc(T2, "08:00:00"))["cho_khop"]
    assert (h["Phiên khớp"], h["Tình trạng"]) == ("31/12/2026", "chờ cổ phiếu về (bán từ phiên T+3); còn huỷ được")
    (h,) = lc.cac_bang(lc.dien_bien(MUA_BAN_T1, {"ACB": NEN[:4]}), _luc(T3, "09:00:00"))["cho_khop"]
    assert h["Tình trạng"].startswith("chờ giá đóng cửa")


def test_tin_telegram_noi_cho_co_phieu_ve():
    khoi, _ = lc.khoi_ban_tin(MUA_BAN_T1, T1, lambda ma, tu: NEN[:3])
    assert "• ACB: lệnh bán, phiên 31/12 (chờ cổ phiếu về)" in khoi
    d = _dong(("MUA", T, "08:00:00"), ("BAN", T2, "16:00:00"))
    khoi, _ = lc.khoi_ban_tin(d, T2, lambda ma, tu: NEN[:4])
    assert "• ACB: lệnh bán, phiên 31/12\n" in khoi + "\n" and "cổ phiếu về" not in khoi


def test_cau_T2_cau_lenh_ao_noi_dung_moc_va_luat():
    assert lc._ngay_vn(pt.T2_TU_NGAY) in lc.CAU_T2
    assert "T+3" in lc.CAU_T2 and "cắt lỗ của agent bán được từ phiên T+2" in lc.CAU_T2
    assert "chờ cổ phiếu về" in lc.CAU_LENH_AO


# ── 7. Bản tin agent ─────────────────────────────────────────────────
def _md(ngay_vao, ngay=T1):
    tr = {"id": 1, "symbol": "WWW", "signal_date": "2026-12-24", "entry_date": ngay_vao, "exit_date": ngay,
          "status": pt.Status.CLOSING, "exit_reason": "SIGNAL_REVERSED", "entry_price": 30_000.0,
          "size_pct": 10.0, "exit_price": None}
    vni = pd.DataFrame({"time": [ngay], "close": [1000.0]})
    return bt.ban_tin_markdown(bt.lap_ban_tin([], [tr], [], vni, ngay, 62.0))


CAU_CHO = "- Lệnh có tín hiệu THOÁT ngày này, chờ khớp thoát phiên sau: WWW"


def test_ban_tin_noi_phien_som_nhat_khi_co_phieu_chua_ve():
    assert CAU_CHO + " (sớm nhất phiên 31/12, chờ cổ phiếu về)\n" in _md(T) + "\n"


@pytest.mark.parametrize("ngay_vao", ["2026-12-22", "2026-12-24"])
def test_ban_tin_khong_doi_mot_byte_khi_khong_ma_nao_bi_cham(ngay_vao):
    assert CAU_CHO + "\n" in _md(ngay_vao) + "\n" and "cổ phiếu" not in _md(ngay_vao)
    assert CAU_CHO + "\n" in _md(T, ngay=T2) + "\n"            # tín hiệu ở T+2: phiên sau đã là T+3


def test_ban_tin_lenh_mua_truoc_moc_khong_bi_coi_la_cho_du_tin_hieu_ngay_hom_mua():
    md = _md("2026-12-24", ngay="2026-12-24") + "\n"
    assert CAU_CHO + "\n" in md and "cổ phiếu" not in md


# ── 8. Nhãn nhật ký và cảnh báo quét ─────────────────────────────────
def _dong_dong(ngay_vao, ngay_ra, ly_do="STOP_LOSS"):
    vao = pt.Trade(id=1, symbol="FPT", signal_date="2026-12-24", entry_date=ngay_vao, entry_price=30_000.0,
                   exit_date=None, exit_price=None, exit_reason=None, stop_loss=28_000.0, take_profit=33_000.0,
                   size_pct=10.0, entry_score=70, status=pt.Status.OPEN)
    nua = nkv.dong_vao_lenh(vao, {}, [], None)
    ra = dataclasses.replace(vao, status=pt.Status.CLOSED, exit_date=ngay_ra, exit_price=27_500.0,
                             exit_reason=ly_do)
    return nkv.dong_dong_lenh(nua, ra, None)["hau_kiem_may"]


def test_nhan_cat_lo_o_T2_noi_ban_luc_co_phieu_vua_ve():
    assert "bán ở phiên T+2 khi cổ phiếu vừa về" in _dong_dong(T, T2)
    assert "gap/trượt giá" not in _dong_dong(T, T2)
    for vao, ra, ly_do in ((T, T3, "STOP_LOSS"), ("2026-12-23", "2026-12-25", "STOP_LOSS"), (T, T2, "MAX_HOLD")):
        nhan = _dong_dong(vao, ra, ly_do)
        assert "gap/trượt giá" in nhan and "vừa về" not in nhan, (vao, ra, ly_do)
    assert _dong_dong(T, T2).startswith("THUA") and nkv.DAU_NHAN_GAP in _dong_dong(T, T2)


def test_run_daily_in_canh_bao_khi_lich_khong_phu():
    """Bắt `LichKhongPhu` TRƯỚC `except Exception` và in `::warning::` cho đúng mã."""
    cay = ast.parse((GOC / "run_daily.py").read_text(encoding="utf-8"))
    khoi = [n for n in ast.walk(cay) if isinstance(n, ast.Try)
            and any(isinstance(h.type, ast.Name) and h.type.id == "LichKhongPhu" for h in n.handlers)]
    assert len(khoi) == 1
    ten = [h.type.id if isinstance(h.type, ast.Name) else ast.unparse(h.type) for h in khoi[0].handlers]
    assert ten.index("LichKhongPhu") < ten.index("Exception")
    h = khoi[0].handlers[ten.index("LichKhongPhu")]
    cau = ast.unparse(h)
    assert "::warning::{sym}: {e}" in cau and "break" in cau


# ── 9. Dụng cụ đếm của ĐO 41 ─────────────────────────────────────────
def _lenh_so(i, vao, ra, ly_do, gia_ra=27_000.0, status="CLOSED", sl=28_000.0):
    return {"id": i, "symbol": "FPT", "entry_date": vao, "exit_date": ra, "exit_reason": ly_do,
            "exit_price": gia_ra, "stop_loss": sl, "status": status}


def test_do41_dem_theo_bac_va_bat_lenh_trai_luat():
    import do41_dem_ban_t2 as d
    lich = [T, T1, T2, T3]
    gia = {"FPT": {T2: (27_200.0, 27_500.0)}, "ACB": {T2: (29_000.0, 27_800.0)}}
    sach = [_lenh_so(1, T, T2, "STOP_LOSS", 27_500.0), _lenh_so(2, T, T3, "MAX_HOLD"),
            _lenh_so(3, T, T3, "HET_DU_LIEU"), _lenh_so(4, T, T1, None, status="CLOSING"),
            _lenh_so(5, T, None, None, status="OPEN"),
            dict(_lenh_so(6, T, T2, "STOP_LOSS", 27_800.0), symbol="ACB")]      # mở trên cắt lỗ, bán trong phiên
    kq = d.dem(sach, lich, gia)
    assert kq["vi_pham"] == [] and (kq["dong"], kq["cho_ban"], kq["het_du_lieu"]) == (4, 1, 1)
    assert dict(kq["ban"]) == {("T+2", "STOP_LOSS"): 2, ("T+3+", "MAX_HOLD"): 1}
    assert kq["t2_mo"] == 1                                    # chỉ FPT: mở 27.200 đã dưới cắt lỗ 28.000
    ban = [_lenh_so(1, T, T1, "STOP_LOSS"), _lenh_so(2, T, T2, "SIGNAL_REVERSED"),
           _lenh_so(3, T, T2, "STOP_LOSS", 27_600.0)]
    kq = d.dem(ban, lich, gia)
    assert [c.split()[0] for c in kq["vi_pham"]] == ["#1", "#2", "#3"] and kq["t2_mo"] == 2


# ── 10. Trần vốn tính lệnh chờ bán chưa về (lỗi 220) ─────────────────
def _cho_ban(ngay_tin_hieu=T1, ngay_vao=T, co=100.0, lich=None):
    so = _so(status=pt.Status.CLOSING, ngay_vao=ngay_vao, ngay_tin_hieu=ngay_tin_hieu, lich=lich)
    so.db.execute("UPDATE trades SET size_pct=?", (co,))
    return so


@pytest.mark.parametrize("ngay,von", [(T, 100.0), (T1, 100.0), (T2, 0.0), (T3, 0.0)])
def test_tran_von_giu_lenh_cho_ban_toi_khi_PHIEN_KE_TIEP_ban_duoc(ngay, von):
    """Xét ở T+1 thì lệnh mua mới khớp ở T+2 mà lệnh cũ tới T+3 mới bán: còn tính. Xét ở T+2 thì
    cả hai khớp ở giá mở T+3: thôi tính, như lệnh chờ bán thường."""
    assert _cho_ban().von_dang_cam_ket(ngay, _cfg()) == von


def test_tran_von_khong_doi_voi_lenh_mua_truoc_moc_luat_tat_va_khi_khong_hoi_ngay():
    assert _cho_ban(ngay_vao="2026-12-24").von_dang_cam_ket(T, _cfg()) == 0.0
    assert _cho_ban().von_dang_cam_ket(T1, _cfg(t2_tu_ngay=pt.T2_TAT)) == 0.0
    assert _cho_ban().von_dang_cam_ket() == 0.0
    assert _cho_ban().von_dang_cam_ket(T1) == 100.0              # thiếu cấu hình: luật đang chạy
    so = _so()                                                    # lệnh đang mở tính một lần, không hai
    assert so.von_dang_cam_ket(T1, _cfg()) == 10.0


def test_tran_von_dem_bang_lich_cua_so():
    """Cùng lịch với lúc khớp bán: lịch của lượt walk-forward thiếu phiên T1 thì T2 mới là T+1."""
    so = _cho_ban(ngay_tin_hieu=T, lich=(T, T2, T3))
    assert so.von_dang_cam_ket(T2, _cfg()) == 100.0
    assert so.von_dang_cam_ket(T3, _cfg()) == 0.0


@pytest.mark.parametrize("ngay,cau,duoc", [(T1, {}, False), (T2, {}, True), (T1, {"t2_tu_ngay": pt.T2_TAT}, True)])
def test_lenh_mua_moi_bi_tu_choi_khi_von_con_nam_trong_co_phieu_chua_ve(ngay, cau, duoc):
    so = _cho_ban()
    kq = {"final_score": 70, "recommendation": "MUA", "data_quality": "OK", "score_breakdown": {},
          "key_reasons": [], "analyses": {"risk": {"recommendations": {
              "entry_price": 100.0, "stop_loss_price": 95.0, "take_profit_price": 130.0}}}}
    ma = so.consider_entry("ACB", ngay, kq, cau_hinh=_cfg(**cau))
    assert (ma is not None) == duoc
    if not duoc:
        ly_do = so.decisions()[-1]["skip_reason"]
        assert pt.LY_DO_TRAN_VON in ly_do and "100.0%" in ly_do


# ── 11. Dụng cụ của ĐO 42: vốn đỉnh và B6 ───────────────────────────
def test_do42_von_dinh_dem_tu_dong_so_theo_ngay():
    import do42_tran_va_b6 as d

    def lenh(vao, ra, co, tt="CLOSED"):
        return {"entry_date": vao, "exit_date": ra, "size_pct": co, "status": tt}

    assert d.dinh_von([lenh(T, T2, 60.0), lenh(T2, T3, 60.0)]) == (60.0, T)          # bán và mua cùng phiên
    assert d.dinh_von([lenh(T, T3, 60.0), lenh(T2, T3, 50.0)]) == (110.0, T2)
    assert d.dinh_von([lenh(T, T1, 60.0, "CLOSING"), lenh(T3, T4, 50.0)]) == (110.0, T3)   # ngày tín hiệu
    assert d.dinh_von([lenh(T, None, 60.0, "OPEN"), lenh(T1, T2, 50.0)]) == (110.0, T1)
    assert d.dinh_von([lenh(None, None, 90.0, "PENDING"), lenh(None, T1, 90.0, "HUY")]) == (0.0, "")


def test_do42_b6_tach_theo_cach_A_ban():
    import do42_tran_va_b6 as d
    lich = [T, T1, T2, T3, T4]

    def lenh(ra, ly_do, r, tt="CLOSED"):
        return {"entry_date": T, "exit_date": ra, "exit_reason": ly_do, "status": tt, "r": r}

    a = {1: lenh(T1, "STOP_LOSS", -5.0), 2: lenh(T1, "STOP_LOSS", -5.0), 3: lenh(T2, "STOP_LOSS", -6.0),
         4: lenh(T2, "SIGNAL_REVERSED", -2.0), 5: lenh(T3, "STOP_LOSS", -3.0), 6: lenh(T2, "MAX_HOLD", 1.0),
         7: lenh(T1, "STOP_LOSS", -5.0, "CLOSING"), 8: lenh(T1, "STOP_LOSS", -5.0)}
    b = {1: lenh(T2, "STOP_LOSS", -7.0), 2: lenh(T4, "STOP_LOSS", 9.0), 3: lenh(T2, "STOP_LOSS", -4.0),
         4: lenh(T3, "SIGNAL_REVERSED", 1.0), 5: lenh(T3, "STOP_LOSS", -3.0), 6: lenh(T3, "MAX_HOLD", 2.0),
         7: lenh(T2, "STOP_LOSS", -1.0), 9: lenh(T2, "STOP_LOSS", -1.0)}
    ra = d.tach_b6(a, b, lich, lambda t: t["r"])
    assert [ra[n] for n in d.NHOM] == [(1, -2.0), (1, 14.0), (0, 0.0), (1, 2.0), (2, 4.0), (1, 0.0)]

