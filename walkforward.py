"""Walk-forward THẬT — chọn tham số trên một khoảng, đo trên khoảng KHÁC.

VÌ SAO CÓ FILE NÀY
──────────────────
`walkforward_vn100.py` không còn làm walk-forward (đo 19/08/2026): nó chạy
`run_simulation` MỘT lần trên toàn khoảng rồi lọc `exit_date` để gọi là OOS,
ngưỡng 50,0 nhập sẵn thay vì chọn trên in-sample, và mốc chia là
`datetime.now() - 182 ngày`.

Bản ở `git show 025507c` có cấu trúc đúng — chọn trên IS, đo trên OOS —
nhưng vẫn lấy **6 tháng gần nhất** làm OOS. Đó là trái bất biến 8: hàng
trăm vòng loop đã chạy trên toàn bộ cache kéo tới hôm nay, nên giai đoạn
gần nhất là giai đoạn **đã bị nhìn nhiều nhất**.

CÁCH CHIA Ở ĐÂY
───────────────
Không chia theo ngày lịch. Chia theo **dữ liệu nào đã tồn tại khi các vòng
tối ưu chạy**.

`docs/moc_du_lieu_sach.json` ghi, với mỗi mã, ngày bắt đầu của cache TRƯỚC
khi `extend_history` chạy ngày 20/08/2026. Mọi phiên trước mốc đó là dữ
liệu **không tồn tại** lúc ấy — nên không vòng tối ưu nào *có thể* đã nhìn
thấy nó.

    OOS (đo)          = phiên <  mốc     ← chưa thể đã nhìn
    IS  (chọn ngưỡng) = phiên >= mốc     ← vùng đã bị nhìn

Đây là vùng kiểm định duy nhất trong dự án mà tính "chưa nhìn" **chứng minh
được**, thay vì giả định. Đo được: 25.219/80.939 phiên = 31,2%, trên 33/71
mã — 34 mã còn lại đã có dữ liệu từ 2021-10 nên không đóng góp gì.

LUẬT CHỌN NGƯỠNG — NÊU TRƯỚC, KHÔNG CHỌN SAU
Chỉ ngưỡng đạt tối thiểu `TOI_THIEU_LENH` lệnh trên IS mới đủ tư cách;
trong số đó lấy kỳ vọng cao nhất. Không có luật nêu trước thì "chọn trên
in-sample" chỉ là cực đại của N lần thử dưới một cái tên khác (bất biến 7).

CÁI NÀY KHÔNG LÀM
Nó không hứa tìm ra lợi thế. Nó chỉ làm cho câu trả lời — dù là "không có
lợi thế" — trở thành một câu trả lời đo được.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent
FILE_MOC = GOC / "docs" / "moc_du_lieu_sach.json"

#: Số lệnh tối thiểu trên IS để một ngưỡng đủ tư cách được chọn.
#: Với σ ≈ 7%/lệnh, dưới ngưỡng này thì kỳ vọng chỉ là nhiễu.
TOI_THIEU_LENH = 30

#: Dải ngưỡng quét trên IS.
DAI_NGUONG = [45.0, 48.0, 50.0, 52.0, 55.0, 58.0, 62.0]


def nap_moc_sach(duong_dan: Path | str = FILE_MOC) -> dict[str, str]:
    """{mã: ngày} — mọi phiên TRƯỚC ngày này là dữ liệu chưa thể đã nhìn."""
    d = json.loads(Path(duong_dan).read_text(encoding="utf-8"))
    return dict(d.get("moc_theo_ma", {}))


def chia_vung(df: pd.DataFrame, moc: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Cắt một mã thành (OOS, IS). Hai vùng KHÔNG giao nhau, hợp lại đủ.

    So trên 10 ký tự đầu vì `backtest/cache/` từng có hai định dạng cột
    `time` trong cùng một thư mục.
    """
    if df is None or "time" not in getattr(df, "columns", []):
        rong = pd.DataFrame(columns=getattr(df, "columns", []))
        return rong, df
    ngay = df["time"].astype(str).str.slice(0, 10)
    truoc = ngay < str(moc)[:10]
    return df[truoc], df[~truoc]


def chon_nguong(ket_qua_is: list[dict],
                toi_thieu_lenh: int = TOI_THIEU_LENH) -> float | None:
    """Chọn ngưỡng trên kết quả IS theo luật đã nêu trước.

    Trả None khi không ngưỡng nào đủ mẫu — im lặng chọn đại một dòng 4 lệnh
    lãi 9,9% là đúng thứ bất biến 7 cấm.
    """
    du_tu_cach = [r for r in ket_qua_is
                  if int(r.get("so_lenh", 0)) >= toi_thieu_lenh]
    if not du_tu_cach:
        return None
    tot = max(du_tu_cach, key=lambda r: float(r.get("ky_vong", float("-inf"))))
    return float(tot["nguong"])


# ── Chạy mô phỏng ────────────────────────────────────────────────────
CHE_DO_HOC = ("tat", "co_san", "tich_luy")


def _dung_bo_nho(che_do: str, duong_bo_nho: str | None):
    """Dựng bộ nhớ post-mortem RIÊNG cho một lượt. Trả về engine.

    Ba chế độ, ba câu hỏi khác nhau:

    `tat`      — không bộ nhớ, engine RỖNG hẳn. Mặc định, và là mốc để so.
    `co_san`   — nạp bộ nhớ hiện có (44 mẫu từ lệnh thật), CHỈ ĐỌC: dùng để
                 chấm điểm nhưng không ghi thêm mẫu nào. Trả lời "bộ nhớ
                 ĐANG CÓ giúp gì không".
    `tich_luy` — bắt đầu RỖNG, lớn dần trong chính lượt này. Trả lời "việc
                 TÍCH LUỸ giúp gì không" — câu trước đây không đo được.

    Hai chế độ sau phải TÁCH BẠCH. Bản đầu của hàm này để `co_san` vừa nạp
    44 mẫu vừa tích luỹ tiếp — chạy thử thấy nó học thêm 52 mẫu trong một
    lượt. Khi đó nó đo một hiệu ứng GỘP và không quy được cho bên nào.

    Mỗi lượt một engine mới. Không làm thế thì bảy lượt dò ngưỡng dùng chung
    `_ENGINE_CACHE` và lượt sau khởi động với bộ nhớ do lượt trước bồi vào —
    bảy lượt không độc lập, mà chọn lượt tốt nhất trong đó là bất biến 7.

    `co_san` chạy trên BẢN SAO chứ không trỏ thẳng vào `sl_pattern_memory.json`.
    Hôm nay không có đường nào ghi ngược vào file thật, nhưng dự án này đã một
    lần ghi đè sổ thật bằng kết quả backtest — bản sao là một dòng lệnh, còn
    hậu quả của lần sau thì không.
    """
    import os
    import shutil
    import tempfile

    from paper_runner import _xoa_cache_phan_tich
    from post_mortem_learning import MEMORY_FILE, dat_lai_engine

    if che_do not in CHE_DO_HOC:
        raise ValueError(f"che_do_hoc phải là một trong {CHE_DO_HOC}, "
                         f"nhận {che_do!r}")

    if che_do == "tat":
        # Trỏ vào một đường dẫn KHÔNG tồn tại để engine rỗng thật, thay vì
        # nạp 44 mẫu rồi để đó. Engine tắt thì các mẫu đó vô hại, nhưng
        # "vô hại vì có một công tắc đang tắt" yếu hơn "không có gì để dùng".
        fd, trong = tempfile.mkstemp(suffix=".json", prefix="wf_bo_nho_tat_")
        os.close(fd)
        os.remove(trong)
        may = dat_lai_engine(trong, enabled=False)
    elif che_do == "co_san":
        # Bản sao + chi_doc là hai lớp cho cùng một việc. `chi_doc` chặn ghi
        # ở engine; bản sao chặn ở tầng file, phòng khi có đường ghi khác
        # xuất hiện sau này. Dự án này đã một lần ghi đè sổ thật bằng kết
        # quả backtest — hai lớp cho một file 44 dòng là rẻ.
        fd, ban_sao = tempfile.mkstemp(suffix=".json", prefix="wf_bo_nho_")
        os.close(fd)
        if os.path.exists(MEMORY_FILE):
            shutil.copyfile(MEMORY_FILE, ban_sao)
        else:
            os.remove(ban_sao)
        may = dat_lai_engine(ban_sao, enabled=True, chi_doc=True)
    else:
        if not duong_bo_nho:
            raise ValueError("che_do_hoc='tich_luy' cần duong_bo_nho")
        if os.path.exists(duong_bo_nho):
            os.remove(duong_bo_nho)          # lượt này bắt đầu từ số không
        may = dat_lai_engine(duong_bo_nho, enabled=True)

    # Xoá cache CHỈ khi bộ nhớ bật. Bật thì mỗi lượt một engine riêng nên
    # các mục cũ không bao giờ dùng lại được — giữ chúng chỉ tốn RAM.
    #
    # Tắt thì NGƯỢC LẠI: điểm là hàm thuần của lát cắt, bảy lượt dò ngưỡng
    # chấm đúng những lát cắt giống nhau, và dùng chung cache là đúng chứ
    # không phải may. Xoá vô điều kiện làm mỗi lượt chấm lại từ đầu —
    # `che_do_hoc="tat"` đi từ 8,1 lên 27,7 phút.
    #
    # Tính đúng đắn không dựa vào việc xoá: dấu vân đã phân biệt các engine.
    # Xoá chỉ là dọn RAM.
    if may.enabled:
        _xoa_cache_phan_tich()
    return may


def diem_ghe(n: int, min_history: int, stride: int,
             do_tre_khop: int | None = None) -> list[tuple[int, bool]]:
    """Các phiên được ghé trong MỘT mã. Trả `[(chỉ số hàng, chỉ-khớp)]`.

    VÌ SAO CÓ HÀM NÀY — ĐO 2, hợp đồng ký 09/09/2026
    ─────────────────────────────────────────────────
    `run_session` làm ba việc: **KHỚP** lệnh chờ · **CHẤM** vị thế đang mở
    · **RA QUYẾT ĐỊNH** mở lệnh mới. Chỉ hai việc sau gọi `_analyze`, và
    đó là toàn bộ chi phí của một phiên.

    `stride` sinh ra để thưa hoá phần ĐẮT — mẫu chồng lấn. Nhưng nó thưa
    hoá luôn phần RẺ, nên lệnh sinh ở phiên `t` khớp ở phiên **được ghé kế
    tiếp**, tức `t + stride`. Đo trên sổ thật: 43/43 lệnh mô phỏng đúng
    T+2, còn đường chạy thật khớp T+1. Độ trễ khớp bị dính vào `stride`
    như một tác dụng phụ không ai chọn.

    Hàm này tách hai thứ đó: ghé thêm phiên để KHỚP, **không** ghé thêm để
    chấm hay để quyết định.

    ```
    hom nay  (stride=2)   ghe: t, t+2, t+4 ...   ca ba viec cung luc
    do_tre=1              ghe: t, t+1, t+2 ...   KHOP moi phien
                          cham/quyet dinh van chi o t, t+2, t+4 ...
    ```

    BA ĐIỀU KIỆN ĐÃ KÝ, khoá bởi `tests/test_do_tre_khop.py`:

    1. `do_tre_khop=None` cho lịch **y hệt hôm nay** — không thêm phiên
       nào. Hỏng điều kiện này thì DỪNG: một mặc định làm đổi số cũ nghĩa
       là phép tách đã kéo theo thứ khác.
    2. tập phiên được CHẤM không đổi, với MỌI `do_tre_khop`.
    3. tập phiên RA QUYẾT ĐỊNH không đổi, như trên.

    `None` được hiểu là **bằng `stride`** — đó đúng là cấu hình hôm nay,
    viết tường minh ra thay vì để nó là một sự trùng hợp ngầm.

    HỆ QUẢ CƠ HỌC, nêu trước khi chạy: lệnh vào ở `t+1` thay vì `t+2`
    trong khi lưới chấm đứng yên, nên khoảng từ lúc vào tới lần chấm đầu
    tiên co từ 2 phiên xuống 1. Đó là hệ quả xuôi dòng của chính biến đang
    đo, không phải một biến độc lập được đổi cùng lúc.
    """
    k = stride if do_tre_khop is None else int(do_tre_khop)
    if k < 1:
        raise ValueError(
            f"do_tre_khop phải >= 1, nhận {do_tre_khop!r}. Độ trễ 0 nghĩa là "
            f"khớp ngay trong phiên tín hiệu — đó là nhìn trộm tương lai "
            f"(bất biến 1), không phải một cấu hình.")

    luoi = list(range(min_history, n, stride))
    tap_luoi = set(luoi)
    chi_khop = {t + k for t in luoi if t + k < n} - tap_luoi
    return sorted([(t, False) for t in luoi] + [(t, True) for t in chi_khop])


def lich_theo_ngay(du_lieu: dict, min_history: int, stride: int,
                   do_tre_khop: int | None = None
                   ) -> list[tuple[str, str, int, bool]]:
    """Lịch chạy gộp mọi mã, xếp theo NGÀY.

    Trả `[(ngày, mã, chỉ số hàng, chỉ-khớp)]`. Phần tử thứ tư do
    `diem_ghe()` quyết định — xem docstring ở đó. Với `do_tre_khop=None`
    (mặc định) nó **luôn** là `False`, tức lịch y hệt trước khi ĐO 2 tồn
    tại.

    BẤT BIẾN: hàm này chỉ đổi THỨ TỰ, không đổi TẬP phiên được chấm. Đổi
    tập phiên là đổi dữ liệu đầu vào chứ không phải đổi cách chạy, và hai
    chế độ khi đó không còn so được với nhau. Khoá bởi
    `tests/test_walkforward_theo_ngay.py`.

    Khoá phụ là mã, nên cùng một `du_lieu` luôn cho cùng một lịch — bất
    biến 2. Không có khoá phụ thì thứ tự trong một ngày phụ thuộc thứ tự
    duyệt dict, và hai lượt chạy có thể ra hai kết quả khác nhau khi trần
    vốn chạm đúng ngày đó.
    """
    return sorted(
        (str(df["time"].iloc[t])[:10], sym, t, chi_khop)
        for sym, df in du_lieu.items()
        for t, chi_khop in diem_ghe(len(df), min_history, stride,
                                    do_tre_khop))


def _chay_mot_phien(so, sym: str, df, t: int, nguong: float,
                    chi_khop: bool = False, cau_hinh=None) -> None:
    """Chấm một phiên cho một mã. Tách ra để hai chế độ dùng CHUNG một bản.

    Hai bản sao của lời gọi này là chỗ hai chế độ trôi ra khỏi nhau, và
    khi đó phép so giữa chúng đo cả sự khác biệt lẫn cái lỗi.

    Import NẰM TRONG HÀM, y như `_mo_phong` vẫn làm. `paper_runner` kéo
    theo cả chuỗi agent nên import ở mức module làm mọi thứ chạm tới
    `walkforward` phải trả giá đó — kể cả `tests/` chỉ muốn gọi
    `chia_vung`. Bản đầu của hàm này quên mất điều đó và
    `test_mo_phong_bao_alpha_va_trang_thai_bo_nho` nổ `NameError`.
    """
    from paper_runner import run_session

    hang = df.iloc[t]
    run_session(so, sym, df.iloc[: t + 1],
                {"open": float(hang["open"]),
                 "high": float(hang["high"]),
                 "low": float(hang["low"]),
                 "close": float(hang["close"]),
                 "volume": float(hang.get("volume") or 0.0)},
                str(hang["time"]), buy_threshold=nguong, chi_khop=chi_khop,
                cau_hinh=cau_hinh)


def _dong_so_cuoi(so, sym: str, df) -> None:
    """Đóng sổ sách cho một mã ở giá phiên cuối CỦA CHÍNH NÓ.

    PHẢI nhân hệ số giá, y hệt `run_session`. vnstock trả giá theo NGHÌN
    ĐỒNG (FPT = 71,2) còn sổ lệnh ghi VNĐ (71.200). Truyền giá thô vào đây
    cho ra -99,90% cho MỌI lệnh — đo được ngày 24/08/2026: bốn lệnh
    HET_DU_LIEU đều đúng -99,90%, và bốn lệnh đó kéo kỳ vọng OOS từ
    +0,616% xuống -0,419%.
    """
    from data_quality import price_multiplier
    cuoi = df.iloc[-1]
    so.dong_so_sach(sym, str(cuoi["time"]),
                    float(cuoi["close"]) * price_multiplier(df))


def _mo_phong(du_lieu: dict, nguong: float, db: str,
              stride: int = 2, min_history: int = 60,
              che_do_hoc: str | None = None,
              duong_bo_nho: str | None = None,
              theo_ngay: bool = False,
              do_tre_khop: int | None = 1,
              co_t2: bool = True) -> dict:
    """Chạy một lượt trên `du_lieu` với `nguong`, trả về chỉ số đo được.

    `du_lieu` là {mã: DataFrame} ĐÃ CẮT sẵn về đúng vùng cần chạy — hàm này
    không tự cắt, để không có đường nào lẫn IS sang OOS.

    `che_do_hoc` KHÔNG có mặc định — bỏ trống thì `_dung_bo_nho()` nổ. Đặt
    một mặc định ở đây nghĩa là có hai mặc định (một ở đây, một ở `chay()`),
    và hai mặc định thì sớm muộn cũng trôi ra khỏi nhau: người sửa một chỗ
    không biết chỗ kia tồn tại, rồi một lượt chạy âm thầm dùng cấu hình
    khác lượt bên cạnh. Một mặc định duy nhất, đặt ở `chay()`.

    `theo_ngay` — CHẠY THEO NGÀY THAY VÌ THEO MÃ. Mặc định False, và mặc
    định đó giữ nguyên từng con số của mọi lượt chạy trước.

    Vì sao cần: bản theo mã chạy xong toàn bộ lịch sử FPT rồi mới sang ACB,
    nên tại mọi điểm quyết định chỉ có vị thế của MỘT mã.
    `TRAN_VON_CAM_KET_PCT` vì thế **không bao giờ chạm** — và các con số
    đòn bẩy 145% / 524% / 1372% trong mọi báo cáo walk-forward mô tả một
    danh mục máy chưa bao giờ nắm.

    Hệ quả trực tiếp: mọi thay đổi về CỠ VỊ THẾ đều vô hình ở chế độ theo
    mã. Muốn đo "giữ 15 vị thế thay vì 5" thì phải bật cờ này, nếu không
    phép đo chỉ co đường vốn lại chứ không sinh thêm một lệnh nào.

    `co_t2` — luật T+2 (BƯỚC 347). Mặc định phủ MỌI lệnh mua: phép đo mô tả máy đang chạy
    hôm nay, không mô tả lịch sử. False là lượt đối chứng (`--khong-t2`, hành vi trước đó).
    """
    import dataclasses
    import os

    from paper_metrics import compute, vs_benchmark
    from paper_runner import _cho_phep_mo_lenh, build_benchmark, run_session
    from paper_trading import (T2_MOI_LENH, T2_TAT, CauHinhVao,
                               PaperTradingJournal)

    may = _dung_bo_nho(che_do_hoc, duong_bo_nho)
    mau_dau = len(may.sl_patterns)

    if os.path.exists(db):
        os.remove(db)
    so = PaperTradingJournal(db)
    # Lịch đếm T+2: hợp ngày nến của mọi mã trong lượt. Lịch công bố chỉ phủ từ 2026.
    so.lich_phien = tuple(sorted({str(t)[:10] for df in du_lieu.values() for t in df["time"]}))
    # try/finally: bản cũ gọi `so.db.close()` sau vòng lặp, nên một ngoại lệ
    # giữa chừng để kết nối SQLite mở vĩnh viễn. Trên Windows điều đó khoá
    # luôn file — dọn dẹp sau đó nhận PermissionError WinError 32, và lỗi
    # thứ hai đó che mất lỗi thứ nhất.
    try:
        with _cho_phep_mo_lenh():
            # Đọc SAU khi cờ mở lệnh đã bật: cấu hình chụp giá trị cờ lúc gọi.
            cau = dataclasses.replace(CauHinhVao.tu_module(),
                                      t2_tu_ngay=T2_MOI_LENH if co_t2 else T2_TAT)
            if theo_ngay:
                # Gộp mọi mã rồi chạy theo thứ tự NGÀY. Chỉ ở chế độ này
                # danh mục mới tồn tại: nhiều mã cùng mở vị thế một lúc,
                # nên `TRAN_VON_CAM_KET_PCT` mới có gì để chặn.
                for _, sym, t, ck in lich_theo_ngay(du_lieu, min_history,
                                                    stride, do_tre_khop):
                    _chay_mot_phien(so, sym, du_lieu[sym], t, nguong, ck, cau_hinh=cau)
                # Đóng sổ SAU toàn bộ vòng, không phải giữa chừng: ở đây
                # "hết dữ liệu của một mã" không còn nghĩa là "tới lượt mã
                # sau" nữa.
                for sym, df in sorted(du_lieu.items()):
                    _dong_so_cuoi(so, sym, df)
            else:
                for sym, df in sorted(du_lieu.items()):
                    for t, ck in diem_ghe(len(df), min_history, stride,
                                          do_tre_khop):
                        _chay_mot_phien(so, sym, df, t, nguong, ck, cau_hinh=cau)
                    # Hết dữ liệu của mã này -> đóng sổ sách cho nó TRƯỚC
                    # khi sang mã sau. Vòng lặp chạy theo mã, nên lệnh còn
                    # mở ở đây sẽ nằm lại suốt phần còn lại của lượt chạy
                    # và ăn vào trần vốn của mọi mã phía sau.
                    _dong_so_cuoi(so, sym, df)
        lenh = so.all_trades()
    finally:
        so.db.close()

    # Ghi lại bộ nhớ của lượt này để soi được nó đã học gì. Chỉ chế độ
    # tich_luy mới ghi: `co_san` chạy trên bản sao tạm, ghi ra là ghi vào
    # rác; `tat` thì không có gì để ghi.
    mau_cuoi = len(may.sl_patterns)
    if che_do_hoc == "tich_luy":
        may.save_memory(force=True)

    dong = [x for x in lenh if x.status == "CLOSED"]
    m = compute(dong)

    # Alpha khớp từng lệnh — bất biến 6, và là phép đo QUYẾT ĐỊNH. Trước
    # 21/08/2026 hàm này không tính nó: nó in kỳ vọng và lợi nhuận cộng
    # dồn, tức là "lãi hơn 0 không", trong khi câu cần trả lời là "giỏi hơn
    # cầm đều cả rổ không". Trong một thị trường đi lên, hai câu đó cho hai
    # câu trả lời rất khác nhau.
    chuan = build_benchmark(dong, du_lieu)
    a = vs_benchmark(dong, chuan) if chuan else {"n": 0, "alpha": None,
                                                 "verdict": "chưa có đối chiếu"}

    # `compute()` trả None khi KHÔNG có lệnh đóng nào, và bản cũ đọc thẳng
    # `m.n_trades` nên nổ AttributeError. Một ngưỡng cao không mở lệnh nào
    # là kết quả HỢP LỆ và là thông tin quan trọng — "ngưỡng này không giao
    # dịch" khác hẳn "lượt chạy hỏng". Nổ ở đây làm sập cả walk-forward vì
    # một dòng đáng lẽ chỉ ghi 0 lệnh.
    if m is None:
        return {
            "nguong": nguong, "che_do_hoc": che_do_hoc,
            "mau_dau": mau_dau, "mau_hoc_them": mau_cuoi - mau_dau,
            "so_lenh": 0, "ky_vong": None, "net_pct": None,
            "win_rate": None, "von_tb": None, "von_dinh": None,
            "alpha": None, "alpha_ktc": None, "alpha_so_lenh": 0,
            "alpha_bo_qua": 0,
            "alpha_ket_luan": "không lệnh nào đóng — chưa có gì để đo",
            "_lenh": [],
        }

    return {
        "nguong": nguong,
        "alpha": a.get("alpha"),
        "alpha_ktc": a.get("ci"),
        "alpha_so_lenh": a.get("n"),
        "alpha_bo_qua": a.get("bo_qua"),
        "alpha_ket_luan": a.get("verdict"),
        "che_do_hoc": che_do_hoc,
        "mau_dau": mau_dau,
        "mau_hoc_them": mau_cuoi - mau_dau,
        "so_lenh": m.n_trades,
        "ky_vong": m.expectancy,
        "net_pct": m.total_net_pct,
        "win_rate": m.win_rate * 100,
        "von_tb": m.avg_capital_deployed_pct,
        "von_dinh": m.peak_capital_deployed_pct,
        "_lenh": dong,
    }


def chay(symbols: list[str] | None = None, dai_nguong: list[float] | None = None,
         stride: int = 2, min_history: int = 60, tien_to_db: str = "wf_",
         che_do_hoc: str = "co_san", theo_ngay: bool = False,
         do_tre_khop: int | None = 1, co_t2: bool = True) -> dict:
    """Walk-forward đầy đủ. Trả về {is: [...], nguong_chon, oos: {...}}.

    `che_do_hoc` — xem `_dung_bo_nho()`. Mặc định `co_san` (21/08/2026): đo
    hệ thống ĐANG CHẠY, có bộ nhớ 44 mẫu của nó, thay vì đo một cấu hình
    không ai dùng.

    ĐÁNH ĐỔI PHẢI BIẾT. `tat` từng là mặc định vì nó không dựa vào hàng rào
    nào cả. `co_san` thì có: bộ nhớ 44 mẫu dựng từ lệnh có tín hiệu
    2024-01 → 2026-06, tức nằm trong vùng IS, trong khi vùng OOS nằm TRƯỚC
    đó — nên phép đo chỉ đúng chừng nào hàng rào chống nhìn trộm còn đúng.
    Ba hàng rào đó là `as_of`, `phien_hien_tai`, và việc mẫu thiếu
    `phien_hoc` bị bỏ; cả ba có test riêng ở `tests/test_post_mortem.py` và
    `tests/test_truc_thoi_gian_thu_hai.py`. Test nào trong số đó hỏng thì
    con số ngoài mẫu ở chế độ này mất giá trị — chạy lại bằng `tat` để có
    một phép đo không phụ thuộc hàng rào.

    `co_san` KHÔNG phải bản sao chính xác của đường chạy thật. Sổ lệnh thật
    vừa dùng bộ nhớ vừa TÍCH LUỸ tiếp (`paper_trading.evaluate_open` gọi
    `record_sl_trade` rồi `save_memory`), còn `co_san` là chỉ đọc. Đo được
    ngày 21/08: 44 mẫu hiện có gần như không đổi kết quả gì (`co_san` trùng
    khít `tat`), nên khác biệt đó hôm nay là nhỏ — nhưng nó sẽ lớn dần khi
    bộ nhớ lớn dần, và lúc ấy phải đo lại.

    Mỗi lượt có bộ nhớ RIÊNG, dựng lại từ đầu. Trước 21/08/2026 thì không:
    cả bảy lượt dò ngưỡng và lượt OOS dùng chung một `_ENGINE_CACHE`, và
    `record_sl_trade()` nối thêm vào danh sách dùng chung đó — đo được là
    ba lệnh cắt lỗ đủ đưa bộ nhớ từ 44 lên 47 mẫu dù không mẫu nào ghi ra
    đĩa. Nghĩa là lượt ngưỡng 62 khởi động với bộ nhớ to hơn lượt ngưỡng 45.
    Mọi con số `post_mortem=True` đo trước ngày đó đều dính lỗi này.
    """
    import os

    from backtest.data import load_all
    from vn100_symbols import CUSTOM_WATCHLIST_SYMBOLS

    dai_nguong = dai_nguong or DAI_NGUONG
    symbols = symbols or CUSTOM_WATCHLIST_SYMBOLS
    moc = nap_moc_sach()
    tat_ca = load_all(symbols)

    vung_oos, vung_is = {}, {}
    for sym, df in tat_ca.items():
        if sym not in moc:
            continue
        o, i = chia_vung(df, moc[sym])
        if len(o) > min_history:
            vung_oos[sym] = o.reset_index(drop=True)
        if len(i) > min_history:
            vung_is[sym] = i.reset_index(drop=True)

    # Chế độ học được đặt qua `enabled=` của từng engine chứ không qua biến
    # môi trường, nhưng POST_MORTEM_ENABLED vẫn phải khớp: `paper_runner`
    # đọc nó ở vài chỗ khác, và hai nguồn sự thật lệch nhau thì sớm muộn
    # cũng có chỗ đọc nhầm nguồn.
    cu = os.environ.get("POST_MORTEM_ENABLED")
    os.environ["POST_MORTEM_ENABLED"] = "0" if che_do_hoc == "tat" else "1"
    try:
        ket_qua_is = []
        for ng in dai_nguong:
            r = _mo_phong(vung_is, ng, f"{tien_to_db}is_{ng:g}.db",
                          stride, min_history, che_do_hoc,
                          f"{tien_to_db}bo_nho_is_{ng:g}.json",
                          theo_ngay=theo_ngay, do_tre_khop=do_tre_khop, co_t2=co_t2)
            r.pop("_lenh", None)
            ket_qua_is.append(r)

        chon = chon_nguong(ket_qua_is)
        oos = None
        if chon is not None and vung_oos:
            oos = _mo_phong(vung_oos, chon, f"{tien_to_db}oos.db",
                            stride, min_history, che_do_hoc,
                            f"{tien_to_db}bo_nho_oos.json",
                            theo_ngay=theo_ngay, do_tre_khop=do_tre_khop, co_t2=co_t2)
    finally:
        os.environ.pop("POST_MORTEM_ENABLED", None)
        if cu is not None:
            os.environ["POST_MORTEM_ENABLED"] = cu
        # Trả engine về mặc định: hàm này đã thay `_ENGINE_CACHE` toàn tiến
        # trình, để nguyên là mọi thứ chạy sau đó thừa hưởng bộ nhớ backtest.
        from paper_runner import _xoa_cache_phan_tich
        from post_mortem_learning import MEMORY_FILE, dat_lai_engine
        dat_lai_engine(MEMORY_FILE)
        _xoa_cache_phan_tich()

    return {"is": ket_qua_is, "nguong_chon": chon, "oos": oos,
            "che_do_hoc": che_do_hoc,
            "so_ma_is": len(vung_is), "so_ma_oos": len(vung_oos)}


def dong_bao_cao_oos(o: dict) -> list[str]:
    """Dựng các dòng báo cáo vùng OOS. Trả về danh sách dòng, không in.

    VÌ SAO TÁCH RA KHỎI `main()`
    ────────────────────────────
    `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 1 có một điều khoản tên là
    "Phải báo cáo KÈM, không được tách rời": mỗi dòng kết quả phải đi
    cùng `so_lenh` · `von_tb` · `von_dinh` · `alpha_so_lenh` ·
    `alpha_bo_qua` · `so_ma_is` · `so_ma_oos` · thời gian chạy thật.

    Ngày 09/09/2026 bốn lượt của ĐO 1 chạy xong mới lộ ra rằng
    `alpha_so_lenh` **chưa bao giờ được in**. Trường ấy có trong kết quả
    của `_mo_phong` từ đầu, và `tests/test_walkforward.py` đã khoá việc
    nó CÓ MẶT trong dict — nhưng không gì bắt nó phải đi ra tới người
    đọc. Một yêu cầu nằm trong tài liệu mà không có phép kiểm thì chỉ là
    gợi ý; đó là câu lặp đi lặp lại của dự án này.

    Tách thành hàm thuần để phép kiểm ấy chạy được bằng máy trên một dict
    dựng sẵn, không cần một lượt walk-forward 35 phút.

    `alpha_so_lenh` và `alpha_bo_qua` in **luôn luôn**, kể cả bằng 0.
    "Bỏ 0 lệnh" là thông tin — nó nói alpha tính trên trọn tập lệnh; còn
    một dòng vắng mặt thì người đọc không phân biệt được "bằng 0" với
    "không ai đo".
    """
    from paper_metrics import vuot_tran_von

    d = [
        "── ĐO TRÊN OUT-OF-SAMPLE ──────────────────────────────────────",
        f"  số lệnh          : {o['so_lenh']}",
        f"  kỳ vọng mỗi lệnh : {o['ky_vong']:+.2f}%",
        f"  win rate         : {o['win_rate']:.1f}%",
        f"  lợi nhuận cộng dồn: {o['net_pct']:+.2f}%",
    ]
    if o.get("alpha") is not None:
        d.append(f"  alpha khớp từng lệnh: {o['alpha']:+.2f}%/lệnh"
                 f"   KTC 95% [{o['alpha_ktc'][0]:+.2f} ;"
                 f" {o['alpha_ktc'][1]:+.2f}]")
        d.append(f"    → {o['alpha_ket_luan']}")
    else:
        d.append(f"  alpha khớp từng lệnh: chưa đo được"
                 f"   ({o.get('alpha_ket_luan')})")
    d.append(f"  alpha dựng được trên: {o['alpha_so_lenh']} lệnh"
             f"   · bỏ vì không ghép được cặp ngày: {o['alpha_bo_qua']}")
    if o.get("alpha_bo_qua"):
        d.append(f"    ⚠️ {o['alpha_bo_qua']} lệnh bị bỏ — alpha ở trên nói "
                 f"về TẬP CON, không nói về cả tập lệnh")
    d.append(f"  bộ nhớ học: đầu {o['mau_dau']} mẫu, học thêm "
             f"{o['mau_hoc_them']}   (chế độ {o['che_do_hoc']})")
    d.append(f"  vốn triển khai   : {o['von_tb']:.0f}% trung bình"
             f" · {o['von_dinh']:.2f}% đỉnh")
    if vuot_tran_von(o["von_dinh"]):
        d += [
            "  ⚠️  Vốn đỉnh vượt 100% — con số cộng dồn ở trên là lợi nhuận",
            "     của một tài khoản VAY ĐƯỢC (bất biến 7b). Chia tỷ trọng",
            "     cho đúng bội số rồi đo lại trước khi kết luận.",
        ]
    return d


def main() -> int:
    import argparse
    import sys

    from dai_ket_qua import in_toan_dai

    try:
        sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
    except Exception:
        pass

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--symbols", help="danh sách mã, cách nhau bằng dấu phẩy")
    ap.add_argument("--stride", type=int, default=2)
    ap.add_argument("--min-history", type=int, default=60, dest="min_history")
    ap.add_argument("--che-do-hoc", choices=CHE_DO_HOC, default="co_san",
                    dest="che_do_hoc",
                    help="co_san: nap bo nho hien co, chi doc (mac dinh) | "
                         "tat: khong co bo nho -- phep do khong dua vao "
                         "hang rao chong nhin trom nao | "
                         "tich_luy: bat dau rong, lon dan trong luot nay")
    ap.add_argument("--do-tre-khop", type=int, default=1,
                    dest="do_tre_khop",
                    help="so phien tu tin hieu toi khi khop. Mac dinh 1 "
                         "= T+1, KHOP DUONG CHAY THAT (doi 10/09/2026, xem "
                         "docs/STATE.md BUOC 50). Dat bang stride de lay lai "
                         "cau hinh truoc do. Xem docs/TIEU-CHI-DOC-TRUOC.md "
                         "muc DO 2 va DO 3.")
    ap.add_argument("--theo-ngay", action="store_true", dest="theo_ngay",
                    help="chay theo NGAY thay vi theo MA. Chi che do nay moi "
                         "co danh muc that, nen TRAN_VON_CAM_KET_PCT moi co "
                         "gi de chan. Doi MOI con so so voi cac luot truoc.")
    ap.add_argument("--khong-t2", action="store_true", dest="khong_t2",
                    help="TAT luat T+2 (BUOC 347): ban duoc tu phien T+1 nhu truoc. "
                         "Chi de lam luot doi chung.")
    a = ap.parse_args()

    ma = a.symbols.split(",") if a.symbols else None
    kq = chay(symbols=ma, stride=a.stride, min_history=a.min_history,
              che_do_hoc=a.che_do_hoc, theo_ngay=a.theo_ngay,
              do_tre_khop=a.do_tre_khop, co_t2=not a.khong_t2)

    print("=" * 72)
    print("WALK-FORWARD — chọn trên IS, đo trên OOS, hai vùng KHÔNG giao nhau")
    print("=" * 72)
    print("luật T+2 (cổ phiếu về): "
          + ("TẮT — bán được từ phiên T+1 (lượt đối chứng)" if a.khong_t2
             else "phủ MỌI lệnh mua"))
    print(f"mã có vùng IS : {kq['so_ma_is']}")
    print(f"mã có vùng OOS: {kq['so_ma_oos']}"
          f"   (vùng chưa thể đã nhìn — xem docs/moc_du_lieu_sach.json)")
    print()
    print("── DẢI KẾT QUẢ TRÊN IN-SAMPLE ─────────────────────────────────")
    print(in_toan_dai(kq["is"], khoa_nhan="nguong", khoa_so_lenh="so_lenh",
                     khoa_pnl="net_pct", cot_them=["ky_vong", "win_rate",
                                                   "von_dinh"]))

    if kq["nguong_chon"] is None:
        print(f"⛔ KHÔNG ngưỡng nào đạt tối thiểu {TOI_THIEU_LENH} lệnh trên IS.")
        print("   Không chọn bừa một dòng ít mẫu — đó là bất biến 7.")
        print("   Chưa đo được OOS.")
        return 1

    print(f"→ Ngưỡng chọn trên IS: {kq['nguong_chon']:g}"
          f"  (luật nêu trước: ≥{TOI_THIEU_LENH} lệnh, rồi kỳ vọng cao nhất)")
    print()
    o = kq["oos"]
    if not o:
        print("⛔ Không có vùng OOS đủ lớn để đo.")
        return 1

    for dong in dong_bao_cao_oos(o):
        print(dong)
    print()
    print("Con số dùng được là con số OOS ở trên, KHÔNG phải dòng nào trong")
    print("dải IS. Dải IS chỉ để chọn tham số.")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
