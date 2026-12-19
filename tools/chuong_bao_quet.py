"""Chuông báo: ngày làm việc mà không có lượt quét nào thành công.

VÌ SAO CÓ FILE NÀY
──────────────────
Từ 20/08/2026 Task Scheduler đã tắt, chỉ còn GitHub Actions quét sổ lệnh.
Trước đó máy cục bộ vô tình làm lưới dự phòng; giờ không còn. Một ngày mà
mọi lượt Actions đều hỏng thì ngày đó không được quét, sổ lệnh không cập
nhật, và **không ai biết** — đúng kiểu hỏng âm thầm mà dự án này đã dính
nhiều lần.

SOÁT NHIỀU NGÀY, KHÔNG CHỈ HÔM NAY
──────────────────────────────────
Chuông chạy bằng chính cron GitHub — thứ đã đo được là rơi mất khoảng một
nửa số nhịp (xem CLAUDE.md, mục "Quét tự động"). Chuông không kêu thì im
lặng, đúng thứ nó sinh ra để chống.

Nên mỗi lượt chuông soát SO_NGAY_SOAT ngày làm việc gần nhất chứ không chỉ
hôm nay. Một nhịp chuông bị rơi thì nhịp hôm sau vẫn bắt được ngày đó. Nó
không xoá được rủi ro — nhiều nhịp liên tiếp cùng rơi thì vẫn im — nhưng
thu hẹp cửa sổ im lặng từ "một nhịp" xuống "SO_NGAY_SOAT nhịp liên tiếp".

ĐO CÁI GÌ
─────────
Đếm **lượt chạy thành công của workflow quét**, không phải đếm bản ghi mới
trong sổ. Hai lý do:

  - Cái cần canh là "máy quét có chạy không", và đó đúng là thứ lượt chạy
    nói. Sổ không có bản ghi mới còn có thể vì thị trường nghỉ lễ.
  - Đọc sổ đòi credential Google; đọc lượt chạy chỉ cần GITHUB_TOKEN mà
    Actions tự cấp. Ít bộ phận hơn thì ít chỗ hỏng hơn.

Hệ quả phải biết: một lượt chạy "thành công" nhưng quét ra 0 mã vẫn được
tính là có quét. Chuông này canh sự VẮNG MẶT của phép quét, không canh
chất lượng của nó.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import sys
import urllib.error
import urllib.request

# Ngày workflow quét bắt đầu tồn tại. Không soát trước mốc này — trước đó
# vắng lượt chạy là chuyện đương nhiên, báo động sẽ là báo động giả.
NGAY_BAT_DAU = "2026-08-13"

# Số ngày làm việc soát mỗi lượt. 3 để một nhịp chuông rơi vẫn được nhịp
# sau phủ, mà không lôi lại quá xa quá khứ.
SO_NGAY_SOAT = 3

TEN_WORKFLOW_QUET = "quet-so-lenh.yml"

# Giờ (giờ, phút) UTC mà chuông KHAI là nó chạy: 09:23 UTC = 16:23 ICT. Gõ lại
# ở đây thì phải có gác: `tests/test_chuong_bao_quet_nua_dem.py` đọc dòng cron
# của chuong-bao-quet.yml và so. Ngày D chỉ bị HỎI khi giờ này của ngày D đã qua.
GIO_CHUONG_UTC = (9, 23)

# Giờ (giờ, phút) UTC mà nến NGÀY đã đóng: 15:30 ICT = 08:30 UTC
# (`data_quality.GIO_NEN_DA_DONG` trừ 7 giờ). `run_daily` chỉ ghi sổ trên nến đã
# đóng, nên một lượt quét tạo ra SAU mốc này của ngày D mới có thể xử lý nến D;
# tạo ra TRƯỚC mốc ấy (kể cả sau nửa đêm UTC) chỉ xử lý được nến ngày trước.
# Không nhập `data_quality` (kéo theo pandas): chuông chỉ dùng thư viện chuẩn.
# Gác so với `data_quality`: tests/test_chuong_bao_quet_nua_dem.py.
GIO_NEN_DONG_UTC = (8, 30)


# ─────────────────────────────────────────────────────────────────────
# Phần thuần — không mạng, không đồng hồ. Đây là phần được test.
# ─────────────────────────────────────────────────────────────────────

def cac_ngay_lam_viec(den_ngay: _dt.date, so_ngay: int = SO_NGAY_SOAT,
                      tu_ngay: str = NGAY_BAT_DAU) -> list[str]:
    """SO_NGAY ngày làm việc gần nhất tính ngược từ `den_ngay`, gồm cả nó.

    Bỏ thứ Bảy và Chủ nhật (cron quét chỉ chạy T2–T6). Cắt ở `tu_ngay` để
    không soát giai đoạn workflow chưa tồn tại.
    """
    if so_ngay < 1:
        raise ValueError(f"so_ngay phải >= 1, nhận {so_ngay}")

    moc = _dt.date.fromisoformat(tu_ngay)
    ra: list[str] = []
    ngay = den_ngay
    while len(ra) < so_ngay and ngay >= moc:
        if ngay.weekday() < 5:          # 0=T2 … 4=T6
            ra.append(ngay.isoformat())
        ngay -= _dt.timedelta(days=1)
    return sorted(ra)


def _ngay_lam_viec_moi_nhat(luc: _dt.datetime,
                            moc: tuple[int, int]) -> _dt.date:
    """Ngày làm việc D MỚI NHẤT mà `D lúc moc (UTC) <= luc`.

    Một công thức cho cả hai câu hỏi dưới đây: lùi `luc` đi đúng `moc` giờ-phút
    rồi lấy ngày UTC (bằng nhau thì tính là ĐÃ QUA), rồi lùi qua thứ Bảy và
    Chủ nhật (T2 sau nửa đêm, T7, CN đều về thứ Sáu). Đồng hồ phải có múi giờ:
    ngày lịch của máy hay của người chạy không được lọt vào đây.
    """
    if not isinstance(luc, _dt.datetime) or luc.utcoffset() is None:
        raise TypeError(
            f"cần datetime CÓ múi giờ (UTC), nhận {type(luc).__name__} {luc!r}")
    ngay = (luc.astimezone(_dt.timezone.utc)
            - _dt.timedelta(hours=moc[0], minutes=moc[1])).date()
    while ngay.weekday() >= 5:          # 5=T7, 6=CN
        ngay -= _dt.timedelta(days=1)
    return ngay


def ngay_can_soat_moi_nhat(bay_gio: _dt.datetime) -> _dt.date:
    """Ngày làm việc mới nhất mà chuông ĐƯỢC PHÉP hỏi vào lúc `bay_gio`.

    Ngày D chỉ bị hỏi khi giờ chuông của D (`GIO_CHUONG_UTC`) đã qua. Trước
    đó phiên D chưa chắc đã mở hay quét xong: cron GitHub trễ tới ~15 giờ
    (chuông 09/12/2026 tạo ra 00:10:59 UTC ngày 10/12 = 07:10 ICT) nên "hôm
    nay theo UTC" có thể là một phiên chưa mở. Cửa sổ vẫn dài `SO_NGAY_SOAT`
    ngày, chỉ lùi một ngày về trước.
    """
    return _ngay_lam_viec_moi_nhat(bay_gio, GIO_CHUONG_UTC)


def ngay_cua_luot(created_at: str) -> str | None:
    """Ngày làm việc mà một lượt quét tạo lúc `created_at` được ghi công.

    Là ngày D mới nhất có `D 08:30 UTC <= created_at` (`GIO_NEN_DONG_UTC`): lượt
    quét chỉ ghi sổ trên nến ĐÃ ĐÓNG nên lượt tạo trước 08:30 UTC của D (kể cả
    sau nửa đêm UTC, kể cả sáng thứ Hai, thứ Bảy, Chủ nhật) chỉ xử lý được nến
    của ngày làm việc trước. `None` nếu chuỗi không đọc được. Chuỗi không có
    múi giờ thì coi là UTC (API GitHub luôn trả `Z`).
    """
    try:
        luc = _dt.datetime.fromisoformat(
            str(created_at).replace("Z", "+00:00"))
    except ValueError:
        return None
    if luc.utcoffset() is None:
        luc = luc.replace(tzinfo=_dt.timezone.utc)
    return _ngay_lam_viec_moi_nhat(luc, GIO_NEN_DONG_UTC).isoformat()


def dem_luot_thanh_cong(runs: list[dict]) -> dict[str, int]:
    """Đếm lượt chạy THÀNH CÔNG theo NGÀY LÀM VIỆC mà nó quét được (`ngay_cua_luot`).

    Trước 19/12/2026 đếm theo ngày UTC lúc lượt được TẠO, với lý do "trễ nhất
    10,2 giờ (đo 05/11/2026) nên vẫn rơi trong cùng ngày UTC". Đo lại
    `gh run list --workflow quet-so-lenh.yml --limit 100` (27/10–18/12/2026):
    11/71 lượt `schedule` thành công được tạo lúc 00:00–07:59 UTC, tức cron của
    ngày trước trễ qua nửa đêm (lượt 10/12 00:49 UTC là nhịp của 09/12). Đếm
    theo ngày UTC tặng lượt ấy cho ngày chưa mở, và nếu rơi vào thứ Bảy thì
    thứ Sáu hiện ra TRỐNG. Chỉ đổi NGÀY ghi công; thế nào là một lượt quét
    thành công (`conclusion == "success"`) không đổi.
    Gác: tests/test_chuong_bao_quet_nua_dem.py.
    """
    theo_ngay: dict[str, int] = {}
    for r in runs:
        if r.get("conclusion") != "success":
            continue
        ngay = ngay_cua_luot(r.get("created_at", ""))
        if ngay is None:
            continue
        theo_ngay[ngay] = theo_ngay.get(ngay, 0) + 1
    return theo_ngay


def kiem_tra(runs: list[dict], bay_gio: _dt.datetime,
             so_ngay: int = SO_NGAY_SOAT,
             tu_ngay: str = NGAY_BAT_DAU) -> dict:
    """Ngày làm việc nào trong khoảng soát không có lượt quét thành công.

    `bay_gio`: datetime CÓ múi giờ; đồng hồ chỉ được đọc ở `main`.
    Trả về {"ngay_trong": [...], "chi_tiet": {ngày: số lượt},
    "den_ngay": ngày mới nhất được hỏi}. `ngay_trong` rỗng nghĩa là mọi ngày
    đều được quét.
    """
    den_ngay = ngay_can_soat_moi_nhat(bay_gio)
    can_soat = cac_ngay_lam_viec(den_ngay, so_ngay, tu_ngay)
    dem = dem_luot_thanh_cong(runs)
    chi_tiet = {ngay: dem.get(ngay, 0) for ngay in can_soat}
    return {
        "ngay_trong": [ngay for ngay, n in chi_tiet.items() if n == 0],
        "chi_tiet": chi_tiet,
        "den_ngay": den_ngay.isoformat(),
    }


# ─────────────────────────────────────────────────────────────────────
# Phần có mạng
# ─────────────────────────────────────────────────────────────────────

def _tai_cac_luot(repo: str, token: str | None,
                  workflow: str = TEN_WORKFLOW_QUET) -> list[dict]:
    url = (f"https://api.github.com/repos/{repo}/actions/workflows/"
           f"{workflow}/runs?per_page=100")
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "vibe-chuong-bao",
    })
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as f:
        return json.loads(f.read().decode("utf-8")).get("workflow_runs", [])


def _ep_stdout_utf8() -> None:
    """Console Windows mặc định cp1258, in tiếng Việt là nổ UnicodeEncodeError.

    Nổ ở đây biến thành BÁO ĐỘNG GIẢ: tiến trình chết với mã thoát 1 vì
    lý do chẳng liên quan gì tới việc có quét hay không. Chuông kêu oan
    vài lần là người ta thôi nghe.
    """
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass


def main() -> int:
    _ep_stdout_utf8()
    repo = os.environ.get("GITHUB_REPOSITORY", "Siner0808/vibe-stock-analysis")
    token = os.environ.get("GITHUB_TOKEN")

    try:
        runs = _tai_cac_luot(repo, token)
    except (urllib.error.URLError, OSError, ValueError) as e:
        # Không đọc được danh sách lượt chạy thì KHÔNG kết luận là "không
        # có lượt nào" — đó là suy diễn từ sự thiếu thông tin, và nó sẽ
        # đẻ ra báo động giả. Nói rõ là chưa kiểm được.
        print(f"::error::Không đọc được danh sách lượt chạy: "
              f"{type(e).__name__}: {e}")
        return 1

    # Đồng hồ chỉ được đọc Ở ĐÂY (gác AST: tests/test_chuong_bao_quet_nua_dem.py).
    bay_gio = _dt.datetime.now(_dt.timezone.utc)
    kq = kiem_tra(runs, bay_gio)

    print(f"Bây giờ {bay_gio:%Y-%m-%d %H:%M} UTC; ngày mới nhất được hỏi: "
          f"{kq['den_ngay']} (chỉ hỏi ngày đã qua giờ chuông "
          f"{GIO_CHUONG_UTC[0]:02d}:{GIO_CHUONG_UTC[1]:02d} UTC).")
    print(f"Soát {len(kq['chi_tiet'])} ngày làm việc gần nhất:")
    for ngay, n in sorted(kq["chi_tiet"].items()):
        print(f"  {ngay}  {n} lượt quét thành công"
              f"{'   <-- TRỐNG' if n == 0 else ''}")

    if kq["ngay_trong"]:
        print(f"::error::Không có lượt quét nào thành công trong ngày "
              f"{', '.join(kq['ngay_trong'])}. Sổ lệnh có thể chưa được "
              f"cập nhật cho (các) phiên đó — kiểm tab Actions và chạy tay "
              f"workflow 'Quét sổ lệnh' nếu cần.")
        return 1

    print("Mọi ngày trong khoảng soát đều có lượt quét thành công.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
