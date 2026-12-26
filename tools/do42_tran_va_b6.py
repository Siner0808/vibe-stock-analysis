"""ĐO 42 — đối chứng (v) vốn cam kết đỉnh, và B6 phần góp của từng cách A bán.

Tiêu chí: `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 42. Sổ CHỈ ĐỌC. Vốn đỉnh được đếm LẠI từ dòng sổ theo ngày,
không gọi `von_dang_cam_ket()` — dụng cụ kiểm trần không được dùng chính phép tính của trần. Chạy TRONG
worktree đã chạy lượt B (cùng `backtest/cache`):

    ./.venv/Scripts/python.exe tools/do42_tran_va_b6.py --a <thư mục sổ của A> --b <thư mục sổ của B>

Mã thoát 1 khi một sổ nào (`wf_oos.db`, `wf_is_*.db`, của A hay B) giữ quá 100% vốn.
"""
from __future__ import annotations

import argparse
import sqlite3
import sys
from bisect import bisect_right
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))
sys.path.insert(0, str(GOC / "tools"))

TRAN = 100.0
NHOM = ("cắt lỗ T+1 · B bán ở T+2", "cắt lỗ T+1 · B giữ quá T+2", "cắt lỗ T+1 · B khác",
        "cắt lỗ T+2", "tín hiệu hay trần giữ ở giá mở T+2", "còn lại")


def dinh_von(lenh: list[dict]) -> tuple[float, str]:
    """(vốn cam kết đỉnh theo %, phiên đạt đỉnh). Lệnh giữ ở phiên d khi ngày mua ≤ d < ngày bán; lệnh chưa
    bán (`OPEN`, `CLOSING`) giữ tới hết — `exit_date` của lệnh `CLOSING` là ngày TÍN HIỆU, không phải ngày bán.
    Vốn chỉ TĂNG ở một phiên có lệnh mua, nên đỉnh nằm ở một ngày mua."""
    giu = [(str(t["entry_date"])[:10],
            str(t["exit_date"])[:10] if t["status"] == "CLOSED" else "9999-99-99",
            float(t["size_pct"]))
           for t in lenh if t["status"] in ("OPEN", "CLOSING", "CLOSED") and t["entry_date"]]
    dinh, o_dau = 0.0, ""
    for d in sorted({g[0] for g in giu}):
        tong = sum(co for vao, ra, co in giu if vao <= d < ra)
        if tong > dinh + 1e-9:
            dinh, o_dau = tong, d
    return dinh, o_dau


def tach_b6(a: dict, b: dict, lich: list[str], rong) -> dict:
    """{nhóm: (số lệnh, tổng hiệu lợi nhuận ròng B − A)} trên các khoá ĐÃ ĐÓNG ở cả hai sổ.
    `a`, `b`: {khoá: dòng sổ}; `rong(dòng)` = lợi nhuận ròng %. Nhóm chia theo cách A bán."""
    ra = {n: [0, 0.0] for n in NHOM}

    def phien(t):
        return bisect_right(lich, str(t["exit_date"])[:10]) - bisect_right(lich, str(t["entry_date"])[:10])

    for k in sorted(set(a) & set(b)):
        x, y = a[k], b[k]
        if x["status"] != "CLOSED" or y["status"] != "CLOSED":
            continue
        n, ly_do = phien(x), x["exit_reason"]
        if ly_do == "STOP_LOSS" and n == 1:
            m = phien(y)
            nhom = NHOM[0] if m == 2 else NHOM[1] if m > 2 else NHOM[2]
        elif ly_do == "STOP_LOSS" and n == 2:
            nhom = NHOM[3]
        elif ly_do in ("SIGNAL_REVERSED", "MAX_HOLD") and n == 2:
            nhom = NHOM[4]
        else:
            nhom = NHOM[5]
        ra[nhom][0] += 1
        ra[nhom][1] += rong(y) - rong(x)
    return {n: (so, tong) for n, (so, tong) in ra.items()}


def _doc(duong: Path) -> list[dict]:
    db = sqlite3.connect(f"file:{duong.resolve().as_posix()}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in db.execute("SELECT * FROM trades ORDER BY id")]
    finally:
        db.close()


def main() -> int:
    for luong in (sys.stdout, sys.stderr):
        try:
            luong.reconfigure(encoding="utf-8", line_buffering=True)
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="ĐO 42 — vốn đỉnh và B6")
    ap.add_argument("--a", required=True, type=Path, help="thư mục chứa sổ của lượt A")
    ap.add_argument("--b", required=True, type=Path, help="thư mục chứa sổ của lượt B")
    a = ap.parse_args()

    vuot = 0
    for ten, thu_muc in (("A", a.a), ("B", a.b)):
        so = sorted(thu_muc.glob("wf_is_*.db")) + [thu_muc / "wf_oos.db"]
        for f in so:
            dinh, o_dau = dinh_von(_doc(f))
            vuot += dinh > TRAN + 1e-6
            print(f"(v) {ten} {f.name:14} vốn đỉnh {dinh:7.2f}% (phiên {o_dau})")
    print(f"(v) số sổ giữ quá {TRAN:.0f}%: {vuot}")

    import do41_dem_ban_t2 as dem
    from paper_trading import PaperTradingJournal

    nhap = PaperTradingJournal(":memory:")
    lich, _ = dem._lich_va_gia()
    hai = [{(t["symbol"], str(t["signal_date"])[:10]): t for t in _doc(d / "wf_oos.db")} for d in (a.a, a.b)]
    b6 = tach_b6(hai[0], hai[1], lich, lambda t: nhap._to_trade(t).net_return_pct())
    print("B6 — hiệu lợi nhuận ròng B − A trên lệnh cùng khoá đã đóng ở cả hai, theo cách A bán:")
    for nhom, (so, tong) in b6.items():
        print(f"  {nhom:38} {so:4d} lệnh  {tong:+8.2f} điểm")
    print(f"  {'TỔNG':38} {sum(s for s, _ in b6.values()):4d} lệnh  {sum(t for _, t in b6.values()):+8.2f} điểm")
    return 1 if vuot else 0


if __name__ == "__main__":
    sys.exit(main())
