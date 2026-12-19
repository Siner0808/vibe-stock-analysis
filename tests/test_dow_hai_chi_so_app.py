"""Ô trạng thái cặp VN30 – VNMidcap trên app (BƯỚC 313, Dow phần 2, Lát 4, mốc B7; ĐO 39).

VÌ SAO FILE NÀY TỒN TẠI
───────────────────────
Lát 1–3 gác phần ĐỌC và phần ĐO. Lát 4 là phần NÓI: ô trên app là chỗ duy nhất một người đọc thấy kết quả của ĐO 39, nên
lỗi ở đây có bốn hình dạng khác:
  * ô nói một trạng thái khi một chuỗi KHÔNG đọc được (đặc tả, quy tắc dữ liệu 8a), hay khi một chuỗi đứng (8c, kiểm TỪNG
    chuỗi, không kiểm chuỗi muộn nhất: VNMidcap đứng 3 phiên mà VN30 còn mới sẽ hiện thành 8b + một trạng thái giả);
  * nến cuối chưa đóng lọt vào (8d): trạng thái cặp nhấp nháy theo giá trong phiên, tức vẽ lại;
  * màu sai nhãn (xanh cho "giảm", hay màu cho nhãn không phải "Đã xác nhận");
  * chân khối nêu số do tay gõ chứ không đọc từ `docs/do39-ket-qua.json`, hay lời hứa dự báo lọt vào một chuỗi hiển thị.

Hàm của khối được CHẠY THẬT bằng cách trích từ `app.py` bằng AST (tiền lệ `tests/test_cau_truc_gia_lat3.py`): không sao chép
công thức sang test, không nhập `app.py` (nó là kịch bản Streamlit). Mạng được thay ở ĐÚNG chỗ app đi qua
(`nguon_gia_cong_khai._http_json`, vì app truyền `http=None`), nên 8a chạy qua đường rơi nguồn thật của `chuoi_chi_so`.

`CHUA_BIET` (lịch giao dịch chỉ phủ tới `PHU_TOI` = 31/12/2027 từ BƯỚC 327, trước đó 2026; từ ngày sau biên nó không phủ ngày): người dùng 02/12/2026 chọn *"Vẫn hiện, kèm dòng
cảnh báo (Recommended)"*, tức ô vẫn hiện nhãn và thêm một dòng nhỏ; gác ở `test_lich_chua_phu_ngay_*`.
"""
from __future__ import annotations

import ast
import html
import json
import pathlib
import re
import sys
from datetime import date, datetime, timedelta

import pandas as pd
import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import cau_truc_gia as C  # noqa: E402
import chuoi_chi_so as CC  # noqa: E402
import dow_hai_chi_so as D  # noqa: E402
import lich_giao_dich as LG  # noqa: E402
import nguon_gia_cong_khai as ng  # noqa: E402

APP = GOC / "app.py"
KET_QUA = GOC / "docs" / "do39-ket-qua.json"
STATE = GOC / "docs" / "STATE.md"

SAU_DONG_CUA = datetime(2026, 12, 2, 16, 0)      # thứ Tư; lịch giao dịch phủ 2026


def _ngay_lam_viec_sau_bang() -> str:
    """Ngày làm việc đầu tiên SAU `PHU_TOI`, dẫn ra từ lịch (BƯỚC 327: bảng dời từ 2026-12-31
    sang 2027-12-31, ca "lịch chưa phủ ngày" dời theo; không gõ ngày)."""
    n = date.fromisoformat(LG.PHU_TOI) + timedelta(days=1)
    while n.weekday() >= 5:
        n += timedelta(days=1)
    return n.isoformat()
TRONG_PHIEN = datetime(2026, 12, 2, 10, 0)
CAM_LOI = ("dự báo", "tín hiệu mua", "tín hiệu bán", "khuyến nghị", "đáng mua", "xác nhận xu hướng chính")
CAM_TU_SE = re.compile(r"(?<!\w)sẽ(?!\w)")
DUOI_CHAN = "Chỉ mô tả quá khứ, không dự báo."
CAU_CHAN_DA_KY = ("ĐO 39 (02/12/2026, 8/2017–12/2026): ở cửa sổ 21 phiên, 7/23 lần một chỉ số lật được chỉ số kia xác nhận, "
                  "trễ trung vị 2 phiên. Chỉ mô tả quá khứ, không dự báo.")


# ── đọc app.py bằng AST ──────────────────────────────────────────────────────────────────────────────────
def _src() -> str:
    return APP.read_text(encoding="utf-8")


def _khoang(src: str) -> list[tuple[int, int]]:
    mo, ket = [], []
    for i, dong in enumerate(src.splitlines(), 1):
        t = dong.strip()
        if t == "# DOW2-BAT-DAU":
            mo.append(i)
        elif t == "# DOW2-KET-THUC":
            ket.append(i)
    assert len(mo) == len(ket) == 2, (mo, ket)
    assert all(a < b for a, b in zip(mo, ket)) and ket[0] < mo[1]
    return list(zip(mo, ket))


def _trong(n, khoang) -> bool:
    return hasattr(n, "lineno") and any(a <= n.lineno <= b for a, b in khoang)


def _cha(cay) -> dict:
    return {id(c): p for p in ast.walk(cay) for c in ast.iter_child_nodes(p)}


def _ten_trong_khoi(cay, khoang) -> set:
    """Tên GÁN hay ĐỊNH NGHĨA trong khối (biến cục bộ của biểu thức sinh, hàm con, lambda không tính)."""
    cha = _cha(cay)
    ra = set()
    for n in ast.walk(cay):
        if not _trong(n, khoang):
            continue
        p, trong_sinh = cha.get(id(n)), False
        while p is not None:
            trong_sinh |= isinstance(p, (ast.comprehension, ast.GeneratorExp, ast.ListComp, ast.Lambda, ast.FunctionDef))
            p = cha.get(id(p))
        if isinstance(n, ast.FunctionDef):
            ra.add(n.name)
        elif trong_sinh:
            continue
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            ra.add(n.id)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            ra.add(n.name)
    return ra


def _chuoi_trong_khoi(cay, khoang) -> list[str]:
    """Mọi hằng chuỗi (kể cả phần chữ của f-string và docstring) nằm trong khối."""
    return [n.value for n in ast.walk(cay) if _trong(n, khoang) and isinstance(n, ast.Constant) and isinstance(n.value, str)]


class _St:
    @staticmethod
    def cache_data(*a, **kw):
        return lambda f: f


def _nap_khoi(bay_gio: datetime = SAU_DONG_CUA) -> dict:
    """Chạy các `def` và các phép gán hằng của khối DOW2 thứ nhất, trong một không gian tên có thật các mô-đun."""
    src = _src()
    cay = ast.parse(src)
    a, b = _khoang(src)[0]
    ns = {"st": _St(), "_cc": CC, "_d2": D, "_lgd": LG, "_ctg2": C, "pd": pd, "_html": html, "json": json,
          "pathlib": pathlib, "now_vn": lambda: bay_gio, "__file__": str(APP)}
    for n in cay.body:
        if not (a <= n.lineno <= b):
            continue
        if isinstance(n, ast.FunctionDef) or (isinstance(n, ast.Assign) and not any(isinstance(x, ast.Call) for x in ast.walk(n.value))):
            exec(compile(ast.Module([n], []), "app_khoi_dow2", "exec"), ns)
    return ns


# ── dữ liệu tổng hợp: hai chuỗi chỉ số cùng đi qua phần 1 ────────────────────────────────────────────────
_BOS = ([20000 + 500 * i for i in range(21)] + [30000 - 500 * j for j in range(1, 9)]
        + [26000 + 500 * j for j in range(1, 15)] + [33000 - 500 * j for j in range(1, 9)]
        + [29000 + 500 * j for j in range(1, 10)] + [33500 - 500 * j for j in range(1, 17)]
        + [25500 + 500 * j for j in range(1, 5)])
_DONG = [x / 20 + 3 * r for r in range(4) for x in _BOS]        # 320 hàng, thang chỉ số ~ 1.000–1.700
N = len(_DONG)


def _df(cuoi: str, tre_hang: int, bien: float, he: float = 1.0, phang: int = 0) -> pd.DataFrame:
    """Một chuỗi kết thúc ở ngày `cuoi`; `tre_hang` = số hàng chuỗi này chậm hơn chuỗi gốc khi lật; `phang` = số hàng đi
    ngang thêm ở cuối (để lật cuối của chuỗi chậm nằm TRONG bảng khi độ trễ lớn)."""
    n = N + phang
    goc = _DONG + [_DONG[-1]] * phang
    ngay = pd.bdate_range(end=cuoi, periods=n)
    dong = [goc[min(max(i - tre_hang, 0), n - 1)] * he for i in range(n)]
    return pd.DataFrame({"time": ngay, "open": dong, "high": [c + bien for c in dong], "low": [c - bien for c in dong],
                         "close": dong})


def _kq(ten: str, df: pd.DataFrame) -> CC.KetQuaChuoi:
    return CC.KetQuaChuoi(chuoi=ten, nguon="vndirect", ma=ten.upper(), df=df)


def _gia_lay(monkeypatch, vn30: pd.DataFrame | None, vnmid: pd.DataFrame | None, goi=None):
    """Thay `chuoi_chi_so.lay_chuoi` (chỉ ở các test cần dựng ca lệch ngày; ca mạng dùng `_gia_mang`)."""
    def lay(chuoi, den, bay_gio, *, http, tham_chieu=None, **kw):
        if goi is not None:
            goi.append((chuoi, den, bay_gio, http, tham_chieu))
        df = {"VN30": vn30, "VNMidcap": vnmid}[chuoi]
        return CC.KetQuaChuoi(chuoi=chuoi, nguon=None, ma=None, df=None, da_thu=(("vndirect", "HTTP 500"),)) if df is None \
            else _kq(chuoi, df)
    monkeypatch.setattr(CC, "lay_chuoi", lay)


def _ts(ngay) -> int:
    return int(pd.Timestamp(ngay).tz_localize("UTC").timestamp())


def _gia_mang(monkeypatch, vn30: pd.DataFrame, vnmid: pd.DataFrame, hong=()):
    """Thay ĐÚNG đường mạng của app (`http=None` rơi về `nguon_gia_cong_khai._http_json`). `hong`: mảnh mã gây NguonGiaLoi."""
    kho = {"VN30": vn30, "VNMID": vnmid, "VNMIDCAP": vnmid}

    def http(url, accept):
        ma = re.search(r"symbol=([A-Za-z0-9]+)", url).group(1)
        if any(h in ma for h in hong):
            raise ng.NguonGiaLoi("HTTP 500")
        df = kho[ma]
        cot = {"t": [_ts(d) for d in df["time"]], "o": list(df["open"]), "h": list(df["high"]), "l": list(df["low"]),
               "c": list(df["close"]), "v": [1000] * len(df)}
        return {"code": "SUCCESS", "data": cot} if "iboard" in url else {"s": "ok", **cot}
    monkeypatch.setattr(ng, "_http_json", http)
    monkeypatch.setattr(ng, "NGHI_GIUA_LAN_GOI_GIAY", 0.0)


def _tinh(bay_gio=SAU_DONG_CUA) -> dict:
    return _nap_khoi(bay_gio)["_d2_tinh"]()


# ── 1. cấu trúc: hai khối, tên kết quả, vị trí ───────────────────────────────────────────────────────────
def test_hai_khoi_DOW2_dung_cap_khoi_dau_truoc_luoi_tin_hieu_khoi_sau_o_expander_dow_cu():
    src = _src()
    (a1, b1), (a2, b2) = _khoang(src)
    dong = src.splitlines()
    luoi = next(i for i, d in enumerate(dong, 1) if "Tín hiệu nhanh [" in d)
    assert b1 < luoi, "khối tính toán phải nằm trước lúc dựng lưới tín hiệu nhanh"
    ket_dow1 = [i for i, d in enumerate(dong, 1) if d.strip() == "# DOW-KET-THUC"]
    assert a2 > ket_dow1[-1], "ô expander mới phải nằm SAU expander cấu trúc giá của phần 1"
    assert "VN30–VNMidcap (toàn thị trường)" in "\n".join(dong[a2 - 1:b2])


def test_bon_alias_nhap_o_dau_file_va_chi_duoc_dung_trong_khoi():
    src = _src()
    cay = ast.parse(src)
    khoang = _khoang(src)
    nhap = {}
    for n in cay.body:
        if isinstance(n, ast.Import):
            for a in n.names:
                nhap[a.asname] = a.name
    assert {k: nhap.get(k) for k in ("_cc", "_d2", "_lgd", "_ctg2")} == {
        "_cc": "chuoi_chi_so", "_d2": "dow_hai_chi_so", "_lgd": "lich_giao_dich", "_ctg2": "cau_truc_gia"}
    for n in ast.walk(cay):
        if isinstance(n, ast.Name) and n.id in ("_cc", "_d2", "_lgd", "_ctg2"):
            assert _trong(n, khoang), f"`{n.id}` dùng NGOÀI khối DOW2 ở dòng {n.lineno}"


def test_bien_ket_qua_chi_nam_trong_khoi_va_o_html_chi_trong_f_string_cua_luoi():
    src = _src()
    cay = ast.parse(src)
    khoang = _khoang(src)
    ten = _ten_trong_khoi(cay, khoang)
    assert {"_d2_tinh", "_d2_kq", "_d2_chan", "o_dow2_html", "_d2_o_html", "_d2_lop"} <= ten, ten
    cha = _cha(cay)
    so_ngoai = 0
    for n in ast.walk(cay):
        if isinstance(n, ast.Name) and n.id in ten and not _trong(n, khoang):
            so_ngoai += 1
            assert n.id == "o_dow2_html", f"`{n.id}` (kết quả ĐO 39) xuất hiện NGOÀI khối DOW2, dòng {n.lineno}"
            p = cha[id(n)]
            while p is not None and not isinstance(p, ast.JoinedStr):
                p = cha.get(id(p))
            assert p is not None, "o_dow2_html ngoài khối phải chỉ nằm trong f-string của lưới tín hiệu nhanh"
    assert so_ngoai == 1, "đúng một chỗ ngoài khối: ô trong lưới tín hiệu nhanh"


def test_o_nam_cuoi_luoi_tin_hieu_nhanh_va_phan_1_khong_bi_chen():
    src = _src()
    mau = (r'<span class="sig-lbl">Khuyến nghị AI</span>\s*<span class="sig-val \{dyn_rec_cls\}">\{dyn_rec\}</span>\s*'
           r'</div>\s*\{o_dow2_html\}\s*</div>\s*"""')
    assert len(re.findall(mau, src)) == 1


def test_khoi_khong_cham_diem_ke_hoach_hay_lenh():
    src = _src()
    cay = ast.parse(src)
    khoang = _khoang(src)
    cam = {"result", "score", "dyn_rec", "dyn_rec_cls", "ke_hoach", "BUY_THRESHOLD", "san_gd", "run_full_analysis", "wy"}
    doc = {n.id for n in ast.walk(cay) if isinstance(n, ast.Name) and _trong(n, khoang)}
    assert doc & cam == set(), doc & cam
    assert "_ctg" not in doc, "khối DOW2 dùng alias riêng `_ctg2`: `_ctg` là của gác phần 1 (chỉ trong khối DOW)"


def test_expander_toan_thi_truong_nhan_chan_khoi_tu_bien_chan_cua_khoi_dau():
    src = _src()
    cay = ast.parse(src)
    a2, b2 = _khoang(src)[1]
    with_ = [n for n in ast.walk(cay) if isinstance(n, ast.With) and a2 <= n.lineno <= b2]
    assert len(with_) == 1
    goi = with_[0].items[0].context_expr
    assert isinstance(goi, ast.Call) and ast.unparse(goi.func) == "st.expander"
    assert isinstance(goi.args[0], ast.JoinedStr) and "toàn thị trường" in ast.unparse(goi.args[0])
    kw = {k.arg: k.value for k in goi.keywords}
    assert isinstance(kw["expanded"], ast.Constant) and kw["expanded"].value is False
    caption = [n for n in ast.walk(with_[0]) if isinstance(n, ast.Call) and ast.unparse(n.func) == "st.caption"]
    assert len(caption) == 1 and ast.unparse(caption[0].args[0]) == "_d2_chan"
    a1, b1 = _khoang(src)[0]
    gan = [n for n in cay.body if isinstance(n, ast.Assign) and a1 <= n.lineno <= b1
           and any(isinstance(t, ast.Name) and t.id == "_d2_chan" for t in n.targets)]
    assert len(gan) == 1 and ast.unparse(gan[0].value) == "_d2_doc_chan()"


# ── 2. gọi đúng tên thật của mô-đun, đúng cấu hình ghim ─────────────────────────────────────────────────
def test_app_goi_ten_that_cua_bon_mo_dun():
    cay = ast.parse(_src())
    dung = {}
    for n in ast.walk(cay):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in ("_cc", "_d2", "_lgd", "_ctg2"):
            dung.setdefault(n.value.id, set()).add(n.attr)
    mod = {"_cc": CC, "_d2": D, "_lgd": LG, "_ctg2": C}
    for ten, thuoc in dung.items():
        for t in thuoc:
            assert hasattr(mod[ten], t), f"app.py gọi `{ten}.{t}` mà mô-đun không có"
    assert {"lay_chuoi", "can_theo_giao", "KetQuaChuoi"} <= dung["_cc"]
    assert {"lat_tu_cau_truc", "ghep_cap", "trang_thai_cap_tai", "hien_thi", "XAC_NHAN"} <= dung["_d2"]
    assert {"chan_doan", "BANG_SAI", "NGUON_DUNG", "so_phien_giua"} <= dung["_lgd"]
    assert {"doc_cau_truc", "TANG", "GIAM"} <= dung["_ctg2"]


def test_phan_1_doc_o_che_do_chi_so_va_mac_dinh_atr_khong_ghi_de_tham_so():
    cay = ast.parse(_src())
    goi = [n for n in ast.walk(cay) if isinstance(n, ast.Call) and ast.unparse(n.func) == "_ctg2.doc_cau_truc"]
    assert len(goi) == 2, "mỗi chuỗi một lần đọc"
    for g in goi:
        assert len(g.args) == 1 and [(k.arg, ast.unparse(k.value)) for k in g.keywords] == [("la_chi_so", "True")], \
            "chỉ `la_chi_so=True`: ATR (2, 4), sàn, hệ số giá để mặc định như phép đo"


def test_cua_so_hien_thi_21_ghim_va_ghep_cap_dung_hang_so_do():
    ns = _nap_khoi()
    assert ns["_D2_W"] == 21
    cay = ast.parse(_src())
    goi = [n for n in ast.walk(cay) if isinstance(n, ast.Call) and ast.unparse(n.func) == "_d2.ghep_cap"]
    assert len(goi) == 1 and ast.unparse(goi[0].args[2]) == "_D2_W" and [k.arg for k in goi[0].keywords] == ["ngay"]
    tt = [n for n in ast.walk(cay) if isinstance(n, ast.Call) and ast.unparse(n.func) == "_d2.trang_thai_cap_tai"]
    assert len(tt) == 1 and ast.unparse(tt[0].args[1]) == "len(ngay) - 1", "trạng thái đọc ở HÀNG CUỐI của bảng đã căn"


def test_ket_qua_duoc_dem_300_giay_x2_khong_theo_ma_va_ttl_la_hang_so():
    cay = ast.parse(_src())
    ham = next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == "_d2_tinh")
    assert [ast.unparse(d) for d in ham.decorator_list] == ["st.cache_data(ttl=_D2_TTL_GIAY, show_spinner=False)"]
    assert ham.args.args == [] and ham.args.kwonlyargs == [], "thị trường chung: khoá bộ nhớ không phụ thuộc mã đang xem"
    assert _nap_khoi()["_D2_TTL_GIAY"] == 600


# ── 3. 8d: bỏ nến cuối chưa đóng; app đi qua mạng thật (http=None) ───────────────────────────────────────
def test_app_truyen_http_None_va_gio_tu_now_vn_cho_lay_chuoi():
    cay = ast.parse(_src())
    goi = [n for n in ast.walk(cay) if isinstance(n, ast.Call) and ast.unparse(n.func) == "_cc.lay_chuoi"]
    assert len(goi) == 2
    for g in goi:
        assert ast.unparse(g.args[2]) == "bay_gio" and any(k.arg == "http" and ast.unparse(k.value) == "None"
                                                           for k in g.keywords)
    ham = next(n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef) and n.name == "_d2_tinh")
    gan = [n for n in ast.walk(ham) if isinstance(n, ast.Assign) and any(getattr(t, "id", None) == "bay_gio"
                                                                        for t in n.targets)]
    assert len(gan) == 1 and ast.unparse(gan[0].value) == "now_vn()"


def test_VN30_di_truoc_khong_co_tham_chieu_VNMidcap_nhan_close_cua_VN30_de_qua_cong_do_lon(monkeypatch):
    goi = []
    a, b = _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1)
    _gia_lay(monkeypatch, a, b, goi)
    _tinh()
    assert [g[0] for g in goi] == ["VN30", "VNMidcap"], "đúng hai lượt tải, không có VN100"
    assert goi[0][4] is None and goi[1][4] is not None
    assert goi[1][4].equals(a.set_index("time")["close"]) and all(g[3] is None for g in goi)
    assert goi[0][2] == SAU_DONG_CUA and goi[0][1] == SAU_DONG_CUA.date()


def test_8d_nen_cuoi_chua_dong_bi_bo_va_nen_da_dong_duoc_giu(monkeypatch):
    _gia_mang(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1))
    trong = _tinh(TRONG_PHIEN)
    sau = _tinh(SAU_DONG_CUA)
    assert trong["ok"] and sau["ok"]
    assert trong["den_ngay"] == "2026-12-01", "10:00 ngày 02/12: nến 02/12 chưa đóng, phải bị bỏ"
    assert sau["den_ngay"] == "2026-12-02", "16:00: nến đã đóng, phải giữ"


# ── 4. màu: bốn nhãn × màu theo trạng thái, không theo chữ ───────────────────────────────────────────────
def _tt(gia_tri, chieu, ly_do=None, lead=D.LEAD_A, tre=2):
    return D.TrangThaiCap(gia_tri=gia_tri, chieu=chieu, k_biet=10, ngay_biet="2026-11-02", lead=lead,
                          tre=tre if gia_tri == D.XAC_NHAN else None, ly_do=ly_do, w=21,
                          con_lai=7 if gia_tri == D.DANG_CHO else None, k_mo=8, ngay_mo="2026-10-29")


CA_MAU = [
    (_tt(D.XAC_NHAN, C.TANG), "Đã xác nhận · tăng", "pos"),
    (_tt(D.XAC_NHAN, C.GIAM), "Đã xác nhận · giảm", "neg"),
    (_tt(D.DANG_CHO, C.TANG), "Đang chờ · tăng", "neu"),
    (_tt(D.DANG_CHO, C.GIAM), "Đang chờ · giảm", "neu"),
    (_tt(D.KHONG_XAC_NHAN, C.TANG, D.HET_HAN), "Không xác nhận · tăng", "neu"),
    (_tt(D.KHONG_XAC_NHAN, C.GIAM, D.HET_HAN), "Không xác nhận · giảm", "neu"),
    (_tt(D.KHONG_XAC_NHAN, None, D.BEN_KIA_NGUOC), "Không xác nhận · trái chiều", "neu"),
    (D.TrangThaiCap(D.CHUA_DU, None, None, None, None, None, None, None, None, None, None), "Chưa đủ bằng chứng", "neu"),
]


@pytest.mark.parametrize("tt,nhan,lop", CA_MAU)
def test_nhan_va_mau_cua_tung_trang_thai(tt, nhan, lop):
    ns = _nap_khoi()
    ht = D.hien_thi(tt, "VN30", "VNMidcap")
    assert ht.tieu_de == nhan
    assert ns["_d2_lop"](tt.gia_tri, tt.chieu) == lop
    o = ns["_d2_o_html"](ht.tieu_de, ns["_d2_lop"](tt.gia_tri, tt.chieu), (ht.mo_ta,))
    assert f'<span class="sig-val {lop}">{html.escape(nhan)}</span>' in o


def test_chi_hai_nhan_co_mau_va_do_la_da_xac_nhan_khong_phai_cac_nhan_khac():
    ns = _nap_khoi()
    mau = {n: ns["_d2_lop"](t.gia_tri, t.chieu) for t, n, _ in CA_MAU}
    assert sorted(n for n, m in mau.items() if m != "neu") == ["Đã xác nhận · giảm", "Đã xác nhận · tăng"]
    assert ns["_d2_lop"](D.XAC_NHAN, None) == "neu", "xác nhận mà không chiều: không đoán màu"


def test_o_html_la_mot_dong_thoat_ky_tu_va_chiem_ca_hai_cot():
    ns = _nap_khoi()
    s = ns["_d2_o_html"]("A<b>", "pos", ("x & y", 'z"'))
    assert "\n" not in s and "<b>" not in s and "&amp;" in s and "grid-column" in s
    assert s.count('class="sig-sub"') == 2 and s.startswith('<div class="sig-item"')


# ── 5. quy tắc dữ liệu 8a · 8b · 8c · BANG_SAI ──────────────────────────────────────────────────────────
class _DaGhepCap(BaseException):
    """Kế thừa `BaseException`: khối của app bắt `Exception` để ô không làm hỏng trang, và ở đó nó sẽ nuốt một AssertionError."""


def _khong_ghep(monkeypatch):
    def no(*a, **k):
        raise _DaGhepCap("không được suy trạng thái cặp khi một chuỗi không đọc được / đứng")
    monkeypatch.setattr(D, "ghep_cap", no)


def test_8a_mat_VNMidcap_noi_ro_tung_nguon_va_khong_suy_trang_thai_tu_chuoi_con_lai(monkeypatch):
    _gia_mang(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1), hong=("VNMID",))
    _khong_ghep(monkeypatch)
    kq = _tinh()
    assert kq["ok"] is False and kq["tieu_de"] == "Không đọc được" and kq["lop"] == "neu" and kq["lat"] == ()
    assert kq["mo_ta"] == ("Không đọc được: VNMidcap — đã thử VNDirect (HTTP 500), iBoard (HTTP 500), VPS (HTTP 500)")


def test_8a_mat_VN30_thi_hai_chuoi_deu_khong_doc_duoc_vi_khong_co_thang_de_kiem(monkeypatch):
    _gia_mang(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1), hong=("VN30",))
    _khong_ghep(monkeypatch)
    kq = _tinh()
    assert kq["ok"] is False and kq["mo_ta"].startswith("Không đọc được: VN30 — đã thử VNDirect (HTTP 500)")
    assert "VNMidcap — không đọc được VN30" in kq["mo_ta"]


def test_8b_hai_ngay_cuoi_khac_nhau_doc_toi_ngay_chung_va_ghi_so_phien_chua_dung(monkeypatch):
    _gia_lay(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-12-01", 3, 0.7, 1.1))
    kq = _tinh()
    assert kq["ok"] and kq["den_ngay"] == "2026-12-01"
    assert "VN30 có thêm 1 phiên chưa dùng" in kq["phu"]


@pytest.mark.parametrize("cuoi_vnmid,tre", [("2026-12-01", 1), ("2026-11-30", 2), ("2026-11-27", 3)])
def test_8c_kiem_tung_chuoi_dung_ngay_khi_tre_tu_2_phien(monkeypatch, cuoi_vnmid, tre):
    """Biên: 1 phiên chậm còn đọc được (8b); từ 2 phiên là nguồn đứng. VN30 vẫn mới: kiểm bằng chuỗi muộn nhất sẽ sót."""
    _gia_lay(monkeypatch, _df("2026-12-02", 0, 0.5), _df(cuoi_vnmid, 3, 0.7, 1.1))
    kq = _tinh()
    if tre < 2:
        assert kq["ok"]
        return
    ngay_vn = f"{cuoi_vnmid[8:10]}/{cuoi_vnmid[5:7]}/{cuoi_vnmid[:4]}"
    assert kq["ok"] is False and kq["tieu_de"] == "Không đọc được" and kq["lat"] == ()
    assert kq["mo_ta"] == f"Không đọc được: nguồn đứng — VNMidcap dừng ở {ngay_vn}, trễ {tre} phiên so với lịch"
    assert "VN30" not in kq["mo_ta"] and "có thêm" not in kq["mo_ta"] and "phu" in kq and kq["phu"] == (kq["ly_do"],)


def test_8c_chuoi_VN30_dung_va_ca_hai_cung_dung_deu_goi_ten(monkeypatch):
    _gia_lay(monkeypatch, _df("2026-11-27", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1))
    kq = _tinh()
    assert kq["ok"] is False and "VN30 dừng ở 27/11/2026, trễ 3 phiên" in kq["mo_ta"] and "VNMidcap" not in kq["mo_ta"]
    _gia_lay(monkeypatch, _df("2026-11-27", 0, 0.5), _df("2026-11-30", 3, 0.7, 1.1))
    kq = _tinh()
    assert "VN30 dừng ở 27/11/2026, trễ 3 phiên" in kq["mo_ta"] and "VNMidcap dừng ở 30/11/2026, trễ 2 phiên" in kq["mo_ta"]


def test_8c_nguon_dung_khong_suy_trang_thai(monkeypatch):
    _gia_lay(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-11-27", 3, 0.7, 1.1))
    _khong_ghep(monkeypatch)
    assert _tinh()["ok"] is False


def test_BANG_SAI_nen_vao_ngay_lich_goi_la_nghi_thi_khong_doc_duoc_khong_hien_trang_thai(monkeypatch):
    sat = pd.Timestamp("2026-11-28")                                        # thứ Bảy: bảng lịch nói NGHỈ
    vnmid = _df("2026-11-27", 3, 0.7, 1.1)
    vnmid = pd.concat([vnmid, vnmid.iloc[[-1]].assign(time=sat)], ignore_index=True)
    assert LG.co_phien("2026-11-28") is False
    _gia_lay(monkeypatch, _df("2026-12-02", 0, 0.5), vnmid)
    _khong_ghep(monkeypatch)
    kq = _tinh()
    assert kq["ok"] is False and kq["tieu_de"] == "Không đọc được"
    assert kq["mo_ta"] == "Không đọc được: lịch giao dịch mâu thuẫn dữ liệu ở 28/11/2026"


def test_BANG_SAI_thang_nguon_dung_khi_ca_hai_cung_xay_ra(monkeypatch):
    sat = pd.Timestamp("2026-11-28")
    vnmid = _df("2026-11-27", 3, 0.7, 1.1)
    vnmid = pd.concat([vnmid, vnmid.iloc[[-1]].assign(time=sat)], ignore_index=True)
    _gia_lay(monkeypatch, _df("2026-11-20", 0, 0.5), vnmid)                 # VN30 cũng đứng; lịch sai thì mọi phán quyết vô giá trị
    assert "mâu thuẫn" in _tinh()["mo_ta"]


def test_ngoai_le_bat_ngo_thanh_khong_doc_duoc_chu_khong_lam_hong_trang(monkeypatch):
    def hong(*a, **k):
        raise RuntimeError("mạng hỏng giữa chừng")
    monkeypatch.setattr(CC, "lay_chuoi", hong)
    kq = _tinh()
    assert kq["ok"] is False and kq["tieu_de"] == "Không đọc được" and "RuntimeError" in kq["mo_ta"] and kq["lat"] == ()


# ── 5b. lịch không phủ ngày (CHUA_BIET): người dùng chọn "Vẫn hiện, kèm dòng cảnh báo" ─────────────────────
CANH_BAO_LICH = "chưa đối chiếu được độ tươi: lịch giao dịch chưa phủ ngày này"


def test_lich_chua_phu_ngay_van_hien_nhan_va_them_mot_dong_canh_bao(monkeypatch):
    ngay = _ngay_lam_viec_sau_bang()
    sau_2026 = datetime.fromisoformat(ngay).replace(hour=16)      # tên cũ giữ: "sau lịch", nay là sau 2027
    assert LG.chan_doan(ngay, ngay)[0] == LG.CHUA_BIET, "ca dựng phải nằm NGOÀI phạm vi lịch"
    assert LG.chan_doan("2027-01-05", "2027-01-05")[0] == LG.OK, "01/2027 nay nằm TRONG lịch (BƯỚC 327)"
    a, b = _df(ngay, 0, 0.5), _df(ngay, 3, 0.7, 1.1)
    _gia_lay(monkeypatch, a, b)
    kq = _tinh(sau_2026)
    ngay_idx = [x.strftime("%Y-%m-%d") for x in a["time"]]
    nhan = D.hien_thi(D.trang_thai_cap_tai(D.ghep_cap(_lat_ngay(a), _lat_ngay(b), 21, ngay=ngay_idx), len(ngay_idx) - 1),
                      "VN30", "VNMidcap")
    assert kq["ok"] is True and kq["tieu_de"] == nhan.tieu_de and kq["tieu_de"] != "Không đọc được"
    assert kq["phu"] == (nhan.mo_ta, CANH_BAO_LICH)
    assert CANH_BAO_LICH in kq["dong"] and kq["dong"].index(CANH_BAO_LICH) == 2 and kq["dong"][-2:] == kq["lat"]


def test_lich_co_phu_ngay_thi_khong_co_dong_canh_bao(monkeypatch):
    _gia_lay(monkeypatch, _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1))
    kq = _tinh()
    assert LG.chan_doan("2026-12-02", "2026-12-02")[0] == LG.OK
    assert CANH_BAO_LICH not in kq["dong"] and all(CANH_BAO_LICH not in p for p in kq["phu"])
    ns = _nap_khoi()
    assert ns["_D2_CANH_BAO_LICH"] == CANH_BAO_LICH


# ── 6. ca đọc được: trạng thái, ngày lật gần nhất, cửa sổ 21 ───────────────────────────────────────────
def _lat_ngay(df: pd.DataFrame):
    return D.lat_tu_cau_truc(C.doc_cau_truc(df, la_chi_so=True))


def test_ca_doc_duoc_hien_trang_thai_cua_so_21_va_ngay_lat_gan_nhat_cua_tung_chi_so(monkeypatch):
    a, b = _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1)
    _gia_lay(monkeypatch, a, b)
    kq = _tinh()
    la, lb = _lat_ngay(a), _lat_ngay(b)
    assert kq["ok"] and kq["tieu_de"] == "Đã xác nhận · giảm" and kq["lop"] == "neg"
    ngay = lambda x: f"{x.ngay[8:10]}/{x.ngay[5:7]}/{x.ngay[:4]}"      # noqa: E731
    assert la[-1].chieu == C.GIAM and lb[-1].chieu == C.GIAM and la[-2].chieu == C.TANG
    ngay_idx = [x.strftime("%Y-%m-%d") for x in a["time"]]
    cho_doi = D.hien_thi(D.trang_thai_cap_tai(D.ghep_cap(la, lb, 21, ngay=ngay_idx), len(ngay_idx) - 1), "VN30", "VNMidcap")
    assert kq["mo_ta"] == cho_doi.mo_ta and "VNMidcap theo sau VN30" in kq["mo_ta"], "VN30 là chuỗi A, VNMidcap là chuỗi B"
    assert kq["lat"] == (f"VN30: đảo chiều swing gần nhất xuống, biết ngày {ngay(la[-1])}",
                         f"VNMidcap: đảo chiều swing gần nhất xuống, biết ngày {ngay(lb[-1])}")
    assert ngay(la[-1]) != ngay(la[0]) and ngay(la[-1]) != ngay(la[-2]), "phải là lật CUỐI, không phải đầu hay kế cuối"
    assert kq["dong"][-2:] == kq["lat"] and any(f"đọc tới 02/12/2026" in d for d in kq["dong"])


def test_cua_so_21_that_su_chay_tre_30_hang_la_het_han_chu_khong_xac_nhan(monkeypatch):
    """Với `w = None` cùng bảng này ra 'Đã xác nhận'; nếu app đọc nhầm ô không giới hạn thì gác này đỏ."""
    a, b = _df("2026-12-02", 0, 0.5, phang=60), _df("2026-12-02", 30, 0.7, 1.1, phang=60)
    la, lb = _lat_ngay(a), _lat_ngay(b)
    ngay = [x.strftime("%Y-%m-%d") for x in a["time"]]
    cuoi = lambda w: D.hien_thi(D.trang_thai_cap_tai(D.ghep_cap(la, lb, w, ngay=ngay), len(ngay) - 1), "VN30", "VNMidcap").tieu_de  # noqa: E731
    assert cuoi(None) != cuoi(21), "ca dựng không phân biệt được w = 21 với không giới hạn: gác vô dụng"
    _gia_lay(monkeypatch, a, b)
    assert _tinh()["tieu_de"] == cuoi(21)


def test_chua_co_lat_nao_noi_thang(monkeypatch):
    phang = pd.DataFrame({"time": pd.bdate_range(end="2026-12-02", periods=60), "open": 1000.0, "high": 1001.0,
                          "low": 999.0, "close": 1000.0})
    _gia_lay(monkeypatch, phang, phang.assign(close=1100.0, open=1100.0, high=1101.0, low=1099.0))
    kq = _tinh()
    assert kq["ok"] and kq["tieu_de"] == "Chưa đủ bằng chứng"
    assert kq["lat"] == ("VN30: chưa có đảo chiều swing nào", "VNMidcap: chưa có đảo chiều swing nào")


# ── 7. chân khối: số đọc từ JSON, nêu ĐO 39 ─────────────────────────────────────────────────────────────
def _ket_qua() -> dict:
    return json.loads(KET_QUA.read_text(encoding="utf-8"))


def test_chan_khoi_dung_cau_nguoi_dung_chon_va_so_khop_JSON():
    ns = _nap_khoi()
    chan = ns["_d2_doc_chan"]()
    assert chan == CAU_CHAN_DA_KY and "ĐO 39" in chan and chan.endswith(DUOI_CHAN)
    d = _ket_qua()
    m2 = d["da_khai"]["M2"]["VN30-VNMidcap"]["21"]
    assert (m2["xac_nhan"], m2["n_doan"], m2["trung_vi_tre"]) == (7, 23, 2)
    assert f"{m2['xac_nhan']}/{m2['n_doan']} lần" in chan and f"trung vị {m2['trung_vi_tre']} phiên" in chan
    ban = d["ban_dau"]["nguon"]
    assert (ban["VN30"]["dau"], ban["VNMidcap"]["dau"], d["ban_dau"]["cap"]["VN30-VNMidcap"]["ngay_cuoi_chung"]) == (
        "2017-08-24", "2017-08-24", "2026-12-01")


def test_chan_khoi_doc_so_tu_du_lieu_khong_go_tay():
    ns = _nap_khoi()
    d = _ket_qua()
    d["da_khai"]["M2"]["VN30-VNMidcap"]["21"].update(xac_nhan=3, n_doan=11, trung_vi_tre=5)
    d["ban_dau"]["nguon"]["VN30"]["dau"] = "2019-03-04"
    d["ban_dau"]["nguon"]["VNMidcap"]["dau"] = "2018-01-02"
    d["ban_dau"]["cap"]["VN30-VNMidcap"]["ngay_cuoi_chung"] = "2027-01-15"
    chan = ns["_d2_chan_tu"](d)
    assert chan == ("ĐO 39 (02/12/2026, 3/2019–1/2027): ở cửa sổ 21 phiên, 3/11 lần một chỉ số lật được chỉ số kia xác nhận, "
                    "trễ trung vị 5 phiên. Chỉ mô tả quá khứ, không dự báo.")


def test_chan_khoi_khi_khong_doc_duoc_tep_ket_qua_khong_bia_so(monkeypatch, tmp_path):
    ns = _nap_khoi()
    ns["__file__"] = str(tmp_path / "app.py")                                # docs/do39-ket-qua.json không có ở đó
    chan = ns["_d2_doc_chan"]()
    assert chan.startswith("ĐO 39") and "không đọc được" in chan and not re.search(r"\d+/\d+ lần", chan)
    d = _ket_qua()
    del d["da_khai"]["M2"]["VN30-VNMidcap"]["21"]["xac_nhan"]
    assert not re.search(r"\d+/\d+ lần", ns["_d2_chan_tu"](d))


def test_ngay_chay_trong_chan_khoi_trung_ngay_o_dau_muc_BUOC_311_cua_STATE():
    ns = _nap_khoi()
    dau = next(d for d in STATE.read_text(encoding="utf-8").splitlines() if d.startswith("## BƯỚC 311 —"))
    assert ns["_D2_NGAY_CHAY"] in dau


# ── 8. gác lời ───────────────────────────────────────────────────────────────────────────────────────────
def _vi_pham(chuoi, mien=()):
    ra = []
    for s in chuoi:
        t = s.lower()
        for m in mien:
            t = t.replace(m.lower(), "")
        co = [c for c in CAM_LOI if c in t] + (["sẽ"] if CAM_TU_SE.search(t) else [])
        if co:
            ra.append((s, co))
    return ra


def test_cong_cu_gac_loi_bat_dung_va_khong_bat_nham():
    xau = ["Mã này sẽ tăng", "Dự báo xu hướng", "tín hiệu mua rõ", "Tín hiệu bán", "khuyến nghị giữ", "đáng mua",
           "xác nhận xu hướng chính", "Chuỗi này dự báo giá"]
    lanh = ["Đọc cấu trúc giá, không phản biện.", "sẽm", "phiên", "Chưa đủ bằng chứng", "xác nhận 23/11/2026"]
    assert [v[0] for v in _vi_pham(xau)] == xau
    assert _vi_pham(lanh) == []
    assert _vi_pham([DUOI_CHAN]) != [] and _vi_pham([DUOI_CHAN], (DUOI_CHAN,)) == []


def test_loi_trong_khoi_dow2_khong_hua_du_bao_chi_duoi_chan_duoc_nhac_toi_du_bao():
    src = _src()
    chuoi = _chuoi_trong_khoi(ast.parse(src), _khoang(src))
    assert len(chuoi) > 15, "quần thể phải khác rỗng"
    assert sum(DUOI_CHAN in s for s in chuoi) == 1 and "_D2_DUOI_CHAN" in _nap_khoi()
    assert _nap_khoi()["_D2_DUOI_CHAN"] == DUOI_CHAN
    assert _vi_pham(chuoi, (DUOI_CHAN,)) == []


def test_chuoi_sinh_ra_o_moi_nhanh_khong_hua_du_bao(monkeypatch):
    """Cả những chuỗi ghép lúc chạy (ngày, tên chuỗi, lý do)."""
    ns = _nap_khoi()
    chuoi = [ns["_d2_doc_chan"]()]
    chuoi += [ns["_d2_dong_lat"]("VN30", ()), ns["_d2_dong_lat"]("VN30", (D.Lat(3, "2026-11-02", C.TANG),)),
              ns["_d2_dong_lat"]("VN30", (D.Lat(3, "2026-11-02", C.GIAM),))]
    for tt, _, _ in CA_MAU:
        ht = D.hien_thi(tt, "VN30", "VNMidcap")
        chuoi += [ht.tieu_de, ht.mo_ta]
    a, b = _df("2026-12-02", 0, 0.5), _df("2026-12-02", 3, 0.7, 1.1)
    for vn30, vnmid in ((a, b), (_df("2026-12-02", 0, 0.5), _df("2026-12-01", 3, 0.7, 1.1)),
                        (_df("2026-12-02", 0, 0.5), _df("2026-11-27", 3, 0.7, 1.1)),
                        (_df("2026-11-27", 0, 0.5), _df("2026-11-27", 3, 0.7, 1.1))):
        _gia_lay(monkeypatch, vn30, vnmid)
        kq = ns["_d2_tinh"]()
        chuoi += [kq["tieu_de"], kq["mo_ta"], *kq["phu"], *kq["dong"], *kq["lat"]]
    _gia_lay(monkeypatch, None, b)
    kq = ns["_d2_tinh"]()
    chuoi += [kq["tieu_de"], kq["mo_ta"]]
    ngay_sau = _ngay_lam_viec_sau_bang()
    ns_2027 = _nap_khoi(datetime.fromisoformat(ngay_sau).replace(hour=16))
    _gia_lay(monkeypatch, _df(ngay_sau, 0, 0.5), _df(ngay_sau, 3, 0.7, 1.1))
    kq = ns_2027["_d2_tinh"]()
    chuoi += [kq["tieu_de"], kq["mo_ta"], *kq["phu"], *kq["dong"], *kq["lat"]]
    assert len(chuoi) > 30
    assert _vi_pham(chuoi, (DUOI_CHAN,)) == []
    assert [s for s in chuoi if re.search(r"(?<![\w-])[a-z][a-z0-9]*_[a-z0-9_]+(?![\w-])", s)] == [], "định danh nội bộ lộ ra"
