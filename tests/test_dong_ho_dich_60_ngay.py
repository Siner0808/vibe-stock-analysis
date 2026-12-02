"""Gác lỗi 209 (BƯỚC 312): test nhạy NGÀY phải xanh khi đồng hồ của dự án đã chạy xa +60 ngày.

LỖI THẬT (01/12/2026)
─────────────────────
`tests/test_gop_cua_so_288.py` đóng băng DỮ LIỆU (JSON thô chụp 20/11/2026) nhưng để ĐỒNG HỒ chạy
thật: `data_quality.validate` so nến cuối với `today_vn()` (`data_quality.py:283`), nên 11 ngày sau
nó báo "dữ liệu cũ 11 ngày" và `collect` trả FAILED — 7 test đỏ trên `main` khi không một dòng mã đổi.
Cổng xanh lúc viết, đỏ vào một ngày bất kỳ sau đó: lớp lỗi "test mô tả hôm qua, chạy hôm nay".

GÁC NÀY
───────
Chạy CHÍNH các test nhạy ngày với plugin `tests/dich_dong_ho_60_ngay.py` (dịch `data_quality.now_vn`
đi +60 ngày). Test nào đóng băng đúng đồng hồ của nó thì không thấy gì; test nào để đồng hồ thật lọt
vào thì ĐỎ NGAY HÔM NAY thay vì đỏ vào một ngày sau. Danh sách `FILE_NHAY_NGAY` là kết quả của một lượt
quét CẢ BỘ dưới đồng hồ +60 ngày (xem `docs/STATE.md` BƯỚC 312): file nào xuất hiện ở đó mà không
đóng băng đồng hồ phải được sửa hoặc thêm vào danh sách này.

CÁCH LY CỦA PYTEST CON (sửa lần hai, cùng ngày 01/12/2026)
──────────────────────────────────────────────────────────
Bản đầu chạy pytest con với `cwd=repo` trên file mẫu ở `tmp_path` (NGOÀI repo, không có file cấu hình
cạnh nó). Khi đối số nằm ngoài rootdir, pytest dựng rootdir ở tổ tiên chung (thư mục nhà) và DUYỆT mọi
thư mục cùng cấp trên đường xuống `tmp_path`, kể cả cả trăm thư mục lạ trong `%TEMP%`; trên Windows nó
còn `lstat` từng thư mục ấy (`_pytest/main.py`, `samefile_nofollow`). Một tiến trình khác xoá
`%TEMP%\\agy-plugin-cli-…` giữa chừng thì pytest con nổ "ERROR collecting `..\\..`" — gác phụ thuộc
vào việc máy đang chạy thứ gì khác. Nay file mẫu có `pytest.ini` ngay cạnh, pytest con chạy với
`cwd=tmp_path`, `-c <ini>` và `--rootdir`, nên không bao giờ nhìn lên trên `tmp_path`; ba test dưới
chứng minh bằng cách LÀM thư mục anh em biến mất (`tests/gia_lap_thu_muc_mat.py`).
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
TESTS = GOC / "tests"

#: Test đi qua `data_quality.validate_ohlcv` (độ mới so với `today_vn()`), trực tiếp hoặc qua `collect`.
#: Lượt quét CẢ BỘ dưới +60 ngày (01/12/2026, `docs/STATE.md` BƯỚC 312) chỉ tìm thấy MỘT file để đồng hồ
#: thật lọt vào (`test_gop_cua_so_288`, đã sửa); 18 file nhắc `now_vn`/`today_vn` đều xanh (1058 test, ~4 phút
#: — quá chậm cho gác nên chỉ giữ bốn file đi thẳng qua `validate_ohlcv`, ~6 giây).
FILE_NHAY_NGAY = (
    "tests/test_data_quality.py",
    "tests/test_gop_cua_so_288.py",
    "tests/test_gia_mot_lan_280.py",
    "tests/test_keo_bang_gia.py",
)

#: Test CHÍNH LÀ phép kiểm đồng hồ thật (so `now_vn()` với UTC thật) — đỏ dưới đồng hồ dịch theo đúng nghĩa.
LOAI_RA = ("tests/test_data_quality.py::test_gio_viet_nam_khong_phai_gio_server",)

NAP_DICH = ("-p", "dich_dong_ho_60_ngay")
NAP_MAT = ("-p", "gia_lap_thu_muc_mat")
#: Dòng plugin giả lập in ở cuối lượt chạy khi nó ĐÃ BẬT: không có nó thì "xanh khi thư mục mất" là xanh suông.
DAU_GIA_LAP = "GIA LAP BAT"


def _chay_pytest(args, *, so_ngay=None, cwd=GOC, ini=None, rootdir=None, env_them=None):
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([str(TESTS), str(GOC)])
    env["PYTHONIOENCODING"] = "utf-8"
    for k in ("VIBE_DICH_DONG_HO_NGAY", "VIBE_GIA_LAP_MAT", "VIBE_GIA_LAP_CHINH_NO"):
        env.pop(k, None)
    if so_ngay is not None:
        env["VIBE_DICH_DONG_HO_NGAY"] = str(so_ngay)
    env.update(env_them or {})
    cmd = [sys.executable, "-X", "utf8", "-m", "pytest", "-q", "-p", "no:cacheprovider"]
    if ini is not None:
        cmd += ["-c", str(ini)]
    if rootdir is not None:
        cmd.append(f"--rootdir={rootdir}")
    return subprocess.run([*cmd, *args], cwd=str(cwd), env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def _chay_mau(tmp_path, ten, *plugin, so_ngay=None, cach_ly=True, rootdir=None, env_them=None):
    """Chạy file mẫu `tmp_path/ten` trong pytest con.

    `cach_ly=True` (mặc định, đúng cách của gác): file cấu hình ngay cạnh file mẫu, `cwd=tmp_path`, `-c`, `--rootdir`.
    `cach_ly=False` là lối CŨ (cwd = repo, không file cấu hình): chỉ dùng làm ca đối chứng cho phép cách ly."""
    if cach_ly:
        ini = tmp_path / "pytest.ini"
        ini.write_text("[pytest]\n", encoding="utf-8")
        return _chay_pytest([ten, *plugin], so_ngay=so_ngay, cwd=tmp_path, ini=ini,
                            rootdir=rootdir or tmp_path, env_them=env_them)
    return _chay_pytest([str(tmp_path / ten), *plugin], so_ngay=so_ngay, env_them=env_them)


def _du(r):
    return f"mã thoát {r.returncode}\n{r.stdout[-3000:]}\n{r.stderr[-1000:]}"


MAU = '''
import datetime as dt

import data_quality as dq


def test_dong_ho_cua_du_an_{ten}():
    chenh = dq.now_vn().replace(tzinfo=None) - dt.datetime.now(dq.VN_TZ).replace(tzinfo=None)
    ngay = chenh.total_seconds() / 86400
    assert {kiem}, chenh
    assert dq.today_vn().date() == dq.now_vn().date()      # today_vn đi qua now_vn đã dịch
'''


def test_PLUGIN_that_su_dich_dong_ho_di_60_ngay_va_khong_dich_khi_khong_nap(tmp_path):
    """Máy đo của gác phải CÓ KHẢ NĂNG đỏ: không nạp plugin thì đồng hồ KHÔNG dịch (ca đối chứng),
    nạp thì dịch đủ 60 ngày, và biến môi trường đổi được số ngày."""
    (tmp_path / "test_khong_nap.py").write_text(
        MAU.format(ten="khong_nap", kiem="abs(ngay) < 0.001"), encoding="utf-8")
    (tmp_path / "test_nap60.py").write_text(
        MAU.format(ten="nap60", kiem="59.99 < ngay < 60.01"), encoding="utf-8")
    (tmp_path / "test_nap7.py").write_text(
        MAU.format(ten="nap7", kiem="6.99 < ngay < 7.01"), encoding="utf-8")
    khong = _chay_mau(tmp_path, "test_khong_nap.py")
    assert khong.returncode == 0, "đối chứng: KHÔNG nạp plugin thì đồng hồ phải thật\n" + _du(khong)
    nap = _chay_mau(tmp_path, "test_nap60.py", *NAP_DICH)
    assert nap.returncode == 0, "nạp plugin phải dịch +60 ngày\n" + _du(nap)
    bay = _chay_mau(tmp_path, "test_nap7.py", *NAP_DICH, so_ngay=7)
    assert bay.returncode == 0, "VIBE_DICH_DONG_HO_NGAY phải đổi được số ngày\n" + _du(bay)
    # và đồng hồ đã dịch thì test KHÔNG đóng băng đồng hồ phải ĐỎ (phép thử âm của cả họ lỗi)
    sai = _chay_mau(tmp_path, "test_khong_nap.py", *NAP_DICH)
    assert sai.returncode != 0, "nạp plugin mà test 'đồng hồ thật' vẫn xanh: plugin không dịch gì\n" + _du(sai)


def test_FILE_NHAY_NGAY_xanh_khi_dong_ho_chay_xa_60_ngay():
    """LỖI 209: dữ liệu đóng băng mà đồng hồ chạy thật thì đỏ khi thời gian trôi. Chạy chính các file
    ấy với đồng hồ +60 ngày; xanh nghĩa là chúng tự đóng băng đồng hồ."""
    assert FILE_NHAY_NGAY, "danh sách rỗng thì pytest chạy CẢ thư mục tests/ (và chính gác này, đệ quy)"
    for tep in FILE_NHAY_NGAY:
        assert (GOC / tep).is_file(), f"{tep} không còn — sửa FILE_NHAY_NGAY"
    for ma in LOAI_RA:                      # `--deselect` một mã không tồn tại thì im lặng: kiểm nó còn
        tep, _, ten = ma.partition("::")
        assert f"def {ten}(" in (GOC / tep).read_text(encoding="utf-8"), f"{ma} không còn — sửa LOAI_RA"
    r = _chay_pytest([*FILE_NHAY_NGAY, *NAP_DICH, *[a for t in LOAI_RA for a in ("--deselect", t)]],
                     ini=GOC / "pytest.ini", rootdir=GOC)
    assert r.returncode == 0, (
        "một test nhạy ngày ĐỎ khi đồng hồ chạy xa +60 ngày — nó để đồng hồ thật lọt vào "
        "(đóng băng `data_quality.now_vn` như `tests/test_gop_cua_so_288.py::_dong_bang_dong_ho`)\n" + _du(r))


def test_PYTEST_CON_cach_ly_khong_nhin_len_tren_tmp_path__thu_muc_anh_em_bien_mat_khong_doi_ket_qua(tmp_path):
    """Lỗi 01/12/2026 (flaky): một thư mục lạ cùng cấp với `tmp_path` biến mất giữa lúc pytest con duyệt.

    Làm đúng điều đó có chủ đích (`tests/gia_lap_thu_muc_mat.py`): (a) ĐỐI CHỨNG, chỉ Windows nơi lỗi thật
    xảy ra — lối cũ (không cách ly) PHẢI đỏ, nếu không thì phép giả lập không cắn và chứng minh dưới vô giá trị;
    (b) cách ly → xanh; (c) ép rootdir lên TRÊN `tmp_path` vẫn xanh (`-c` đứng trước, pytest con không duyệt
    lên); (d) làm mất luôn chính thư mục cha của `tmp_path` (đúng đường, không tính thứ bên trong) vẫn xanh."""
    anh_em = tmp_path.parent / f"anh_em_{tmp_path.name}"
    anh_em.mkdir()
    try:
        cua_so = {"VIBE_GIA_LAP_MAT": str(anh_em)}
        mau = tmp_path / "test_binh_thuong.py"
        mau.write_text(MAU.format(ten="binh_thuong", kiem="abs(ngay) < 0.001"), encoding="utf-8")
        if sys.platform == "win32":
            cu = _chay_mau(tmp_path, "test_binh_thuong.py", *NAP_MAT, cach_ly=False, env_them=cua_so)
            # "FileNotFoundError" chứ không riêng "gia lap": lối cũ còn nổ vì thư mục lạ THẬT biến mất trong
            # %TEMP% của máy (đo 01/12/2026: một tiến trình tạo/xoá thư mục cùng lúc làm 9/10 lượt lối cũ đỏ).
            assert cu.returncode != 0 and "FileNotFoundError" in cu.stdout, (
                "ĐỐI CHỨNG hỏng: lối cũ không cách ly mà thư mục anh em biến mất vẫn xanh — phép giả lập "
                "không cắn, các khẳng định dưới không chứng minh gì\n" + _du(cu))
            (tmp_path / "pytest.ini").unlink(missing_ok=True)
        xanh = _chay_mau(tmp_path, "test_binh_thuong.py", *NAP_MAT, env_them=cua_so)
        assert xanh.returncode == 0 and DAU_GIA_LAP in xanh.stdout, (
            "cách ly mà vẫn đỏ khi thư mục anh em mất (hoặc giả lập không bật)\n" + _du(xanh))
        len_tren = _chay_mau(tmp_path, "test_binh_thuong.py", *NAP_MAT, env_them=cua_so, rootdir=tmp_path.parent)
        assert len_tren.returncode == 0 and DAU_GIA_LAP in len_tren.stdout, (
            "ép rootdir lên trên tmp_path làm đổi kết quả\n" + _du(len_tren))
        cha_mat = _chay_mau(tmp_path, "test_binh_thuong.py", *NAP_MAT,
                            env_them={"VIBE_GIA_LAP_CHINH_NO": str(tmp_path.parent)})
        assert cha_mat.returncode == 0 and DAU_GIA_LAP in cha_mat.stdout, (
            "thư mục cha của tmp_path mất làm đổi kết quả\n" + _du(cha_mat))
        # (e) đối chứng của chế độ "đúng đường" (d): làm mất CHÍNH file mẫu thì phải ĐỎ, nếu không (d) xanh suông
        mat_mau = _chay_mau(tmp_path, "test_binh_thuong.py", *NAP_MAT, env_them={"VIBE_GIA_LAP_CHINH_NO": str(mau)})
        assert mat_mau.returncode != 0, "chế độ VIBE_GIA_LAP_CHINH_NO không cắn: (d) không chứng minh gì\n" + _du(mat_mau)
    finally:
        anh_em.rmdir()


@pytest.mark.parametrize("bac", [1, 2])
def test_LUOT_GAC_FILE_NHAY_NGAY_khong_nhin_len_tren_repo__tho_tien_cua_repo_mat_khong_doi_ket_qua(bac):
    """Kiểm gác `FILE_NHAY_NGAY` có cùng lỗ không: chạy một file của nó dưới +60 ngày khi thư mục cha (bac 1)
    hoặc ông (bac 2) của repo, đúng đường, bị làm mất — pytest con phải vẫn xanh vì rootdir là repo."""
    to_tien = GOC.parents[bac - 1]
    r = _chay_pytest(["tests/test_gop_cua_so_288.py", *NAP_DICH, *NAP_MAT], ini=GOC / "pytest.ini", rootdir=GOC,
                     env_them={"VIBE_GIA_LAP_CHINH_NO": str(to_tien)})
    assert r.returncode == 0 and DAU_GIA_LAP in r.stdout, (
        f"gác nhìn lên trên repo ({to_tien.name}) (hoặc giả lập không bật):\n" + _du(r))
