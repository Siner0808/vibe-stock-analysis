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
"""
import os
import subprocess
import sys
from pathlib import Path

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


def _chay_pytest(args, so_ngay=None):
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([str(TESTS), str(GOC)])
    env["PYTHONIOENCODING"] = "utf-8"
    env.pop("VIBE_DICH_DONG_HO_NGAY", None)
    if so_ngay is not None:
        env["VIBE_DICH_DONG_HO_NGAY"] = str(so_ngay)
    return subprocess.run([sys.executable, "-X", "utf8", "-m", "pytest", "-q", "-p", "no:cacheprovider",
                           *args], cwd=str(GOC), env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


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
    khong = _chay_pytest([str(tmp_path / "test_khong_nap.py")])
    assert khong.returncode == 0, "đối chứng: KHÔNG nạp plugin thì đồng hồ phải thật\n" + _du(khong)
    nap = _chay_pytest([str(tmp_path / "test_nap60.py"), "-p", "dich_dong_ho_60_ngay"])
    assert nap.returncode == 0, "nạp plugin phải dịch +60 ngày\n" + _du(nap)
    bay = _chay_pytest([str(tmp_path / "test_nap7.py"), "-p", "dich_dong_ho_60_ngay"], so_ngay=7)
    assert bay.returncode == 0, "VIBE_DICH_DONG_HO_NGAY phải đổi được số ngày\n" + _du(bay)
    # và đồng hồ đã dịch thì test KHÔNG đóng băng đồng hồ phải ĐỎ (phép thử âm của cả họ lỗi)
    sai = _chay_pytest([str(tmp_path / "test_khong_nap.py"), "-p", "dich_dong_ho_60_ngay"])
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
    r = _chay_pytest([*FILE_NHAY_NGAY, "-p", "dich_dong_ho_60_ngay",
                      *[a for t in LOAI_RA for a in ("--deselect", t)]])
    assert r.returncode == 0, (
        "một test nhạy ngày ĐỎ khi đồng hồ chạy xa +60 ngày — nó để đồng hồ thật lọt vào "
        "(đóng băng `data_quality.now_vn` như `tests/test_gop_cua_so_288.py::_dong_bang_dong_ho`)\n" + _du(r))
