"""Phép kiểm CHỈ-ĐỌC cho ngày bốn mã HNX (HUT · MBS · PVS · SHS) sang HOSE (BƯỚC 326, 28/12/2026).

Hai điều chưa đo được trước 28/12 (`docs/STATE.md` BƯỚC 326, mục *Chưa đo*): ba điểm cuối giá công khai
(Entrade · VNDirect · VPS) có tiếp tục phục vụ ĐỦ lịch sử trước ngày chuyển dưới cùng một mã không, và khối
lượng có liền mạch qua ngày chuyển không. Công cụ này đọc giá thật qua `nguon_gia_cong_khai.lay_ohlcv`
(cùng nguồn giá với `run_daily` nhưng cửa sổ NGẮN hơn: `run_daily` đi qua `cua_so_vci_cu` ở
`data_collectors.py` và giữ thêm vài chục nến cũ nhất, những nến ấy KHÔNG được kiểm ở đây) và ghi hoặc so MỘT
bản chụp nhỏ.

    # trước ngày chuyển (24/12 hoặc 26/12 ...): chụp
    ./.venv/Scripts/python.exe tools/kiem_chuyen_san_28_12.py --chup ../vibe_logs_xxx/truoc_chuyen_san.json
    # sau phiên đầu ở HOSE (28/12 và 29/12): so
    ./.venv/Scripts/python.exe tools/kiem_chuyen_san_28_12.py --so ../vibe_logs_xxx/truoc_chuyen_san.json

Mỗi mã in: nguồn đã phục vụ, số nến, ngày nến cuối, đóng cửa ngày 23/12 (phiên HNX cuối), và với `--so` còn:
số nến ≤ 23/12 còn lại so với bản chụp, độ lệch lớn nhất của đóng cửa trên các ngày chung, độ lệch lớn nhất
của KHỐI LƯỢNG trên các ngày chung (khối lượng là chỗ nghi ngờ: thoả thuận có thể được cộng vào hay bị bỏ ra).

Mã thoát: 0 mọi mã đạt · 1 có mã lệch (mất nến cũ, đóng cửa đổi, nguồn đổi, thiếu nến 28/12 khi đã sau ngày ấy)
· 2 CHƯA KIỂM ĐƯỢC (mất mạng, hết nguồn). Không kéo `vnstock`, không đọc sổ, không ghi Sheets.
"""
from __future__ import annotations

import json
import sys

for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

MA = ("HUT", "MBS", "PVS", "SHS")
NGAY_CHOT_HNX = "2026-12-23"      # phiên HNX cuối cùng (Thông tư 139/2025/TT-BTC; nguồn ở `san_giao_dich.CHUYEN_SAN`)
NGAY_CHUYEN = "2026-12-28"        # phiên HOSE đầu tiên
#: Độ lệch tương đối tối đa còn coi là "không đổi" (sai số làm tròn của nguồn), cả đóng cửa lẫn khối lượng.
DUNG_SAI = 1e-9
#: Số ngày lịch mỗi lượt đọc tải về. `so_sanh` dùng CÙNG số này để biết nến nào tự rơi ra. Cùng số với
#: `run_daily.NGAY_LICH_SU` nhưng KHÔNG cùng cửa sổ: `run_daily` còn giữ thêm nến cũ (xem docstring đầu file).
CUA_SO_NGAY = 1095


def chup_mot_ma(df, nguon: str) -> dict:
    """Bản chụp nhỏ của MỘT mã: nguồn, số nến, nến cuối, và (ngày → đóng cửa, khối lượng) tới 23/12."""
    h = df[df["time"].astype(str).str[:10] <= NGAY_CHOT_HNX]
    return {
        "nguon": nguon,
        "so_nen": int(len(df)),
        "nen_cuoi": str(df["time"].iloc[-1])[:10] if len(df) else None,
        "dong_23_12": (float(h["close"].iloc[-1]) if len(h) and str(h["time"].iloc[-1])[:10] == NGAY_CHOT_HNX
                       else None),
        "tu_ngay": {str(t)[:10]: [float(c), float(v)] for t, c, v in zip(h["time"], h["close"], h["volume"])},
    }


def so_sanh(truoc: dict, sau: dict, hom_nay: str) -> list[str]:
    """Hàm THUẦN. Trả danh sách lý do lệch của MỘT mã (rỗng = đạt). `truoc` có thể là None (chưa có bản chụp)."""
    ly: list[str] = []
    if sau.get("nen_cuoi") is None:
        return ["không có nến nào"]
    if hom_nay >= NGAY_CHUYEN and str(sau["nen_cuoi"]) < NGAY_CHUYEN:
        ly.append(f"đã sau {NGAY_CHUYEN} mà nến cuối mới là {sau['nen_cuoi']}")
    if truoc is None:
        return ly
    if truoc.get("nguon") != sau.get("nguon"):
        ly.append(f"nguồn đổi: {truoc.get('nguon')} → {sau.get('nguon')}")
    cu, moi = truoc["tu_ngay"], sau["tu_ngay"]
    # Cửa sổ trượt theo ngày: nến trước `dau` không được tải nữa nên vắng mặt là ĐÚNG (lỗi 215). Không lấy ngày đầu
    # của bản mới làm mốc: nguồn chỉ còn trả nến từ 28/12 sẽ thành ĐẠT.
    dau = (date.fromisoformat(hom_nay) - timedelta(days=CUA_SO_NGAY)).isoformat()
    mat = sorted(d for d in set(cu) - set(moi) if d >= dau)
    if mat:
        ly.append(f"mất {len(mat)} nến cũ (đầu {mat[0]}, cuối {mat[-1]})")
    chung = sorted(set(cu) & set(moi))
    lech_dong = [(d, cu[d][0], moi[d][0]) for d in chung
                 if abs(moi[d][0] - cu[d][0]) > DUNG_SAI * max(abs(cu[d][0]), 1.0)]
    if lech_dong:
        d, a, b = lech_dong[0]
        ly.append(f"đóng cửa đổi ở {len(lech_dong)} ngày chung (đầu tiên {d}: {a} → {b})")
    lech_kl = [(d, cu[d][1], moi[d][1]) for d in chung
               if abs(moi[d][1] - cu[d][1]) > DUNG_SAI * max(abs(cu[d][1]), 1.0)]
    if lech_kl:
        d, a, b = lech_kl[0]
        ly.append(f"khối lượng đổi ở {len(lech_kl)} ngày chung (đầu tiên {d}: {a:.0f} → {b:.0f})")
    return ly


def doc_mot_ma(ma: str, hom_nay: date) -> dict:
    import nguon_gia_cong_khai as ng
    ket = ng.lay_ohlcv(ma, hom_nay - timedelta(days=CUA_SO_NGAY), hom_nay)
    return chup_mot_ma(ket.df, ket.nguon)


def main(argv: list[str] | None = None, hom_nay: date | None = None, doc=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    nhom = ap.add_mutually_exclusive_group(required=True)
    nhom.add_argument("--chup", metavar="TỆP", help="ghi bản chụp (chạy TRƯỚC 28/12)")
    nhom.add_argument("--so", metavar="TỆP", help="so với bản chụp (chạy SAU phiên đầu ở HOSE)")
    a = ap.parse_args(argv)
    hom_nay = hom_nay or date.today()
    doc = doc or doc_mot_ma
    try:
        sau = {m: doc(m, hom_nay) for m in MA}
    except Exception as e:                                       # noqa: BLE001 - mất mạng hay hết nguồn: CHƯA KIỂM
        print(f"CHƯA KIỂM ĐƯỢC: {type(e).__name__}: {e}")
        return 2
    for m in MA:
        s = sau[m]
        print(f"{m}: nguồn={s['nguon']} · {s['so_nen']} nến · nến cuối {s['nen_cuoi']} · đóng 23/12 = {s['dong_23_12']}")
    if a.chup:
        Path(a.chup).write_text(json.dumps({"ngay_chup": hom_nay.isoformat(), "ma": sau}, ensure_ascii=False),
                                encoding="utf-8")
        print(f"Đã ghi bản chụp {a.chup} ({hom_nay.isoformat()}).")
        return 0
    truoc = json.loads(Path(a.so).read_text(encoding="utf-8"))["ma"]
    co_lech = False
    for m in MA:
        ly = so_sanh(truoc.get(m), sau[m], hom_nay.isoformat())
        print(f"  {m}: " + ("ĐẠT" if not ly else "LỆCH — " + "; ".join(ly)))
        co_lech = co_lech or bool(ly)
    return 1 if co_lech else 0


if __name__ == "__main__":
    sys.exit(main())
