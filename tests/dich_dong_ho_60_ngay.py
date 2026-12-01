"""Plugin pytest: DỊCH đồng hồ của dự án đi +60 ngày (mặc định) — BƯỚC 312, lỗi 209.

CÁCH DÙNG (không tự nạp, không nằm trong `conftest.py` nên lượt chạy thường không đổi):

    PYTHONPATH=tests pytest <file test> -p dich_dong_ho_60_ngay

Biến môi trường `VIBE_DICH_DONG_HO_NGAY` đổi số ngày dịch (mặc định 60).

VÌ SAO CÓ FILE NÀY
──────────────────
`tests/test_gop_cua_so_288.py` đóng băng DỮ LIỆU ở 20/11/2026 nhưng để đồng hồ chạy thật;
11 ngày sau `data_quality.validate` báo "dữ liệu cũ 11 ngày" và 7 test đỏ trên `main` mà
không dòng mã nào đổi. Test đúng hôm nay có thể là bom hẹn giờ: nó chỉ lộ ra khi thời gian
trôi. Phép thử RẺ nhất để bắt cả họ lỗi này là CHẠY CHÍNH test ấy với đồng hồ đã chạy xa:
test nào đóng băng đúng đồng hồ của nó thì không thấy gì; test nào để đồng hồ thật lọt vào
sẽ ĐỎ ngay hôm nay, thay vì đỏ vào một ngày bất kỳ sau này.
`tests/test_dong_ho_dich_60_ngay.py` chạy các test nhạy ngày với plugin này.

PHẠM VI THẬT (khai thẳng): plugin chỉ dịch `data_quality.now_vn` — hàm DUY NHẤT mà mã
của dự án dùng để hỏi "bây giờ", và `today_vn` đi qua nó. Mã gọi thẳng `datetime.now()`,
`date.today()` hay `time.time()` không bị dịch; test nào cần bắt chúng phải tự thêm.
"""
import datetime as dt
import os

SO_NGAY = int(os.environ.get("VIBE_DICH_DONG_HO_NGAY", "60"))


def pytest_configure(config):
    # Chạy TRƯỚC khi thu thập test: module nào nhập `from data_quality import now_vn`
    # sau đó cũng nhận bản đã dịch.
    import data_quality as dq
    goc = dq.now_vn
    dq.now_vn = lambda: goc() + dt.timedelta(days=SO_NGAY)
