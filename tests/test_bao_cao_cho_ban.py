"""Báo cáo sổ lệnh đếm và liệt kê cả lệnh CHỜ BÁN (`CLOSING`) — BƯỚC 349.

Lệnh `CLOSING` đã có tín hiệu bán nhưng chưa khớp: vốn còn bị giữ, và từ luật T+2 nó có thể nằm ở đó
nhiều phiên. Bản cũ lọc `("OPEN", "PENDING")` ở hai chỗ của `paper_metrics.report()` và một chỗ của
`tools/doc_so_that.py`, nên lệnh ấy biến khỏi số "Đang mở/chờ", khỏi bảng vị thế và khỏi "vị thế chưa đóng".
"""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.insert(0, str(GOC / "tools"))

import doc_so_that as dst          # noqa: E402
import paper_metrics as pm         # noqa: E402
from paper_trading import Trade    # noqa: E402

CHU_THICH = "CLOSING = đã có tín hiệu bán, chờ khớp bán; vốn còn bị giữ"


def _lenh(i, ma, trang_thai):
    khop = trang_thai != "PENDING"
    dong = trang_thai == "CLOSED"
    co_ra = trang_thai in ("CLOSED", "CLOSING")     # CLOSING: `exit_date` là ngày TÍN HIỆU bán
    return Trade(
        id=i, symbol=ma, signal_date="2026-09-03", entry_date="2026-09-04" if khop else None,
        entry_price=10000.0 if khop else None, exit_date="2026-09-10" if co_ra else None,
        exit_price=10500.0 if dong else None, exit_reason="TAKE_PROFIT" if co_ra else None,
        stop_loss=9300.0, take_profit=11000.0, size_pct=10.0, entry_score=64, status=trang_thai,
        created_at=1.0e9 + i * 86400)


def _dong_dem(bao_cao):
    (dong,) = [d for d in bao_cao.splitlines() if "Đang mở/chờ" in d]
    return dong


def _hang_bang(bao_cao):
    """{mã: trạng thái} của bảng vị thế."""
    return {o[0].strip(): o[1].strip() for o in (d.split("|") for d in bao_cao.splitlines())
            if len(o) == 8 and o[0].strip() != "MÃ"}


def test_bao_cao_dem_va_liet_ke_lenh_cho_ban():
    so = [_lenh(1, "AAA", "CLOSED"), _lenh(2, "BBB", "OPEN"), _lenh(3, "CCC", "PENDING"),
          _lenh(4, "DDD", "CLOSING"), _lenh(5, "EEE", "CLOSING")]
    ra = pm.report(so)
    assert _dong_dem(ra) == "Đã đóng   : 1 lệnh   |  Đang mở/chờ: 4 (trong đó chờ bán: 2)"
    assert _hang_bang(ra) == {"BBB": "OPEN", "CCC": "PENDING", "DDD": "CLOSING", "EEE": "CLOSING"}
    assert "DANH SÁCH LỆNH ĐANG MỞ, CHỜ KHỚP & CHỜ BÁN (ACTIVE POSITIONS):" in ra
    assert CHU_THICH in ra.splitlines()


def test_khong_co_lenh_cho_ban_thi_khong_them_chu_nao():
    ra = pm.report([_lenh(1, "AAA", "CLOSED"), _lenh(2, "BBB", "OPEN"), _lenh(3, "CCC", "PENDING")])
    assert _dong_dem(ra) == "Đã đóng   : 1 lệnh   |  Đang mở/chờ: 2"
    assert "chờ bán:" not in ra and CHU_THICH not in ra


def test_chua_dong_lenh_nao_van_dem_lenh_cho_ban():
    ra = pm.report([_lenh(1, "CCC", "PENDING"), _lenh(2, "DDD", "CLOSING")])
    assert _dong_dem(ra) == "Chưa có lệnh nào đóng. Đang mở/chờ: 2 (trong đó chờ bán: 1)"


def test_doc_so_that_xep_lenh_cho_ban_vao_vi_the_chua_dong():
    so = [_lenh(1, "AAA", "CLOSED"), _lenh(2, "BBB", "OPEN"), _lenh(3, "CCC", "PENDING"),
          _lenh(4, "DDD", "CLOSING")]
    assert [t.symbol for t in dst.tom_tat(so)["chua_dong"]] == ["BBB", "CCC", "DDD"]
