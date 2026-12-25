"""Khối "Lệnh ảo của bạn" trong bản tin Telegram (BƯỚC 346, mốc D4).

Đi qua `chuan_bi` của `tools/gui_ban_tin_telegram.py`, đường mặc định của nó (không tham số tiêm nào cho sổ hay giá):
chỉ thay `sheets_store.open_from_secrets`, `VNStockCollectorAgent.collect` và đồng hồ. Mọi lệnh ở đây là BỊA.

Hai thứ được gác nặng nhất:

  · RIÊNG TƯ: repo và log Actions CÔNG KHAI. Không dòng nào job in ra mang mã, giá, ngày hay số lệnh của người dùng,
    kể cả khi một bước hỏng với những thứ ấy nằm trong câu lỗi.
  · KHÔNG CHẶN BẢN TIN: sổ hay giá hỏng thì khối nói bằng chữ, bản tin của agent vẫn đi.

Đáp số viết bằng SỐ. Mở cửa 20,0 (nghìn) trên nến rộng 0,4 thì khớp mua 20.050; nến rộng 0,9 (ACB ngày D) thì
trượt nhiều hơn, khớp 20.100; mở cửa 21,0 thì khớp bán 20.950 (phép tính ở `tests/test_lua_chon_nguoi_dung.py`).
Phí cả vòng 0,46%.
"""
from __future__ import annotations

import ast
import logging
import pathlib
import sys
import urllib.request
import warnings
from datetime import datetime

import pandas as pd
import pytest
import requests

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))

import data_collectors  # noqa: E402
import data_quality  # noqa: E402
import doc_so_that  # noqa: E402
import lua_chon_nguoi_dung as lc  # noqa: E402
import sheets_store as ss  # noqa: E402
import tin_telegram as tt  # noqa: E402
from san_giao_dich import san_cua  # noqa: E402
from test_ban_tin import D, _SoChiDoc  # noqa: E402
from test_ban_tin_telegram import ENV, OK, Post, _args, _chuan_bi, _cli  # noqa: E402

TRUOC, T2, T3, T4, T5, T6, T2SAU = ("2026-10-02", "2026-10-05", "2026-10-06", "2026-10-07", "2026-10-08",
                                    "2026-10-09", "2026-10-12")
assert D == T6                                  # sổ agent giả có quyết định đúng ngày này
LOG_SO = "::warning::Lệnh ảo: chưa đọc được sổ"
LOG_GIA = "::warning::Lệnh ảo: chưa tải được giá một phần."
DAU_KHOI = "🧾 Lệnh ảo của bạn, ngày 09/10/2026:"
CAU_GIA = "Giá khớp là giá mở cửa cộng trượt giá mô phỏng, như sổ của agent."


def luc(ngay: str, gio: str = "08:00:00") -> str:
    return f"{ngay}T{gio}+07:00"


def dong(*hang) -> list[dict]:
    """(hành động, mã, ngày, giờ) -> dòng sổ đúng dạng `doc_lua_chon` trả."""
    return [{"seq": i, "ghi_luc": luc(ngay, gio), "symbol": ma, "hanh_dong": hd}
            for i, (hd, ma, ngay, gio) in enumerate(hang, 1)]


def nen(ngay: str, mo: float = 20.0, dong_cua: float | None = None, mot_gia: bool = False) -> tuple:
    """(ngày, open, high, low, close, volume) theo NGHÌN đồng, như nguồn giá trả."""
    dong_cua = mo if dong_cua is None else dong_cua
    bien = 0.0 if mot_gia else 0.2
    return (ngay, mo, max(mo, dong_cua) + bien, min(mo, dong_cua) - bien, dong_cua, 1_000_000)


def chuoi(*them, toi: str = T2SAU) -> list[tuple]:
    """Nến 20,0 phẳng từ `TRUOC` tới `toi`; `them` thay nến cùng ngày."""
    thay = {n[0]: n for n in them}
    ngay_nen = [x for x in (TRUOC, T2, T3, T4, T5, T6, T2SAU) if x <= toi]
    return [thay.get(x) or nen(x, 30.0 if x == T2SAU else 20.0) for x in ngay_nen]


def khung(cac_nen) -> pd.DataFrame:
    return pd.DataFrame(cac_nen, columns=["time", "open", "high", "low", "close", "volume"])


#: Sổ BỊA đủ mọi trạng thái ở ngày D. Thứ tự dòng = thứ tự seq.
SO_DU = (
    ("MUA", "FPT", T2, "08:00:00"),       # giữ, đang lỗ
    ("MUA", "HPG", T2, "08:00:00"),       # bán ở mở cửa D
    ("MUA", "VCB", T2, "08:00:00"),       # giữ, chờ bán
    ("MUA", "GAS", T2, "08:00:00"),       # giữ, mã tạm ngừng từ 07/10
    ("MUA", "MWG", T2, "08:00:00"),       # sàn không nhận từ 05/10: không hiện ở D
    ("MUA", "POW", T4, "16:00:00"),       # chờ, phiên khớp đã qua mà mã không giao dịch
    ("BAN", "HPG", T5, "16:00:00"),
    ("MUA", "STB", T5, "08:00:00"),
    ("HUY", "STB", T5, "08:30:00"),       # đã huỷ: không hiện
    ("MUA", "ACB", T6, "08:00:00"),       # khớp ở mở cửa D
    ("MUA", "SSI", T6, "08:00:00"),       # sàn không nhận ở D
    ("MUA", "VNM", T6, "16:00:00"),       # chờ phiên sau
    ("BAN", "VCB", T6, "16:00:00"),
    ("MUA", "TPB", "2026-10-10", "08:00:00"),     # ghi SAU ngày D: không thuộc bức tranh của D
)
GIA_DU = {
    "ACB": chuoi(nen(T6, 20.0, 20.5)),
    "FPT": chuoi(nen(T6, 20.0, 19.0)),
    "HPG": chuoi(nen(T6, 21.0)),
    "VCB": chuoi(),
    "VNM": chuoi(),
    "SSI": chuoi(nen(T6, 21.4, mot_gia=True)),
    "MWG": chuoi(nen(T2, 21.4, mot_gia=True)),
    "STB": chuoi(),
    "GAS": chuoi(nen(T4, 20.0, 22.0), toi=T4),
    "POW": chuoi(toi=T4),
    "TPB": chuoi(),
}

KHOI_DU = "\n".join([
    DAU_KHOI,
    "Vừa khớp mua:",
    "• ACB: 20,100",
    "Đang giữ:",
    "• FPT: mua 05/10 giá 20,050 · đóng 19,000 · tạm tính, sau phí: -5.70%",
    "• GAS: mua 05/10 giá 20,050 · đóng 22,000 (phiên 07/10) · tạm tính, sau phí: +9.27%",
    "• VCB: mua 05/10 giá 20,050 · đóng 20,000 · tạm tính, sau phí: -0.71%",
    "• ACB: mua 09/10 giá 20,100 · đóng 20,500 · tạm tính, sau phí: +1.53%",
    "Vừa bán:",
    "• HPG: mua 05/10 giá 20,050 · bán 20,950 · sau phí: +4.03%",
    "Chờ khớp:",
    "• VCB: lệnh bán, phiên 12/10",
    "• POW: lệnh mua, từ phiên 08/10",
    "• VNM: lệnh mua, phiên 12/10",
    "Sàn không nhận:",
    "• SSI: lệnh mua, kịch trần một giá — trắng bên bán",
    CAU_GIA,
])

#: Thứ của riêng người dùng: không được xuất hiện ở bất kỳ dòng nào job in ra.
BI_MAT = sorted({h[1] for h in SO_DU}) + [
    "20,050", "20050", "20,100", "20,950", "20,500", "19,000", "22,000", "2026-10-05", "05/10", "07/10", "2026-10-07",
    "BI-MAT"]
CAU_LOI_BI_MAT = "BI-MAT ACB 20,050 2026-10-05 https://vi.du/?symbol=FPT"


class SoLuaChon(_SoChiDoc):
    """Sheet giả mà ghi là nổ; nhớ tab nào đã bị đọc."""

    def __init__(self, rows=()):
        super().__init__()
        self.da_doc = []
        if rows:
            self.tabs[ss.TAB_LUA_CHON] = [list(ss.LUA_CHON_COLS)] + [
                [str(d[c]) for c in ss.LUA_CHON_COLS] for d in rows]

    def read_rows(self, tab):
        self.da_doc.append(tab)
        return super().read_rows(tab)


class NguonGia:
    """Thay `VNStockCollectorAgent.collect`; nhớ từng lượt gọi."""

    def __init__(self, gia, hong=None):
        self.gia, self.hong, self.goi = gia, dict(hong or {}), []

    def __call__(self, symbol, start, end, exchange="HOSE", chuoi=None):
        self.goi.append((symbol, start, end, exchange))
        if symbol in self.hong:
            h = self.hong[symbol]
            if isinstance(h, BaseException):
                raise h
            return h
        return {"status": "OK", "df": khung(self.gia[symbol]), "note": "", "source": "gia"}


def dat(monkeypatch, rows=(), gia=None, hong=None, bay_gio=f"{T2SAU}T16:00:00+07:00"):
    """Trỏ đường MẶC ĐỊNH của công cụ vào sổ giả, giá giả, đồng hồ giả. Trả (sổ, nguồn giá)."""
    kho, nguon = SoLuaChon(rows), NguonGia(GIA_DU if gia is None else gia, hong)
    monkeypatch.setattr(ss, "open_from_secrets", lambda *a, **k: kho)
    monkeypatch.setattr(data_collectors.VNStockCollectorAgent, "collect",
                        lambda self, *a, **k: nguon(*a, **k))
    monkeypatch.setattr(data_quality, "now_vn", lambda: datetime.fromisoformat(bay_gio))
    return kho, nguon


@pytest.fixture(autouse=True)
def _khong_mang(monkeypatch):
    da_cham = []

    def no(*a, **k):
        da_cham.append(a)
        raise AssertionError("test chạm mạng")
    monkeypatch.setattr(urllib.request, "urlopen", no)
    monkeypatch.setattr(requests, "get", no)
    monkeypatch.setattr(requests.sessions.Session, "request", no)
    dat(monkeypatch)                              # mặc định: sổ rỗng, không bao giờ đọc secrets thật
    yield
    assert not da_cham, "test chạm mạng"


def chay(tmp_path, monkeypatch, capsys, ten="a"):
    """Chạy `chuan-bi`; trả (tệp tin, mọi thứ job in ra, đầu ra Actions)."""
    thu_muc = tmp_path / ten
    thu_muc.mkdir()
    ma, ra, thu = _chuan_bi(thu_muc, monkeypatch)
    ghi = capsys.readouterr()
    assert ma == 0 and ra["san_sang"] == "true"
    return (thu / "tin.txt").read_text(encoding="utf-8"), ghi.out + ghi.err, ra


def tach(tin: str) -> tuple[str, str, str]:
    """(phần agent, khối lệnh ảo, hai khối sự kiện) — khối lệnh ảo nằm NGAY SAU phần agent."""
    truoc, sau = tin.split("\n\n📅 ")
    agent, _, ao = truoc.partition("\n\n🧾 ")
    return agent, ("🧾 " + ao) if ao else "", "📅 " + sau


# ── 1. Đủ mọi trạng thái ─────────────────────────────────────────────
def test_khoi_du_moi_trang_thai_dung_tung_chu_va_dung_cho(tmp_path, monkeypatch, capsys):
    cu, _, _ = chay(tmp_path, monkeypatch, capsys, "khong_lenh")
    dat(monkeypatch, dong(*SO_DU))
    moi, _, _ = chay(tmp_path, monkeypatch, capsys, "co_lenh")
    agent, ao, su_kien = tach(moi)
    assert ao == KHOI_DU
    # phần agent và hai khối sự kiện không đổi một byte
    assert moi == f"{agent}\n\n{ao}\n\n{su_kien}" and cu == f"{agent}\n\n{su_kien}"
    assert agent.endswith("Không phải khuyến nghị đặt lệnh thật.")


def test_so_chua_co_dong_nao_thi_KHONG_co_khoi_va_khong_tai_gia(tmp_path, monkeypatch, capsys):
    kho, nguon = dat(monkeypatch)
    tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys)
    assert "🧾" not in tin and nguon.goi == [] and LOG_SO not in ra_log and LOG_GIA not in ra_log
    assert kho.da_doc == [ss.TAB_LUA_CHON]            # chỉ đọc đúng tab của người dùng (ghi là nổ)


def test_gia_chi_cho_ma_co_dong_toi_ngay_D_tuan_tu_qua_collect_cua_app(tmp_path, monkeypatch, capsys):
    kho, nguon = dat(monkeypatch, dong(*SO_DU))
    chay(tmp_path, monkeypatch, capsys)
    assert [g[0] for g in nguon.goi] == ["ACB", "FPT", "GAS", "HPG", "MWG", "POW", "SSI", "STB", "VCB", "VNM"]
    tu = {g[0]: g[1] for g in nguon.goi}
    # 60 ngày lịch trước lần ghi đầu của mã
    assert (tu["FPT"], tu["POW"], tu["ACB"]) == ("2026-08-06", "2026-08-08", "2026-08-10")
    assert {(g[2], g[3]) for g in nguon.goi} == {(T2SAU, "HOSE")}
    assert all(g[3] == san_cua(g[0], g[2]) for g in nguon.goi)
    assert kho.da_doc == [ss.TAB_LUA_CHON]


def test_co_dong_nhung_khong_co_gi_de_hien_thi_noi_ra(tmp_path, monkeypatch, capsys):
    dat(monkeypatch, dong(("MUA", "ACB", T2, "08:00:00"), ("HUY", "ACB", T2, "08:30:00")))
    tin, _, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == f"{DAU_KHOI}\nKhông có lệnh nào khớp, đang giữ hay đang chờ."


def test_chi_co_lenh_cho_thi_khong_co_cau_ve_gia_khop(tmp_path, monkeypatch, capsys):
    dat(monkeypatch, dong(("MUA", "VNM", T6, "16:00:00")))
    tin, _, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == f"{DAU_KHOI}\nChờ khớp:\n• VNM: lệnh mua, phiên 12/10"


def test_dong_hong_chi_thanh_MOT_cau_va_khong_noi_la_khong_co_lenh(tmp_path, monkeypatch, capsys):
    dat(monkeypatch, dong(("BAN", "ACB", T2, "08:00:00"), ("BAN", "FPT", T2, "08:00:00")))
    tin, _, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == f"{DAU_KHOI}\nCó dòng trong sổ không dùng được; xem tab 🆚 trên app."


def test_dong_khong_doc_duoc_gio_ghi_khong_bi_lang_le_bo_mat(tmp_path, monkeypatch, capsys):
    """Không biết ghi ngày nào thì không được coi là "ghi sau ngày D" rồi im: khối phải nói có dòng hỏng."""
    dat(monkeypatch, [{"seq": 1, "ghi_luc": "hôm qua", "symbol": "ACB", "hanh_dong": "MUA"}])
    tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == f"{DAU_KHOI}\nCó dòng trong sổ không dùng được; xem tab 🆚 trên app."
    assert LOG_SO not in ra_log


def test_gia_hoi_dung_SAN_cua_ma(tmp_path, monkeypatch, capsys):
    _, nguon = dat(monkeypatch, dong(("MUA", "PVS", T6, "16:00:00")), gia={"PVS": chuoi()})
    chay(tmp_path, monkeypatch, capsys)
    assert [(g[0], g[3]) for g in nguon.goi] == [("PVS", "HNX")]          # PVS ở HNX tới 27/12/2026


# ── 2. Bức tranh CUỐI ngày D ─────────────────────────────────────────
def _khoi(rows, ngay, gia):
    return lc.khoi_ban_tin(rows, ngay, lambda ma, tu: lc.nen_da_dong(khung(gia[ma]),
                                                                     datetime.fromisoformat(luc(T2SAU, "16:00:00"))))


def test_ngay_cu_hon_nen_moi_nhat_thi_nen_va_dong_sau_no_bi_bo():
    khoi, thieu = _khoi(dong(*SO_DU), T2, GIA_DU)
    assert thieu is False
    assert khoi == "\n".join([
        "🧾 Lệnh ảo của bạn, ngày 05/10/2026:",
        "Vừa khớp mua:", "• FPT: 20,050", "• GAS: 20,050", "• HPG: 20,050", "• VCB: 20,050",
        "Đang giữ:",
        "• FPT: mua 05/10 giá 20,050 · đóng 20,000 · tạm tính, sau phí: -0.71%",
        "• GAS: mua 05/10 giá 20,050 · đóng 20,000 · tạm tính, sau phí: -0.71%",
        "• HPG: mua 05/10 giá 20,050 · đóng 20,000 · tạm tính, sau phí: -0.71%",
        "• VCB: mua 05/10 giá 20,050 · đóng 20,000 · tạm tính, sau phí: -0.71%",
        "Sàn không nhận:", "• MWG: lệnh mua, kịch trần một giá — trắng bên bán",
        CAU_GIA])


def test_lenh_ban_tu_ngay_truoc_khong_hien_lai():
    """"Vừa bán" là việc của ĐÚNG ngày bản tin; lệnh đã bán từ trước thì khối hôm nay không nhắc."""
    rows = dong(("MUA", "ACB", T2, "08:00:00"), ("BAN", "ACB", T2, "16:00:00"))      # bán ở mở cửa 06/10
    ban = "• ACB: mua 05/10 giá 20,050 · bán 19,950 · sau phí: -0.96%"
    assert f"Vừa bán:\n{ban}" in _khoi(rows, T3, {"ACB": chuoi()})[0]
    assert _khoi(rows, T4, {"ACB": chuoi()})[0] == (
        "🧾 Lệnh ảo của bạn, ngày 07/10/2026:\nKhông có lệnh nào khớp, đang giữ hay đang chờ.")


@pytest.mark.parametrize("ghi_luc,tinh", [
    (f"{T6}T23:59:59+07:00", True),
    ("2026-10-10T00:00:00+07:00", False),
    (f"{T6}T16:59:59+00:00", True),          # 23:59:59 ngày D giờ VN
    (f"{T6}T17:00:00+00:00", False),         # 00:00 ngày hôm sau giờ VN
])
def test_dong_tinh_khi_NGAY_GIO_VN_cua_ghi_luc_khong_sau_ngay_D(ghi_luc, tinh):
    rows = [{"seq": 1, "ghi_luc": ghi_luc, "symbol": "VNM", "hanh_dong": "MUA"}]
    khoi, _ = _khoi(rows, T6, {"VNM": chuoi()})
    assert bool(khoi) is tinh


def test_san_khong_nhan_tinh_theo_ngay_NEN_bi_tu_choi_khong_theo_phien_khop_du_kien():
    """Mã tạm ngừng ở phiên khớp: lệnh bị từ chối ở phiên giao dịch lại, và hiện đúng ngày ấy, một lần."""
    rows = dong(("MUA", "ACB", T4, "16:00:00"))
    gia = {"ACB": [nen(TRUOC), nen(T4), nen(T6, 21.4, mot_gia=True), nen(T2SAU, 21.4)]}
    cau = "• ACB: lệnh mua, kịch trần một giá — trắng bên bán"
    assert cau not in _khoi(rows, T5, gia)[0] and "• ACB: lệnh mua, từ phiên 08/10" in _khoi(rows, T5, gia)[0]
    assert cau in _khoi(rows, T6, gia)[0]
    assert cau not in _khoi(rows, T2SAU, gia)[0]


def test_nen_chua_dong_cua_hom_nay_khong_duoc_dung(tmp_path, monkeypatch, capsys):
    rows = dong(("MUA", "ACB", T6, "08:00:00"))
    dat(monkeypatch, rows, bay_gio=luc(T6, "14:00:00"))
    som = tach(chay(tmp_path, monkeypatch, capsys, "som")[0])[1]
    assert som == f"{DAU_KHOI}\nChờ khớp:\n• ACB: lệnh mua, từ phiên 09/10"
    dat(monkeypatch, rows, bay_gio=luc(T6, "16:00:00"))
    assert "Vừa khớp mua:\n• ACB: 20,100" in chay(tmp_path, monkeypatch, capsys, "muon")[0]


# ── 3. Hỏng: khối nói bằng chữ, bản tin vẫn đi ───────────────────────
def _hong_gia():
    ngau_nhien = khung(chuoi(nen(T6, 99.0)))
    return {"synthetic": {"status": "SYNTHETIC", "df": ngau_nhien, "note": ""},
            "failed": {"status": "FAILED", "df": None},
            "ok_khong_co_khung": {"status": "OK", "df": None},
            "khung_rong": {"status": "OK", "df": khung([])},
            "nem": RuntimeError(CAU_LOI_BI_MAT)}


@pytest.mark.parametrize("kieu", sorted(_hong_gia()))
def test_gia_mot_ma_hong_thi_ma_ay_vang_va_khoi_noi_ra(tmp_path, monkeypatch, capsys, kieu):
    dat(monkeypatch, dong(("MUA", "ACB", T6, "08:00:00"), ("MUA", "FPT", T2, "08:00:00")),
        hong={"FPT": _hong_gia()[kieu]})
    tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == "\n".join([
        DAU_KHOI, "Vừa khớp mua:", "• ACB: 20,100", "Đang giữ:",
        "• ACB: mua 09/10 giá 20,100 · đóng 20,500 · tạm tính, sau phí: +1.53%",
        "Chưa tải được giá của 1 mã (FPT), nên lệnh của mã ấy không có trong khối này.", CAU_GIA])
    assert ra_log.count("::warning::") == 1 and LOG_GIA + "\n" in ra_log
    _sach(ra_log)


def test_chi_co_ma_hong_gia_thi_khong_noi_la_khong_co_lenh(tmp_path, monkeypatch, capsys):
    dat(monkeypatch, dong(("MUA", "ACB", T2, "08:00:00"), ("MUA", "FPT", T2, "08:00:00")),
        hong={"ACB": {"status": "FAILED", "df": None}, "FPT": {"status": "FAILED", "df": None}})
    tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == (f"{DAU_KHOI}\nChưa tải được giá của 2 mã (ACB, FPT), nên lệnh của mã ấy không có "
                            "trong khối này.")
    assert LOG_GIA in ra_log
    _sach(ra_log)


def test_khong_co_phien_lien_truoc_thi_ma_ay_tinh_la_chua_tai_duoc_gia(tmp_path, monkeypatch, capsys):
    dat(monkeypatch, dong(("MUA", "ACB", T2, "08:00:00")), gia={"ACB": [nen(T2), nen(T3)]})
    tin, _, _ = chay(tmp_path, monkeypatch, capsys)
    assert tach(tin)[1] == (f"{DAU_KHOI}\nChưa tải được giá của 1 mã (ACB), nên lệnh của mã ấy không có trong "
                            "khối này.")


def _sach(ra_log: str):
    lot = [x for x in BI_MAT if x in ra_log]
    assert not lot, (lot, ra_log)


def _no(*a, **k):
    raise KeyError(CAU_LOI_BI_MAT)


def _hong_buoc(monkeypatch, buoc):
    """Làm MỘT bước hỏng với thứ của người dùng nằm trong câu lỗi; trả tên loại lỗi (None nếu là bước giá)."""
    kho, _ = dat(monkeypatch, dong(*SO_DU))
    if buoc == "mo_kho":
        def mo(*a, **k):
            raise ValueError(CAU_LOI_BI_MAT)
        monkeypatch.setattr(ss, "open_from_secrets", mo)
        return "ValueError"
    if buoc == "doc_tab":
        monkeypatch.setattr(kho, "read_rows", _no)
        return "KeyError"
    if buoc == "tieu_de_lech":
        kho.tabs[ss.TAB_LUA_CHON][0] = ["seq", "BI-MAT ACB", "symbol", "hanh_dong"]
        return "SheetSchemaError"
    if buoc == "o_hong":
        kho.tabs[ss.TAB_LUA_CHON][1][0] = "BI-MAT ACB"      # `_from_cell` đọc số nguyên, câu lỗi chép cả ô
        return "ValueError"
    if buoc == "chua_cau_hinh":
        monkeypatch.setattr(ss, "open_from_secrets", lambda *a, **k: None)
        return "LookupError"
    if buoc == "dien_bien":
        monkeypatch.setattr(lc, "dien_bien", _no)
        return "KeyError"
    monkeypatch.setattr(lc, "nen_da_dong", _no)
    return None


@pytest.mark.parametrize("buoc", ["mo_kho", "doc_tab", "tieu_de_lech", "o_hong", "chua_cau_hinh", "dien_bien",
                                  "doi_nen"])
def test_moi_buoc_hong_thi_ban_tin_van_di_va_log_khong_mang_gi_cua_nguoi_dung(tmp_path, monkeypatch, capsys, buoc):
    cu = chay(tmp_path, monkeypatch, capsys, "khong_lenh")[0]
    loai = _hong_buoc(monkeypatch, buoc)
    tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys, "hong")
    agent, ao, su_kien = tach(tin)
    assert f"{agent}\n\n{su_kien}" == cu
    if loai is None:                         # giá hỏng cả rổ: khối vẫn dựng, nói chưa tải được
        assert "Chưa tải được giá của 10 mã (" in ao and LOG_GIA in ra_log
    else:
        assert ao == "🧾 Chưa đọc được sổ lệnh ảo của bạn."
        assert f"{LOG_SO} ({loai})\n" in ra_log
    assert ra_log.count("::warning::") == 1
    _sach(ra_log)


def test_thu_vien_in_canh_bao_ghi_log_trong_luc_tai_gia_thi_khong_ra_toi_log(tmp_path, monkeypatch, capsys,
                                                                            caplog):
    _, nguon = dat(monkeypatch, dong(*SO_DU))

    def on_ao(self, *a, **k):
        print(CAU_LOI_BI_MAT)
        print(CAU_LOI_BI_MAT, file=sys.stderr)
        warnings.warn(CAU_LOI_BI_MAT)
        logging.getLogger("nguon.gia").error(CAU_LOI_BI_MAT)
        return nguon(*a, **k)
    monkeypatch.setattr(data_collectors.VNStockCollectorAgent, "collect", on_ao)
    muc_cu = logging.root.manager.disable
    logging.disable(logging.DEBUG)                # một mức BIẾT TRƯỚC, khác mức công cụ đặt trong lúc dựng khối
    try:
        with warnings.catch_warnings(record=True) as da_canh_bao:
            warnings.simplefilter("always")
            tin, ra_log, _ = chay(tmp_path, monkeypatch, capsys)
        muc_sau = logging.root.manager.disable
    finally:
        logging.disable(muc_cu)
    assert tach(tin)[1] == KHOI_DU
    _sach(ra_log + caplog.text + " ".join(str(w.message) for w in da_canh_bao))
    assert muc_sau == logging.DEBUG               # trả lại mức log như trước


def test_log_va_dau_ra_Actions_GIONG_HET_du_so_co_lenh_hay_khong(tmp_path, monkeypatch, capsys):
    """Không chỉ vắng mã: không một con số nào trong log được đổi theo sổ của người dùng (kể cả số ký tự)."""
    tin_a, log_a, ra_a = chay(tmp_path, monkeypatch, capsys, "khong_lenh")
    dat(monkeypatch, dong(*SO_DU))
    tin_b, log_b, ra_b = chay(tmp_path, monkeypatch, capsys, "co_lenh")
    assert len(tin_b) > len(tin_a)
    assert log_a == log_b and ra_a == ra_b
    assert log_a == (f"Đã dựng bản tin ngày {D}: {len(tin_a)} ký tự, {len(tt.chia_tin(tin_a))} tin "
                     "(không tính khối lệnh ảo).\n")


def test_so_tin_tinh_cung_khong_tinh_khoi_lenh_ao(tmp_path, monkeypatch, capsys):
    tin_a, log_a, _ = chay(tmp_path, monkeypatch, capsys, "khong_lenh")
    dat(monkeypatch, dong(*SO_DU))
    monkeypatch.setattr(lc, "CAU_GIA_KHOP", "x" * 5000)
    tin_b, log_b, _ = chay(tmp_path, monkeypatch, capsys, "khoi_dai")
    assert len(tt.chia_tin(tin_b)) > 1 == len(tt.chia_tin(tin_a))
    assert log_a == log_b


@pytest.mark.parametrize("so_dong", [1, 500])
def test_buoc_gui_khong_in_so_tin(tmp_path, capsys, so_dong):
    (tmp_path / "tin.txt").write_text("\n".join(["dòng dài " * 3] * so_dong), encoding="utf-8")
    cli = _cli()
    assert cli.gui(_args(cli, "--ngay", D), env=ENV, post=Post(*[OK] * 10), ngu=lambda s: None,
                   thu_muc=tmp_path) == 0
    assert capsys.readouterr().out == "Đã gửi bản tin Telegram.\n"


def test_buoc_gui_hong_chi_in_loai_loi(tmp_path, capsys):
    (tmp_path / "tin.txt").write_text(KHOI_DU, encoding="utf-8")
    cli = _cli()
    assert cli.gui(_args(cli, "--ngay", D), env=ENV, post=Post(OSError(CAU_LOI_BI_MAT)), ngu=lambda s: None,
                   thu_muc=tmp_path) == 1
    ra = capsys.readouterr()
    assert "(OSError)" in ra.out
    _sach(ra.out + ra.err)


# ── 4. Đường đọc sổ: chỉ đọc, không in ───────────────────────────────
def test_doc_lua_chon_that_chi_doc_va_khong_in(monkeypatch, capsys):
    kho, _ = dat(monkeypatch, dong(("MUA", "ACB", T2, "08:00:00")))
    assert doc_so_that.doc_lua_chon_that() == dong(("MUA", "ACB", T2, "08:00:00"))
    monkeypatch.setattr(ss, "open_from_secrets", lambda *a, **k: None)
    assert doc_so_that.doc_lua_chon_that() is None
    assert capsys.readouterr() == ("", "")
    cay = ast.parse((GOC / "tools" / "doc_so_that.py").read_text(encoding="utf-8"))
    (ham,) = [n for n in cay.body if isinstance(n, ast.FunctionDef) and n.name == "doc_lua_chon_that"]
    goi = {n.func.attr for n in ast.walk(ham) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert goi == {"open_from_secrets", "doc_lua_chon"}


def test_cong_cu_gui_khong_nhac_toi_duong_GHI_cua_tab_lua_chon():
    for duong in ("tools/gui_ban_tin_telegram.py", "tools/doc_so_that.py"):
        dung = set()                     # mọi tên được dùng: biến, thuộc tính, tên nhập, chuỗi đưa cho getattr
        for n in ast.walk(ast.parse((GOC / duong).read_text(encoding="utf-8"))):
            if isinstance(n, ast.Name):
                dung.add(n.id)
            elif isinstance(n, ast.Attribute):
                dung.add(n.attr)
            elif isinstance(n, ast.alias):
                dung.add(n.name)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str):
                dung.add(n.value)
        assert not dung & {"them_lua_chon", "cho_phep_ghi_lua_chon"}, duong
