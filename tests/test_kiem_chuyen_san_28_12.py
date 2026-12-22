"""Gác `tools/kiem_chuyen_san_28_12.py` (BƯỚC 326): phép kiểm chỉ-đọc cho ngày bốn mã HNX sang HOSE.

Mọi thứ chạy OFFLINE: hàm đọc giá được thay bằng một hàm giả. Phép kiểm này sẽ chạy MỘT lần ngoài đời, ngày
28–29/12/2026, nên nó phải bắt đúng từng kiểu lệch đã nêu ở STATE BƯỚC 326 — nến cũ biến mất, đóng cửa đổi,
khối lượng đổi, nguồn đổi, thiếu nến 28/12 — và phải CHƯA KIỂM ĐƯỢC (mã thoát 2) khi mất mạng, không báo "đạt".
"""
from __future__ import annotations

import copy
import json
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
import kiem_chuyen_san_28_12 as kc  # noqa: E402

NGAY = ["2026-12-21", "2026-12-22", "2026-12-23"]


def _khung(ngay, dong=20_000.0, kl=1_000_000.0):
    return pd.DataFrame({"time": ngay, "close": [dong + i for i in range(len(ngay))],
                         "volume": [kl + i for i in range(len(ngay))]})


def _chup(ngay=NGAY, nguon="entrade", **kw):
    return kc.chup_mot_ma(_khung(ngay, **kw), nguon)


def test_chup_giu_dong_23_12_va_bo_nen_sau_ngay_chot():
    c = kc.chup_mot_ma(_khung(NGAY + ["2026-12-28"]), "entrade")
    assert c["dong_23_12"] == 20_002.0 and c["nen_cuoi"] == "2026-12-28" and c["so_nen"] == 4
    assert sorted(c["tu_ngay"]) == NGAY, "bản chụp chỉ giữ tới 23/12"
    assert kc.chup_mot_ma(_khung(NGAY[:2]), "entrade")["dong_23_12"] is None


def test_khong_lech_thi_rong_ke_ca_khi_co_them_nen_moi():
    truoc = _chup()
    sau = kc.chup_mot_ma(_khung(NGAY + ["2026-12-28"]), "entrade")
    assert kc.so_sanh(truoc, sau, "2026-12-28") == []


@pytest.mark.parametrize("ten, sua, mong", [
    ("mat nen cu", lambda s: s["tu_ngay"].pop("2026-12-21"), "mất 1 nến cũ"),
    ("dong cua doi", lambda s: s["tu_ngay"].__setitem__("2026-12-22", [99.0, 1_000_001.0]), "đóng cửa đổi"),
    ("khoi luong doi", lambda s: s["tu_ngay"].__setitem__("2026-12-22", [20_001.0, 5.0]), "khối lượng đổi"),
    ("nguon doi", lambda s: s.__setitem__("nguon", "vps"), "nguồn đổi"),
])
def test_moi_kieu_lech_deu_bi_bat(ten, sua, mong):
    truoc = _chup()
    sau = copy.deepcopy(_chup(NGAY + ["2026-12-28"]))
    sua(sau)
    ly = kc.so_sanh(truoc, sau, "2026-12-28")
    assert any(mong in x for x in ly), (ten, ly)


# Ngày THẬT của lỗi 215 (diễn tập 20/12/2026): bản chụp 19/12/2026 có nến đầu 2023-12-20, còn lượt đọc 28/12/2026
# bắt đầu từ 2023-12-29 — bảy nến 2023-12-20 → 2023-12-28 tự rơi ra, không phải nguồn làm mất.
ROI_RA = ["2023-12-20", "2023-12-21", "2023-12-22", "2023-12-25", "2023-12-26", "2023-12-27", "2023-12-28"]
DAU_CUA_SO = "2023-12-29"


def _truot(bo):
    """(bản chụp cũ, bản đọc 28/12 thiếu các ngày `bo`); giá và khối lượng các ngày chung giống hệt nhau."""
    ngay = ROI_RA + [DAU_CUA_SO] + NGAY
    sau = _chup(ngay + ["2026-12-28"])
    for d in bo:
        sau["tu_ngay"].pop(d)
    return _chup(ngay), sau


def test_nen_tu_roi_khoi_cua_so_truot_KHONG_phai_mat_nen_loi_215():
    assert kc.so_sanh(*_truot(ROI_RA), "2026-12-28") == []


def test_mat_dung_nen_dau_cua_so_van_la_lech():
    assert kc.so_sanh(*_truot(ROI_RA + [DAU_CUA_SO]), "2026-12-28") == [
        "mất 1 nến cũ (đầu 2023-12-29, cuối 2023-12-29)"]


def test_nguon_chi_con_nen_tu_ngay_chuyen_thi_van_la_lech():
    ly = kc.so_sanh(*_truot(ROI_RA + [DAU_CUA_SO] + NGAY), "2026-12-28")
    assert ly == ["mất 4 nến cũ (đầu 2023-12-29, cuối 2026-12-23)"]


def test_luot_doc_that_tai_dung_cua_so_ma_so_sanh_dung(monkeypatch):
    import nguon_gia_cong_khai as ng
    from types import SimpleNamespace
    goi = []
    monkeypatch.setattr(ng, "lay_ohlcv", lambda *a: goi.append(a) or SimpleNamespace(df=_khung(NGAY), nguon="entrade"))
    kc.doc_mot_ma("HUT", date(2026, 12, 28))
    assert goi == [("HUT", date(2023, 12, 29), date(2026, 12, 28))]


def test_thieu_nen_28_12_chi_bi_bao_khi_da_toi_ngay_do():
    sau = _chup()                                   # nến cuối 23/12
    assert kc.so_sanh(None, sau, "2026-12-24") == []
    assert any("nến cuối mới là 2026-12-23" in x for x in kc.so_sanh(None, sau, "2026-12-28"))
    assert any("nến cuối mới là 2026-12-23" in x for x in kc.so_sanh(None, sau, "2026-12-29"))


def test_khong_co_nen_nao_la_lech():
    rong = kc.chup_mot_ma(_khung([]), "entrade")
    assert kc.so_sanh(None, rong, "2026-12-28")


def _doc_gia(ngay, nguon="entrade", hong=False):
    def doc(ma, hom_nay):
        if hong:
            raise OSError("mất mạng")
        return kc.chup_mot_ma(_khung(ngay), nguon)
    return doc


def test_main_chup_roi_so_cung_du_lieu_la_dat_ma_thoat_0(tmp_path, capsys):
    tep = str(tmp_path / "t.json")
    assert kc.main(["--chup", tep], date(2026, 12, 24), _doc_gia(NGAY)) == 0
    assert json.loads(Path(tep).read_text(encoding="utf-8"))["ngay_chup"] == "2026-12-24"
    assert kc.main(["--so", tep], date(2026, 12, 28), _doc_gia(NGAY + ["2026-12-28"])) == 0
    assert "ĐẠT" in capsys.readouterr().out


def test_main_so_thay_lech_thi_ma_thoat_1(tmp_path):
    tep = str(tmp_path / "t.json")
    kc.main(["--chup", tep], date(2026, 12, 24), _doc_gia(NGAY))
    assert kc.main(["--so", tep], date(2026, 12, 28), _doc_gia(NGAY[1:] + ["2026-12-28"])) == 1


def test_main_mat_mang_la_chua_kiem_duoc_ma_thoat_2_khong_phai_dat(tmp_path, capsys):
    tep = str(tmp_path / "t.json")
    assert kc.main(["--chup", tep], date(2026, 12, 24), _doc_gia(NGAY, hong=True)) == 2
    assert not Path(tep).exists(), "mất mạng thì KHÔNG ghi bản chụp rỗng"
    assert "CHƯA KIỂM ĐƯỢC" in capsys.readouterr().out
