"""Gác BƯỚC 329 — chuông quét KHÔNG được hỏi về một phiên chưa mở, và không
được ghi công một lượt quét cho nhầm ngày khi cron trễ qua nửa đêm UTC.

CA THẬT. Lượt 48437386938 của `chuong-bao-quet.yml` (cron `23 9 * * 1-5`, tức
nhịp của 09/12/2026) được tạo lúc 2026-12-10T00:10:59Z, trễ ~14,8 giờ. Bản cũ
lấy `datetime.now(utc).date()` = 10/12, soát cả 10/12 — một phiên chưa mở
(00:10 UTC = 07:10 ICT) — nên làm đỏ lượt chạy. Lượt quét của 10/12 chạy bình
thường hơn tám giờ sau.

HAI QUY TẮC (cả hai KHÔNG đổi thế nào là một lượt quét thành công):
  1. Ngày D chỉ bị HỎI khi D 09:23 UTC (giờ chuông, `GIO_CHUONG_UTC`) đã qua.
  2. Một lượt quét tạo lúc T được ghi công cho ngày làm việc D MỚI NHẤT có
     D 08:30 UTC (giờ nến ngày đã đóng, `GIO_NEN_DONG_UTC`) <= T.

Dữ liệu THẬT bên dưới: `gh run list --workflow quet-so-lenh.yml --limit 100
--json databaseId,createdAt,event,conclusion` (đọc 19/12/2026), cắt 07–14/12.
Chạy offline.
"""
import ast
import datetime as dt
import re
import sys
import types
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.insert(0, str(GOC / "tools"))

import chuong_bao_quet as cb  # noqa: E402

UTC = dt.timezone.utc

# createdAt thật của các lượt quét THÀNH CÔNG (schedule + workflow_dispatch).
QUET_THAT = [
    "2026-12-07T08:40:03Z", "2026-12-07T22:03:22Z", "2026-12-07T23:46:43Z",
    "2026-12-08T08:40:05Z", "2026-12-08T20:44:39Z", "2026-12-08T21:54:07Z",
    "2026-12-09T08:40:05Z", "2026-12-09T23:38:25Z",
    "2026-12-10T00:49:38Z", "2026-12-10T08:40:04Z",
    "2026-12-11T01:51:43Z", "2026-12-11T03:19:41Z", "2026-12-11T08:40:03Z",
    "2026-12-12T01:47:39Z", "2026-12-12T03:15:11Z",
    "2026-12-14T08:40:03Z",
]
# Ngày 04/12 (T6) không có trong đoạn cắt: bổ sung một lượt giả để cửa sổ ba
# ngày kết thúc ở 08/12 không bị trống vì thiếu dữ liệu của TEST (không phải
# của ca thật). Gắn nhãn rõ: lượt giả.
LUOT_GIA_04_12 = "2026-12-04T08:40:00Z"


def _runs(*created: str, ket_qua: str = "success") -> list[dict]:
    return [{"created_at": c, "conclusion": ket_qua} for c in created]


def _thay_duoc_luc(runs: list[dict], luc: dt.datetime) -> list[dict]:
    """Chỉ những lượt đã TỒN TẠI lúc `luc` — chuông không thấy tương lai."""
    return [r for r in runs if dt.datetime.fromisoformat(
        r["created_at"].replace("Z", "+00:00")) <= luc]


def _luc(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def _quet_ngay(*ngay: str) -> list[dict]:
    """Mỗi ngày một lượt 08:40 UTC (nhịp bấm tay của tác vụ Windows)."""
    return _runs(*[f"{n}T08:40:00Z" for n in ngay])


# ─────────────────────────────────────────────────────────────────────
# 1. CA THẬT: bản cũ đỏ, bản sửa xanh
# ─────────────────────────────────────────────────────────────────────

def test_CA_THAT_chuong_09_12_toi_00_10_ngay_10_khong_hoi_ngay_10():
    luc = _luc("2026-12-10T00:10:59Z")
    runs = _thay_duoc_luc(_runs(*QUET_THAT, LUOT_GIA_04_12), luc)
    kq = cb.kiem_tra(runs, luc)
    assert kq["den_ngay"] == "2026-12-09", kq
    assert kq["ngay_trong"] == [], kq
    assert kq["chi_tiet"] == {"2026-12-07": 3, "2026-12-08": 3,
                              "2026-12-09": 2}, kq["chi_tiet"]
    assert "2026-12-10" not in kq["chi_tiet"], "phiên 10/12 chưa mở mà bị hỏi"


def test_CA_THAT_luot_00_49_la_cua_09_12_khong_phai_cua_10_12():
    assert cb.ngay_cua_luot("2026-12-10T00:49:38Z") == "2026-12-09"
    assert cb.ngay_cua_luot("2026-12-10T08:40:04Z") == "2026-12-10"


# ─────────────────────────────────────────────────────────────────────
# 2. Thiếu lượt quét THẬT vẫn làm chuông đỏ
# ─────────────────────────────────────────────────────────────────────

def _bo_ngay(runs: list[dict], ngay: str) -> list[dict]:
    return [r for r in runs if cb.ngay_cua_luot(r["created_at"]) != ngay]


def test_thieu_luot_that_van_do_ngay_hom_do_sau_gio_chuong():
    runs = _bo_ngay(_runs(*QUET_THAT, LUOT_GIA_04_12), "2026-12-09")
    for s in ("2026-12-09T09:23:00Z", "2026-12-09T16:23:00Z",
              "2026-12-09T23:59:59Z"):
        luc = _luc(s)
        kq = cb.kiem_tra(_thay_duoc_luc(runs, luc), luc)
        assert kq["ngay_trong"] == ["2026-12-09"], (s, kq)


def test_thieu_luot_that_van_do_o_nhip_ke_tiep_ca_khi_chuong_tre_qua_nua_dem():
    runs = _bo_ngay(_runs(*QUET_THAT, LUOT_GIA_04_12), "2026-12-09")
    # chuông của 09/12 đến muộn đúng như ca thật (00:10:59 UTC ngày 10/12)
    luc = _luc("2026-12-10T00:10:59Z")
    kq = cb.kiem_tra(_thay_duoc_luc(runs, luc), luc)
    assert kq["ngay_trong"] == ["2026-12-09"], kq
    # nhịp kế tiếp, đúng giờ, vẫn thấy ngày trống cũ và không kêu thêm ngày nào
    luc = _luc("2026-12-10T16:00:00Z")
    kq = cb.kiem_tra(_thay_duoc_luc(runs, luc), luc)
    assert kq["ngay_trong"] == ["2026-12-09"], kq
    assert kq["den_ngay"] == "2026-12-10"


def test_ca_ba_ngay_deu_do_het_thi_chuong_bao_ca_ba_ngay():
    runs = _runs(*QUET_THAT, LUOT_GIA_04_12, ket_qua="failure")
    luc = _luc("2026-12-09T10:00:00Z")
    kq = cb.kiem_tra(runs, luc)
    assert len(kq["ngay_trong"]) == cb.SO_NGAY_SOAT, kq
    assert kq["ngay_trong"] == sorted(kq["chi_tiet"]), kq


# ─────────────────────────────────────────────────────────────────────
# 3. Biên giờ chuông: 09:23:00 UTC
# ─────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("s,den", [
    ("2026-12-09T09:22:00Z", "2026-12-08"),
    ("2026-12-09T09:22:59Z", "2026-12-08"),
    ("2026-12-09T09:23:00Z", "2026-12-09"),
    ("2026-12-09T09:24:00Z", "2026-12-09"),
])
def test_bien_gio_chuong_tung_giay(s, den):
    assert cb.ngay_can_soat_moi_nhat(_luc(s)).isoformat() == den


def test_bien_gio_chuong_ngay_trong_chi_bi_hoi_tu_09_23():
    runs = _quet_ngay("2026-12-04", "2026-12-07", "2026-12-08")  # thiếu 09/12
    truoc = cb.kiem_tra(runs, _luc("2026-12-09T09:22:59Z"))
    sau = cb.kiem_tra(runs, _luc("2026-12-09T09:23:00Z"))
    assert truoc["ngay_trong"] == [], truoc
    assert sau["ngay_trong"] == ["2026-12-09"], sau


def test_cua_so_van_dai_SO_NGAY_SOAT_ngay_khi_lui_mot_ngay():
    kq = cb.kiem_tra([], _luc("2026-12-10T00:10:59Z"))
    assert len(kq["chi_tiet"]) == cb.SO_NGAY_SOAT == 3
    assert sorted(kq["chi_tiet"]) == ["2026-12-07", "2026-12-08", "2026-12-09"]


# ─────────────────────────────────────────────────────────────────────
# 4. Thứ Hai sau nửa đêm, thứ Bảy, Chủ nhật
# ─────────────────────────────────────────────────────────────────────

def test_thu_hai_vua_qua_nua_dem_hoi_thu_sau_khong_hoi_thu_hai():
    luc = _luc("2026-12-14T00:05:00Z")          # thứ Hai
    assert luc.weekday() == 0
    runs = _thay_duoc_luc(_runs(*QUET_THAT), luc)
    kq = cb.kiem_tra(runs, luc)
    assert kq["den_ngay"] == "2026-12-11", kq
    assert kq["ngay_trong"] == [], kq
    assert "2026-12-14" not in kq["chi_tiet"]
    assert kq["chi_tiet"]["2026-12-11"] == 3   # 08:40 + hai lượt trễ sang T7


def test_thu_hai_08_00_van_chua_hoi_thu_hai():
    luc = _luc("2026-12-14T09:22:59Z")
    assert cb.ngay_can_soat_moi_nhat(luc).isoformat() == "2026-12-11"
    luc = _luc("2026-12-14T09:23:00Z")
    assert cb.ngay_can_soat_moi_nhat(luc).isoformat() == "2026-12-14"


def test_chuong_tre_sang_thu_bay_van_hoi_thu_sau_va_luot_tre_cung_duoc_tinh_cho_thu_sau():
    # Chuông của thứ Sáu đến lúc 01:00 UTC thứ Bảy. Lượt quét duy nhất của thứ
    # Sáu cũng trễ sang thứ Bảy (00:30 UTC). Bản cũ ghi công cho T7 (không phải
    # ngày làm việc) nên thứ Sáu hiện TRỐNG và chuông kêu oan.
    luc = _luc("2026-12-12T01:00:00Z")
    assert luc.weekday() == 5
    runs = _quet_ngay("2026-12-09", "2026-12-10") + _runs("2026-12-12T00:30:00Z")
    kq = cb.kiem_tra(runs, luc)
    assert kq["den_ngay"] == "2026-12-11", kq
    assert kq["chi_tiet"] == {"2026-12-09": 1, "2026-12-10": 1,
                              "2026-12-11": 1}, kq["chi_tiet"]
    assert kq["ngay_trong"] == [], kq


def test_chuong_tre_sang_thu_bay_ma_thu_sau_that_su_thieu_van_do():
    luc = _luc("2026-12-12T01:00:00Z")
    runs = _quet_ngay("2026-12-09", "2026-12-10")
    assert cb.kiem_tra(runs, luc)["ngay_trong"] == ["2026-12-11"]


def test_chu_nhat_hoi_thu_sau():
    luc = _luc("2026-12-13T15:00:00Z")
    assert luc.weekday() == 6
    assert cb.ngay_can_soat_moi_nhat(luc).isoformat() == "2026-12-11"


# ─────────────────────────────────────────────────────────────────────
# 5. Ghi công một lượt quét theo giờ nến đã đóng: 08:30:00 UTC
# ─────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("s,ngay", [
    ("2026-12-09T08:29:00Z", "2026-12-08"),
    ("2026-12-09T08:29:59Z", "2026-12-08"),
    ("2026-12-09T08:30:00Z", "2026-12-09"),
    ("2026-12-09T08:31:00Z", "2026-12-09"),
    ("2026-12-14T08:29:59Z", "2026-12-11"),     # thứ Hai trước giờ nến đóng -> T6
    ("2026-12-14T08:30:00Z", "2026-12-14"),
    ("2026-12-12T12:00:00Z", "2026-12-11"),     # thứ Bảy -> T6
    ("2026-12-13T23:59:59Z", "2026-12-11"),     # Chủ nhật -> T6
    ("2026-12-09T23:59:59Z", "2026-12-09"),
    ("2026-12-10T00:00:00Z", "2026-12-09"),
])
def test_ngay_cua_luot_bien_08_30(s, ngay):
    assert cb.ngay_cua_luot(s) == ngay


def test_ngay_cua_luot_doc_duoc_mui_gio_khac_va_chuoi_hong():
    # 15:29:59 ICT = 08:29:59 UTC -> chưa qua giờ nến đóng
    assert cb.ngay_cua_luot("2026-12-09T15:29:59+07:00") == "2026-12-08"
    assert cb.ngay_cua_luot("2026-12-09T15:30:00+07:00") == "2026-12-09"
    assert cb.ngay_cua_luot("2026-12-09T08:30:00") == "2026-12-09"   # trần: coi là UTC
    assert cb.ngay_cua_luot("") is None
    assert cb.ngay_cua_luot("khong-phai-ngay") is None


def test_dem_van_chi_tinh_success_va_dung_ngay_cong():
    runs = [
        {"created_at": "2026-12-10T00:49:38Z", "conclusion": "success"},
        {"created_at": "2026-12-10T00:50:00Z", "conclusion": "failure"},
        {"created_at": "2026-12-10T08:40:04Z", "conclusion": "success"},
        {"created_at": "2026-12-10T08:41:00Z", "conclusion": None},
        {"created_at": "", "conclusion": "success"},
    ]
    assert cb.dem_luot_thanh_cong(runs) == {"2026-12-09": 1, "2026-12-10": 1}


# ─────────────────────────────────────────────────────────────────────
# 6. Hợp đồng đồng hồ: có múi giờ, UTC, không giờ địa phương
# ─────────────────────────────────────────────────────────────────────

def test_dong_ho_co_mui_gio_khac_UTC_van_ra_cung_ngay_theo_UTC():
    # 12:00 ICT 10/12 = 05:00 UTC 10/12: giờ chuông (09:23 UTC) CHƯA qua.
    ict = dt.timezone(dt.timedelta(hours=7))
    luc = dt.datetime(2026, 12, 10, 12, 0, tzinfo=ict)
    assert cb.ngay_can_soat_moi_nhat(luc).isoformat() == "2026-12-09"
    assert cb.ngay_can_soat_moi_nhat(luc.astimezone(UTC)).isoformat() == "2026-12-09"
    # 17:00 ICT = 10:00 UTC: đã qua
    luc = dt.datetime(2026, 12, 10, 17, 0, tzinfo=ict)
    assert cb.ngay_can_soat_moi_nhat(luc).isoformat() == "2026-12-10"


@pytest.mark.parametrize("sai", [dt.date(2026, 12, 10),
                                 dt.datetime(2026, 12, 10, 12, 0),
                                 "2026-12-10T12:00:00Z", None])
def test_dong_ho_thieu_mui_gio_hoac_sai_kieu_bi_tu_choi(sai):
    with pytest.raises(TypeError):
        cb.kiem_tra([], sai)


# ─────────────────────────────────────────────────────────────────────
# 7. Gác: hằng số khớp thứ chúng sao chép
# ─────────────────────────────────────────────────────────────────────

def test_GIO_CHUONG_khop_dong_cron_cua_workflow():
    src = (GOC / ".github" / "workflows" / "chuong-bao-quet.yml").read_text(
        encoding="utf-8")
    m = re.findall(r"^\s*-\s*cron:\s*'(\d+)\s+(\d+)\s+\*\s+\*\s+1-5'\s*$", src,
                   re.MULTILINE)
    assert len(m) == 1, f"phải đúng 1 dòng cron, thấy {len(m)}"
    assert cb.GIO_CHUONG_UTC == (int(m[0][1]), int(m[0][0])), (
        f"GIO_CHUONG_UTC {cb.GIO_CHUONG_UTC} lệch cron {m[0]} của chuong-bao-quet.yml")


def test_GIO_NEN_DONG_khop_data_quality_doi_sang_UTC():
    import data_quality as dq
    gio, phut = dq.GIO_NEN_DA_DONG                       # ICT
    tong = gio * 60 + phut - 7 * 60
    assert 0 <= tong < 24 * 60, "giờ nến đóng đổi qua nửa đêm — duyệt lại công thức"
    assert cb.GIO_NEN_DONG_UTC == (tong // 60, tong % 60)


def test_hai_gio_la_hai_hang_so_khac_nhau_va_chuong_sau_nen_dong():
    assert cb.GIO_NEN_DONG_UTC < cb.GIO_CHUONG_UTC, (
        "chuông phải đứng SAU giờ nến đóng, nếu không nó hỏi trước khi lượt quét "
        "có thể đã xử lý nến ngày ấy")


def _ham(ten: str) -> ast.FunctionDef:
    cay = ast.parse((GOC / "tools" / "chuong_bao_quet.py").read_text(encoding="utf-8"))
    return next(n for n in cay.body
                if isinstance(n, ast.FunctionDef) and n.name == ten)


def _ten_doc(f: ast.FunctionDef) -> set[str]:
    return {n.id for n in ast.walk(f) if isinstance(n, ast.Name)}


def test_hai_ham_dung_dung_hang_so_cua_minh():
    assert "GIO_CHUONG_UTC" in _ten_doc(_ham("ngay_can_soat_moi_nhat"))
    assert "GIO_NEN_DONG_UTC" not in _ten_doc(_ham("ngay_can_soat_moi_nhat"))
    assert "GIO_NEN_DONG_UTC" in _ten_doc(_ham("ngay_cua_luot"))
    assert "GIO_CHUONG_UTC" not in _ten_doc(_ham("ngay_cua_luot"))


def test_kiem_tra_di_qua_ngay_can_soat_moi_nhat_chu_khong_lay_ngay_cua_may():
    f = _ham("kiem_tra")
    goi = {c.func.id for c in ast.walk(f)
           if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}
    assert "ngay_can_soat_moi_nhat" in goi
    thuoc_tinh = {a.attr for a in ast.walk(f) if isinstance(a, ast.Attribute)}
    assert not thuoc_tinh & {"date", "today", "now", "utcnow"}, thuoc_tinh


def test_dem_di_qua_ngay_cua_luot_chu_khong_cat_chuoi_ngay_UTC():
    f = _ham("dem_luot_thanh_cong")
    goi = {c.func.id for c in ast.walk(f)
           if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}
    assert "ngay_cua_luot" in goi
    assert not [n for n in ast.walk(f) if isinstance(n, ast.Slice)], (
        "cắt chuỗi `[:10]` là cách đếm theo ngày UTC đã sai ở ca 10/12/2026")


def test_dong_ho_chi_duoc_doc_o_main():
    cay = ast.parse((GOC / "tools" / "chuong_bao_quet.py").read_text(encoding="utf-8"))
    for f in [n for n in cay.body if isinstance(n, ast.FunctionDef)]:
        if f.name == "main":
            continue
        doc = {a.attr for a in ast.walk(f) if isinstance(a, ast.Attribute)}
        assert not doc & {"now", "today", "utcnow", "fromtimestamp"}, (
            f"{f.name} đọc đồng hồ: {doc}")
    main = _ham("main")
    nows = [c for c in ast.walk(main) if isinstance(c, ast.Call)
            and isinstance(c.func, ast.Attribute) and c.func.attr == "now"]
    assert len(nows) == 1, "main phải đọc đồng hồ đúng một lần"
    arg = nows[0].args[0]
    assert isinstance(arg, ast.Attribute) and arg.attr == "utc", (
        "main phải gọi now(timezone.utc), không phải giờ địa phương")


# ─────────────────────────────────────────────────────────────────────
# 8. main() nối dây đúng: đồng hồ giả, danh sách lượt chạy thật
# ─────────────────────────────────────────────────────────────────────

def _chay_main(monkeypatch, capsys, luc: dt.datetime, runs: list[dict]):
    class DongHoGia(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            x = cls(luc.year, luc.month, luc.day, luc.hour, luc.minute,
                    luc.second, luc.microsecond, tzinfo=luc.tzinfo)
            return x if tz is None else x.astimezone(tz)

    gia = types.SimpleNamespace(datetime=DongHoGia, date=dt.date,
                                timedelta=dt.timedelta, timezone=dt.timezone)
    monkeypatch.setattr(cb, "_dt", gia)
    monkeypatch.setattr(cb, "_tai_cac_luot", lambda repo, token: runs)
    ma = cb.main()
    return ma, capsys.readouterr().out


def test_main_ca_that_00_10_59_thoat_0(monkeypatch, capsys):
    luc = _luc("2026-12-10T00:10:59Z")
    runs = _thay_duoc_luc(_runs(*QUET_THAT, LUOT_GIA_04_12), luc)
    ma, ra = _chay_main(monkeypatch, capsys, luc, runs)
    assert ma == 0, ra
    assert "2026-12-10  " not in ra and "TRỐNG" not in ra, ra
    assert "ngày mới nhất được hỏi: 2026-12-09" in ra


def test_main_thieu_luot_that_thoat_1_va_goi_ten_ngay(monkeypatch, capsys):
    luc = _luc("2026-12-10T00:10:59Z")
    runs = _bo_ngay(_thay_duoc_luc(_runs(*QUET_THAT, LUOT_GIA_04_12), luc),
                    "2026-12-09")
    ma, ra = _chay_main(monkeypatch, capsys, luc, runs)
    assert ma == 1
    assert "::error::Không có lượt quét nào thành công trong ngày 2026-12-09" in ra
    assert "Mọi ngày trong khoảng soát đều có lượt quét thành công." not in ra


# ─────────────────────────────────────────────────────────────────────
# 9. Chuông NGUỒN ĐỨNG cùng hình dạng (cron 10:17 UTC trễ sang sáng ICT hôm sau):
#    ĐÃ ĐO không sai, giữ lại để không ai "sửa" nó thành báo động giả.
# ─────────────────────────────────────────────────────────────────────

def test_chuong_nguon_dung_khong_keu_oan_khi_cron_tre_sang_00_30_va_07_00_ICT():
    """Nguồn khoẻ (có nến của phiên đã đóng gần nhất) thì mọi ngày lịch, kể cả
    sáng sớm ICT khi phiên hôm nay chưa mở và cuối tuần, đều `OK`."""
    import lich_giao_dich as lg
    ngay = dt.date(2026, 12, 1)
    so = 0
    while ngay <= dt.date(2026, 12, 31):
        truoc = ngay - dt.timedelta(days=1)
        while lg.co_phien(truoc.isoformat()) is not True:
            truoc -= dt.timedelta(days=1)
        # phiên của `ngay` chưa mở lúc 00:30 / 07:00 ICT: nến mới nhất là phiên đã đóng gần nhất
        trang_thai, _ = lg.chan_doan(truoc.isoformat(), ngay.isoformat())
        assert trang_thai == lg.OK, (ngay, truoc, trang_thai)
        so += 1
        ngay += dt.timedelta(days=1)
    assert so == 31
    # và nguồn ĐỨNG thật (thiếu nến của phiên đã đóng) vẫn kêu: sáng thứ Năm 10/12
    # mà nến mới nhất là thứ Ba 08/12 -> phiên thứ Tư đã đóng mà chưa có nến.
    assert lg.chan_doan("2026-12-08", "2026-12-10")[0] == lg.NGUON_DUNG
