"""Gác `lich_su_kien` — ngày giao dịch không hưởng quyền (BƯỚC 339 và 340) và cổ phiếu mới về sàn
(BƯỚC 342), CHỈ ĐỂ HIỆN, mốc D1.

Không mạng: `requests.get` và `http` đều được thay. Dòng mẫu là dòng THẬT đọc từ VNDirect
ngày 22/12/2026. Năm tầng: (1) phân tích và chữ hiện, (2) gọi mạng và thử lại, (3) dây nối ở
`app.py` chạy thật qua `st.cache_data`, (4) khối của cả rổ trong bản tin (BƯỚC 340; phần nối vào
bản tin gác ở `tests/test_ban_tin_telegram.py`), (5) không đường nào khác nhập module (AST).
"""
from __future__ import annotations

import ast
import html
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import requests
import streamlit as st

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import duyet_repo  # noqa: E402
import lich_su_kien as lsk  # noqa: E402
from nguon_gia_cong_khai import USER_AGENT  # noqa: E402

assert Path(lsk.__file__).resolve() == GOC / "lich_su_kien.py"

HOM_NAY = "2026-12-22"

HCM = {"id": "126527.VN", "code": "HCM", "group": "investorRight", "type": "DIVIDEND",
       "newsId": 11007912.0, "typeDesc": "Cổ tức bằng tiền",
       "note": "Trả cổ tức năm 2026 (400 đ/cp)", "dividend": 400.0, "ratio": 4.0, "divYear": 2026.0,
       "disclosureDate": "2026-12-10", "effectiveDate": "2026-12-28", "expiredDate": "2027-01-20",
       "actualDate": "2027-01-20", "locale": "VN"}
PHAN_HOI_HCM = {"data": [HCM], "currentPage": 1, "size": 100, "totalElements": 1, "totalPages": 1}
BAF = {"id": "125965.VN", "code": "BAF", "group": "investorRight", "type": "ISSUE",
       "note": "Phát hành 40,536,100 cp cho CĐHH, giá 15000 đ/cp", "price": 15000.0, "ratio": 11.11,
       "disclosureDate": "2026-10-02", "effectiveDate": "2026-10-27", "locale": "VN"}
HDB_THUONG = {"id": "125933.VN", "code": "HDB", "type": "KINDDIV", "note": "Tỷ lệ 100:5", "ratio": 5.0,
              "effectiveDate": "2026-10-09", "locale": "VN"}
HDB_CO_PHIEU = {"id": "125934.VN", "code": "HDB", "type": "STOCKDIV",
                "note": "Trả cổ tức năm 2025, tỷ lệ 100:25", "ratio": 25.0,
                "effectiveDate": "2026-10-09", "locale": "VN"}

CHU_HCM = ("📅 28/12/2026 (còn 4 phiên): ngày không hưởng quyền, cổ tức tiền 400 đ/cp. "
           "Giá sẽ giảm kỹ thuật vào ngày này.")
CHU_QUYEN = ("Giá tham chiếu có thể được điều chỉnh giảm: quyền mua chỉ điều chỉnh khi giá "
             "phát hành thấp hơn giá thị trường.")


def _dong(goc: dict, **doi) -> dict:
    moi = dict(goc, **doi)
    return {k: v for k, v in moi.items() if v is not ...}


def _chu(ma: str, cac_dong: list, hom_nay: str = HOM_NAY) -> str:
    kq = lsk.lay(ma, hom_nay, http=lambda _: {"data": cac_dong, "totalElements": len(cac_dong)})
    return lsk.dong_chu(ma, kq, hom_nay)


# ───────────────────────── phân tích và chữ hiện ─────────────────────────

def test_ca_HCM_that_ra_dung_cau_nguoi_dung_da_xem():
    kq = lsk.lay("HCM", HOM_NAY, http=lambda _: PHAN_HOI_HCM)
    assert kq == lsk.KetQua(lsk.CO, (lsk.SuKien("2026-12-28", "DIVIDEND", so_tien=400.0),))
    assert lsk.dong_chu("HCM", kq, HOM_NAY) == CHU_HCM


def test_su_kien_DUNG_HOM_NAY_van_con_va_noi_hom_nay():
    assert _chu("HCM", [HCM], "2026-12-28") == (
        "📅 Hôm nay (28/12/2026): ngày không hưởng quyền, cổ tức tiền 400 đ/cp. "
        "Giá giảm kỹ thuật trong hôm nay.")


def test_su_kien_DA_QUA_bi_bo_va_noi_chua_co_su_kien():
    kq = lsk.lay("HCM", "2026-12-29", http=lambda _: PHAN_HOI_HCM)
    assert kq == lsk.KetQua(lsk.KHONG_CO)
    assert lsk.dong_chu("HCM", kq, "2026-12-29") == (
        "📅 Chưa có sự kiện nào làm đổi giá (cổ tức, cổ phiếu thưởng, quyền mua) được công bố "
        "cho HCM (nguồn: VNDirect).")


@pytest.mark.parametrize("hom_nay, dau", [
    ("2026-10-20", "📅 27/10/2026 (còn 5 phiên)"),      # 21, 22, 23, 26, 27
    ("2026-10-27", "📅 Hôm nay (27/10/2026)"),
])
def test_chi_co_quyen_mua_thi_KHONG_hua_gia_giam(hom_nay, dau):
    assert _chu("BAF", [BAF], hom_nay) == (
        f"{dau}: ngày không hưởng quyền, quyền mua tỷ lệ 100:11.11, giá 15,000 đ/cp. {CHU_QUYEN}")


def test_quyen_mua_CUNG_NGAY_voi_co_tuc_tien_thi_dung_cau_gia_giam():
    chu = _chu("HCM", [_dong(BAF, code="HCM", effectiveDate="2026-12-28"), HCM])
    assert chu == ("📅 28/12/2026 (còn 4 phiên): ngày không hưởng quyền, cổ tức tiền 400 đ/cp + "
                   "quyền mua tỷ lệ 100:11.11, giá 15,000 đ/cp. Giá sẽ giảm kỹ thuật vào ngày này.")


def test_ca_HDB_hai_su_kien_mot_ngay_len_mot_dong_theo_thu_tu_loai():
    assert _chu("HDB", [HDB_THUONG, HDB_CO_PHIEU], "2026-10-02") == (
        "📅 09/10/2026 (còn 5 phiên): ngày không hưởng quyền, cổ tức cổ phiếu tỷ lệ 100:25 + "
        "cổ phiếu thưởng tỷ lệ 100:5. Giá sẽ giảm kỹ thuật vào ngày này.")


def test_hai_dot_co_tuc_cung_ngay_KHONG_cong_don():
    chu = _chu("HCM", [_dong(HCM, id="a", dividend=500.0), _dong(HCM, id="b", dividend=680.0)])
    assert "cổ tức tiền 500 đ/cp + cổ tức tiền 680 đ/cp." in chu
    assert "1,180" not in chu


def test_cac_ngay_sau_noi_tiep_gan_truoc_xa_sau():
    cac_dong = [_dong(HCM, id="c", effectiveDate="2027-03-03", dividend=500.0),
                _dong(HDB_THUONG, code="HCM", effectiveDate="2027-01-15", ratio=10.0),
                HCM]
    assert _chu("HCM", cac_dong) == (
        CHU_HCM + " Sau đó: 15/01/2027 (còn 17 phiên) — cổ phiếu thưởng tỷ lệ 100:10; "
        "03/03/2027 (còn 45 phiên) — cổ tức tiền 500 đ/cp.")


@pytest.mark.parametrize("ngay, dau", [
    ("2028-01-05", "📅 05/01/2028: ngày"),        # ngoài bảng lịch
    ("2027-01-02", "📅 02/01/2027: ngày"),        # thứ Bảy, không phải phiên
])
def test_lich_cua_repo_khong_noi_duoc_thi_KHONG_in_so_phien(ngay, dau):
    chu = _chu("HCM", [_dong(HCM, effectiveDate=ngay)])
    assert chu.startswith(dau) and "còn" not in chu


@pytest.mark.parametrize("goc, doi, mo_ta", [
    (HCM, {"dividend": ...}, "cổ tức tiền (nguồn chưa ghi số tiền)"),
    (HCM, {"dividend": 0.0}, "cổ tức tiền (nguồn chưa ghi số tiền)"),
    (HCM, {"dividend": 1234.5}, "cổ tức tiền 1,234.5 đ/cp"),
    (HDB_CO_PHIEU, {"ratio": None}, "cổ tức cổ phiếu (nguồn chưa ghi tỷ lệ)"),
    (HDB_CO_PHIEU, {"ratio": 17.96}, "cổ tức cổ phiếu tỷ lệ 100:17.96"),
    (HDB_THUONG, {"ratio": ...}, "cổ phiếu thưởng (nguồn chưa ghi tỷ lệ)"),
    (BAF, {"ratio": ...}, "quyền mua (nguồn chưa ghi tỷ lệ), giá 15,000 đ/cp"),
    (BAF, {"price": ...}, "quyền mua tỷ lệ 100:11.11 (nguồn chưa ghi giá)"),
    (BAF, {"price": ..., "ratio": ...}, "quyền mua (nguồn chưa ghi tỷ lệ và giá)"),
])
def test_thieu_so_thi_NOI_thieu_khong_bia(goc, doi, mo_ta):
    chu = _chu(goc["code"], [_dong(goc, **doi)], "2026-10-02")
    assert f"ngày không hưởng quyền, {mo_ta}. " in chu


def test_loai_khong_lam_gia_doi_bi_bo_ke_ca_khi_thieu_ngay():
    hop = _dong(HCM, type="meetingRight", effectiveDate=...)
    niem_yet = _dong(HCM, type="LISTED")
    assert lsk.phan_tich({"data": [hop, niem_yet]}, "HCM", HOM_NAY) == ()


PHAN_HOI_HONG = {
    "khong_phai_dict": [HCM],
    "thieu_data": {"totalElements": 1},
    "data_khong_phai_list": {"data": {"0": HCM}},
    "dong_khong_phai_dict": {"data": ["HCM"]},
    "ma_khac": {"data": [_dong(HCM, code="SSI")]},
    "thieu_ma": {"data": [_dong(HCM, code=...)]},
    "thieu_loai": {"data": [_dong(HCM, type=...)]},
    "thieu_ngay": {"data": [_dong(HCM, effectiveDate=...)]},
    "ngay_sai_thang": {"data": [_dong(HCM, effectiveDate="2026-13-01")]},
    "ngay_kieu_viet": {"data": [_dong(HCM, effectiveDate="28/12/2026")]},
    "ngay_kem_gio": {"data": [_dong(HCM, effectiveDate="2026-12-28T00:00:00")]},
    "ngay_dang_tuan": {"data": [_dong(HCM, effectiveDate="2026-W53-1")]},
    "so_tien_la_chu": {"data": [_dong(HCM, dividend="400")]},
    "so_tien_am": {"data": [_dong(HCM, dividend=-400.0)]},
    "so_tien_dung_sai": {"data": [_dong(HCM, dividend=True)]},
    "so_tien_nan": {"data": [_dong(HCM, dividend=float("nan"))]},
    "bi_cat_bot": {"data": [HCM], "totalElements": 2},
    "mot_dong_hong_giua_cac_dong_tot": {"data": [HCM, _dong(HCM, effectiveDate=...), HCM]},
}


@pytest.mark.parametrize("ten", sorted(PHAN_HOI_HONG))
def test_mot_dong_khong_doc_duoc_lam_CA_dong_chu_thanh_loi(ten):
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay("HCM", HOM_NAY, http=lambda _: PHAN_HOI_HONG[ten])
    chu = lsk.dong_chu("HCM", lsk.ket_qua_loi(e.value), HOM_NAY)
    assert chu == ("📅 Chưa đọc được lịch sự kiện của HCM từ VNDirect: "
                   "phản hồi không đúng dạng.")


def test_ngoai_le_la_hien_ten_lop_khong_hien_thong_diep():
    kq = lsk.ket_qua_loi(ImportError("No module named 'requests' at C:/bi/mat"))
    assert kq == lsk.KetQua(lsk.LOI, ly_do="ImportError")


# ───────────────────────── gọi mạng và thử lại ─────────────────────────

def _phan_hoi(status=200, du_lieu=PHAN_HOI_HCM):
    def json():
        if isinstance(du_lieu, Exception):
            raise du_lieu
        return du_lieu
    return SimpleNamespace(status_code=status, json=json)


def _mang(monkeypatch, *ket_qua):
    goi, nghi = [], []
    hang = list(ket_qua)

    def get(url, **kw):
        goi.append((url, kw))
        x = hang.pop(0)
        if isinstance(x, Exception):
            raise x
        return x

    monkeypatch.setattr(requests, "get", get)
    return goi, nghi


def test_goi_dung_diem_cuoi_tham_so_va_User_Agent(monkeypatch):
    goi, nghi = _mang(monkeypatch, _phan_hoi())
    assert lsk.lay("HCM", HOM_NAY, ngu=nghi.append).trang_thai == lsk.CO
    (url, kw), = goi
    assert url == "https://api-finfo.vndirect.com.vn/v4/events"
    assert kw["params"] == {
        "q": "locale:VN~code:HCM~type:DIVIDEND,STOCKDIV,KINDDIV,ISSUE~effectiveDate:gte:2026-12-22",
        "sort": "effectiveDate:asc", "size": 100}
    assert kw["headers"] == {"User-Agent": USER_AGENT, "Accept": "*/*"}
    assert kw["timeout"] == 4
    assert nghi == []


def test_so_lan_thu_nghi_va_thoi_gian_dem_dung_quyet_dinh():
    assert (lsk.TIMEOUT_GIAY, lsk.SO_LAN_THU, lsk.NGHI_GIUA_LAN_THU_GIAY) == (4, 2, 0.5)
    assert (lsk.TTL_DUOC_GIAY, lsk.TTL_LOI_GIAY) == (3600, 300)


@pytest.mark.parametrize("hong, ly_do", [
    (requests.exceptions.ConnectTimeout(), "ConnectTimeout sau 2 lần thử"),
    (requests.exceptions.ReadTimeout(), "ReadTimeout sau 2 lần thử"),
    (_phan_hoi(503), "HTTP 503 sau 2 lần thử"),
    (_phan_hoi(500), "HTTP 500 sau 2 lần thử"),
    (_phan_hoi(429), "HTTP 429 sau 2 lần thử"),
])
def test_loi_tam_thi_thu_dung_hai_lan(monkeypatch, hong, ly_do):
    goi, nghi = _mang(monkeypatch, hong, hong)
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay("HCM", HOM_NAY, ngu=nghi.append)
    assert str(e.value) == ly_do
    assert (len(goi), nghi) == (2, [0.5])


def test_hong_lan_dau_duoc_lan_hai(monkeypatch):
    goi, nghi = _mang(monkeypatch, requests.exceptions.ConnectionError(), _phan_hoi())
    assert lsk.lay("HCM", HOM_NAY, ngu=nghi.append).trang_thai == lsk.CO
    assert (len(goi), nghi) == (2, [0.5])


@pytest.mark.parametrize("hong, ly_do", [
    (_phan_hoi(404), "HTTP 404"),
    (_phan_hoi(406), "HTTP 406"),
    (_phan_hoi(200, ValueError("không phải JSON")), "phản hồi không đúng dạng"),
])
def test_loi_khong_tam_thi_KHONG_thu_lai(monkeypatch, hong, ly_do):
    goi, nghi = _mang(monkeypatch, hong)
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay("HCM", HOM_NAY, ngu=nghi.append)
    assert str(e.value) == ly_do
    assert (len(goi), nghi) == (1, [])


@pytest.mark.parametrize("ma", ["", "AC", "acb", "ACB~type:x", "ACB,SSI", "ACB\n", "ABCDEFGHIJK", "A B"])
def test_ma_sai_dang_thi_KHONG_goi_mang(ma):
    def cam(_):
        raise AssertionError("không được gọi mạng")
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay(ma, HOM_NAY, http=cam)
    assert str(e.value) == "mã không đúng dạng"


# ───────────────────────── dây nối ở app.py ─────────────────────────

def _cay_app():
    return ast.parse((GOC / "app.py").read_text(encoding="utf-8"))


def _ham_app(ten: str) -> ast.FunctionDef:
    return next(n for n in _cay_app().body if isinstance(n, ast.FunctionDef) and n.name == ten)


def _chay_cau_lenh(cau_lenh: list, moi_truong: dict) -> dict:
    exec(compile(ast.Module(body=cau_lenh, type_ignores=[]), str(GOC / "app.py"), "exec"), moi_truong)
    return moi_truong


def _hai_lop_dem(lay):
    """Hai hàm đệm THẬT của app.py, chạy với `st.cache_data` thật và nguồn giả."""
    gia = SimpleNamespace(lay=lay, ket_qua_loi=lsk.ket_qua_loi,
                          TTL_DUOC_GIAY=lsk.TTL_DUOC_GIAY, TTL_LOI_GIAY=lsk.TTL_LOI_GIAY)
    mt = _chay_cau_lenh([_ham_app("_su_kien_doc_duoc"), _ham_app("_su_kien_cua_ma")],
                        {"st": st, "_lsk": gia})
    mt["_su_kien_doc_duoc"].clear()
    mt["_su_kien_cua_ma"].clear()
    return mt


def test_hai_lop_dem_dung_dung_hai_TTL_cua_module():
    assert [ast.unparse(d) for d in _ham_app("_su_kien_doc_duoc").decorator_list] == [
        "st.cache_data(ttl=_lsk.TTL_DUOC_GIAY, show_spinner=False)"]
    assert [ast.unparse(d) for d in _ham_app("_su_kien_cua_ma").decorator_list] == [
        "st.cache_data(ttl=_lsk.TTL_LOI_GIAY, show_spinner=False)"]


def test_doc_duoc_thi_lop_TRONG_giu_loi_thi_KHONG():
    goi = []

    def lay(ma, hom_nay):
        goi.append((ma, hom_nay))
        if ma == "HONG":
            raise lsk.LichSuKienLoi("HTTP 503 sau 2 lần thử")
        return lsk.KetQua(lsk.KHONG_CO)

    mt = _hai_lop_dem(lay)
    doc = mt["_su_kien_cua_ma"]
    assert doc("HCM", HOM_NAY).trang_thai == lsk.KHONG_CO
    assert doc("HONG", HOM_NAY) == lsk.KetQua(lsk.LOI, ly_do="HTTP 503 sau 2 lần thử")
    doc("HCM", HOM_NAY), doc("HONG", HOM_NAY)
    assert len(goi) == 2, "trong hạn đệm không được gọi mạng lại, kể cả khi lỗi"

    doc.clear()                      # lớp ngoài hết hạn
    doc("HCM", HOM_NAY), doc("HONG", HOM_NAY)
    assert [m for m, _ in goi] == ["HCM", "HONG", "HONG"]

    doc("HCM", "2026-12-23")         # sang ngày mới thì đọc lại
    assert goi[-1] == ("HCM", "2026-12-23")


def _khoi_ve():
    """Ba câu lệnh vẽ dòng sự kiện trong `with col_chart:` của app.py."""
    khoi = next(n for n in _cay_app().body if isinstance(n, ast.With)
                and ast.unparse(n.items[0].context_expr) == "col_chart")
    dau = next(i for i, s in enumerate(khoi.body)
               if isinstance(s, ast.Assign) and ast.unparse(s.targets[0]) == "_hom_nay_sk")
    return khoi.body, dau


def test_dong_su_kien_nam_giua_the_ma_va_nut_khung():
    than, dau = _khoi_ve()
    the_ma = than[dau - 1]
    assert "sym-r" in ast.unparse(the_ma)
    assert "_su_kien_cua_ma(symbol, _hom_nay_sk)" in ast.unparse(than[dau + 1])
    radio = next(i for i, s in enumerate(than) if "khung_thoi_gian_chon" in ast.unparse(s))
    assert dau + 2 < radio
    assert ast.unparse(than[dau]) == "_hom_nay_sk = now_vn().date().isoformat()"


def test_nguon_sap_thi_van_ve_duoc_dong_loi_va_chu_duoc_escape():
    than, dau = _khoi_ve()
    ve = []

    def lay(ma, hom_nay):
        raise lsk.LichSuKienLoi("<script>x</script>")

    mt = _hai_lop_dem(lay)
    gia_st = SimpleNamespace(markdown=lambda chu, **kw: ve.append((chu, kw)))
    _chay_cau_lenh(than[dau:dau + 3], {
        "st": gia_st, "_html": html, "symbol": "HCM",
        "now_vn": lambda: __import__("datetime").datetime(2026, 12, 22, 10, 0),
        "_su_kien_cua_ma": mt["_su_kien_cua_ma"],
        "_lsk": SimpleNamespace(dong_chu=lsk.dong_chu, NGUON=lsk.NGUON),
    })
    (chu, kw), = ve
    assert chu == ('<div class="su-kien" title="Nguồn: VNDirect">📅 Chưa đọc được lịch sự kiện của '
                   'HCM từ VNDirect: &lt;script&gt;x&lt;/script&gt;.</div>')
    assert kw == {"unsafe_allow_html": True}


# ───────────────────────── khối của cả rổ trong bản tin (BƯỚC 340) ─────────────────────────

RO = ("DHG", "HCM", "HDB", "BAF", "ACB")
NGAY_BT = "2026-12-22"          # 5 phiên sau: 23 · 24 · 25 · 28 · 29/12
DHG = {"code": "DHG", "type": "DIVIDEND", "dividend": 6000.0, "effectiveDate": "2026-12-24",
       "locale": "VN"}
DAU_KHOI = "📅 Ngày không hưởng quyền trong 5 phiên tới (5 mã theo dõi, nguồn: VNDirect):"
CHUA_CO_KHOI = ("📅 Trong 5 phiên tới, chưa có sự kiện làm đổi giá (cổ tức, cổ phiếu thưởng, quyền "
                "mua) được công bố cho mã nào trong 5 mã theo dõi (nguồn: VNDirect).")
LOI_KHOI = "📅 Chưa đọc được lịch sự kiện từ VNDirect: "
GIAM = "Giá sẽ giảm kỹ thuật vào ngày ghi ở mỗi dòng."
HON_HOP = ("Giá sẽ giảm kỹ thuật vào ngày ghi ở mỗi dòng; riêng dòng chỉ có quyền mua thì giá tham "
           "chiếu chỉ được điều chỉnh giảm khi giá phát hành thấp hơn giá thị trường.")


def _quyen(ma: str, ngay: str) -> dict:
    return _dong(BAF, code=ma, effectiveDate=ngay)


def _khoi(cac_dong: list, ngay: str = NGAY_BT, ro=RO, tong=None):
    du_lieu = {"data": cac_dong, "totalElements": len(cac_dong) if tong is None else tong}
    return lsk.khoi_ban_tin(ro, ngay, http=lambda _: du_lieu)


def test_khoi_co_su_kien_ra_dung_chu_va_khong_co_ly_do_loi():
    assert _khoi([DHG, HCM]) == ("\n".join([
        DAU_KHOI,
        "• 24/12 DHG: cổ tức tiền 6,000 đ/cp",
        "• 28/12 HCM: cổ tức tiền 400 đ/cp",
        GIAM]), "")


def test_khoi_hoi_MOT_luot_cho_ca_ro_dung_hai_dau_ngay():
    goi = []

    def http(tham_so):
        goi.append(tham_so)
        return {"data": [], "totalElements": 0}

    assert lsk.khoi_ban_tin(RO, NGAY_BT, http=http) == (CHUA_CO_KHOI, "")
    assert goi == [{
        "q": "locale:VN~code:DHG,HCM,HDB,BAF,ACB~type:DIVIDEND,STOCKDIV,KINDDIV,ISSUE"
             "~effectiveDate:gte:2026-12-23~effectiveDate:lte:2026-12-29",
        "sort": "effectiveDate:asc", "size": 100}]


def test_khoi_khong_co_http_thi_di_dung_requests_get_mot_lan(monkeypatch):
    goi, nghi = _mang(monkeypatch, _phan_hoi(200, {"data": [DHG], "totalElements": 1}))
    chu, ly_do = lsk.khoi_ban_tin(RO, NGAY_BT, ngu=nghi.append)
    assert "• 24/12 DHG" in chu and ly_do == "" and len(goi) == 1
    assert goi[0][1]["headers"]["User-Agent"] == USER_AGENT and goi[0][1]["timeout"] == 4


def test_khoi_chua_co_su_kien_noi_dung_so_ma_cua_ro():
    assert _khoi([]) == (CHUA_CO_KHOI, "")
    chu, _ = _khoi([], ro=("DHG", "HCM"))
    assert "cho mã nào trong 2 mã theo dõi" in chu
    chu, _ = _khoi([DHG], ro=("DHG", "HCM", "ACB"))
    assert "(3 mã theo dõi, nguồn: VNDirect)" in chu


@pytest.mark.parametrize("hong, ly_do", [
    (_phan_hoi(503), "HTTP 503 sau 2 lần thử"),
    (requests.exceptions.ReadTimeout(), "ReadTimeout sau 2 lần thử"),
])
def test_khoi_nguon_hong_thi_thu_hai_lan_roi_noi_chua_doc_duoc(monkeypatch, hong, ly_do):
    goi, nghi = _mang(monkeypatch, hong, hong)
    assert lsk.khoi_ban_tin(RO, NGAY_BT, ngu=nghi.append) == (f"{LOI_KHOI}{ly_do}.", ly_do)
    assert (len(goi), nghi) == (2, [0.5])


@pytest.mark.parametrize("cac_dong, tong", [
    ([DHG, HCM], 3),                                          # danh sách bị cắt
    ([DHG, _dong(HCM, code="SSI")], None),                    # mã không hỏi
    ([DHG, _dong(HCM, code=...)], None),
    ([DHG, _dong(HCM, code=["HCM"])], None),
    ([DHG, "HCM"], None),
    ([DHG, _dong(HCM, effectiveDate=...), HCM], None),        # một dòng hỏng giữa các dòng tốt
    ([DHG, _dong(HCM, dividend="400")], None),
    ([DHG, _dong(HCM, type=...)], None),
], ids=["bi_cat", "ma_la", "thieu_ma", "ma_la_list", "dong_la_chu", "thieu_ngay", "so_la_chu",
        "thieu_loai"])
def test_khoi_mot_dong_khong_doc_duoc_lam_CA_khoi_thanh_loi(cac_dong, tong):
    assert _khoi(cac_dong, tong=tong) == (f"{LOI_KHOI}phản hồi không đúng dạng.",
                                          "phản hồi không đúng dạng")


@pytest.mark.parametrize("ro", [(), ("DHG", "hcm"), ("DHG", "HCM,SSI")])
def test_khoi_ro_sai_dang_thi_KHONG_goi_mang(ro):
    def cam(_):
        raise AssertionError("không được gọi mạng")
    assert lsk.khoi_ban_tin(ro, NGAY_BT, http=cam) == (
        f"{LOI_KHOI}mã không đúng dạng.", "mã không đúng dạng")


def test_khoi_cua_so_la_5_phien_SAU_ngay_ban_tin():
    assert lsk.cac_phien_toi(NGAY_BT) == (
        "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-28", "2026-12-29")
    cac_dong = [_dong(HCM, code=ma, effectiveDate=ngay) for ma, ngay in
                [("DHG", "2026-12-22"), ("HCM", "2026-12-23"), ("HDB", "2026-12-29"),
                 ("BAF", "2026-12-30")]]
    chu, ly_do = _khoi(cac_dong)          # nguồn giả trả cả bốn: phía ta vẫn phải lọc
    assert ly_do == ""
    assert chu.splitlines()[1:-1] == ["• 23/12 HCM: cổ tức tiền 400 đ/cp",
                                      "• 29/12 HDB: cổ tức tiền 400 đ/cp"]


def test_khoi_chi_co_dong_ngoai_cua_so_thi_noi_chua_co():
    assert _khoi([_dong(HCM, effectiveDate="2026-12-30")]) == (CHUA_CO_KHOI, "")


def test_khoi_ngay_khong_phai_phien_trong_khoang_van_hien_khong_bi_bo():
    chu, _ = _khoi([_dong(HCM, effectiveDate="2026-12-26")])          # thứ Bảy
    assert chu.splitlines()[1] == "• 26/12 HCM: cổ tức tiền 400 đ/cp"


def test_khoi_hai_su_kien_cung_ma_cung_ngay_len_mot_dong_theo_thu_tu_loai():
    chu, _ = _khoi([_dong(HDB_THUONG, effectiveDate="2026-12-24"),
                    _dong(HDB_CO_PHIEU, effectiveDate="2026-12-24")])
    assert chu.splitlines() == [
        DAU_KHOI, "• 24/12 HDB: cổ tức cổ phiếu tỷ lệ 100:25 + cổ phiếu thưởng tỷ lệ 100:5", GIAM]


def test_khoi_xep_theo_ngay_roi_toi_ma_ke_ca_qua_nam_moi():
    cac_dong = [_dong(HCM, code=ma, effectiveDate=ngay) for ma, ngay in
                [("ACB", "2027-01-04"), ("HCM", "2026-12-29"), ("DHG", "2026-12-29"),
                 ("HDB", "2027-01-05"), ("BAF", "2027-01-06")]]
    chu, _ = _khoi(cac_dong, ngay="2026-12-28")
    assert [d.split(":")[0] for d in chu.splitlines()[1:-1]] == [
        "• 29/12 DHG", "• 29/12 HCM", "• 04/01 ACB", "• 05/01 HDB"]


@pytest.mark.parametrize("cac_dong, cau", [
    ([_quyen("BAF", "2026-12-24"), _quyen("ACB", "2026-12-28")], CHU_QUYEN),
    ([_quyen("BAF", "2026-12-24"), DHG], HON_HOP),
    ([DHG, _quyen("BAF", "2026-12-28")], HON_HOP),
    ([DHG, _quyen("DHG", "2026-12-24")], GIAM),          # một dòng vừa cổ tức vừa quyền mua
    ([DHG, HCM], GIAM),
], ids=["toan_quyen_mua", "quyen_mua_truoc", "quyen_mua_sau", "cung_mot_dong", "khong_quyen_mua"])
def test_khoi_cau_cuoi_theo_cac_dong_dang_hien(cac_dong, cau):
    chu, _ = _khoi(cac_dong)
    assert chu.splitlines()[-1] == cau


def test_khoi_lich_het_thi_NOI_lich_va_KHONG_hoi_nguon():
    def cam(_):
        raise AssertionError("không được gọi mạng")
    assert lsk.khoi_ban_tin(RO, "2027-12-30", http=cam) == (
        "📅 Chưa xác định được 5 phiên tới sau 30/12/2027 (bảng lịch giao dịch phủ tới "
        "31/12/2027), nên chưa tra ngày không hưởng quyền.",
        "bảng lịch giao dịch không đủ 5 phiên sau 2027-12-30")
    assert lsk.cac_phien_toi("2027-12-24")[-1] == "2027-12-31"      # vừa đủ thì vẫn tra
    assert _khoi([], ngay="2027-12-24") == (CHUA_CO_KHOI, "")


@pytest.mark.parametrize("loi, ly_do", [
    (RuntimeError("dòng một\n::error::hai"), "RuntimeError"),
    (KeyError("data"), "KeyError"),
    (lsk.LichSuKienLoi("dòng một\n::error::hai\r\nba"), "dòng một ::error::hai ba"),
])
def test_khoi_KHONG_NEM_va_ly_do_nam_tren_MOT_dong(loi, ly_do):
    def http(_):
        raise loi
    assert lsk.khoi_ban_tin(RO, NGAY_BT, http=http) == (f"{LOI_KHOI}{ly_do}.", ly_do)


def test_khoi_hong_o_cho_khac_nguon_cung_khong_nem(monkeypatch):
    def no(*a, **k):
        raise TypeError("lỗi trong phần dựng chữ")
    monkeypatch.setattr(lsk, "_chu_khoi", no)
    assert _khoi([DHG]) == (f"{LOI_KHOI}TypeError.", "TypeError")
    assert lsk.khoi_ban_tin(RO, "không phải ngày")[1] == "ValueError"


# ───────────────────────── cổ phiếu mới về sàn (BƯỚC 342) ─────────────────────────

def _niem_yet(ma: str, ngay: str, so) -> dict:
    return {"code": ma, "type": "LISTED", "typeDesc": "GD bổ sung", "numberOfShares": so,
            "effectiveDate": ngay, "locale": "VN"}


# Số và ngày là dòng THẬT đọc ngày 22/12/2026.
DXG_BA_DOT = [_niem_yet("DXG", "2026-12-28", so) for so in (390642.0, 2250000.0, 388824.0)]
PDR = _niem_yet("PDR", "2026-12-23", 18000000.0)
NVL = _niem_yet("NVL", "2027-01-04", 163658391.0)
PNJ_HAI_DOT = [_niem_yet("PNJ", "2027-01-06", so) for so in (1305599.0, 2623998.0)]
VHM_GIAM = _niem_yet("VHM", "2025-01-03", -246955484.0)      # giảm cổ phiếu, không phải cổ phiếu mới
CHU_DXG = "📦 28/12/2026 (còn 4 phiên): thêm 3,029,466 cp được giao dịch."
LOI_CP = "📦 Chưa đọc được lịch cổ phiếu mới về sàn của DXG từ VNDirect: "


def _nguon(cac_dong: list, tong=None):
    return lambda _: {"data": cac_dong, "totalElements": len(cac_dong) if tong is None else tong}


def _chu_cp(ma: str, cac_dong: list, hom_nay: str = HOM_NAY) -> str:
    return lsk.dong_cp_moi(ma, lsk.lay_cp_moi(ma, hom_nay, http=_nguon(cac_dong)), hom_nay)


def test_hang_so_cua_dong_cp_moi():
    assert (lsk.LOAI_CP_MOI, lsk.SO_PHIEN_CP_MOI_APP, lsk.SO_PHIEN_TOI) == ("LISTED", 20, 5)
    assert lsk.LOAI == ("DIVIDEND", "STOCKDIV", "KINDDIV", "ISSUE")


def test_ca_DXG_that_ba_dot_cong_lai_ra_dung_cau_nguoi_dung_da_xem():
    kq = lsk.lay_cp_moi("DXG", HOM_NAY, http=_nguon(DXG_BA_DOT))
    assert kq == lsk.KetQua(lsk.CO, (lsk.CoPhieuMoi("2026-12-28", 3029466.0),))
    assert lsk.dong_cp_moi("DXG", kq, HOM_NAY) == CHU_DXG


@pytest.mark.parametrize("ma, cac_dong, chu", [
    ("PDR", [PDR], "📦 23/12/2026 (còn 1 phiên): thêm 18,000,000 cp được giao dịch."),
    ("NVL", [NVL], "📦 04/01/2027 (còn 8 phiên): thêm 163,658,391 cp được giao dịch."),
    ("PNJ", PNJ_HAI_DOT, "📦 06/01/2027 (còn 10 phiên): thêm 3,929,597 cp được giao dịch."),
])
def test_cac_ma_that_khac(ma, cac_dong, chu):
    assert _chu_cp(ma, cac_dong) == chu


def test_yeu_cau_RIENG_chi_LISTED_chan_ca_hai_dau_ngay(monkeypatch):
    goi, nghi = _mang(monkeypatch, _phan_hoi(200, {"data": DXG_BA_DOT, "totalElements": 3}))
    assert lsk.lay_cp_moi("DXG", HOM_NAY, ngu=nghi.append).trang_thai == lsk.CO
    (url, kw), = goi
    assert url == "https://api-finfo.vndirect.com.vn/v4/events"
    assert kw["params"] == {
        "q": "locale:VN~code:DXG~type:LISTED~effectiveDate:gte:2026-12-22~effectiveDate:lte:2027-01-20",
        "sort": "effectiveDate:asc", "size": 100}
    assert kw["headers"] == {"User-Agent": USER_AGENT, "Accept": "*/*"}
    assert (kw["timeout"], nghi) == (4, [])


def test_20_phien_SAU_hom_nay_ket_thuc_o_20_01():
    phien = lsk.cac_phien_toi(HOM_NAY, lsk.SO_PHIEN_CP_MOI_APP)
    assert (len(phien), phien[0], phien[-1]) == (20, "2026-12-23", "2027-01-20")


@pytest.mark.parametrize("ngay, chu", [
    ("2026-12-21", ""),                                                       # đã qua
    ("2026-12-22", "📦 Hôm nay (22/12/2026): thêm 500 cp được giao dịch."),    # hôm nay tính
    ("2027-01-20", "📦 20/01/2027 (còn 20 phiên): thêm 500 cp được giao dịch."),
    ("2027-01-21", ""),                                                       # quá phiên thứ 20
])
def test_hai_bien_cua_cua_so(ngay, chu):
    assert _chu_cp("DXG", [_niem_yet("DXG", ngay, 500.0)]) == chu


def test_nhieu_ngay_len_mot_dong_gan_truoc_xa_sau():
    cac_dong = [_niem_yet("PDR", "2027-01-06", 3929597.0), _niem_yet("PDR", "2027-01-20", 7.0), PDR]
    assert _chu_cp("PDR", cac_dong) == (
        "📦 23/12/2026 (còn 1 phiên): thêm 18,000,000 cp được giao dịch. Sau đó: 06/01/2027 (còn 10 phiên) "
        "— thêm 3,929,597 cp; 20/01/2027 (còn 20 phiên) — thêm 7 cp.")


def test_ngay_khong_phai_phien_trong_cua_so_van_hien_khong_kem_so_phien():
    assert _chu_cp("DXG", [_niem_yet("DXG", "2026-12-26", 500.0)]) == (       # thứ Bảy
        "📦 26/12/2026: thêm 500 cp được giao dịch.")


def test_dong_am_VHM_that_KHONG_phai_co_phieu_moi():
    # Dòng thật ở ngày thật (bảng lịch của repo không phủ 01/2025 nên đi qua hàm phân tích thuần) ...
    assert lsk.phan_tich_cp_moi({"data": [VHM_GIAM]}, "VHM", "2025-01-02", "2025-02-07") == ()
    # ... và đúng số ấy đặt vào cửa sổ hôm nay, qua đường của app.
    kq = lsk.lay_cp_moi("VHM", HOM_NAY, http=_nguon([_dong(VHM_GIAM, effectiveDate="2026-12-23")]))
    assert kq == lsk.KetQua(lsk.KHONG_CO)
    assert lsk.dong_cp_moi("VHM", kq, HOM_NAY) == ""


def test_dong_am_bo_TRUOC_khi_cong_khong_tru_vao_dong_duong():
    am = _niem_yet("DXG", "2026-12-28", -3000000.0)
    assert _chu_cp("DXG", [*DXG_BA_DOT, am]) == CHU_DXG
    assert _chu_cp("DXG", [am, _niem_yet("DXG", "2026-12-28", 3000000.0)]) == (
        "📦 28/12/2026 (còn 4 phiên): thêm 3,000,000 cp được giao dịch.")


def test_loai_khac_bi_bo_du_thieu_ngay_va_so():
    khac = [_dong(HCM, code="DXG", effectiveDate=...), _dong(HCM, code="DXG", type="meetingRight")]
    assert _chu_cp("DXG", khac) == ""
    assert _chu_cp("DXG", khac + DXG_BA_DOT) == CHU_DXG


def test_khong_co_dot_nao_thi_KHONG_co_dong():
    assert _chu_cp("ACB", []) == ""


def _cp_hong(**doi) -> list:
    return [DXG_BA_DOT[0], _dong(DXG_BA_DOT[1], **doi)]


CP_HONG = {
    "thieu_so": _nguon(_cp_hong(numberOfShares=...)),
    "so_None": _nguon(_cp_hong(numberOfShares=None)),
    "so_0": _nguon(_cp_hong(numberOfShares=0)),
    "so_0_thuc": _nguon(_cp_hong(numberOfShares=0.0)),
    "so_la_chu": _nguon(_cp_hong(numberOfShares="2250000")),
    "so_dung_sai": _nguon(_cp_hong(numberOfShares=True)),
    "so_nan": _nguon(_cp_hong(numberOfShares=float("nan"))),
    "so_vo_cung": _nguon(_cp_hong(numberOfShares=float("inf"))),
    "so_am_vo_cung": _nguon(_cp_hong(numberOfShares=float("-inf"))),
    "thieu_ngay": _nguon(_cp_hong(effectiveDate=...)),
    "ngay_kieu_viet": _nguon(_cp_hong(effectiveDate="28/12/2026")),
    "thieu_loai": _nguon(_cp_hong(type=...)),
    "loai_la_so": _nguon(_cp_hong(type=1)),
    "ma_khac": _nguon(_cp_hong(code="SSI")),
    "thieu_ma": _nguon(_cp_hong(code=...)),
    "dong_la_chu": _nguon(["DXG"]),
    "bi_cat": _nguon(DXG_BA_DOT, tong=4),
    "thieu_data": lambda _: {"totalElements": 0},
}


@pytest.mark.parametrize("ten", sorted(CP_HONG))
def test_dong_khong_doc_duoc_thanh_LOI_khong_bao_gio_thanh_khong_co(ten):
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay_cp_moi("DXG", HOM_NAY, http=CP_HONG[ten])
    assert lsk.dong_cp_moi("DXG", lsk.ket_qua_loi(e.value), HOM_NAY) == LOI_CP + "phản hồi không đúng dạng."


def test_nguon_hong_thi_thu_hai_lan_roi_noi_chua_doc_duoc(monkeypatch):
    goi, nghi = _mang(monkeypatch, _phan_hoi(503), _phan_hoi(503))
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay_cp_moi("DXG", HOM_NAY, ngu=nghi.append)
    assert lsk.dong_cp_moi("DXG", lsk.ket_qua_loi(e.value), HOM_NAY) == LOI_CP + "HTTP 503 sau 2 lần thử."
    assert (len(goi), nghi) == (2, [0.5])


@pytest.mark.parametrize("ma", ["", "dxg", "DXG,SSI", "DXG~type:x"])
def test_cp_moi_ma_sai_dang_thi_KHONG_goi_mang(ma):
    def cam(_):
        raise AssertionError("không được gọi mạng")
    with pytest.raises(lsk.LichSuKienLoi) as e:
        lsk.lay_cp_moi(ma, HOM_NAY, http=cam)
    assert str(e.value) == "mã không đúng dạng"


def test_lich_khong_du_20_phien_thi_NOI_va_KHONG_hoi_nguon():
    def cam(_):
        raise AssertionError("không được gọi mạng")
    kq = lsk.lay_cp_moi("DXG", "2027-12-06", http=cam)
    assert kq == lsk.KetQua(lsk.HET_LICH)
    assert lsk.dong_cp_moi("DXG", kq, "2027-12-06") == (
        "📦 Chưa xác định được 20 phiên tới sau 06/12/2027 (bảng lịch giao dịch phủ tới 31/12/2027), nên "
        "chưa tra cổ phiếu mới về sàn.")
    assert lsk.lay_cp_moi("DXG", "2027-12-03", http=_nguon([])).trang_thai == lsk.KHONG_CO   # vừa đủ


# ── dây nối dòng 📦 ở app.py ──

def test_hai_lop_dem_cp_moi_dung_dung_hai_TTL():
    assert [ast.unparse(d) for d in _ham_app("_cp_moi_doc_duoc").decorator_list] == [
        "st.cache_data(ttl=_lsk.TTL_DUOC_GIAY, show_spinner=False)"]
    assert [ast.unparse(d) for d in _ham_app("_cp_moi_cua_ma").decorator_list] == [
        "st.cache_data(ttl=_lsk.TTL_LOI_GIAY, show_spinner=False)"]


def _hai_lop_dem_cp(lay_cp_moi):
    gia = SimpleNamespace(lay_cp_moi=lay_cp_moi, ket_qua_loi=lsk.ket_qua_loi,
                          TTL_DUOC_GIAY=lsk.TTL_DUOC_GIAY, TTL_LOI_GIAY=lsk.TTL_LOI_GIAY)
    mt = _chay_cau_lenh([_ham_app("_cp_moi_doc_duoc"), _ham_app("_cp_moi_cua_ma")], {"st": st, "_lsk": gia})
    mt["_cp_moi_doc_duoc"].clear()
    mt["_cp_moi_cua_ma"].clear()
    return mt


def test_cp_moi_doc_duoc_thi_lop_TRONG_giu_loi_thi_KHONG():
    goi = []

    def lay(ma, hom_nay):
        goi.append((ma, hom_nay))
        if ma == "HONG":
            raise lsk.LichSuKienLoi("HTTP 503 sau 2 lần thử")
        return lsk.KetQua(lsk.KHONG_CO)

    doc = _hai_lop_dem_cp(lay)["_cp_moi_cua_ma"]
    assert doc("DXG", HOM_NAY).trang_thai == lsk.KHONG_CO
    assert doc("HONG", HOM_NAY) == lsk.KetQua(lsk.LOI, ly_do="HTTP 503 sau 2 lần thử")
    doc("DXG", HOM_NAY), doc("HONG", HOM_NAY)
    assert len(goi) == 2
    doc.clear()                      # lớp ngoài hết hạn
    doc("DXG", HOM_NAY), doc("HONG", HOM_NAY)
    assert [m for m, _ in goi] == ["DXG", "HONG", "HONG"]


def _ve_hai_dong(kq_quyen, kq_cp) -> list:
    """Chạy NGUYÊN năm câu lệnh của `app.py` từ `_hom_nay_sk`: dòng 📅 rồi dòng 📦."""
    than, dau = _khoi_ve()
    radio = next(i for i, s in enumerate(than) if "khung_thoi_gian_chon" in ast.unparse(s))
    assert dau + 4 < radio and ast.unparse(than[dau + 4]).startswith("if _chu_cp_moi:")
    ve = []

    def doc(kq):
        def f(ma, hom_nay):
            assert (ma, hom_nay) == ("DXG", HOM_NAY)
            return kq
        return f

    _chay_cau_lenh(than[dau:dau + 5], {
        "st": SimpleNamespace(markdown=lambda chu, **kw: ve.append((chu, kw))), "_html": html,
        "symbol": "DXG", "now_vn": lambda: __import__("datetime").datetime(2026, 12, 22, 10, 0),
        "_su_kien_cua_ma": doc(kq_quyen), "_cp_moi_cua_ma": doc(kq_cp), "_lsk": lsk})
    assert all(kw == {"unsafe_allow_html": True} for _, kw in ve)
    return [chu for chu, _ in ve]


def _o(chu: str) -> str:
    return f'<div class="su-kien" title="Nguồn: VNDirect">{chu}</div>'


CHUA_CO_APP = ("📅 Chưa có sự kiện nào làm đổi giá (cổ tức, cổ phiếu thưởng, quyền mua) được công bố cho "
               "DXG (nguồn: VNDirect).")
CO_CP = lsk.KetQua(lsk.CO, (lsk.CoPhieuMoi("2026-12-28", 3029466.0),))


def test_app_ma_khong_co_gi_sap_ve_thi_KHONG_co_dong_cp_moi():
    assert _ve_hai_dong(lsk.KetQua(lsk.KHONG_CO), lsk.KetQua(lsk.KHONG_CO)) == [_o(CHUA_CO_APP)]


def test_app_dong_cp_moi_nam_DUOI_dong_quyen():
    assert _ve_hai_dong(lsk.KetQua(lsk.KHONG_CO), CO_CP) == [_o(CHUA_CO_APP), _o(CHU_DXG)]


def test_app_hai_dong_doc_lap_va_loi_duoc_escape():
    hong = lsk.KetQua(lsk.LOI, ly_do="<b>x</b>")
    loi_an_toan = "&lt;b&gt;x&lt;/b&gt;."
    assert _ve_hai_dong(lsk.KetQua(lsk.KHONG_CO), hong) == [_o(CHUA_CO_APP), _o(LOI_CP + loi_an_toan)]
    assert _ve_hai_dong(hong, CO_CP) == [
        _o("📅 Chưa đọc được lịch sự kiện của DXG từ VNDirect: " + loi_an_toan), _o(CHU_DXG)]


# ── khối 📦 trong bản tin ──

DAU_CP = "📦 Cổ phiếu mới được giao dịch trong 5 phiên tới (5 mã theo dõi, nguồn: VNDirect):"
CHUA_CO_CP = ("📦 Trong 5 phiên tới, chưa có đợt cổ phiếu mới nào được công bố cho 5 mã theo dõi "
              "(nguồn: VNDirect).")
LOI_KHOI_CP = "📦 Chưa đọc được lịch cổ phiếu mới về sàn từ VNDirect: "
RO_CP = ("PDR", "DXG", "NVL", "PNJ", "VHM")


def _khoi_cp(cac_dong: list, ngay: str = NGAY_BT, ro=RO_CP, tong=None):
    return lsk.khoi_cp_moi(ro, ngay, http=_nguon(cac_dong, tong))


def test_khoi_cp_moi_ra_dung_chu_va_cong_cac_dot():
    assert _khoi_cp([PDR, *DXG_BA_DOT, NVL, *PNJ_HAI_DOT]) == ("\n".join([
        DAU_CP,
        "• 23/12 PDR: thêm 18,000,000 cp",
        "• 28/12 DXG: thêm 3,029,466 cp"]), "")


def test_khoi_cp_moi_hoi_MOT_luot_rieng_dung_hai_dau_ngay():
    goi = []

    def http(tham_so):
        goi.append(tham_so)
        return {"data": [], "totalElements": 0}

    assert lsk.khoi_cp_moi(RO_CP, NGAY_BT, http=http) == (CHUA_CO_CP, "")
    assert goi == [{
        "q": "locale:VN~code:PDR,DXG,NVL,PNJ,VHM~type:LISTED"
             "~effectiveDate:gte:2026-12-23~effectiveDate:lte:2026-12-29",
        "sort": "effectiveDate:asc", "size": 100}]


def test_khoi_cp_moi_hai_bien_va_xep_theo_ngay_roi_ma_ke_ca_qua_nam_moi():
    cac_dong = [_niem_yet(ma, ngay, 5.0) for ma, ngay in
                [("PDR", "2027-01-05"), ("VHM", "2026-12-29"), ("DXG", "2026-12-29"), ("NVL", "2027-01-04"),
                 ("PNJ", "2026-12-28"), ("PNJ", "2027-01-06")]]
    chu, ly_do = _khoi_cp(cac_dong, ngay="2026-12-28")     # cửa sổ 29/12 → 05/01
    assert ly_do == ""
    assert chu.splitlines()[1:] == ["• 29/12 DXG: thêm 5 cp", "• 29/12 VHM: thêm 5 cp",
                                    "• 04/01 NVL: thêm 5 cp", "• 05/01 PDR: thêm 5 cp"]


def test_khoi_cp_moi_chi_co_dong_am_thi_noi_chua_co():
    assert _khoi_cp([_niem_yet("VHM", "2026-12-23", -246955484.0)]) == (CHUA_CO_CP, "")


def test_khoi_cp_moi_so_ma_va_so_phien_duoc_TINH():
    chu, _ = _khoi_cp([], ro=("DXG", "PDR"))
    assert "công bố cho 2 mã theo dõi" in chu
    chu, _ = _khoi_cp([PDR], ro=("DXG", "PDR", "NVL"))
    assert "(3 mã theo dõi, nguồn: VNDirect)" in chu


def test_khoi_cp_moi_so_phien_trong_chu_suy_tu_hang_so(monkeypatch):
    monkeypatch.setattr(lsk, "SO_PHIEN_TOI", 3)
    monkeypatch.setattr(lsk, "cac_phien_toi", lambda ngay: ("2026-12-23", "2026-12-24", "2026-12-25"))
    assert _khoi_cp([])[0].startswith("📦 Trong 3 phiên tới,")
    assert "trong 3 phiên tới" in _khoi_cp([PDR])[0]


@pytest.mark.parametrize("cac_dong, tong", [
    ([PDR], 2),
    ([PDR, _niem_yet("SSI", "2026-12-23", 5.0)], None),
    ([PDR, _niem_yet("DXG", "2026-12-28", 0.0)], None),
    ([PDR, _dong(NVL, effectiveDate=...)], None),
    ([PDR, "DXG"], None),
], ids=["bi_cat", "ma_la", "so_0", "thieu_ngay", "dong_la_chu"])
def test_khoi_cp_moi_mot_dong_khong_doc_duoc_lam_CA_khoi_thanh_loi(cac_dong, tong):
    assert _khoi_cp(cac_dong, tong=tong) == (f"{LOI_KHOI_CP}phản hồi không đúng dạng.",
                                             "phản hồi không đúng dạng")


@pytest.mark.parametrize("loi, ly_do", [
    (RuntimeError("x"), "RuntimeError"),
    (lsk.LichSuKienLoi("dòng một\n::error::hai\r\nba"), "dòng một ::error::hai ba"),
])
def test_khoi_cp_moi_KHONG_NEM_va_ly_do_nam_tren_MOT_dong(loi, ly_do):
    def http(_):
        raise loi
    assert lsk.khoi_cp_moi(RO_CP, NGAY_BT, http=http) == (f"{LOI_KHOI_CP}{ly_do}.", ly_do)


def test_khoi_cp_moi_ro_sai_dang_va_lich_het_thi_KHONG_goi_mang():
    def cam(_):
        raise AssertionError("không được gọi mạng")
    assert lsk.khoi_cp_moi(("dxg",), NGAY_BT, http=cam) == (
        f"{LOI_KHOI_CP}mã không đúng dạng.", "mã không đúng dạng")
    assert lsk.khoi_cp_moi(RO_CP, "2027-12-30", http=cam) == (
        "📦 Chưa xác định được 5 phiên tới sau 30/12/2027 (bảng lịch giao dịch phủ tới 31/12/2027), nên "
        "chưa tra cổ phiếu mới về sàn.",
        "bảng lịch giao dịch không đủ 5 phiên sau 2027-12-30")


# ───────────────────────── chỉ hai nơi được nhập ─────────────────────────

def _nhap_lich_su_kien(cay) -> bool:
    for n in ast.walk(cay):
        if isinstance(n, ast.Import) and any(a.name.split(".")[0] == "lich_su_kien" for a in n.names):
            return True
        if isinstance(n, ast.ImportFrom):
            if (n.module or "").split(".")[0] == "lich_su_kien":
                return True
            if any(a.name == "lich_su_kien" for a in n.names):
                return True
        if isinstance(n, ast.Call) and getattr(n.func, "attr", getattr(n.func, "id", "")) in (
                "import_module", "__import__"):
            if any(isinstance(a, ast.Constant) and a.value == "lich_su_kien" for a in n.args):
                return True
    return False


@pytest.mark.parametrize("nguon", [
    "import lich_su_kien", "import lich_su_kien as x", "from lich_su_kien import lay",
    "def f():\n    import lich_su_kien", "from . import lich_su_kien",
    "import importlib\nimportlib.import_module('lich_su_kien')", "__import__('lich_su_kien')",
])
def test_may_do_nhap_bat_duoc_moi_kieu_nhap(nguon):
    assert _nhap_lich_su_kien(ast.parse(nguon))


def test_CHI_app_va_cong_cu_gui_ban_tin_duoc_nhap_lich_su_kien():
    quan_the = list(GOC.glob("*.py"))
    for thu_muc in ("tools", "backtest"):
        quan_the += list(duyet_repo.duyet(GOC / thu_muc, "*.py"))
    ten = {p.relative_to(GOC).as_posix() for p in quan_the}
    assert {"app.py", "run_daily.py", "paper_trading.py", "master_agent.py", "walkforward.py",
            "backtest/data.py", "tools/doc_so_that.py"} <= ten, "quần thể quét bị hụt"
    nhap = sorted(p.relative_to(GOC).as_posix() for p in quan_the
                  if _nhap_lich_su_kien(ast.parse(p.read_text(encoding="utf-8-sig"))))
    assert nhap == ["app.py", "tools/gui_ban_tin_telegram.py"]
