"""Plugin pytest: GIẢ LẬP một thư mục ngoài test biến mất giữa lúc pytest đang duyệt — BƯỚC 312.

CÁCH DÙNG (chỉ nạp bằng `-p`; không tự nạp):

    VIBE_GIA_LAP_MAT=<đường thư mục> PYTHONPATH=tests pytest <file> -p gia_lap_thu_muc_mat

Mọi `os.stat` / `os.lstat` / `os.scandir` / `os.listdir` chạm đúng thư mục ấy (hoặc thứ nằm trong nó)
nổ `FileNotFoundError` — hệt cái lỗi thật ngày 01/12/2026: một tiến trình khác xoá
`%TEMP%\\agy-plugin-cli-…` đúng lúc pytest `lstat` nó khi duyệt các thư mục cùng cấp với thư mục chứa
một file test nằm ngoài repo (`_pytest/main.py`, `samefile_nofollow`, chỉ chạy trên Windows).
`VIBE_GIA_LAP_CHINH_NO` cũng vậy nhưng chỉ khớp CHÍNH đường ấy, không khớp thứ nằm trong nó — dùng khi
cần làm mất một thư mục TỔ TIÊN mà không phá việc nhập module nằm dưới nó.

VÌ SAO CÓ FILE NÀY
──────────────────
`tests/test_dong_ho_dich_60_ngay.py` chạy pytest con trên file mẫu ở `tmp_path`. Bản đầu chạy với
`cwd=repo` và không có file cấu hình cạnh file mẫu nên rootdir trèo lên tới thư mục nhà và pytest duyệt
MỌI thứ cùng cấp trên đường đi (cả `%TEMP%`): test xanh hay đỏ tuỳ máy đang có gì khác chạy. Muốn chứng
minh bản sửa CÁCH LY (không chỉ "chạy 3 lần thấy xanh") thì phải làm cái lỗi xảy ra theo ý mình: plugin
này làm một thư mục anh em biến mất, có chủ đích.
"""
import os

_MUC = os.environ.get("VIBE_GIA_LAP_MAT", "")
_CHINH_NO = os.environ.get("VIBE_GIA_LAP_CHINH_NO", "")


def _chuan(p) -> str:
    return os.path.normcase(os.path.abspath(os.fspath(p)))


def _chan(p) -> bool:
    if not (_MUC or _CHINH_NO):
        return False
    try:
        q = _chuan(p)
    except TypeError:                          # mô tả tệp (số nguyên) — không phải đường
        return False
    if _MUC:
        goc = _chuan(_MUC)
        if q == goc or q.startswith(goc + os.sep):
            return True
    return bool(_CHINH_NO) and q == _chuan(_CHINH_NO)


def _boc(ten):
    that = getattr(os, ten)

    def thay(p=".", *a, **k):
        if _chan(p):
            raise FileNotFoundError(2, "gia lap: thu muc da bi xoa giua luc duyet", os.fspath(p))
        return that(p, *a, **k)
    return thay


def pytest_configure(config):
    for ten in ("stat", "lstat", "scandir", "listdir"):
        setattr(os, ten, _boc(ten))


def pytest_terminal_summary(terminalreporter):
    # Dấu hiệu trong đầu ra: một lượt "xanh khi thư mục mất" chỉ có nghĩa nếu giả lập ĐÃ BẬT.
    if _MUC or _CHINH_NO:
        terminalreporter.write_line(f"GIA LAP BAT: mat={_MUC!r} chinh_no={_CHINH_NO!r}")
