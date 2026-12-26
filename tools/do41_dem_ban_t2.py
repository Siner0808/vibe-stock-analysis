"""ĐO 41 — đếm lệnh bán theo số phiên sau phiên mua, ở sổ OOS của một lượt walk-forward.

Tiêu chí: `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 41, đối chứng (iii) và (iv), báo kèm B1 · B2 · B3.
Sổ và giá CHỈ ĐỌC. Chạy TRONG worktree đã chạy lượt ấy (cùng `backtest/cache`):

    ./.venv/Scripts/python.exe tools/do41_dem_ban_t2.py --so wf_oos.db            # lượt A (luật tắt)
    ./.venv/Scripts/python.exe tools/do41_dem_ban_t2.py --so wf_oos.db --kiem-luat  # lượt B

`--kiem-luat` cho mã thoát 1 khi sổ có một lệnh bán trái luật T+2. Lịch phiên là hợp ngày nến của
vùng OOS, dựng đúng như `walkforward.chay` dựng rồi đưa vào sổ.
"""
from __future__ import annotations

import argparse
import sqlite3
import sys
from bisect import bisect_right
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC))

#: Lý do bán khớp ở GIÁ MỞ CỬA (qua `fill_closing`).
BAN_O_GIA_MO = ("SIGNAL_REVERSED", "MAX_HOLD")


def dem(lenh: list[dict], lich: list[str], gia: dict) -> dict:
    """Đếm lệnh bán của `lenh` (dòng bảng `trades`). `gia[mã][ngày]` = (giá mở, giá đóng) VNĐ.

    Trả {"ban": Counter[(bậc, lý do)], "t2_mo": số lệnh T+2 mà giá mở đã đủ để bán,
    "vi_pham": [câu], "cho_ban": số lệnh CLOSING, "het_du_lieu": số, "dong": số lệnh đóng}.
    Bậc là "T+0" · "T+1" · "T+2" · "T+3+".
    """
    ban: Counter = Counter()
    vi_pham, t2_mo, het, dong, cho = [], 0, 0, 0, 0
    for t in lenh:
        if t["status"] == "CLOSING":
            cho += 1
        if t["status"] != "CLOSED":
            continue
        dong += 1
        if t["exit_reason"] == "HET_DU_LIEU":       # đóng sổ sách cuối dữ liệu, không phải một lần bán
            het += 1
            continue
        vao, ra = str(t["entry_date"])[:10], str(t["exit_date"])[:10]
        n = bisect_right(lich, ra) - bisect_right(lich, vao)
        bac = f"T+{n}" if n < 3 else "T+3+"
        ly_do = t["exit_reason"]
        ban[(bac, ly_do)] += 1
        nhan = f"#{t['id']} {t['symbol']} mua {vao} bán {ra} {ly_do}"
        if n <= 1:
            vi_pham.append(f"{nhan}: bán ở {bac}")
        if n == 2:
            mo, dong_cua = gia[t["symbol"]][ra]
            sl = float(t["stop_loss"])
            if ly_do in BAN_O_GIA_MO:
                vi_pham.append(f"{nhan}: bán theo tín hiệu hay trần giữ ở T+2")
                t2_mo += 1
                continue
            if mo <= sl:
                t2_mo += 1
            if float(t["exit_price"]) > min(sl, dong_cua) + 1e-6:
                vi_pham.append(f"{nhan}: giá ra {t['exit_price']} > min(cắt lỗ {sl}, đóng {dong_cua})")
    return {"ban": ban, "t2_mo": t2_mo, "vi_pham": vi_pham, "cho_ban": cho, "het_du_lieu": het, "dong": dong}


def _lich_va_gia() -> tuple[list[str], dict]:
    """(lịch phiên vùng OOS, giá mở/đóng VNĐ theo mã và ngày) từ cache của cây này."""
    import walkforward as wf
    from backtest.data import load_all
    from data_quality import price_multiplier
    from vn100_symbols import CUSTOM_WATCHLIST_SYMBOLS

    moc = wf.nap_moc_sach()
    ngay, gia = set(), {}
    for ma, df in load_all(CUSTOM_WATCHLIST_SYMBOLS).items():
        if ma not in moc:
            continue
        oos, _ = wf.chia_vung(df, moc[ma])
        if len(oos) <= 60:                      # như `walkforward.chay` (min_history mặc định)
            continue
        he_so = price_multiplier(oos)
        ngay |= {str(x)[:10] for x in oos["time"]}
        gia[ma] = {str(r["time"])[:10]: (float(r["open"]) * he_so, float(r["close"]) * he_so)
                   for _, r in oos.iterrows()}
    return sorted(ngay), gia


def main() -> int:
    for luong in (sys.stdout, sys.stderr):
        try:
            luong.reconfigure(encoding="utf-8", line_buffering=True)
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="ĐO 41 — đếm lệnh bán theo số phiên sau phiên mua")
    ap.add_argument("--so", required=True, help="sổ OOS của lượt (wf_oos.db)")
    ap.add_argument("--kiem-luat", action="store_true", dest="kiem_luat",
                    help="mã thoát 1 khi có lệnh bán trái luật T+2")
    a = ap.parse_args()

    db = sqlite3.connect(f"file:{Path(a.so).resolve().as_posix()}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        lenh = [dict(r) for r in db.execute("SELECT * FROM trades")]
    finally:
        db.close()
    lich, gia = _lich_va_gia()
    kq = dem(lenh, lich, gia)
    print(f"sổ {a.so}: {kq['dong']} lệnh đóng · {kq['cho_ban']} CLOSING còn treo · {kq['het_du_lieu']} HET_DU_LIEU")
    for (bac, ly_do), n in sorted(kq["ban"].items()):
        print(f"  {bac:5} {ly_do:16} {n}")
    tong = Counter()
    for (bac, _), n in kq["ban"].items():
        tong[bac] += n
    print(f"bán ở T+1: {tong['T+1']} · bán ở T+2: {tong['T+2']} · trong đó giá mở T+2 đã đủ để bán (tín hiệu, hoặc mở ≤ cắt lỗ): {kq['t2_mo']}")
    print(f"lệnh trái luật T+2: {len(kq['vi_pham'])}")
    for c in kq["vi_pham"][:20]:
        print("   ", c)
    return 1 if a.kiem_luat and kq["vi_pham"] else 0


if __name__ == "__main__":
    sys.exit(main())
