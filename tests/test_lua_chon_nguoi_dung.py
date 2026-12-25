"""Gác LỆNH ẢO CỦA NGƯỜI DÙNG — `lua_chon_nguoi_dung.py`, tab `lua_chon`, tab "🆚 Bạn so với agent" (BƯỚC 343).

Ba chỗ hỏng ở đây đều làm số của người dùng ĐẸP hơn thật, nên được gác trước:

  · NHÌN TRỘM: khớp ở phiên mà lúc ghi đã thấy giá, hay huỷ được sau khi thấy giá mở cửa;
  · KHỚP DỄ HƠN AGENT: bỏ trượt giá, phí, phiên kịch trần/sàn, lô chẵn;
  · GHI LỌT: máy không bật khoá mà vẫn ghi, bấm đúp thành hai dòng, ghi vào tab của agent.

Đáp số viết bằng SỐ, phép tính ở chú thích. Mọi test offline, sổ `InMemorySheet`, không đọc
`.streamlit/secrets.toml` thật.

Lịch dùng trong sổ giả (2026): thứ Hai 05/10 … thứ Sáu 09/10 và thứ Hai 12/10 đều là phiên.
"""
from __future__ import annotations

import ast
import pathlib
import sys
import threading
import time
from datetime import date, datetime, timedelta

import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))

import duyet_repo  # noqa: E402
import lua_chon_nguoi_dung as lc  # noqa: E402
import paper_trading as pt  # noqa: E402
import sheets_store as ss  # noqa: E402
import so_voi_agent as sv  # noqa: E402

T2, T3, T4, T5, T6, T2SAU = "2026-10-05", "2026-10-06", "2026-10-07", "2026-10-08", "2026-10-09", "2026-10-12"
TRUOC = "2026-10-02"          # thứ Sáu tuần trước: phiên tham chiếu của thứ Hai


def luc(ngay: str, gio: str = "08:00:00") -> datetime:
    return datetime.fromisoformat(f"{ngay}T{gio}+07:00")


def dong(*hang) -> list[dict]:
    """(hành động, mã, ngày, giờ) -> dòng sổ đúng dạng `doc_lua_chon` trả."""
    return [{"seq": i, "ghi_luc": f"{ngay}T{gio}+07:00", "symbol": ma, "hanh_dong": hd}
            for i, (hd, ma, ngay, gio) in enumerate(hang, 1)]


def nen(ngay: str, mo: float = 20_000, cao: float | None = None, thap: float | None = None,
        dong_cua: float | None = None, kl: float = 1_000_000) -> dict:
    return {"ngay": ngay, "open": mo, "high": mo + 200 if cao is None else cao,
            "low": mo - 200 if thap is None else thap,
            "close": mo if dong_cua is None else dong_cua, "volume": kl}


def mot_gia(ngay: str, gia: float) -> dict:
    return nen(ngay, gia, gia, gia, gia)


def mot_lenh(d, cac_nen, ma="ACB"):
    ket = lc.dien_bien(d, {ma: cac_nen})
    assert len(ket.lenh) == 1, ket
    return ket.lenh[0]


# ── 1. Lịch: phiên khớp ──────────────────────────────────────────────
@pytest.mark.parametrize("ngay,gio,phien", [
    (T2, "08:59:59", T2),
    (T2, "09:00:00", T3),          # đúng giờ mở cửa là KHÔNG còn "trước khi mở cửa"
    (T2, "09:00:01", T3),
    (T2, "15:00:00", T3),
    (T6, "16:00:00", T2SAU),
    ("2026-10-10", "07:00:00", T2SAU),      # thứ Bảy
    ("2026-09-01", "07:00:00", "2026-09-03"),   # Quốc khánh
])
def test_phien_khop_la_phien_dau_tien_MO_CUA_SAU_gio_ghi(ngay, gio, phien):
    assert lc.phien_khop(luc(ngay, gio)) == phien


def test_phien_khop_doi_ve_gio_VN_va_tra_None_ngoai_bang_lich():
    assert lc.phien_khop(datetime.fromisoformat(f"{T2}T01:59:59+00:00")) == T2     # 08:59:59 ICT
    assert lc.phien_khop(datetime.fromisoformat(f"{T2}T02:00:00+00:00")) == T3
    assert lc.phien_khop(luc("2027-12-31", "10:00:00")) is None


# ── 2. Khớp như agent ────────────────────────────────────────────────
CHUOI = [nen(TRUOC), nen(T2, 20_000), nen(T3, 20_500, dong_cua=20_500), nen(T4, 21_000), nen(T5, 22_000)]


def test_mot_vong_mua_ban_so_tinh_tay():
    # Mua: cỡ 6,7% của 1 tỷ = 67 tr; 67e6 / 20.000 = 3.350 -> lô 3.300. Trượt = 400 x căn(3.300/1e6) = 22,98
    # -> 20.022,98 làm tròn LÊN bước 50 = 20.050.
    # Bán ở mở 21.000: 67e6 / 21.000 = 3.190 -> 3.100; trượt = 400 x căn(3.100/1e6) = 22,27 -> 20.977,7
    # làm tròn XUỐNG = 20.950. Lãi ròng = (20.950 - 20.050)/20.050 - 0,46% = 4,4888 - 0,46 = 4,0288%.
    x = mot_lenh(dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T3, "16:00:00")), CHUOI)
    assert (x.trang_thai, x.ngay_vao, x.ngay_ra) == (lc.DA_BAN, T2, T4)
    assert x.gia_vao == 20_050 and x.gia_ra == 20_950
    assert x.lai_rong_pct == pytest.approx(4.028778, abs=1e-6)
    assert x.co_khop_pct == 6.7


def test_cau_ve_gia_khop_noi_DUNG_viec_ma_lam_gia_khop_KHAC_gia_mo_cua():
    """Lỗi 218: câu trên app từng nói giá khớp LÀ giá mở cửa. Lệnh đi qua `fill_pending`/`fill_closing` nên mang trượt
    giá mô phỏng: mở 20.000 thì mua 20.050, mở 21.000 thì bán 20.950. Tắt trượt giá thì câu phải viết lại."""
    assert pt.MO_PHONG_TRUOT_GIA is True
    x = mot_lenh(dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T3, "16:00:00")), CHUOI)
    assert (CHUOI[1]["open"], x.gia_vao) == (20_000, 20_050)
    assert (CHUOI[3]["open"], x.gia_ra) == (21_000, 20_950)
    assert lc.CAU_LENH_AO.endswith("cộng trượt giá mô phỏng như sổ của agent.")
    assert lc.CAU_GIA_KHOP == "Giá khớp là giá mở cửa cộng trượt giá mô phỏng, như sổ của agent."
    for cau in (lc.CAU_LENH_AO, lc.cau_da_ghi(dong(("MUA", "ACB", T2, "10:00:00"))[0])):
        assert "Giá là giá mở cửa" not in cau and "khớp ở giá mở cửa" not in cau, cau


def test_ghi_luc_09h_khong_duoc_gia_mo_cua_cua_chinh_phien_do():
    truoc = mot_lenh(dong(("MUA", "ACB", T2, "08:59:59")), CHUOI)
    sau = mot_lenh(dong(("MUA", "ACB", T2, "09:00:00")), CHUOI)
    assert (truoc.ngay_vao, truoc.gia_vao) == (T2, 20_050)
    assert (sau.ngay_vao, sau.gia_vao) == (T3, 20_550)       # 20.500 + trượt, làm tròn lên 50


def test_khong_co_nen_phien_khop_thi_khop_o_nen_dau_tien_cua_ma_sau_do():
    # Mã tạm ngừng phiên 06/10 (như HUT · MBS · PVS · SHS ngày 24-25/12/2026): khớp ở 07/10.
    x = mot_lenh(dong(("MUA", "ACB", T2, "10:00:00")), [nen(TRUOC), nen(T2), nen(T4, 21_000)])
    assert (x.phien_mua, x.ngay_vao) == (T3, T4)


def test_chua_co_nen_phien_khop_thi_con_cho():
    x = mot_lenh(dong(("MUA", "ACB", T3, "08:00:00")), [nen(TRUOC), nen(T2)])
    assert (x.trang_thai, x.ngay_vao, x.gia_vao) == (lc.CHO_MUA, None, None)


def test_khong_co_phien_lien_truoc_thi_KHONG_doan():
    x = mot_lenh(dong(("MUA", "ACB", T2, "08:00:00")), [nen(T2), nen(T3)])
    assert (x.trang_thai, x.gia_vao) == (lc.CHUA_RO, None)


def test_mua_gap_phien_kich_tran_mot_gia_thi_huy_va_duoc_mua_lai():
    cac = [nen(TRUOC), mot_gia(T2, 21_400), nen(T3, 21_500)]          # +7% so đóng 20.000
    d = dong(("MUA", "ACB", T2, "08:00:00"))
    ket = lc.dien_bien(d, {"ACB": cac})
    assert ket.lenh == () and [(k.hanh_dong, k.phien, k.ly_do) for k in ket.khong_khop] == [
        ("MUA", T2, pt.LY_DO_KICH_TRAN)]
    lc.kiem_hanh_dong(d, "MUA", "ACB", luc(T2, "16:00:00"), cac)        # không ném: mã đã trống


def test_san_tu_choi_khi_khong_du_mot_lo():
    # 67 tr / 1.000.000 = 67 cổ phiếu < một lô 100.
    cac = [nen(TRUOC, 1_000_000), nen(T2, 1_000_000)]
    ket = lc.dien_bien(dong(("MUA", "ACB", T2, "08:00:00")), {"ACB": cac})
    assert ket.lenh == () and ket.khong_khop[0].ly_do == pt.LY_DO_TU_CHOI_LENH


def test_khop_mot_phan_khi_thanh_khoan_mong():
    # Trần 10% của 10.000 = 1.000 cổ phiếu trên 3.300 muốn mua: cỡ còn 6,7 x 1000/3300 = 2,0303%.
    x = mot_lenh(dong(("MUA", "ACB", T2, "08:00:00")), [nen(TRUOC), nen(T2, kl=10_000)])
    assert x.co_khop_pct == 2.0303


def test_ban_gap_phien_kich_san_thi_cho_phien_mo_khoa():
    san = [nen(TRUOC), nen(T2), mot_gia(T3, 18_600)]          # -7% so đóng 20.000: trắng bên mua
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"))
    assert mot_lenh(d, san).trang_thai == lc.CHO_BAN
    x = mot_lenh(d, san + [nen(T4, 18_000)])
    assert (x.trang_thai, x.ngay_ra) == (lc.DA_BAN, T4)
    assert x.gia_ra == 17_950 and x.lai_rong_pct < 0


def test_ban_khong_bao_gio_khop_o_chinh_phien_mua():
    # Dòng BAN ghi TRƯỚC khi lệnh mua khớp (đường ghi không cho; chỉ sửa tay mới có).
    x = mot_lenh(dong(("MUA", "ACB", T2, "07:00:00"), ("BAN", "ACB", T2, "07:30:00")), CHUOI)
    assert (x.ngay_vao, x.ngay_ra) == (T2, T3)


def test_moi_ma_mot_lenh_mot_luc_dong_MUA_thua_bi_bo_va_noi_ra():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("MUA", "ACB", T3, "08:00:00"), ("BAN", "FPT", T3, "08:00:00"))
    ket = lc.dien_bien(d, {"ACB": CHUOI, "FPT": CHUOI})
    assert len(ket.lenh) == 1 and ket.lenh[0].ngay_vao == T2
    assert len(ket.bo_qua) == 2 and "seq=2" in ket.bo_qua[0] and "seq=3" in ket.bo_qua[1]


def test_lenh_ban_THU_HAI_bi_bo_khong_doi_phien_khop_cua_lenh_dau():
    # Phiên 06/10 kịch sàn nên lệnh bán đầu còn chờ; dòng bán thứ hai (chỉ sửa tay mới có) không được dời nó.
    san = [nen(TRUOC), nen(T2), mot_gia(T3, 18_600), nen(T4, 18_000), nen(T5)]
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"), ("BAN", "ACB", T4, "16:00:00"))
    ket = lc.dien_bien(d, {"ACB": san})
    assert (ket.lenh[0].ngay_ra, ket.lenh[0].phien_ban) == (T4, T3)
    assert len(ket.bo_qua) == 1 and "seq=3" in ket.bo_qua[0]


def test_vong_hai_sau_khi_da_ban():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"), ("MUA", "ACB", T3, "16:00:00"))
    ket = lc.dien_bien(d, {"ACB": CHUOI})
    assert [(x.trang_thai, x.ngay_vao, x.ngay_ra) for x in ket.lenh] == [
        (lc.DA_BAN, T2, T3), (lc.DANG_GIU, T4, None)]
    assert ket.bo_qua == ()


@pytest.mark.parametrize("sua", [
    {"ghi_luc": "hôm qua"}, {"ghi_luc": "2026-10-05T08:00:00"}, {"hanh_dong": "GIU"}, {"symbol": "XXX"},
    {"ghi_luc": "2029-01-02T08:00:00+07:00"},
])
def test_dong_hong_bi_bo_va_noi_ra_khong_thanh_so(sua):
    d = dong(("MUA", "ACB", T2, "08:00:00"))
    d[0].update(sua)
    ket = lc.dien_bien(d, {"ACB": CHUOI, "XXX": CHUOI})
    assert ket.lenh == () and len(ket.bo_qua) == 1


def test_thu_tu_theo_seq_khong_theo_vi_tri_dong():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("HUY", "ACB", T2, "08:30:00"))
    ket = lc.dien_bien(list(reversed(d)), {"ACB": CHUOI})
    assert ket.lenh == () and len(ket.khong_khop) == 1


# ── 3. HUỶ ───────────────────────────────────────────────────────────
def test_huy_truoc_gio_mo_cua_thi_nhan_dung_gio_mo_cua_thi_KHONG():
    d = dong(("MUA", "ACB", T2, "08:00:00"))
    lc.kiem_hanh_dong(d, "HUY", "ACB", luc(T2, "08:59:59"), None)
    for gio in ("09:00:00", "15:40:00"):
        with pytest.raises(lc.TuChoi, match="không có lệnh chờ"):
            lc.kiem_hanh_dong(d, "HUY", "ACB", luc(T2, gio), CHUOI)


def test_luc_DOC_dong_HUY_muon_bi_lo_di():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("HUY", "ACB", T2, "09:00:00"))
    ket = lc.dien_bien(d, {"ACB": CHUOI})
    assert ket.lenh[0].gia_vao == 20_050 and ket.khong_khop == () and len(ket.bo_qua) == 1


def test_huy_lenh_ban_cho_truoc_gio_mo_cua_thi_tro_lai_dang_giu():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"), ("HUY", "ACB", T2, "17:00:00"))
    ket = lc.dien_bien(d, {"ACB": CHUOI})
    assert ket.lenh[0].trang_thai == lc.DANG_GIU and ket.lenh[0].ban_luc is None
    assert [(k.hanh_dong, k.phien) for k in ket.khong_khop] == [("BAN", T3)]


def test_khong_huy_duoc_lenh_ban_dang_cho_vi_kich_san():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"))
    with pytest.raises(lc.TuChoi):
        lc.kiem_hanh_dong(d, "HUY", "ACB", luc(T3, "10:00:00"), [nen(TRUOC), nen(T2), mot_gia(T3, 18_600)])


def test_HUY_chi_can_lich_khong_can_gia():
    lc.kiem_hanh_dong(dong(("MUA", "ACB", T2, "08:00:00")), "HUY", "ACB", luc(T2, "08:10:00"), None)


# ── 4. Kiểm trạng thái trước khi ghi ─────────────────────────────────
MUA_T2 = dong(("MUA", "ACB", T2, "08:00:00"))
GIU = MUA_T2
CHO_BAN_T3 = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"))


@pytest.mark.parametrize("d,hd,khi,cac,cau", [
    (MUA_T2, "MUA", luc(T2, "08:30:00"), None, "chờ khớp"),
    (MUA_T2, "BAN", luc(T2, "08:30:00"), CHUOI, "chưa khớp"),
    (MUA_T2, "BAN", luc(T2, "14:00:00"), [nen(TRUOC)], "đã đóng cửa"),       # nến phiên khớp chưa đóng
    (MUA_T2, "MUA", luc(T2, "14:00:00"), [nen(TRUOC)], "chưa xong"),
    (GIU, "MUA", luc(T3, "16:00:00"), CHUOI, "chưa xong"),
    (GIU, "MUA", luc(T3, "16:00:00"), None, "Tải giá"),
    (GIU, "BAN", luc(T3, "16:00:00"), None, "Tải giá"),
    (GIU, "BAN", luc(T3, "16:00:00"), [], "Tải giá"),
    (CHO_BAN_T3, "MUA", luc(T2, "17:00:00"), CHUOI, "chờ khớp"),
    (CHO_BAN_T3, "BAN", luc(T2, "17:00:00"), CHUOI, "chờ khớp"),
    (CHO_BAN_T3, "MUA", luc(T3, "16:00:00"), [nen(TRUOC), nen(T2), mot_gia(T3, 18_600)], "chưa xong"),
    (CHO_BAN_T3, "BAN", luc(T3, "16:00:00"), [nen(TRUOC), nen(T2), mot_gia(T3, 18_600)], "lệnh bán chờ"),
    (CHO_BAN_T3, "BAN", luc(T3, "16:00:00"), CHUOI, "không đang giữ"),        # đã bán xong
    ([], "BAN", luc(T2), CHUOI, "không đang giữ"),
    ([], "HUY", luc(T2), None, "không có lệnh chờ"),
    ([], "GIU", luc(T2), None, "hành động"),
    ([], "MUA", luc("2027-12-31", "10:00:00"), None, "lịch"),
])
def test_hanh_dong_khong_hop_le_bi_tu_choi(d, hd, khi, cac, cau):
    with pytest.raises(lc.TuChoi, match=cau):
        lc.kiem_hanh_dong(d, hd, "ACB", khi, cac)


def test_ma_ngoai_71_bi_tu_choi():
    with pytest.raises(lc.TuChoi, match="71 mã"):
        lc.kiem_hanh_dong([], "MUA", "VIB", luc(T2), None)


@pytest.mark.parametrize("d,hd,khi,cac", [
    ([], "MUA", luc(T2), None),                                   # mã chưa có dòng nào: không cần giá
    (GIU, "BAN", luc(T2, "15:40:00"), CHUOI[:2]),                 # nến phiên khớp đã đóng
    (CHO_BAN_T3, "MUA", luc(T3, "16:00:00"), CHUOI),              # đã bán xong
    (CHO_BAN_T3, "HUY", luc(T2, "17:00:00"), None),
    (dong(("MUA", "ACB", T2, "08:00:00"), ("HUY", "ACB", T2, "08:10:00")), "MUA", luc(T3), None),
    (dong(("MUA", "FPT", T2, "08:00:00")), "MUA", luc(T2, "08:10:00"), None),       # mã khác không vướng
])
def test_hanh_dong_hop_le_duoc_nhan(d, hd, khi, cac):
    lc.kiem_hanh_dong(d, hd, "ACB", khi, cac)


# ── 5. Đường ghi ─────────────────────────────────────────────────────
def _bat_khoa(tmp_path, noi_dung: str = "CHO_PHEP_GHI_LUA_CHON = true\n") -> pathlib.Path:
    p = tmp_path / "secrets.toml"
    p.write_text(noi_dung, encoding="utf-8")
    return p


def _ghi(kho, khoa, hd, ma, khi, lay_nen=lambda m, tu: None):
    return lc.ghi(lambda: ss.doc_lua_chon(kho), lambda d: ss.them_lua_chon(kho, d, khoa),
                  hd, ma, lambda: khi, lay_nen)


def test_ghi_dong_ho_may_dat_seq_tang_va_khong_luu_gia(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)

    def cam(ma, tu):
        raise AssertionError("mã chưa có dòng nào thì không tải giá")
    _ghi(kho, khoa, "MUA", "ACB", luc(T2, "08:00:00"), cam)
    _ghi(kho, khoa, "MUA", "FPT", datetime.fromisoformat(f"{T2}T01:30:00.999+00:00"), cam)
    assert kho.tabs == {"lua_chon": [["seq", "ghi_luc", "symbol", "hanh_dong"],
                                     ["1", f"{T2}T08:00:00+07:00", "ACB", "MUA"],
                                     ["2", f"{T2}T08:30:00+07:00", "FPT", "MUA"]]}
    assert [d["seq"] for d in ss.doc_lua_chon(kho)] == [1, 2]


def test_bam_dup_chi_thanh_mot_dong(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    _ghi(kho, khoa, "MUA", "ACB", luc(T2))
    with pytest.raises(lc.TuChoi):
        _ghi(kho, khoa, "MUA", "ACB", luc(T2, "08:00:01"))
    assert len(kho.tabs["lua_chon"]) == 2


def test_hai_luot_ghi_CHONG_nhau_luot_sau_thay_dong_cua_luot_truoc(tmp_path):
    # Hai lượt cùng đọc sổ rỗng nếu không có khoá: lượt sau phải bị TỪ CHỐI bằng luật, không thành lỗi Sheets.
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    ket = []

    def doc_cham():
        ra = ss.doc_lua_chon(kho)
        time.sleep(0.3)
        return ra

    def chay():
        try:
            lc.ghi(doc_cham, lambda d: ss.them_lua_chon(kho, d, khoa), "MUA", "ACB", lambda: luc(T2),
                   lambda m, tu: None)
            ket.append("ghi")
        except Exception as e:
            ket.append(type(e).__name__)
    luong = [threading.Thread(target=chay) for _ in range(2)]
    for t in luong:
        t.start()
    for t in luong:
        t.join(timeout=20)
    assert sorted(ket) == ["TuChoi", "ghi"] and len(kho.tabs["lua_chon"]) == 2


def test_tai_gia_tu_NGAY_GHI_DAU_cua_ma_tru_60_ngay(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    _ghi(kho, khoa, "MUA", "ACB", luc(T2))
    da_goi = []
    _ghi(kho, khoa, "BAN", "ACB", luc(T2, "16:00:00"), lambda m, tu: da_goi.append((m, tu)) or CHUOI[:2])
    assert da_goi == [("ACB", "2026-08-06")]                 # 05/10 lùi 60 ngày


def test_gio_ghi_lay_SAU_khi_tai_gia(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    _ghi(kho, khoa, "MUA", "ACB", luc(T2))
    thu_tu = []
    lc.ghi(lambda: ss.doc_lua_chon(kho), lambda d: ss.them_lua_chon(kho, d, khoa), "BAN", "ACB",
           lambda: thu_tu.append("giờ") or luc(T2, "16:00:00"), lambda m, tu: thu_tu.append("giá") or CHUOI[:2])
    assert thu_tu == ["giá", "giờ"]


def test_tu_choi_thi_khong_them_dong_nao(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    with pytest.raises(lc.TuChoi):
        _ghi(kho, khoa, "BAN", "ACB", luc(T2))
    assert kho.tabs == {}


def test_cau_bao_sau_khi_ghi():
    assert lc.cau_da_ghi(dong(("MUA", "ACB", T2, "10:00:00"))[0]) == (
        "Đã ghi lệnh mua ảo ACB; khớp khi mở cửa phiên 06/10/2026.")
    assert lc.cau_da_ghi(dong(("HUY", "ACB", T2, "08:00:00"))[0]) == "Đã huỷ lệnh chờ của ACB."


# ── 6. Nến ───────────────────────────────────────────────────────────
def _khung(*ngay, mo: float = 20.0) -> pd.DataFrame:
    return pd.DataFrame({"time": pd.to_datetime(list(ngay)), "open": mo, "high": mo + 0.2, "low": mo - 0.2,
                         "close": mo, "volume": 1_000_000})


def test_nen_doi_sang_VND_va_KHONG_nhan_khoi_luong():
    (a,) = lc.nen_da_dong(_khung(T2), luc(T3))
    assert (a["ngay"], a["open"], a["high"], a["low"], a["volume"]) == (T2, 20_000, 20_200, 19_800, 1_000_000)


@pytest.mark.parametrize("gio,so_nen", [("15:29:00", 1), ("15:34:59", 1), ("15:35:00", 2)])
def test_nen_hom_nay_chi_nhan_khi_da_dong_tu_truoc_han_dem(gio, so_nen):
    # Khung có thể nằm trong đệm 300 giây: 15:34 còn có thể là khung tải lúc 15:29, khi nến chưa đóng.
    assert len(lc.nen_da_dong(_khung(T2, T3), luc(T3, gio))) == so_nen


def test_han_dem_khop_voi_dem_cua_load_stock_data():
    cay = ast.parse((GOC / "app.py").read_text(encoding="utf-8"))
    f = next(n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name == "load_stock_data")
    assert [ast.unparse(d) for d in f.decorator_list] == [f"st.cache_data(ttl={lc.DEM_GIA_GIAY})"]


# ── 7. Bảng hiện ─────────────────────────────────────────────────────
def test_ba_bang_va_bang_khong_khop():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"), ("MUA", "FPT", T2, "08:00:00"),
             ("MUA", "VCB", T5, "16:00:00"), ("MUA", "HPG", T2, "08:00:00"), ("HUY", "HPG", T2, "08:10:00"))
    ket = lc.dien_bien(d, {"ACB": CHUOI, "FPT": CHUOI, "VCB": CHUOI, "HPG": CHUOI})
    b = lc.cac_bang(ket, luc(T5, "17:00:00"))
    assert b["cho_khop"] == [{"Mã": "VCB", "Lệnh": "Mua", "Giờ ghi": "08/10/2026 16:00:00",
                              "Phiên khớp": "09/10/2026", "Tình trạng": "chờ mở cửa; còn huỷ được"}]
    assert b["dang_giu"] == [{"Mã": "FPT", "Phiên mua": "05/10/2026", "Giá mua": "20,050", "Ghi chú": ""}]
    assert b["da_ban"] == [{"Mã": "ACB", "Phiên mua": "05/10/2026", "Giá mua": "20,050",
                            "Phiên bán": "06/10/2026", "Giá bán": "20,450",
                            "Lãi ròng (sau phí)": "+1.54%"}]      # 400/20.050 = 1,995% - 0,46
    assert [(k["Mã"], k["Lệnh"], k["Lý do"]) for k in b["khong_khop"]] == [
        ("HPG", "Mua", "bạn đã huỷ trước giờ mở cửa")]


def test_thieu_gia_thi_NOI_va_khong_hien_so_nao():
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"))
    ket = lc.dien_bien(d, {"ACB": None})
    b = lc.cac_bang(ket, luc(T5))
    assert b["dang_giu"] == [] and b["da_ban"] == []
    assert [(h["Lệnh"], h["Tình trạng"]) for h in b["cho_khop"]] == [
        ("Mua", "chưa tải được giá, không biết đã khớp chưa"),
        ("Bán", "chưa tải được giá, không biết đã khớp chưa")]


def test_lenh_ban_cho_hien_ca_o_cho_khop_va_dang_giu():
    ket = lc.dien_bien(CHO_BAN_T3, {"ACB": [nen(TRUOC), nen(T2), mot_gia(T3, 18_600)]})
    b = lc.cac_bang(ket, luc(T3, "16:00:00"))
    assert [h["Lệnh"] for h in b["cho_khop"]] == ["Bán"] and "kịch sàn" in b["cho_khop"][0]["Tình trạng"]
    assert [h["Ghi chú"] for h in b["dang_giu"]] == ["đang chờ bán"]


def test_bang_dong_tho_dung_nhu_so():
    assert lc.bang_dong_tho(MUA_T2) == [{"Mã": "ACB", "Hành động": "Mua", "Giờ ghi": f"{T2}T08:00:00+07:00"}]


def test_cau_T2_noi_dung_su_that():
    assert "T+2" in lc.CAU_T2 and "T+1" in lc.CAU_T2 and "agent" in lc.CAU_T2
    assert "ẢO" in lc.CAU_LENH_AO


# ── 8. Cửa ghi và tab Sheets ─────────────────────────────────────────
@pytest.mark.parametrize("noi_dung", [
    "", "CHO_PHEP_GHI_LUA_CHON = false\n", 'CHO_PHEP_GHI_LUA_CHON = "true"\n', "CHO_PHEP_GHI_LUA_CHON = 1\n",
    "CHO_PHEP_GHI_LUA_CHON = tru\n", "[muc]\nCHO_PHEP_GHI_LUA_CHON = true\n",
])
def test_cua_ghi_DONG_khi_khoa_vang_sai_kieu_sai_cho_hay_file_hong(tmp_path, noi_dung):
    assert ss.cho_phep_ghi_lua_chon(_bat_khoa(tmp_path, noi_dung)) is False


def test_cua_ghi_DONG_khi_khong_co_file_hay_khong_doc_duoc(tmp_path):
    assert ss.cho_phep_ghi_lua_chon(tmp_path / "vang.toml") is False
    assert ss.cho_phep_ghi_lua_chon(tmp_path) is False                  # là thư mục


def test_cua_ghi_MO_dung_mot_cach_va_mac_dinh_doc_DUONG_SECRETS(tmp_path, monkeypatch):
    p = _bat_khoa(tmp_path)
    assert ss.cho_phep_ghi_lua_chon(p) is True
    monkeypatch.setattr(ss, "DUONG_SECRETS", p)
    assert ss.cho_phep_ghi_lua_chon() is True
    monkeypatch.setattr(ss, "DUONG_SECRETS", tmp_path / "vang.toml")
    assert ss.cho_phep_ghi_lua_chon() is False


def test_ham_ghi_TU_TU_CHOI_khi_cua_dong(tmp_path):
    kho = ss.InMemorySheet()
    with pytest.raises(ss.SheetError, match="CHO_PHEP_GHI_LUA_CHON"):
        ss.them_lua_chon(kho, MUA_T2[0], tmp_path / "vang.toml")
    assert kho.tabs == {}


def test_them_chi_them_dong_cu_giu_nguyen(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    d = dong(("MUA", "ACB", T2, "08:00:00"), ("HUY", "ACB", T2, "08:10:00"))
    ss.them_lua_chon(kho, d[0], khoa)
    truoc = kho.read_rows("lua_chon")
    ss.them_lua_chon(kho, d[1], khoa)
    assert kho.read_rows("lua_chon")[:2] == truoc and len(kho.read_rows("lua_chon")) == 3


def test_seq_khong_lon_hon_thi_khong_ghi(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    ss.them_lua_chon(kho, MUA_T2[0], khoa)
    with pytest.raises(ss.SheetError, match="seq"):
        ss.them_lua_chon(kho, MUA_T2[0], khoa)
    assert len(kho.tabs["lua_chon"]) == 2


def test_tieu_de_lech_thi_NO_ca_doc_lan_ghi(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    kho.tabs["lua_chon"] = [["seq", "symbol", "ghi_luc", "hanh_dong"]]
    with pytest.raises(ss.SheetSchemaError):
        ss.doc_lua_chon(kho)
    with pytest.raises(ss.SheetSchemaError):
        ss.them_lua_chon(kho, MUA_T2[0], khoa)
    assert len(kho.tabs["lua_chon"]) == 1


def test_push_va_pull_cua_so_agent_KHONG_cham_tab_lua_chon(tmp_path):
    kho, khoa = ss.InMemorySheet(), _bat_khoa(tmp_path)
    ss.them_lua_chon(kho, MUA_T2[0], khoa)
    truoc = kho.read_rows("lua_chon")
    so = pt.PaperTradingJournal(":memory:")
    so.record_decision("FPT", T2, {"final_score": 50}, False)
    ss.push(so.db, kho)
    moi = pt.PaperTradingJournal(":memory:")
    ss.pull(moi.db, kho)
    assert kho.read_rows("lua_chon") == truoc
    assert len(moi.decisions()) == 1 and moi.all_trades() == []


def test_vi_du_secrets_mac_dinh_DONG_bo_dau_thang_thi_MO(tmp_path):
    mau = (GOC / ".streamlit" / "secrets.toml.example").read_text(encoding="utf-8")
    assert ss.cho_phep_ghi_lua_chon(_bat_khoa(tmp_path, mau)) is False
    dong_khoa = "# CHO_PHEP_GHI_LUA_CHON = true"
    assert mau.count(dong_khoa) == 1
    assert ss.cho_phep_ghi_lua_chon(_bat_khoa(tmp_path, mau.replace(dong_khoa, dong_khoa[2:]))) is True


# ── 9. Cách ly (AST) ─────────────────────────────────────────────────
def _cay(duong):
    return ast.parse((GOC / duong).read_text(encoding="utf-8"))


def _file_ma_nguon():
    bo = {"tests", ".venv", ".git", "__pycache__", "node_modules"}
    return [p for p in duyet_repo.duyet(GOC, "*.py") if not set(p.relative_to(GOC).parts) & bo]


def _nhap(cay):
    ra = set()
    for n in ast.walk(cay):
        if isinstance(n, ast.Import):
            ra |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            ra.add((n.module or "").split(".")[0])
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value == "lua_chon_nguoi_dung":
            ra.add(n.value)                     # `importlib.import_module("...")`
    return ra


def _ten_goi(cay):
    return {getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(cay) if isinstance(n, ast.Call)}


def test_chi_app_nhap_module_luat():
    nguoi = {p.relative_to(GOC).as_posix() for p in _file_ma_nguon()
             if "lua_chon_nguoi_dung" in _nhap(ast.parse(p.read_text(encoding="utf-8")))}
    # BƯỚC 344: thêm `so_voi_agent.py` — bảng so đọc trạng thái lệnh của người dùng; chính nó cũng chỉ `app.py`
    # được nhập (gác ở `tests/test_so_voi_agent.py`), nên luật vẫn không tới đường giao dịch.
    # BƯỚC 346: thêm công cụ gửi bản tin Telegram (khối "Lệnh ảo của bạn", chỉ đọc).
    assert nguoi == {"app.py", "so_voi_agent.py", "tools/gui_ban_tin_telegram.py"}, nguoi


def test_chi_app_goi_ham_doc_ghi_tab_lua_chon():
    ten = {"doc_lua_chon", "them_lua_chon"}
    nguoi = {p.relative_to(GOC).as_posix() for p in _file_ma_nguon()
             if ten & _ten_goi(ast.parse(p.read_text(encoding="utf-8")))}
    # BƯỚC 346: `tools/doc_so_that.py` là đường ĐỌC của công cụ gửi bản tin (không ghi).
    assert nguoi == {"app.py", "tools/doc_so_that.py"}, nguoi
    ghi = {p.relative_to(GOC).as_posix() for p in _file_ma_nguon()
           if "them_lua_chon" in _ten_goi(ast.parse(p.read_text(encoding="utf-8")))}
    assert ghi == {"app.py"}, ghi


def test_trong_sheets_store_khong_ham_nao_khac_nhac_tab_lua_chon():
    cua_rieng = {"cho_phep_ghi_lua_chon", "doc_lua_chon", "them_lua_chon"}
    cay = _cay("sheets_store.py")
    ham = [n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef)]
    assert cua_rieng | {"push", "pull"} <= {n.name for n in ham}
    for f in ham:
        if f.name in cua_rieng:
            continue
        nhac = [x for n in ast.walk(f) for x in (getattr(n, "id", None), getattr(n, "attr", None),
                getattr(n, "value", None)) if isinstance(x, str) and "lua_chon" in x.lower()]
        assert not nhac, (f.name, nhac)


def test_module_luat_thuan_khong_dia_khong_mang_khong_dong_ho():
    cay = _cay("lua_chon_nguoi_dung.py")
    assert _nhap(cay) <= {"__future__", "threading", "dataclasses", "datetime", "typing", "data_quality",
                          "lich_giao_dich", "paper_trading", "san_giao_dich", "vn100_symbols"}, _nhap(cay)
    cam = {"open", "now", "today", "now_vn", "utcnow", "read_csv", "urlopen", "request", "write_text",
           "write_bytes", "unlink", "read_text", "load", "read_rows", "append_rows", "write_all", "sleep", "print"}
    assert not cam & _ten_goi(cay), sorted(cam & _ten_goi(cay))


def test_khop_qua_DUNG_ham_cua_so_lenh_khong_chep_luat():
    cay = _cay("lua_chon_nguoi_dung.py")
    assert {"fill_pending", "fill_closing", "net_return_pct"} <= _ten_goi(cay)
    assert not {"truot_gia", "dat_lenh", "khop_trong_nen", "khoa_bien", "_khoa_bien", "_khop_that",
                "_gia_ban_that", "lam_tron_bat_loi", "buoc_gia"} & _ten_goi(cay)
    ten = {n.id for n in ast.walk(cay) if isinstance(n, ast.Name)}
    assert not {"ROUND_TRIP_COST_PCT", "BROKER_FEE_PCT", "SELL_TAX_PCT", "EXCHANGE_FEE_PCT"} & ten


def test_co_lenh_SUY_tu_co_muc_tieu_cua_agent():
    gan = next(n for n in _cay("lua_chon_nguoi_dung.py").body if isinstance(n, ast.Assign)
               and ast.unparse(n.targets[0]) == "CO_LENH_PCT")
    assert ast.unparse(gan.value) == "round(CO_MUC_TIEU_PCT, 1)"
    assert lc.CO_LENH_PCT == 6.7


# ── 10. Tab của app: chạy CHÍNH các hàm trong `app.py` với `st` giả ──
class _St:
    def __init__(self, bam=()):
        self.bam, self.session_state = set(bam), {}
        self.chu, self.bang, self.nut, self.thu_tu, self.khoa_nut = [], [], [], [], {}
        self.xoa_dem = 0

    def button(self, nhan, key=None, **kw):
        self.nut.append(key)
        self.thu_tu.append(key)
        self.khoa_nut[key] = kw.get("disabled", False)
        return key in self.bam and not self.khoa_nut[key]

    def selectbox(self, nhan, chon, **kw):
        assert len(chon) == 71 and kw["index"] is None and kw["placeholder"] == "Chọn mã"
        return self.session_state[kw["key"]]

    def columns(self, n):
        return [self] * n

    def dataframe(self, df, **kw):
        self.bang.append(df.to_dict("records"))

    def spinner(self, *a):
        import contextlib
        return contextlib.nullcontext()

    def __getattr__(self, ten):
        if ten in ("markdown", "caption", "info", "warning", "error", "success"):
            def ghi(chu, *a, **k):
                self.chu.append((ten, str(chu)))
                self.thu_tu.append(str(chu))
            return ghi
        raise AttributeError(ten)


HAM_APP = ("_nen_lua_chon", "_ghi_lua_chon", "_khoi_ban_so_voi_agent")


CUOI_NGAY = "2026-10-02"           # ngày tín hiệu mới nhất của sổ agent giả


def _so_agent_dung_ngoai():
    return {"quyet_dinh": [{"seq": 1, "symbol": "AAA", "signal_date": CUOI_NGAY, "skip_reason": pt.LY_DO_VNI}]}


def _nen_vni():
    """50 phiên tới `CUOI_NGAY`: 49 phiên 1.700 rồi 1.600 -> MA50 = 1.698, dưới 5,8% (1.600/1.698 − 1)."""
    ngay = [(date(2026, 10, 2) - timedelta(days=49 - i)).isoformat() for i in range(50)]
    return {"D": pd.DataFrame({"time": ngay, "close": [1_700.0] * 49 + [1_600.0]})}, 1.0, None


CAU_DUNG_NGOAI = ("Agent đang đứng ngoài: ngày 02/10, VN-INDEX 1.600,00 thấp hơn MA50 5,8%. "
                  "Dưới MA50 thì agent không mở lệnh mới.")


def _chay_tab(st, kho, khi=None, gia=None, symbol="ACB", so_agent=_so_agent_dung_ngoai, nen_vni=_nen_vni):
    """Exec ba hàm của `app.py`; trả danh sách lượt tải giá."""
    cay = _cay("app.py")
    than = [n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name in HAM_APP]
    assert len(than) == len(HAM_APP)
    da_tai = []

    def load_stock_data(ma, tu, den, san="HOSE"):
        da_tai.append((ma, tu, den))
        df = (gia or {}).get(ma)
        return df, "OK" if df is not None else "FAILED", []

    class _Doc:
        def __call__(self):
            return None if kho is None else ss.doc_lua_chon(kho)

        def clear(self):
            st.xoa_dem += 1

    khi = khi or luc(T2)

    class _Gss:
        @staticmethod
        def get_backend():
            return kho

    ns = {"st": st, "pd": pd, "load_stock_data": load_stock_data, "end_str": khi.date().isoformat(),
          "now_vn": lambda: khi, "_gss_doc": _Gss, "_doc_lua_chon": _Doc(),
          # BƯỚC 344: bảng so có gác riêng ở `tests/test_so_voi_agent.py`
          "_khoi_so_voi_agent": lambda dong: None,
          # BƯỚC 345: sổ agent và nến VN-Index giả; `end_date` là đối số trang đã dùng để tải VN-Index
          "symbol": symbol, "end_date": (moc_trang := object()), "_doc_so_ban_tin": so_agent}

    def _nen_ba_khung(ma, san, bay_gio):
        assert (ma, san) == ("VNINDEX", "HOSE") and bay_gio is moc_trang        # đúng lượt tải trang đã làm
        return nen_vni()

    ns["_nen_ba_khung"] = _nen_ba_khung
    exec(compile(ast.Module(body=than, type_ignores=[]), "app.py", "exec"), ns)
    ns["_khoi_ban_so_voi_agent"]()
    return da_tai


@pytest.fixture
def khoa_mo(tmp_path, monkeypatch):
    monkeypatch.setattr(ss, "DUONG_SECRETS", _bat_khoa(tmp_path))


@pytest.fixture
def khoa_dong(tmp_path, monkeypatch):
    monkeypatch.setattr(ss, "DUONG_SECRETS", tmp_path / "vang.toml")


def _kho_co(*hang) -> ss.InMemorySheet:
    kho = ss.InMemorySheet()
    kho.tabs["lua_chon"] = [list(ss.LUA_CHON_COLS)] + [
        [str(d[c]) for c in ss.LUA_CHON_COLS] for d in dong(*hang)]
    return kho


def test_app_cua_dong_thi_khong_co_nut_ghi(khoa_dong):
    st = _St(bam={"lua_chon_MUA"})
    kho = ss.InMemorySheet()
    _chay_tab(st, kho)
    assert st.nut == ["lua_chon_tai_gia"] and kho.tabs == {}
    assert ("caption", lc.CAU_CHI_XEM) in st.chu and ("caption", lc.CAU_T2) in st.chu
    assert ("caption", lc.CAU_LENH_AO) in st.chu


def test_app_bam_mua_ghi_mot_dong_khong_tai_gia(khoa_mo):
    st = _St(bam={"lua_chon_MUA"})
    kho = ss.InMemorySheet()
    assert _chay_tab(st, kho) == []
    assert kho.tabs["lua_chon"][1:] == [["1", f"{T2}T08:00:00+07:00", "ACB", "MUA"]]
    assert st.xoa_dem == 1                                  # ghi xong thì bỏ bản đệm, không hiện sổ cũ
    assert ("success", "Đã ghi lệnh mua ảo ACB; khớp khi mở cửa phiên 05/10/2026.") in st.chu


def test_app_chua_bam_tai_gia_thi_hien_dong_tho_va_KHONG_tai(khoa_dong):
    st = _St()
    assert _chay_tab(st, _kho_co(("MUA", "ACB", T2, "08:00:00")), luc(T5)) == []
    assert ("info", lc.CAU_CHUA_TAI_GIA) in st.chu
    assert st.bang == [[{"Mã": "ACB", "Hành động": "Mua", "Giờ ghi": f"{T2}T08:00:00+07:00"}]]


def test_app_ban_khi_chua_bam_tai_gia_thi_doi_bam(khoa_mo):
    st = _St(bam={"lua_chon_BAN"})
    kho = _kho_co(("MUA", "ACB", T2, "08:00:00"))
    assert _chay_tab(st, kho, luc(T5)) == []
    assert len(kho.tabs["lua_chon"]) == 2
    assert any(t == "error" and "Tải giá" in c for t, c in st.chu)


def test_app_bam_tai_gia_chi_tai_ma_trong_so_va_hien_bang(khoa_dong):
    st = _St(bam={"lua_chon_tai_gia"})
    kho = _kho_co(("MUA", "ACB", T2, "08:00:00"))
    da_tai = _chay_tab(st, kho, luc(T5), {"ACB": _khung(TRUOC, T2)})
    assert set(da_tai) == {("ACB", "2026-08-06", T5)} and st.session_state["lua_chon_co_gia"] is True
    assert st.bang == [[{"Mã": "ACB", "Phiên mua": "05/10/2026", "Giá mua": "20,050", "Ghi chú": ""}]]
    assert ("caption", "Không có lệnh nào chờ khớp.") in st.chu


def test_app_tai_gia_hong_thi_noi_ra(khoa_dong):
    st = _St(bam={"lua_chon_tai_gia"})
    _chay_tab(st, _kho_co(("MUA", "ACB", T2, "08:00:00")), luc(T5), {})
    assert any(t == "warning" and "Chưa tải được giá: ACB" in c for t, c in st.chu)
    assert st.bang == [[{"Mã": "ACB", "Lệnh": "Mua", "Giờ ghi": "05/10/2026 08:00:00",
                         "Phiên khớp": "05/10/2026",
                         "Tình trạng": "chưa tải được giá, không biết đã khớp chưa"}]]


def test_app_so_rong_va_kho_chua_cau_hinh(khoa_mo):
    st = _St()
    _chay_tab(st, ss.InMemorySheet())
    assert ("info", "Chưa có lệnh ảo nào.") in st.chu
    st = _St(bam={"lua_chon_MUA"})
    _chay_tab(st, None)
    assert ("error", "Kho ngoài (Google Sheets) chưa cấu hình nên không ghi được.") in st.chu
    assert any(t == "info" and "chưa cấu hình" in c for t, c in st.chu)


# ── 11. Dòng "agent đứng ngoài" và ô "Mã" theo mã đang xem (BƯỚC 345) ──
def _no():
    raise RuntimeError("mất mạng")


@pytest.mark.parametrize("kho", ["rong", "chua_cau_hinh", "co_lenh"])
def test_app_dong_agent_hien_CA_khi_chua_co_lenh_nao_va_dung_cho(khoa_mo, kho):
    st = _St()
    _chay_tab(st, {"rong": ss.InMemorySheet(), "chua_cau_hinh": None,
                   "co_lenh": _kho_co(("MUA", "ACB", T2, "08:00:00"))}[kho])
    assert [(t, c) for t, c in st.chu if c.startswith("Agent")] == [("info", CAU_DUNG_NGOAI)]       # đúng MỘT dòng
    i = st.thu_tu.index(CAU_DUNG_NGOAI)
    assert st.thu_tu[i - 2:i] == [lc.CAU_LENH_AO, lc.CAU_T2] and st.thu_tu[i + 1] == "lua_chon_tai_gia"


def test_trang_tai_VNINDEX_bang_DUNG_doi_so_cua_dong_agent_nen_khong_them_luot_mang():
    cay = _cay("app.py")
    goi = [ast.unparse(n) for n in ast.walk(cay) if isinstance(n, ast.Call)
           and ast.unparse(n.func) == "_ve_vnindex_khung"]
    assert goi == ["_ve_vnindex_khung(_khung_chon, end_date)"]
    f = next(n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name == "_ve_vnindex_khung")
    assert "_nen_ba_khung('VNINDEX', 'HOSE', bay_gio)" in ast.unparse(f)


def test_app_dong_agent_khong_doc_duoc_so_va_khong_tai_duoc_VNI(khoa_dong):
    cau = sv.CAU_KHONG_DOC_SO
    for so_agent in (lambda: None, _no, lambda: {"quyet_dinh": []}):
        st = _St()
        _chay_tab(st, ss.InMemorySheet(), so_agent=so_agent)
        assert ("info", cau) in st.chu, st.chu
        assert ("info", "Chưa có lệnh ảo nào.") in st.chu          # phần còn lại của tab vẫn chạy
    st = _St()
    _chay_tab(st, ss.InMemorySheet(), nen_vni=lambda: (None, 1.0, "không tải được"))
    assert ("info", "Agent đang đứng ngoài: ngày 02/10, VN-INDEX nằm dưới MA50. "
                    "Dưới MA50 thì agent không mở lệnh mới.") in st.chu


@pytest.mark.parametrize("symbol,o", [("ACB", "ACB"), ("BSR", "BSR"), ("VNINDEX", None), ("", None)])
def test_app_o_Ma_theo_ma_dang_xem(khoa_mo, symbol, o):
    st = _St()
    _chay_tab(st, ss.InMemorySheet(), symbol=symbol)
    assert st.session_state["lua_chon_ma"] == o
    nut = {k: v for k, v in st.khoa_nut.items() if k != "lua_chon_tai_gia"}
    assert nut == {f"lua_chon_{h}": o is None for h in lc.HANH_DONG}


def test_app_ma_ngoai_71_bam_nut_khong_ghi(khoa_mo):
    st, kho = _St(bam={"lua_chon_MUA"}), ss.InMemorySheet()
    _chay_tab(st, kho, symbol="VNINDEX")
    assert kho.tabs == {} and not [t for t, _ in st.chu if t in ("success", "error")]


def test_app_chon_ma_khac_thi_giu_toi_khi_ma_dang_xem_doi(khoa_mo):
    st, kho = _St(), ss.InMemorySheet()
    _chay_tab(st, kho)
    st.session_state["lua_chon_ma"] = "FPT"                 # người dùng chọn trong ô
    st.bam = {"lua_chon_MUA"}
    _chay_tab(st, kho)                                      # bấm nút: không đặt lại, ghi đúng mã đã chọn
    assert st.session_state["lua_chon_ma"] == "FPT"
    assert [h[2] for h in kho.tabs["lua_chon"][1:]] == ["FPT"]
    st.bam = set()
    _chay_tab(st, kho, symbol="HPG")                        # đổi mã đang xem: theo mã mới
    assert st.session_state["lua_chon_ma"] == "HPG"
    _chay_tab(st, kho)                                      # quay lại ACB: ACB, không phải lựa chọn cũ
    assert st.session_state["lua_chon_ma"] == "ACB"


def test_app_luot_khong_ve_o_lam_mat_gia_tri_thi_dat_lai_theo_ma_dang_xem(khoa_mo):
    st = _St()
    _chay_tab(st, ss.InMemorySheet())
    del st.session_state["lua_chon_ma"]                     # Streamlit bỏ trạng thái của ô không được vẽ
    _chay_tab(st, ss.InMemorySheet())
    assert st.session_state["lua_chon_ma"] == "ACB"


_KICH_BAN = """
import ast, pathlib
import pandas as pd
import streamlit as st
import sheets_store as ss
from datetime import datetime

cay = ast.parse(pathlib.Path({app!r}).read_text(encoding="utf-8"))
than = [n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name in {ham!r}]


class _Gss:
    @staticmethod
    def get_backend():
        return st.session_state["kho"]


class _Doc:
    def __call__(self):
        return ss.doc_lua_chon(st.session_state["kho"])

    def clear(self):
        pass


st.session_state.setdefault("kho", ss.InMemorySheet())
khi = datetime.fromisoformat({khi!r})
ns = {{"st": st, "pd": pd, "end_str": khi.date().isoformat(), "end_date": khi, "now_vn": lambda: khi,
      "symbol": st.session_state.get("ma_xem", "ACB"), "_gss_doc": _Gss, "_doc_lua_chon": _Doc(),
      "load_stock_data": lambda *a: (None, "FAILED", []), "_khoi_so_voi_agent": lambda dong: None,
      "_doc_so_ban_tin": lambda: None, "_nen_ba_khung": lambda *a: (None, 1.0, "không tải")}}
exec(compile(ast.Module(body=than, type_ignores=[]), "app.py", "exec"), ns)
ns["_khoi_ban_so_voi_agent"]()
"""


def test_STREAMLIT_THAT_o_Ma_giu_lua_chon_qua_nut_bam_va_theo_ma_dang_xem(khoa_mo):
    """`st` giả không biết Streamlit giữ hay bỏ trạng thái của một ô; phép này chạy widget THẬT."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_string(_KICH_BAN.format(app=str(GOC / "app.py"), ham=HAM_APP, khi=f"{T2}T08:00:00+07:00"),
                             default_timeout=60)

    def nut():
        return {b.key: b.disabled for b in at.button if b.key != "lua_chon_tai_gia"}

    at.run()
    assert not at.exception and at.selectbox[0].value == "ACB"
    at.selectbox[0].select("FPT").run()
    assert at.selectbox[0].value == "FPT"
    at.button(key="lua_chon_MUA").click().run()
    assert at.selectbox[0].value == "FPT"
    assert [h[2] for h in at.session_state["kho"].tabs["lua_chon"][1:]] == ["FPT"]
    at.session_state["ma_xem"] = "HPG"
    at.run()
    assert at.selectbox[0].value == "HPG" and not any(nut().values())
    at.session_state["ma_xem"] = "VNINDEX"
    at.run()
    assert at.selectbox[0].value is None and at.selectbox[0].placeholder == "Chọn mã"
    assert all(nut().values()) and len(nut()) == 3
    at.selectbox[0].select("ACB").run()
    assert at.selectbox[0].value == "ACB" and not any(nut().values())
    assert not at.exception and [w.value for w in at.warning] == []


def test_tab_dung_CUOI_va_goi_dung_ham():
    cay = _cay("app.py")
    tabs = next(n for n in ast.walk(cay) if isinstance(n, ast.Assign)
                and isinstance(n.value, ast.Call) and ast.unparse(n.value.func) == "st.tabs")
    assert tabs.targets[0].elts[-1].id == "t_ban_so"
    assert tabs.value.args[0].elts[-1].value == "🆚 Bạn so với agent"
    khoi = [n for n in ast.walk(cay) if isinstance(n, ast.With)
            and ast.unparse(n.items[0].context_expr) == "t_ban_so"]
    assert [ast.unparse(s) for s in khoi[0].body] == ["_khoi_ban_so_voi_agent()"]


def test_app_doc_qua_backend_CHI_DOC_va_nut_doc_lai_so_xoa_dem():
    cay = _cay("app.py")
    f = {n.name: n for n in cay.body if isinstance(n, ast.FunctionDef)}
    assert "backend_doc_chung" in _ten_goi(f["_doc_lua_chon"])
    assert "get_backend" not in _ten_goi(f["_doc_lua_chon"])
    assert "_doc_lua_chon.clear()" in ast.unparse(f["_lam_moi_so"])
