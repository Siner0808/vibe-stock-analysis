"""Gác ĐƯỜNG LỆNH THẬT của `tools/mo_ta_dow_hai_chi_so.py` (BƯỚC 314; mốc B7) — chỗ BƯỚC 309–311 chưa bao giờ chạy.

SỰ CỐ (02/12/2026, lượt chính thức của ĐO 39, BƯỚC 311): `chay_chinh_thuc` truyền `http=None` ("dùng mạng thật") vào
`http_chi_nguon(None, NGUON_IBOARD)`; hàm bọc ấy gọi `None(url, accept)` và nổ `TypeError: 'NoneType' object is not callable`
TRƯỚC mọi con số. Mọi test cũ TIÊM `http` giả, và rào pytest ở `chay_chinh_thuc` từ chối `http is None`, nên nhánh mặc định
của dòng lệnh thật chưa từng chạy (lỗi 210).

THIẾT KẾ (QUYẾT ĐỊNH CỦA LEADER 02/12/2026, Q1–Q3): rào pytest GIỮ NGUYÊN từng chữ. Test đầu-cuối chạy MỘT TIẾN TRÌNH CON
(`python -I`, nên `pytest` không nằm trong `sys.modules` và rào không áp dụng) với mọi chạm mạng / git bị thay Ở TẦNG THẤP NHẤT:
`requests.get` (cái `nguon_gia_cong_khai._http_json` gọi), `subprocess.run` (cái `git_that` gọi), `time.sleep`, và
`va_an_toan.ghi` (đường ghi file kết quả: chuyển vào thư mục tạm, KHÔNG BAO GIỜ ghi `docs/do39-ket-qua.json` trong repo). Tiến
trình con gọi đúng `python tools/mo_ta_dow_hai_chi_so.py --kiem-cua` rồi `--chinh-thuc` (`runpy`, `run_name="__main__"`), không
tiêm tham số nào: mọi mặc định (`http`, `git`, `ngu`, `nghi`, `bay_gio`, `ky`, `van_ban_cay`, `ton_tai_cay`, `dong_ho`) chạy thật.

DỮ LIỆU: HOÀN TOÀN TỔNG HỢP (chuỗi giá tuần hoàn dựng trong tiến trình con). KHÔNG kéo hay ghi lại dữ liệu VNDirect / iBoard thật
trước lượt chính thức duy nhất (leader 02/12/2026: *"Yes, synthetic only"*). Test này chứng minh DÂY NỐI và các nhánh mặc định
của dòng lệnh thật, không chứng minh gì về nội dung dữ liệu thật.

Đột biến (BƯỚC 314, ghi ở `docs/STATE.md`): bỏ dòng sửa · bọc nhầm nguồn · hàm bọc cho qua URL không phải iBoard · tắt rào pytest.

BƯỚC 311 (02/12/2026, commit 3; lỗi 211): `docs/do39-ket-qua.json` ĐÃ có (lượt chạy chính thức DUY NHẤT). Các test của BƯỚC 314 khoá
"tệp chưa có" như một bất biến, trong khi trạng thái ấy được lên kế hoạch kết thúc ở BƯỚC 311. Nay: (1) tệp kết quả là bản ghi bất
biến của MỘT lượt chạy: băm sha256 của nó GHIM ở `SHA_KET_QUA_MOT_LUOT` (giá trị của commit chứa tệp), mọi thay đổi, do test hay do
người, làm test đỏ; (2) tiến trình con đầu-cuối chạy lệnh thật CÓ ghim `Path.exists` HẸP cho đúng đường kết quả thật là "chưa có" (để
đi hết các nhánh mặc định như ở BƯỚC 314; một phép thăm dò trong chính tiến trình con chứng minh ghim không rộng hơn); (3) một lượt
KHÔNG ghim nào (trạng thái thật: tệp CÓ) chứng minh `--chinh-thuc` thoát 3, không một lời gọi mạng, không ghi gì: "chỉ một lượt".
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import subprocess
import sys

import pytest

GOC = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.append(str(GOC / "tools"))

import mo_ta_dow_hai_chi_so as M  # noqa: E402
import nguon_gia_cong_khai as ng  # noqa: E402

DUONG_THAT = M.DUONG_KET_QUA                      # bắt TRƯỚC mọi monkeypatch
TOOL = GOC / "tools" / "mo_ta_dow_hai_chi_so.py"

#: sha256 của `docs/do39-ket-qua.json` = bản ghi bất biến của lượt chạy chính thức DUY NHẤT (BƯỚC 311; commit `7ca2fd98432682970e3dcf8b8d60c9036f656a62`;
#: lệnh: `git show 7ca2fd98:docs/do39-ket-qua.json | sha256sum`). Quy xuống dòng về LF trước khi băm: `core.autocrlf` có thể đổi bản trên đĩa.
SHA_KET_QUA_MOT_LUOT = "bbafc5f886e5a0ef6cf313a6119bfb67d2737101d0e6dc522fd60c089f14154f"


def bam_van(noi: bytes) -> str:
    return hashlib.sha256(noi.replace(b"\r\n", b"\n")).hexdigest()


def bam_ket_qua_that() -> str | None:
    return bam_van(DUONG_THAT.read_bytes()) if DUONG_THAT.is_file() else None


def giu_nguyen_ket_qua_that():
    assert bam_ket_qua_that() == SHA_KET_QUA_MOT_LUOT, \
        "`docs/do39-ket-qua.json` là bản ghi bất biến của MỘT lượt chạy chính thức: không test hay người nào được đổi, xoá hay thay nó"

URL_IBOARD = ng.NGUON_IBOARD.url("chi_so", "VN30", 1, 2)
URL_VNDIRECT = ng.NGUON_VNDIRECT.url("chi_so", "VN30", 1, 2)
URL_VPS = ng.NGUON_VPS.url("chi_so", "VN30", 1, 2)


# ═════════════════════════════ 1. HÀM BỌC: `http=None` LÀ "DÙNG MẠNG THẬT" ═══════════════════════════════════
def test_http_chi_nguon_None_bao_http_json_that_cua_nguon_gia_va_cho_qua_URL_iBoard(monkeypatch):
    goi = []
    monkeypatch.setattr(ng, "_http_json", lambda url, accept="*/*": goi.append((url, accept)) or {"da": "qua"})
    bao = M.http_chi_nguon(None, ng.NGUON_IBOARD)
    assert bao(URL_IBOARD, "x/y") == {"da": "qua"}
    assert goi == [(URL_IBOARD, "x/y")]


@pytest.mark.parametrize("http_cho", [None, "gia"])
@pytest.mark.parametrize("url", [URL_VNDIRECT, URL_VPS], ids=["vndirect", "vps"])
def test_http_chi_nguon_URL_khong_phai_iBoard_la_loi_CUNG_va_khong_goi_gi(monkeypatch, http_cho, url):
    goi = []
    monkeypatch.setattr(ng, "_http_json", lambda u, a="*/*": goi.append(u) or {})
    http = None if http_cho is None else (lambda u, a="*/*": goi.append(u) or {})
    bao = M.http_chi_nguon(http, ng.NGUON_IBOARD)
    with pytest.raises(ng.NguonGiaLoi) as e:
        bao(url)
    assert not isinstance(e.value, ng._LoiTam), "lỗi CỨNG: không bị `_goi_co_thu_lai` thử lại"
    assert goi == [], "URL nguồn khác: không `http` nào (kể cả `_http_json` thật) được gọi"


# ═════════════════════════════ 2. RÀO PYTEST CÒN NGUYÊN: không git thật, không mạng thật ═════════════════════
def _git_that_bi_chan(monkeypatch):
    """Thay `subprocess.run` (tầng thấp nhất của `git_that`) bằng bản ghi: kể cả khi rào hỏng, KHÔNG git thật nào chạy."""
    nhat_ky = []

    def run(lenh, *a, **k):
        nhat_ky.append(lenh)
        raise AssertionError(f"git THẬT bị gọi dưới pytest: {lenh}")
    monkeypatch.setattr(M.subprocess, "run", run)
    return nhat_ky


def test_rao_pytest_http_None_bi_chan_TRUOC_cua_nen_git_gia_khong_duoc_goi_lan_nao(monkeypatch):
    git_that = _git_that_bi_chan(monkeypatch)
    goi_git = []
    with pytest.raises(M.CongTu) as e:
        M.chay_chinh_thuc(git=lambda *a: goi_git.append(a) or (0, ""))
    assert "pytest" in " ".join(e.value.ly_do)
    assert goi_git == [] and git_that == [], "rào phải chặn TRƯỚC khi cửa chạm `git` (giả hay thật)"


def test_rao_pytest_git_that_bi_chan_TRUOC_cua_nen_khong_git_that_va_khong_http_nao(monkeypatch):
    git_that = _git_that_bi_chan(monkeypatch)
    goi_http = []
    with pytest.raises(M.CongTu) as e:
        M.chay_chinh_thuc(http=lambda u, a="*/*": goi_http.append(u) or {})
    assert "pytest" in " ".join(e.value.ly_do)
    assert git_that == [] and goi_http == []


def test_rao_pytest_main_chinh_thuc_va_kiem_cua_khong_tiem_thi_exit_3_khong_cham_git_hay_mang(monkeypatch, capsys):
    git_that = _git_that_bi_chan(monkeypatch)
    assert M.main(["--chinh-thuc"]) == M.THOAT_CUA
    assert M.main(["--kiem-cua"]) == M.THOAT_CUA
    assert git_that == []
    giu_nguyen_ket_qua_that()


# ═════════════════════════════ 3. ĐẦU–CUỐI: DÒNG LỆNH THẬT, TIẾN TRÌNH CON, MẠNG VÀ GIT GIẢ Ở TẦNG THẤP ═════════════
#: Mã tiến trình con. Chạy dưới `python -I`: không PYTHONPATH, không site người dùng, không `pytest` trong `sys.modules`.
MA_TIEN_TRINH_CON = r'''
import contextlib, io, json, os, pathlib, re, runpy, socket, subprocess, sys, time, traceback
from datetime import datetime, timedelta, timezone

GOC, RA, CHE_DO = sys.argv[1], sys.argv[2], sys.argv[3]       # CHE_DO: `ghim_chua_co` | `khong_ghim` (trạng thái thật: tệp CÓ)
sys.path.insert(0, GOC)                                   # `-I` bỏ PYTHONPATH: tự đặt đường nhập
sys.path.append(os.path.join(GOC, "tools"))
TOOL = os.path.join(GOC, "tools", "mo_ta_dow_hai_chi_so.py")
TOM_TAT = {"khong_pytest": "pytest" not in sys.modules, "che_do": CHE_DO}

import pandas as pd
import requests
import va_an_toan
import chuoi_chi_so as CC
import nguon_gia_cong_khai as ng


# ── lưới an toàn: mọi đường mạng thật bị chặn (nếu một tầng thay hỏng thì nổ chứ không ra mạng) ──
def _chan_mang(*a, **k):
    raise AssertionError("mang that bi chan o tien trinh con")
socket.socket.connect = _chan_mang
socket.getaddrinfo = _chan_mang
socket.create_connection = _chan_mang


# ── dữ liệu TỔNG HỢP: chuỗi giá tuần hoàn, mỗi ngày làm việc từ TU_NGAY tới hôm nay (giờ ICT) ──
def _ts(d):
    return int(pd.Timestamp(d).tz_localize("UTC").timestamp())

LEGS = {
    "A": [(200, 20), (-100, 10), (200, 20), (-300, 30), (150, 15), (-100, 10), (200, 20), (-250, 25)],
    "B": [(200, 20), (-100, 10), (200, 20), (-300, 25), (150, 15), (-100, 10), (200, 40), (-250, 25)],
    "C": [(200, 20), (-100, 10), (200, 20), (-300, 28), (150, 15), (-100, 10), (200, 30), (-250, 25)],
}
HOM_NAY = (datetime.now(timezone.utc) + timedelta(hours=7)).date()
_TAT_CA = list(pd.bdate_range(CC.TU_NGAY, HOM_NAY))
#: Thưa hoá (cứ 5 ngày làm việc một nến, giữ nến ĐẦU = TU_NGAY và nến CUỐI): lõi đo tốn ~5 phút trên ~2.400 hàng (BƯỚC 309), mà test này
#: chỉ cần dây nối chạy tới lúc ghi file. Cửa sổ ghim (nến đầu ≤ TU_NGAY + 7 ngày) và độ mới của nến cuối giữ nguyên.
NGAY = [_TAT_CA[i] for i in sorted(set(range(0, len(_TAT_CA), 5)) | {len(_TAT_CA) - 1})]


def _cot(legs, he_so=1.0):
    dong = [1000.0]
    while len(dong) < len(NGAY):
        for delta, so in legs:
            for _ in range(so):
                dong.append(dong[-1] + delta / so)
    c = dong[:len(NGAY)]
    return {"t": [_ts(d) for d in NGAY], "o": [x * he_so for x in c], "h": [(x + 3.0) * he_so for x in c],
            "l": [(x - 3.0) * he_so for x in c], "c": [x * he_so for x in c], "v": [1000] * len(NGAY)}

KHO = {("vndirect", "VN30"): _cot(LEGS["A"]), ("vndirect", "VNMID"): _cot(LEGS["B"]), ("vndirect", "VN100"): _cot(LEGS["C"]),
       ("iboard", "VN30"): _cot(LEGS["A"]), ("iboard", "VN100"): _cot(LEGS["C"]), ("iboard", "VNMIDCAP"): _cot(LEGS["B"], 0.001)}
RONG = {"t": [], "o": [], "h": [], "l": [], "c": [], "v": []}


# ── TẦNG THẤP 1: `requests.get` (cái `ng._http_json` thật gọi; `_http_json` KHÔNG bị thay) ──
HTTP = []
class _Tl:
    status_code = 200
    def __init__(self, j):
        self._j = j
    def json(self):
        return self._j

def _get(url, timeout=None, headers=None, **k):
    ns = "vndirect" if "vndirect" in url else "iboard" if "iboard" in url else "vps" if "vps" in url else "la"
    ma = re.search(r"symbol=([A-Za-z0-9]+)", url).group(1)
    HTTP.append({"ns": ns, "ma": ma, "url": url.split("?")[0], "ua": (headers or {}).get("User-Agent"), "timeout": timeout})
    cot = KHO.get((ns, ma), RONG)
    return _Tl({"code": "SUCCESS", "data": cot} if ns == "iboard" else {"s": "ok", **cot})
requests.get = _get


# ── TẦNG THẤP 2: `time.sleep` (cái `ngu=None` mặc định gọi) ──
NGU = []
time.sleep = lambda s: NGU.append(s)


# ── TẦNG THẤP 3: `subprocess.run` (cái `git_that` gọi) — git GIẢ cho cửa MỞ ──
GIT = []
VAN_TIEU_CHI = open(os.path.join(GOC, "docs", "TIEU-CHI-DOC-TRUOC.md"), encoding="utf-8").read()

def _run(lenh, *a, **k):
    assert lenh[0] == "git", lenh
    doi = lenh[1:]
    GIT.append(list(doi))
    rc, ra = 0, ""
    if doi[0] == "show":
        ra = VAN_TIEU_CHI
    elif doi[0] == "cat-file":
        if doi[-1].endswith(":docs/do39-ket-qua.json"):
            rc = 128                                          # chưa có ở origin/main
    elif doi[0] == "rev-parse":
        ra = ("a" * 40 if doi[1] == "HEAD" else "b" * 40) + "\n"
    elif doi[0] not in ("fetch", "merge-base", "diff"):
        raise AssertionError(lenh)
    return subprocess.CompletedProcess(lenh, rc, ra, "")
subprocess.run = _run


# ── TẦNG THẤP 4: `va_an_toan.ghi` (đường ghi file kết quả) — chuyển vào thư mục tạm, KHÔNG ghi repo ──
GHI = []
def _ghi(duong, noi_dung):
    GHI.append(str(duong))
    with open(os.path.join(RA, os.path.basename(str(duong))), "w", encoding="utf-8", newline="\n") as f:
        f.write(noi_dung)
va_an_toan.ghi = _ghi


# ── GHIM `Path.exists` (BƯỚC 311): HẸP, chỉ cho ĐÚNG đường kết quả thật (sau `realpath`) là "chưa có", mọi đường khác nguyên ─
DUONG_KET_QUA_THAT = os.path.join(GOC, "docs", "do39-ket-qua.json")
if CHE_DO == "ghim_chua_co":
    _KEY = os.path.normcase(os.path.realpath(DUONG_KET_QUA_THAT))
    _exists_goc = pathlib.Path.exists
    def _exists_hep(self, *a, **k):
        if os.path.normcase(os.path.realpath(str(self))) == _KEY:
            return False
        return _exists_goc(self, *a, **k)
    pathlib.Path.exists = _exists_hep
TOM_TAT["tham_do_exists"] = {
    "ket_qua_that_tren_dia": os.path.exists(DUONG_KET_QUA_THAT),
    "ket_qua_that_qua_Path": pathlib.Path(DUONG_KET_QUA_THAT).exists(),
    "tep_khac_co_that": pathlib.Path(os.path.join(GOC, "README.md")).exists(),
    "tep_khong_co": pathlib.Path(os.path.join(GOC, "docs", "khong-co-tep-nay.json")).exists(),
    "thu_muc_goc": pathlib.Path(GOC).exists(),
}


def _chay(co):
    sys.argv = [TOOL, co]
    ra, loi, rc, vet = io.StringIO(), io.StringIO(), None, ""
    with contextlib.redirect_stdout(ra), contextlib.redirect_stderr(loi):
        try:
            runpy.run_path(TOOL, run_name="__main__")
        except SystemExit as e:
            rc = e.code
        except BaseException:
            rc, vet = -1, traceback.format_exc()
    return {"rc": rc, "stdout": ra.getvalue(), "stderr": loi.getvalue(), "vet": vet}


TOM_TAT["kiem_cua"] = _chay("--kiem-cua")
TOM_TAT["git_kiem_cua"] = list(GIT)
GIT.clear()
TOM_TAT["chinh_thuc"] = _chay("--chinh-thuc")
TOM_TAT["git_chinh_thuc"] = list(GIT)
TOM_TAT["http"] = HTTP
TOM_TAT["so_lan_ngu"] = len(NGU)
TOM_TAT["ghi"] = GHI
with open(os.path.join(RA, "tom_tat.json"), "w", encoding="utf-8") as f:
    json.dump(TOM_TAT, f, ensure_ascii=False)
'''


def _chay_tien_trinh_con(tmp_path_factory, che_do):
    ra = tmp_path_factory.mktemp("do39_dau_cuoi")
    ma = ra / "tien_trinh_con.py"
    ma.write_text(MA_TIEN_TRINH_CON, encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(ma), str(GOC), str(ra), che_do], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=600, cwd=str(ra))
    tom_tat = ra / "tom_tat.json"
    assert tom_tat.is_file(), f"tiến trình con chết trước khi ghi tóm tắt (exit {r.returncode}):\n{r.stdout}\n{r.stderr}"
    ket = ra / "do39-ket-qua.json"
    return json.loads(tom_tat.read_text(encoding="utf-8")), ra, (json.loads(ket.read_text(encoding="utf-8")) if ket.is_file() else None)


@pytest.fixture(scope="module")
def chay_that(tmp_path_factory):
    """MỘT lượt: tiến trình con gọi dòng lệnh thật hai lần (`--kiem-cua`, `--chinh-thuc`) với `Path.exists` ghim HẸP cho đường kết quả thật
    là "chưa có" (như trước lượt chạy chính thức). Trả (tóm tắt, thư mục ra, kết quả)."""
    return _chay_tien_trinh_con(tmp_path_factory, "ghim_chua_co")


@pytest.fixture(scope="module")
def chay_khi_da_co_tep(tmp_path_factory):
    """MỘT lượt KHÔNG ghim nào: trạng thái thật, `docs/do39-ket-qua.json` CÓ. Cùng dòng lệnh thật, cùng mạng và git giả ở tầng thấp."""
    return _chay_tien_trinh_con(tmp_path_factory, "khong_ghim")


def test_dau_cuoi_tien_trinh_con_that_su_chay_ngoai_pytest_nen_nhanh_http_None_la_nhanh_THAT(chay_that):
    tom_tat, _, _ = chay_that
    assert tom_tat["khong_pytest"] is True, "có pytest trong tiến trình con: rào sẽ chặn và nhánh `http=None` không được chạy"


def test_dau_cuoi_dong_lenh_chinh_thuc_thoat_0_khong_traceback_va_ghi_ket_qua(chay_that):
    tom_tat, _, ket = chay_that
    ct = tom_tat["chinh_thuc"]
    assert ct["vet"] == "" and "Traceback" not in ct["stderr"], ct["vet"] + ct["stderr"]
    assert ct["rc"] == 0, ct["stderr"]
    assert ket is not None and ket["che_do"] == "chinh_thuc" and ket["lenh"] == M.LENH_CHINH_THUC
    assert f"Đã ghi {M.TEN_KET_QUA}" in ct["stdout"]


def test_dau_cuoi_cua_CHAY_THAT_qua_kiem_cong_giay_phep_la_tem_git_cua_git_gia_khong_phai_bo_qua(chay_that):
    tom_tat, _, ket = chay_that
    kc = tom_tat["kiem_cua"]
    assert kc["rc"] == 0 and "CỬA MỞ" in kc["stdout"], kc["stdout"] + kc["stderr"]
    assert ket["ban_dau"]["git"] == {"head": "a" * 40, "origin_main": "b" * 40}, "chỉ `kiem_cong` dựng được `PhepChay` mang HEAD này"
    cua = tom_tat["git_chinh_thuc"]
    assert cua == tom_tat["git_kiem_cua"], "`--chinh-thuc` chạy lại ĐÚNG chuỗi lệnh git của cửa"
    ten = [c[0] for c in cua]
    assert ten[0] == "fetch" and "show" in ten and "merge-base" in ten and ten[-2:] == ["rev-parse", "rev-parse"]
    assert ten.count("diff") == len(M.FILE_GHIM) and ten.count("cat-file") == len(M.FILE_GHIM) + 1


def test_dau_cuoi_mang_chi_di_qua_requests_get_va_dung_nguon_dung_so_lan(chay_that):
    tom_tat, _, _ = chay_that
    http = tom_tat["http"]
    ma_vndirect = sorted(g["ma"] for g in http if g["ns"] == "vndirect")
    ma_iboard = sorted(g["ma"] for g in http if g["ns"] == "iboard")
    assert ma_vndirect == ["VN100", "VN30", "VNMID"], "VNDirect cho phép đo: đúng MỘT lần mỗi chuỗi, không nguồn nào khác"
    assert ma_iboard == ["VN30"], "iBoard CHỈ cho đối chứng (vi): đúng MỘT lần, VN30"
    assert {g["ns"] for g in http} == {"vndirect", "iboard"} and len(http) == 4
    assert {g["ua"] for g in http} == {ng.USER_AGENT} and all(g["timeout"] == ng.TIMEOUT_GIAY for g in http)
    assert {g["url"] for g in http} == {URL_VNDIRECT.split("?")[0], URL_IBOARD.split("?")[0]}
    assert tom_tat["so_lan_ngu"] > 0, "nhánh `ngu=None` -> `time.sleep` mặc định phải chạy (nghỉ giữa các lần gọi)"


def test_dau_cuoi_file_ket_qua_chi_ghi_vao_thu_muc_tam_va_dung_duong_chinh_thuc_khong_cham_repo(chay_that):
    tom_tat, ra, _ = chay_that
    assert [pathlib.Path(p).resolve() for p in tom_tat["ghi"]] == [DUONG_THAT.resolve()], "dụng cụ phải NHẮM đúng đường chính thức"
    assert (ra / "do39-ket-qua.json").is_file()
    giu_nguyen_ket_qua_that()                          # test không được đổi `docs/do39-ket-qua.json` thật (nay là bản ghi bất biến)


def test_dau_cuoi_lan_chay_dung_du_lieu_tong_hop_khong_phai_du_lieu_that(chay_that):
    """Chữ ký của dữ liệu tổng hợp: chuỗi dựng bằng tay có đúng 150 phiên mỗi chu kỳ, nên bảng đã khai phải có lật."""
    _, _, ket = chay_that
    lat = ket["da_khai"]["M1"]["VN30-VNMidcap"]["VN30"]
    assert lat["n"] >= M.NGUONG_LAT
    assert ket["bao_kem"]["B2"]["dung_duoc"] is True


def test_file_test_nay_khong_mo_mang_that_va_khong_ghi_file_ket_qua_that():
    import ast
    cay = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    goi = {n.func.attr for n in ast.walk(cay) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert not (goi & {"urlopen", "create_connection"}), "test ở tiến trình cha không mở mạng"
    giu_nguyen_ket_qua_that()


# ═════════════════════════════ 4. BƯỚC 311: TỆP KẾT QUẢ ĐÃ CÓ — BẤT BIẾN, GHIM HẸP, VÀ "CHỈ MỘT LƯỢT" ═══════════════════════
def test_ket_qua_cua_luot_chinh_thuc_duy_nhat_dung_bam_da_ghim():
    giu_nguyen_ket_qua_that()


def test_bam_dua_xuong_dong_ve_LF_nen_CRLF_cua_autocrlf_khong_lam_do():
    assert bam_van(b"a\r\nb\n") == bam_van(b"a\nb\n") != bam_van(b"a\nb")


def test_hang_bam_ghim_giong_het_o_hai_file_test():
    """Hằng này sống ở hai file test (mỗi file chạy được một mình, cổng 4); trôi ra khỏi nhau là đỏ."""
    khac = (GOC / "tests" / "test_mo_ta_dow_hai_chi_so.py").read_text(encoding="utf-8")
    assert f'SHA_KET_QUA_MOT_LUOT = "{SHA_KET_QUA_MOT_LUOT}"' in khac


def test_ghim_exists_la_HEP_chi_dung_duong_ket_qua_that_con_moi_duong_khac_nguyen(chay_that):
    tom_tat, _, _ = chay_that
    tdo = tom_tat["tham_do_exists"]
    assert tdo["ket_qua_that_tren_dia"] is True, "tệp kết quả thật CÓ trên đĩa (đo bằng `os.path.exists`, không qua ghim)"
    assert tdo["ket_qua_that_qua_Path"] is False, "ghim phải làm đường kết quả thật báo 'chưa có' qua `Path.exists`"
    assert tdo["tep_khac_co_that"] is True and tdo["thu_muc_goc"] is True, "ghim KHÔNG được làm đường khác báo 'chưa có'"
    assert tdo["tep_khong_co"] is False


def test_mot_luot_duy_nhat_khi_tep_ket_qua_da_co_dong_lenh_chinh_thuc_thoat_3_khong_mang_khong_ghi(chay_khi_da_co_tep):
    """Trạng thái THẬT (không ghim): tệp CÓ. `--chinh-thuc` từ chối ở cửa, TRƯỚC mọi lời gọi mạng, không ghi gì."""
    tom_tat, ra, ket = chay_khi_da_co_tep
    tdo = tom_tat["tham_do_exists"]
    assert tom_tat["che_do"] == "khong_ghim" and tom_tat["khong_pytest"] is True
    assert tdo["ket_qua_that_tren_dia"] is True and tdo["ket_qua_that_qua_Path"] is True, "lượt này KHÔNG được ghim `Path.exists`"
    ct = tom_tat["chinh_thuc"]
    assert ct["vet"] == "" and ct["rc"] == M.THOAT_CUA == 3, ct["stdout"] + ct["stderr"]
    assert "CỬA TỪ CHỐI" in ct["stderr"] and f"{M.TEN_KET_QUA} da co o cay lam viec (mot lan, khong chay lai)" in ct["stderr"]
    assert tom_tat["http"] == [] and tom_tat["so_lan_ngu"] == 0, "từ chối TRƯỚC mọi lời gọi mạng (và mọi lần nghỉ)"
    assert tom_tat["ghi"] == [] and ket is None and not (ra / "do39-ket-qua.json").exists(), "không ghi gì"
    assert tom_tat["kiem_cua"]["rc"] == 3, "cả `--kiem-cua` cũng đỏ khi tệp đã có"
    giu_nguyen_ket_qua_that()
