"""Gác cho `tools/mo_ta_dow_hai_chi_so.py` — dụng cụ ĐO 39 (BƯỚC 309, Dow phần 2, Lát 3a; mốc B7).

Dụng cụ chưa bao giờ chạy trên dữ liệu thật ở BƯỚC này: mọi bảng ở đây là TỔNG HỢP, mọi `git` và `http` là GIẢ, mọi
đường ra là `tmp_path`. Lượt chạy chính thức là BƯỚC 311 (sau BƯỚC 310 viết "Làm rõ 28/11" và lệnh chạy vào ĐO 39).

Đáp số tính tay nằm ở hai chỗ: (1) hai chuỗi giá dựng tay đi qua phần 1 (chép từ `tests/test_dow_hai_chi_so.py` BƯỚC 308,
lật A: 71↓ 116↑ 146↓ · B: 67↓ 121↑ 161↓) và các đoạn / trạng thái của chúng ở từng ô w; (2) bảng khe kỳ rà soát ở
`test_giu_hang_*` (mỗi dòng đọc được bằng mắt).

Quy ước của file: KHÔNG test nào được ghi `docs/do39-ket-qua.json` thật (fixture tự động đổi `DUONG_KET_QUA` sang
`tmp_path`; test cuối kiểm lại). Không test nào gọi `main`/`chay_chinh_thuc` mà không tiêm cả `git` lẫn `http` giả.

BƯỚC 311 (02/12/2026, lỗi 211): tệp ấy NAY ĐÃ CÓ (lượt chạy chính thức duy nhất). "Chưa có" không còn là bất biến; thay bằng: băm
sha256 của tệp thật GHIM ở `SHA_KET_QUA_MOT_LUOT`, test nào đổi nó thì đỏ.
"""
from __future__ import annotations

import ast
import copy
import dataclasses
import hashlib
import json
import pathlib
import re
import sys

import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import cau_truc_gia as C  # noqa: E402
import chuoi_chi_so as CC  # noqa: E402
import dow_hai_chi_so as D  # noqa: E402
import mo_ta_dow_hai_chi_so as M  # noqa: E402
import nguon_gia_cong_khai as ng  # noqa: E402

DUONG_THAT = M.DUONG_KET_QUA                      # bắt TRƯỚC mọi monkeypatch
#: sha256 của `docs/do39-ket-qua.json` (bản ghi bất biến của lượt chạy chính thức DUY NHẤT, BƯỚC 311; commit `7ca2fd98432682970e3dcf8b8d60c9036f656a62`).
#: Hằng này CŨNG ở `tests/test_do39_duong_mang_that.py` (mỗi file chạy được một mình); một test ở đó giữ hai bản giống nhau.
SHA_KET_QUA_MOT_LUOT = "bbafc5f886e5a0ef6cf313a6119bfb67d2737101d0e6dc522fd60c089f14154f"


def giu_nguyen_ket_qua_that():
    bam = hashlib.sha256(DUONG_THAT.read_bytes().replace(b"\r\n", b"\n")).hexdigest() if DUONG_THAT.is_file() else None
    assert bam == SHA_KET_QUA_MOT_LUOT, \
        "`docs/do39-ket-qua.json` là bản ghi bất biến của MỘT lượt chạy chính thức: không test hay người nào được đổi, xoá hay thay nó"
NGUON = GOC / "tools" / "mo_ta_dow_hai_chi_so.py"
T, G = C.TANG, C.GIAM
LUOI = (0, 5, 10, 21, None)
TEN_W = {0: "0", 5: "5", 10: "10", 21: "21", None: "khong_gioi_han"}


@pytest.fixture(autouse=True)
def _khong_ghi_file_that(monkeypatch, tmp_path):
    """Cửa an toàn của cả file: đường kết quả CHÍNH THỨC luôn trỏ vào thư mục tạm."""
    monkeypatch.setattr(M, "DUONG_KET_QUA", tmp_path / "chinh_thuc" / "do39-ket-qua.json")
    yield


# ── BƯỚC 321 (chỉ tốc độ): nhớ phần 1 (`cau_truc_gia.doc_cau_truc`) theo NỘI DUNG bảng + MÃ nó đọc ────────────────────────────────
# Đối chứng (iii) chạy lại phần 1 trên từng đoạn đầu của bảng (O(n^2): ~500 lần `doc_cau_truc` mỗi bảng, ~1,6 giây) và `do_tren_bang`
# gọi nó trên chính các bảng ấy; ~40 test gọi `do_tren_bang` trên ba bảng chuẩn nên tính lại ~40 lần (~65 giây); các test vá `D.ghep_cap`
# hay bọc `C.doc_cau_truc` cũng tính lại mà đầu vào của phần 1 không đổi. Bản nhớ này đứng TRƯỚC `doc_cau_truc` thật và trả bản CHÉP SÂU
# của kết quả đã tính (0,2-0,4 ms, so với 3-5 ms để tính). KHÓA: (1) nội dung bảng — tên cột, kiểu, số hàng, băm từng ô KÈM chỉ số hàng —
# và đối số; (2) DẤU VẾT MÃ của module `cau_truc_gia`: mọi hàm / lớp / đối tượng theo `id`, mọi hằng dữ liệu thuần theo `repr`, trừ chính
# `doc_cau_truc`. Nên vá BẤT KỲ hàm nào trong `cau_truc_gia` (`chuan_bi_nen`, `cap_nhat`, …) ra KHÓA KHÁC và tính lại THẬT; test nào bọc
# `C.doc_cau_truc` (`_doi_su_kien`, `doc` ở các test (iii)/(v)) vẫn bọc ĐÚNG bản nhớ này và vẫn bị gọi ở MỌI đoạn đầu (nó đứng trên). Giữ
# tham chiếu mạnh tới các đối tượng trong khóa để `id` không bị cấp lại cho một hàm vá khác sau khi hàm cũ bị thu hồi. Ba test cuối khối
# (`test_BAN_NHO_*`) canh chính bản nhớ: khóa thiếu nội dung, thiếu dấu vết mã, hay trả đối tượng dùng chung đều ĐỎ.
_DOC_THAT = C.doc_cau_truc
_NHO_DOC: dict = {}
_DU_LIEU_THUAN = (int, float, str, bytes, bool, type(None), tuple, frozenset, dict, list)


def _dau_vet_cau_truc_gia():
    """(khóa, các đối tượng giữ sống) — dấu vết MÃ của `cau_truc_gia`, trừ `doc_cau_truc` (bản nhớ này đứng trên nó)."""
    muc, giu = [], []
    for k, v in vars(C).items():
        if k.startswith("__") or k == "doc_cau_truc":
            continue
        if isinstance(v, _DU_LIEU_THUAN):
            muc.append((k, repr(v)))
        else:
            muc.append((k, id(v)))
            giu.append(v)
    return tuple(sorted(muc)), giu


def _doc_cau_truc_co_nho(df, *a, **kw):
    dau_vet, giu = _dau_vet_cau_truc_gia()
    khoa = (dau_vet, tuple(df.columns), tuple(str(t) for t in df.dtypes), len(df),
            hashlib.sha256(pd.util.hash_pandas_object(df, index=True).to_numpy().tobytes()).hexdigest(),
            repr(a), repr(sorted(kw.items())))
    if khoa not in _NHO_DOC:
        _NHO_DOC[khoa] = (giu, _DOC_THAT(df, *a, **kw))
    return copy.deepcopy(_NHO_DOC[khoa][1])


@pytest.fixture(autouse=True)
def _nho_phan_1(monkeypatch):
    monkeypatch.setattr(C, "doc_cau_truc", _doc_cau_truc_co_nho)
    yield


def test_BAN_NHO_khoa_co_NOI_DUNG_bang_hai_bang_cung_hinh_dang_khac_o_nhau_ra_hai_ket_qua_khac_nhau():
    a, b = _chuoi(LEGS_A), _chuoi(LEGS_B)
    assert len(a) == len(b) and list(a.columns) == list(b.columns) and not a.equals(b)
    ra_a, ra_b = C.doc_cau_truc(a, la_chi_so=True), C.doc_cau_truc(b, la_chi_so=True)
    assert ra_a == _DOC_THAT(a, la_chi_so=True) and ra_b == _DOC_THAT(b, la_chi_so=True)
    assert ra_a != ra_b
    with pytest.raises(ValueError):                                 # cùng giá trị từng ô, cột `close` đổi tên: KHÔNG được trả kết quả của `a`
        C.doc_cau_truc(a.rename(columns={"close": "dong_cua"}), la_chi_so=True)


def test_BAN_NHO_khoa_co_DAU_VET_MA_va_mot_ham_ben_trong_cau_truc_gia_thi_tinh_lai_that(monkeypatch):
    df = _chuoi(LEGS_A).iloc[:60].reset_index(drop=True)
    C.doc_cau_truc(df, la_chi_so=True)                              # đã nhớ
    goi, goc = [], C.chuan_bi_nen

    def theo_doi(*a, **kw):
        goi.append(1)
        return goc(*a, **kw)
    monkeypatch.setattr(C, "chuan_bi_nen", theo_doi)
    C.doc_cau_truc(df, la_chi_so=True)
    assert goi, "vá `chuan_bi_nen` mà bản nhớ vẫn trả kết quả cũ: khóa thiếu dấu vết mã"


def test_BAN_NHO_tra_BAN_CHEP_khong_phai_doi_tuong_dung_chung():
    df = _chuoi(LEGS_A).iloc[:60].reset_index(drop=True)
    x, y = C.doc_cau_truc(df, la_chi_so=True), C.doc_cau_truc(df, la_chi_so=True)
    assert x == y and x is not y, "bản nhớ trả CÙNG một đối tượng cho hai lượt gọi: người gọi sửa một lượt là hỏng lượt kia"


# ═════════════════════════════ dữ liệu dựng tay ═════════════════════════════════════════════
def _chuoi(legs, g0=1000.0, bat_dau="2024-01-01", bien=0.0):
    """Chuỗi giá tuyến tính từng đoạn (như `tests/test_dow_hai_chi_so.py`). `bien` > 0: high = close + bien, low = close − bien."""
    dong = [g0]
    for delta, so in legs:
        buoc = delta / so
        for _ in range(so):
            dong.append(dong[-1] + buoc)
    return pd.DataFrame({"time": pd.bdate_range(bat_dau, periods=len(dong)), "open": dong,
                         "high": [c + bien for c in dong], "low": [c - bien for c in dong], "close": dong})


LEGS_A = [(200, 20), (-100, 10), (200, 20), (-300, 30), (150, 15), (-100, 10), (200, 20), (-250, 25), (0, 19)]
LEGS_B = [(200, 20), (-100, 10), (200, 20), (-300, 25), (150, 15), (-100, 10), (200, 40), (-250, 25), (0, 4)]
LEGS_C = [(200, 20), (-100, 10), (200, 20), (-300, 28), (150, 15), (-100, 10), (200, 30), (-250, 25), (0, 11)]
LAT_A = ((71, G), (116, T), (146, G))
LAT_B = ((67, G), (121, T), (161, G))
N = 170
NGAY = [d.strftime("%Y-%m-%d") for d in pd.bdate_range("2024-01-01", periods=N)]


def _kq(df_a, df_b, df_c=None):
    ds = {"VN30": df_a, "VNMidcap": df_b, "VN100": df_c if df_c is not None else df_b}
    return {ten: CC.KetQuaChuoi(chuoi=ten, nguon="vndirect", ma=ten.upper(), df=df) for ten, df in ds.items()}


def _kq_chuan():
    return _kq(_chuoi(LEGS_A), _chuoi(LEGS_B), _chuoi(LEGS_C))


def _khe(row, nguon_loai="hose", **ghi_de):
    e = {"ngay_hieu_luc": NGAY[row], "loai": "dinh_ky", "ro": ["VN30", "VNMidcap"], "doi_thanh_phan": True,
         "nguon_loai": nguon_loai, "url": "https://hsx.vn/x" if nguon_loai in ("hose", "thu_cap", "thu_cap_du_bao") else None,
         "tieu_de": "Thông báo", "ngay_thong_bao": "2023-12-01", "trich": "hiệu lực ngày thứ Hai đầu tiên"}
    e.update(ghi_de)
    return e


def _khe_thieu(**ghi_de):
    """Kỳ KHÔNG TÌM ĐƯỢC: ngày null, rổ null (đúng hình dạng của dòng thật trong `docs/ngay-ra-soat-ro-hose.json`)."""
    e = {"ky_ten": "2024-Q2", "ngay_hieu_luc": None, "loai": "dinh_ky", "ro": None, "doi_thanh_phan": None,
         "nguon_loai": "khong_tim_duoc", "url": None, "tieu_de": None, "ngay_thong_bao": None, "trich": None,
         "url_goc": None, "ghi_chu": "không tìm được"}
    e.update(ghi_de)
    return e


def _ky(*khe, **ghi_de):
    return {"cap_nhat": "2026-11-28", "ghi_chu": "tổng hợp cho test", "ky": list(khe), **ghi_de}


KY_CHUAN = _ky(_khe(60), _khe(100), _khe(140))


_NHO: dict = {}


def _do(ky, vn30_iboard=None):
    """`do_tren_bang` trên bảng chuẩn, NHỚ theo nội dung `ky` (chỉ cho test KHÔNG monkeypatch và không sửa kết quả trả về)."""
    khoa = json.dumps(ky, sort_keys=True, ensure_ascii=False)
    if vn30_iboard is None and khoa not in _NHO:
        _NHO[khoa] = M.do_tren_bang(_kq_chuan(), ky)
    return _NHO[khoa] if vn30_iboard is None else M.do_tren_bang(_kq_chuan(), ky, vn30_iboard=vn30_iboard)


@pytest.fixture(scope="module")
def ket():
    """Một lượt đo trọn vẹn trên bảng tổng hợp 170 hàng (không ghi file)."""
    return _do(KY_CHUAN)


def _w(ket_, ten_w, cap="VN30-VNMidcap"):
    return ket_["da_khai"]["M2"][cap][TEN_W[ten_w]]


# ═════════════════════════════ 1. HẰNG SỐ GHIM THEO ĐĂC TẢ ═════════════════════════════════
def test_hang_so_ghim():
    assert M.SO_DO == 39
    assert M.TEN_DUNG_CU == "tools/mo_ta_dow_hai_chi_so.py"
    assert M.LENH_CHINH_THUC == "tools/mo_ta_dow_hai_chi_so.py --chinh-thuc"
    assert M.TEN_KET_QUA == "docs/do39-ket-qua.json"
    assert M.LUOI_W == LUOI
    assert M.NGAY_V4 == "2025-03-01"
    assert DUONG_THAT == GOC / "docs" / "do39-ket-qua.json"
    assert M.DUONG_NGAY_RA_SOAT == GOC / "docs" / "ngay-ra-soat-ro-hose.json"
    assert (M.THOAT_OK, M.THOAT_DOI_SO, M.THOAT_CUA, M.THOAT_DOI_CHUNG, M.THOAT_DU_LIEU) == (0, 2, 3, 4, 5)


def test_FILE_GHIM_la_nam_file_cua_de_bai_cong_hai_file_quyet_dinh_cua_leader():
    assert set(M.FILE_GHIM) == {"tools/mo_ta_dow_hai_chi_so.py", "dow_hai_chi_so.py", "chuoi_chi_so.py", "cau_truc_gia.py",
                                "docs/ngay-ra-soat-ro-hose.json", "nguon_gia_cong_khai.py", "data_quality.py"}
    for f in M.FILE_GHIM:
        assert (GOC / f).is_file(), f


# ═════════════════════════════ 2. CỬA (kiem_cong) ═══════════════════════════════════════════
LENH = M.LENH_CHINH_THUC


def _van(*, co_do=True, lenh=True, them=""):
    """Văn bản `docs/TIEU-CHI-DOC-TRUOC.md` giả, có (hay không) mục `## ĐO 39 —` và lệnh chạy."""
    do = (f"## ĐO 39 — DOW PHẦN 2 thử\n\nlời khai\n{them}\n" + (f"\n```\n./.venv/Scripts/python.exe -X utf8 {LENH}\n```\n" if lenh else "")
          if co_do else "")
    return f"# Tiêu chí\n\n## ĐO 38 — khác\n\nthân 38\n\n{do}\n## ĐO 40 — sau\n\nthân 40\n"


def _git_gia(van_main, *, fetch=0, ancestor=0, diff=0, cat_file=128, ghim_co=lambda f: True, head="a" * 40, goc="b" * 40):
    """`git` giả. `diff`: mã thoát chung hay hàm (đường → mã). `cat_file`: mã thoát của `git cat-file -e origin/main:<kết quả>`
    (0 = file kết quả ĐÃ có ở origin/main). `ghim_co`: đường file ghim -> có ở origin/main không (mặc định có hết)."""
    nhat_ky = []

    def git(*a):
        nhat_ky.append(a)
        if a[0] == "fetch":
            return fetch, ""
        if a[0] == "show":
            return (0, van_main) if van_main is not None else (128, "")
        if a[0] == "merge-base":
            return ancestor, ""
        if a[0] == "diff":
            return (diff(a[-1]) if callable(diff) else diff), ""
        if a[0] == "cat-file":
            duong = a[-1].split(":", 1)[1]
            if duong == M.TEN_KET_QUA:
                return cat_file, ""
            return (0 if ghim_co(duong) else 128), ""
        if a[0] == "rev-parse":
            return 0, (head if a[1] == "HEAD" else goc) + "\n"
        raise AssertionError(a)
    git.nhat_ky = nhat_ky
    return git


def _cong(van=None, *, van_cay=None, ton_tai=False, **kw):
    van = _van() if van is None else van
    return M.kiem_cong(git=_git_gia(van, **kw), van_ban_cay=van if van_cay is None else van_cay, ton_tai_cay=ton_tai)


def _thieu(van=None, **kw):
    with pytest.raises(M.CongTu) as e:
        _cong(van, **kw)
    return e.value.ly_do


def test_cua_cho_qua_khi_du_sau_dieu_va_hai_dieu_siet_them():
    phep = _cong()
    assert phep.hop_le() and phep.head == "a" * 40 and phep.goc_main == "b" * 40


def test_cua_DO_RED_HOM_NAY_la_thiet_ke_ĐO_39_that_chua_neu_lenh_chinh_thuc():
    """Hôm nay `docs/TIEU-CHI-DOC-TRUOC.md` thật CÓ mục `## ĐO 39 —` (điều 2 thoả) — chỗ BƯỚC 310 sẽ thêm lệnh là điều 3.
    Gác chỉ kiểm cái KHÔNG đổi khi BƯỚC 310 vào: mục có thật và `cat_muc_do` cắt được nó."""
    van = (GOC / "docs" / "TIEU-CHI-DOC-TRUOC.md").read_text(encoding="utf-8")
    muc = M.cat_muc_do(van, 39)
    assert muc is not None and muc.startswith("## ĐO 39 —") and "## ĐO 38" not in muc.splitlines()[0]


def test_cua_1_fetch_that_bai():
    assert any("git fetch origin main" in x for x in _thieu(fetch=1))


def test_cua_2_origin_main_khong_co_muc_ĐO_39():
    ly = _thieu(_van(co_do=False))
    assert any("khong co muc '## ĐO 39 —'" in x for x in ly)
    assert not any("khong neu nguyen van lenh" in x for x in ly), "không có mục thì không phán tiếp điều 3 trên một mục không có"


def test_cua_3_ĐO_39_o_origin_main_khong_neu_nguyen_van_lenh():
    van = _van(lenh=False)
    ly = _thieu(van)
    assert any("khong neu nguyen van lenh" in x and LENH in x for x in ly)


def test_cua_3_lenh_chap_nhan_khoang_trang_khac_nhau_nhung_khong_chap_nhan_lenh_lech():
    xuong_dong = _van(lenh=False, them=f"tools/mo_ta_dow_hai_chi_so.py\n   --chinh-thuc")
    assert _cong(xuong_dong).hop_le()
    lech = _van(lenh=False, them="tools/mo_ta_dow_hai_chi_so.py --kiem-cua")
    assert any("khong neu nguyen van lenh" in x for x in _thieu(lech))


def test_cua_4a_ĐO_39_o_cay_lam_viec_khac_origin_main():
    ly = _thieu(_van(), van_cay=_van(them="một chữ bị sửa sau khi ký"))
    assert any("ĐO 39 o cay lam viec khac origin/main" in x for x in ly)


def test_cua_4a_chi_so_sanh_muc_39_khong_so_sanh_ca_file():
    cay = _van().replace("thân 40", "thân 40 đã sửa mà ĐO 39 không đổi")
    assert _cong(_van(), van_cay=cay).hop_le()


@pytest.mark.parametrize("f", M.FILE_GHIM)
def test_cua_4b_moi_file_ghim_lech_origin_main_bi_chan_RIENG(f):
    ly = _thieu(diff=lambda d: 1 if d == f else 0)
    assert len(ly) == 1 and f in ly[0] and "khac origin/main" in ly[0]


@pytest.mark.parametrize("f", M.FILE_GHIM)
def test_cua_4c_file_ghim_phai_CO_o_origin_main_git_diff_khong_thay_file_chua_theo_doi(f):
    """`git diff --quiet origin/main -- f` ra 0 với file chưa theo dõi mà origin/main không có (ĐO ở BƯỚC 309: lượt `--kiem-cua` đầu
    không báo `docs/ngay-ra-soat-ro-hose.json` chưa có ở origin/main). Điều 4c đòi nó CÓ."""
    ly = _thieu(ghim_co=lambda d: d != f)
    assert len(ly) == 1 and f in ly[0] and "khong co o origin/main" in ly[0]


def test_cua_5_origin_main_khong_la_to_tien_cua_HEAD():
    assert any("khong phai to tien cua HEAD" in x for x in _thieu(ancestor=1))


def test_cua_6a_file_ket_qua_da_co_o_cay_lam_viec():
    ly = _thieu(ton_tai=True)
    assert len(ly) == 1 and "da co o cay lam viec" in ly[0] and M.TEN_KET_QUA in ly[0]


def test_cua_6b_file_ket_qua_da_co_o_origin_main_du_cay_lam_viec_da_xoa():
    ly = _thieu(cat_file=0, ton_tai=False)
    assert len(ly) == 1 and "da co o origin/main" in ly[0] and M.TEN_KET_QUA in ly[0]


def test_cua_in_HET_cac_dieu_thieu_khong_dung_o_dieu_dau():
    git = _git_gia(_van(lenh=False), fetch=1, ancestor=1, diff=1, cat_file=0, ghim_co=lambda f: False)
    with pytest.raises(M.CongTu) as e:
        M.kiem_cong(git=git, van_ban_cay=_van(them="khác"), ton_tai_cay=True)
    ly = " | ".join(e.value.ly_do)
    for khoa in ("git fetch origin main", "khong neu nguyen van lenh", "ĐO 39 o cay lam viec khac", "khac origin/main",
                 "khong phai to tien", "da co o cay lam viec", "da co o origin/main", "khong co o origin/main"):
        assert khoa in ly, khoa
    assert len(e.value.ly_do) == 1 + 1 + 1 + 1 + 2 * len(M.FILE_GHIM) + 2


def test_cua_chi_goi_git_khong_dung_mang_hay_dia():
    git = _git_gia(_van())
    M.kiem_cong(git=git, van_ban_cay=_van(), ton_tai_cay=False)
    assert git.nhat_ky[0][0] == "fetch"
    assert {a[0] for a in git.nhat_ky} <= {"fetch", "show", "merge-base", "diff", "cat-file", "rev-parse"}


def test_phep_chay_tem_bang_hang_khong_gia_duoc():
    phep = _cong()
    assert dataclasses.replace(phep, head="c" * 40).hop_le() is False
    assert dataclasses.replace(phep, sha_do="0" * 64).hop_le() is False
    assert dataclasses.replace(phep, goc_main="c" * 40).hop_le() is False


# ═════════════════════════════ 3. KỲ RÀ SOÁT: SCHEMA VÀ LUẬT NGUỒN ═══════════════════════════
def test_kiem_ky_nhan_mau_tot():
    M.kiem_ky(KY_CHUAN)
    M.kiem_ky(_ky())


@pytest.mark.parametrize("sua", [
    lambda k: k.pop("ky"),
    lambda k: k["ky"][0].pop("nguon_loai"),
    lambda k: k["ky"][0].update(nguon_loai="bao_chi"),
    lambda k: k["ky"][0].update(loai="khac"),
    lambda k: k["ky"][0].update(ngay_hieu_luc="2024-13-01"),
    lambda k: k["ky"][0].update(ngay_hieu_luc="03/02/2024"),
    lambda k: k["ky"][0].update(ngay_hieu_luc=None),             # ngày null chỉ cho kỳ không tìm được
    lambda k: k["ky"][0].update(ro=None),                        # rổ null chỉ cho kỳ không tìm được
    lambda k: k["ky"][0].update(ro=[]),
    lambda k: k["ky"][0].update(ro=["VN30", "VNSmallcap"]),
    lambda k: k["ky"][0].update(url=None),                       # hose phải kèm đường dẫn
    lambda k: k["ky"][0].update(nguon_loai="thu_cap", url=None),  # thu_cap cũng phải kèm đường dẫn
    lambda k: k["ky"][0].update(nguon_loai="thu_cap_du_bao", url=None),  # thu_cap_du_bao (BƯỚC 310) cũng phải kèm đường dẫn
    lambda k: k["ky"][0].update(trich=" ".join(["chữ"] * 16)),   # trích tối đa 15 từ
    lambda k: k["ky"][0].pop("tieu_de"),                         # đủ khoá của đề bài, null được nhưng phải có mặt
    lambda k: (k["ky"][0].update(ky_ten="2024-Q3"), k["ky"][1].update(ky_ten="2024-Q1")),   # ky_ten phải xếp theo kỳ
    lambda k: k["ky"].reverse(),                                 # phải xếp theo ngày hiệu lực
])
def test_kiem_ky_bat_tung_loi(sua):
    ky = json.loads(json.dumps(KY_CHUAN))
    sua(ky)
    with pytest.raises(ValueError):
        M.kiem_ky(ky)


@pytest.mark.parametrize("nguon_loai,ngay,duoc", [
    ("hose", "2017-09-04", True), ("hose", "2025-02-28", True), ("hose", "2025-03-01", True), ("hose", "2026-05-04", True),
    ("tinh_theo_luat", "2024-11-04", False), ("tinh_theo_luat", "2025-02-28", False),
    ("tinh_theo_luat", "2025-03-01", True), ("tinh_theo_luat", "2026-05-04", True),
    # BƯỚC 310, người dùng 28/11/2026 phương án (a): bài báo đưa tin KẾT QUẢ đếm ở MỌI ngày; bài DỰ BÁO không bao giờ
    ("thu_cap", "2017-09-04", True), ("thu_cap", "2024-11-04", True), ("thu_cap", "2025-02-28", True),
    ("thu_cap", "2025-03-01", True), ("thu_cap", "2026-05-04", True),
    ("thu_cap_du_bao", "2017-09-04", False), ("thu_cap_du_bao", "2024-05-03", False), ("thu_cap_du_bao", "2025-03-01", False),
    ("thu_cap_du_bao", "2026-05-04", False),
    ("khong_tim_duoc", "2024-11-04", False), ("khong_tim_duoc", "2026-05-04", False),
])
def test_dem_duoc_luat_nguon_phuong_an_a_cua_nguoi_dung(nguon_loai, ngay, duoc):
    assert M.dem_duoc(nguon_loai, ngay) is duoc


def test_dem_duoc_nguon_la_thi_nong():
    with pytest.raises(ValueError):
        M.dem_duoc("bao_chi", "2025-03-01")


def test_NGUON_DUOC_DEM_la_hang_so_ten_ro_va_dem_duoc_doc_tu_no_khong_go_cung(monkeypatch):
    """Luật nguồn là MỘT hằng số có tên (BƯỚC 310: người dùng chọn phương án (a): `thu_cap` đếm ở mọi ngày; `thu_cap_du_bao` không)."""
    assert M.NGUON_DUOC_DEM == {"truoc_v4": ("hose", "thu_cap"), "tu_v4": ("hose", "thu_cap", "tinh_theo_luat")}
    assert "thu_cap_du_bao" in M.NGUON_LOAI and M.NGUON_LOAI == ("hose", "thu_cap", "thu_cap_du_bao", "tinh_theo_luat", "khong_tim_duoc")
    assert not any("thu_cap_du_bao" in v or "khong_tim_duoc" in v for v in M.NGUON_DUOC_DEM.values())
    assert M.dem_duoc("thu_cap", "2024-02-05") is True and M.dem_duoc("thu_cap_du_bao", "2024-02-05") is False
    monkeypatch.setattr(M, "NGUON_DUOC_DEM", {"truoc_v4": ("hose",), "tu_v4": ("hose", "tinh_theo_luat")})
    assert M.dem_duoc("thu_cap", "2024-02-05") is False and M.dem_duoc("thu_cap", "2026-05-04") is False
    assert M.dem_duoc("tinh_theo_luat", "2024-02-05") is False
    monkeypatch.setattr(M, "NGUON_DUOC_DEM", {"truoc_v4": (), "tu_v4": ("hose",)})
    assert M.dem_duoc("hose", "2024-02-05") is False and M.dem_duoc("tinh_theo_luat", "2026-05-04") is False


def test_kiem_ky_nhan_ky_khong_tim_duoc_ngay_null_va_khoa_them_va_ngoai_ky_ky_ten_khac_thu_tu():
    ky = _ky(_khe(10, ky_ten="2024-Q1", url_goc=None, ghi_chu="x"), _khe_thieu(ky_ten="2024-Q2"), _khe(60, ky_ten="2024-Q3"),
             _khe(70, loai="ngoai_ky", ky_ten="2024-ngoai-ky-x"),               # ngoài kỳ: không nằm trong thứ tự ky_ten
             _khe(100, ky_ten="2024-Q4"), nguon_luat_hose="khoá thêm ở cấp trên")
    M.kiem_ky(ky)


def test_khe_hang_chi_lay_dinh_ky_co_ro_VN30_hay_VNMidcap_dung_ngay_dau_hang_tro_di_va_gop_cung_hang():
    ngay = NGAY
    ky = _ky(_khe(10),
             _khe(20, loai="ngoai_ky"),                                # ngoài kỳ: bỏ
             _khe(25, ro=["VN100"]),                                   # không phủ VN30 / VNMidcap: bỏ
             _khe(30, "thu_cap_du_bao"),                               # lấy, không đếm
             _khe(30, "hose", ngay_hieu_luc=ngay[30], url="https://hsx.vn/y"),   # cùng ngày: đếm nếu CÓ một dòng đếm được
             _khe(40, "hose", ngay_hieu_luc="2023-12-31"),             # trước hàng đầu của bảng: bỏ
             _khe(50, "hose", ngay_hieu_luc="2024-12-31"))             # sau hàng cuối: bỏ
    ky["ky"].sort(key=lambda e: e["ngay_hieu_luc"])
    khe = M.khe_hang(ngay, ky)
    assert [(k.row, k.dem_duoc) for k in khe] == [(10, True), (30, True)]


def test_khe_hang_hai_dau_bang_deu_la_khe_ngay_dung_ngay_dau_va_ngay_cuoi_tinh_ca():
    khe = M.khe_hang(NGAY, _ky(_khe(0), _khe(50), _khe(N - 1)))
    assert [k.row for k in khe] == [0, 50, N - 1]
    assert M.giu_hang(0, khe)[0] and M.giu_hang(N - 1, khe)[0]


def test_khe_hang_ngay_nghi_roi_vao_hang_dau_tien_tro_di():
    ngay = ["2024-05-02", "2024-05-03", "2024-05-06", "2024-05-07"]
    e = _khe(0, ngay_hieu_luc="2024-05-04")                           # thứ Bảy
    khe = M.khe_hang(ngay, _ky(e))
    assert [(k.row, k.dem_duoc) for k in khe] == [(2, True)]


def test_khe_hang_hai_ngay_roi_cung_mot_hang_chi_dem_khi_ca_hai_dem_duoc():
    ngay = ["2024-05-02", "2024-05-03", "2024-05-06", "2024-05-07"]
    a = _khe(0, "hose", ngay_hieu_luc="2024-05-04")
    b = _khe(0, "thu_cap_du_bao", ngay_hieu_luc="2024-05-05")         # cùng ngày phải gộp theo NGÀY, khác ngày cùng hàng thì không
    khe = M.khe_hang(ngay, _ky(a, b))
    assert [(k.row, k.dem_duoc) for k in khe] == [(2, False)]


def test_khe_mang_co_thu_cap_chi_khi_khe_DEM_DUOC_va_co_mot_dong_thu_cap_dem_duoc():
    """BƯỚC 310: `Khe.thu_cap` = khe đếm được mà ngày lấy từ bài báo (`thu_cap`). `hose`, `tinh_theo_luat`, `thu_cap_du_bao`,
    và khe KHÔNG đếm được (hai ngày cùng hàng, một bên không đếm) đều không mang cờ."""
    ngay = ["2024-05-02", "2024-05-03", "2024-05-06", "2024-05-07", "2024-05-08", "2024-05-09"]
    def khe_cua(*dong):
        return M.khe_hang(ngay, _ky(*dong))
    h = _khe(0, "hose", ngay_hieu_luc="2024-05-06")
    t = _khe(0, "thu_cap", ngay_hieu_luc="2024-05-06")
    d = _khe(0, "thu_cap_du_bao", ngay_hieu_luc="2024-05-06")
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(h)] == [(True, False)]
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(t)] == [(True, True)]
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(d)] == [(False, False)]
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(h, t)] == [(True, True)]          # cùng ngày: có một dòng thu_cap đếm được
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(t, h)] == [(True, True)]          # thứ tự dòng không đổi kết quả
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(h, d)] == [(True, False)]
    t2 = dict(t, ngay_hieu_luc="2024-05-04")                                            # thứ Bảy: cùng hàng với 05-06, KHÁC ngày
    d2 = dict(d, ngay_hieu_luc="2024-05-04")
    h2 = dict(h, ngay_hieu_luc="2024-05-04")
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(t2, h)] == [(True, True)]          # hai ngày cùng hàng, cả hai đếm
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(h2, h)] == [(True, False)]
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(t2, d)] == [(False, False)]        # một bên không đếm: khe không đếm, KHÔNG nhãn
    assert [(k.dem_duoc, k.thu_cap) for k in khe_cua(d2, t)] == [(False, False)]


def test_khe_thu_cap_khong_mang_co_khi_luat_nguon_khong_dem_thu_cap_du_cung_ngay_voi_mot_dong_hose(monkeypatch):
    """Luật nguồn đổi (monkeypatch): `thu_cap` không đếm. Khe cùng ngày với một dòng `hose` vẫn đếm được NHƯNG nhờ `hose`, nên KHÔNG
    được dán nhãn thứ cấp; khe chỉ có `thu_cap` thì không đếm."""
    monkeypatch.setattr(M, "NGUON_DUOC_DEM", {"truoc_v4": ("hose",), "tu_v4": ("hose",)})
    ngay = ["2024-05-02", "2024-05-03", "2024-05-06", "2024-05-07"]
    h = _khe(0, "hose", ngay_hieu_luc="2024-05-06")
    t = _khe(0, "thu_cap", ngay_hieu_luc="2024-05-06")
    assert [(k.dem_duoc, k.thu_cap) for k in M.khe_hang(ngay, _ky(h, t))] == [(True, False)]
    assert [(k.dem_duoc, k.thu_cap) for k in M.khe_hang(ngay, _ky(t))] == [(False, False)]


# ═════════════════════════════ 4. QUY TẮC HAI LÁNG GIỀNG (M4) ═════════════════════════════════
def _khe_hang(*cap):
    """(hàng, đếm được[, sau_co_thieu]) -> Khe."""
    return [M.Khe(row=c[0], ngay=NGAY[c[0]], dem_duoc=c[1], sau_co_thieu=(c[2] if len(c) > 2 else False)) for c in cap]


KHE = _khe_hang((10, True), (20, True), (30, False), (40, True))


def test_khe_hang_ky_khong_tim_duoc_danh_dau_sau_co_thieu_len_khe_co_ngay_dung_truoc_no():
    ky = _ky(_khe(10), _khe_thieu(ky_ten="a"), _khe(30), _khe(50), _khe_thieu(ky_ten="b"), _khe(70))
    khe = M.khe_hang(NGAY, ky)
    assert [(k.row, k.dem_duoc, k.sau_co_thieu) for k in khe] == [(10, True, True), (30, True, False), (50, True, True), (70, True, False)]


def test_khe_hang_ky_thieu_dau_va_cuoi_tep_khong_danh_dau_khe_nao():
    khe = M.khe_hang(NGAY, _ky(_khe_thieu(ky_ten="a"), _khe(10), _khe(30), _khe_thieu(ky_ten="z")))
    assert [(k.row, k.sau_co_thieu) for k in khe] == [(10, False), (30, True)], "kỳ thiếu SAU khe cuối: khe cuối thiếu-sau, không khe nào khác"


def test_khe_hang_dong_ro_null_khong_loai_di_khi_loc_theo_ro_vi_khong_biet_no_phu_ro_nao():
    khe = M.khe_hang(NGAY, _ky(_khe(10), _khe_thieu(ro=None), _khe(30, ro=["VN100"]), _khe(50)))
    assert [(k.row, k.sau_co_thieu) for k in khe] == [(10, True), (50, False)]


def test_giu_hang_giua_hai_khe_co_ky_thieu_thi_bo_het_nhung_hai_dau_khe_van_giu():
    """ĐỘT BIẾN BẮT BUỘC (leader): bỏ qua kỳ không có ngày giữ lại cả đoạn mà láng giềng thật có thể là kỳ thiếu."""
    khe = _khe_hang((10, True, True), (30, True))
    assert M.giu_hang(10, khe) == (True, 0) and M.giu_hang(30, khe) == (True, 0)
    for t in range(11, 30):
        assert M.giu_hang(t, khe) == (False, None), t
    khong_thieu = _khe_hang((10, True), (30, True))
    assert all(M.giu_hang(t, khong_thieu)[0] for t in range(10, 31))
    assert M.giu_hang(31, khe) == (False, None)


def test_khoang_bo_cua_khe_co_ky_thieu():
    khe = _khe_hang((10, True, True), (30, True), (40, True))
    assert M.khoang_bo(50, khe) == [(0, 9), (11, 29), (41, 49)]


@pytest.mark.parametrize("t,giu,d", [
    (0, False, None), (9, False, None),                              # trước khe đầu: bỏ
    (10, True, 0), (13, True, 3), (15, True, 5), (17, True, 3), (20, True, 0),
    (21, False, None), (29, False, None),                            # láng giềng sau là khe KHÔNG đếm được
    (30, False, None), (31, False, None), (39, False, None),         # láng giềng trước là khe không đếm được
    (40, True, 0),
    (41, False, None), (49, False, None),                            # sau khe cuối: bỏ
])
def test_giu_hang_bang_tay(t, giu, d):
    assert M.giu_hang(t, KHE) == (giu, d)


def test_giu_hang_khong_co_khe_nao_thi_bo_het():
    assert M.giu_hang(5, []) == (False, None)


def test_khong_gian_giu_bo_cua_khe_bang_tay():
    giu = [t for t in range(50) if M.giu_hang(t, KHE)[0]]
    assert giu == list(range(10, 21)) + [40]
    assert M.khoang_bo(50, KHE) == [(0, 9), (21, 39), (41, 49)]


def test_m4_tap_hang_bang_tay_ba_cua_so():
    r = M.m4_tap(range(50), KHE, NGAY)
    assert (r["n_giu"], r["n_bo"]) == (12, 38)
    assert r["so_trong"] == {"1": 5, "3": 9, "5": 12}                # 10,11,19,20,40 · +12,13,17,18 · +14,15,16
    assert r["khoang_bo"] == [{"tu_hang": 0, "den_hang": 9, "tu_ngay": NGAY[0], "den_ngay": NGAY[9]},
                              {"tu_hang": 21, "den_hang": 39, "tu_ngay": NGAY[21], "den_ngay": NGAY[39]},
                              {"tu_hang": 41, "den_hang": 49, "tu_ngay": NGAY[41], "den_ngay": NGAY[49]}]
    assert r["ty_le_trong"] == {"1": 5 / 12, "3": 9 / 12, "5": 12 / 12}
    assert r["cach_doc"] == "dem_va_liet_ke"


def test_m4_su_kien_it_hon_5_chi_liet_ke_khong_ty_le():
    r = M.m4_tap([12, 25, 40, 45], KHE, NGAY)
    assert (r["n_giu"], r["n_bo"]) == (2, 2)
    assert [(x["hang"], x["d"]) for x in r["khoang_cach"]] == [(12, 2), (40, 0)]
    assert r["ty_le_trong"] is None and r["cach_doc"] == "chi_liet_ke"
    assert r["so_trong"] == {"1": 1, "3": 2, "5": 2}                 # đếm thô vẫn báo; tỷ lệ thì không


def test_m4_su_kien_tu_5_tro_len_co_ty_le():
    r = M.m4_tap([10, 11, 12, 17, 18, 19, 20, 40], KHE, NGAY)
    assert r["n_giu"] == 8 and r["cach_doc"] == "dem_va_liet_ke"
    assert [x["d"] for x in r["khoang_cach"]] == [0, 1, 2, 3, 2, 1, 0, 0]
    assert r["ty_le_trong"] == {"1": 5 / 8, "3": 8 / 8, "5": 8 / 8}


def test_m4_rong_thi_noi_khong_bao_duoc():
    r = M.m4_tap([0, 1, 2], KHE, NGAY)
    assert r["n_giu"] == 0 and r["ty_le_trong"] is None and r["khoang_cach"] == []


# ═════════════════════════════ 5. ĐỊNH NGHĨA: ĐỔI TRẠNG THÁI, KHOẢNG TRẠNG THÁI, BA LẬT ═════
def test_doi_trang_thai_chi_tinh_khi_gia_tri_bon_gia_tri_doi_hang_0_la_chua_du():
    gt = ["chua_du", "chua_du", "dang_cho", "xac_nhan", "xac_nhan", "dang_cho", "xac_nhan"]
    assert M.doi_trang_thai(gt) == [2, 3, 5, 6]
    assert M.doi_trang_thai(["chua_du"] * 3) == []
    assert M.doi_trang_thai(["xac_nhan"]) == []


def test_doi_chieu_cung_gia_tri_KHONG_phai_doi_trang_thai_qua_ghep_cap_that():
    """A↓1 · B↓2 xác nhận ↓ ở hàng 2; A↑5 · B↑5 cùng hàng cùng chiều xác nhận ↑ (`tre` 0): `chieu` đổi, `gia_tri` không."""
    ngay = NGAY[:12]
    la = (D.Lat(1, ngay[1], G), D.Lat(5, ngay[5], T))
    lb = (D.Lat(2, ngay[2], G), D.Lat(5, ngay[5], T))
    doan = D.ghep_cap(la, lb, None, ngay=ngay)
    gt = M.gia_tri_tung_hang(doan, 12)
    assert gt[:3] == ["chua_du", "dang_cho", "xac_nhan"] and set(gt[2:]) == {"xac_nhan"}
    assert D.trang_thai_cap_tai(doan, 4).chieu == G and D.trang_thai_cap_tai(doan, 5).chieu == T
    assert M.doi_trang_thai(gt) == [1, 2]


def test_khoang_trang_thai_liet_ke_tung_khoang_hang_dau_cuoi_ngay_va_so_hang():
    gt = ["chua_du", "chua_du", "dang_cho", "xac_nhan", "xac_nhan"]
    kh = M.khoang_trang_thai(gt, NGAY)
    assert kh == [{"trang_thai": "chua_du", "tu_hang": 0, "den_hang": 1, "tu_ngay": NGAY[0], "den_ngay": NGAY[1], "so_hang": 2},
                  {"trang_thai": "dang_cho", "tu_hang": 2, "den_hang": 2, "tu_ngay": NGAY[2], "den_ngay": NGAY[2], "so_hang": 1},
                  {"trang_thai": "xac_nhan", "tu_hang": 3, "den_hang": 4, "tu_ngay": NGAY[3], "den_ngay": NGAY[4], "so_hang": 2}]


@pytest.mark.parametrize("n,chon", [(1, (0,)), (2, (0, 1)), (3, (0, 1, 2)), (4, (0, 2, 3)), (5, (0, 2, 4)), (8, (0, 4, 7))])
def test_chon_ba_lat_co_dinh_dau_giua_cuoi(n, chon):
    assert M.chon_ba_lat(n) == chon


def test_chon_ba_lat_khong_co_lat_thi_rong():
    assert M.chon_ba_lat(0) == ()


def test_bam_bang_la_sha256_cua_van_ban_csv_chuan_va_nhay_voi_tung_o():
    df = _chuoi(LEGS_A)
    cho = hashlib.sha256(df.to_csv(index=False, lineterminator="\n").encode("utf-8")).hexdigest()
    assert M.bam_bang(df) == cho
    df2 = df.copy()
    df2.loc[50, "close"] += 1e-9
    assert M.bam_bang(df2) != cho


# ═════════════════════════════ 6. M1 · M2 · M3 TRÊN HAI CHUỖI DỰNG TAY ═══════════════════════
def test_M1_lat_tung_chuoi_dung_ngay_biet_va_chieu(ket):
    m1 = ket["da_khai"]["M1"]["VN30-VNMidcap"]
    for ten, dap_so in (("VN30", LAT_A), ("VNMidcap", LAT_B)):
        assert [(x["k"], x["chieu"]) for x in m1[ten]["lat"]] == list(dap_so)
        assert [x["ngay_biet"] for x in m1[ten]["lat"]] == [NGAY[k] for k, _ in dap_so]
        assert m1[ten]["n"] == 3 and m1[ten]["cach_doc"] == "chi_liet_ke"


def _doan_t(d):
    return (d["lead"], d["chieu"], d["k_mo"], d["ket_qua"], d["k_ket"], d["tre"], d["ly_do"])


E1 = ("VNMidcap", G, 67, "xac_nhan", 71, 4, None)
E2 = ("VN30", T, 116, "xac_nhan", 121, 5, None)


def test_M2_nam_o_w_deu_co_mat(ket):
    assert set(ket["da_khai"]["M2"]["VN30-VNMidcap"]) == set(TEN_W.values())


@pytest.mark.parametrize("w", [None, 21])
def test_M2_w_lon_ba_doan_xac_nhan(ket, w):
    m2 = _w(ket, w)
    assert [_doan_t(d) for d in m2["doan"]] == [E1, E2, ("VN30", G, 146, "xac_nhan", 161, 15, None)]
    assert (m2["n_doan"], m2["xac_nhan"], m2["khong_xac_nhan"], m2["dang_cho"]) == (3, 3, 0, 0)


def test_M2_w10_het_han_roi_dang_cho(ket):
    m2 = _w(ket, 10)
    assert [_doan_t(d) for d in m2["doan"]] == [E1, E2, ("VN30", G, 146, "khong_xac_nhan", 157, None, "het_han"),
                                                 ("VNMidcap", G, 161, "dang_cho", None, None, None)]
    assert (m2["n_doan"], m2["xac_nhan"], m2["khong_xac_nhan"], m2["dang_cho"]) == (4, 2, 1, 1)


def test_M2_w5_va_w0(ket):
    assert [_doan_t(d) for d in _w(ket, 5)["doan"]] == [E1, E2, ("VN30", G, 146, "khong_xac_nhan", 152, None, "het_han"),
                                                         ("VNMidcap", G, 161, "khong_xac_nhan", 167, None, "het_han")]
    m0 = _w(ket, 0)
    assert m0["xac_nhan"] == 0 and m0["khong_xac_nhan"] == 6 and m0["n_doan"] == 6


def test_M2_confirmed_ts_la_ngay_MUON_hon_trong_hai_ngay_pha_o_bang_M2(ket):
    """Đột biến của đặc tả §6 hàng 3: `confirmed_ts` sai ngày ở bảng M2. Đoạn xac_nhan: `ngay_ket` = ngày của hàng
    xác nhận (`k_ket`), muộn hơn ngày mở; `ngay_mo` = ngày lật của lead."""
    for w in (None, 21, 10):
        for d in _w(ket, w)["doan"]:
            if d["ket_qua"] == "xac_nhan":
                assert d["ngay_ket"] == NGAY[d["k_ket"]] and d["ngay_mo"] == NGAY[d["k_mo"]]
                assert d["ngay_ket"] > d["ngay_mo"] and d["tre"] == d["k_ket"] - d["k_mo"]
    e1 = _w(ket, None)["doan"][0]
    assert (e1["ngay_mo"], e1["ngay_ket"]) == (NGAY[67], NGAY[71])


def test_M2_khong_xac_nhan_het_han_ngay_ket_la_hang_k_mo_cong_w_cong_1(ket):
    d = _w(ket, 10)["doan"][2]
    assert d["k_ket"] == 157 == d["k_mo"] + 10 + 1 and d["ngay_ket"] == NGAY[157]
    cuoi = _w(ket, 10)["doan"][3]
    assert cuoi["ngay_ket"] is None and cuoi["k_ket"] is None


def test_M2_it_lat_thi_khong_ty_le_khong_trung_vi(ket):
    for w in LUOI:
        m2 = _w(ket, w)
        assert m2["cach_doc"] == "chi_liet_ke"
        assert m2["ty_le_xac_nhan"] is None and m2["trung_vi_tre"] is None
        assert [d["tre"] for d in m2["doan"]] is not None            # nhưng từng `tre` vẫn LIỆT KÊ


def test_M2_tach_khong_xac_nhan_theo_ly_do_va_tre_chi_cua_xac_nhan(ket):
    """QUYẾT ĐỊNH CỦA LEADER: M2 tách `khong_xac_nhan` theo lý do, đếm riêng trái chiều trong `ben_kia_nguoc`; `tre` chỉ của xac_nhan."""
    het = {"het_han": 0, "lead_dao_chieu": 0, "ben_kia_nguoc": 0}
    cho = {None: dict(het), 21: dict(het), 10: {**het, "het_han": 1}, 5: {**het, "het_han": 2}, 0: {**het, "het_han": 6}}
    for w, ky_vong in cho.items():
        m2 = _w(ket, w)
        assert m2["khong_xac_nhan_theo_ly_do"] == ky_vong, w
        assert sum(m2["khong_xac_nhan_theo_ly_do"].values()) == m2["khong_xac_nhan"]
        assert m2["trai_chieu"] == 0
        assert m2["tre_xac_nhan"] == [d["tre"] for d in m2["doan"] if d["ket_qua"] == "xac_nhan"]
        assert all(d["tre"] is None for d in m2["doan"] if d["ket_qua"] != "xac_nhan"), "tre của đoạn không xác nhận không vào danh sách"
    assert _w(ket, None)["tre_xac_nhan"] == [4, 5, 15] and _w(ket, 10)["tre_xac_nhan"] == [4, 5] and _w(ket, 0)["tre_xac_nhan"] == []


def _guong(df):
    """Phản chiếu giá qua 2000: mọi lật ở CÙNG hàng nhưng NGƯỢC chiều (chuỗi tổng hợp để có đoạn trái chiều)."""
    g = df.copy()
    cao, thap = 2000 - df["low"], 2000 - df["high"]
    g["open"], g["close"], g["high"], g["low"] = 2000 - df["open"], 2000 - df["close"], cao, thap
    return g


def test_M2_trai_chieu_dem_trong_ben_kia_nguoc_va_trong_khong_xac_nhan_tre_0():
    a = _chuoi(LEGS_A)
    k = M.do_tren_bang(_kq(a, _guong(a), _guong(a)), _ky())
    for w in LUOI:
        m2 = _w(k, w)
        assert (m2["n_doan"], m2["xac_nhan"], m2["khong_xac_nhan"], m2["dang_cho"]) == (3, 0, 3, 0), w
        assert m2["khong_xac_nhan_theo_ly_do"] == {"het_han": 0, "lead_dao_chieu": 0, "ben_kia_nguoc": 3}, w
        assert m2["trai_chieu"] == 3 and m2["tre_xac_nhan"] == []
        assert all(d["chieu"] is None and d["lead"] == "dong_thoi" and d["k_mo"] == d["k_ket"] and d["tre"] is None for d in m2["doan"])
    assert "trái chiều 3" in M.ve_ba_khoi(k)


def _khoang_t(kh):
    return [(x["trang_thai"], x["tu_hang"], x["den_hang"], x["so_hang"]) for x in kh]


def test_M3_it_lat_thi_liet_ke_khoang_khong_ty_le_hang_w_None(ket):
    m3 = ket["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[None]]
    assert m3["cach_doc"] == "chi_liet_ke" and m3["ty_le_hang"] is None and m3["so_hang_theo_trang_thai"] is None
    assert _khoang_t(m3["khoang"]) == [("chua_du", 0, 66, 67), ("dang_cho", 67, 70, 4), ("xac_nhan", 71, 115, 45),
                                       ("dang_cho", 116, 120, 5), ("xac_nhan", 121, 145, 25), ("dang_cho", 146, 160, 15),
                                       ("xac_nhan", 161, 169, 9)]
    assert m3["so_lan_doi"] == 6 and m3["so_hang"] == N and m3["n_doan"] == 3
    assert m3["doi_o_hang"] == [67, 71, 116, 121, 146, 161]


def test_M3_w10_co_khong_xac_nhan_va_bay_lan_doi(ket):
    m3 = ket["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[10]]
    assert _khoang_t(m3["khoang"]) == [("chua_du", 0, 66, 67), ("dang_cho", 67, 70, 4), ("xac_nhan", 71, 115, 45),
                                       ("dang_cho", 116, 120, 5), ("xac_nhan", 121, 145, 25), ("dang_cho", 146, 156, 11),
                                       ("khong_xac_nhan", 157, 160, 4), ("dang_cho", 161, 169, 9)]
    assert m3["so_lan_doi"] == 7 and m3["doi_o_hang"] == [67, 71, 116, 121, 146, 157, 161]


def test_M3_tong_so_hang_cac_khoang_bang_so_hang_o_moi_w(ket):
    for w in LUOI:
        m3 = ket["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[w]]
        assert sum(x["so_hang"] for x in m3["khoang"]) == N


# ── ≥ 5 lật: có tỷ lệ ────────────────────────────────────────────────────────────────────────────
def _nhieu_chu_ky(legs, so_lan, **kw):
    """Lặp mẫu `legs` nhiều lần: mỗi chu kỳ thêm lật; bảng dài hơn nhưng cùng hình dạng."""
    return _chuoi(list(legs) * so_lan, **kw)


@pytest.fixture(scope="module")
def ket_nhieu():
    kq = _kq(_nhieu_chu_ky(LEGS_A[:-1], 2), _nhieu_chu_ky(LEGS_B[:-1], 2), _nhieu_chu_ky(LEGS_C[:-1], 2))   # 7 lật mỗi chuỗi
    ky = _ky()
    return M.do_tren_bang(kq, ky), kq


def test_nhieu_lat_fixture_that_su_co_tu_5_lat_moi_chuoi(ket_nhieu):
    k, _ = ket_nhieu
    m1 = k["da_khai"]["M1"]["VN30-VNMidcap"]
    assert m1["VN30"]["n"] >= 5 and m1["VNMidcap"]["n"] >= 5, "fixture rỗng nghĩa: gác ≥5 lật không đi qua nhánh nào"
    assert m1["VN30"]["cach_doc"] == "dem_va_liet_ke"


def test_M2_tu_5_lat_co_ty_le_xac_nhan_va_trung_vi_tre_dung_cong_thuc(ket_nhieu):
    k, _ = ket_nhieu
    for w in LUOI:
        m2 = k["da_khai"]["M2"]["VN30-VNMidcap"][TEN_W[w]]
        assert m2["cach_doc"] == "dem_va_liet_ke" and m2["n_doan"] > 0
        assert m2["ty_le_xac_nhan"] == m2["xac_nhan"] / m2["n_doan"]
        tre = sorted(d["tre"] for d in m2["doan"] if d["ket_qua"] == "xac_nhan")
        if tre:
            n = len(tre)
            assert m2["trung_vi_tre"] == (tre[n // 2] if n % 2 else (tre[n // 2 - 1] + tre[n // 2]) / 2)


def test_M3_tu_5_lat_co_ty_le_hang_cong_lai_bang_1_va_n_doan_ben_canh(ket_nhieu):
    k, kq = ket_nhieu
    n_hang = len(kq["VN30"].df)
    for w in LUOI:
        m3 = k["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[w]]
        assert m3["cach_doc"] == "dem_va_liet_ke" and m3["n_doan"] > 0
        assert sum(m3["so_hang_theo_trang_thai"].values()) == n_hang == m3["so_hang"]
        assert abs(sum(m3["ty_le_hang"].values()) - 1.0) < 1e-12
        assert set(m3["ty_le_hang"]) == {"xac_nhan", "khong_xac_nhan", "dang_cho", "chua_du"}
        assert m3["ty_le_hang"]["xac_nhan"] == m3["so_hang_theo_trang_thai"]["xac_nhan"] / n_hang


@pytest.mark.parametrize("cat,n_a,n_b,du", [(215, 4, 4, False), (230, 5, 4, False), (240, 5, 5, True)])
def test_BIEN_n_lat_4_5_cua_luat_doc_ky_truoc_M1_M2_M3(cat, n_a, n_b, du):
    """Đo trước bằng `phần 1` trên 2 chu kỳ: lật VN30 ở 71 116 146 191 221 266 296, VNMidcap ở 67 121 161 206 232 286 326.
    Cắt bảng ở `cat` hàng cho (n_a, n_b) lật; ngưỡng đọc là n ≥ 5 ở CẢ HAI chuỗi."""
    a = _nhieu_chu_ky(LEGS_A[:-1], 2).iloc[:cat].reset_index(drop=True)
    b = _nhieu_chu_ky(LEGS_B[:-1], 2).iloc[:cat].reset_index(drop=True)
    k = M.do_tren_bang(_kq(a, b, b), _ky())
    m1 = k["da_khai"]["M1"]["VN30-VNMidcap"]
    assert (m1["VN30"]["n"], m1["VNMidcap"]["n"]) == (n_a, n_b)
    assert m1["VN30"]["cach_doc"] == ("dem_va_liet_ke" if n_a >= 5 else "chi_liet_ke")
    assert m1["VNMidcap"]["cach_doc"] == ("dem_va_liet_ke" if n_b >= 5 else "chi_liet_ke")
    for w in LUOI:
        m2, m3 = k["da_khai"]["M2"]["VN30-VNMidcap"][TEN_W[w]], k["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[w]]
        assert (m2["ty_le_xac_nhan"] is not None) == du and (m3["ty_le_hang"] is not None) == du, (w, cat)
        assert m2["cach_doc"] == m3["cach_doc"] == ("dem_va_liet_ke" if du else "chi_liet_ke")


@pytest.mark.parametrize("so,du", [(4, False), (5, True)])
def test_BIEN_n_giu_4_5_cua_M4_tap(so, du):
    r = M.m4_tap([10, 11, 12, 13, 14][:so], KHE, NGAY)
    assert r["n_giu"] == so and (r["ty_le_trong"] is not None) == du
    assert r["cach_doc"] == ("dem_va_liet_ke" if du else "chi_liet_ke")


def test_M3_chi_can_MOT_chuoi_duoi_5_lat_la_het_ty_le_ca_cap():
    """Quyết định của leader: nếu MỘT trong hai chuỗi của cặp có < 5 lật thì KHÔNG in tỷ lệ hàng của cặp ấy."""
    dai = _nhieu_chu_ky(LEGS_A[:-1], 2)                       # 301 hàng, 7 lật
    ngan = _chuoi(list(LEGS_B[:-1]) + [(0, 200)])             # 366 hàng, đúng 3 lật rồi đi ngang
    k = M.do_tren_bang(_kq(dai, ngan, ngan), _ky())
    m1 = k["da_khai"]["M1"]["VN30-VNMidcap"]
    assert m1["VN30"]["n"] >= 5 and m1["VNMidcap"]["n"] < 5
    for w in LUOI:
        m3 = k["da_khai"]["M3"]["VN30-VNMidcap"][TEN_W[w]]
        assert m3["ty_le_hang"] is None and m3["khoang"], w
        assert k["da_khai"]["M2"]["VN30-VNMidcap"][TEN_W[w]]["ty_le_xac_nhan"] is None


# ═════════════════════════════ 7. M4 TRÊN DỮ LIỆU TỔNG HỢP ═════════════════════════════════
def test_M4_khe_va_mau_nen_dung_tay(ket):
    m4 = ket["da_khai"]["M4"]["VN30-VNMidcap"]
    assert [(x["hang"], x["dem_duoc"]) for x in m4["khe"]] == [(60, True), (100, True), (140, True)]
    nen = m4["mau_nen"]
    assert (nen["n_giu"], nen["n_bo"]) == (81, 89) and nen["so_trong"]["3"] == 15      # 60..140 giữ; ±3 quanh ba khe
    assert nen["ty_le_trong"]["3"] == 15 / 81


def test_M4_lat_tung_chuoi_khoang_cach_den_khe_gan_nhat(ket):
    m4 = ket["da_khai"]["M4"]["VN30-VNMidcap"]
    a, b = m4["lat"]["VN30"], m4["lat"]["VNMidcap"]
    assert [(x["hang"], x["d"]) for x in a["khoang_cach"]] == [(71, 11), (116, 16)]
    assert [(x["hang"], x["d"]) for x in b["khoang_cach"]] == [(67, 7), (121, 19)]
    assert (a["n_giu"], a["n_bo"]) == (2, 1) and a["ty_le_trong"] is None and a["cach_doc"] == "chi_liet_ke"
    assert b["khoang_bo"][0]["tu_hang"] == 161


def test_M4_doi_trang_thai_nam_o_w_co_mat_va_dung_hang(ket):
    m4 = ket["da_khai"]["M4"]["VN30-VNMidcap"]["doi_trang_thai"]
    assert set(m4) == set(TEN_W.values())
    r = m4[TEN_W[None]]
    assert [(x["hang"], x["d"]) for x in r["khoang_cach"]] == [(67, 7), (71, 11), (116, 16), (121, 19)]
    assert r["n_bo"] == 2


def test_M4_chinh_o_cua_so_3_va_B1_o_cua_so_1_va_5(ket):
    m4 = ket["da_khai"]["M4"]["VN30-VNMidcap"]
    assert set(m4["mau_nen"]["so_trong"]) == {"3"}, "M4 chính chỉ ±3"
    b1 = ket["bao_kem"]["B1"]["VN30-VNMidcap"]
    assert set(b1["mau_nen"]["so_trong"]) == {"1", "5"}
    assert b1["mau_nen"]["so_trong"] == {"1": 7, "5": 23}      # ±1: 60,61 · 99,100,101 · 139,140 ; ±5: 6 + 11 + 6


def test_M4_cua_so_3_khac_cua_so_1_do_dot_bien_3_thanh_1(ket):
    nen = ket["da_khai"]["M4"]["VN30-VNMidcap"]["mau_nen"]["so_trong"]["3"]
    b1 = ket["bao_kem"]["B1"]["VN30-VNMidcap"]["mau_nen"]["so_trong"]["1"]
    assert nen == 15 and b1 == 7 and nen != b1


def test_M4_nguon_thu_cap_khong_dem_o_hang_giua_chi_con_hai_hang_duoc_giu():
    ky = _ky(_khe(60), _khe(100, "tinh_theo_luat"), _khe(140))          # 2024: tính theo luật KHÔNG đếm (trước 03/2025)
    k = _do(ky)
    m4 = k["da_khai"]["M4"]["VN30-VNMidcap"]
    assert (m4["mau_nen"]["n_giu"], m4["mau_nen"]["n_bo"]) == (2, 168)
    assert m4["lat"]["VN30"]["n_giu"] == 0 and m4["lat"]["VNMidcap"]["n_giu"] == 0
    assert [(x["hang"], x["dem_duoc"]) for x in m4["khe"]] == [(60, True), (100, False), (140, True)]


def test_M4_thu_cap_du_bao_va_khong_tim_duoc_nhu_nhau_khong_dem():
    for loai in ("thu_cap_du_bao", "khong_tim_duoc"):
        k = _do(_ky(_khe(60), _khe(100, loai), _khe(140)))
        assert k["da_khai"]["M4"]["VN30-VNMidcap"]["mau_nen"]["n_giu"] == 2, loai


def test_M4_thu_cap_DEM_o_moi_ngay_nhu_hose_bai_bao_ket_qua_phuong_an_a():
    """BƯỚC 310: bài báo kết quả (`thu_cap`) ở khe giữa cho đúng cùng mẫu nền như `hose` (81 hàng giữ: 60..140)."""
    a = _do(_ky(_khe(60), _khe(100, "thu_cap"), _khe(140)))["da_khai"]["M4"]["VN30-VNMidcap"]
    b = _do(KY_CHUAN)["da_khai"]["M4"]["VN30-VNMidcap"]
    assert a["mau_nen"] == b["mau_nen"] and a["mau_nen"]["n_giu"] == 81
    assert [(x["hang"], x["dem_duoc"], x["thu_cap"]) for x in a["khe"]] == [(60, True, False), (100, True, True), (140, True, False)]


def _doan_m4(van: str) -> str:
    """Khối M4 trong phần *Đã khai* (từ dòng `**M4**` tới dòng `**M5**`)."""
    return van.split("**M4**")[1].split("- **M5**")[0]


def test_M4_nhan_nguon_thu_cap_co_khi_va_chi_khi_co_khe_dem_duoc_la_thu_cap():
    """BƯỚC 310 (người dùng 28/11/2026): *"M4 ghi nhãn 'nguồn thứ cấp'"*. Dict, JSON và văn bản đều mang nó."""
    co = _do(_ky(_khe(60, "thu_cap"), _khe(100), _khe(140, "thu_cap")))
    m4 = co["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4["nguon_thu_cap"] is True and m4["so_khe_thu_cap"] == 2 and m4["nhan_nguon"] == "nguồn thứ cấp"
    van = M.ve_ba_khoi(co)
    assert "nguồn thứ cấp" in _doan_m4(van) and "nguồn thứ cấp" in van.split("### Báo kèm")[1].split("**B2**")[0]
    ghi = json.loads(M._json(co))["da_khai"]["M4"]["VN30-VNMidcap"]
    assert ghi["nguon_thu_cap"] is True and ghi["so_khe_thu_cap"] == 2 and ghi["nhan_nguon"] == "nguồn thứ cấp"
    assert [x["thu_cap"] for x in ghi["khe"]] == [True, False, True]
    khong = _do(KY_CHUAN)                                       # chỉ `hose`: không nhãn
    m4k = khong["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4k["nguon_thu_cap"] is False and m4k["so_khe_thu_cap"] == 0 and m4k["nhan_nguon"] is None
    van_khong = M.ve_ba_khoi(khong)
    assert "nguồn thứ cấp" not in van_khong and "khe lấy từ bài báo" not in van_khong and "[None" not in van_khong
    du_bao = _do(_ky(_khe(60), _khe(100, "thu_cap_du_bao"), _khe(140)))   # khe thu_cap_du_bao không đếm: không nhãn
    m4d = du_bao["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4d["nguon_thu_cap"] is False and "nguồn thứ cấp" not in M.ve_ba_khoi(du_bao)
    ngoai_bang = _do(_ky(dict(_khe(0, "thu_cap"), ngay_hieu_luc="2023-12-01"), _khe(60), _khe(100), _khe(140)))
    assert ngoai_bang["da_khai"]["M4"]["VN30-VNMidcap"]["nguon_thu_cap"] is False        # khe ngoài bảng không phải khe của M4


def test_M4_ky_khong_co_ngay_giua_hai_khe_bo_het_hang_o_giua_ket_qua_that_su_doi():
    """ĐỘT BIẾN của leader: bỏ qua kỳ không có ngày. Có kỳ thiếu giữa khe 60 và 100: hàng 61..99 BỎ; 60 và 100..140 GIỮ."""
    k = _do(_ky(_khe(60), _khe_thieu(), _khe(100), _khe(140)))
    m4 = k["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4["mau_nen"]["n_giu"] == 1 + 41 and m4["mau_nen"]["n_bo"] == N - 42
    assert [(x["tu_hang"], x["den_hang"]) for x in m4["mau_nen"]["khoang_bo"]] == [(0, 59), (61, 99), (141, 169)]
    a, b = m4["lat"]["VN30"], m4["lat"]["VNMidcap"]
    assert [(x["hang"], x["d"]) for x in a["khoang_cach"]] == [(116, 16)] and a["n_bo"] == 2        # 71 giữa khe có kỳ thiếu · 146 sau khe cuối
    assert [(x["hang"], x["d"]) for x in b["khoang_cach"]] == [(121, 19)] and b["n_bo"] == 2        # 67 trước khe đầu · 161 sau khe cuối
    assert m4["khe"][0]["sau_co_thieu"] is True and m4["tom_tat_khe"]["thieu_ngay"] == 1
    assert m4["khong_bao_duoc"] is None


def _ky_giong_tep_that_nhung_thu_cap_het(ngay_hang):
    """Hình dạng kỳ rà soát mà KHÔNG kỳ nào đếm được: kỳ `thu_cap_du_bao` có ngày, một kỳ không tìm được (từ BƯỚC 310 `thu_cap` đếm)."""
    return _ky(*[_khe(r, "thu_cap_du_bao") for r in ngay_hang[:2]], _khe_thieu(), *[_khe(r, "thu_cap_du_bao") for r in ngay_hang[2:]])


RE_KHONG_BAO = re.compile(r"\*{0,2}M(\d+)\*{0,2}\s+—\s+không báo được vì\s+(\S.*)$", re.M)


def test_M4_khong_bao_duoc_khi_khong_hang_nao_co_hai_lang_gieng_dem_duoc_dang_BUOC_299():
    k = _do(_ky_giong_tep_that_nhung_thu_cap_het([30, 60, 100, 140]))
    m4 = k["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4["mau_nen"]["n_giu"] == 0 and m4["khong_bao_duoc"] and len(m4["khong_bao_duoc"]) >= 30
    assert m4["tom_tat_khe"] == {"tong": 5, "dem_duoc": 0, "thieu_ngay": 1, "khong_dem_theo_luat_nguon": 4}
    van = M.ve_ba_khoi(k)
    m = {int(x.group(1)): x.group(2) for x in RE_KHONG_BAO.finditer(van)}
    assert 4 in m and len(m[4]) >= 30, "dòng `M4 — không báo được vì <lý do ≥ 30 ký tự>` của BƯỚC 299"
    khoi_da_khai = van.split("### Báo kèm")[0]
    assert "**M4** —" in khoi_da_khai and "BỎ" not in khoi_da_khai.split("**M4**")[1].split("- **M5**")[0]
    assert "**B1** — không báo được vì" in van


def test_M4_khi_co_it_nhat_mot_hang_giu_thi_khong_con_dong_khong_bao_duoc():
    k = _do(KY_CHUAN)
    assert k["da_khai"]["M4"]["VN30-VNMidcap"]["khong_bao_duoc"] is None
    assert 4 not in {int(x.group(1)) for x in RE_KHONG_BAO.finditer(M.ve_ba_khoi(k))}


def test_M4_ngoai_ky_va_ro_VN100_khong_lam_thanh_khe_dem_duoc():
    ky = _ky(_khe(60, loai="ngoai_ky"), _khe(100, ro=["VN100"]), _khe(140, ro=["VN100"], nguon_loai="hose"))
    k = _do(ky)
    assert k["da_khai"]["M4"]["VN30-VNMidcap"]["khe"] == [] and k["da_khai"]["M4"]["VN30-VNMidcap"]["khong_bao_duoc"]


def test_M4_tu_2025_03_01_tinh_theo_luat_co_dem():
    bang = _chuoi(LEGS_A, bat_dau="2025-01-01")
    ngay = [d.strftime("%Y-%m-%d") for d in bang["time"]]
    khe = [dict(_khe(0, "hose"), ngay_hieu_luc=ngay[10]), dict(_khe(0, "tinh_theo_luat"), ngay_hieu_luc="2025-03-03", url=None),
           dict(_khe(0, "hose"), ngay_hieu_luc=ngay[100])]
    assert "2025-03-03" in ngay
    k = M.do_tren_bang(_kq(bang, _chuoi(LEGS_B, bat_dau="2025-01-01")), _ky(*khe))
    assert all(x["dem_duoc"] for x in k["da_khai"]["M4"]["VN30-VNMidcap"]["khe"])


def test_M4_khong_co_o_cap_VN30_VN100_va_M5_chi_co_M1_M2_M3(ket):
    assert set(ket["da_khai"]["M4"]) == {"VN30-VNMidcap"}
    m5 = ket["da_khai"]["M5"]["VN30-VN100"]
    assert set(m5) == {"M1", "M2", "M3"}


# ═════════════════════════════ 8. M5 ═════════════════════════════════════════════════════
def test_M5_dung_cap_VN30_VN100_va_khop_ghep_cap_tinh_rieng(ket):
    kq = _kq_chuan()
    cap = CC.can_theo_giao(kq["VN30"], kq["VN100"])
    la = D.lat_tu_cau_truc(C.doc_cau_truc(cap.df_a, la_chi_so=True))
    lb = D.lat_tu_cau_truc(C.doc_cau_truc(cap.df_b, la_chi_so=True))
    ngay = [x.strftime("%Y-%m-%d") for x in cap.df_a["time"]]
    m5 = ket["da_khai"]["M5"]["VN30-VN100"]
    assert [(x["k"], x["chieu"]) for x in m5["M1"]["VN100"]["lat"]] == [(x.k, x.chieu) for x in lb]
    assert [(x["k"], x["chieu"]) for x in m5["M1"]["VN30"]["lat"]] == [(x.k, x.chieu) for x in la]
    for w in LUOI:
        doan = D.ghep_cap(la, lb, w, ngay=ngay)
        got = m5["M2"][TEN_W[w]]["doan"]
        assert [(d["k_mo"], d["ket_qua"], d["k_ket"], d["tre"], d["ly_do"]) for d in got] == \
               [(d.k_mo, d.ket_qua, d.k_ket, d.tre if d.ket_qua == "xac_nhan" else None, d.ly_do) for d in doan], w


def test_M5_khac_M2_vi_VN100_khong_phai_VNMidcap(ket):
    a = [_doan_t(d) for d in _w(ket, 10)["doan"]]
    b = [_doan_t(d) for d in ket["da_khai"]["M5"]["VN30-VN100"]["M2"][TEN_W[10]]["doan"]]
    assert a != b


def test_M5_chi_xep_canh_nhau_khong_cot_hieu_hay_chenh(ket):
    def khoa(x):
        if isinstance(x, dict):
            for k, v in x.items():
                yield str(k)
                yield from khoa(v)
        elif isinstance(x, list):
            for v in x:
                yield from khoa(v)
    cam = ("chenh", "delta", "hieu_so", "khac_biet", "ktc", "khoang_tin_cay", "p_value", "z_score", "so_sanh", "kiem_dinh")
    for k in khoa({"da_khai": ket["da_khai"], "bao_kem": ket["bao_kem"]}):      # số của PHÉP ĐO; đối chứng của máy đo có `so_so_sanh` (đếm)
        assert not any(c in k.lower() for c in cam), k
    for k in khoa(ket):
        assert not any(c in k.lower() for c in ("ktc", "khoang_tin_cay", "p_value", "z_score", "kiem_dinh")), k


# ═════════════════════════════ 9. ĐỐI CHỨNG (i)–(vi) ═════════════════════════════════════════
def test_doi_chung_i_den_v_xanh_tren_hai_chuoi_dung_tay_va_co_ghi_so_dem(ket):
    dc = ket["doi_chung"]
    for ten in ("i", "ii", "iii", "iv", "v"):
        assert dc[ten]["dat"] is True, ten
    assert dc["vi"]["chi_bao"] is True
    assert dc["iii"]["so_t"] == N
    assert dc["iii"]["so_so_sanh"] == N * len(LUOI) * 2             # mọi t · năm ô w · hai cặp
    assert dc["i"]["so_doan"] > 0 and dc["ii"]["so_so_sanh"] > 0


def test_doi_chung_i_VN30_tu_ghep_moi_doan_xac_nhan_tre_0_o_moi_w(ket):
    i = ket["doi_chung"]["i"]
    assert set(i["theo_w"]) == set(TEN_W.values())
    assert all(v["so_doan"] == 3 and v["tat_ca_xac_nhan_tre_0"] for v in i["theo_w"].values())


def _ghep_goc():
    return D.ghep_cap


def _chay_dang_hong(monkeypatch, tha, **kw):
    monkeypatch.setattr(M.D, "ghep_cap", tha)
    return pytest.raises(M.DoiChungTruot)


def test_doi_chung_i_hong_thi_do_va_khong_ghi_file(monkeypatch, tmp_path):
    goc = _ghep_goc()

    def tha(a, b, w, *, ngay):
        r = goc(a, b, w, ngay=ngay)
        return tuple(dataclasses.replace(d, tre=1) if (a == b and d.ket_qua == "xac_nhan") else d for d in r)
    monkeypatch.setattr(M.D, "ghep_cap", tha)
    ra = tmp_path / "ra.json"
    with pytest.raises(M.DoiChungTruot) as e:
        M.chay_thu(_kq_chuan(), KY_CHUAN, ra)
    assert "i" in e.value.that_bai and not ra.exists(), "đối chứng trượt mà vẫn có file kết quả"


def test_doi_chung_ii_hong_thi_do(monkeypatch):
    goc = _ghep_goc()

    def tha(a, b, w, *, ngay):
        if a and b and a[0].k > b[0].k:
            return ()
        return goc(a, b, w, ngay=ngay)
    monkeypatch.setattr(M.D, "ghep_cap", tha)
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "ii" in e.value.that_bai


def test_doi_chung_iii_hong_thi_do_khi_bat_bien_khi_cat_bi_pha(monkeypatch):
    goc = _ghep_goc()

    def tha(a, b, w, *, ngay):
        return () if len(ngay) < N else goc(a, b, w, ngay=ngay)
    monkeypatch.setattr(M.D, "ghep_cap", tha)
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "iii" in e.value.that_bai


def test_doi_chung_iii_phai_di_qua_TUNG_hang_t_khong_lay_mau(monkeypatch):
    """Gác độ phủ: mỗi độ dài cắt 1..N đều được chạy lại qua phần 1 (không bỏ hàng nào)."""
    goc = C.doc_cau_truc
    dai = set()

    def doc(df, *a, **kw):
        dai.add(len(df))
        return goc(df, *a, **kw)
    monkeypatch.setattr(M.C, "doc_cau_truc", doc)
    M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert set(range(1, N + 1)) <= dai


def _doi_su_kien(monkeypatch, sua):
    goc = C.doc_cau_truc

    def doc(df, *a, **kw):
        r = goc(df, *a, **kw)
        return dataclasses.replace(r, su_kien=tuple(sua(e) for e in r.su_kien))
    monkeypatch.setattr(M.C, "doc_cau_truc", doc)


def _chi_choch_swing(sua):
    return lambda e: sua(e) if (e.cap == C.CAP_SWING and e.loai == C.CHOCH) else e


def test_doi_chung_iv_gia_dong_khong_khop_close_o_hang_biet_thi_do(monkeypatch):
    _doi_su_kien(monkeypatch, _chi_choch_swing(lambda e: dataclasses.replace(e, gia_dong=e.gia_dong + 10)))
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "iv" in e.value.that_bai and "gia_dong" in " ".join(e.value.that_bai["iv"])


def test_doi_chung_iv_kiem_MOI_lat_khong_chi_lat_dau_chi_sai_mot_lat_cuoi_van_do(monkeypatch):
    """Phần máy của (iv) chạy trên MỌI lật: chỉ làm hỏng lật CUỐI của VN30 (hàng 146) mà vẫn phải đỏ."""
    _doi_su_kien(monkeypatch, lambda e: dataclasses.replace(e, gia_dong=e.gia_dong + 10)
                 if (e.cap == C.CAP_SWING and e.loai == C.CHOCH and e.chi_so_biet == 146) else e)
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "iv" in e.value.that_bai and "hàng 146" in " ".join(e.value.that_bai["iv"])


def test_doi_chung_iv_close_khong_pha_moc_theo_dung_chieu_thi_do(monkeypatch):
    dao = {T: G, G: T}
    _doi_su_kien(monkeypatch, _chi_choch_swing(lambda e: dataclasses.replace(e, chieu=dao[e.chieu])))
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "iv" in e.value.that_bai and "chieu" in " ".join(e.value.that_bai["iv"])


def test_doi_chung_iv_gia_pivot_khong_khop_close_cua_bang_o_hang_cua_pivot_thi_do(monkeypatch):
    """Phần 1 chọn cực trị theo ĐÓNG CỬA (`Pivot.gia` = close của nến cực trị), nên máy so giá pivot với `close`, không với high/low."""
    def sua(e):
        return dataclasses.replace(e, pivot_bi_pha=dataclasses.replace(e.pivot_bi_pha, gia=e.pivot_bi_pha.gia + 7))
    _doi_su_kien(monkeypatch, _chi_choch_swing(sua))
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    lyd = " ".join(e.value.that_bai["iv"])
    assert "iv" in e.value.that_bai and "pivot" in lyd
    assert "không phá mốc" in lyd, "đỉnh nâng thêm 7 điểm thì close không còn phá nó: phép kiểm pha moc phai lên tiếng"


def test_doi_chung_iv_pha_moc_chi_hon_mot_phan_hai_nua_buoc_chi_so_van_do(monkeypatch):
    """Dung sai của chế độ chỉ số là 0,005 điểm (nửa của 2 chữ số thập phân): close vượt mốc 0,003 điểm chưa phải là phá."""
    def sua(e):
        gia = e.gia_dong - 0.003 if e.pivot_bi_pha.loai == C.DINH else e.gia_dong + 0.003
        return dataclasses.replace(e, pivot_bi_pha=dataclasses.replace(e.pivot_bi_pha, gia=gia))
    _doi_su_kien(monkeypatch, _chi_choch_swing(sua))
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "không phá mốc" in " ".join(e.value.that_bai["iv"])


def test_M4_it_hang_nen_giu_thi_van_bao_duoc_khong_phai_khong_bao_duoc():
    """Hai khe cách 2 hàng: 3 hàng nền được giữ. `khong_bao_duoc` chỉ khi KHÔNG hàng nào được giữ."""
    k = _do(_ky(_khe(60), _khe(62)))
    m4 = k["da_khai"]["M4"]["VN30-VNMidcap"]
    assert m4["mau_nen"]["n_giu"] == 3 and m4["khong_bao_duoc"] is None
    assert 4 not in {int(x.group(1)) for x in RE_KHONG_BAO.finditer(M.ve_ba_khoi(k))}


def test_doi_chung_iv_kiem_tay_in_close_quanh_ba_lat_co_dinh_va_noi_ro_can_nguoi_doc(ket):
    iv = ket["doi_chung"]["iv"]
    assert iv["can_nguoi_doc_truoc_khi_vao_STATE"] is True and iv["nhan"] == "kiểm tay"
    kt = iv["kiem_tay"]
    assert [x["lat"]["k"] for x in kt] == [71, 116, 146]               # đầu · giữa · cuối của VN30 trong cặp VN30–VNMidcap
    df = _chuoi(LEGS_A)
    for x in kt:
        k = x["lat"]["k"]
        assert [r["hang"] for r in x["hang_quanh"]] == list(range(k - 3, k + 2))
        assert [r["close"] for r in x["hang_quanh"]] == [float(df["close"].iloc[h]) for h in range(k - 3, k + 2)]
        assert [r["ngay"] for r in x["hang_quanh"]] == [NGAY[h] for h in range(k - 3, k + 2)]
    assert iv["so_lat_kiem_may"] == 6                                  # máy kiểm MỌI lật của cả hai chuỗi


def test_doi_chung_iv_chi_co_mot_lat_thi_van_chay_tat_ca_va_noi_chi_co_n_lat():
    a, b = _chuoi(LEGS_A).iloc[:100].reset_index(drop=True), _chuoi(LEGS_B).iloc[:100].reset_index(drop=True)
    k = M.do_tren_bang(_kq(a, b), _ky())
    iv = k["doi_chung"]["iv"]
    assert iv["dat"] is True and [x["lat"]["k"] for x in iv["kiem_tay"]] == [71]
    assert "chỉ có 1 lật" in iv["ghi_chu"]


def test_doi_chung_VN30_khong_co_lat_nao_thi_i_ii_iv_khong_kiem_duoc_exit_4_khong_xanh_suong():
    phang = _chuoi([(0, 169)])
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq(phang, _chuoi(LEGS_B)), _ky())
    sai = e.value.that_bai
    assert {"i", "ii", "iv"} <= set(sai) and any("không kiểm được" in x for x in sai["i"])


def test_doi_chung_v_hong_khi_phan_1_sua_bang_tai_cho(monkeypatch):
    goc = C.doc_cau_truc

    def doc(df, *a, **kw):
        r = goc(df, *a, **kw)
        df.loc[0, "close"] = df.loc[0, "close"] + 1.0                 # sửa đầu vào TẠI CHỖ
        return r
    monkeypatch.setattr(M.C, "doc_cau_truc", doc)
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert "v" in e.value.that_bai


def test_doi_chung_v_ghi_bam_truoc_va_sau_bang_nhau(ket):
    v = ket["doi_chung"]["v"]
    assert v["truoc"] == v["sau"] and set(v["truoc"]) >= {"VN30", "VNMidcap", "VN100"}
    assert v["truoc"]["VN30"] == M.bam_bang(_chuoi(LEGS_A))


def test_doi_chung_nhieu_cai_hong_thi_in_het_khong_dung_o_cai_dau(monkeypatch):
    monkeypatch.setattr(M.D, "ghep_cap", lambda *a, **kw: ())
    with pytest.raises(M.DoiChungTruot) as e:
        M.do_tren_bang(_kq_chuan(), KY_CHUAN)
    assert len(e.value.that_bai) >= 2


# ── (vi): chỉ báo, KHÔNG BAO GIỜ chặn ───────────────────────────────────────────────────────────
def _vn30_iboard(df):
    return CC.KetQuaChuoi(chuoi="VN30", nguon="iboard", ma="VN30", df=df)


def test_doi_chung_vi_giong_het_thi_moi_lat_khop_va_khong_chi_co_o_mot_ben():
    k = _do(KY_CHUAN, vn30_iboard=_vn30_iboard(_chuoi(LEGS_A)))
    b2 = k["bao_kem"]["B2"]
    assert b2["dung_duoc"] is True and len(b2["khop"]) == 3 and b2["chi_vndirect"] == [] and b2["chi_iboard"] == []
    assert k["doi_chung"]["vi"]["dat"] is True and k["doi_chung"]["vi"]["chi_bao"] is True


def test_doi_chung_vi_khac_nhau_van_KHONG_lam_do_chi_liet_ke_cho_khac():
    khac = _chuoi(LEGS_B)                                           # iBoard "trả" chuỗi khác hẳn
    k = _do(KY_CHUAN, vn30_iboard=_vn30_iboard(khac))
    b2 = k["bao_kem"]["B2"]
    assert b2["dung_duoc"] is True and (b2["chi_vndirect"] or b2["chi_iboard"])
    cung = {(x["ngay_biet"], x["chieu"]) for x in b2["khop"]}
    only_vd = {(x["ngay_biet"], x["chieu"]) for x in b2["chi_vndirect"]}
    only_ib = {(x["ngay_biet"], x["chieu"]) for x in b2["chi_iboard"]}
    assert not (cung & only_vd) and not (cung & only_ib) and not (only_vd & only_ib)
    assert len(cung) + len(only_vd) == 3                             # 3 lật VN30 ở VNDirect: khớp hoặc chỉ-VNDirect
    assert k["doi_chung"]["vi"]["dat"] is True


def test_doi_chung_vi_chi_so_sanh_tren_ngay_chung_iboard_ngan_hon():
    ib = _chuoi(LEGS_A).iloc[40:].reset_index(drop=True)
    k = _do(KY_CHUAN, vn30_iboard=_vn30_iboard(ib))
    b2 = k["bao_kem"]["B2"]
    assert b2["so_hang_chung"] == N - 40 and b2["dung_duoc"] is True


def test_doi_chung_vi_iboard_khong_dung_duoc_thi_ghi_ly_do_va_van_qua():
    hong = CC.KetQuaChuoi(chuoi="VN30", nguon=None, ma=None, df=None, da_thu=(("iboard", "4,74% nến có high = low = close"),))
    k = _do(KY_CHUAN, vn30_iboard=hong)
    b2 = k["bao_kem"]["B2"]
    assert b2["dung_duoc"] is False and "4,74%" in b2["ly_do"] and k["doi_chung"]["vi"]["dat"] is True


def test_doi_chung_vi_khong_truyen_iboard_thi_noi_khong_co_khong_doan():
    k = _do(KY_CHUAN)
    assert k["bao_kem"]["B2"]["dung_duoc"] is False and "không có bảng iBoard" in k["bao_kem"]["B2"]["ly_do"]


def test_http_chi_nguon_chi_cho_qua_url_cua_dung_nguon_va_khong_goi_http_that_voi_nguon_khac():
    goi = []

    def http(url, accept):
        goi.append(url)
        return {"ok": 1}
    chi_iboard = M.http_chi_nguon(http, ng.NGUON_IBOARD)
    assert chi_iboard(ng.NGUON_IBOARD.url("chi_so", "VN30", 1, 2), "*/*") == {"ok": 1}
    for nguon in (ng.NGUON_VNDIRECT, ng.NGUON_VPS):
        with pytest.raises(ng.NguonGiaLoi) as e:
            chi_iboard(nguon.url("chi_so", "VN30", 1, 2), "*/*")
        assert not isinstance(e.value, ng._LoiTam), "lỗi tạm sẽ bị thử lại; phải là lỗi cứng"
    assert len(goi) == 1


# ═════════════════════════════ 10. GHIM NGUỒN ═══════════════════════════════════════════════
def _ket_qua_nguon(**nguon):
    kq = _kq_chuan()
    return {ten: dataclasses.replace(r, **nguon.get(ten, {})) for ten, r in kq.items()}


def test_ghim_nguon_qua_khi_ca_ba_chuoi_vndirect_day_du():
    M.kiem_ghim_nguon(_kq_chuan())


@pytest.mark.parametrize("ten", ["VN30", "VNMidcap", "VN100"])
def test_ghim_nguon_chuoi_tu_nguon_khac_thi_dung_exit_5(ten):
    with pytest.raises(M.DuLieuKhongDung) as e:
        M.kiem_ghim_nguon(_ket_qua_nguon(**{ten: {"nguon": "iboard"}}))
    assert ten in str(e.value) and "vndirect" in str(e.value).lower()


def test_ghim_nguon_chuoi_khong_doc_duoc_thi_dung_va_noi_ly_do():
    hong = {"VNMidcap": {"nguon": None, "ma": None, "df": None, "da_thu": (("vndirect", "8,00% nến có high = low = close"),)}}
    with pytest.raises(M.DuLieuKhongDung) as e:
        M.kiem_ghim_nguon(_ket_qua_nguon(**hong))
    assert "VNMidcap" in str(e.value) and "8,00%" in str(e.value)


def test_ghim_nguon_lich_su_ngan_hon_cua_so_ghim_thi_dung():
    with pytest.raises(M.DuLieuKhongDung) as e:
        M.kiem_ghim_nguon(_ket_qua_nguon(VN100={"lich_su_ngan_hon": True}))
    assert "VN100" in str(e.value) and "lịch sử ngắn hơn" in str(e.value)


# ═════════════════════════════ 11. KẾT QUẢ: BA KHỐI, JSON ═══════════════════════════════════
def test_ban_dau_ghi_nguon_so_hang_ngay_dau_cuoi_bam_va_bao_kem_B3_la_dong_du_kien(ket):
    nd = ket["ban_dau"]["nguon"]
    assert nd["VN30"]["nguon"] == "vndirect" and nd["VN30"]["hang"] == N
    assert nd["VN30"]["dau"] == NGAY[0] and nd["VN30"]["cuoi"] == NGAY[-1]
    assert nd["VN30"]["bam"] == M.bam_bang(_chuoi(LEGS_A))
    assert ket["bao_kem"]["B3"] == CC.dong_du_kien(_kq_chuan())
    assert set(ket["ban_dau"]["cap"]) == {"VN30-VNMidcap", "VN30-VN100"}


def test_ve_ba_khoi_tieu_de_dung_thu_tu_va_dung_ma(ket):
    van = M.ve_ba_khoi(ket)
    tieu_de = re.findall(r"^### .*$", van, re.M)
    assert tieu_de == ["### Đã khai (M1, M2, M3, M4, M5)", "### Báo kèm (B1, B2, B3)", "### Sau khi nhìn"]
    khoi = re.split(r"^### ", van, flags=re.M)[1:]
    for m in ("M1", "M2", "M3", "M4", "M5"):
        assert f"**{m}**" in khoi[0] and f"**{m}**" not in khoi[1]
    for b in ("B1", "B2", "B3"):
        assert f"**{b}**" in khoi[1] and f"**{b}**" not in khoi[0]


def test_ve_ba_khoi_chi_doc_tu_JSON_doi_mot_so_thi_chu_doi_theo():
    k = _do(KY_CHUAN)
    sua = json.loads(json.dumps(k))
    sua["da_khai"]["M1"]["VN30-VNMidcap"]["VN30"]["n"] = 987
    sua["da_khai"]["M2"]["VN30-VNMidcap"][TEN_W[10]]["doan"][0]["tre"] = 654
    sua["bao_kem"]["B2"].update(so_hang_chung=321, dung_duoc=True)
    assert "987" not in M.ve_ba_khoi(k) and "987" in M.ve_ba_khoi(sua)
    assert "654" not in M.ve_ba_khoi(k) and "654" in M.ve_ba_khoi(sua)
    assert "321" in M.ve_ba_khoi(sua) and "321" not in M.ve_ba_khoi(k)


def test_ve_ba_khoi_liet_ke_tung_lat_va_noi_ro_phan_mau_bi_bo_o_M4(ket):
    van = M.ve_ba_khoi(ket)
    for k_, _ in LAT_A + LAT_B:
        assert NGAY[k_] in van
    assert "BỎ" in van and "kiểm tay" in van.lower()


def test_ket_qua_la_json_thuan_va_khong_chua_ky_hieu_ktc():
    k = _do(KY_CHUAN)
    s = json.dumps(k, ensure_ascii=False)
    assert json.loads(s) == k


# ═════════════════════════════ 12. CHẠY THỬ (khô) ═══════════════════════════════════════════
def test_chay_thu_ghi_dung_duong_nguoi_goi_cho_va_khong_cham_duong_chinh_thuc(tmp_path):
    ra = tmp_path / "thu" / "ra.json"
    ket_ = M.chay_thu(_kq_chuan(), KY_CHUAN, ra)
    assert ra.is_file() and json.loads(ra.read_text(encoding="utf-8")) == json.loads(json.dumps(ket_))
    assert ket_["che_do"] == "thu" and not M.DUONG_KET_QUA.exists()
    giu_nguyen_ket_qua_that()


@pytest.mark.parametrize("cach", ["thang", "cham_cham", "tuyet_doi_that"])
def test_chay_thu_TU_CHOI_ghi_vao_duong_chinh_thuc(cach, tmp_path):
    chinh = M.DUONG_KET_QUA
    chinh.parent.mkdir(parents=True, exist_ok=True)
    duong = {"thang": chinh, "cham_cham": chinh.parent / "x" / ".." / chinh.name,
             "tuyet_doi_that": chinh.parent.parent / "chinh_thuc" / chinh.name}[cach]
    with pytest.raises(ValueError, match="chinh thuc|chính thức"):
        M.chay_thu(_kq_chuan(), KY_CHUAN, duong)
    assert not chinh.exists()


def test_chay_thu_loi_doi_chung_khong_de_lai_file(monkeypatch, tmp_path):
    monkeypatch.setattr(M.D, "ghep_cap", lambda *a, **kw: ())
    ra = tmp_path / "ra.json"
    with pytest.raises(M.DoiChungTruot):
        M.chay_thu(_kq_chuan(), KY_CHUAN, ra)
    assert not ra.exists() and not pathlib.Path(str(ra) + ".dang-ghi").exists()


def test_chay_thu_dung_va_an_toan_ghi_khong_open_truc_tiep():
    cay = ast.parse(NGUON.read_text(encoding="utf-8"))
    goi = {n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "") for n in ast.walk(cay) if isinstance(n, ast.Call)}
    assert "ghi" in goi and "open" not in goi and "write_text" not in goi


# ═════════════════════════════ 13. CHẠY CHÍNH THỨC — CHỈ VỚI git VÀ http GIẢ ═════════════════
N_MANG = 300
NGAY_MANG = list(pd.bdate_range("2017-08-24", periods=N_MANG))
DEN_MANG = NGAY_MANG[-1].date()
SAU_DONG_CUA = pd.Timestamp(DEN_MANG).to_pydatetime().replace(hour=16)


def _ts(d):
    return int(pd.Timestamp(d).tz_localize("UTC").timestamp())


def _cot_mang(legs, bien=3.0, bat_dau="2017-08-24"):
    df = _chuoi(legs * 4, bat_dau=bat_dau, bien=bien).iloc[:N_MANG]
    return {"t": [_ts(d) for d in df["time"]], "o": list(df["open"]), "h": list(df["high"]), "l": list(df["low"]),
            "c": list(df["close"]), "v": [1000] * len(df)}, df


def _kho_mang(**ghi_de):
    vn30, df30 = _cot_mang(LEGS_A[:-1])
    vnm, dfm = _cot_mang(LEGS_B[:-1])
    vn100, df100 = _cot_mang(LEGS_C[:-1])
    kho = {("vndirect", "VN30"): vn30, ("vndirect", "VNMID"): vnm, ("vndirect", "VN100"): vn100,
           ("iboard", "VN30"): vn30, ("iboard", "VN100"): vn100,
           ("iboard", "VNMIDCAP"): {**vnm, "o": [x / 1000 for x in vnm["o"]], "h": [x / 1000 for x in vnm["h"]],
                                    "l": [x / 1000 for x in vnm["l"]], "c": [x / 1000 for x in vnm["c"]]}}
    kho.update(ghi_de)
    return kho, (df30, dfm, df100)


def _http_gia(kho, goi):
    def http(url, accept):
        ns = "vndirect" if "vndirect" in url else "iboard" if "iboard" in url else "vps"
        ma = re.search(r"symbol=([A-Za-z0-9]+)", url).group(1)
        goi.append((ns, ma))
        cot = kho.get((ns, ma), {"t": [], "o": [], "h": [], "l": [], "c": [], "v": []})
        return {"code": "SUCCESS", "data": cot} if ns == "iboard" else {"s": "ok", **cot}
    return http


def _chay(kho=None, goi=None, **kw):
    kho = _kho_mang()[0] if kho is None else kho
    goi = [] if goi is None else goi
    git = kw.pop("git", _git_gia(_van()))
    return M.chay_chinh_thuc(git=git, http=_http_gia(kho, goi), bay_gio=SAU_DONG_CUA, ky=kw.pop("ky", _ky()),
                             van_ban_cay=kw.pop("van_ban_cay", _van()), nghi=0.0, ngu=lambda s: None, **kw)


def test_chinh_thuc_cua_do_thi_KHONG_goi_mang_va_khong_ghi_file():
    goi = []
    with pytest.raises(M.CongTu) as e:
        _chay(goi=goi, git=_git_gia(_van(lenh=False)))
    assert goi == [] and not M.DUONG_KET_QUA.exists()
    assert any("khong neu nguyen van lenh" in x for x in e.value.ly_do)


def test_chinh_thuc_khi_cua_mo_chay_that_tren_bang_gia_ghi_dung_mot_file_va_tem_git():
    goi = []
    ket_ = _chay(goi=goi)
    assert M.DUONG_KET_QUA.is_file() and json.loads(M.DUONG_KET_QUA.read_text(encoding="utf-8")) == json.loads(json.dumps(ket_))
    assert ket_["che_do"] == "chinh_thuc" and ket_["lenh"] == M.LENH_CHINH_THUC
    assert ket_["ban_dau"]["git"] == {"head": "a" * 40, "origin_main": "b" * 40}
    assert {ns for ns, _ in goi} == {"vndirect", "iboard"}, "VNDirect cho phép đo; iBoard CHỈ cho đối chứng (vi)"
    assert {ma for ns, ma in goi if ns == "iboard"} == {"VN30"}
    assert sorted(ma for ns, ma in goi if ns == "vndirect") == ["VN100", "VN30", "VNMID"], "đối chứng (vi) KHÔNG được gọi VNDirect lần nữa"
    assert ket_["bao_kem"]["B2"]["dung_duoc"] is True


def test_chinh_thuc_ket_qua_bang_chay_phan_1_truc_tiep_tren_dung_bang_ma_nguon_tra():
    _, (df30, dfm, _) = _kho_mang()
    ket_ = _chay()
    lat = D.lat_tu_cau_truc(C.doc_cau_truc(df30, la_chi_so=True))
    got = ket_["da_khai"]["M1"]["VN30-VNMidcap"]["VN30"]["lat"]
    assert [(x["k"], x["chieu"]) for x in got] == [(x.k, x.chieu) for x in lat] and len(lat) >= 5


def test_chinh_thuc_chi_mot_lan_lan_hai_bi_cua_chan_vi_file_da_co():
    _chay()
    goi = []
    with pytest.raises(M.CongTu) as e:
        _chay(goi=goi)
    assert goi == [] and any("da co o cay lam viec" in x for x in e.value.ly_do)


def test_chinh_thuc_nguon_khong_phai_vndirect_thi_exit_5_va_khong_file():
    kho, _ = _kho_mang()
    del kho[("vndirect", "VNMID")]                                   # VNDirect mất VNMidcap -> chuoi_chi_so rơi xuống iBoard
    with pytest.raises(M.DuLieuKhongDung) as e:
        _chay(kho=kho)
    assert "VNMidcap" in str(e.value) and not M.DUONG_KET_QUA.exists()


def test_chinh_thuc_doi_chung_hong_thi_khong_file(monkeypatch):
    monkeypatch.setattr(M.D, "ghep_cap", lambda *a, **kw: ())
    with pytest.raises(M.DoiChungTruot):
        _chay()
    assert not M.DUONG_KET_QUA.exists()


def test_chinh_thuc_lan_bat_dau_loi_thi_khong_de_file_do():
    with pytest.raises(M.DuLieuKhongDung):
        _chay(kho={})                                                # không nguồn nào trả gì
    assert not M.DUONG_KET_QUA.exists()
    assert not pathlib.Path(str(M.DUONG_KET_QUA) + ".dang-ghi").exists(), "không để file tạm của va_an_toan.ghi"


def test_chinh_thuc_tu_choi_chay_duoi_pytest_voi_git_that_hay_http_that():
    with pytest.raises(M.CongTu) as e:
        M.chay_chinh_thuc()
    assert "pytest" in " ".join(e.value.ly_do)
    with pytest.raises(M.CongTu) as e1:
        M.chay_chinh_thuc(git=_git_gia(_van()))                       # thiếu http giả = sẽ dùng mạng thật
    assert "pytest" in " ".join(e1.value.ly_do), "phải bị RÀO pytest chặn, không phải bị cửa chặn vì lý do khác"
    with pytest.raises(M.CongTu) as e2:
        M.chay_chinh_thuc(http=lambda u, a: {})                       # thiếu git giả = sẽ dùng git thật
    assert "pytest" in " ".join(e2.value.ly_do)


# ═════════════════════════════ 14. DÒNG LỆNH ════════════════════════════════════════════════
def test_main_kiem_cua_cua_do_in_het_dieu_thieu_exit_3_va_khong_dung_mang(capsys):
    assert M.main(["--kiem-cua"], git=_git_gia(_van(lenh=False), ancestor=1), van_ban_cay=_van(lenh=False)) == M.THOAT_CUA
    ra = capsys.readouterr()
    assert "khong neu nguyen van lenh" in (ra.out + ra.err) and "khong phai to tien" in (ra.out + ra.err)


def test_main_kiem_cua_cua_mo_exit_0(capsys):
    assert M.main(["--kiem-cua"], git=_git_gia(_van()), van_ban_cay=_van(), ton_tai_cay=False) == M.THOAT_OK


def test_main_doi_so_sai_exit_2(capsys):
    assert M.main([]) == M.THOAT_DOI_SO
    assert M.main(["--chinh-thuc", "--kiem-cua"]) == M.THOAT_DOI_SO
    assert M.main(["--lung-tung"]) == M.THOAT_DOI_SO


def test_main_chinh_thuc_duoi_pytest_khong_tiem_thi_exit_3_khong_cham_mang_hay_git(capsys):
    assert M.main(["--chinh-thuc"]) == M.THOAT_CUA


def test_main_chinh_thuc_ma_thoat_cho_tung_loi(monkeypatch, capsys):
    kho, _ = _kho_mang()
    ok = dict(git=_git_gia(_van()), http=_http_gia(kho, []), bay_gio=SAU_DONG_CUA, ky=_ky(), van_ban_cay=_van(), nghi=0.0,
              ngu=lambda s: None)
    assert M.main(["--chinh-thuc"], **ok) == M.THOAT_OK
    assert M.main(["--chinh-thuc"], **ok) == M.THOAT_CUA                                    # lần hai: file đã có
    M.DUONG_KET_QUA.unlink()
    with monkeypatch.context() as mc:                                   # KHÔNG dùng monkeypatch.undo(): nó gỡ cả fixture tự động
        mc.setattr(M.D, "ghep_cap", lambda *a, **kw: ())
        assert M.main(["--chinh-thuc"], **ok) == M.THOAT_DOI_CHUNG
    assert M.DUONG_KET_QUA.parent.name == "chinh_thuc" and not M.DUONG_KET_QUA.exists()
    kho2, _ = _kho_mang()
    del kho2[("vndirect", "VNMID")]
    sai = dict(ok, http=_http_gia(kho2, []))
    assert M.main(["--chinh-thuc"], **sai) == M.THOAT_DU_LIEU


# ═════════════════════════════ 15. BỨC TƯỜNG VÀ NHẬP ════════════════════════════════════════
DUOC_NHAP = {"__future__", "argparse", "dataclasses", "datetime", "hashlib", "json", "pathlib", "re", "subprocess", "sys",
             "typing", "pandas", "cau_truc_gia", "chuoi_chi_so", "dow_hai_chi_so", "nguon_gia_cong_khai", "data_quality",
             "va_an_toan"}
CAM_NHAP = ("paper_", "master_agent", "analysis_agents", "ke_hoach_vao_lenh", "san_dau", "cham_bong", "run_daily",
            "sheets_store", "backtest", "do_dow_cau_truc", "scipy", "statistics", "numpy", "sklearn", "statsmodels")


def _nhap(duong):
    cay = ast.parse(pathlib.Path(duong).read_text(encoding="utf-8"))
    ra = set()
    for n in ast.walk(cay):
        if isinstance(n, ast.Import):
            ra |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module:
            ra.add(n.module)
    return ra


def test_dung_cu_chi_nhap_danh_sach_trang_va_khong_nhap_do_dow_cau_truc_hay_duong_do():
    nhap = _nhap(NGUON)
    goc = {m.split(".")[0] for m in nhap}
    assert goc <= DUOC_NHAP, sorted(goc - DUOC_NHAP)
    cam = sorted(m for m in nhap for c in CAM_NHAP if m.startswith(c))
    assert not cam, cam
    assert {"cau_truc_gia", "chuoi_chi_so", "dow_hai_chi_so"} <= goc, "dụng cụ phải đi qua ba mô-đun thật"


def test_gac_nhap_cat_duoc_import_do_dow_cau_truc_trong_cay_gia(tmp_path):
    (tmp_path / "x.py").write_text("import do_dow_cau_truc\nfrom tools.do_dow_cau_truc import y\nimport paper_trading\n", encoding="utf-8")
    nhap = _nhap(tmp_path / "x.py")
    cam = sorted(m for m in nhap for c in CAM_NHAP if m.startswith(c) or c in m)
    assert len(cam) >= 3


def test_dung_cu_khong_goi_dong_ho_o_cho_do_chi_o_cua_va_main():
    """`datetime.now`/`time.time` chỉ được ở nơi lấy `bay_gio` thật (chạy chính thức); lõi đo nhận mọi thứ qua tham số."""
    cay = ast.parse(NGUON.read_text(encoding="utf-8"))
    ham_do = {"do_tren_bang", "m4_tap", "giu_hang", "khe_hang", "doi_trang_thai", "khoang_trang_thai", "gia_tri_tung_hang"}
    for n in ast.walk(cay):
        if isinstance(n, ast.FunctionDef) and n.name in ham_do:
            for c in ast.walk(n):
                if isinstance(c, ast.Call):
                    f = c.func
                    ten = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
                    assert ten not in {"now", "today", "utcnow", "now_vn", "today_vn", "urlopen", "sleep", "perf_counter",
                                       "monotonic", "read_csv", "to_csv", "write_text", "read_text", "open", "print"}, (n.name, ten)


def test_buc_tuong_dow_hai_chi_so_cho_phep_dung_cu_nhap_no_va_go_phep_la_do():
    """Cửa nhập của BƯỚC 308: `tools/mo_ta_dow_hai_chi_so.py` nằm trong danh sách ĐƯỢC nhập `dow_hai_chi_so`; từ BƯỚC 309
    nó THẬT SỰ nhập, nên bỏ dòng cho phép là gác đỏ."""
    import test_dow_hai_chi_so_buc_tuong as BT
    assert "tools/mo_ta_dow_hai_chi_so.py" in BT.CHO_PHEP_NHAP
    nguoi = BT._nguoi_nhap(GOC)
    assert "tools/mo_ta_dow_hai_chi_so.py" in nguoi, "quần thể phải khác rỗng: dụng cụ phải nhập mô-đun"
    assert nguoi <= BT.CHO_PHEP_NHAP
    bo_phep = BT.CHO_PHEP_NHAP - {"tools/mo_ta_dow_hai_chi_so.py"}
    assert nguoi - bo_phep == {"tools/mo_ta_dow_hai_chi_so.py"}, "bỏ dòng cho phép thì dụng cụ thành người lạ: gác đỏ"


def test_phan_1_cho_phep_dung_cu_nhap_cau_truc_gia():
    import test_cau_truc_gia as TC
    assert "tools/mo_ta_dow_hai_chi_so.py" in TC.CHO_PHEP_NHAP


# ═════════════════════════════ 15b. TỆP KỲ RÀ SOÁT THẬT (`docs/ngay-ra-soat-ro-hose.json`) ═══════
#: Dữ liệu (không phải giá) nên bức tường ĐO 39 cho phép đọc. Nguồn: báo cáo `BAO-CAO.md` của lượt tra cứu BƯỚC 309.
DUONG_KY_THAT = GOC / "docs" / "ngay-ra-soat-ro-hose.json"
NGAY_DAI = [d.strftime("%Y-%m-%d") for d in pd.bdate_range("2017-08-24", "2026-11-20")]


@pytest.fixture(scope="module")
def ky_that():
    return json.loads(DUONG_KY_THAT.read_text(encoding="utf-8"))


def test_tep_ky_that_qua_schema_va_la_cua_BUOC_309(ky_that):
    assert M.DUONG_NGAY_RA_SOAT == DUONG_KY_THAT
    M.kiem_ky(ky_that)
    assert ky_that["ky"][0]["ky_ten"] == "2017-Q3" and ky_that["ky"][-1]["ky_ten"] == "2026-Q4"
    dinh_ky = [e for e in ky_that["ky"] if e["loai"] == "dinh_ky"]
    assert [e["ky_ten"] for e in dinh_ky] == sorted(e["ky_ten"] for e in dinh_ky) and len({e["ky_ten"] for e in dinh_ky}) == len(dinh_ky)
    assert [e["ky_ten"] for e in ky_that["ky"] if e["ngay_hieu_luc"] is None] == ["2017-Q4", "2018-Q4", "2021-Q2"]
    assert all(e["url"] for e in ky_that["ky"] if e["ngay_hieu_luc"] is not None)


def test_tep_ky_that_ba_dong_du_bao_dung_ba_ngay_va_so_dong_theo_nguon(ky_that):
    """BƯỚC 310 (người dùng 28/11/2026, phương án (a)): ba kỳ chỉ có bài DỰ BÁO mang `thu_cap_du_bao`; mọi `thu_cap` còn lại đếm.
    Lệnh: đếm `nguon_loai` trên tệp (đo 01/12/2026: `thu_cap` 33 · `thu_cap_du_bao` 3 · `khong_tim_duoc` 3 · `hose` 0)."""
    du_bao = [(e["ky_ten"], e["ngay_hieu_luc"]) for e in ky_that["ky"] if e["nguon_loai"] == "thu_cap_du_bao"]
    assert du_bao == [("2020-Q4", "2020-11-02"), ("2022-Q1", "2022-02-07"), ("2024-Q2", "2024-05-03")]
    theo_nguon = {n: sum(1 for e in ky_that["ky"] if e["nguon_loai"] == n) for n in M.NGUON_LOAI}
    assert theo_nguon == {"hose": 0, "thu_cap": 33, "thu_cap_du_bao": 3, "tinh_theo_luat": 0, "khong_tim_duoc": 3}
    assert len(ky_that["ky"]) == 39 and all(e["url"] for e in ky_that["ky"] if e["nguon_loai"] == "thu_cap_du_bao")


def test_tep_ky_that_hom_nay_giu_dung_cac_doan_tinh_tu_ngay_va_ba_dong_du_bao_cung_ba_ky_thieu_cat_bang(ky_that):
    """Đáp số tính TỪ NGÀY bằng tay, độc lập với `giu_hang`: khe đếm được = `thu_cap` có ngày; ba khe `thu_cap_du_bao` (2020-11-02,
    2022-02-07, 2024-05-03) là khe có ngày NHƯNG không đếm nên hàng kề chúng bỏ; ba kỳ thiếu (2017-Q4, 2018-Q4, 2021-Q2) cắt bảng.
    Hàng ĐÚNG ở khe đếm được kẹp giữa hai khe không đếm hay kỳ thiếu vẫn giữ (khoảng cách 0): 2021-02-01 và 2022-05-04."""
    tt = M.tom_tat_khe(ky_that)
    assert tt == {"tong": 38, "dem_duoc": 32, "thieu_ngay": 3, "khong_dem_theo_luat_nguon": 3}
    doan = [("2018-01-22", "2018-07-23"), ("2019-02-11", "2020-08-03"), ("2021-02-01", "2021-02-01"),
            ("2021-08-02", "2021-11-01"), ("2022-05-04", "2024-02-05"), ("2024-08-05", "2026-11-16")]
    mong = [t for t, d in enumerate(NGAY_DAI) if any(a <= d <= b for a, b in doan)]
    khe = M.khe_hang(NGAY_DAI, ky_that)
    giu = [t for t in range(len(NGAY_DAI)) if M.giu_hang(t, khe)[0]]
    assert giu == mong and len(giu) > 1000
    assert all(k.thu_cap for k in khe if k.dem_duoc) and sum(1 for k in khe if not k.dem_duoc) == 3


def test_tep_ky_that_tren_bang_tong_hop_M4_bao_duoc_va_mang_nhan_nguon_thu_cap(ky_that):
    """Bảng tổng hợp 170 hàng từ 2024-01-01: trong cửa sổ có ba khe (2024-02-05 đếm · 2024-05-03 `thu_cap_du_bao` không đếm ·
    2024-08-05 đếm) nên M4 BÁO được (không còn dòng *không báo được vì*) và mang nhãn *nguồn thứ cấp* với hai khe."""
    k = _do(ky_that)
    m4 = k["da_khai"]["M4"]["VN30-VNMidcap"]
    assert [(x["ngay_hieu_luc"], x["dem_duoc"]) for x in m4["khe"]] == [("2024-02-05", True), ("2024-05-03", False), ("2024-08-05", True)]
    assert m4["khong_bao_duoc"] is None and m4["mau_nen"]["n_giu"] == 2
    assert m4["nguon_thu_cap"] is True and m4["so_khe_thu_cap"] == 2
    van = M.ve_ba_khoi(k)
    assert not RE_KHONG_BAO.search(van) and "nguồn thứ cấp" in _doan_m4(van)


def test_tep_ky_that_neu_moi_ky_co_ngay_la_hose_thi_giu_dung_ba_doan_va_bo_hai_khoang_thieu(ky_that):
    """Kỳ không có ngày (2017-Q4, 2018-Q4, 2021-Q2) cắt bảng: hàng nằm giữa hai kỳ có ngày kề kỳ thiếu BỊ BỎ; dòng ngoài kỳ và kỳ
    trước bảng (2017-Q3) không làm khe. Đáp số tính TỪ NGÀY, độc lập với `giu_hang`."""
    ky = json.loads(json.dumps(ky_that))
    for e in ky["ky"]:
        if e["ngay_hieu_luc"] is not None and e["nguon_loai"] in ("thu_cap", "thu_cap_du_bao"):
            e["nguon_loai"] = "hose"
    khe = M.khe_hang(NGAY_DAI, ky)
    doan = [("2018-01-22", "2018-07-23"), ("2019-02-11", "2021-02-01"), ("2021-08-02", "2026-11-16")]
    mong = [t for t, d in enumerate(NGAY_DAI) if any(a <= d <= b for a, b in doan)]
    giu = [t for t in range(len(NGAY_DAI)) if M.giu_hang(t, khe)[0]]
    assert giu == mong and len(giu) > 1500


def test_tep_ky_that_bo_qua_ky_thieu_thi_giu_nhieu_hon_nen_dot_bien_do():
    ky = {"cap_nhat": "2026-11-28", "ghi_chu": "x", "ky": [dict(e, nguon_loai="hose") for e in
                                                             json.loads(DUONG_KY_THAT.read_text(encoding="utf-8"))["ky"] if e["ngay_hieu_luc"] is not None]}
    khe = M.khe_hang(NGAY_DAI, ky)
    giu_khong_thieu = sum(M.giu_hang(t, khe)[0] for t in range(len(NGAY_DAI)))
    ky2 = json.loads(DUONG_KY_THAT.read_text(encoding="utf-8"))
    for e in ky2["ky"]:
        if e["ngay_hieu_luc"] is not None:
            e["nguon_loai"] = "hose"
    giu_co_thieu = sum(M.giu_hang(t, M.khe_hang(NGAY_DAI, ky2))[0] for t in range(len(NGAY_DAI)))
    assert giu_khong_thieu > giu_co_thieu


# ═════════════════════════════ 16. KHÔNG CHẠM FILE THẬT ═════════════════════════════════════
def test_cuoi_cung_khong_test_nao_ghi_file_ket_qua_that():
    giu_nguyen_ket_qua_that()                          # nay tệp CÓ (BƯỚC 311): không test nào được đổi nó
