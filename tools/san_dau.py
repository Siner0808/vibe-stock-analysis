"""Dụng cụ I/O của sân đấu C1 (BƯỚC 240, Lát 2) — CHỈ ĐỌC với sổ và Google Sheets.

    python tools/san_dau.py tuong-duong                       # Tầng B: phát lại sổ THẬT, so từng ô
    python tools/san_dau.py tuong-duong --tu-ngay 2026-09-25  # đổi ngày bắt đầu của cửa sổ
    python tools/san_dau.py tuong-duong --so-tam <file.db>    # đọc DB tạm đã kéo sẵn (sqlite, chỉ đọc)
    python tools/san_dau.py tuong-duong --nguon-gia mang      # giá tải trực tiếp (bộ thu thập của run_daily)
    python tools/san_dau.py bang [--so-tam <file.db>] [--nguon-gia cache|mang]   # BƯỚC 242: bảng, GIÁ TRỊ ĐIỂM

PHẦN THUẦN ở module gốc `san_dau.py` (đặc tả `docs/thiet-ke-c1-san-dau.md`, mục 6 và 10.2). File này làm
phần có I/O: kéo sổ thật vào DB TẠM bằng đường của `tools/doc_so_that.py` (`keo_ve_so_tam`), đọc giá từ cache
lịch sử cục bộ (`backtest.data.load`, chỉ đọc) hoặc tải thẳng (không ghi cache), rồi gọi phần thuần và IN.
KHÔNG `push`, KHÔNG `pull` vào sổ nào khác, KHÔNG ghi `*.db` ở gốc repo, KHÔNG ghi Sheets. Gác AST ở
`tests/test_san_dau.py` (G1).

TẦNG B — định nghĩa (đặc tả mục 6). Phát lại cấu hình mặc định (`CauHinhVao.tu_module()`) từ `--tu-ngay`, rồi
so với các lệnh THẬT có `signal_date` trong cửa sổ: cùng tập khoá `(mã, ngày tín hiệu)`, mười hai cột bằng nhau
từng ô (không dung sai), số phiên-mã thiếu điểm = 0, số phiên-mã thiếu nến = 0. Khác một ô → ĐỎ, in từng sai
khác. Dụng cụ KHÔNG chỉnh gì để cho khớp.

GIỚI HẠN KHAI THẲNG (đặc tả mục 6): bộ máy thật đổi ở BƯỚC 209 (khoá biên kịch trần/sàn, vào `main` ngày
`NGAY_BO_MAY_HIEN_HANH`) và thêm cờ ở BƯỚC 221–226. Lệnh có đời nằm trước ngày ấy chạy dưới bộ máy cũ nên có thể
khác khi phát lại mà KHÔNG phải lỗi của phát lại; dụng cụ in cả hai ngày và đếm riêng lệnh có tín hiệu từ ngày đó.

MÃ THOÁT: 0 bằng nhau từng ô và không thiếu điểm/nến · 1 có khác biệt hay có phiên-mã thiếu · 2 không đọc được.

LỆNH `bang` (BƯỚC 242, Lát 3a; đặc tả mục 8 và 10.1): phát lại đường thật, PB-001, PB-002 (từ `docs/phuong-an-bong.json`)
và dựng rổ; in MỘT hàng mỗi tài khoản với các cột mà đặc tả mục 10.1 nêu và có thể tính KHÔNG cần khoảng tin cậy —
số lệnh, lãi/lỗ cộng dồn, thước 1 (r − e×rổ, kèm cột thô r − rổ), thước 2 (phương án − đường thật), alpha từng lệnh,
sụt giảm tối đa, số phiên, nhãn "đã nhìn"/"chưa nhìn", độ phủ cổng. KTC và độ phủ KTC đến ở BƯỚC 243; mỗi hàng nói
thẳng điều đó. Mã thoát 0 khi gác bảo toàn xanh ở mọi tài khoản, 1 khi không, 2 khi không đọc được.
"""
from __future__ import annotations

import argparse
import os
import sqlite3
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
# `tools/` có file cùng tên với module gốc `san_dau.py` (khuôn `tools/hau_kiem_loi.py`): GOC đứng TRƯỚC để
# `import san_dau` ra module thuần. Chạy như script thì `tools/` là sys.path[0]; ở đây GOC chen lên trước nó.
sys.path.insert(0, str(GOC))

for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import san_dau as sd  # noqa: E402

MA_BANG_NHAU = 0
MA_KHAC = 1
MA_KHONG_DOC_DUOC = 2

#: Ngày `khoa_bien` (BƯỚC 209, ĐO 28) vào `main` — từ ngày này bộ máy thật là bộ máy hiện hành về khớp lệnh
#: kịch trần/sàn. Lệnh thật có tín hiệu từ ngày này mới có CẢ ĐỜI nằm dưới bộ máy hiện hành. Lấy bằng:
#:     git log --first-parent --format='%h %cI %s' origin/main | grep 'khop-kich-tran-san-209'
#: -> `ed9a9ab` 2026-10-21T08:28:53+07:00 (PR #255). Bước 212 (cắt lỗ phiên chỉ-khớp) chỉ đổi walk-forward;
#: BƯỚC 221–226 chỉ thêm cờ mặc định tắt. Đổi ngày này là một quyết định về cách đọc: nó nằm ở đây, kèm lệnh.
NGAY_BO_MAY_HIEN_HANH = "2026-10-21"

#: Số ngày lịch lùi lại khi tải giá trực tiếp: đủ để cửa sổ chỉ báo (MA50, ATR14) và biên rủi ro của mọi phiên.
NGAY_LUI_GIA = 400

#: Cột của lệnh mà dụng cụ đọc từ sổ (đủ cho phần thuần).
_COT_LENH = ("id", "symbol", "exchange", "signal_date", "entry_date", "entry_price", "exit_date",
             "exit_price", "exit_reason", "stop_loss", "take_profit", "size_pct", "entry_score", "status")


# ── đọc ───────────────────────────────────────────────────────────────────────────────────────
def _doc_ke_hoach(db) -> list[dict]:
    """Các dòng tab `ke_hoach` của một DB đã mở; DB cũ chưa có bảng ấy thì `[]` (không phải lỗi: PB-003 khi đó
    đếm mọi tín hiệu là THIẾU KẾ HOẠCH)."""
    try:
        return [dict(r) for r in db.execute("SELECT * FROM ke_hoach ORDER BY seq")]
    except sqlite3.OperationalError:
        return []


def doc_so_tam(duong: str) -> tuple[list[dict], list[dict], list[dict]]:
    """(lệnh, quyết định, kế hoạch) từ một DB tạm đã kéo sẵn — mở CHỈ ĐỌC (`mode=ro`)."""
    db = sqlite3.connect(f"file:{Path(duong).as_posix()}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        lenh = [dict(r) for r in db.execute("SELECT * FROM trades ORDER BY id")]
        qd = [dict(r) for r in db.execute("SELECT * FROM decisions ORDER BY seq")]
        kh = _doc_ke_hoach(db)
    finally:
        db.close()
    return lenh, qd, kh


def keo_so_that() -> tuple[list[dict], list[dict], list[dict]] | None:
    """Kéo sổ thật từ Google Sheets vào DB TẠM (đường của `tools/doc_so_that.py`), đọc rồi đóng.
    None khi kho ngoài chưa cấu hình. Trả (lệnh, quyết định, kế hoạch)."""
    sys.path.append(str(GOC / "tools"))
    import doc_so_that as dst
    ra = dst.keo_ve_so_tam()
    if ra is None:
        return None
    so, _ = ra
    try:
        lenh = [dict(r) for r in so.db.execute("SELECT * FROM trades ORDER BY id")]
        qd = [dict(r) for r in so.db.execute("SELECT * FROM decisions ORDER BY seq")]
        kh = _doc_ke_hoach(so.db)
    finally:
        so.db.close()
    return lenh, qd, kh


def doc_gia_cache(ma_list: list[str]) -> dict:
    """{mã: khung OHLCV} từ cache lịch sử cục bộ (`backtest.data.load`, chỉ đọc). Mã không có cache bị bỏ."""
    from backtest import data as bt_data
    ra = {}
    for ma in ma_list:
        df = bt_data.load(ma)
        if df is not None and len(df):
            ra[ma] = df
    return ra


def tai_gia_mang(ma_list: list[str], den_ngay: str, ghi=print) -> dict:
    """{mã: khung OHLCV} tải THẲNG bằng bộ thu thập mà `run_daily` dùng; không ghi cache. Mã hỏng bị bỏ."""
    os.environ.setdefault("VNSTOCK_TELEMETRY", "off")
    import pandas as pd
    from data_collectors import VNStockCollectorAgent
    bat_dau = (pd.Timestamp(den_ngay) - pd.Timedelta(days=NGAY_LUI_GIA)).strftime("%Y-%m-%d")
    thu = VNStockCollectorAgent()
    ra = {}
    for i, ma in enumerate(ma_list, 1):
        kq = thu.collect(ma, bat_dau, den_ngay)
        if kq.get("status") == "OK" and kq["df"] is not None and len(kq["df"]):
            ra[ma] = kq["df"]
        else:
            ghi(f"  không tải được {ma}: {kq.get('status')}")
        time.sleep(0.3)
    return ra


def tai_vni_mang(den_ngay: str):
    """VN-INDEX tải THẲNG đúng như `market_filter.get_vni_df` khi cache rỗng (đường của runner Actions):
    `backtest.data.fetch_one("VNINDEX", "2020-01-01", ...)`, không ghi cache. Cột `time` của nguồn mang hậu
    tố giờ (`2026-09-30 07:00:00`), nên phép so CHUỖI `time <= ngày tín hiệu` của cổng loại nến CỦA CHÍNH
    NGÀY TÍN HIỆU — cổng chạy thật thấy VN-INDEX trễ MỘT phiên; cache CSV (`2026-09-30`) thì không (BƯỚC 240)."""
    os.environ.setdefault("VNSTOCK_TELEMETRY", "off")
    from backtest import data as bt_data
    return bt_data.fetch_one("VNINDEX", "2020-01-01", den_ngay)


# ── phần tính (thuần theo đầu vào; kiểm được offline) ─────────────────────────────────────────
def _cat_theo_ngay_cuoi(t: dict, ket_thuc: str) -> tuple[dict, frozenset]:
    """Trạng thái của một lệnh THẬT tính tới hết `ket_thuc` (sổ chỉ giữ trạng thái cuối), và các cột KHÔNG so
    được vì chúng đã đổi sau ngày ấy: lệnh chưa khớp tới `ket_thuc` mất cả `stop_loss` lẫn `size_pct` (cỡ lúc
    khớp ≠ cỡ lúc đặt); lệnh đang mở mất `stop_loss` (trailing nâng dần), và — khi nó thoát theo tín hiệu hay
    trần thời gian — cả `status`, `exit_date`, `exit_reason` (sổ chỉ ghi NGÀY KHỚP RA, nên không phân được
    OPEN với CLOSING lúc ấy; ở CLOSING, `exit_date` là ngày TÍN HIỆU ra)."""
    ngay_vao = sd.ngay10(t["entry_date"]) if t["entry_date"] else None
    ngay_ra = sd.ngay10(t["exit_date"]) if t["exit_date"] else None
    if t["status"] == "HUY" and ngay_ra is not None and ngay_ra <= ket_thuc:
        return dict(t), frozenset()              # lệnh chờ đã bị huỷ: kết thúc, không có giá vào
    if ngay_vao is None or ngay_vao > ket_thuc:
        moi = dict(t, entry_date=None, entry_price=None, exit_date=None, exit_price=None,
                   exit_reason=None, status="PENDING")
        return moi, frozenset({"stop_loss", "size_pct"})
    if ngay_ra is None or ngay_ra > ket_thuc or t["status"] in ("OPEN", "CLOSING"):
        moi = dict(t, exit_date=None, exit_price=None, exit_reason=None, status="OPEN")
        theo_tin_hieu = t["exit_reason"] in ("SIGNAL_REVERSED", "MAX_HOLD")
        return moi, frozenset({"stop_loss", "status", "exit_date", "exit_reason"} if theo_tin_hieu
                              else {"stop_loss"})
    return dict(t), frozenset()


def so_tuong_duong(lenh_thuc: list[dict], quyet_dinh: list[dict], gia: dict, vni_df, *,
                   tu_ngay: str = sd.NGAY_MO_CONG, den_ngay: str | None = None,
                   cau_hinh=None) -> dict:
    """Tầng B: phát lại cấu hình (mặc định `tu_module()`) rồi so với lệnh thật. Trả báo cáo dạng dict; không
    in, không đọc đĩa. Chỉ lệnh có `signal_date` trong `[tu_ngay, ngày cuối]` được so — lệnh có tín hiệu
    trước `tu_ngay` còn sống ở đó được CHÉP vào sổ phát lại (vị thế mang sang) chứ không so."""
    import paper_trading as pt

    cau_hinh = cau_hinh if cau_hinh is not None else pt.CauHinhVao.tu_module()
    nguon = sd.NguonVni(vni_df)
    mang = sd.vi_the_mang_sang(lenh_thuc, tu_ngay)
    tk = sd.phat_lai(cau_hinh, quyet_dinh, gia, nguon, ngay_bat_dau=tu_ngay, ngay_ket_thuc=den_ngay,
                     vi_the_mang_sang=mang)
    try:
        cuoi = tk.ngay_ket_thuc
        trong = [t for t in lenh_thuc if tu_ngay <= sd.ngay10(t["signal_date"]) <= cuoi]
        sau_cua_so = [t for t in lenh_thuc if sd.ngay10(t["signal_date"]) > cuoi]
        phat = [r for r in tk.lenh() if tu_ngay <= sd.ngay10(r["signal_date"]) <= cuoi]
        khac: list[dict] = []
        cat = {}
        for t in trong:
            moi, bo = _cat_theo_ngay_cuoi(t, cuoi)
            cat[(str(t["symbol"]), sd.ngay10(t["signal_date"]))] = (moi, bo)
        thuc_cat = [m for m, _ in cat.values()]
        for k in sd.so_sanh_lenh(thuc_cat, phat, sd.COT_TUONG_DUONG):
            if k["loai"] == "khac_o" and k["cot"] in cat[k["khoa"]][1]:
                continue
            khac.append(k)
        khoa_khac = {k["khoa"] for k in khac}
        khoa_thuc = set(cat)
        bao_cao = {
            "tu_ngay": tu_ngay, "ngay_cuoi": cuoi, "ngay_mo_cong": sd.NGAY_MO_CONG,
            "ngay_bo_may_hien_hanh": NGAY_BO_MAY_HIEN_HANH,
            "lenh_thuc_trong_cua_so": len(trong), "lenh_thuc_sau_ngay_cuoi": len(sau_cua_so),
            "lenh_phat_lai_trong_cua_so": len(phat),
            "khop_tung_o": len(khoa_thuc - khoa_khac), "khac": khac, "so_khoa_khac": len(khoa_khac),
            "tin_hieu_tu_may_hien_hanh": sum(1 for t in trong
                                             if sd.ngay10(t["signal_date"]) >= NGAY_BO_MAY_HIEN_HANH),
            "mang_sang": [(m["symbol"], m["status"]) for m in mang],
            "dem": dict(tk.dem), "vni_thieu": sorted(nguon.ngay_thieu),
            "thieu_diem": list(tk.ds_thieu_diem), "thieu_nen": list(tk.ds_thieu_nen),
            "nhan": _dem_nhan(trong),
            "cot_khong_so_duoc": sorted({(k, c) for k, (_, bo) in cat.items() for c in bo}),
        }
    finally:
        tk.dong()
    return bao_cao


def _dem_nhan(lenh: list[dict]) -> dict:
    dem: dict = {}
    for t in lenh:
        n = sd.nhan_du_lieu(t["signal_date"])
        dem[n] = dem.get(n, 0) + 1
    return dem


def ma_thoat(bao_cao: dict) -> int:
    d = bao_cao["dem"]
    if bao_cao["khac"] or d["thieu_diem"] or d["thieu_nen"] or bao_cao["vni_thieu"]:
        return MA_KHAC
    return MA_BANG_NHAU


def in_bao_cao(b: dict, ghi=print) -> None:
    d = b["dem"]
    ghi("=" * 70)
    ghi("SAN DAU / TUONG DUONG (Tang B) -- phat lai cau hinh mac dinh, so voi so THAT")
    ghi("=" * 70)
    ghi(f"NGAY_MO_CONG                 : {b['ngay_mo_cong']}")
    ghi(f"NGAY_BO_MAY_HIEN_HANH        : {b['ngay_bo_may_hien_hanh']}  (khoa_bien, BUOC 209, vao main)")
    ghi(f"Cua so phat lai              : {b['tu_ngay']} .. {b['ngay_cuoi']}  ({d['phien']} phien, "
        f"{d['buoc']} phien-ma)")
    ghi(f"Vi the mang sang dau cua so  : {len(b['mang_sang'])}  {b['mang_sang']}")
    ghi(f"Lenh THAT trong cua so       : {b['lenh_thuc_trong_cua_so']}  "
        f"(sau ngay cuoi, khong so: {b['lenh_thuc_sau_ngay_cuoi']})")
    ghi(f"Lenh phat lai trong cua so   : {b['lenh_phat_lai_trong_cua_so']}")
    ghi(f"Khop TUNG O (12 cot)         : {b['khop_tung_o']} / {b['lenh_thuc_trong_cua_so']}")
    ghi(f"Khac                         : {b['so_khoa_khac']} lenh, {len(b['khac'])} sai khac")
    ghi(f"Tin hieu >= may hien hanh    : {b['tin_hieu_tu_may_hien_hanh']} lenh trong cua so")
    ghi(f"Phien-ma thieu DIEM          : {d['thieu_diem']}   (chay chi-khop, KHONG xet vao/thoat theo diem)")
    ghi(f"Phien-ma thieu NEN           : {d['thieu_nen']}   (co quyet dinh, khong co nen)")
    for ten, ds in (("thieu diem", b["thieu_diem"]), ("thieu nen", b["thieu_nen"])):
        if ds:
            ghi(f"  {ten}: " + ", ".join(f"{m}@{n[5:]}" for m, n in ds))
    ghi(f"Quyet dinh ngoai cua so      : {d['quyet_dinh_ngoai_cua_so']}")
    ghi(f"Ngay VN-INDEX thieu          : {len(b['vni_thieu'])} {b['vni_thieu']}")
    ghi(f"Nhan du lieu (lenh that)     : {b['nhan']}")
    if b["cot_khong_so_duoc"]:
        ghi(f"Cot khong so duoc (doi qua ngay cuoi): {b['cot_khong_so_duoc']}")
    for k in b["khac"]:
        if k["loai"] == "khac_o":
            ghi(f"  KHAC  {k['khoa'][0]:6s} tin hieu {k['khoa'][1]}  cot {k['cot']:12s} "
                f"that={k['thuc']!r}  phat lai={k['phat_lai']!r}")
        else:
            ghi(f"  {k['loai'].upper():20s} {k['khoa']}")
    ghi("")
    ghi("Khong co dung sai, khong chinh gi cho khop (Quy tac 1). Ket qua nay khong dung de doi nguong/diem.")


# ── lệnh `bang` (BƯỚC 242, Lát 3a): một hàng mỗi tài khoản, GIÁ TRỊ ĐIỂM, chưa có KTC ────────────
SO_PHUONG_AN = GOC / "docs" / "phuong-an-bong.json"

#: Độ phủ đã đo của KTC (BƯỚC 243): dụng cụ CHỈ ĐỌC file này; `do-phu --kiem` đo lại và so.
SO_DO_PHU = GOC / "docs" / "san-dau-do-phu.json"

#: Dòng in kèm hàng RỔ: rổ là thước đo của hai thước, không phải một hiệu nên không có KTC riêng.
GHI_CHU_RO_KHONG_CO_KTC = "KTC: khong co (ro la thuoc do cua thuoc 1 va thuoc 2, khong phai mot chenh lech)"


def doc_bang_do_phu(duong=None) -> dict | None:
    """Bảng độ phủ đã đo, hoặc None khi file KHÔNG có (không bao giờ đoán một độ phủ); NỔ khi file hỏng hay
    lệch hằng số hiện hành (`san_dau.vi_pham_bang_do_phu`)."""
    import json
    p = Path(duong if duong is not None else SO_DO_PHU)
    if not p.exists():
        return None
    bang = json.loads(p.read_text(encoding="utf-8"))
    loi = sd.vi_pham_bang_do_phu(bang)
    if loi:
        raise ValueError("bang do phu khong hop le: " + "; ".join(loi))
    return bang


def doc_so_phuong_an(duong=None) -> dict:
    """{id: dòng} của sổ phương án bóng; NỔ nếu một dòng không hợp lệ (luật (f) của `phuong_an_bong`)."""
    import json
    import phuong_an_bong as pab
    so = json.loads(Path(duong if duong is not None else SO_PHUONG_AN).read_text(encoding="utf-8"))
    loi = pab.vi_pham_so(so)
    if loi:
        raise ValueError("so phuong an khong hop le: " + "; ".join(loi))
    return so["phuong_an"]


def _dem_chan(tk, nguong_mua: float) -> dict:
    """{cổng: (số dòng quyết định bị cổng ấy chặn, số trong đó ĐỦ điểm mua)} của lượt phát lại. Để biết một
    phương án có THẬT SỰ khác đường thật trong cửa sổ hay chỉ khác trên giấy: thước 2 bằng 0 vì cổng của nó
    chưa chặn tín hiệu nào là một kết quả khác hẳn thước 2 bằng 0 vì hai đường vốn trùng nhau."""
    import paper_trading as pt
    dong = tk.nhat_ky.decisions()
    ra = {}
    for ten, tien_to in (("vni", pt.LY_DO_VNI), ("nghi_sau_lo", pt.LY_DO_NGHI_SAU_LO),
                         ("do_rong", pt.LY_DO_DO_RONG)):
        ds = [d for d in dong if str(d["skip_reason"]).startswith(tien_to)]
        ra[ten] = (len(ds), sum(1 for d in ds if d["score"] >= nguong_mua))
    return ra


NGAY_VO_CUC = sd.NGAY_VO_CUC


def _dem_b6(tk, tu: str, loai: set) -> dict:
    """Số đếm của lượt phát lại PB-003 cho các tín hiệu có ngày >= `tu` (cửa sổ riêng), bỏ ngày bị LOẠI:
    `dat` = phán quyết đã áp lên mỗi tín hiệu đủ điểm mà bộ máy đã mở (kể cả `THIEU_KE_HOACH`); `cho_vung` = kết
    cục của các lệnh giới hạn (`khop` · `het_han` · `cho` · `huy`); `khop_duoi_cat_lo` = lệnh có giá khớp cơ sở
    <= cắt lỗ BAN ĐẦU (vào là đã thủng SL; `LuatKhopKeHoach.khop_duoi_cat_lo`); `ke_hoach_dong` = số dòng kế hoạch trong cửa sổ."""
    luat = tk.luat
    ghi = {k: v for k, v in luat.ghi.items() if k[1] >= tu and k[1] not in loai}
    dat: dict = {}
    for v in ghi.values():
        dat[v] = dat.get(v, 0) + 1
    theo_khoa = {(str(t["symbol"]), sd.ngay10(t["signal_date"])): t for t in tk.lenh()}
    cho_vung = {"khop": 0, "het_han": 0, "cho": 0, "huy": 0}
    anh_xa = {"OPEN": "khop", "CLOSING": "khop", "CLOSED": "khop", sd.TRANG_THAI_HET_HAN: "het_han",
              "PENDING": "cho", "HUY": "huy"}
    for k, v in ghi.items():
        if v == "CHO_VUNG":
            cho_vung[anh_xa[theo_khoa[k]["status"]]] += 1
    duoi_sl = sum(1 for k in ghi if k in luat.khop_duoi_cat_lo)
    return {"tu": tu, "ke_hoach_dong": sum(1 for k in luat.ke_hoach if k[1] >= tu and k[1] not in loai),
            "dat": dat, "cho_vung": cho_vung, "khop_duoi_cat_lo": duoi_sl}


def _khoi(lenh, lenh_that, gia, phien, phien_dung, ro, nhan, khai_ngay) -> dict:
    """Số đo của MỘT khối nhãn dữ liệu (đã nhìn / chưa nhìn) của một phương án, và của đường thật CHỌN
    THEO CÙNG NHÃN (nhãn theo NGÀY TÍN HIỆU của từng lệnh, đặc tả mục 4 khoản 7, nên tách theo lệnh; hai
    khối KHÔNG cộng vào nhau). `lenh`, `lenh_that`: lệnh của hai tài khoản đã loại phiên bị loại."""
    def chon(t):
        return sd.nhan_du_lieu(t["signal_date"], khai_ngay) == nhan

    cua_pa = [t for t in lenh if chon(t)]
    ch = sd.chuoi_tai_khoan(cua_pa, gia, phien)
    ch_that = sd.chuoi_tai_khoan([t for t in lenh_that if chon(t)], gia, phien)
    return {"n_lenh": len(cua_pa), "lenh": sd.dem_lenh(cua_pa),
            "thuoc1": sd.thuoc_1(ch.r, ch.e, ro, phien_dung),
            "cong_don": sum(ch.r[d] for d in phien_dung),
            "thuoc2": sd.thuoc_2(ch.r, ch_that.r, phien_dung)}


def dung_bang(lenh_thuc: list[dict], quyet_dinh: list[dict], gia: dict, vni_df, phuong_an: dict, *,
              bang_co: dict | None = None, tu_ngay: str = sd.NGAY_MO_CONG, den_ngay: str | None = None,
              cau_hinh=None, do_phu: dict | None = None, ke_hoach: list[dict] | None = None) -> dict:
    """Dựng bảng sân đấu: đường thật phát lại, mỗi phương án bóng của `phuong_an`, và rổ. Không in, không
    đọc đĩa. Cửa sổ kế toán bắt đầu `tu_ngay` (mặc định `NGAY_MO_CONG`); vị thế mang sang chép vào MỌI tài
    khoản.

    Độ rộng của PB-002 dựng từ CHÍNH khung giá `gia` mà bản phát lại dùng (`sd.co_tu_gia`), trừ khi
    `bang_co` được đưa vào (test). Phiên mà độ rộng VẪN thiếu bị LOẠI khỏi cửa sổ so sánh của MỌI tài khoản
    (đường thật, mọi phương án, rổ) và lệnh có ngày TÍN HIỆU ở phiên ấy không vào tổng nào (số lệnh, nhãn,
    đường vốn, alpha từng lệnh); phương án có cổng độ rộng không mở lệnh nào ở phiên ấy (đặc tả mục 4
    khoản 4; quyết định của người dùng 29/10/2026).

    `ke_hoach` (BƯỚC 257) = các dòng tab `ke_hoach` đã ghi; BẮT BUỘC khi một phương án có `luat_vao` = `KE_HOACH_B6`
    (PB-003; `[]` hợp lệ: mọi tín hiệu khi ấy là THIẾU KẾ HOẠCH). Phương án ấy có CỬA SỔ RIÊNG bắt đầu ở ngày tín
    hiệu đầu tiên của `ke_hoach` (đặc tả mục 7; quyết định 4b của người dùng): hàng của nó và phép trừ với đường thật
    chỉ tính các lệnh CÓ ngày tín hiệu trong cửa sổ ấy và các phiên từ ngày đó, nên không lẫn "vì thiếu dữ liệu kế
    hoạch" với "vì luật vào".

    `do_phu` = bảng độ phủ đã đo (`doc_bang_do_phu`); mỗi KTC của bảng mang nhãn độ phủ của nó, và KHÔNG có bảng
    thì KTC không được in (BƯỚC 243)."""
    import paper_trading as pt

    co_so = cau_hinh if cau_hinh is not None else pt.CauHinhVao.tu_module()
    bang_co = bang_co if bang_co is not None else sd.co_tu_gia(gia)
    mang = sd.vi_the_mang_sang(lenh_thuc, tu_ngay)
    tk_ds: list = []

    def chay(cfg, nguon, bat_dau=tu_ngay, mang_sang=None):
        if cfg.luat_vao == "KE_HOACH_B6" and ke_hoach is None:
            raise ValueError("phuong an luat_vao=KE_HOACH_B6 can ke_hoach (tab ke_hoach, [] neu chua co dong nao)")
        tk = sd.phat_lai(cfg, quyet_dinh, gia, nguon, ngay_bat_dau=bat_dau, ngay_ket_thuc=den_ngay,
                         vi_the_mang_sang=mang if mang_sang is None else mang_sang,
                         ke_hoach=ke_hoach if cfg.luat_vao == "KE_HOACH_B6" else None)
        tk_ds.append(tk)
        return tk

    try:
        vni_that = sd.NguonVni(vni_df)
        tk_that = chay(co_so, vni_that)
        phien = sd.phien_cua_so(gia, tu_ngay, tk_that.ngay_ket_thuc)
        loai: set = set()
        chay_pa = []
        for ma, pa in sorted(phuong_an.items()):
            cfg = sd.cau_hinh_tu_phuong_an(co_so, pa)
            vni = sd.NguonVni(vni_df) if cfg.cong_vni_bat else None
            if cfg.do_rong_nguong > 0:
                nguon = sd.NguonDoRong(bang_co, vni=vni)
                loai |= set(nguon.phien_thieu(phien))
            else:
                nguon = vni
            tu, tk_ref = None, None
            if cfg.luat_vao == "KE_HOACH_B6" and ke_hoach:
                # CỬA SỔ RIÊNG (quyết định 4b): cả đường thật phát lại lẫn PB-003 chạy lại TỪ ngày có dòng kế hoạch
                # đầu tiên, cùng các vị thế mang sang lấy từ sổ THẬT ở ngày ấy (đặc tả mục 4 khoản 7, tổng quát
                # hoá). Nếu không, đường thật còn giữ vị thế mở từ tín hiệu TRƯỚC ngày đó (PB-003 không có kế hoạch
                # để vào chúng), và chênh lệch giữa hai tài khoản là "thiếu dữ liệu", không phải "luật vào".
                tu = max(min(sd.ngay10(r["signal_date"]) for r in ke_hoach), tu_ngay)
                mang_tu = sd.vi_the_mang_sang(lenh_thuc, tu)
                tk_ref = chay(co_so, sd.NguonVni(vni_df), tu, mang_tu)
                tk = chay(cfg, nguon, tu, mang_tu)
            else:
                tk = chay(cfg, nguon)
                if cfg.luat_vao == "KE_HOACH_B6":      # tab kế hoạch RỖNG: cửa sổ rỗng, không số nào
                    tu = NGAY_VO_CUC
            chay_pa.append((ma, pa, cfg, nguon, vni, tk, tu, tk_ref))
        phien_dung = [d for d in phien if d not in loai]
        ro, ro_thieu = sd.loi_nhuan_ro(gia, phien)
        phien_ro = [d for d in phien_dung if d in ro]

        def trong_tong(tk):
            return [t for t in tk.lenh() if sd.ngay10(t["signal_date"]) not in loai]

        lenh_that = trong_tong(tk_that)

        def hang(ten, ma, tk, cfg_tk, nguon, vni, pa, that, tu=None, lenh_ref=None):
            khai = pa["khai_ngay"] if pa is not None else None
            lenh = trong_tong(tk)
            lenh_that_h = lenh_that if lenh_ref is None else lenh_ref
            phien_h = phien_dung
            if tu is not None:      # cửa sổ RIÊNG (PB-003): chỉ các phiên từ ngày `tu`
                phien_h = [d for d in phien_dung if d >= tu]
                if tu == NGAY_VO_CUC:       # tab kế hoạch rỗng: không lệnh nào của cửa sổ rỗng
                    lenh = []

            def nhan_hop_le(t):
                return sd.nhan_du_lieu(t["signal_date"], khai) != sd.NHAN_MO_PHONG

            ch = sd.chuoi_tai_khoan(lenh, gia, phien, loc=nhan_hop_le)
            h = {"ten": ten, "id": ma, "khai_ngay": khai, "lenh": sd.dem_lenh(lenh),
                 "nhan": sd.dem_theo_nhan(lenh, khai), "phien_dung": phien_h, "n_phien_cua_so": len(phien),
                 "thuoc1": sd.thuoc_1(ch.r, ch.e, ro, phien_h), "cong_don": sum(ch.r[d] for d in phien_h),
                 "sut_giam": sd.sut_giam_toi_da(ch.r, phien_h),
                 "alpha_lenh": ({"n": 0, "alpha": None, "bo_qua": 0} if tu == NGAY_VO_CUC
                                else sd.alpha_tung_lenh(tk, gia, bo_tin_hieu=loai)),
                 "vni_thieu": [d for d in phien if vni.thieu(d)] if vni is not None else None,
                 "rong_thieu": sorted(nguon.ngay_thieu_rong) if hasattr(nguon, "ngay_thieu_rong") else None,
                 "rong_loai": sorted(loai),
                 "lenh_o_phien_loai": sum(1 for t in tk.lenh() if sd.ngay10(t["signal_date"]) in loai),
                 "dem": dict(tk.dem), "thieu_gia": ch.thieu_gia, "r": ch.r,
                 "chan": _dem_chan(tk, cfg_tk.buy_threshold),
                 "bao_toan": sd.kiem_bao_toan(tk.lenh(), gia, phien[0], phien[-1]),
                 "ds_thieu_diem": list(tk.ds_thieu_diem), "ds_thieu_nen": list(tk.ds_thieu_nen)}
            if tu is not None and tk.luat is not None:
                h["cua_so_rieng"] = tu
                h["b6"] = _dem_b6(tk, tu, loai)
            if that is not None:
                khoa_pa = {(str(t["symbol"]), sd.ngay10(t["signal_date"])) for t in lenh}
                khoa_that = {(str(t["symbol"]), sd.ngay10(t["signal_date"])) for t in lenh_that_h}
                h["khac_lenh"] = {"chi_duong_that": sorted(khoa_that - khoa_pa), "chi_phuong_an": sorted(khoa_pa - khoa_that)}
                h["thuoc2"] = sd.thuoc_2(ch.r, that["r"], phien_h)
                h["khoi"] = {nhan: _khoi(lenh, lenh_that_h, gia, phien, phien_h, ro, nhan, khai)
                             for nhan in (sd.NHAN_DA_NHIN, sd.NHAN_CHUA_NHIN)}
            t1 = h["thuoc1"]
            h["ktc"] = {"thuoc1": sd.ktc_co_nhan(t1["x_chuoi"], None, "mot_chuoi", do_phu),
                        "tho": sd.ktc_co_nhan(t1["tho_chuoi"], None, "tho", do_phu)}
            if that is not None:
                t2 = h["thuoc2"]
                h["ktc"]["thuoc2"] = sd.ktc_co_nhan(t2["a_chuoi"], t2["b_chuoi"], "cap", do_phu)
            return h

        that = hang("duong that phat lai", None, tk_that, co_so, vni_that, vni_that, None, None)
        ra_pa = []
        for ma, pa, cfg, nguon, vni, tk, tu, tk_ref in chay_pa:
            that_h, lenh_ref = that, None
            if tk_ref is not None:
                lenh_ref = trong_tong(tk_ref)
                that_h = hang("duong that phat lai (cua so rieng cua " + ma + ")", None, tk_ref, co_so, None,
                              None, None, None, tu)
            h = hang(ma, ma, tk, cfg, nguon, vni, pa, that_h, tu, lenh_ref)
            if tk_ref is not None:
                h["that_cua_so"] = {"cong_don": that_h["cong_don"], "lenh": that_h["lenh"],
                                    "thuoc1": that_h["thuoc1"]}
            ra_pa.append(h)
        r_ro = {d: ro[d] for d in phien_ro}
        ro_hang = {"ten": "ro deu (mua-giu, khong phi)", "n_ma": len(gia), "phien": phien_ro, "r": r_ro,
                   "thieu": ro_thieu, "cong_don": sum(r_ro.values()),
                   "sut_giam": sd.sut_giam_toi_da(r_ro, phien_ro)}
        return {"tu_ngay": tu_ngay, "ngay_cuoi": tk_that.ngay_ket_thuc, "phien": phien,
                "phien_loai": sorted(loai), "mang_sang": len(mang), "that": that, "phuong_an": ra_pa,
                "ro": ro_hang, "co_do_phu": do_phu is not None}
    finally:
        for tk in tk_ds:
            tk.dong()


def _s(x, nd: int = 2, dau: bool = True) -> str:
    if x is None:
        return "n/a"
    return f"{x:+.{nd}f}" if dau else f"{x:.{nd}f}"


def _in_thuoc1(t1: dict, ghi, lui: str = "   ") -> None:
    ghi(f"{lui}thuoc 1 (r - e*ro): trung binh/phien GIU = {_s(t1['x_tb_giu'], 3)} diem%  "
        f"cong don = {_s(t1['x_cong_don'])}   [{t1['n_giu']} phien giu, {t1['n_khong_giu']} phien KHONG giu]")
    ghi(f"{lui}tho   (r - ro)   : trung binh/phien = {_s(t1['tho_tb'], 3)} diem%  "
        f"cong don = {_s(t1['tho_cong_don'])}   [{t1['n_phien']} phien]")


def _in_ktc(h: dict, ghi) -> None:
    """Mọi KTC của một hàng, MỖI cái kèm nhãn độ phủ của nó (chuỗi do `sd.dinh_dang_ktc` ghép)."""
    t1 = h["thuoc1"]
    k = h["ktc"]
    n = t1["n_phien"]
    if n:
        ghi(f"   KTC thuoc 1 (x, trung binh CA CUA SO = {_s(t1['x_cong_don'] / n, 3)} diem%/phien, n={n}): "
            f"{k['thuoc1']['dong']}")
        ghi(f"   KTC tho (r - ro, trung binh = {_s(t1['tho_cong_don'] / n, 3)} diem%/phien, n={n}): "
            f"{k['tho']['dong']}")
    if "thuoc2" in k:
        t2 = h["thuoc2"]
        n2 = t2["n_phien"]
        if n2:
            ghi(f"   KTC thuoc 2 (PB - duong that, CUNG bo khoi cho hai chuoi, trung binh = "
                f"{_s(t2['cong_don'] / n2, 3)} diem%/phien, n={n2}): {k['thuoc2']['dong']}")


def _in_tai_khoan(h: dict, ghi) -> None:
    n = h["lenh"]
    ghi(f"   lenh dong/mo/cho/huy/het han : {n['dong']}/{n['mo']}/{n['cho']}/{n['huy']}/{n['het_han']}   "
        f"nhan: {h['nhan']}")
    if h.get("cua_so_rieng"):
        ghi(f"   CUA SO RIENG (dac ta muc 7): tin hieu va phien tu {h['cua_so_rieng']} (ngay tin hieu dau tien co dong "
            f"ke_hoach); so voi duong that va ro CHI tren cua so nay; truoc do PB nay khong co ke hoach de theo")
    ghi(f"   lai/lo cong don      : {_s(h['cong_don'])} diem%   sut giam toi da = "
        f"{_s(h['sut_giam'], 2, False)}   so phien = {len(h['phien_dung'])}")
    if "b6" in h:
        b = h["b6"]
        cv = b["cho_vung"]
        ghi(f"   ke hoach B6 (tin hieu >= {b['tu']}): {b['ke_hoach_dong']} dong ke_hoach; phan quyet ap len lenh da qua "
            f"cong khac: {b['dat']}")
        ghi(f"   lenh gioi han CHO_VUNG: khop {cv['khop']}, het han {cv['het_han']}, con cho {cv['cho']}, huy {cv['huy']}; "
            f"khop o gia <= cat lo: {b['khop_duoi_cat_lo']}")
    _in_thuoc1(h["thuoc1"], ghi)
    a = h["alpha_lenh"]
    if a["alpha"] is None:
        ghi(f"   alpha tung lenh      : chua du (n={a['n']}; vs_benchmark, doi tuong KHAC hai thuoc)")
    else:
        ghi(f"   alpha tung lenh      : n={a['n']} alpha={_s(a['alpha'])} bo_qua={a['bo_qua']} "
            "(vs_benchmark, doi tuong KHAC hai thuoc)")
    if h["vni_thieu"] is not None:
        ghi(f"   do phu cong VN-INDEX : thieu {len(h['vni_thieu'])}/{h['n_phien_cua_so']} phien {h['vni_thieu']}")
    if h["rong_thieu"] is not None:
        ghi(f"   do phu cong DO RONG  : {len(h['rong_loai'])}/{h['n_phien_cua_so']} phien THIEU (loai khoi cua so "
            f"MOI tai khoan); ngay bi hoi ma thieu (cong CHAN, khong mo lenh): {h['rong_thieu']}")
    ghi(f"   lenh co ngay tin hieu o phien LOAI (khong vao tong nao): {h['lenh_o_phien_loai']}")
    c = h["chan"]
    ghi(f"   tin hieu bi cong chan : (tong/du diem mua) VN-INDEX {c['vni'][0]}/{c['vni'][1]}, "
        f"nghi sau lo {c['nghi_sau_lo'][0]}/{c['nghi_sau_lo'][1]}, do rong {c['do_rong'][0]}/{c['do_rong'][1]}")
    d = h["dem"]
    ghi(f"   thieu diem/nen       : {d['thieu_diem']}/{d['thieu_nen']} phien-ma   "
        f"thieu gia: {len(h['thieu_gia'])} lenh")
    bt = h["bao_toan"]
    ghi(f"   bao toan (8.1)       : {bt['da_kiem']} lenh kiem, {bt['dong_trong_cua_so']} dong tron cua so "
        f"(+ net_return_pct), {len(bt['vi_pham'])} VI PHAM")
    for v in bt["vi_pham"][:5]:
        ghi(f"      VI PHAM bao toan {v}")


def in_bang(b: dict, ghi=print) -> None:
    ghi("=" * 74)
    ghi("SAN DAU / BANG (BUOC 243, Lat 3b) -- GIA TRI DIEM + KTC kem nhan DO PHU DO DUOC")
    ghi("=" * 74)
    ghi("THAM DO -- khong bao gio len ban. Don vi: diem phan tram von (size_pct la % von ban dau).")
    ghi(f"Cua so ke toan : {b['tu_ngay']} .. {b['ngay_cuoi']}  ({len(b['phien'])} phien); "
        f"vi the mang sang tu so that, chep vao MOI tai khoan: {b['mang_sang']}")
    ghi(f"Phien LOAI (do rong van thieu, loai khoi cua so cua MOI tai khoan va khoi moi tong lenh co ngay tin "
        f"hieu o do): {len(b['phien_loai'])} {b['phien_loai']}")
    ghi(f"Nhan du lieu   : tin hieu < {sd.NGAY_TIEN_VE_TRUOC} = MO PHONG (loai khoi thong ke); "
        f"[{sd.NGAY_TIEN_VE_TRUOC}, khai_ngay) = DA NHIN; >= khai_ngay = CHUA NHIN (hai khoi, KHONG cong)")
    ghi(f"KTC            : bootstrap khoi vong CO CAP, khoi={sd.nhan_do_dai(sd.DO_DAI_KHOI)}, {sd.VONG_KTC} lan rut, hat {sd.HAT_KTC}; "
        f"n < {min(sd.LUOI_N)} phien thi KHONG in KTC; " + (
            "do phu doc tu docs/san-dau-do-phu.json" if b.get("co_do_phu")
            else "KHONG co docs/san-dau-do-phu.json -> khong in KTC nao"))
    ghi("")
    t = b["that"]
    ghi(f"[1] {t['ten'].upper()}  (cau hinh = tu_module; bo may HIEN HANH replay, KHONG phai ban sao so that)")
    _in_tai_khoan(t, ghi)
    _in_ktc(t, ghi)
    for i, p in enumerate(b["phuong_an"], 2):
        ghi("")
        ghi(f"[{i}] {p['ten']}  khai_ngay {p['khai_ngay']}")
        _in_tai_khoan(p, ghi)
        kl = p["khac_lenh"]
        ghi(f"   lenh KHAC duong that (ma, ngay tin hieu): chi o duong that {len(kl['chi_duong_that'])} "
            f"{kl['chi_duong_that']}; chi o {p['ten']} {len(kl['chi_phuong_an'])} {kl['chi_phuong_an']}")
        t2 = p["thuoc2"]
        ghi(f"   thuoc 2 (PB - duong that): trung binh/phien = {_s(t2['tb'], 3)} diem%  cong don = "
            f"{_s(t2['cong_don'])}   [{t2['n_phien']} phien cua cua so CHUNG]")
        for nhan in (sd.NHAN_DA_NHIN, sd.NHAN_CHUA_NHIN):
            k = p["khoi"][nhan]
            ghi(f"   khoi {nhan:9s}: {k['n_lenh']} lenh {k['lenh']}  lai/lo cong don = {_s(k['cong_don'])}")
            if k["n_lenh"]:
                _in_thuoc1(k["thuoc1"], ghi, "      ")
                ghi(f"      thuoc 2: trung binh/phien = {_s(k['thuoc2']['tb'], 3)}  "
                    f"cong don = {_s(k['thuoc2']['cong_don'])}")
        ghi("   (hai khoi tren: chi gia tri diem, KHONG in KTC)")
        _in_ktc(p, ghi)
    ro = b["ro"]
    ghi("")
    ghi(f"[{len(b['phuong_an']) + 2}] {ro['ten'].upper()}  ({ro['n_ma']} ma, luon dau tu 100%)")
    ghi(f"   phien: {len(ro['phien'])} (khong dung duoc: {len(ro['thieu'])} {ro['thieu']})")
    ghi(f"   lai/lo cong don = {_s(ro['cong_don'])} diem%   sut giam toi da = {_s(ro['sut_giam'], 2, False)}")
    ghi(f"   {GHI_CHU_RO_KHONG_CO_KTC}")


def ma_thoat_bang(b: dict) -> int:
    """0 nếu gác bảo toàn xanh ở mọi tài khoản và không lệnh nào thiếu giá; 1 nếu không."""
    if any(h["bao_toan"]["vi_pham"] or h["thieu_gia"] for h in [b["that"], *b["phuong_an"]]):
        return MA_KHAC
    return MA_BANG_NHAU


# ── dòng lệnh ─────────────────────────────────────────────────────────────────────────────────
def lenh_tuong_duong(a) -> int:
    ra = doc_so_tam(a.so_tam) if a.so_tam else keo_so_that()
    if ra is None:
        print("CHUA DOC DUOC -- kho ngoai chua cau hinh. Khong doan gi ca.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    lenh, qd, _ = ra
    ma_list = sorted({str(r["symbol"]) for r in qd if sd.ngay10(r["signal_date"]) >= a.tu_ngay})
    if not ma_list:
        print(f"CHUA DOC DUOC -- khong co quyet dinh nao tu {a.tu_ngay}.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    cuoi_qd = max(sd.ngay10(r["signal_date"]) for r in qd)
    if a.nguon_gia == "cache":
        gia = doc_gia_cache(ma_list)
        vni = doc_gia_cache(["VNINDEX"]).get("VNINDEX")
    else:
        gia = tai_gia_mang(ma_list, cuoi_qd)
        vni = tai_vni_mang(cuoi_qd)
    if not gia:
        print("CHUA DOC DUOC -- khong co chuoi gia nao.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    print(f"gia: {len(gia)}/{len(ma_list)} ma ({a.nguon_gia}); "
          f"VN-INDEX: {'co' if vni is not None else 'KHONG co'}; "
          f"quyet dinh toi {cuoi_qd}")
    b = so_tuong_duong(lenh, qd, gia, vni, tu_ngay=a.tu_ngay, den_ngay=a.den_ngay)
    in_bao_cao(b)
    return ma_thoat(b)


def lenh_bang(a) -> int:
    ra = doc_so_tam(a.so_tam) if a.so_tam else keo_so_that()
    if ra is None:
        print("CHUA DOC DUOC -- kho ngoai chua cau hinh. Khong doan gi ca.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    lenh, qd, ke_hoach = ra
    phuong_an = doc_so_phuong_an(a.so_phuong_an)
    mang = sd.vi_the_mang_sang(lenh, a.tu_ngay)
    ma_list = sorted({str(r["symbol"]) for r in qd if sd.ngay10(r["signal_date"]) >= a.tu_ngay}
                     | {str(m["symbol"]) for m in mang})
    if not ma_list:
        print(f"CHUA DOC DUOC -- khong co quyet dinh nao tu {a.tu_ngay}.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    cuoi_qd = max(sd.ngay10(r["signal_date"]) for r in qd)
    if a.nguon_gia == "cache":
        gia = doc_gia_cache(ma_list)
        vni = doc_gia_cache(["VNINDEX"]).get("VNINDEX")
    else:
        gia = tai_gia_mang(ma_list, cuoi_qd)
        vni = tai_vni_mang(cuoi_qd)
    # Độ rộng dựng từ CHÍNH khung giá của bản phát lại (người dùng 29/10/2026): có giá là có độ rộng. Tập mã
    # là tập có quyết định, KHÁC tập "mọi mã của thư mục cache" mà `do_rong.do_rong_mac_dinh` dùng.
    nguon_rong = f"dung tu {len(gia)} chuoi gia cua ban phat lai (KHAC tap ma cua do_rong_mac_dinh)"
    if not gia:
        print("CHUA DOC DUOC -- khong co chuoi gia nao.", file=sys.stderr)
        return MA_KHONG_DOC_DUOC
    cuoi_gia = max(sd.ngay10(df["time"].iloc[-1]) for df in gia.values())
    print(f"gia: {len(gia)}/{len(ma_list)} ma ({a.nguon_gia}), nen cuoi {cuoi_gia}; "
          f"VN-INDEX: {'co' if vni is not None else 'KHONG co'}; quyet dinh toi {cuoi_qd}; do rong: {nguon_rong}")
    if cuoi_gia < cuoi_qd:
        print(f"CANH BAO: gia dung truoc quyet dinh cuoi ({cuoi_gia} < {cuoi_qd}); quyet dinh sau do bi bo")
    # đường thật phát lại vs sổ THẬT: nói thẳng chỗ khác (lỗi 195/196 đã sửa ở BƯỚC 241, lịch sử sổ không viết lại)
    tt = so_tuong_duong(lenh, qd, gia, vni, tu_ngay=a.tu_ngay, den_ngay=a.den_ngay)
    print(f"duong that phat lai vs so THAT (12 cot): khop tung o {tt['khop_tung_o']}/{tt['lenh_thuc_trong_cua_so']}"
          f" lenh trong cua so, khac {tt['so_khoa_khac']} lenh -- xem `tuong-duong`")
    do_phu = doc_bang_do_phu(a.do_phu)
    if do_phu is None:
        print("CANH BAO: khong co bang do phu (docs/san-dau-do-phu.json) -> KHONG in KTC nao")
    b = dung_bang(lenh, qd, gia, vni, phuong_an, tu_ngay=a.tu_ngay, den_ngay=a.den_ngay, do_phu=do_phu,
                  ke_hoach=ke_hoach)
    in_bang(b)
    return ma_thoat_bang(b)


class KhongDocDuoc(Exception):
    """Thiếu đầu vào để dựng bảng (không quyết định, không giá): nói thiếu gì, KHÔNG đoán."""


def bang_cho_app(lenh: list[dict], qd: list[dict], ke_hoach: list[dict], *, tu_ngay: str = sd.NGAY_MO_CONG,
                 ghi=lambda *_: None) -> dict:
    """Bảng sân đấu cho tab "🏟️ Sân đấu" của app (BƯỚC 257; đặc tả mục 10.1 và quyết định 4d): CÙNG `dung_bang` với
    lệnh `bang` — `tools/san_dau.py` là bản chuẩn để tái lập, app chỉ tính lại TRONG BỘ NHỚ khi người dùng bấm nút.
    Đầu vào là các dòng đã đọc từ Sheets (`lenh` = tab trades, `qd` = tab decisions ĐỦ CỘT, `ke_hoach` = tab
    ke_hoach); giá tải THẲNG (không ghi cache, không ghi file). Trả `{bang, cuoi_gia, cuoi_qd, ma_thieu_gia,
    ghi_chu}`; thiếu đầu vào thì `KhongDocDuoc`."""
    phuong_an = doc_so_phuong_an()
    mang = sd.vi_the_mang_sang(lenh, tu_ngay)
    ma_list = sorted({str(r["symbol"]) for r in qd if sd.ngay10(r["signal_date"]) >= tu_ngay}
                     | {str(m["symbol"]) for m in mang})
    if not ma_list:
        raise KhongDocDuoc(f"không có quyết định nào từ {tu_ngay}")
    cuoi_qd = max(sd.ngay10(r["signal_date"]) for r in qd)
    thong_bao: list = []
    gia = tai_gia_mang(ma_list, cuoi_qd, ghi=lambda s: thong_bao.append(str(s).strip()))
    if not gia:
        raise KhongDocDuoc("không tải được chuỗi giá nào")
    vni = tai_vni_mang(cuoi_qd)
    cuoi_gia = max(sd.ngay10(df["time"].iloc[-1]) for df in gia.values())
    do_phu = doc_bang_do_phu()
    b = dung_bang(lenh, qd, gia, vni, phuong_an, tu_ngay=tu_ngay, do_phu=do_phu, ke_hoach=ke_hoach)
    # Chữ CÓ DẤU vì chỉ tab đọc các dòng này (BƯỚC 323); hai bản dòng lệnh ở `lenh_bang` giữ ASCII (test đọc chúng).
    ghi_chu = [f"giá: {len(gia)}/{len(ma_list)} mã, nến cuối {cuoi_gia}; quyết định tới {cuoi_qd}; "
               f"VN-INDEX: {'có' if vni is not None else 'KHÔNG có'}"]
    if cuoi_gia < cuoi_qd:
        ghi_chu.append(f"giá dừng trước quyết định cuối ({cuoi_gia} < {cuoi_qd}); quyết định sau đó bị bỏ")
    if do_phu is None:
        ghi_chu.append("không có bảng độ phủ (docs/san-dau-do-phu.json) → không in KTC nào")
    return {"bang": b, "cuoi_gia": cuoi_gia, "cuoi_qd": cuoi_qd,
            "ma_thieu_gia": sorted(set(ma_list) - set(gia)), "ghi_chu": ghi_chu + thong_bao}


def in_bang_do_phu(bang: dict, ghi=print) -> None:
    """Bảng độ phủ dạng đọc được: cấu hình khoá, mỗi n, ba dạng; rồi các ứng viên đã thử, lượt kiểm lại và căng thẳng."""
    ts = bang["tham_so"]
    ghi(f"DO PHU KTC danh nghia {100 - 2 * (100 - sd.PHAN_VI_KTC[1]):.0f} phan tram: {ts['so_lan_lap']} lan lap/o, "
        f"{ts['vong_bootstrap']} lan rut bootstrap, hat {ts['hat']}; sai so Monte Carlo toi da "
        f"{100 * bang['sai_so_monte_carlo_toi_da']:.2f} diem phan tram")
    ck = bang.get("cau_hinh_khoa") or {}
    ghi(f"CAU HINH KHOA (BUOC {ck.get('buoc')}): {ck.get('phuong_phap')}, khoi = {ck.get('nhan')}, {ck.get('vong')} lan rut, "
        f"hat {ck.get('hat_bootstrap')}, phan vi {ck.get('phan_vi')}")
    ghi(f"{'khoi':>4} {'n':>5} " + " ".join(f"{d:>10}" for d in sd.DANG_KTC))
    for ld, theo_n in bang["do_phu"].items():
        for n, o in theo_n.items():
            cac = " ".join("        --" if o[d] is None else f"{100 * o[d]:9.1f}%" for d in sd.DANG_KTC)
            thap = [d for d in sd.DANG_KTC if o[d] is None or o[d] < sd.NGUONG_DO_PHU]
            ghi(f"{ld:>4} {n:>5} {cac}" + (f"   DUOI {100 * sd.NGUONG_DO_PHU:.0f}%: " + ", ".join(thap) if thap else ""))
    for m in bang.get("ung_vien_da_thu") or []:
        o_dat = sum(1 for theo_n in m["do_phu"].values() for p in theo_n.values() if sd.o_dat(p))
        ghi(f"ung vien {m['nhan']:>4}: {o_dat}/{len(sd.LUOI_N) * len(sd.DANG_KTC)} o dat -> " + ("DAT, CHOT" if m["dat"] else "khong dat"))
    for ten, tb in (bang.get("kiem_lai") or {}).items():
        tat_ca = [p for t in tb.values() for p in t.values()]
        ghi(f"kiem lai {ten}: nho nhat {100 * min(tat_ca):.2f}%  ({'ca 9 o >= 90%' if all(sd.o_dat(p) for p in tat_ca) else 'CO O DUOI 90%'})")
    cg = bang.get("cang_thang") or {}
    if cg:
        tat_ca = [p for t in cg["do_phu"].values() for tt in t.values() for p in tt.values()]
        ghi(f"cang thang phi={cg['phi']}: nho nhat {100 * min(tat_ca):.2f}%, {sum(1 for p in tat_ca if p < sd.NGUONG_DO_PHU)} o duoi 90% (bao cao, khong de chon)")


def in_ung_vien(nhan: str, bang: dict, dat: bool, ghi=print) -> None:
    """Một ứng viên của `do-phu --chon`: mỗi n một dòng ba dạng ('--' = không xác định ở n ấy), rồi ĐẠT / KHÔNG."""
    for n, o in bang.items():
        cac = " ".join("       -- " if o[d] is None else f"{100 * o[d]:8.2f}%" for d in sd.DANG_KTC)
        ghi(f"  {nhan:>4} n={n:>4}  " + cac)
    ghi(f"  => {nhan}: " + ("DAT (ca 9 o >= " + f"{100 * sd.NGUONG_DO_PHU:.0f}%)" if dat else "KHONG DAT"))


def lenh_chon_ung_vien(a) -> int:
    """BƯỚC 248: chạy ứng viên THEO THỨ TỰ khai (đặc tả 8.4b), dừng ở ứng viên đầu tiên đạt; KHÔNG ghi file."""
    sinh = (lambda n, k, h: sd.sinh_chuoi_do_phu(n, k, h, phi=a.phi))
    print(f"CHON UNG VIEN KTC: mo hinh moi (GARCH-t), phi={a.phi}, {a.so_lan} lan lap/o, hat {a.hat}, "
          f"{sd.VONG_KTC} lan rut bootstrap; thu tu {[sd.nhan_do_dai(u) for u in sd.UNG_VIEN_KTC]}")
    print(f"{'':>9}{'n':>4}  " + " ".join(f"{d:>9}" for d in sd.DANG_KTC))
    uv = None
    if a.cau_hinh:
        uv = [int(t[1:]) if t[:1] == "L" and t[1:].isdigit() else t for t in a.cau_hinh.split(",")]
        print(f"CHI cac cau hinh {a.cau_hinh} (kiem lai / can thang cua cau hinh da chot, KHONG de chon)")
    kq = sd.chon_ung_vien(ung_vien=uv, so_lan=a.so_lan, hat=a.hat, sinh=sinh, ghi=in_ung_vien)
    print(f"CHOT: {kq['chot']}" if kq["chot"] else "KHONG UNG VIEN NAO DAT -- dung, khong doi mac dinh nao, hoi nguoi dung (DO 34 (d)).")
    return MA_BANG_NHAU if kq["chot"] else MA_KHAC


def lenh_do_phu(a) -> int:
    import json
    if a.chon:
        return lenh_chon_ung_vien(a)
    bang = sd.do_phu_day_du(so_lan=a.so_lan)
    if bang is None:
        print("KHONG UNG VIEN NAO DAT -- dung, khong doi mac dinh nao, hoi nguoi dung (DO 34 (d)).")
        return MA_KHAC
    if a.json:
        print(json.dumps(bang, indent=2, ensure_ascii=False))
        return MA_BANG_NHAU
    in_bang_do_phu(bang)
    if a.kiem:
        da = json.loads(Path(a.duong or SO_DO_PHU).read_text(encoding="utf-8"))
        if da == json.loads(json.dumps(bang)):
            print(f"KHOP: {a.duong or SO_DO_PHU} bang ket qua do lai.")
            return MA_BANG_NHAU
        print(f"KHAC: {a.duong or SO_DO_PHU} khong bang ket qua do lai -- chay lai `do-phu --json` va commit.")
        return MA_KHAC
    return MA_BANG_NHAU


#: Các cỡ tài khoản ngẫu nhiên (số phiên giữ, xác suất vào mỗi phiên, tỷ trọng vốn mỗi vị thế): cỡ CHÍNH trước, rồi
#: năm cỡ để thử độ bền của kết luận "tự tương quan ≈ 0". e trung bình ~0,56 ở cỡ chính (như sổ ghi trong CLAUDE.md).
CO_TAI_KHOAN_NGAU_NHIEN = ((20, 0.30, 0.10), (10, 0.50, 0.10), (40, 0.15, 0.10), (20, 0.30, 0.05),
                           (20, 0.10, 0.10), (60, 0.10, 0.10))
HAT_KIEM_MO_HINH = 20261030


def doc_gia_dong_cache(thu_muc: str | None) -> tuple:
    """(khung giá đóng cửa phiên × mã, thư mục) của 71 mã của `vn100_symbols.CUSTOM_WATCHLIST_SYMBOLS` trong thư
    mục cache (CHỈ ĐỌC). Mặc định `VIBE_CACHE_DIR`; thiếu cả hai thì NỔ, không đoán."""
    import pandas as pd
    import vn100_symbols
    thu_muc = thu_muc or os.environ.get("VIBE_CACHE_DIR")
    if not thu_muc or not Path(thu_muc).is_dir():
        raise FileNotFoundError(f"khong co thu muc cache: {thu_muc!r} (dat --cache hay VIBE_CACHE_DIR)")
    cot = {}
    for ma in dict.fromkeys(vn100_symbols.CUSTOM_WATCHLIST_SYMBOLS):
        p = Path(thu_muc) / f"{ma}.csv"
        if p.exists():
            d = pd.read_csv(p, usecols=["time", "close"])
            d["time"] = d["time"].astype(str).str[:10]
            cot[ma] = d.set_index("time")["close"].astype(float)
    return pd.DataFrame(cot).sort_index(), thu_muc


def hop_garch(chuoi: list) -> tuple:
    """Hợp lý cực đại GARCH(1,1) đuôi t CHUNG cho nhiều chuỗi (mỗi chuỗi chia độ lệch chuẩn của nó; phương sai mục
    tiêu ω = 1 − α − β). Chỉ numpy: tìm kiếm mẫu (pattern search) quanh (α, β, ν), bước co dần. Trả (α, β, ν)."""
    import math
    import numpy as np
    y = np.array([np.asarray(c, float) / np.std(c) for c in chuoi])

    def nll(par):
        a, b, nu = par
        if not (0 < a < 1 and 0 <= b < 1 and a + b < 0.999 and 2.2 < nu < 60):
            return 1e18
        s = math.sqrt((nu - 2) / nu)
        h = np.ones(y.shape[0])
        tong = 0.0
        for t in range(1, y.shape[1]):
            h = (1 - a - b) + a * y[:, t - 1] ** 2 + b * h
            z = y[:, t] / np.sqrt(h) / s
            tong += float((math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2) - 0.5 * math.log(nu * math.pi)
                           - (nu + 1) / 2 * np.log1p(z * z / nu) - math.log(s) - 0.5 * np.log(h)).sum())
        return -tong

    x = [0.08, 0.88, 6.0]
    buoc = [0.04, 0.04, 2.0]
    f = nll(x)
    while max(buoc[0], buoc[1]) > 1e-3:
        tot_hon = False
        for k in range(3):
            for dau in (1, -1):
                thu = list(x)
                thu[k] += dau * buoc[k]
                ft = nll(thu)
                if ft < f:
                    x, f, tot_hon = thu, ft, True
        if not tot_hon:
            buoc = [v / 2 for v in buoc]
    return tuple(float(v) for v in x)


def lenh_kiem_mo_hinh(a) -> int:
    """BƯỚC 248, việc 1: mô hình sinh của `do-phu` có tái tạo được cấu trúc phụ thuộc của chuỗi THẬT không? Chỉ
    thống kê MÔ TẢ trên giá đóng cửa của cache (rổ đều, từng mã, tài khoản vào lệnh NGẪU NHIÊN trừ e×rổ); KHÔNG
    dùng lệnh, lãi hay đường vốn nào của sổ thật, KHÔNG so chiến lược nào với chiến lược nào."""
    import numpy as np
    gia, thu_muc = doc_gia_dong_cache(a.cache)
    bam = None
    try:
        import do25_ke_hoach_vao_lenh as d25
        bam = d25.bam_thu_muc(thu_muc)
    except Exception as e:  # noqa: BLE001 — băm chỉ để in; thiếu thì nói thiếu
        print(f"(khong bam duoc cache: {e})")
    print(f"cache {thu_muc}" + (f" sha256 {bam['sha256']} ({bam['so_file']} tep)" if bam else ""))
    print(f"gia: {gia.shape[1]} ma, {gia.shape[0]} phien, {gia.index[0]} .. {gia.index[-1]}")
    v = gia.values
    loi = gia.pct_change(fill_method=None) * 100.0
    ro = loi.mean(axis=1, skipna=True).values
    mo_ta = sd.mo_ta_chuoi(ro[1:])
    print(f"(a) RO DEU: ACF {mo_ta['acf']} | ACF|r| {mo_ta['acf_tuyet_doi']} | kurt thua {mo_ta['kurt_thua']}")
    print(f"    nguong nhieu 2/sqrt(n) = {2 / np.sqrt(len(ro) - 1):.3f}, n = {len(ro) - 1}")
    tung_ma = [loi[m].dropna().values for m in gia.columns if loi[m].notna().sum() >= 300]
    ac = np.median([sd.acf_mau(y) for y in tung_ma], axis=0)
    aa = np.median([sd.acf_mau(np.abs(y)) for y in tung_ma], axis=0)
    print(f"(b) TUNG MA ({len(tung_ma)} ma, trung vi): ACF { {str(k): round(float(ac[k - 1]), 3) for k in sd.TRE_IN} }")
    print(f"    ACF|r| { {str(k): round(float(aa[k - 1]), 3) for k in sd.TRE_IN} } | kurt thua trung vi "
          f"{np.median([sd.kurt_thua(y) for y in tung_ma]):.2f}")
    rng = np.random.default_rng(HAT_KIEM_MO_HINH)
    giu_chinh = None
    for (h, q, w) in CO_TAI_KHOAN_NGAU_NHIEN:
        xs, es = [], []
        for _ in range(a.so_tk):
            x, e = sd.tai_khoan_ngau_nhien(v, ro, rng, so_phien_giu=h, xac_suat_vao=q, ty_trong=w)
            xs.append(x[len(x) // 10:])
            es.append(float(e[len(e) // 10:].mean()))
        xs = np.array(xs)
        m = sd.mo_ta_chuoi(xs)
        print(f"(c) TAI KHOAN NGAU NHIEN giu={h} vao={q} w={w} ({a.so_tk} ban, e tb {np.mean(es):.2f}, n={m['n']}): "
              f"ACF {m['acf']} | ACF|x| {m['acf_tuyet_doi']} | he so PS {m['he_so_phuong_sai']} | kurt {m['kurt_thua']}")
        if giu_chinh is None:
            giu_chinh = xs
    ch = np.array([np.corrcoef(giu_chinh[i], giu_chinh[i + 1])[0, 1] for i in range(0, len(giu_chinh) - 1, 2)])
    print(f"    tuong quan hai tai khoan ngau nhien DOC LAP (co chinh): tb {ch.mean():.3f} [{ch.min():.3f} ; {ch.max():.3f}] "
          f"(thanh phan chung cua mo hinh = {sd.TY_TRONG_CHUNG} la gia dinh KHONG do duoc o day)")
    if a.hop_garch:
        alpha, beta, nu = hop_garch([x for x in giu_chinh[:30]])
        print(f"    GARCH(1,1)-t chung 30 ban: alpha {alpha:.3f} beta {beta:.3f} nu {nu:.2f} "
              f"(hang so: {sd.GARCH_ALPHA} {sd.GARCH_BETA} {sd.GARCH_NU})")
    for n_ in (252, 1000):
        for ten, sinh in (("MO HINH CU (BUOC 243)", lambda n, k: sd.sinh_chuoi_mo_hinh_cu(n, k)),
                          ("MO HINH MOI (BUOC 248)", lambda n, k: sd.sinh_chuoi_do_phu(n, k)),
                          (f"CANG THANG phi={sd.PHI_CANG_THANG}", lambda n, k: sd.sinh_chuoi_do_phu(n, k, phi=sd.PHI_CANG_THANG))):
            x, y, tho = sinh(n_, a.so_mo_hinh)
            for dang, m in (("mot_chuoi", x), ("tho", tho), ("cap", x - y)):
                mt = sd.mo_ta_chuoi(m[:a.so_tk])
                print(f"(d) {ten} n={n_} {dang}: ACF {mt['acf']} | ACF|x| {mt['acf_tuyet_doi']} | he so PS "
                      f"{mt['he_so_phuong_sai']} | kurt {mt['kurt_thua']}")
    return MA_BANG_NHAU


def dung_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    con = ap.add_subparsers(dest="lenh", required=True)
    km = con.add_parser("kiem-mo-hinh", help="BƯỚC 248: mô hình sinh của do-phu có khớp chuỗi thật không (chỉ MÔ TẢ)")
    km.add_argument("--cache", default=None, help="thư mục cache giá (mặc định VIBE_CACHE_DIR)")
    km.add_argument("--so-tk", type=int, default=100, help="số tài khoản ngẫu nhiên mỗi cỡ / số chuỗi mô hình đem mô tả")
    km.add_argument("--so-mo-hinh", type=int, default=2000, help="số chuỗi sinh mỗi mô hình")
    km.add_argument("--hop-garch", action="store_true", help="hợp GARCH-t chung (numpy, ~1 phút)")
    km.set_defaults(ham=lenh_kiem_mo_hinh)
    bg = con.add_parser("bang", help="bảng sân đấu: giá trị điểm, chưa có KTC (BƯỚC 242)")
    bg.add_argument("--tu-ngay", default=sd.NGAY_MO_CONG, help="ngày bắt đầu cửa sổ (mặc định NGAY_MO_CONG)")
    bg.add_argument("--den-ngay", default=None, help="ngày cuối (mặc định: ngày cuối của giá)")
    bg.add_argument("--so-tam", default=None, help="DB tạm đã kéo sẵn (mở chỉ đọc); không có thì kéo từ Sheets")
    bg.add_argument("--nguon-gia", choices=("cache", "mang"), default="cache")
    bg.add_argument("--so-phuong-an", default=None, help="đường tới sổ phương án (mặc định docs/phuong-an-bong.json)")
    bg.add_argument("--do-phu", default=None, help="đường tới bảng độ phủ (mặc định docs/san-dau-do-phu.json)")
    bg.set_defaults(ham=lenh_bang)
    dp = con.add_parser("do-phu", help="đo độ phủ của KTC (BƯỚC 243); in JSON hoặc so với file đã commit")
    dp.add_argument("--json", action="store_true", help="in nội dung docs/san-dau-do-phu.json ra stdout (không ghi file)")
    dp.add_argument("--kiem", action="store_true", help="đo lại và SO với file đã commit; mã thoát 0 khi bằng nhau")
    dp.add_argument("--duong", default=None, help="file để --kiem so (mặc định docs/san-dau-do-phu.json)")
    dp.add_argument("--so-lan", type=int, default=sd.SO_LAN_LAP_DO_PHU,
                    help="số lần lặp mỗi ô (mặc định theo đặc tả; đổi chỉ để thử máy)")
    dp.add_argument("--chon", action="store_true",
                    help="BƯỚC 248: chạy ứng viên theo thứ tự mục 8.4b, dừng ở ứng viên đầu tiên đạt (mô hình mới)")
    dp.add_argument("--hat", type=int, default=sd.HAT_DO_PHU, help="hạt giống mô phỏng của --chon (chọn: 0; kiểm lại: 1, 2)")
    dp.add_argument("--cau-hinh", default=None, help="chỉ các nhãn này (vd PW hay L10,PW); để KIỂM LẠI, không để chọn")
    dp.add_argument("--phi", type=float, default=0.0, help="tự hồi quy bậc 1 của mô hình (chọn: 0; căng thẳng: 0,15)")
    dp.set_defaults(ham=lenh_do_phu)
    td = con.add_parser("tuong-duong", help="Tầng B: phát lại sổ thật, so từng ô")
    td.add_argument("--tu-ngay", default=sd.NGAY_MO_CONG, help="ngày bắt đầu của cửa sổ (mặc định NGAY_MO_CONG)")
    td.add_argument("--den-ngay", default=None, help="ngày cuối (mặc định: ngày cuối của giá)")
    td.add_argument("--so-tam", default=None, help="DB tạm đã kéo sẵn (mở chỉ đọc); không có thì kéo từ Sheets")
    td.add_argument("--nguon-gia", choices=("cache", "mang"), default="cache")
    td.set_defaults(ham=lenh_tuong_duong)
    return ap


def main(argv=None) -> int:
    a = dung_parser().parse_args(argv)
    return a.ham(a)


if __name__ == "__main__":
    sys.exit(main())
