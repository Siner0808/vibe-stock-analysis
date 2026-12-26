"""
paper_runner.py
──────────────────────────────────────────────────────────────────────
Vòng chạy cho sổ lệnh giấy.

    # Nạp sổ bằng dữ liệu lịch sử (dùng cache của backtest)
    python3 paper_runner.py seed --stride 1

    # Chạy một phiên trên dữ liệu mới nhất
    python3 paper_runner.py daily --symbols FPT,HPG,VNM

    # Xem báo cáo
    python3 paper_runner.py report

THỨ TỰ TRONG MỘT PHIÊN — KHÔNG ĐƯỢC ĐỔI
────────────────────────────────────────
    1. fill_pending  (khớp lệnh VÀO ở giá mở cửa hôm nay)
    2. fill_closing  (khớp lệnh RA ở giá mở cửa hôm nay)
    3. evaluate_open (xét SL/TP bằng nến hôm nay) — phiên CHỈ-KHỚP của
       walk-forward chỉ xét lệnh đặt sẵn: xet_lenh_dat_san (ĐO 29)
    4. consider_entry(tín hiệu hôm nay -> chờ khớp phiên sau)

Bước 4 phải ở CUỐI. Nếu tính tín hiệu rồi khớp luôn trong cùng phiên thì
đã nhìn trộm: điểm số dựa trên giá đóng cửa hôm nay, không thể mua ở giá
mở cửa hôm nay bằng thông tin đó.

MỘT CHỖ GIỮ THỨ TỰ (BƯỚC 239, Lát 1 của C1): bốn bước trên nằm trong `buoc_phien`, và
`run_session` chỉ là vỏ mỏng quanh nó. Bộ phát lại của sân đấu (Lát 2+) gọi CHÍNH hàm ấy,
nên không thể trôi khỏi đường thật về thứ tự.
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import sys

import pandas as pd

from data_quality import now_vn
from paper_metrics import report as build_report
from paper_trading import CauHinhVao, PaperTradingJournal


class DaLuongVoiBoNhoError(RuntimeError):
    """Chấm điểm đa luồng trong khi post-mortem BẬT — kết quả không tái lập."""


_LUONG_DA_GOI: set = set()


def _reset_gac_da_luong() -> None:
    """Xoá dấu vết luồng đã gọi. Dành cho test và cho tiến trình con."""
    _LUONG_DA_GOI.clear()


def _gac_da_luong() -> None:
    """Nổ nếu chấm điểm chạy trên nhiều luồng trong khi post-mortem BẬT.

    Bất biến 7. `post_mortem_learning._ENGINE_CACHE` giữ MỘT engine cho cả
    tiến trình, và `record_sl_trade()` nối thêm vào `sl_patterns` dùng chung.
    Nên khi 20 vòng tối ưu chạy qua `ThreadPoolExecutor(max_workers=8)`,
    vòng 3 đóng một lệnh bằng cắt lỗ và làm lệch điểm của vòng 11 — vòng nào
    chạy trước là do lịch luồng, nên chạy lại ra bảng khác. "Quán quân của
    20 vòng" khi đó không tái lập được.

    Luồng KHÔNG sửa được chuyện này: đặt lại cache giữa vòng sẽ đè lên các
    vòng đang chạy song song, còn thread-local thì rò rỉ vì 20 vòng dùng
    chung 8 luồng. Chỉ tiến trình riêng mới cho độc lập thật.

    Hai lối đi hợp lệ, cả hai đều được nêu trong thông báo lỗi:
      • mỗi vòng một TIẾN TRÌNH (ProcessPoolExecutor)
      • hoặc TẮT post-mortem — khi đó `sl_penalty` luôn 0, `_analyze` trở
        lại là hàm thuần, và các vòng chỉ khác nhau ở ngưỡng. Đa luồng khi
        đó hợp lệ.

    Không có cửa thoát bằng biến môi trường: cấu hình bị chặn ở đây không
    cho ra kết quả dùng được, nên "cho phép tạm" chỉ là cách viết khác của
    "cho ra số sai nhưng đừng báo".
    """
    import threading

    from post_mortem_learning import get_learning_engine
    if not get_learning_engine().enabled:
        return

    # `get_ident()` chi duy nhat giua cac luong CON SONG: id duoc tai su
    # dung khi mot luong ket thuc. Nghia la gac nay co the BO SOT truong hop
    # hai vong chay TUAN TU tren cung mot id -- va do la dieu dung, vi tuan
    # tu thi an toan that: khong bao gio co hai vong doc cung sl_patterns
    # mot luc. Thu can chan la chay DONG THOI, va truong hop do thi cac id
    # deu con song nen phan biet duoc.
    _LUONG_DA_GOI.add(threading.get_ident())
    if len(_LUONG_DA_GOI) > 1:
        raise DaLuongVoiBoNhoError(
            "Chấm điểm đang chạy trên "
            + str(len(_LUONG_DA_GOI))
            + " luồng trong CÙNG một tiến trình, trong khi post-mortem BẬT. "
              "Các vòng dùng chung sl_patterns nên KHÔNG vòng nào độc lập — "
              "bảng kết quả không tái lập được, và lấy vòng lãi cao nhất "
              "trong đó là vi phạm bất biến 7. "
              "Sửa bằng MỘT trong hai cách: cho mỗi vòng một tiến trình "
              "riêng (ProcessPoolExecutor, nhớ dời phần dựng dữ liệu ở mức "
              "module vào main() trước), hoặc đặt POST_MORTEM_ENABLED=0.")


_ANALYZE_CACHE: dict[tuple, dict] = {}


def _dau_van_bo_nho() -> tuple:
    """Dấu vân trạng thái bộ nhớ post-mortem, để đưa vào khoá cache.

    Bất biến 7. Điểm của một lát cắt KHÔNG chỉ phụ thuộc lát cắt: nó còn
    cộng `sl_penalty` lấy từ `post_mortem_learning`, mà bộ nhớ ở đó phình
    ra trong lúc chạy. Bản cũ khoá cache bằng
    `(symbol, len(history), last_time)` — tức ghi nhớ một giá trị KHÔNG
    phải hàm thuần của khoá.

    Hậu quả trong `optimize_20loops_custom71_18m.py`: 20 vòng chạy trong
    MỘT tiến trình qua `ThreadPoolExecutor(max_workers=8)`, dùng chung cả
    `_ANALYZE_CACHE` lẫn `_ENGINE_CACHE`. Vòng 3 đóng một lệnh bằng cắt lỗ
    làm bộ nhớ phình thêm; vòng 11 gọi `_analyze` cho cùng lát cắt và nhận
    lại điểm mà vòng 3 đã tính TRƯỚC khi bộ nhớ đổi. Vòng nào tính trước
    là do luồng nào chạy trước — nên chạy lại ra bảng khác, và "quán quân
    của 20 vòng" không tái lập được.

    KHÔNG dùng riêng độ dài nữa (21/08/2026). Độ dài chỉ phân biệt được các
    trạng thái của MỘT bộ nhớ duy nhất — đúng khi cả tiến trình chỉ có một
    engine. Từ khi mỗi lượt backtest có bộ nhớ riêng
    (`walkforward.chay(che_do_hoc=...)`) thì hai bộ nhớ nội dung khác hẳn
    nhau vẫn có thể cùng độ dài, khoá cache trùng trong khi điểm thì khác.
    Đó là đúng lỗi cũ, chỉ đổi vỏ.

    Dấu vân nay là `(enabled, the_engine, len)`. Cả hai phần mới đều có
    test riêng, và bỏ phần nào thì test đó đỏ — đã kiểm bằng đột biến:

      `the_engine`  phân biệt các engine với nhau
                    -> test_dau_van_phan_biet_hai_bo_nho_cung_dai
      `len`         phân biệt các trạng thái của cùng một engine
                    -> test_dau_van_bat_duoc_sua_tai_cho

    Có thử thêm một bộ đếm `so_lan_doi` trên engine để phòng ngày có đường
    XOÁ hay SỬA mẫu hình — khi đó độ dài không đổi mà nội dung đổi. Đã gỡ:
    bỏ nó ra không test nào đỏ, vì hôm nay `record_sl_trade()` chỉ nối
    thêm nên mọi thay đổi đều kéo theo độ dài. Ngày nào có đường xoá/sửa
    thật thì thêm lại — kèm test chứng minh nó cần.
    """
    from post_mortem_learning import get_learning_engine
    may = get_learning_engine()
    if not may.enabled:
        # Bộ nhớ TẮT thì `get_penalty_for_pattern()` trả 0,0 ngay, nên điểm
        # là hàm thuần của lát cắt và KHÔNG phụ thuộc engine nào đang cầm.
        # Dấu vân phải giống nhau cho mọi engine tắt, nếu không thì bảy lượt
        # dò ngưỡng mỗi lượt một khoá và chấm lại từ đầu.
        #
        # Đo được 21/08/2026: kèm định danh engine vào cả nhánh tắt làm một
        # lượt walk-forward `che_do_hoc="tat"` đi từ 8,1 lên 28,7 phút —
        # chậm 3,5 lần mà không đúng thêm gì.
        return (False,)
    return (True, may.the_engine, len(may.sl_patterns))


def _xoa_cache_phan_tich() -> None:
    """Xoá điểm đã ghi nhớ. BẮT BUỘC gọi sau khi đổi engine bộ nhớ.

    Điểm của một lát cắt phụ thuộc bộ nhớ post-mortem. Đổi engine mà không
    xoá cache thì các mục cũ vẫn nằm đó — vô hại nhờ dấu vân đã đổi, nhưng
    chúng chỉ lớn dần và không bao giờ được dùng lại.
    """
    _ANALYZE_CACHE.clear()


def _khoa_phan_tich(symbol: str, history: pd.DataFrame, last_time: str, exchange: str,
                    session_date: str | None) -> tuple:
    """Khoá của `_ANALYZE_CACHE`: MỌI thứ làm điểm đổi mà không nằm sẵn trong tham số hàm thuần.

    BƯỚC 322. Bản cũ khoá bằng `(mã, số dòng, ngày cuối, ngày phiên)` + dấu vân bộ nhớ, tức KHÔNG chứa nội dung giá:
    hai chuỗi giá khác nhau cùng mã, cùng độ dài, cùng ngày cuối nhận CHUNG một kết quả (nguồn viết lại các nến cũ sau
    ngày GDKHQ mà giữ nguyên số nến và ngày cuối; hai thị trường giả cùng tên mã). Đo (ACB, 701 nến, nến cũ nhân 0,90):
    điểm ghi nhớ 47, tính thật 61. Nay khoá thêm ba phần:

      · `exchange` — vào gói dữ liệu và cổng chất lượng;
      · băm blake2b 16 byte của TOÀN BẢNG `history` (mọi cột, `index=False`: chỉ số không đổi điểm) cùng tên cột;
      · cờ `paper_trading.DUNG_MUC_FIBONACCI`, đọc LÚC GỌI qua thuộc tính module (`_ap_muc_fibonacci` ghi đè SL/TP).

    Toàn bảng chứ không chỉ OHLCV: cột nào agent đọc cũng được phủ, khỏi phải liệt kê. Giữ nguyên bốn phần cũ để khoá còn
    đọc được bằng mắt. Không có va chạm thì kết quả KHÔNG đổi một byte (chỉ khoá dài hơn).
    """
    import hashlib

    import paper_trading as _pt

    vet = hashlib.blake2b(digest_size=16)
    vet.update(repr(tuple(str(c) for c in history.columns)).encode("utf-8"))
    vet.update(pd.util.hash_pandas_object(history, index=False).to_numpy().tobytes())
    return ((symbol, len(history), last_time, str(session_date or ""), exchange, vet.hexdigest(),
             bool(_pt.DUNG_MUC_FIBONACCI))
            + _dau_van_bo_nho())


def _analyze(symbol: str, history: pd.DataFrame, exchange: str = "HOSE",
             session_date: str | None = None) -> dict:
    """Chạy pipeline thật trên lịch sử đã cắt tới ngày T."""
    global _ANALYZE_CACHE
    _gac_da_luong()
    last_time = str(history["time"].iloc[-1]) if "time" in history.columns and len(history) else ""
    cache_key = _khoa_phan_tich(symbol, history, last_time, exchange, session_date)
    if cache_key in _ANALYZE_CACHE:
        return _ANALYZE_CACHE[cache_key]

    from data_collectors import MarketDataPacket, DataOrchestrator
    from data_quality import validate_ohlcv
    from master_agent import MasterConsensusAgent

    packet = MarketDataPacket(
        symbol=symbol, exchange=exchange,
        ohlcv_df=history.reset_index(drop=True),
        tv_recommendation="NEUTRAL",   # không có TradingView lịch sử
        news_packet=None,
        # Muc chat luong THAT, khong phai hang so. Ban cu ghi "OK" cung o
        # day, nen decisions.data_quality = 'OK' cho 12.984/12.984 dong va
        # nhanh `elif quality != "OK"` trong consider_entry() la code chet.
        data_quality=validate_ohlcv(
            history, symbol, exchange,
            as_of=session_date or last_time).level.name,
    )
    
    # BẮT BUỘC: Tính toán indicator cho backtest (vì TradingView MCP không hỗ trợ quá khứ)
    if packet.ohlcv_df is not None and len(packet.ohlcv_df) >= 20:
        orchestrator = DataOrchestrator(symbol, "", "")
        local_inds = orchestrator._compute_local_indicators(packet.ohlcv_df)
        packet.tv_indicators.update({k: v for k, v in local_inds.items() if v is not None})
        packet.source_notes.append("[Local] Đã tự tính RSI, MACD, BB, MAs... từ OHLCV lịch sử")

    res = MasterConsensusAgent().run(packet)

    # ── ĐO 9 — SL/TP suy từ cấu trúc, SAU công tắc ─────────────────
    # Đọc cờ qua THUỘC TÍNH module: `from ... import` giữ một bản sao và
    # không thấy lượt gán của dụng cụ đo.
    import paper_trading as _pt
    if getattr(_pt, "DUNG_MUC_FIBONACCI", False):
        _ap_muc_fibonacci(res, packet.ohlcv_df)

    _ANALYZE_CACHE[cache_key] = res
    return res


#: Đếm cho dụng cụ ĐO 9 — bao nhiêu lệnh thật sự dùng mức Fibonacci, bao
#: nhiêu rơi về ATR. Không có con số này thì không đọc được alpha: khai
#: trước là chỉ ~14% rổ áp được, và phải KIỂM điều đó chứ không tin nó.
DEM_MUC = {"fibonacci": 0, "ve_atr_thieu_cau_truc": 0, "ve_atr_qua_rui_ro": 0}


def _ap_muc_fibonacci(res: dict, df) -> None:
    """Thay SL/TP bằng mức Fibonacci — CHỈ khi hai điều kiện đã ký đều đạt.

    Hai ca rơi về ATR như cũ, chốt TRƯỚC khi chạy (`docs/TIEU-CHI-DOC-TRUOC.md`
    mục ĐO 9):

      1. `ket_luan_duoc = False` — không đủ bằng chứng cấu trúc
      2. `vua_ngan_sach = False` — rủi ro vượt biên 4–6,5%

    KHÔNG bỏ lệnh ở cả hai ca: bỏ lệnh đổi TẬP LỆNH, và khi đó khác biệt
    quan sát được không quy được cho vế nào (lỗi 21).

    ĐƠN VỊ: `rec` giữ giá VNĐ (`analysis_agents` đã nhân `price_multiplier`),
    còn `df` là bảng thô theo nghìn đồng. Phải nhân đúng hệ số ấy, nếu không
    SL sẽ nhỏ hơn giá 1.000 lần và `low <= stop_loss` **không bao giờ đúng** —
    đúng cái bẫy ghi ở `NGUYEN-TAC-DO-LUONG.md`.
    """
    import muc_fibonacci
    from data_quality import price_multiplier

    rec = (res.get("analyses", {}).get("risk", {}).get("recommendations"))
    if not rec or df is None or len(df) == 0:
        return

    fib = muc_fibonacci.doc_muc(df, price_multiplier(df))
    if not fib.ket_luan_duoc:
        DEM_MUC["ve_atr_thieu_cau_truc"] += 1
        return
    if not fib.vua_ngan_sach:
        DEM_MUC["ve_atr_qua_rui_ro"] += 1
        return

    rec["stop_loss_price"] = fib.sl
    rec["take_profit_price"] = fib.tp1
    DEM_MUC["fibonacci"] += 1


def run_session(journal: PaperTradingJournal, symbol: str,
                history: pd.DataFrame, bar: dict, session_date: str,
                exchange: str = "HOSE",
                buy_threshold: float | None = None,
                chi_khop: bool = False,
                cau_hinh: CauHinhVao | None = None) -> dict:
    """Xử lý MỘT phiên cho MỘT mã — VỎ MỎNG quanh `buoc_phien` (BƯỚC 239). `history` chỉ
    chứa dữ liệu tới hết phiên này.

    Vỏ chỉ làm ba việc: chọn cấu hình (`cau_hinh`, thiếu thì `CauHinhVao.tu_module()` — tức
    đúng các biến module như trước; `buy_threshold` tường minh thắng ngưỡng của cấu hình),
    gói việc chấm điểm thành MỘT hàm không đối số (`_analyze` tra lúc gọi, nên vẫn thay được
    bằng `monkeypatch`), rồi gọi `buoc_phien`. Mọi quy tắc nằm ở đó.
    """
    cau_hinh = CauHinhVao.tu_module() if cau_hinh is None else cau_hinh
    if buy_threshold is not None:
        cau_hinh = dataclasses.replace(cau_hinh, buy_threshold=buy_threshold)
    return buoc_phien(journal, symbol, history, bar, session_date, exchange, cau_hinh,
                      lambda: _analyze(symbol, history, exchange, str(session_date)[:10]),
                      chi_khop=chi_khop)


def buoc_phien(nhat_ky: PaperTradingJournal, ma: str, lich_su: pd.DataFrame, nen: dict,
               ngay: str, san: str, cau_hinh: CauHinhVao, cham_diem,
               chi_khop: bool = False, nguon=None, luat_khop=None) -> dict:
    """MỘT bước tài khoản cho MỘT mã trong MỘT phiên: khớp vào → khớp ra → xét thoát → xét vào.

    CHỖ DUY NHẤT giữ thứ tự bốn bước (xem đầu file). `run_session` (đường thật, walk-forward)
    và bộ phát lại của sân đấu (C1) cùng đi qua đây. `nhat_ky` là sổ của MỘT tài khoản;
    `cham_diem` là hàm KHÔNG đối số trả `result` của phiên — gọi LƯỜI, đúng lúc cần và nhiều
    nhất hai lần (phiên chỉ-khớp không gọi), nên đường thật vẫn chỉ chấm khi phải chấm.
    `nen` là nến THÔ của nguồn; hàm quy về VNĐ. `nguon` — `NguonThiTruong` tiêm được cho hai
    cổng thị trường (None = cache toàn cục, như đường thật). `luat_khop` (BƯỚC 257) chuyển nguyên
    cho `fill_pending`; None là đường thật, mọi chỗ gọi cũ không truyền nó.

    ĐƠN VỊ: mọi giá đưa vào sổ đều quy về VNĐ.
    Nguồn vnstock trả giá theo nghìn đồng (FPT = 71.2), trong khi
    RiskManagementAgent trả stop_loss/take_profit theo VNĐ (66.000).
    So thẳng hai thứ đó thì `low <= stop_loss` luôn đúng — mọi lệnh đóng
    ngay phiên sau với lợi nhuận vô nghĩa hàng chục nghìn phần trăm.
    """
    from data_quality import price_multiplier

    # NGÀY phiên, 10 ký tự. Đường chạy thật truyền `str(row["time"])` —
    # 19 ký tự, hậu tố giờ đổi theo nguồn — và sổ lưu nguyên chuỗi ấy, nên
    # mọi phép so ngày trong sổ và trong rổ chuẩn thành so CHUỖI THỜI GIAN.
    # Audit 25/09/2026, ma_giao_dich-05 và -06.
    ngay = str(ngay)[:10]

    mult = price_multiplier(lich_su)
    # KHÔNG nhân hệ số vào `volume` — nó là số cổ phiếu, không phải giá.
    # Nhân nhầm thì tác động thị trường nhỏ đi 1.000 lần và trượt giá gần
    # như biến mất, mà kết quả vẫn trông hợp lý.
    bar = {k: (float(v) * mult if v is not None and k != "volume" else v)
           for k, v in nen.items()}
    if "volume" not in bar and "volume" in getattr(lich_su, "columns", []):
        bar["volume"] = float(lich_su["volume"].iloc[-1])

    stats = {"filled_in": 0, "filled_out": 0, "closed": 0, "opened": 0}

    # Nến khớp cho mô hình trượt giá. `tham_chieu` là giá đóng cửa phiên
    # TRƯỚC — mốc mà biên độ ±7% quay quanh, không phải giá mở cửa hôm nay.
    _nen = None
    if len(lich_su) >= 2:
        _nen = {"high": bar.get("high"), "low": bar.get("low"),
                "volume": bar.get("volume"),
                "tham_chieu": float(lich_su["close"].iloc[-2]) * mult}
    # Đường thật không truyền `luat_khop`: lời gọi giữ NGUYÊN HÌNH như trước BƯỚC 257 (một test thay
    # `fill_pending` bằng hàm chỉ nhận bốn đối số; mọi thứ khác bắt chước nó cũng vậy).
    _them = {} if luat_khop is None else {"luat_khop": luat_khop}
    stats["filled_in"] = nhat_ky.fill_pending(ma, ngay, bar["open"], _nen, **_them)
    stats["filled_out"] = nhat_ky.fill_closing(ma, ngay, bar["open"], _nen, cau_hinh=cau_hinh)

    # Kèm giá tham chiếu: không có nó thì `khoa_bien` không phân được phiên
    # kịch sàn, và cắt lỗ khớp ở phiên trắng bên mua (ĐO 28, BƯỚC 209).
    _bar = dict(bar, tham_chieu=_nen["tham_chieu"]) if _nen else bar

    if chi_khop:
        # Phiên ghé CHỈ để KHỚP — không chấm, không quyết định, không gọi
        # `_analyze`. Đây là toàn bộ nội dung của ĐO 2: `stride` sinh ra để
        # thưa hoá phần đắt (chuỗi agent), nhưng nó thưa hoá luôn phần rẻ
        # nên độ trễ khớp bị dính vào nó. Xem `walkforward.diem_ghe()` và
        # `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 2.
        #
        # Lệnh ĐẶT SẴN (cắt lỗ) thì vẫn xét: nó nằm ở sàn và khớp khi giá chạm,
        # không cần ai chấm (ĐO 29, BƯỚC 212). Trước đó cây thủng SL ở phiên này
        # vô hình tới phiên chấm sau — giá ra đẹp hơn thật (GIL 21/12/2022).
        # Nâng stop, thoát theo tín hiệu, trần thời gian: vẫn chỉ ở phiên chấm.
        stats["closed"] = len(nhat_ky.xet_lenh_dat_san(ma, ngay, _bar,
                                                       cau_hinh=cau_hinh))
        # `final_score` để None chứ KHÔNG để 50 hay 0: phiên này không chấm
        # điểm, và một con số ở đây sẽ đi vào báo cáo như thể có ai đã chấm.
        stats["final_score"] = None
        return stats

    result = None
    if nhat_ky.open_position(ma) is not None:
        result = cham_diem()
        closed = nhat_ky.evaluate_open(ma, ngay, _bar,
                                       current_score=int(result["final_score"]),
                                       cau_hinh=cau_hinh)
        stats["closed"] = len(closed)

    if nhat_ky.open_position(ma) is None:
        result = result or cham_diem()
        if nhat_ky.consider_entry(ma, ngay, result, san,
                                  cau_hinh=cau_hinh, nguon=nguon) is not None:
            stats["opened"] = 1
    elif nhat_ky.ghi_nhat_ky:
        # Mã ĐANG GIỮ cũng có một dòng quyết định (BƯỚC 146). Không có dòng
        # này thì bảng `decisions` thiếu đúng những mã điểm cao nhất — mã
        # đang giữ — và phép chấm bóng (`cham_bong.py`) đo IC trên một lát
        # cắt đã bị cổng mua lọc. CHỈ sổ thật: walkforward cũng đi qua
        # hàm này, trên sổ không cờ, nên không phép đo nào đổi.
        import paper_trading as pt
        nhat_ky.record_decision(ma, ngay, result, False,
                                pt.LY_DO_DANG_GIU)

    # Điểm THẬT của phiên này. Bên dựng báo cáo cần nó; trước đây nó được
    # tính ở đây rồi vứt đi, nên báo cáo phải bịa một hằng số thay thế.
    stats["final_score"] = float(result["final_score"])
    return stats


# ─────────────────────────────── seed ────────────────────────────────
@contextlib.contextmanager
def _cho_phep_mo_lenh():
    """Bật `CHO_PHEP_MO_LENH_MOI` trong suốt một lượt backtest.

    Ô C5 tắt việc mở vị thế mới trên hệ thống chạy thật. Nhưng backtest tồn
    tại ĐỂ ĐO chính logic vào lệnh — chạy nó với công tắc tắt thì mọi sổ
    đều rỗng, và mọi kết luận kiểu "không có giá trị X trong sổ" đều đúng
    một cách vô nghĩa.

    Đây là ngoại lệ HẸP và TƯỜNG MINH: chỉ trong `cmd_seed`, chỉ trong thời
    gian nó chạy, và luôn trả trạng thái cũ về ở `finally`.
    """
    import paper_trading as _pt
    cu = _pt.CHO_PHEP_MO_LENH_MOI
    _pt.CHO_PHEP_MO_LENH_MOI = True
    try:
        yield
    finally:
        _pt.CHO_PHEP_MO_LENH_MOI = cu


def _cat_khoang(df, bat_dau, ket_thuc):
    """Cắt DataFrame về khoảng [bat_dau, ket_thuc] theo cột `time`.

    Không truyền thì giữ nguyên — im lặng cắt bớt còn tệ hơn không cắt.

    So sánh trên 10 ký tự đầu vì `backtest/cache/` có HAI định dạng cột
    `time` trong cùng một thư mục: 40/125 file dạng '2025-02-10 07:00:00',
    85/125 dạng '2021-10-14'. So chuỗi nguyên vẹn sẽ bỏ sót cả nhóm kia.
    """
    if df is None or "time" not in getattr(df, "columns", []):
        return df
    ngay = df["time"].astype(str).str.slice(0, 10)
    loc = None
    if bat_dau:
        loc = ngay >= str(bat_dau)[:10]
    if ket_thuc:
        v = ngay <= str(ket_thuc)[:10]
        loc = v if loc is None else (loc & v)
    return df if loc is None else df[loc]


def cmd_seed(args) -> int:
    from backtest import data as bt_data

    journal = PaperTradingJournal(args.db)
    symbols = args.symbols.split(",") if args.symbols else None
    dataset = bt_data.load_all(symbols)
    if not dataset:
        print("❌ Chưa có cache. Chạy `python3 backtest/run.py fetch` trước.")
        return 1

    # Bản cũ BỎ QUA args.start/args.end: nó gọi load_all() rồi duyệt trọn
    # file cache. Các script tối ưu vẫn dựng Namespace(start=..., end=...)
    # và in "18 Tháng gần nhất", nên nhãn đó là trang trí — độ phủ thật lên
    # tới ~4,8 năm với 34 mã. Nay tôn trọng nếu có, và LUÔN nói ra độ phủ
    # thật để nhãn không thể sai một lần nữa.
    bat_dau = getattr(args, "start", None)
    ket_thuc = getattr(args, "end", None)
    if bat_dau or ket_thuc:
        dataset = {k: _cat_khoang(v, bat_dau, ket_thuc) for k, v in dataset.items()}
        dataset = {k: v for k, v in dataset.items() if v is not None and len(v)}
        if not dataset:
            print(f"❌ Không mã nào có dữ liệu trong khoảng {bat_dau} → {ket_thuc}.")
            return 1

    _ngay = [str(v["time"].iloc[i])[:10] for v in dataset.values()
             for i in (0, -1) if "time" in v.columns and len(v)]
    if _ngay:
        _phien = [len(v) for v in dataset.values()]
        print(f"📅 ĐỘ PHỦ THẬT: {min(_ngay)} → {max(_ngay)} · {len(dataset)} mã · "
              f"{min(_phien)}–{max(_phien)} phiên mỗi mã"
              + (f" · đã cắt theo {bat_dau or '…'} → {ket_thuc or '…'}"
                 if (bat_dau or ket_thuc) else " · KHÔNG cắt khoảng"))

    total = {"opened": 0, "closed": 0}
    with _cho_phep_mo_lenh():
        for i, (sym, df) in enumerate(sorted(dataset.items()), 1):
            n = len(df)
            for t in range(args.min_history, n, args.stride):
                row = df.iloc[t]
                # Lịch sử CHỈ tới hết phiên t — đây là dòng chống nhìn trộm
                history = df.iloc[: t + 1]
                s = run_session(journal, sym, history,
                                {"open": float(row["open"]), "high": float(row["high"]),
                                 "low": float(row["low"]), "close": float(row["close"])},
                                str(row["time"]), buy_threshold=args.buy_threshold)
                total["opened"] += s["opened"]
                total["closed"] += s["closed"]
            if not getattr(args, 'no_summary', False):
                print(f"  [{i}/{len(dataset)}] {sym}: xong {n - args.min_history} phiên")

    if not getattr(args, 'no_summary', False):
        print(f"\nĐã nạp: {total['opened']} lệnh mở, {total['closed']} lệnh đóng")
        print(f"Sổ: {args.db}")
    return 0


# ─────────────────────────────── daily ───────────────────────────────
def cmd_daily(args) -> int:
    from data_collectors import VNStockCollectorAgent

    journal = PaperTradingJournal(args.db, cho_phep_so_that=True)
    if isinstance(args.symbols, list):
        symbols = [s.strip().upper() for s in args.symbols]
    else:
        symbols = [s.strip().upper() for s in args.symbols.split(",")]
    end = now_vn()
    start = end - pd.Timedelta(days=args.days)

    for sym in symbols:
        res = VNStockCollectorAgent().collect(
            sym, start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"),
            exchange=args.exchange)
        if res.get("status") != "OK":
            print(f"  {sym}: bỏ qua — {res.get('note', 'không lấy được dữ liệu')}")
            continue
        df = res["df"]
        row = df.iloc[-1]
        s = run_session(journal, sym, df,
                        {"open": float(row["open"]), "high": float(row["high"]),
                         "low": float(row["low"]), "close": float(row["close"])},
                        str(row["time"]), args.exchange, args.buy_threshold)
        print(f"  {sym}: khớp vào {s['filled_in']} · khớp ra {s['filled_out']} "
              f"· đóng {s['closed']} · mở {s['opened']}")

    print(f"\nPhiên {now_vn():%Y-%m-%d %H:%M} (giờ VN) — đã ghi vào {args.db}")
    return 0


def build_benchmark(trades, dataset: dict) -> dict:
    """Lợi nhuận của rổ ĐỀU TRỌNG SỐ trong đúng khoảng thời gian mỗi lệnh.

    Vì sao dùng rổ thay vì VN-INDEX: câu hỏi cần trả lời là "chọn ĐÚNG mã,
    ĐÚNG lúc có hơn việc cầm đều tất cả không?". Rổ đều trọng số cô lập
    được kỹ năng chọn mã; VN-INDEX còn lẫn cả khác biệt về thành phần và
    tỷ trọng vốn hoá. Rổ cũng tính được offline từ cache sẵn có.
    """
    if not dataset:
        return {}
    # Khoá NGÀY 10 ký tự ở CẢ HAI phía: 40/125 file cache mang hậu tố
    # ` 07:00:00`, còn sổ từ BƯỚC 123 ghi ngày 10 ký tự.
    closes = {}
    for sym, df in dataset.items():
        s = df.set_index(df["time"].astype(str).str[:10])["close"].astype(float)
        closes[sym] = s[~s.index.duplicated(keep="last")]

    bench: dict[tuple[str, str], float] = {}
    for t in trades:
        if t.status != "CLOSED" or not t.entry_date or not t.exit_date:
            continue
        key = (str(t.entry_date)[:10], str(t.exit_date)[:10])
        if key in bench:
            continue
        rets = []
        for s in closes.values():
            if key[0] in s.index and key[1] in s.index:
                a, b = float(s[key[0]]), float(s[key[1]])
                if a > 0:
                    rets.append((b - a) / a * 100)
        if rets:
            bench[key] = sum(rets) / len(rets)
    return bench


# ─────────────────────────────── report ──────────────────────────────
def cmd_report(args) -> int:
    journal = PaperTradingJournal(args.db, cho_phep_so_that=True)
    trades = journal.all_trades()
    if not trades:
        print("Sổ trống. Chạy `seed` hoặc `daily` trước.")
        return 1

    bench = None
    if not args.no_benchmark:
        try:
            from backtest import data as bt_data
            syms = args.symbols.split(",") if args.symbols else None
            bench = build_benchmark(trades, bt_data.load_all(syms)) or None
        except Exception:
            bench = None

    print(build_report(trades, bench))

    decisions = journal.decisions()
    skipped = journal.decisions(acted=False)
    print("")
    print("─" * 64)
    print(f"Tổng quyết định đã ghi: {len(decisions)}  "
          f"(vào lệnh {len(decisions) - len(skipped)}, bỏ qua {len(skipped)})")
    reasons: dict[str, int] = {}
    for d in skipped:
        key = (d["skip_reason"] or "?").split("(")[0][:40]
        reasons[key] = reasons.get(key, 0) + 1
    for k, v in sorted(reasons.items(), key=lambda x: -x[1])[:5]:
        print(f"  bỏ qua vì {k}: {v}")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Sổ lệnh giấy của agent")
    p.add_argument("--db", default="paper_trades.db")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("seed", help="Nạp sổ từ cache lịch sử của backtest")
    s.add_argument("--stride", type=int, default=1)
    s.add_argument("--min-history", type=int, default=60, dest="min_history")
    s.add_argument("--symbols")
    s.add_argument("--buy-threshold", type=float, default=None,
                   dest="buy_threshold",
                   help="Ngưỡng điểm mở lệnh. Mặc định 62 — nhưng khi chạy "
                        "không có TradingView, điểm hiếm khi vượt 61 nên "
                        "hầu như không có lệnh nào. Thử 55 để có mẫu.")
    s.set_defaults(func=cmd_seed)

    d = sub.add_parser("daily", help="Chạy một phiên trên dữ liệu mới nhất")
    d.add_argument("--symbols", required=True)
    d.add_argument("--exchange", default="HOSE")
    d.add_argument("--days", type=int, default=180)
    d.add_argument("--buy-threshold", type=float, default=None,
                   dest="buy_threshold")
    d.set_defaults(func=cmd_daily)

    r = sub.add_parser("report", help="Báo cáo hiệu quả")
    r.add_argument("--symbols", help="Rổ dùng làm chuẩn đối chiếu")
    r.add_argument("--no-benchmark", action="store_true", dest="no_benchmark",
                   help="Bỏ đối chiếu chuẩn (không khuyến khích)")
    r.set_defaults(func=cmd_report)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
