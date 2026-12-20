"""Gác cho tab "🏟️ Sân đấu" (BƯỚC 257, Lát 4 của C1; `docs/thiet-ke-c1-san-dau.md` mục 10.1 và 11, gác G6).

Tab CHỈ ĐỌC và CHỈ IN: không nút ghi, không đẩy Sheets, không ghi file; mọi KTC là chuỗi do `san_dau.dinh_dang_ktc` ghép
(nơi DUY NHẤT có "95%", luôn kèm độ phủ đo được); biểu ngữ không tắt được. Cộng:
  · đường đọc Sheets MỚI (`sheets_store.doc_quyet_dinh_san_dau`): bản tin bỏ ba cột `components`, `reasons`,
    `data_quality` của tab `decisions`, mà bộ phát lại cần cả ba — thiếu `data_quality` thì cổng chất lượng dữ liệu
    chặn MỌI tín hiệu, nên phải có một đường đọc đủ cột, và nó cũng chỉ gọi `read_rows`;
  · hàm hiển thị thuần (`bang_cho_tab`, `duong_von`) không tính lại số nào.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

import pandas as pd
import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import google_sheets_sync as gss  # noqa: E402
import san_dau as sd  # noqa: E402
import sheets_store as ss  # noqa: E402
import sinh_bang_vang_phien as S  # noqa: E402
from test_san_dau import _nap_cli, _sach_cache_phan_tich  # noqa: E402
from test_san_dau_b6 import _bang, _ke_hoach_tu  # noqa: E402

assert _sach_cache_phan_tich

TEN_GHI = {"push", "write_all", "append_rows", "pull", "record_trade", "update_trade", "record_decision",
           "commit", "executemany", "executescript", "ghi_ke_hoach", "open", "write_text", "write_bytes",
           "unlink", "to_csv", "to_json", "dump", "mkdir", "sync_trades_to_google_sheets",
           "restore_journal_from_google_sheets", "keo_so_co_thu_lai"}


def _cay(duong):
    return ast.parse((GOC / duong).read_text(encoding="utf-8"))


def _ham(cay, ten):
    return next(n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name == ten)


def _goi(nut):
    ra = set()
    for n in ast.walk(nut):
        if isinstance(n, ast.Call):
            f = n.func
            ra.add(f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else "")
    return ra


@pytest.fixture(scope="module")
def gia():
    return S.dung_gia()


@pytest.fixture(scope="module")
def bang(gia):
    return _bang(gia, _ke_hoach_tu)


# ── 1. đường đọc Sheets mới ───────────────────────────────────────────────────────────────────
def _sheet_quyet_dinh():
    b = ss.InMemorySheet()
    b.write_all(ss.TAB_DECISIONS, [list(ss.DECISION_COLS),
                                   ["1", "1.7e9", "AAA", "2026-10-01", "70", "MUA", "1", "", '{"a": 1}', '["x"]', "OK"],
                                   ["2", "1.7e9", "BBB", "2026-10-01", "50", "GIỮ", "0", "điểm 50", "{}", "[]", "WARN"]])
    return b


def test_doc_quyet_dinh_san_dau_giu_dung_chin_cot_ma_bo_phat_lai_can():
    ds = ss.doc_quyet_dinh_san_dau(_sheet_quyet_dinh())
    assert [set(d) for d in ds] == [set(ss.COT_QUYET_DINH_SAN_DAU)] * 2
    assert ds[0]["data_quality"] == "OK" and ds[1]["data_quality"] == "WARN"
    assert ds[0]["score"] == 70 and ds[0]["components"] == '{"a": 1}' and ds[0]["reasons"] == '["x"]'
    # bản tin KHÔNG đủ cho bộ phát lại: thiếu data_quality, components, reasons
    assert not ({"data_quality", "components", "reasons"} & set(ss.COT_QUYET_DINH_BAN_TIN))
    assert {"data_quality", "components", "reasons", "seq", "at", "symbol", "signal_date", "score",
            "recommendation"} == set(ss.COT_QUYET_DINH_SAN_DAU)


def test_doc_quyet_dinh_san_dau_chay_duoc_qua_bo_phat_lai_va_giu_cong_chat_luong_du_lieu():
    """Đường đọc đủ cột đưa data_quality vào `ket_qua_tu_dong`: thiếu nó là mọi tín hiệu bị chặn ở cổng chất lượng."""
    qd = ss.doc_quyet_dinh_san_dau(_sheet_quyet_dinh())
    kq = sd.ket_qua_tu_dong(qd[0], "AAA", pd.DataFrame({"time": ["2026-10-01"], "close": [1.0]}), 62)
    assert kq["data_quality"] == "OK" and kq["final_score"] == 70 and kq["score_breakdown"] == {"a": 1}
    assert kq["key_reasons"] == ["x"]


def test_doc_quyet_dinh_san_dau_tab_rong_la_danh_sach_rong_va_tieu_de_lech_thi_NO():
    assert ss.doc_quyet_dinh_san_dau(ss.InMemorySheet()) == []
    xau = _sheet_quyet_dinh()
    hang = xau.read_rows(ss.TAB_DECISIONS)
    hang[0] = ["diem" if c == "score" else c for c in hang[0]]
    xau.write_all(ss.TAB_DECISIONS, hang)
    with pytest.raises(ss.SheetSchemaError):
        ss.doc_quyet_dinh_san_dau(xau)


def test_doc_quyet_dinh_san_dau_CHI_goi_read_rows_va_wrapper_tra_None_khi_chua_cau_hinh(monkeypatch):
    goi = _goi(_ham(_cay("sheets_store.py"), "doc_quyet_dinh_san_dau"))
    assert "_doc_tab" in goi and not (TEN_GHI & goi), sorted(TEN_GHI & goi)
    monkeypatch.setattr(gss._ss, "open_from_secrets", lambda: None)
    assert gss.load_quyet_dinh_san_dau_from_google_sheets() is None
    assert [d["symbol"] for d in gss.load_quyet_dinh_san_dau_from_google_sheets(_sheet_quyet_dinh())] == ["AAA", "BBB"]
    assert not (TEN_GHI & _goi(_ham(_cay("google_sheets_sync.py"), "load_quyet_dinh_san_dau_from_google_sheets")))


# ── 2. hiển thị thuần ─────────────────────────────────────────────────────────────────────────
def test_bang_cho_tab_co_mot_hang_moi_tai_khoan_va_KTC_la_nguyen_chuoi_cua_dinh_dang_ktc(bang):
    cli, b, *_ = bang
    hien = sd.bang_cho_tab(b)
    ten = [r["Tài khoản"] for r in hien["tai_khoan"]]
    assert ten[0] == "Đường thật phát lại" and ten[1:4] == ["PB-001", "PB-002", "PB-003"]
    assert ten[4].startswith("Rổ") and len(ten) == 5
    for r, h in zip(hien["tai_khoan"][:4], [b["that"], *b["phuong_an"]]):
        assert r["KTC thước 1"] == h["ktc"]["thuoc1"]["dong"], "KTC phải là chuỗi đã ghép, không tự ghép lại"
    assert [r["Phương án"] for r in hien["so_voi_duong_that"]] == ["PB-001", "PB-002", "PB-003"]
    for r, h in zip(hien["so_voi_duong_that"], b["phuong_an"]):
        assert r["KTC thước 2"] == h["ktc"]["thuoc2"]["dong"]
    assert hien["tai_khoan"][4]["KTC thước 1"].startswith("không có")
    # hai khối nhãn tách riêng: mỗi phương án hai hàng, không hàng "tổng"
    assert [(r["Phương án"], r["Khối"]) for r in hien["khoi"]] == [
        (p, k) for p in ("PB-001", "PB-002", "PB-003") for k in ("đã nhìn", "chưa nhìn")]
    assert any(g.startswith("PB-003") and "kế hoạch B6" in g for g in hien["ghi_chu"])


def test_bang_cho_tab_cua_so_rieng_cua_PB003_hien_ra_o_bang_so_voi_duong_that(bang):
    _, b, *_ = bang
    hien = sd.bang_cho_tab(b)
    cs = {r["Phương án"]: r["Cửa sổ"] for r in hien["so_voi_duong_that"]}
    assert cs["PB-001"] == "chung" and cs["PB-002"] == "chung"
    assert cs["PB-003"].startswith("RIÊNG từ 2026-")


def test_bang_cho_tab_tab_ke_hoach_rong_noi_cua_so_rong(gia):
    _, b, *_ = _bang(gia, lambda qd: [])
    cs = {r["Phương án"]: r["Cửa sổ"] for r in sd.bang_cho_tab(b)["so_voi_duong_that"]}
    assert cs["PB-003"] == "RIÊNG: tab kế hoạch rỗng"


def test_duong_von_cua_moi_tai_khoan_va_cua_so_rieng_cua_PB003(gia):
    tu = S.PHIEN[60]
    _, b, *_ = _bang(gia, lambda qd: _ke_hoach_tu(qd, tu))
    dv = sd.duong_von(b)
    assert dv.columns[-1] == "Đường thật phát lại", "đường thật vẽ SAU CÙNG: không bị phương án trùng nó che (BƯỚC 323)"
    assert list(dv.columns[:-1]) == ["PB-001", "PB-002", "PB-003", "Rổ đều"]
    assert list(dv.index) == b["phien"]
    for h in [b["that"], *b["phuong_an"]]:
        cot = dv["Đường thật phát lại" if h["id"] is None else h["id"]].dropna()
        assert list(cot.index) == h["phien_dung"]
        assert cot.iloc[-1] == pytest.approx(h["cong_don"]) if len(cot) else h["cong_don"] == 0
    pb3 = dv["PB-003"]
    assert pb3[:tu].iloc[:-1].isna().all() and pb3.dropna().index[0] >= tu, "PB-003 chỉ có số từ ngày có kế hoạch"
    assert dv["Rổ đều"].dropna().iloc[-1] == pytest.approx(b["ro"]["cong_don"])


# ── 3. gác G6 và gác của tab trên app ─────────────────────────────────────────────────────────
HAM_APP = ("_nap_san_dau_cli", "_chay_san_dau", "_khoi_san_dau")


def _chuoi_khong_phai_docstring(nut):
    doc = {id(n.body[0].value) for n in ast.walk(nut)
           if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body
           and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant)}
    return [n.value for n in ast.walk(nut) if isinstance(n, ast.Constant) and isinstance(n.value, str)
            and id(n) not in doc]


def test_G6_95_phan_tram_chi_duoc_ghep_o_dinh_dang_ktc():
    for duong in ("san_dau.py", "tools/san_dau.py"):
        cay = _cay(duong)
        for ham in [n for n in ast.walk(cay) if isinstance(n, ast.FunctionDef)]:
            co = [c for c in _chuoi_khong_phai_docstring(ham) if "95%" in c]
            if ham.name != "dinh_dang_ktc":
                assert not co, (duong, ham.name)
    co = [c for c in _chuoi_khong_phai_docstring(_ham(_cay("san_dau.py"), "dinh_dang_ktc")) if "95%" in c]
    assert co and "độ phủ đo được" in ast.unparse(_ham(_cay("san_dau.py"), "dinh_dang_ktc"))
    cay_app = _cay("app.py")
    for ten in HAM_APP:
        assert not [c for c in _chuoi_khong_phai_docstring(_ham(cay_app, ten)) if "95%" in c], ten


def test_G6_bieu_ngu_dung_chu_cua_dac_ta_va_khong_tat_duoc():
    assert sd.BIEU_NGU == "THĂM DÒ — không bao giờ lên bản"
    ham = _ham(_cay("app.py"), "_khoi_san_dau")
    canh_bao = [n for n in ast.walk(ham) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr == "warning" and "BIEU_NGU" in ast.unparse(n)]
    assert len(canh_bao) == 1, "biểu ngữ là MỘT st.warning dùng san_dau.BIEU_NGU"
    # nằm trước nút bấm và trước mọi nhánh return: hiện ngay cả khi chưa phát lại
    thu_tu = [n.lineno for n in ast.walk(ham) if isinstance(n, ast.Return)]
    nut = [n for n in ast.walk(ham) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
           and n.func.attr == "button"]
    assert canh_bao[0].lineno < min(thu_tu) and canh_bao[0].lineno < nut[0].lineno


def test_G6_tab_khong_co_nut_ghi__dung_mot_nut_bam_va_khong_goi_ham_ghi():
    cay = _cay("app.py")
    nut_tong = []
    for ten in HAM_APP:
        ham = _ham(cay, ten)
        goi = _goi(ham)
        assert not (TEN_GHI & goi), (ten, sorted(TEN_GHI & goi))
        nut_tong += [n for n in ast.walk(ham) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                     and n.func.attr == "button"]
    assert len(nut_tong) == 1
    khoa = {k.arg: ast.literal_eval(k.value) for k in nut_tong[0].keywords}
    assert khoa == {"key": "san_dau_chay"}


def test_G5_tab_khong_dung_den_ung_vien_nao():
    cay = _cay("app.py")
    van = "\n".join(ast.unparse(_ham(cay, t)) for t in HAM_APP)
    for cam in ("UV-", "ung-vien", "SO_UNG_VIEN", "doc_so_ung_vien", "diem_ung_vien", "cham_bong"):
        assert cam not in van, cam


def test_tab_chi_goi_dung_ba_duong_doc_va_bang_cho_app():
    cay = _cay("app.py")
    goi = _goi(_ham(cay, "_chay_san_dau"))
    assert {"_doc_so_ban_tin", "load_quyet_dinh_san_dau_from_google_sheets", "_doc_ke_hoach",
            "bang_cho_app"} <= goi
    assert "dung_bang" not in goi, "app KHÔNG tự dựng bảng: nó gọi bản chuẩn `bang_cho_app` của tools/san_dau.py"
    hien = _goi(_ham(cay, "_khoi_san_dau"))
    assert {"bang_cho_tab", "duong_von"} <= hien and "ktc_co_nhan" not in hien and "dinh_dang_ktc" not in hien
    nho = [n for n in _ham(cay, "_chay_san_dau").decorator_list]
    assert any("cache_data" in ast.unparse(d) for d in nho), "phát lại tốn vài chục giây: phải có đệm"


def test_duong_doc_decisions_du_cot_chi_duoc_goi_MOT_lan_va_o_trong_ham_co_dem():
    cay = _cay("app.py")
    ten = "load_quyet_dinh_san_dau_from_google_sheets"
    cuoc = [n for n in ast.walk(cay) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and n.func.attr == ten]
    assert len(cuoc) == 1
    ham = _ham(cay, "_chay_san_dau")
    assert any(n is cuoc[0] for n in ast.walk(ham)), "chỉ được gọi trong `_chay_san_dau` (có đệm, bấm nút mới chạy)"


def test_tab_nam_trong_danh_sach_tab_cua_app_va_so_bien_bang_so_nhan():
    cay = _cay("app.py")
    gan = next(n for n in ast.walk(cay) if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call)
               and isinstance(n.value.func, ast.Attribute) and n.value.func.attr == "tabs")
    ten = [t.id for t in gan.targets[0].elts]
    nhan = [ast.literal_eval(e) if isinstance(e, ast.Constant) else None for e in gan.value.args[0].elts]
    assert len(ten) == len(nhan) and "t_san_dau" in ten
    assert ten.index("t_san_dau") == ten.index("t_bong") + 1, "tab mới đứng cạnh tab 'bóng' của tầng 3"
    assert nhan[ten.index("t_san_dau")] == "🏟️ Sân đấu"
    khoi = [n for n in ast.walk(cay) if isinstance(n, ast.With)
            and any(isinstance(i.context_expr, ast.Name) and i.context_expr.id == "t_san_dau" for i in n.items)]
    assert len(khoi) == 1 and [ast.unparse(s) for s in khoi[0].body] == ["_khoi_san_dau()"]


def _ghi_lenh(ten):
    def f(self, *a, **k):
        self.log.append((ten, a, k))
    return f


class _St:
    """`streamlit` giả: ghi lại thứ tự lệnh vẽ; `button` trả giá trị đặt sẵn."""

    def __init__(self, bam=False, da_bam=False):
        import contextlib
        self.log, self.session_state, self._bam = [], ({"san_dau_da_bam": True} if da_bam else {}), bam
        self.spinner = lambda *a, **k: contextlib.nullcontext()

    markdown = _ghi_lenh("markdown")
    warning = _ghi_lenh("warning")
    caption = _ghi_lenh("caption")
    info = _ghi_lenh("info")
    dataframe = _ghi_lenh("dataframe")
    line_chart = _ghi_lenh("line_chart")

    def button(self, *a, **k):
        self.log.append(("button", a, k))
        return self._bam


def _chay_khoi(st, kq=None, loi=None):
    """Chạy ĐÚNG mã của `_khoi_san_dau` trong `app.py` với `streamlit` giả và `_chay_san_dau` giả."""
    cay = _cay("app.py")
    ma = ast.unparse(_ham(cay, "_khoi_san_dau"))
    def chay_san_dau():
        if loi:
            raise loi
        return kq
    ns = {"st": st, "pd": pd, "_chay_san_dau": chay_san_dau}
    exec(compile(ma, "app.py::_khoi_san_dau", "exec"), ns)
    ns["_khoi_san_dau"]()


def test_khoi_san_dau_chua_bam_nut_chi_hien_bieu_ngu_va_loi_moi_khong_tinh_gi():
    st = _St()
    _chay_khoi(st)                                              # `kq` None: nếu hàm đụng tới nó thì nổ
    ten = [x[0] for x in st.log]
    assert ten[:3] == ["markdown", "warning", "caption"] and st.log[1][1][0] == "🏟️ " + sd.BIEU_NGU
    assert "button" in ten and "dataframe" not in ten and ten[-1] == "info"


def test_khoi_san_dau_thieu_dau_vao_thi_NOI_thieu_khong_hien_so(bang):
    st = _St(da_bam=True)
    _chay_khoi(st, kq={"loi": "kho ngoài chưa cấu hình"})
    ten = [x[0] for x in st.log]
    assert ten.count("warning") == 2 and "dataframe" not in ten and "line_chart" not in ten
    assert "kho ngoài chưa cấu hình" in st.log[-1][1][0]
    st = _St(da_bam=True)
    _chay_khoi(st, loi=RuntimeError("mạng chết"))
    assert "mạng chết" in st.log[-1][1][0] and "dataframe" not in [x[0] for x in st.log]


def test_khoi_san_dau_da_bam_hien_ba_bang_va_duong_von_va_hai_khoi_nhan(bang):
    _, b, *_ = bang
    st = _St(bam=True)
    _chay_khoi(st, kq={"bang": b, "ghi_chu": ["gia: x"], "ma_thieu_gia": ["ZZZ"]})
    ten = [x[0] for x in st.log]
    assert ten.count("dataframe") == 3 and ten.count("line_chart") == 1
    khung = [x[1][0] for x in st.log if x[0] == "dataframe"]
    assert len(khung[0]) == 5, "năm hàng: đường thật, PB-001, PB-002, PB-003, rổ"
    assert len(khung[2]) == 6, "hai khối nhãn x ba phương án, không hàng tổng"
    assert any("ZZZ" in x[1][0] for x in st.log if x[0] == "caption")


def test_app_nhap_san_dau_la_ngoai_le_G2_da_duoc_mo():
    """G2 (đặc tả mục 11): `app.py` ĐƯỢC nhập `san_dau`; nay nó nhập thật (trong hàm)."""
    van = ast.unparse(_ham(_cay("app.py"), "_khoi_san_dau"))
    assert "import san_dau as _sd" in van


# ── 4. BƯỚC 323: chữ có dấu trong tab, và đường thật NHÌN THẤY ĐƯỢC ─────────────────────────────
# Hai lỗi người dùng thấy ở tab: ghi chú và nhãn dòng in không dấu ("gia: 71/71 ma, nen cuoi…", "duong that phat lai");
# đường thật phát lại bị phương án PB-001 vẽ đè (hai đường bằng nhau trong cửa sổ). Chỉ canh các chuỗi đã liệt kê
# (không quét mọi chữ ASCII: mã như MUA_NGAY hay tên file là đúng chỗ của chúng).
TEN_THAT = "Đường thật phát lại"


def _dv(**cot):
    return pd.DataFrame(cot, index=[f"2026-10-0{d}" for d in range(1, 6)])


def test_ten_hien_cua_duong_that_la_chu_Viet_co_dau_o_ba_noi_hang_cot_va_hang_bang():
    assert sd.TEN_DUONG_THAT == TEN_THAT


def test_ten_trung_duong_that_so_cac_so_VE_RA_va_liet_ke_moi_phuong_an_trung():
    n = float("nan")
    that = [0.0, 0.1, 0.3, 0.2, 0.5]
    dv = _dv(**{"PB-001": that, "PB-002": [0.0, 0.1, 0.3, 0.2, 0.6], "PB-003": [n, n, 0.3, 0.2, 0.5],
                "PB-004": [x + 1e-12 for x in that], "PB-005": [x + 1e-6 for x in that],
                "PB-006": [n] * 5, "PB-007": [0.0, 0.1, 0.3, 0.2, 0.5], "PB-008": [x - 0.1 for x in that],
                "Rổ đều": that, TEN_THAT: that})
    assert sd.ten_trung_duong_that(dv) == ["PB-001", "PB-003", "PB-004", "PB-007"], (
        "trùng = mọi ngày PB có số thì đường thật có CÙNG số (sai số 1e-9); PB-002 lệch ở một ngày, PB-005 lệch 1e-6, "
        "PB-006 không có số nào, PB-008 thấp hơn đường thật (lệch MỘT phía vẫn là lệch); Rổ không phải phương án")
    dv2 = _dv(**{"PB-001": [0.0, 0.1, 0.3, 0.2, 0.5], TEN_THAT: [0.0, 0.1, n, 0.2, 0.5], "Rổ đều": that})
    assert sd.ten_trung_duong_that(dv2) == [], "đường thật THIẾU số ở ngày PB có số: đường PB không bị che"


def test_cau_trung_duong_that_khong_co_phuong_an_trung_thi_khong_co_cau_va_nguoc_lai_liet_ke_het():
    assert sd.cau_trung_duong_that([]) is None
    mot = sd.cau_trung_duong_that(["PB-001"])
    assert mot.startswith("PB-001 trùng đường thật phát lại trong cửa sổ này")
    hai = sd.cau_trung_duong_that(["PB-001", "PB-003"])
    assert hai.startswith("PB-001, PB-003 trùng đường thật phát lại trong cửa sổ này")


def test_duong_von_ve_duong_that_cuoi_cung_va_mau_dong_thuan_tung_cot(bang):
    _, b, *_ = bang
    dv = sd.duong_von(b)
    mau = sd.mau_duong_von(dv)
    assert len(mau) == len(dv.columns) and len(set(mau)) == len(mau), "mỗi cột một màu riêng"
    assert dv.columns[-1] == TEN_THAT and mau[-1] == sd.MAU_DUONG_THAT


def test_bang_cho_tab_nhan_du_lieu_la_chu_Viet_khong_phai_ma_va_dung_ten(bang):
    _, b, *_ = bang
    hien = sd.bang_cho_tab(b)
    cot = [r["Nhãn dữ liệu (lệnh)"] for r in hien["tai_khoan"]]
    for c in cot:
        for ma in ("TIEN_VE_TRUOC", "DA_NHIN", "CHUA_NHIN", "MO_PHONG"):
            assert ma not in c, (ma, c)
    assert cot[0] == "tiến về trước: 11" and cot[1] == "chưa nhìn: 1, đã nhìn: 9" and cot[4] == "—"
    assert set(sd.TEN_NHAN_HIEN) == {sd.NHAN_MO_PHONG, sd.NHAN_DA_NHIN, sd.NHAN_CHUA_NHIN, sd.NHAN_TIEN_VE_TRUOC}
    assert sd.TEN_NHAN_HIEN[sd.NHAN_DA_NHIN] == "đã nhìn" and sd.TEN_NHAN_HIEN[sd.NHAN_CHUA_NHIN] == "chưa nhìn"


def test_bang_cho_tab_ghi_chu_B6_khong_in_nguyen_dict_Python(bang):
    _, b, *_ = bang
    ghi = sd.bang_cho_tab(b)["ghi_chu"]
    b6 = next(g for g in ghi if g.startswith("PB-003 — kế hoạch B6"))
    assert "phán quyết áp lên lệnh đã qua các cổng khác: mua ngay: 11;" in b6
    assert not any("{" in g or "}" in g for g in ghi)


# BƯỚC 333: ghi chú B6 hiện NHÃN tiếng Việt của bảy phán quyết, không in mã thô (`BO_QUA`, ...).
BAY_MA_PHAN_QUYET = ("KHONG_XET", "MUA_NGAY", "CHO_VUNG", "BO_QUA", "CHUA_LAP_DUOC", "THIEU_KE_HOACH", "LECH_THANG_GIA")
#: Chữ NGƯỜI DÙNG thấy, gõ tay ở đây có chủ ý: gác này canh chữ, không canh việc tra bảng.
BAY_NHAN_PHAN_QUYET = {"KHONG_XET": "theo dõi", "MUA_NGAY": "mua ngay", "CHO_VUNG": "chờ vùng", "BO_QUA": "bỏ qua",
                       "CHUA_LAP_DUOC": "chưa lập được", "THIEU_KE_HOACH": "không có dòng kế hoạch",
                       "LECH_THANG_GIA": "kế hoạch lệch thang giá (không khớp)"}


def _bang_du_bay_phan_quyet(b):
    """Bản sao nông của bảng với ô `dat` của PB-003 chứa đủ BẢY mã, mỗi mã một số riêng (số thật chỉ có MUA_NGAY)."""
    dat = {ma: i + 3 for i, ma in enumerate(BAY_MA_PHAN_QUYET)}
    pa = [dict(h, b6=dict(h["b6"], dat=dat)) if h["id"] == "PB-003" else h for h in b["phuong_an"]]
    return dict(b, phuong_an=pa), dat


def test_bang_cho_tab_ghi_chu_B6_hien_nhan_Viet_cua_du_bay_phan_quyet_va_khong_con_ma_tho(bang):
    _, b, *_ = bang
    b2, dat = _bang_du_bay_phan_quyet(b)
    ghi = next(g for g in sd.bang_cho_tab(b2)["ghi_chu"] if g.startswith("PB-003 — kế hoạch B6"))
    mong = ", ".join(f"{BAY_NHAN_PHAN_QUYET[ma]}: {dat[ma]}" for ma in sorted(dat))   # thứ tự theo MÃ, như trước
    assert f"phán quyết áp lên lệnh đã qua các cổng khác: {mong}; lệnh giới hạn chờ vùng:" in ghi
    for ma in BAY_MA_PHAN_QUYET:
        assert ma not in ghi, ma
    for nhan in BAY_NHAN_PHAN_QUYET.values():
        assert nhan in ghi, nhan


def test_bang_cho_tab_ghi_chu_B6_giu_nguyen_moi_con_so_chi_doi_chu_cua_nhan(bang):
    """Đổi mã thành nhãn không được đổi số nào: dựng lại CẢ câu từ các trường của `b6`, với bảng nhãn gõ tay."""
    _, b, *_ = bang
    b2, dat = _bang_du_bay_phan_quyet(b)
    h = next(h for h in b2["phuong_an"] if h["id"] == "PB-003")
    c, cv = h["b6"], h["b6"]["cho_vung"]
    mong = (f"PB-003 — kế hoạch B6 (tín hiệu từ {c['tu']}): {c['ke_hoach_dong']} dòng kế hoạch; phán quyết áp lên "
            f"lệnh đã qua các cổng khác: "
            + ", ".join(f"{BAY_NHAN_PHAN_QUYET[ma]}: {dat[ma]}" for ma in sorted(dat))
            + f"; lệnh giới hạn chờ vùng: khớp {cv['khop']}, hết hạn {cv['het_han']}, còn chờ {cv['cho']}, "
              f"huỷ {cv['huy']}; khớp ở giá không cao hơn cắt lỗ ban đầu: {c['khop_duoi_cat_lo']}.")
    assert next(g for g in sd.bang_cho_tab(b2)["ghi_chu"] if g.startswith("PB-003 — kế hoạch B6")) == mong
    # bảng thật (chỉ MUA_NGAY) cũng giữ số: 11 lệnh vẫn là 11
    that = next(g for g in sd.bang_cho_tab(b)["ghi_chu"] if g.startswith("PB-003 — kế hoạch B6"))
    assert f"mua ngay: {b['phuong_an'][2]['b6']['dat']['MUA_NGAY']};" in that


def test_ten_phan_quyet_hien_khop_HIEN_THI_cua_ke_hoach_vao_lenh_va_phu_du_bay_ma():
    """`san_dau` không được nhập `ke_hoach_vao_lenh` nên bảng nhãn là văn bản thuần; gác này buộc hai bên không trôi:
    năm nhãn của kế hoạch (chữ thường) phải bằng nhãn ở đây, và bảng ở đây có ĐÚNG năm khoá ấy cộng hai phán quyết
    riêng của bộ phát lại."""
    import ke_hoach_vao_lenh as kh
    assert set(sd.TEN_PHAN_QUYET_HIEN) == set(kh.HIEN_THI) | {sd.THIEU_KE_HOACH, sd.LECH_THANG_GIA}
    assert set(sd.TEN_PHAN_QUYET_HIEN) == set(BAY_MA_PHAN_QUYET)
    for ma, (nhan, _lop) in kh.HIEN_THI.items():
        assert sd.TEN_PHAN_QUYET_HIEN[ma] == nhan.lower(), ma
    assert dict(sd.TEN_PHAN_QUYET_HIEN) == BAY_NHAN_PHAN_QUYET


def test_bang_cho_tab_ghi_chu_phien_bi_loai_liet_ke_ngay_cach_nhau_dau_phay_khong_in_list_Python(bang):
    _, b, *_ = bang
    assert len(b["phien_loai"]) >= 2, "fixture phải có ít nhất hai phiên bị loại để canh dấu ngăn cách"
    ghi = next(g for g in sd.bang_cho_tab(b)["ghi_chu"] if "bị LOẠI khỏi cửa sổ" in g)
    assert ghi.endswith("vẫn thiếu: " + ", ".join(b["phien_loai"]))
    assert "[" not in ghi and "'" not in ghi


def _cli_gia(monkeypatch, gia_tra, vni=None):
    """`bang_cho_app` của tools/san_dau.py với mạng/đĩa thay bằng giả; `dung_bang` giả vì chỉ canh chuỗi nó ghép."""
    cli = _nap_cli()
    monkeypatch.setattr(cli, "tai_gia_mang", lambda ma_list, den_ngay, ghi=print: gia_tra)
    monkeypatch.setattr(cli, "tai_vni_mang", lambda den_ngay: vni)
    monkeypatch.setattr(cli, "doc_bang_do_phu", lambda duong=None: None)
    monkeypatch.setattr(cli, "doc_so_phuong_an", lambda duong=None: {})
    monkeypatch.setattr(cli, "dung_bang", lambda *a, **k: {"gia": "dung_bang giả"})
    return cli


def test_bang_cho_app_ghi_chu_la_chu_Viet_co_dau_va_noi_dung_van_la_cac_so_do_duoc(monkeypatch):
    gia = {"AAA": pd.DataFrame({"time": ["2026-10-02"], "close": [1.0]})}
    qd = [{"symbol": "AAA", "signal_date": "2026-10-05"}]
    cli = _cli_gia(monkeypatch, gia)
    kq = cli.bang_cho_app([], qd, [], tu_ngay="2026-10-01")
    assert kq["ghi_chu"] == [
        "giá: 1/1 mã, nến cuối 2026-10-02; quyết định tới 2026-10-05; VN-INDEX: KHÔNG có",
        "giá dừng trước quyết định cuối (2026-10-02 < 2026-10-05); quyết định sau đó bị bỏ",
        "không có bảng độ phủ (docs/san-dau-do-phu.json) → không in KTC nào"]
    cli = _cli_gia(monkeypatch, {"AAA": pd.DataFrame({"time": ["2026-10-05"], "close": [1.0]})}, vni=object())
    kq = cli.bang_cho_app([], qd, [], tu_ngay="2026-10-01")
    assert kq["ghi_chu"][0] == "giá: 1/1 mã, nến cuối 2026-10-05; quyết định tới 2026-10-05; VN-INDEX: có"
    assert len(kq["ghi_chu"]) == 2 and kq["ghi_chu"][1].startswith("không có bảng độ phủ")


def test_bang_cho_app_thieu_dau_vao_noi_bang_chu_Viet_co_dau(monkeypatch):
    cli = _cli_gia(monkeypatch, {})
    with pytest.raises(cli.KhongDocDuoc) as e:
        cli.bang_cho_app([], [{"symbol": "AAA", "signal_date": "2026-09-01"}], [], tu_ngay="2026-10-01")
    assert str(e.value) == "không có quyết định nào từ 2026-10-01"
    with pytest.raises(cli.KhongDocDuoc) as e:
        cli.bang_cho_app([], [{"symbol": "AAA", "signal_date": "2026-10-05"}], [], tu_ngay="2026-10-01")
    assert str(e.value) == "không tải được chuỗi giá nào"


def test_khoi_san_dau_hien_cau_trung_duong_that_sau_do_thi_va_chi_khi_that_su_trung(bang, monkeypatch):
    """Bảng dựng thật: PB-003 (MUA_NGAY mọi tín hiệu) trùng đường thật trong cửa sổ riêng; PB-001/PB-002 thì không."""
    _, b, *_ = bang
    st = _St(bam=True)
    _chay_khoi(st, kq={"bang": b, "ghi_chu": ["gia: x"], "ma_thieu_gia": []})
    ten = [x[0] for x in st.log]
    cau = [(i, x[1][0]) for i, x in enumerate(st.log) if x[0] == "caption" and "trùng đường thật" in x[1][0]]
    assert len(cau) == 1 and cau[0][1].startswith("PB-003 trùng đường thật phát lại trong cửa sổ này")
    assert "PB-001" not in cau[0][1] and "PB-002" not in cau[0][1]
    assert ten.index("line_chart") < cau[0][0], "câu nằm SAU đồ thị"
    bieu_do = next(x for x in st.log if x[0] == "line_chart")
    assert bieu_do[1][0].columns[-1] == TEN_THAT and bieu_do[2]["color"] == sd.mau_duong_von(bieu_do[1][0])
    # không phương án nào trùng thì không có câu nào
    khac = sd.duong_von(b)
    khac["PB-003"] = khac["PB-003"] + 0.5
    monkeypatch.setattr(sd, "duong_von", lambda _b: khac)
    st = _St(bam=True)
    _chay_khoi(st, kq={"bang": b, "ghi_chu": ["gia: x"], "ma_thieu_gia": []})
    assert not [x for x in st.log if x[0] == "caption" and "trùng đường thật" in x[1][0]]
