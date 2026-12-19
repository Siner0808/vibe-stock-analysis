"""Gác cho `lich_giao_dich.py` — lịch phiên công bố trước.

Module này tồn tại để trả lời MỘT câu mà mọi dụng cụ cũ không trả lời
được: nguồn dữ liệu đứng, hay thị trường nghỉ? Nên bộ gác ở đây phải canh
đúng hai thứ, và thứ hai quan trọng hơn thứ nhất:

1. bảng lịch KHỚP dữ liệu thật (nếu không thì mọi phán quyết đều sai);
2. khi bảng KHÔNG phát biểu được thì module nói "chưa biết", chứ không nói
   "ổn". Một cái chuông hết hạn mà báo ổn sẽ biến việc quên cập nhật lịch
   thành nhiều tháng im lặng — đúng kiểu hỏng mà module này sinh ra để
   chấm dứt.
"""
import ast
import datetime as dt
from pathlib import Path

import pytest

import lich_giao_dich as lg

GOC = Path(__file__).resolve().parents[1]

#: Ngày LÀM VIỆC đầu tiên NẰM NGOÀI bảng, DẪN RA từ `PHU_TOI` (không gõ ngày):
#: khi Sở công bố lịch năm sau và `PHU_TOI` dời, ca "ngoài bảng" tự dời theo
#: mà vẫn phải chứng minh CHƯA BIẾT ≠ OK (BƯỚC 327; trước đó gõ 2027-01-04).
def _ngay_lam_viec_sau_bang() -> str:
    n = dt.date.fromisoformat(lg.PHU_TOI) + dt.timedelta(days=1)
    while n.weekday() >= 5:
        n += dt.timedelta(days=1)
    return n.isoformat()


SAU_BANG = _ngay_lam_viec_sau_bang()


# ── 1. Bảng phải khớp phép đo, không phải khớp bài báo ────────────────

def test_bang_tai_lap_dung_162_phien_da_do():
    """Số phiên bảng dự kiến phải bằng số phiên ĐO ĐƯỢC trên chuỗi thật.

    Đo 02/09/2026 bằng `fetch_one("VNINDEX", "2026-01-01", "2026-09-02")`:
    162 phiên, từ 2026-01-05 tới 2026-08-28, lệch 0 ở CẢ HAI chiều.

    Con số 162 ghim ở đây vì bản chép từ bài báo lần đầu SAI — nó ghi
    02/01/2026 có phiên, cho ra 163. Không có phép đối chiếu này thì bảng
    sai vẫn trông hợp lý hoàn toàn, và cái chuông dựng trên nó sẽ kêu oan
    đúng một ngày mỗi năm.

    ĐẾM TỪ ĐẦU PHẠM VI, KHÔNG TỪ PHIÊN ĐẦU TIÊN. Bản đầu của test này đếm
    `cac_phien("2026-01-04", ...)`; quy ước nửa mở làm cửa sổ bắt đầu ở
    05/01, tức NẰM SAU cả 01/01 lẫn 02/01. Đột biến bỏ 02/01 khỏi bảng —
    tái tạo đúng lỗi đã mắc thật — vẫn cho 162 và test vẫn xanh. Một gác
    ghim đúng con số mà không phủ đúng chỗ dễ sai nhất thì không gác gì cả.
    """
    n = dt.date.fromisoformat(lg.PHU_TU)
    het = dt.date(2026, 8, 28)
    dem = 0
    while n <= het:
        dem += 1 if lg.co_phien(n.isoformat()) else 0
        n += dt.timedelta(days=1)
    assert dem == 162, f"bảng dự kiến {dem} phiên, đo được 162"


def test_phien_dau_tien_cua_nam_la_05_01_khong_phai_02_01():
    """Ghim riêng hai ngày mà cửa sổ đếm ở trên không thể phủ.

    Sở nghỉ cả 01/01 (thứ Năm) và 02/01 (thứ Sáu, hoán đổi sang thứ Bảy
    10/01), giao dịch lại 05/01. Chuỗi VN-INDEX thật bắt đầu đúng ở đó.
    """
    assert lg.co_phien("2026-01-01") is False
    assert lg.co_phien("2026-01-02") is False
    assert lg.co_phien("2026-01-05") is True
    dau = [d for d in lg.cac_phien("2026-01-01", "2026-01-31")][0]
    assert dau == "2026-01-05", dau


def test_moi_ngay_nghi_deu_la_ngay_TRONG_TUAN():
    """Thứ Bảy/Chủ nhật trong `NGAY_NGHI` là dòng thừa đội lốt luật.

    Cuối tuần đã bị `co_phien` loại trước đó. Thêm 22/08 (ngày làm bù, thứ
    Bảy) vào bảng không đổi hành vi nào cả, nhưng người đọc sau sẽ tưởng
    danh sách này là "mọi ngày không giao dịch" và đi tìm những thứ Bảy
    còn thiếu.
    """
    xau = [d for d in lg.NGAY_NGHI
           if dt.date.fromisoformat(d).weekday() >= 5]
    assert not xau, f"ngày cuối tuần nằm trong NGAY_NGHI: {sorted(xau)}"


def test_moi_ngay_nghi_nam_trong_pham_vi_khai_bao():
    ngoai = [d for d in lg.NGAY_NGHI if not (lg.PHU_TU <= d <= lg.PHU_TOI)]
    assert not ngoai, f"ngày nghỉ ngoài [{lg.PHU_TU}; {lg.PHU_TOI}]: {ngoai}"


# ── 2. Ngoài phạm vi phải là "chưa biết", KHÔNG phải "ổn" ─────────────

def _cong(ngay: str, so_ngay: int) -> str:
    return (dt.date.fromisoformat(ngay) + dt.timedelta(days=so_ngay)).isoformat()


@pytest.mark.parametrize("ngay", ["2025-12-31", SAU_BANG, "2030-06-11"])
def test_co_phien_tra_None_ngoai_pham_vi(ngay):
    """Không đoán, kể cả khi đoán rất dễ.

    `SAU_BANG` là ngày làm việc đầu tiên sau `PHU_TOI` (hôm nay 2028-01-03,
    thứ Hai), gần chắc có phiên. Trả True cho nó là biến bảng công bố thành
    phỏng đoán — và thứ phỏng đoán bỏ sót đúng là ngày nghỉ lễ, tức đúng thứ
    bảng sinh ra để biết.
    """
    assert lg.co_phien(ngay) is None


def test_SAU_BANG_nam_ngay_sau_PHU_TOI_va_la_ngay_trong_tuan():
    """Chính cái mốc "ngoài bảng" cũng phải bị gác: nếu nó lọt vào trong bảng
    thì mọi ca CHƯA BIẾT ở dưới chạy trên ngày bảng đã biết và xanh giả."""
    assert SAU_BANG > lg.PHU_TOI and not lg.trong_pham_vi(SAU_BANG)
    assert dt.date.fromisoformat(SAU_BANG).weekday() < 5


def test_chan_doan_HET_HAN_bao_chua_biet_chu_khong_bao_on():
    tt, td = lg.chan_doan(SAU_BANG, _cong(SAU_BANG, 9))
    assert tt == lg.CHUA_BIET, tt
    assert tt != lg.OK
    assert "CHƯA BIẾT" in td


def test_chan_doan_moc_ngoai_pham_vi_du_nen_trong_pham_vi():
    """Một vế ngoài phạm vi là đủ để không kết luận được."""
    tt, _ = lg.chan_doan(_cong(lg.PHU_TOI, -1), _cong(SAU_BANG, 2))
    assert tt == lg.CHUA_BIET
    tt, _ = lg.chan_doan(lg.PHU_TOI, SAU_BANG)         # nến trong bảng, mốc ngoài
    assert tt == lg.CHUA_BIET


# ── 3. Đúng tình huống THẬT ngày 02/09/2026 ───────────────────────────

def test_ky_nghi_quoc_khanh_KHONG_bi_bao_la_nguon_dung():
    """Ca đã sinh ra module này. Nến 28/08, hôm nay 02/09 — trễ 3 NGÀY
    LÀM VIỆC nhưng 0 PHIÊN, vì 31/08–02/09 đều nghỉ Quốc khánh.

    Đây là phép thử phân biệt: bộ đếm ngày làm việc cũ báo 3, lịch công bố
    báo 0. Nếu test này đỏ thì cái chuông sẽ kêu suốt mọi kỳ nghỉ lễ, và
    một cái chuông kêu oan mỗi kỳ nghỉ sẽ bị tắt trước khi nó kịp bắt một
    lần hỏng thật.
    """
    tt, td = lg.chan_doan("2026-08-28", "2026-09-02")
    assert tt == lg.OK, td
    assert lg.so_phien_giua("2026-08-28", "2026-09-02") == 0


def test_phien_dau_tien_mo_lai_sau_le_chi_tre_1_phien():
    """Sáng 03/09, trước khi nến hôm đó về: trễ đúng 1 phiên, không phải 4."""
    assert lg.so_phien_giua("2026-08-28", "2026-09-03") == 1
    assert lg.chan_doan("2026-08-28", "2026-09-03")[0] == lg.OK


def test_tet_nguyen_dan_chin_ngay_cung_khong_bao_dong():
    tt, _ = lg.chan_doan("2026-02-13", "2026-02-22")
    assert tt == lg.OK


# ── 4. Nguồn đứng THẬT thì phải kêu ───────────────────────────────────

def test_nguon_dung_giua_mua_thi_KEU():
    """Tháng Sáu, không lễ lạt gì: nến đứng ở 01/06 mà đã tới 05/06."""
    tt, td = lg.chan_doan("2026-06-01", "2026-06-05")
    assert tt == lg.NGUON_DUNG, td
    assert "2026-06-02" in td and "2026-06-04" in td


def test_nguong_dung_o_bien_1_va_2_phien():
    """1 phiên là bình thường (nến hôm nay chưa đóng); 2 phiên là thiếu."""
    assert lg.so_phien_giua("2026-06-01", "2026-06-02") == 1
    assert lg.chan_doan("2026-06-01", "2026-06-02")[0] == lg.OK
    assert lg.so_phien_giua("2026-06-01", "2026-06-03") == 2
    assert lg.chan_doan("2026-06-01", "2026-06-03")[0] == lg.NGUON_DUNG


def test_cuoi_tuan_khong_lam_chuong_keu():
    """Nến thứ Sáu, hôm nay Chủ nhật — 0 phiên trôi qua."""
    assert lg.so_phien_giua("2026-06-05", "2026-06-07") == 0
    assert lg.chan_doan("2026-06-05", "2026-06-07")[0] == lg.OK


# ── 5. Chiều ngược: dữ liệu canh BẢNG ─────────────────────────────────

def test_co_nen_vao_ngay_bang_goi_la_NGHI_thi_bao_BANG_SAI():
    """Nếu Sở mở cửa mà bảng nói nghỉ, lỗi nằm ở bảng.

    Không được lặng lẽ đi tiếp: mọi phán quyết khác của module dựa trên
    bảng, nên bảng sai thì chúng vô giá trị. Đây là lý do `BANG_SAI` là
    một trạng thái riêng chứ không phải một dòng cảnh báo.
    """
    tt, td = lg.chan_doan("2026-09-01", "2026-09-03")
    assert tt == lg.BANG_SAI, tt
    assert "Bảng" in td or "bảng" in td


def test_PHIEN_CUOI_TUAN_lat_duoc_quy_tac_cuoi_tuan(monkeypatch):
    """Ngoại lệ ngược có đường khai, và đường đó THẬT SỰ chạy."""
    assert lg.co_phien("2026-06-06") is False          # thứ Bảy
    monkeypatch.setattr(lg, "PHIEN_CUOI_TUAN", frozenset({"2026-06-06"}))
    assert lg.co_phien("2026-06-06") is True


# ── 6. Gác HÌNH DẠNG, không gác giá trị ───────────────────────────────

def test_chan_doan_SO_SANH_voi_hang_so_nguong():
    """`TRE_BAO_DONG_PHIEN` phải được so trong thân `chan_doan`.

    Kiểm bằng AST chứ không bằng giá trị: một đột biến thay hằng số bằng
    số 2 gõ thẳng cho ra ĐÚNG mọi kết quả hôm nay, và chỉ sai vào ngày ai
    đó chỉnh ngưỡng rồi tưởng mình đã chỉnh. Bài học ba lần mắc ngày
    31/08/2026 — xem CLAUDE.md, mục "Test KIỂM LẠI CHÍNH NÓ".
    """
    cay = ast.parse((GOC / "lich_giao_dich.py").read_text(encoding="utf-8"))
    ham = [n for n in ast.walk(cay)
           if isinstance(n, ast.FunctionDef) and n.name == "chan_doan"]
    assert len(ham) == 1
    ten = {n.id for n in ast.walk(ham[0]) if isinstance(n, ast.Name)}
    assert "TRE_BAO_DONG_PHIEN" in ten, (
        "chan_doan không đọc TRE_BAO_DONG_PHIEN — ngưỡng đã bị gõ thẳng")
    ss = [n for n in ast.walk(ham[0]) if isinstance(n, ast.Compare)]
    assert any(
        isinstance(n.left, ast.Name) and n.left.id == "tre"
        and any(isinstance(c, ast.Name) and c.id == "TRE_BAO_DONG_PHIEN"
                for c in n.comparators)
        for n in ss), "không thấy phép so `tre` với TRE_BAO_DONG_PHIEN"


def test_chan_doan_KHONG_bao_gio_tra_OK_khi_ngoai_pham_vi():
    """Bất biến diễn đạt trực tiếp, quét cả năm SAU `PHU_TOI` (hôm nay 2028).

    Kiểm bằng cách CHẠY hàm trên nhiều mốc chứ không đọc mã: nhánh
    `CHUA_BIET` có thể bị dời xuống dưới phép so ngưỡng và vẫn còn nguyên
    trong file.
    """
    n = dt.date.fromisoformat(lg.PHU_TOI) + dt.timedelta(days=1)
    het = dt.date(n.year + 1, 1, 1)
    dem = 0
    while n < het:
        tt, _ = lg.chan_doan(n.isoformat(), (n + dt.timedelta(days=9)).isoformat())
        assert tt == lg.CHUA_BIET, f"{n} cho {tt}"
        dem += 1
        n += dt.timedelta(days=17)
    assert dem >= 20, f"chỉ quét {dem} mốc — vòng lặp bị rỗng?"


# ── 7. Quy ước nửa mở phải KHỚP market_filter ─────────────────────────

def test_quy_uoc_nua_mo_khop_market_filter():
    """`(sau, toi]` — lệch quy ước với `_tre_phien` là lệch đúng một phiên.

    Hai module đếm cùng một đại lượng ở hai chỗ khác nhau; nếu một bên
    tính cả ngày đầu còn bên kia không, mọi ngưỡng hiệu chuẩn trên bên này
    sẽ lệch một đơn vị khi đọc bằng bên kia.
    """
    import market_filter as mf
    lich = lg.cac_phien("2026-05-31", "2026-06-30")
    assert lg.so_phien_giua("2026-06-01", "2026-06-05") == \
        mf._tre_phien("2026-06-01", "2026-06-05", lich=lich)
    assert lg.so_phien_giua("2026-08-28", "2026-09-02") == \
        mf._tre_phien("2026-08-28", "2026-09-02",
                      lich=lg.cac_phien("2026-08-01", "2026-09-30"))


# ── 8. Chuông đọc lịch: tools/chuong_nguon_dung.py ────────────────────

def _nap_chuong():
    import importlib.util as ilu
    spec = ilu.spec_from_file_location(
        "chuong_nguon_dung_ban_sao", GOC / "tools" / "chuong_nguon_dung.py")
    mod = ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_chuong_KEU_khi_lich_HET_HAN():
    """Lịch hết hạn phải làm đỏ, không được coi là yên.

    Đây là chỗ dễ sai nhất của mọi cái chuông đọc bảng: bảng hết hạn thì
    `chan_doan` trả `CHUA_BIET`, và cách xử lý "tự nhiên" là chỉ kêu khi
    thấy `NGUON_DUNG`. Làm thế thì ngày lịch 2026 hết hiệu lực, chuông sẽ
    im lặng suốt cả năm 2027 trong khi trông vẫn xanh mỗi ngày.
    """
    ch = _nap_chuong()
    assert ch.ma_thoat(lg.CHUA_BIET) == 1
    assert lg.CHUA_BIET in ch.TRANG_THAI_KEU


def test_chuong_phan_loai_DU_moi_trang_thai():
    """Thêm một trạng thái mới mà quên xếp loại thì test đỏ.

    Sổ đăng ký, cùng kiểu với `tests/test_hang_rao_quy_trinh.py`: mọi hằng
    số trạng thái trong `lich_giao_dich` phải hoặc nằm trong danh sách kêu,
    hoặc là `OK`. Không có ô thứ ba để một trạng thái mới rơi vào im lặng.
    """
    ch = _nap_chuong()
    moi = {v for k, v in vars(lg).items()
           if k.isupper() and isinstance(v, str) and v == k}
    assert moi == {lg.OK, lg.NGUON_DUNG, lg.BANG_SAI, lg.CHUA_BIET}, moi
    chua_xep = moi - set(ch.TRANG_THAI_KEU) - {lg.OK}
    assert not chua_xep, f"trạng thái chưa xếp loại: {chua_xep}"
    assert ch.ma_thoat(lg.OK) == 0
    for t in (lg.NGUON_DUNG, lg.BANG_SAI, lg.CHUA_BIET):
        assert ch.ma_thoat(t) == 1, t


def test_chuong_keo_tu_MANG_chu_khong_doc_CACHE():
    """`fetch_one`, KHÔNG `get_vni_df` — và kiểm bằng AST.

    `get_vni_df()` ưu tiên cache trên đĩa. Với backtest đó là đúng (phải
    tất định), nhưng ở đây cache CHÍNH LÀ thứ có thể đang che mất việc
    nguồn đã chết: đo 02/09/2026, cache ở máy dừng ở 20/08 trong khi mạng
    có tới 28/08. Một cái chuông đọc bản sao thì nó canh bản sao.

    Đọc cây cú pháp chứ không `in`: tên `get_vni_df` có mặt trong khối chú
    thích của chính file đó, nên phép kiểm văn bản sẽ nói ngược.
    """
    ch = _nap_chuong()
    cay = ast.parse((GOC / "tools" / "chuong_nguon_dung.py")
                    .read_text(encoding="utf-8"))
    goi = {n.func.attr for n in ast.walk(cay)
           if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert "fetch_one" in goi, "chuông không gọi fetch_one"
    assert "get_vni_df" not in goi, (
        "chuông đang đọc cache qua get_vni_df — nó sẽ canh bản sao")
    assert hasattr(ch, "nen_moi_nhat_tu_mang")


# ── 9. 24/11/2026 — Ngày Văn hóa Việt Nam (BƯỚC 298, lỗi 207) ─────────
#
# Bảng dừng ở 02/09/2026 và được kiểm bằng nến chỉ tới 28/08. Ngày 24/11
# HOSE (thông báo 11/11) và HNX (10/11) nghỉ giao dịch vì Nghị quyết
# 28/2026/QH16 lập "Ngày Văn hóa Việt Nam"; bảng không biết, và chuông
# `chuong-nguon-dung` kêu oan lúc 03:38 ICT 25/11 ("nến mới nhất 2026-11-23,
# 2 phiên kể từ đó"). Test dưới đây ghim PHÉP ĐO, không ghim bài báo.

#: Các phiên VN-INDEX CÓ nến thật sau lần kiểm cũ (28/08): 58 phiên, từ
#: 03/09 tới 23/11/2026. Đo 25/11/2026 bằng
#:   nguon_gia_cong_khai.lay_ohlcv("VNINDEX", "2026-08-24", "2026-11-25").df["time"]
#: (VNDirect; nến cuối là 23/11, KHÔNG có nến 24/11 — cổ phiếu FPT và SSI,
#: nguồn Entrade, cũng không có). Ngày nghỉ Quốc khánh 31/08–02/09 nằm
#: trong cửa sổ đối chiếu nên không có nến là điều bảng phải khớp.
_PHIEN_THAT_SAU_28_08 = {
    "2026-09": "03 04 07 08 09 10 11 14 15 16 17 18 21 22 23 24 25 28 29 30",
    "2026-10": "01 02 05 06 07 08 09 12 13 14 15 16 19 20 21 22 23 26 27 28 29 30",
    "2026-11": "02 03 04 05 06 09 10 11 12 13 16 17 18 19 20 23",
}
_PHIEN_THAT = sorted(f"{thang}-{ngay}" for thang, ds in
                     _PHIEN_THAT_SAU_28_08.items() for ngay in ds.split())


def _bang_du_kien(tu: str, den: str) -> list[str]:
    """Mọi ngày `co_phien` trong [tu, den], cả hai đầu — đếm TỪNG NGÀY,
    không qua `cac_phien` (nửa mở) để không lặp lại lỗi cửa sổ ở mục 1."""
    n, het, ra = dt.date.fromisoformat(tu), dt.date.fromisoformat(den), []
    while n <= het:
        if lg.co_phien(n.isoformat()):
            ra.append(n.isoformat())
        n += dt.timedelta(days=1)
    return ra


def test_24_11_la_ngay_nghi_Ngay_Van_hoa_Viet_Nam():
    assert "2026-11-24" in lg.NGAY_NGHI
    assert dt.date(2026, 11, 24).weekday() == 1      # thứ Ba, ngày trong tuần
    assert lg.co_phien("2026-11-24") is False
    assert lg.co_phien("2026-11-23") is True
    assert lg.co_phien("2026-11-25") is True


def test_ca_that_nen_23_11_hom_nay_25_11_la_OK_khong_phai_NGUON_DUNG():
    """Đúng đầu vào của lượt chuông 45482977642 (24/11 20:38 UTC): nến cuối
    23/11, hôm nay 25/11. Bảng cũ đếm 2 phiên (24/11, 25/11) và kêu; thật ra
    chỉ có MỘT phiên (25/11, chưa đóng) vì 24/11 nghỉ."""
    tt, td = lg.chan_doan("2026-11-23", "2026-11-25")
    assert tt == lg.OK, td
    assert lg.so_phien_giua("2026-11-23", "2026-11-25") == 1
    assert lg.cac_phien("2026-11-23", "2026-11-25") == ["2026-11-25"]


def test_nen_23_11_toi_26_11_van_keu_khi_that_su_thieu():
    """Chiều ngược: sửa bảng không được làm chuông mù. Tới 26/11 mà vẫn
    chưa có nến 25/11 thì đã đủ 2 phiên (25/11, 26/11) — kêu thật."""
    tt, td = lg.chan_doan("2026-11-23", "2026-11-26")
    assert tt == lg.NGUON_DUNG, td


def test_bang_khop_cac_phien_VN_INDEX_that_sau_28_08_CA_HAI_CHIEU():
    """Bảng phải khớp nến thật từ 29/08 tới 24/11/2026 (bao cả Quốc khánh
    và 24/11), ở hai chiều: (1) bảng nói CÓ phiên mà không có nến; (2) có
    nến mà bảng nói NGHỈ. Bảng cũ (không có 24/11) rơi ở chiều (1) đúng 1
    ngày: 2026-11-24."""
    assert len(_PHIEN_THAT) == 58, len(_PHIEN_THAT)
    assert _PHIEN_THAT[0] == "2026-09-03" and _PHIEN_THAT[-1] == "2026-11-23"
    bang = _bang_du_kien("2026-08-29", "2026-11-24")
    thua = sorted(set(bang) - set(_PHIEN_THAT))
    thieu = sorted(set(_PHIEN_THAT) - set(bang))
    assert not thua, f"bảng nói CÓ phiên mà không có nến: {thua}"
    assert not thieu, f"có nến mà bảng nói NGHỈ: {thieu}"
    assert len(bang) == 58


def test_ghim_nen_that_khong_chua_ngay_nghi_da_biet_va_cuoi_tuan():
    """Danh sách ghim tự nó phải sạch: không cuối tuần, không ngày bảng
    gọi là nghỉ từ trước (Quốc khánh), không 24/11."""
    for d in _PHIEN_THAT:
        assert dt.date.fromisoformat(d).weekday() < 5, d
    assert not set(_PHIEN_THAT) & {"2026-08-31", "2026-09-01", "2026-09-02",
                                   "2026-11-24"}


def test_loi_nhan_NGUON_DUNG_noi_ro_do_la_BANG_LICH_va_goi_ten_cach_giai_thich_khac():
    """Câu cũ *"Thị trường KHÔNG nghỉ những ngày này."* khẳng định như sự thật
    điều bảng KHÔNG THỂ biết (Sở nghỉ thêm sau khi bảng được viết, như
    24/11/2026). Câu mới phải: (a) nói kết luận đến từ BẢNG trong repo;
    (b) gọi tên cách giải thích thứ hai để người đọc kiểm; (c) không còn
    khẳng định cụt."""
    tt, td = lg.chan_doan("2026-06-01", "2026-06-05")
    assert tt == lg.NGUON_DUNG
    assert "Thị trường KHÔNG nghỉ những ngày này" not in td
    assert "bảng lịch trong repo" in td and "`lich_giao_dich.NGAY_NGHI`" in td
    assert "Sở thêm ngày nghỉ sau khi bảng được viết" in td
    assert "thông báo nghỉ giao dịch" in td
    # nội dung cũ vẫn còn: ngày nến, số phiên, danh sách phiên, mốc
    assert "2026-06-01" in td and "2026-06-02" in td and "2026-06-04" in td
    assert "4 phiên" in td


def test_chuong_van_thoat_1_khi_NGUON_DUNG_va_giu_ba_trang_thai_keu():
    """Đổi chữ không được đổi mã thoát hay tập trạng thái (BƯỚC 298)."""
    ch = _nap_chuong()
    assert ch.ma_thoat(lg.NGUON_DUNG) == 1
    assert ch.TRANG_THAI_KEU == (lg.NGUON_DUNG, lg.BANG_SAI, lg.CHUA_BIET)


# ── 10. Năm 2027 — lịch CÔNG BỐ của HOSE (BƯỚC 327) ────────────────────
#
# Chưa có phiên 2027 nào, nên KHÔNG có nến để đối chiếu như mục 1 và 9. Thứ
# duy nhất bảng có thể bị so là CHÍNH VĂN BẢN THÔNG BÁO. Các dòng dưới chép
# từ thông báo; test so bảng với chúng ở hai chiều (thiếu một ngày · thừa một
# ngày · lệch một ngày · sai năm đều đỏ), và so từng "thứ" ghi kèm với lịch
# dương để một lỗi gõ năm không lọt qua cả hai bên.

#: Nguồn: HOSE, đăng 11/12/2026 16:39:48, "Thông báo về việc công bố lịch nghỉ
#: giao dịch trong năm 2027"; tệp đính kèm `20261211 - HOSE - Thong bao thi
#: truong ve lich nghi giao dich nam 2027.pdf`. Trang chỉ mở được trong trình
#: duyệt thật; người điều phối đọc 19/12/2026. HNX và VSDC: CHƯA đọc thông báo gốc.
_THONG_BAO_HOSE_2027 = {
    "url": "https://www.hsx.vn/vi/lich-giao-dich",
    "dang": "2026-12-11 16:39:48",
    "doc_ngay": "2026-12-19",
}
#: (dịp, ngày, thứ trong tuần theo lịch: 0 = thứ Hai). Tết Âm lịch: "05 ngày".
_DONG_THONG_BAO_2027 = (
    ("Tết Dương lịch", "2027-01-01", 4),
    ("Tết Âm lịch", "2027-02-04", 3),
    ("Tết Âm lịch", "2027-02-05", 4),
    ("Tết Âm lịch", "2027-02-08", 0),
    ("Tết Âm lịch", "2027-02-09", 1),
    ("Tết Âm lịch", "2027-02-10", 2),
    ("Giỗ Tổ Hùng Vương", "2027-04-16", 4),
    ("Chiến thắng 30/4", "2027-04-30", 4),
    ("Quốc tế Lao động (nghỉ bù)", "2027-05-03", 0),
    ("Ngày Tổ quốc tri ân, Thương binh liệt sĩ", "2027-07-27", 1),
    ("Quốc khánh", "2027-09-02", 3),
    ("Quốc khánh", "2027-09-03", 4),
    ("Ngày Văn hóa Việt Nam", "2027-11-24", 2),
)
_NGAY_2027_THEO_THONG_BAO = {d for _, d, _ in _DONG_THONG_BAO_2027}


def _nghi_2027_trong_bang() -> set[str]:
    return {d for d in lg.NGAY_NGHI if d.startswith("2027-")}


def _phien_giua_hai_dau(tu: str, den: str) -> list[str]:
    n, het, ra = dt.date.fromisoformat(tu), dt.date.fromisoformat(den), []
    while n <= het:
        if lg.co_phien(n.isoformat()):
            ra.append(n.isoformat())
        n += dt.timedelta(days=1)
    return ra


def test_thong_bao_2027_tu_nhat_quan_13_ngay_dung_thu_va_toan_ngay_trong_tuan():
    """Dữ liệu chép từ thông báo phải tự đứng được: 13 ngày không trùng, "thứ"
    ghi kèm khớp lịch dương (bắt lỗi gõ năm trong CHÍNH dữ liệu này), Tết Âm
    lịch đúng 5 ngày, không thứ Bảy/CN."""
    assert len(_DONG_THONG_BAO_2027) == 13 == len(_NGAY_2027_THEO_THONG_BAO)
    for dip, d, thu in _DONG_THONG_BAO_2027:
        assert dt.date.fromisoformat(d).weekday() == thu, (dip, d)
        assert thu < 5, f"{dip} {d} rơi vào cuối tuần"
    tet = [d for dip, d, _ in _DONG_THONG_BAO_2027 if dip == "Tết Âm lịch"]
    assert len(tet) == 5 and tet[0] == "2027-02-04" and tet[-1] == "2027-02-10"
    assert _THONG_BAO_HOSE_2027["url"].startswith("https://www.hsx.vn/")


def test_bang_2027_KHOP_thong_bao_HOSE_CA_HAI_CHIEU():
    """Bảng 2027 == đúng 13 ngày của thông báo. Thiếu một ngày (bảng nói CÓ
    phiên khi Sở nghỉ), thừa một ngày, lệch một ngày, hay một ngày sai năm đều
    làm hai tập này khác nhau."""
    trong_bang = _nghi_2027_trong_bang()
    assert trong_bang == _NGAY_2027_THEO_THONG_BAO, (
        f"thiếu so với thông báo: {sorted(_NGAY_2027_THEO_THONG_BAO - trong_bang)}; "
        f"thừa so với thông báo: {sorted(trong_bang - _NGAY_2027_THEO_THONG_BAO)}")
    sai_nam = [d for d in lg.NGAY_NGHI if d[:4] not in ("2026", "2027")]
    assert not sai_nam, f"ngày nghỉ ngoài hai năm bảng phủ: {sai_nam}"


def test_bang_phu_toi_het_2027_va_khong_tren_hon():
    """`PHU_TOI` lùi về 2026 thì mọi ngày 2027 thành "ngoài bảng" và chuông lại
    báo CHƯA BIẾT từ 01/01/2027; nới quá 2027 thì bảng khẳng định thứ Sở chưa
    công bố. Cả hai chiều đều đỏ."""
    assert lg.PHU_TOI == "2027-12-31", lg.PHU_TOI
    assert lg.co_phien("2027-12-31") is True            # thứ Sáu, biên cuối, có phiên
    assert lg.co_phien("2028-01-03") is None            # ngày làm việc đầu sau biên


def test_so_phien_2027_bang_261_ngay_trong_tuan_tru_13_ngay_nghi():
    """Đếm ĐỘC LẬP với `NGAY_NGHI`: 2027 có 365 ngày khởi đầu thứ Sáu = 261 ngày
    trong tuần; trừ 13 ngày thông báo = 248 phiên. Gõ một ngày nghỉ thành ngày
    cuối tuần (nghỉ vô tác dụng) hay thành ngày đã nghỉ (trùng) đều làm số này lệch."""
    trong_tuan = sum(1 for k in range(365)
                     if (dt.date(2027, 1, 1) + dt.timedelta(days=k)).weekday() < 5)
    assert trong_tuan == 261
    phien = _phien_giua_hai_dau("2027-01-01", "2027-12-31")
    assert len(phien) == 261 - 13 == 248, len(phien)


def test_cac_ky_nghi_2027_chan_doan_dung_khong_bao_dong_oan():
    """Cùng loại ca với Quốc khánh 2026: nến trước kỳ nghỉ, "hôm nay" ngay sau."""
    # Tết Âm lịch 04–10/02 + cuối tuần: nến 03/02, hôm nay 11/02 → 1 phiên
    assert lg.so_phien_giua("2027-02-03", "2027-02-11") == 1
    assert lg.chan_doan("2027-02-03", "2027-02-11")[0] == lg.OK
    # Quốc khánh 02–03/09 (thứ Năm, thứ Sáu) + cuối tuần: nến 01/09, hôm nay 06/09
    assert lg.so_phien_giua("2027-09-01", "2027-09-06") == 1
    assert lg.chan_doan("2027-09-01", "2027-09-06")[0] == lg.OK
    # 30/04 (thứ Sáu) và 03/05 (thứ Hai nghỉ bù): nến 29/04, hôm nay 04/05 → 1 phiên
    assert lg.so_phien_giua("2027-04-29", "2027-05-04") == 1
    # Ngày Văn hóa 24/11 (thứ Tư): nến 23/11, hôm nay 25/11 → 1 phiên
    assert lg.so_phien_giua("2027-11-23", "2027-11-25") == 1
    # Chiều ngược: nguồn đứng thật vẫn kêu, bảng 2027 không làm chuông mù
    assert lg.chan_doan("2027-06-01", "2027-06-03")[0] == lg.NGUON_DUNG


def test_co_nen_vao_ngay_nghi_2027_thi_BANG_SAI():
    tt, _ = lg.chan_doan("2027-02-04", "2027-02-05")
    assert tt == lg.BANG_SAI
