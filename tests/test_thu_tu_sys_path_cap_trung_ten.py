"""Gác cho LỚP "tên có ở cả gốc lẫn `tools/`" — vòng tròn nhập tuỳ thứ tự thu thập (BƯỚC 330).

VÌ SAO CÓ FILE NÀY
──────────────────
BƯỚC 329 đo trên `origin/main` `a16a01b` sạch: thu thập `tests/test_chuong_bao_quet.py` rồi
`tests/test_chuong_bai_hoc.py` trong CÙNG một lượt nổ
`AttributeError: partially initialized module 'hau_kiem_loi' … no attribute 'MODEL'`; chạy mỗi
file riêng thì xanh (cổng 4 chạy từng file nên không thấy).

Cơ chế (dựng lại ở `test_CA_THAT_…`): file đầu `sys.path.insert(0, …/tools)`; file sau nhập
`sheets_store`, nó `import hau_kiem_loi`, và `hau_kiem_loi` ra `tools/hau_kiem_loi.py` (đứng trước gốc),
file ấy lại `import hau_kiem_loi as hk` — chính nó, mới nạp nửa chừng — rồi đọc `hk.MODEL`. Không chỉ
một tên: mọi `tools/<tên>.py` có cùng tên với `<tên>.py` ở gốc đều nhập module gốc cùng tên.

Sửa ở phía TEST, một chỗ cho cả lớp: `tests/conftest.py::pytest_collectstart` đưa gốc về đầu
`sys.path` trước mỗi lần thu thập. Sản xuất không dính (mọi điểm vào đặt gốc trước `tools/`).
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
CONFTEST = GOC / "tests" / "conftest.py"


def _cap_trung_ten() -> list[str]:
    """Tên có ở gốc VÀ `tools/` — tính từ đĩa, không gõ tay (thêm cặp thứ tám là gác tự thấy)."""
    return sorted({p.stem for p in GOC.glob("*.py")} & {p.stem for p in (GOC / "tools").glob("*.py")})


def test_CAP_TRUNG_TEN_tinh_tu_dia_va_co_hau_kiem_loi():
    cap = _cap_trung_ten()
    assert "hau_kiem_loi" in cap, cap
    assert len(cap) >= 5, f"chi thay {len(cap)} cap — may do hong? {cap}"


def test_CA_THAT_thu_thap_chuong_bao_quet_roi_chuong_bai_hoc_KHONG_no():
    """Dựng lại nguyên văn ca của BƯỚC 329: hai file, đúng thứ tự, một lượt thu thập."""
    nguon = (GOC / "tests" / "test_chuong_bao_quet.py").read_text(encoding="utf-8")
    assert "sys.path.insert(0, os.path.join(" in nguon and '"tools"))' in nguon, (
        "test_chuong_bao_quet.py khong con dat tools/ len dau sys.path — ca that da doi, dung lai ca")
    kq = subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider",
         "tests/test_chuong_bao_quet.py", "tests/test_chuong_bai_hoc.py"],
        cwd=str(GOC), capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert kq.returncode == 0, (kq.stdout + kq.stderr)[-1500:]
    assert "partially initialized" not in kq.stdout + kq.stderr


_MA_NGUON = r"""
import importlib.util, sys
goc, ten = sys.argv[1], sys.argv[2]
sys.path[:0] = [goc + '/tests']
import conftest          # nhập TRƯỚC khi dựng trạng thái xấu: đầu file conftest tự chèn gốc vào đầu path
sys.path = [p for p in sys.path if p not in ('', goc)]   # bỏ cwd và gốc (cwd của -c là gốc repo)
sys.path[:0] = [goc + '/tools']                          # trạng thái XẤU: tools/ đứng trước gốc
sys.path.append(goc)                                     # gốc còn đó nhưng ở SAU — hình dạng file test trước để lại
truoc = importlib.util.find_spec(ten).origin
assert truoc.replace(chr(92), '/').endswith('/tools/' + ten + '.py'), 'trang thai xau khong xau: ' + truoc
conftest.dua_goc_len_truoc_tools()
assert sys.path[0] == goc and sys.path.count(goc) == 1, ('goc phai dung dau, dung 1 lan', sys.path[:4])
print(importlib.util.find_spec(ten).origin)
"""


@pytest.mark.parametrize("ten", _cap_trung_ten())
def test_MOI_cap_trung_ten_giai_ra_BAN_GOC_sau_khi_dua_goc_len_dau(ten):
    kq = subprocess.run([sys.executable, "-X", "utf8", "-c", _MA_NGUON, str(GOC), ten],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert kq.returncode == 0, kq.stderr[-800:]
    ra = Path(kq.stdout.strip().splitlines()[-1]).resolve()
    assert ra == (GOC / f"{ten}.py").resolve(), f"{ten} giai ra {ra}, khong phai ban o goc"


# ── cùng lớp ấy ở LÚC CHẠY (BƯỚC 338) ────────────────────────────────────

_CA_CHEN = ("tests/test_skill_quy_trinh.py", "test_moi_TEN_LUAT_cua_bash_nhac_toi_deu_co_that")
_CA_NHAP = ("tests/test_so_bai_hoc.py",
            "test_DUONG_THAT_dong_nhat_ky_doc_tu_Sheets_chay_duoc_qua_so_bai_hoc")


def test_CA_THAT_mot_test_chen_tools_LUC_CHAY_khong_lam_test_sau_nhap_nham():
    """Hook thu thập không che được lượt CHẠY: ca đầu `sys.path.insert(0, …/tools)` TRONG THÂN test,
    ca sau là lần đầu trong tiến trình nhập `sheets_store` — trước BƯỚC 338 nó ra
    `tools/hau_kiem_loi.py` và nổ `partially initialized module`. Gặp một lần trong lượt `-n auto`
    14 file (BƯỚC 339), dựng lại được bằng đúng hai ca theo đúng thứ tự."""
    # hai gia dinh cua ca: mat mot trong hai thi ca xanh ma khong canh gi
    ham = {n.name: n for n in ast.parse((GOC / _CA_CHEN[0]).read_text(encoding="utf-8")).body
           if isinstance(n, ast.FunctionDef)}
    assert "sys.path.insert(0, str(GOC / 'tools'))" in ast.unparse(ham[_CA_CHEN[1]]), "ca chen da doi"
    dau_file = ast.parse((GOC / _CA_NHAP[0]).read_text(encoding="utf-8")).body
    assert not any(isinstance(n, ast.Import) and any(a.name == "sheets_store" for a in n.names)
                   for n in dau_file), "ca nhap da nhap sheets_store o muc module — dung lai ca"
    kq = subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "pytest", "-q", "-p", "no:cacheprovider",
         "::".join(_CA_CHEN), "::".join(_CA_NHAP)],
        cwd=str(GOC), capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert kq.returncode == 0, (kq.stdout + kq.stderr)[-1500:]
    assert "2 passed" in kq.stdout, kq.stdout[-500:]


def test_HOOK_pytest_runtest_setup_GOI_dua_goc_len_truoc_tools_AST():
    cay = ast.parse(CONFTEST.read_text(encoding="utf-8"))
    ham = {n.name: n for n in cay.body if isinstance(n, ast.FunctionDef)}
    assert "pytest_runtest_setup" in ham, sorted(ham)
    goi = [n.func.id for n in ast.walk(ham["pytest_runtest_setup"])
           if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
    assert goi == ["dua_goc_len_truoc_tools"], goi


def test_HOOK_pytest_collectstart_GOI_dua_goc_len_truoc_tools_AST():
    """Có hàm mà không ai gọi thì gác trên chỉ kiểm hàm. Đọc AST, không `in` (CLAUDE.md)."""
    cay = ast.parse(CONFTEST.read_text(encoding="utf-8"))
    ham = {n.name: n for n in cay.body if isinstance(n, ast.FunctionDef)}
    assert "dua_goc_len_truoc_tools" in ham and "pytest_collectstart" in ham, sorted(ham)
    goi = [n.func.id for n in ast.walk(ham["pytest_collectstart"])
           if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
    assert goi == ["dua_goc_len_truoc_tools"], goi
    # Hàm đưa gốc lên ĐẦU: có `sys.path.insert(0, …)` và KHÔNG `append`.
    cuoc = [(n.func.attr, n.args[0].value if n.args and isinstance(n.args[0], ast.Constant) else None)
            for n in ast.walk(ham["dua_goc_len_truoc_tools"])
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and ast.unparse(n.func.value) == "sys.path"]
    assert ("insert", 0) in cuoc and not any(t == "append" for t, _ in cuoc), cuoc
