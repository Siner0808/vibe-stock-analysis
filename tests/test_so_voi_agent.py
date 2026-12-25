"""Gác BẢNG "BẠN SO VỚI AGENT" — `so_voi_agent.py` và khối "So với agent" của app (BƯỚC 344).

Chỗ hỏng nguy hiểm ở đây là chỗ in ra "bạn hơn" khi chưa được phép, nên được gác trước:

  · KẾT LUẬN SỚM: dưới `N_TOI_THIEU`, KTC của phần chênh còn chứa 0, rổ thiếu mã, sự kiện không đọc được;
  · CỔ TỨC: cộng hai lần sau khi giá đã chỉnh thang, cộng nhầm ngày, hay coi đọc hỏng là "không có";
  · LỆNH CÓ SỰ KIỆN QUYỀN lọt vào mẫu agent.

Mọi lệnh ở đây là lệnh BỊA; không test nào đọc sổ thật hay gọi mạng. Đáp số viết bằng SỐ, phép tính ở chú thích.
Phí một vòng là 0,46% (`paper_metrics.ROUND_TRIP_COST_PCT`).
"""
from __future__ import annotations

import ast
import copy
import json
import pathlib
import sys
from datetime import date, datetime, timedelta

import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))

import chinh_thang_gia as ct  # noqa: E402
import duyet_repo  # noqa: E402
import lich_su_kien as lsk  # noqa: E402
import lua_chon_nguoi_dung as lc  # noqa: E402
import paper_metrics as pm  # noqa: E402
import paper_trading as pt  # noqa: E402
import so_voi_agent as sv  # noqa: E402
import su_kien_quyen as skq  # noqa: E402

NGAY_DAU = "2026-10-05"                       # thứ Hai
VAO, RA = "2026-10-06", "2026-10-20"


def lenh(i, ma="AAA", tin_hieu=NGAY_DAU, vao=VAO, ra=RA, gia_vao=20_000.0, gia_ra=21_000.0, tt="CLOSED"):
    dong = tt == "CLOSED"
    return pt.Trade(id=i, symbol=ma, signal_date=tin_hieu, entry_date=None if tt == "PENDING" else vao,
                    entry_price=None if tt == "PENDING" else gia_vao, exit_date=ra if dong else None,
                    exit_price=gia_ra if dong else None, exit_reason="X" if dong else None, stop_loss=18_000.0,
                    take_profit=25_000.0, size_pct=5.0, entry_score=70, status=tt)


def cua_ban(ma="AAA", vao=VAO, ra=RA, gia_vao=20_000.0, gia_ra=21_000.0, tt=lc.DA_BAN):
    return lc.Lenh(ma=ma, trang_thai=tt, mua_luc=datetime.fromisoformat(f"{NGAY_DAU}T08:00:00+07:00"),
                   phien_mua=NGAY_DAU, ngay_vao=vao, gia_vao=gia_vao, co_khop_pct=6.7,
                   ngay_ra=ra if tt == lc.DA_BAN else None, gia_ra=gia_ra if tt == lc.DA_BAN else None)


def nen_ro(gia: dict) -> list:
    """{ngày: giá đóng} -> nến đúng hình `nen_da_dong`."""
    return [{"ngay": d, "open": c, "high": c, "low": c, "close": c, "volume": 1.0} for d, c in sorted(gia.items())]


#: Rổ hai mã: AAA +10%, BBB đi ngang giữa `VAO` và `RA` -> rổ đều trọng số +5%.
RO = {"AAA": nen_ro({VAO: 100.0, RA: 110.0}), "BBB": nen_ro({VAO: 50.0, RA: 50.0})}


def sk(ngay, loai="DIVIDEND", so_tien=1000.0, ty_le=None):
    return lsk.SuKien(ngay=ngay, loai=loai, so_tien=so_tien if loai == "DIVIDEND" else None, ty_le=ty_le)


def so(ban=(), agent=(), nhat_ky=(), nen=RO, su_kien=None, id_quyen=(), ngay_dau=NGAY_DAU, tong_ma=2,
       hong_su_kien=False):
    return sv.so_sanh(lenh_nguoi_dung=list(ban), lenh_agent=list(agent), nhat_ky=list(nhat_ky), nen=nen,
                      su_kien=None if hong_su_kien else (su_kien or {}), id_quyen=set(id_quyen), ngay_dau=ngay_dau,
                      tong_ma=tong_ma)


def muoi_lenh(**kw):
    return [lenh(i, **kw) for i in range(1, 11)]


def chinh(ngay_quet, f=1.1):
    return json.dumps({"dieu_chinh_thang": [{"ngay_quet": ngay_quet, "f": f, "ngay_nen_vao": VAO, "nguon": "x"}]})


# ── 1. Kỳ so ─────────────────────────────────────────────────────────
def dong(*hang):
    return [{"seq": i, "ghi_luc": g, "symbol": ma, "hanh_dong": hd} for i, (hd, ma, g) in enumerate(hang, 1)]


def test_ngay_mua_dau_la_lenh_mua_CHUA_HUY():
    d = dong(("MUA", "ACB", "2026-10-05T07:00:00+07:00"), ("HUY", "ACB", "2026-10-05T08:00:00+07:00"),
             ("MUA", "FPT", "2026-10-07T10:00:00+07:00"), ("MUA", "ACB", "2026-10-08T08:00:00+07:00"))
    assert lc.ngay_mua_dau(d) == "2026-10-07"
    assert lc.ngay_mua_dau(d[:2]) is None
    assert lc.ngay_mua_dau([]) is None


def test_ngay_mua_dau_theo_gio_VIET_NAM_va_bo_dong_hong():
    d = dong(("MUA", "ACB", "khong phai gio"), ("MUA", "ZZZ", "2026-10-01T08:00:00+07:00"),
             ("MUA", "ACB", "2026-10-05T23:30:00+00:00"))        # 06:30 ngày 06/10 ở VN
    assert lc.ngay_mua_dau(d) == "2026-10-06"


def test_lenh_agent_tu_DUNG_ngay_mua_dau():
    cac = [lenh(1, tin_hieu="2026-10-02"), lenh(2, tin_hieu=NGAY_DAU), lenh(3, tin_hieu=f"{NGAY_DAU} 07:00:00"),
           lenh(4, tin_hieu="2026-10-06"), lenh(5, tin_hieu=None)]
    assert [t.id for t in sv.lenh_agent_trong_ky(cac, NGAY_DAU)] == [2, 3, 4]
    k = so(agent=[lenh(1, tin_hieu="2026-10-02"), lenh(2)])
    assert k.agent.n == 1


def test_cua_so_gia_lui_du_de_co_nen_tham_chieu():
    assert sv.ngay_bat_dau_tai(NGAY_DAU) == "2026-08-06"          # lùi 60 ngày lịch
    assert lc.NGAY_LUI_TAI_GIA == 60


# ── 2. Thước đo ──────────────────────────────────────────────────────
def test_chenh_so_voi_ro_hai_ben_cung_MOT_ro():
    # mỗi lệnh: (21000 - 20000)/20000 = 5% - 0,46 = 4,54; rổ (10% + 0%)/2 = 5 -> chênh -0,46
    k = so(ban=[cua_ban(gia_ra=22_000.0)] * 10, agent=muoi_lenh())
    assert (k.ban.n, k.agent.n) == (10, 10)
    assert k.agent.alpha == pytest.approx(-0.46) and k.ban.alpha == pytest.approx(4.54)
    assert k.chenh == pytest.approx(5.0)                          # bạn TRỪ agent
    assert k.agent.ci == pytest.approx((-0.46, -0.46)) and k.ci_chenh == pytest.approx((5.0, 5.0))


def test_duoi_10_lenh_khong_co_trung_binh_nhung_van_dem():
    k = so(ban=[cua_ban()] * 9, agent=muoi_lenh())
    assert (k.ban.n, k.ban.alpha, k.ban.ci) == (9, None, None)
    assert k.agent.alpha is not None and k.chenh is None and k.ci_chenh is None
    assert sv.bang(k)[0]["Lệnh đóng đã tính"] == "9"
    assert sv.bang(k)[0]["Chênh so với rổ, mỗi lệnh (điểm %)"] == "—"


def test_chenh_tung_lenh_dung_la_so_vs_benchmark_lay_trung_binh():
    cac = [lenh(i, gia_ra=20_000.0 + 137 * i) for i in range(1, 15)] + [lenh(15, ra="2026-10-21")]
    ro = {(VAO, RA): 3.0}
    b = pm.vs_benchmark(cac, ro)
    d = sv._chenh_ro(cac, ro)
    assert len(d) == b["n"] == 14 and b["bo_qua"] == 1
    assert sum(d) / len(d) == pytest.approx(b["alpha"])


def test_lai_cua_ban_qua_Trade_la_DUNG_lai_so_hien():
    nen = [{"ngay": n, "open": 20_000, "high": 20_200, "low": 19_800, "close": 20_000, "volume": 1_000_000}
           for n in ("2026-10-02", "2026-10-05", "2026-10-06", "2026-10-07")]
    d = dong(("MUA", "ACB", "2026-10-05T08:00:00+07:00"), ("BAN", "ACB", "2026-10-06T08:00:00+07:00"))
    (x,) = lc.dien_bien(d, {"ACB": nen}).lenh
    (t,) = sv._lenh_ban([x])
    assert x.trang_thai == lc.DA_BAN and t.net_return_pct() == x.lai_rong_pct


# ── 3. Cổ tức tiền ───────────────────────────────────────────────────
def _alpha_agent(su_kien, nhat_ky=(), **kw):
    return so(agent=muoi_lenh(**kw), su_kien={"AAA": su_kien}, nhat_ky=nhat_ky)


def test_cong_co_tuc_vao_lai_agent():
    # (21000 + 1000 - 20000)/20000 = 10% - 0,46 = 9,54; trừ rổ 5 -> 4,54
    k = _alpha_agent([sk("2026-10-12")])
    assert k.agent.alpha == pytest.approx(4.54) and k.agent.n == 10
    # hai đợt cộng lại: (21000 + 1500 - 20000)/20000 = 12,5 - 0,46 - 5 = 7,04
    assert _alpha_agent([sk("2026-10-12"), sk("2026-10-13", so_tien=500.0)]).agent.alpha == pytest.approx(7.04)


@pytest.mark.parametrize("ngay,cong", [(VAO, False), ("2026-10-07", True), (RA, True), ("2026-10-21", False),
                                       ("2026-10-05", False)])
def test_ngay_GDKHQ_trung_ngay_vao_KHONG_cong_trung_ngay_ra_CO_cong(ngay, cong):
    assert _alpha_agent([sk(ngay)]).agent.alpha == pytest.approx(4.54 if cong else -0.46)


def test_co_tuc_cua_MA_KHAC_khong_cong():
    k = so(agent=muoi_lenh(), su_kien={"BBB": [sk("2026-10-12")]})
    assert k.agent.alpha == pytest.approx(-0.46)


def test_co_tuc_nho_TRUOC_lan_chinh_thang_da_nam_trong_gia_vao_SAU_thi_cong():
    nk = [{"trade_id": i, "boi_canh": chinh("2026-10-12")} for i in range(1, 11)]
    assert _alpha_agent([sk("2026-10-08")], nk).agent.alpha == pytest.approx(-0.46)     # trước: không cộng
    assert _alpha_agent([sk("2026-10-12")], nk).agent.alpha == pytest.approx(-0.46)     # đúng ngày quét: đã vào
    assert _alpha_agent([sk("2026-10-13")], nk).agent.alpha == pytest.approx(4.54)      # sau: cộng
    assert _alpha_agent([sk("2026-10-08"), sk("2026-10-13", so_tien=500.0)], nk).agent.alpha == pytest.approx(2.04)


def test_moc_la_lan_chinh_thang_CUOI():
    hai = json.dumps({"dieu_chinh_thang": [{"ngay_quet": "2026-10-14"}, {"ngay_quet": "2026-10-09"}]})
    nk = [{"trade_id": i, "boi_canh": hai} for i in range(1, 11)]
    assert _alpha_agent([sk("2026-10-13")], nk).agent.alpha == pytest.approx(-0.46)


def test_doc_DUNG_nhat_ky_ma_chinh_thang_gia_ghi():
    """Không gõ lại hình nhật ký: để chính bộ chỉnh thang ghi, rồi cho bảng so đọc."""
    so_lenh = pt.PaperTradingJournal(":memory:")
    so_lenh.db.execute("INSERT INTO trades (symbol, signal_date, entry_date, entry_price, size_pct, stop_loss,"
                       " take_profit, status) VALUES ('AAA', ?, ?, 22000, 5, 20000, 30000, 'OPEN')", (NGAY_DAU, VAO))
    so_lenh.db.execute("INSERT INTO nhat_ky (trade_id, symbol, signal_date, entry_price, boi_canh)"
                       " VALUES (1, 'AAA', ?, 22000, '{}')", (NGAY_DAU,))
    df = pd.DataFrame({"time": [VAO, "2026-10-12"], "open": [20.0, 20.0], "high": [20.1, 20.1],
                       "low": [19.9, 19.9], "close": [20.0, 20.0], "volume": [1e6, 1e6]})
    (sk_,) = ct.chinh_thang_mot_ma(so_lenh, "AAA", df, "2026-10-12", ghi=lambda s: None)
    assert sk_["trang_thai"] == ct.CHINH
    so_lenh.db.execute("UPDATE trades SET status='CLOSED', exit_date=?, exit_price=21000", (RA,))
    t = so_lenh.all_trades()[0]
    nk = [dict(r) for r in so_lenh.db.execute("SELECT trade_id, boi_canh FROM nhat_ky")]
    cac = [pt.Trade(**{**t.__dict__, "id": i}) for i in range(1, 11)]
    nk = [dict(nk[0], trade_id=i) for i in range(1, 11)]
    k = so(agent=cac, nhat_ky=nk, su_kien={"AAA": [sk("2026-10-07", so_tien=2000.0)]})
    assert t.entry_price == pytest.approx(20_000)
    # đợt 07/10 đã nằm trong giá vào 20.000: (21000 - 20000)/20000 = 5 - 0,46 - 5 = -0,46
    assert k.agent.alpha == pytest.approx(-0.46)
    assert sv.KHOA_NHAT_KY == ct.KHOA_NHAT_KY
    so_lenh.db.close()


def test_KHONG_sua_lenh_hay_dong_so_cua_nguoi_goi():
    cac, nk = muoi_lenh(), [{"trade_id": 1, "boi_canh": chinh("2026-10-07")}]
    ban, su_kien = [cua_ban()] * 10, {"AAA": [sk("2026-10-12")]}
    truoc = copy.deepcopy((cac, nk, ban, su_kien, RO))
    k = so(ban=ban, agent=cac, nhat_ky=nk, su_kien=su_kien)
    assert k.agent.alpha == pytest.approx(4.54)                   # cổ tức đã cộng vào bản sao
    assert (cac, nk, ban, su_kien, RO) == truoc
    assert cac[0].exit_price == 21_000.0


@pytest.mark.parametrize("loai", ["STOCKDIV", "KINDDIV", "ISSUE"])
def test_su_kien_co_phieu_trong_luc_giu_bi_LOAI_va_dem(loai):
    k = _alpha_agent([sk("2026-10-12", loai=loai, ty_le=3.0), sk("2026-10-13")])
    assert (k.agent.n, k.khong_tinh.agent_su_kien_quyen) == (0, 10)


def test_su_kien_co_phieu_ngoai_cua_so_hoac_da_chinh_thi_GIU():
    assert _alpha_agent([sk(VAO, loai="STOCKDIV")]).agent.n == 10
    assert _alpha_agent([sk("2026-10-21", loai="ISSUE")]).agent.n == 10
    nk = [{"trade_id": i, "boi_canh": chinh("2026-10-12")} for i in range(1, 11)]
    assert _alpha_agent([sk("2026-10-12", loai="KINDDIV")], nk).agent.n == 10
    assert _alpha_agent([sk("2026-10-13", loai="KINDDIV")], nk).agent.n == 0


def test_co_tuc_KHONG_CO_SO_TIEN_thi_loai_va_dem():
    k = _alpha_agent([sk("2026-10-12"), sk("2026-10-13", so_tien=None)])
    assert (k.agent.n, k.khong_tinh.agent_thieu_co_tuc, k.khong_tinh.agent_su_kien_quyen) == (0, 10, 0)
    assert "agent thiếu số tiền cổ tức: 10" in sv.cau_khong_tinh(k)


@pytest.mark.parametrize("hong", ["{khong phai json", "[1]", '{"dieu_chinh_thang": 1}',
                                  '{"dieu_chinh_thang": [{"f": 1.1}]}',
                                  '{"dieu_chinh_thang": [{"ngay_quet": "hom qua"}]}'])
def test_nhat_ky_khong_doc_duoc_thi_loai_va_dem(hong):
    k = so(agent=muoi_lenh(), nhat_ky=[{"trade_id": 3, "boi_canh": hong}])
    assert (k.agent.n, k.khong_tinh.agent_nhat_ky_loi) == (9, 1)


def test_khong_co_nhat_ky_hay_nhat_ky_rong_la_CHUA_CHINH():
    nk = [{"trade_id": 1, "boi_canh": None}, {"trade_id": 2, "boi_canh": ""}, {"trade_id": 3, "boi_canh": "{}"}]
    assert _alpha_agent([sk("2026-10-12")], nk).agent.alpha == pytest.approx(4.54)


def test_nhan_su_kien_quyen_bi_loai_nhu_C5():
    k = so(agent=muoi_lenh(), id_quyen={2, 3})
    assert (k.agent.n, k.khong_tinh.agent_su_kien_quyen) == (8, 2)


def test_DOC_HONG_su_kien_khong_bao_gio_thanh_khong_co_co_tuc():
    cac = [lenh(i) for i in range(1, 12)]
    k = so(agent=cac, id_quyen={2}, nhat_ky=[{"trade_id": 3, "boi_canh": "hong"}], hong_su_kien=True)
    assert k.co_su_kien is False and k.agent.n == 10 and k.khong_tinh.agent_su_kien_quyen == 1
    assert k.khong_tinh.agent_nhat_ky_loi == 0                     # chưa cộng gì thì không cần đọc nhật ký
    assert k.agent.alpha == pytest.approx(-0.46)
    assert any("CHƯA cộng cổ tức" in c for c in sv.canh_bao(k))
    assert so(agent=muoi_lenh()).co_su_kien is True and sv.canh_bao(so(agent=muoi_lenh())) == []


def test_so_tien_cua_nguon_la_DONG_tren_co_phieu():
    """Cùng cơ sở với giá sổ (VNĐ): nguồn ghi 1000 cho đợt 1.000 đ/cp, không phải 1 (nghìn đồng)."""
    (s,) = lsk.phan_tich({"data": [{"code": "AAA", "type": "DIVIDEND", "effectiveDate": "2026-10-12",
                                    "dividend": 1000.0}]}, "AAA", "2026-10-01")
    assert s.so_tien == 1000.0
    assert {sv.CO_TUC, *sv.SU_KIEN_CO_PHIEU} == set(lsk.LOAI)


# ── 4. Khoảng tin cậy và kết luận ────────────────────────────────────
def test_khoang_chenh_hai_nhom_doc_lap_rong_hon_khi_z_lon():
    a = [((i * 37) % 23) - 11.0 for i in range(150)]
    b = [((i * 29) % 19) - 9.5 for i in range(120)]
    lo, hi = sv.khoang_chenh(a, b)
    lo95, hi95 = sv.khoang_chenh(a, b, z=pm.Z_LOI_THE)
    assert lo < lo95 < hi95 < hi
    giua = sum(a) / len(a) - sum(b) / len(b)
    assert lo95 < giua < hi95
    nguoc = sv.khoang_chenh(b, a)
    assert nguoc[0] + nguoc[1] == pytest.approx(-(lo + hi), abs=0.2)      # đảo nhóm thì đảo dấu
    # hai nhóm CÙNG dãy số, rút độc lập: phần chênh vẫn có độ rộng
    assert sv.khoang_chenh(a, a)[0] < 0 < sv.khoang_chenh(a, a)[1]
    assert sv.khoang_chenh(a, b) == (lo, hi)                              # hạt giống cố định


def test_CA_HAI_nhom_deu_duoc_rut_lai():
    """Một nhóm không nhiễu, nhóm kia nhiễu: khoảng phải có độ rộng, dù nhiễu nằm ở bên nào."""
    phang, nhieu = [1.0] * 60, [((i * 31) % 17) - 8.0 for i in range(60)]
    for a, b in ((phang, nhieu), (nhieu, phang)):
        lo, hi = sv.khoang_chenh(a, b)
        assert hi - lo > 1.0, (lo, hi)


def test_z_cua_phan_chenh_SUY_tu_Z_BIEN_HAI():
    f = _ham(_cay("so_voi_agent.py"), "khoang_chenh")
    mac_dinh = dict(zip([a.arg for a in f.args.args][-len(f.args.defaults):], f.args.defaults))
    assert ast.unparse(mac_dinh["z"]) == "pm.Z_BIEN_HAI"
    goi = [n for n in ast.walk(_ham(_cay("so_voi_agent.py"), "so_sanh")) if isinstance(n, ast.Call)
           and ast.unparse(n.func) == "khoang_chenh"]
    assert len(goi) == 1 and len(goi[0].args) == 2 and not goi[0].keywords


N = pm.N_TOI_THIEU


@pytest.mark.parametrize("n_ban,n_agent,ci,chan,cau", [
    (N, N, (0.1, 2.0), False, "bạn hơn"),
    (N, N, (-2.0, -0.1), False, "agent hơn"),
    (N, N, (-0.1, 2.0), False, "chưa đủ để kết luận"),
    (N, N, (0.0, 2.0), False, "chưa đủ để kết luận"),          # chạm 0 là chưa loại được 0
    (N, N, (-2.0, 0.0), False, "chưa đủ để kết luận"),
    (N - 1, N, (0.1, 2.0), False, "chưa đủ để kết luận"),
    (N, N - 1, (0.1, 2.0), False, "chưa đủ để kết luận"),
    (N, N - 1, (-2.0, -0.1), False, "chưa đủ để kết luận"),
    (N, N, (0.1, 2.0), True, "chưa đủ để kết luận"),
    (N, N, None, False, "chưa đủ để kết luận"),
])
def test_ba_cau_ket_luan(n_ban, n_agent, ci, chan, cau):
    assert sv.phan_quyet(sv.Ben(n_ban, 1.0, (0, 2)), sv.Ben(n_agent, 0.0, (-1, 1)), ci, chan) == cau


def _du_mau(n_ban=N, n_agent=N, **kw):
    """Bạn lãi 10% mỗi lệnh, agent lãi 5%: chênh đúng 5 điểm, không nhiễu."""
    return so(ban=[cua_ban(gia_ra=22_000.0)] * n_ban, agent=[lenh(i) for i in range(1, n_agent + 1)], **kw)


def test_ca_duong_di_chi_ket_luan_khi_DU():
    assert _du_mau().phan_quyet == "bạn hơn"
    assert _du_mau(n_ban=N - 1).phan_quyet == "chưa đủ để kết luận"
    assert _du_mau(n_agent=N - 1).phan_quyet == "chưa đủ để kết luận"
    thieu_ma = _du_mau(tong_ma=3)
    assert thieu_ma.phan_quyet == "chưa đủ để kết luận" and thieu_ma.ban.n == N and thieu_ma.chenh is not None
    assert any("Rổ tính trên 2/3 mã" in c for c in sv.canh_bao(thieu_ma))
    assert _du_mau(hong_su_kien=True).phan_quyet == "chưa đủ để kết luận"
    assert sv.cau_phan_quyet(_du_mau(n_ban=3, n_agent=12)) == (
        f"Kết luận: **chưa đủ để kết luận** · lệnh đóng đã tính: bạn 3/{N}, agent 12/{N}")


def test_ma_co_khung_rong_khong_tinh_la_tai_duoc():
    k = so(agent=muoi_lenh(), nen={**RO, "CCC": []}, tong_ma=3)
    assert k.so_ma_ro == 2 and k.phan_quyet == "chưa đủ để kết luận"


# ── 5. Thứ bị để ra ──────────────────────────────────────────────────
def test_dem_moi_lenh_KHONG_tinh():
    ban = [cua_ban(), cua_ban(tt=lc.DANG_GIU), cua_ban(tt=lc.CHO_BAN), cua_ban(tt=lc.CHUA_RO),
           cua_ban(tt=lc.CHO_MUA), cua_ban(ra="2026-10-21")]
    agent = [lenh(1), lenh(2, ra="2026-10-21"), lenh(3, tt="OPEN"), lenh(4, tt="CLOSING"), lenh(5, tt="PENDING"),
             lenh(6, tt="HUY"), lenh(7, tt="OPEN", tin_hieu="2026-10-02"), lenh(8, gia_ra=None), lenh(9)]
    k = so(ban=ban, agent=agent, id_quyen={9})
    assert k.khong_tinh == sv.KhongTinh(ban_dang_giu=2, ban_chua_ro=1, ban_khong_cap=1, agent_dang_giu=2,
                                        agent_khong_cap=1, agent_su_kien_quyen=1, agent_thieu_gia_so=1)
    assert (k.ban.n, k.agent.n) == (1, 1)
    cau = sv.cau_khong_tinh(k)
    for phan in ("đang giữ: bạn 2, agent 2", "không có cặp ngày trong rổ: bạn 1, agent 1",
                 "agent có sự kiện quyền: 1", "giá không tải được: 0/2 mã", "chưa biết đã khớp chưa: 1",
                 "agent thiếu giá trong sổ: 1"):
        assert phan in cau, (phan, cau)


def test_moi_lenh_agent_da_dong_nam_o_DUNG_mot_o():
    agent = [lenh(1), lenh(2, ra="2026-10-21"), lenh(3), lenh(4), lenh(5, ma="CCC"), lenh(6, gia_vao=None)]
    k = so(agent=agent, id_quyen={3}, nhat_ky=[{"trade_id": 4, "boi_canh": "hong"}],
           su_kien={"CCC": [sk("2026-10-12", so_tien=None)]})
    kt = k.khong_tinh
    assert k.agent.n + kt.agent_khong_cap + kt.agent_su_kien_quyen + kt.agent_thieu_co_tuc + \
        kt.agent_nhat_ky_loi + kt.agent_thieu_gia_so == 6
    assert (k.agent.n, kt.agent_thieu_co_tuc, kt.agent_nhat_ky_loi) == (1, 1, 1)


# ── 6. Chữ ───────────────────────────────────────────────────────────
def test_bang_ba_dong_va_muc_tin_cay():
    k = so(ban=[cua_ban(gia_ra=22_000.0)] * 10, agent=muoi_lenh())
    b = sv.bang(k)
    assert [d["Bên"] for d in b] == ["Bạn", "Agent", "Bạn trừ agent"]
    cot = "Chênh so với rổ, mỗi lệnh (điểm %)"
    assert [d[cot] for d in b] == ["+4.54", "-0.46", "+5.00"]
    assert b[0]["Khoảng tin cậy"] == "[+4.54; +4.54] (95%)"
    assert b[2]["Khoảng tin cậy"] == "[+5.00; +5.00] (97,9%)"


def test_ghi_chu_neu_gioi_han():
    chu = " ".join(sv.ghi_chu(so()))
    for phan in ("05/10/2026", "97,9%", "95%", f"{N} lệnh đóng", "GỘP", "độc lập", "Google Sheets", "OIL",
                 "không tải được giá", "cổ phiếu thưởng"):
        assert phan in chu, phan
    assert "14:05 ngày 05/10/2026" in sv.cau_gio_tai(datetime.fromisoformat("2026-10-05T07:05:00+00:00"))


def test_chi_BA_cau_ket_luan():
    hang = {t.targets[0].id: t.value.value for t in _cay("so_voi_agent.py").body if isinstance(t, ast.Assign)
            and isinstance(t.targets[0], ast.Name) and t.targets[0].id in ("CHUA_DU", "BAN_HON", "AGENT_HON")}
    assert hang == {"CHUA_DU": "chưa đủ để kết luận", "BAN_HON": "bạn hơn", "AGENT_HON": "agent hơn"}
    tra = {ast.unparse(n.value) for n in ast.walk(_ham(_cay("so_voi_agent.py"), "phan_quyet"))
           if isinstance(n, ast.Return)}
    assert tra == {"CHUA_DU", "BAN_HON", "AGENT_HON"}


# ── 9. Dòng "agent có đang đứng ngoài không" (BƯỚC 345) ──────────────
NGAY_SO = "2026-12-24"
KHONG_DOC = "Chưa đọc được sổ của agent nên chưa biết agent có đang đứng ngoài hay không."
DUNG_NGOAI = ("Agent đang đứng ngoài: ngày 24/12, VN-INDEX 1.571,11 thấp hơn MA50 7,2%. "
              "Dưới MA50 thì agent không mở lệnh mới.")
DUNG_NGOAI_KHONG_SO = ("Agent đang đứng ngoài: ngày 24/12, VN-INDEX nằm dưới MA50. "
                       "Dưới MA50 thì agent không mở lệnh mới.")
KHONG_BI_CHAN = ("Agent không bị thị trường chặn: ngày 24/12, VN-INDEX không nằm dưới MA50. "
                 "Mã nào đủ điều kiện thì agent mở lệnh mới.")
DIEU_KIEN_DUNG = "Agent đang đứng ngoài: ngày 24/12, điều kiện dừng đang đóng việc mở lệnh mới."
DUOI_NGUONG = "điểm 55 dưới ngưỡng 62"


def qd(*hang, ngay=NGAY_SO):
    """(mã, lý do bỏ qua) -> dòng tab `decisions` đúng hình `doc_so_ban_tin` trả; `seq` tăng theo thứ tự."""
    return [{"seq": i, "symbol": ma, "signal_date": ngay, "skip_reason": ly_do} for i, (ma, ly_do) in enumerate(hang, 1)]


def vni(cuoi=1571.11, ma50=1692.88, ngay=NGAY_SO, so_phien=50):
    """Chuỗi ngày đã đóng có MA50 tại `ngay` đúng `ma50`, giá đóng `ngay` đúng `cuoi`; thêm MỘT phiên SAU `ngay`."""
    truoc = (ma50 * 50 - cuoi) / 49
    ngay_cuoi = date.fromisoformat(ngay)
    cac_ngay = [(ngay_cuoi - timedelta(days=so_phien - 1 - i)).isoformat() for i in range(so_phien)]
    sau = (ngay_cuoi + timedelta(days=1)).isoformat()
    return pd.DataFrame({"time": cac_ngay + [sau], "close": [truoc] * (so_phien - 1) + [cuoi, 3_000.0]})


def test_dong_dong_neu_so_do_cua_DUNG_ngay_tin_hieu():
    # 1571,11 / 1692,88 - 1 = -7,19% -> "7,2%"; phiên SAU ngày tín hiệu (3.000) không được lọt vào MA50 hay giá
    assert sv.cau_dung_ngoai(qd(("AAA", pt.LY_DO_VNI)), vni()) == DUNG_NGOAI


@pytest.mark.parametrize("chuoi", [
    None,                                               # không tải được VN-Index
    vni(ngay="2026-12-23").iloc[:-1],                   # chuỗi thiếu phiên 24/12: dừng ở 23/12
    vni(so_phien=49),                                   # chưa đủ 50 phiên
    vni(cuoi=1700.0, ma50=1600.0),                      # giá đóng TRÊN MA50: trái với sổ
    vni(cuoi=1600.0, ma50=1600.0),                      # bằng MA50 thì cổng không đóng
], ids=["khong_co", "thieu_phien", "chua_du", "tren_ma50", "bang_ma50"])
def test_khong_co_so_dung_duoc_thi_van_noi_dung_ngoai_nhung_KHONG_so(chuoi):
    assert sv.cau_dung_ngoai(qd(("AAA", pt.LY_DO_VNI)), chuoi) == DUNG_NGOAI_KHONG_SO


def test_hinh_27_10_ma_dang_giu_khong_lam_mo_cong():
    so_ = qd(*[(f"M{i:02d}", pt.LY_DO_VNI) for i in range(65)], *[(f"G{i}", pt.LY_DO_DANG_GIU) for i in range(6)])
    assert sv.cau_dung_ngoai(so_, vni()) == DUNG_NGOAI


def test_toan_ma_dang_giu_thi_khong_biet():
    assert sv.cau_dung_ngoai(qd(("AAA", pt.LY_DO_DANG_GIU), ("BBB", pt.LY_DO_DANG_GIU)), vni()) == KHONG_DOC


@pytest.mark.parametrize("ly_do", [DUOI_NGUONG, None, "", "chất lượng dữ liệu 'BLOCK' — không dùng được"],
                         ids=["duoi_nguong", "da_mo_lenh_None", "da_mo_lenh_rong", "chat_luong"])
def test_ly_do_sau_cong_thi_KHONG_bi_thi_truong_chan(ly_do):
    assert sv.cau_dung_ngoai(qd(("AAA", ly_do), ("BBB", pt.LY_DO_DANG_GIU)), vni()) == KHONG_BI_CHAN


def test_ma_cham_HAI_lan_trong_ngay_thi_lay_dong_CUOI_theo_seq():
    truoc_dong = qd(("AAA", pt.LY_DO_VNI), ("AAA", DUOI_NGUONG))
    truoc_mo = qd(("AAA", DUOI_NGUONG), ("AAA", pt.LY_DO_VNI))
    for so_ in (truoc_dong, truoc_dong[::-1]):          # thứ tự dòng trên tab không quyết định
        assert sv.cau_dung_ngoai(so_, vni()) == KHONG_BI_CHAN
    for so_ in (truoc_mo, truoc_mo[::-1]):
        assert sv.cau_dung_ngoai(so_, vni()) == DUNG_NGOAI


def test_chi_doc_ngay_tin_hieu_MOI_NHAT():
    cu_dong = qd(("AAA", pt.LY_DO_VNI), ngay="2026-12-23")
    moi_mo = qd(("AAA", DUOI_NGUONG), ngay=NGAY_SO + " 07:00:00")    # so theo 10 ký tự đầu
    assert sv.cau_dung_ngoai(moi_mo + cu_dong, vni()) == KHONG_BI_CHAN
    cu_mo = qd(("BBB", DUOI_NGUONG), ngay="2026-12-23")
    moi_dong = qd(("AAA", pt.LY_DO_VNI))
    assert sv.cau_dung_ngoai(cu_mo + moi_dong, vni()) == DUNG_NGOAI


def test_dieu_kien_dung_thang_cau_khong_bi_chan_va_thua_cau_VNI():
    assert sv.cau_dung_ngoai(qd(("AAA", pt.LY_DO_C5), ("BBB", DUOI_NGUONG)), vni()) == DIEU_KIEN_DUNG
    assert sv.cau_dung_ngoai(qd(("AAA", pt.LY_DO_C5), ("BBB", pt.LY_DO_VNI)), vni()) == DUNG_NGOAI


@pytest.mark.parametrize("so_", [None, [], [{"seq": 1, "symbol": "AAA", "signal_date": None, "skip_reason": ""}]],
                         ids=["chua_cau_hinh", "so_rong", "dong_khong_ngay"])
def test_so_khong_noi_duoc_gi_thi_noi_chua_doc_duoc(so_):
    assert sv.cau_dung_ngoai(so_, vni()) == KHONG_DOC == sv.CAU_KHONG_DOC_SO


def test_dong_khong_ngay_khong_thanh_ngay_moi_nhat():
    so_ = qd(("AAA", pt.LY_DO_VNI)) + [{"seq": 9, "symbol": "BBB", "signal_date": None, "skip_reason": DUOI_NGUONG}]
    assert sv.cau_dung_ngoai(so_, vni()) == DUNG_NGOAI


def test_ly_do_va_cua_so_MA_NHAP_tu_noi_goc_khong_go_lai():
    cay = _cay("so_voi_agent.py")
    nhap = {a.name: n.module for n in cay.body if isinstance(n, ast.ImportFrom) for a in n.names}
    assert {k: nhap.get(k) for k in ("LY_DO_VNI", "LY_DO_C5", "LY_DO_DANG_GIU", "MA_WINDOW", "vni_so_voi_ma50")} == {
        "LY_DO_VNI": "paper_trading", "LY_DO_C5": "paper_trading", "LY_DO_DANG_GIU": "paper_trading",
        "MA_WINDOW": "market_filter", "vni_so_voi_ma50": "nhat_ky_vi_sao"}
    cuon = [n for n in ast.walk(_ham(cay, "_duoi_ma50")) if isinstance(n, ast.Call)
            and ast.unparse(n.func).endswith(".rolling")]
    assert [ast.unparse(n.args[0]) for n in cuon] == ["MA_WINDOW"]


# ── 7. Cách ly: chỉ để hiện ──────────────────────────────────────────
def _cay(ten):
    return ast.parse((GOC / ten).read_text(encoding="utf-8"))


def _ham(cay, ten):
    return next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == ten)


def _nhap(cay):
    ra = set()
    for n in ast.walk(cay):
        if isinstance(n, ast.Import):
            ra |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            ra |= {n.module or ""} | {a.name for a in n.names if not n.module or n.level}
        elif isinstance(n, ast.Constant) and n.value == "so_voi_agent":
            ra.add(n.value)                     # `importlib.import_module("...")`
    return ra


def test_chi_app_nhap_bang_so():
    bo = {"tests", ".venv", ".git", "node_modules", "__pycache__"}
    nguoi = {p.relative_to(GOC).as_posix() for p in duyet_repo.duyet(GOC, "*.py")
             if not (set(p.relative_to(GOC).parts) & bo)
             and "so_voi_agent" in _nhap(ast.parse(p.read_text(encoding="utf-8")))}
    assert nguoi == {"app.py"}, nguoi


def test_module_thuan_va_DUNG_LAI_phep_do_cua_du_an():
    cay = _cay("so_voi_agent.py")
    assert _nhap(cay) <= {"__future__", "json", "random", "statistics", "dataclasses", "datetime", "typing",
                          "pandas", "lua_chon_nguoi_dung", "paper_metrics", "data_quality", "paper_runner",
                          # BƯỚC 345: hằng số cửa sổ MA của cổng và ĐÚNG định nghĩa cột "VN-INDEX so MA50"
                          "paper_trading", "market_filter", "nhat_ky_vi_sao"}, _nhap(cay)
    goi = {ast.unparse(n.func) for n in ast.walk(cay) if isinstance(n, ast.Call)}
    assert {"build_benchmark", "pm.vs_benchmark"} <= goi
    cam = {"open", "now", "today", "now_vn", "read_csv", "urlopen", "request", "write_text", "write_bytes",
           "read_text", "read_rows", "append_rows", "write_all", "sleep", "print", "execute", "lay_nhieu", "collect"}
    assert not cam & {g.split(".")[-1] for g in goi}, goi
    ten = {n.id for n in ast.walk(cay) if isinstance(n, ast.Name)} | \
        {n.attr for n in ast.walk(cay) if isinstance(n, ast.Attribute)}
    assert not {"ROUND_TRIP_COST_PCT", "BROKER_FEE_PCT", "SELL_TAX_PCT", "EXCHANGE_FEE_PCT"} & ten


# ── 8. App: chạy CHÍNH các hàm trong `app.py` với `st` giả ───────────
HAM_APP = ("_tai_gia_bang_so", "_su_kien_bang_so", "_khoi_so_voi_agent")


class _St:
    def __init__(self, bam=True):
        self.bam, self.session_state = bam, {}
        self.chu, self.bang, self.nut, self.xoa, self.dem = [], [], [], [], {}

    def button(self, nhan, key=None, **kw):
        self.nut.append((nhan, key))
        return self.bam

    def cache_data(self, **kw):
        def boc(f):
            self.dem[f.__name__] = kw
            f.clear = lambda: self.xoa.append(f.__name__)
            return f
        return boc

    def dataframe(self, df, **kw):
        self.bang.append(df.to_dict("records"))

    def spinner(self, *a):
        import contextlib
        return contextlib.nullcontext()

    def expander(self, nhan, expanded=None):
        import contextlib
        self.chu.append(("expander", f"{nhan} expanded={expanded}"))
        return contextlib.nullcontext()

    def __getattr__(self, ten):
        if ten in ("markdown", "caption", "info", "warning", "error", "success"):
            return lambda chu, *a, **k: self.chu.append((ten, str(chu)))
        raise AttributeError(ten)

    def co(self, loai, phan):
        return any(t == loai and phan in c for t, c in self.chu)


def _khung(cac_ngay=("2026-10-02", "2026-10-05", VAO, "2026-10-12", RA), gia=20.0):
    return pd.DataFrame({"time": list(cac_ngay), "open": [gia] * 5, "high": [gia + 0.2] * 5,
                         "low": [gia - 0.2] * 5, "close": [gia] * 5, "volume": [1e6] * 5})


DONG_SO = dong(("MUA", "ACB", f"{NGAY_DAU}T08:00:00+07:00"))


def _chay_app(st, *, agent=(), nhat_ky=(), su_kien=None, hong_gia=(), hong_su_kien=(), loi_so=None, dong_so=None):
    cay = _cay("app.py")
    than = [n for n in cay.body if (isinstance(n, ast.FunctionDef) and n.name in HAM_APP)
            or (isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "_SO_LUONG_BANG_SO")]
    assert len(than) == len(HAM_APP) + 1
    da_tai, da_hoi = [], []

    class _Collector:
        def collect(self, ma, tu, den, exchange="HOSE"):
            da_tai.append((ma, tu, den))
            if ma in hong_gia:
                return {"status": "SYNTHETIC", "df": _khung()}      # nguồn hỏng: chuỗi mô phỏng KHÔNG được dùng
            return {"status": "OK", "df": _khung()}

    class _Lsk:
        @staticmethod
        def lay_nhieu(cac_ma, sau, toi):
            da_hoi.append((tuple(cac_ma), sau, toi))
            if set(cac_ma) & set(hong_su_kien):
                raise lsk.LichSuKienLoi("HTTP 500")
            return {m: tuple(su_kien[m]) for m in cac_ma if su_kien and m in su_kien}

    ns = {"st": st, "pd": pd, "VNStockCollectorAgent": _Collector, "_lsk": _Lsk, "end_str": "2026-10-21",
          "now_vn": lambda: datetime.fromisoformat("2026-10-21T16:00:00+07:00"),
          "price_multiplier": lc.price_multiplier, "so_lenh_loi": loi_so, "so_lenh_tat_ca": list(agent),
          "_doc_so_ban_tin": lambda: {"nhat_ky": list(nhat_ky)}}
    exec(compile(ast.Module(body=than, type_ignores=[]), "app.py", "exec"), ns)
    ns["_khoi_so_voi_agent"](DONG_SO if dong_so is None else dong_so)
    return da_tai, da_hoi


def test_app_chua_bam_thi_KHONG_tai_gi():
    st = _St(bam=False)
    assert _chay_app(st, agent=[lenh(1, ma="ACB")]) == ([], [])
    assert st.co("caption", "Chưa so. Bấm nút trên để tải giá 71 mã") and st.bang == [] and st.xoa == []
    assert st.nut == [("📊 So với agent", "so_agent_chay")]


def test_app_bam_thi_tai_71_ma_va_hoi_su_kien_CHI_ma_agent_da_dong():
    st = _St()
    agent = [lenh(1, ma="FPT"), lenh(2, ma="ACB"), lenh(3, ma="FPT"), lenh(4, ma="VNM", tt="OPEN"),
             lenh(5, ma="HPG", tin_hieu="2026-10-02")]
    da_tai, da_hoi = _chay_app(st, agent=agent, su_kien={"ACB": [sk("2026-10-12")]})
    assert len({m for m, _, _ in da_tai}) == len(da_tai) == 71
    assert {(tu, den) for _, tu, den in da_tai} == {("2026-08-06", "2026-10-21")}
    assert sorted(da_hoi) == [(("ACB",), NGAY_DAU, "2026-10-21"), (("FPT",), NGAY_DAU, "2026-10-21")]
    assert sorted(st.xoa) == ["_su_kien_bang_so", "_tai_gia_bang_so"]            # bấm là tải MỚI
    assert st.session_state["so_agent_da_bam"] is True
    (bang,) = st.bang
    assert [d["Lệnh đóng đã tính"] for d in bang] == ["0", "3", ""]
    assert st.co("markdown", "Kết luận: **chưa đủ để kết luận**") and st.co("caption", "Giá tải lúc 16:00")
    assert st.co("caption", "giá không tải được: 0/71 mã") and st.co("caption", "đang giữ: bạn 1, agent 1")
    assert st.co("expander", "Cách tính và giới hạn expanded=False")
    assert not [c for t, c in st.chu if t == "warning"]


def test_app_su_kien_doc_duoc_thi_cong_co_tuc_vao_bang():
    st = _St()
    # giá đi ngang 20.000: giá vào = giá ra = 20.000; rổ 0% -> agent -0,46; cổ tức 1.000 đ -> +4,54
    agent = [lenh(i, ma="ACB", gia_ra=20_000.0) for i in range(1, 11)]
    _chay_app(st, agent=agent, su_kien={"ACB": [sk("2026-10-12")]})
    cot = "Chênh so với rổ, mỗi lệnh (điểm %)"
    assert st.bang[0][1][cot] == "+4.54"


def test_app_su_kien_hong_thi_noi_ra_va_KHONG_dem_loi():
    st = _St()
    _chay_app(st, agent=[lenh(1, ma="ACB"), lenh(2, ma="FPT")], hong_su_kien={"FPT"})
    assert st.co("warning", "CHƯA cộng cổ tức") and st.co("markdown", "chưa đủ để kết luận")
    assert st.bang[0][1]["Lệnh đóng đã tính"] == "2"
    # hàm đệm phải NÉM chứ không trả kết quả thiếu (ném thì Streamlit không đệm)
    f = _ham(_cay("app.py"), "_su_kien_bang_so")
    assert not [n for n in ast.walk(f) if isinstance(n, ast.Try)]


def test_app_gia_hong_thi_ro_thieu_ma_va_noi_ra():
    st = _St()
    _chay_app(st, hong_gia={"ACB", "FPT"})
    assert st.co("warning", "Rổ tính trên 69/71 mã") and st.co("caption", "giá không tải được: 2/71 mã")


def test_app_nhan_su_kien_quyen_tu_su_kien_quyen():
    st = _St()
    # giá vào sổ 30.000 trong khi nguồn cho 20.000 -> f = 1,5; giá ra 21.000 ngoài biên nguồn sau khi quy về
    _chay_app(st, agent=[lenh(1, ma="ACB", gia_vao=30_000.0), lenh(2, ma="ACB")])
    assert st.bang[0][1]["Lệnh đóng đã tính"] == "1" and st.co("caption", "agent có sự kiện quyền: 1")


def test_app_so_agent_hong_hoac_chua_co_lenh_mua_thi_KHONG_tai():
    st = _St()
    assert _chay_app(st, loi_so="không đọc được sổ") == ([], [])
    assert st.co("warning", "không đọc được sổ") and st.bang == []
    st = _St()
    huy = dong(("MUA", "ACB", f"{NGAY_DAU}T07:00:00+07:00"), ("HUY", "ACB", f"{NGAY_DAU}T08:00:00+07:00"))
    assert _chay_app(st, dong_so=huy) == ([], [])
    assert st.co("info", "chưa có kỳ so") and st.bang == []


def test_app_it_luong_dem_1800_giay_va_khong_goi_st_trong_luong():
    st = _St(bam=False)
    _chay_app(st)
    assert st.dem == {"_tai_gia_bang_so": {"ttl": 1800, "show_spinner": False},
                      "_su_kien_bang_so": {"ttl": 1800, "show_spinner": False}}
    gan = next(n for n in _cay("app.py").body if isinstance(n, ast.Assign)
               and ast.unparse(n.targets[0]) == "_SO_LUONG_BANG_SO")
    assert gan.value.value == 3
    for ten in ("_tai_gia_bang_so", "_su_kien_bang_so"):
        f = _ham(_cay("app.py"), ten)
        pool = [n for n in ast.walk(f) if isinstance(n, ast.Call) and ast.unparse(n.func).endswith("ThreadPoolExecutor")]
        assert [ast.unparse(k.value) for k in pool[0].keywords] == ["_SO_LUONG_BANG_SO"], ten
        than = [n for s in f.body for n in ast.walk(s)]
        assert not [n for n in than if isinstance(n, ast.Name) and n.id == "st"], ten


def test_app_khoi_so_dung_duoi_ba_danh_sach():
    f = _ham(_cay("app.py"), "_khoi_ban_so_voi_agent")
    goi = [n for n in ast.walk(f) if isinstance(n, ast.Call) and ast.unparse(n.func) == "_khoi_so_voi_agent"]
    assert len(goi) == 2                                          # khi chưa và khi đã tải giá ba danh sách
    assert ast.unparse(f.body[-1]) == "_khoi_so_voi_agent(_dong)"
    nguon = ast.unparse(f)
    assert nguon.index("**Đã huỷ / không khớp**") < nguon.rindex("_khoi_so_voi_agent(_dong)")
