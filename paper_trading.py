"""
paper_trading.py
──────────────────────────────────────────────────────────────────────
Sổ lệnh GIẤY của agent — ghi lại mọi quyết định để kiểm chứng hiệu quả.

KHÔNG ĐẶT LỆNH THẬT
───────────────────
Module này không kết nối tới bất kỳ công ty chứng khoán nào và không thực
hiện giao dịch. Nó chỉ ghi chép. Nếu sau này có tính năng giao dịch thật,
ranh giới phải là: agent chuẩn bị lệnh → người xác nhận → người đặt.

VÌ SAO SỔ GIẤY ĐỦ (VÀ TỐT HƠN) ĐỂ ĐO HIỆU QUẢ
──────────────────────────────────────────────
Tiền thật không thêm thông tin nào về chất lượng tín hiệu — tín hiệu y hệt,
chỉ hậu quả khác. Ngược lại nó thêm nhiễu (trượt giá, khớp một phần, người
dùng tự can thiệp) khiến không tách được "tín hiệu sai" khỏi "thực thi kém".
Sổ giấy còn chạy song song cả rổ nên tích luỹ mẫu nhanh hơn nhiều lần.

QUAN HỆ VỚI BACKTEST
────────────────────
Backtest = đánh giấy trong QUÁ KHỨ: có ngay kết quả, nhưng dính hindsight
bias, survivorship bias và nguy cơ rò rỉ tương lai.
Sổ này = ghi tiến về phía TRƯỚC: miễn nhiễm với cả ba, đổi lại phải chờ.
Hai thứ bổ sung cho nhau.

BỐN NGUYÊN TẮC GHI CHÉP
───────────────────────
1. Bất biến — quyết định đã ghi thì không sửa. Sửa được thì nó thành câu
   chuyện tự kể, không phải bằng chứng.
2. Không nhìn trộm — tín hiệu sinh sau phiên T thì vào lệnh ở giá MỞ CỬA
   phiên T+1, không phải giá đóng cửa T.
3. Có phí — phí môi giới hai chiều + thuế bán. Bỏ qua thì mọi con số lạc quan.
4. Ghi CẢ quyết định không vào lệnh — nếu chỉ ghi lệnh đã mở thì chính sổ
   của bạn đã có thiên lệch chọn mẫu.
"""
from __future__ import annotations

import json
import sqlite3
from bisect import bisect_right
from pathlib import Path
from dataclasses import dataclass
from typing import Any, Optional, Protocol

from data_quality import EXCHANGE_LIMITS, now_vn
from vong_doi_lenh import KICH_SAN, KICH_TRAN

DB_PATH = "paper_trades.db"


class ProtectedLedgerError(RuntimeError):
    """Có thứ gì đó định ghi đè sổ lệnh thật bằng kết quả backtest."""


def guard_not_real_ledger(path: str, *, caller: str) -> None:
    """Chặn script tối ưu ghi đè `paper_trades.db`.

    Đã xảy ra ngày 12/08/2026: ba script tối ưu kết thúc bằng
    `os.remove("paper_trades.db")` rồi seed lại bằng vòng lãi cao nhất
    trong 20 vòng chạy trên cùng dữ liệu. Kết quả: 96/113 lệnh thật biến
    mất, vị thế ACB đang mở bị xoá, và bằng chứng duy nhất chưa bị tối ưu
    chạm vào bị thay bằng chính thứ nó phải dùng để kiểm chứng.

    Sổ lệnh thật là dữ liệu quan sát, không phải nơi chứa đầu ra của
    backtest. Kết quả in-sample phải đi vào file scratch riêng.

    Xem NGUYEN-TAC-DO-LUONG.md, bất biến 7.
    """
    import os as _os

    if _os.path.basename(str(path)) == _os.path.basename(DB_PATH):
        raise ProtectedLedgerError(
            f"{caller} định ghi vào sổ lệnh thật ({DB_PATH}). Bị chặn.\n"
            f"Sổ lệnh thật chỉ được ghi bởi paper_runner.py và run_daily.py.\n"
            f"Kết quả tối ưu phải ghi ra file scratch riêng.")


# ── Quy tắc mặc định ────────────────────────────────────────────────
BUY_THRESHOLD = 62          # khớp ngưỡng MUA của MasterConsensusAgent

#: Chốt lời cứng — TẮT, và tắt là hành vi đang chạy từ trước.
#:
#: Công tắc này KHÔNG dựng ra để bật lại. Nó dựng ra để câu hỏi "gỡ
#: chốt lời cứng đi là đúng hay sai" trở thành một câu hỏi ĐO ĐƯỢC:
#: chạy walk-forward hai lần trên đúng cùng dữ liệu, mỗi lần một bên.
#:
#: Vì sao cần: đo ngày 23/08/2026, 19/112 lệnh đã đóng trong sổ vẫn
#: mang `exit_reason = TAKE_PROFIT` — di sản của luật cũ — và toàn bộ
#: kỳ vọng dương của sổ (+0,792%) nằm ở đúng 19 dòng ấy. Nhưng xoá 19
#: dòng rồi tính lại KHÔNG mô phỏng được luật mới: dưới luật mới những
#: lệnh đó chạy tiếp và thoát bằng trailing stop. Chỉ có chạy lại cả
#: hai bên mới trả lời được.
#:
#: ĐÃ CHẠY (23/08/2026), hai lượt walk-forward đầy đủ:
#:   ngoai mau  TAT +0,616%/lenh · BAT +0,426%   chenh KTC chua 0
#:   alpha      TAT -0,008%      · BAT -0,006%   hai luat GIONG NHAU
#:   sigma      TAT  10,18%      · BAT   7,72%   TP giam phuong sai 24%
#: Gỡ chốt lời cứng không làm hỏng gì; phần kỳ vọng dôi ra là do giữ
#: lâu hơn 17% (20,3 so với 17,4 ngày), tức beta chứ không phải alpha.
#: Chi tiết: `docs/STATE.md`, mục 23/08/2026.
#:
#: Thứ tự kiểm giữ nguyên bất biến 3: SL kiểm TRƯỚC, nên khi cả hai
#: cùng chạm trong một phiên thì vẫn LẤY SL. `elif` là thứ bảo đảm
#: điều đó, không phải quy ước.
CHOT_LOI_CUNG = False

#: Dùng SL/TP suy từ cấu trúc giá (`muc_fibonacci`) thay cho SL theo ATR
#: và TP +20% cứng. **Mặc định TẮT — dựng ra để ĐO, không phải để bật.**
#:
#: Tiêu chí đọc ký trước: `docs/TIEU-CHI-DOC-TRUOC.md` mục **ĐO 9**.
#:
#: Ba điều đã khai TRƯỚC khi chạy, đừng đọc số mà quên chúng:
#:
#:   1. Fibonacci chỉ áp được cho ~14% rổ. Đo 15/09 trên cache: 80/125 mã
#:      dựng được mức, và 62/80 trong số đó KHÔNG vừa ngân sách rủi ro
#:      4-6,5%. Hai ca ấy đều rơi về ATR như cũ.
#:   2. Đổi SL là đổi luôn CỠ VỊ THẾ — `size = rủi ro / khoảng cách SL`.
#:      SL rộng hơn cho cỡ nhỏ hơn, vốn cam kết thấp hơn, và tập lệnh xáo.
#:   3. Một Δalpha LỚN ở cỡ mẫu này là dấu hiệu LỖI, không phải dấu hiệu
#:      tốt — quy tắc số 1, và bảng kết cục đã ký gọi đó là kết cục 3.
#:
#: Đọc cờ này qua THUỘC TÍNH MODULE (`paper_trading.DUNG_MUC_FIBONACCI`),
#: đừng `from ... import` — bản sao không thấy lượt gán của dụng cụ đo.
DUNG_MUC_FIBONACCI = False

# ── Ô C5 — NGƯỠNG MUA ĐỂ TRỐNG ──────────────────────────────────────
# Mặc định TẮT: hệ thống vẫn quét, vẫn chấm điểm, vẫn ghi quyết định, vẫn
# theo dõi và đóng các vị thế đang mở — nhưng KHÔNG mở vị thế mới.
#
# Vì sao không phải 50,0 và cũng không phải 62. Đo ngày 20/08/2026 trên 8
# trong 20 sổ còn sót của chính lần chạy sinh ra +636,11%:
#
#   win rate toàn dải ngưỡng 48→59   28,2% → 30,7%   (chênh 2,5 điểm)
#   tương quan ngưỡng ↔ số lệnh      −0,999
#   tương quan số lệnh ↔ vốn đỉnh    +0,990
#   ngưỡng 50 hơn ngưỡng 48          1,57/636 = 0,25%
#
# Ngưỡng KHÔNG cải thiện chất lượng chọn mã — win rate phẳng chứng minh
# điều đó, và nó còn cao hơn ở ngưỡng 58–59. Thứ ngưỡng điều khiển là số
# lệnh, và số lệnh điều khiển đòn bẩy. "Quán quân" chỉ là vòng ôm nhiều vị
# thế cùng lúc nhất. Thêm nữa: alpha in-sample +0,090% (KTC chứa 0) và
# alpha ngoài mẫu 07/08 là −0,63% (cũng chứa 0).
#
# Bật lại khi Phase 5D sinh ra một ngưỡng chọn trên khoảng A và đo trên
# khoảng B, A ∩ B = ∅. Không sớm hơn.
#
# Backtest và test PHẢI bật công tắc này — chúng tồn tại để đo chính logic
# vào lệnh. `cmd_seed` bật nó trong suốt lượt chạy.
# ── Ô C5 ĐÃ MỞ (24/08/2026) ─────────────────────────────────────────
#
# Lý do mở KHÔNG phải vì tìm thấy lợi thế. Mọi phép đo alpha đều chứa
# số 0: rho điểm cuối −0,019 · alpha walk-forward −0,011% · alpha sổ
# +0,090% · hai luật chốt lời giống hệt nhau.
#
# Lý do là ba điều đo được, cộng lại:
#
# 1. Cấu hình chạy TRỰC TIẾP chưa bao giờ được đo. Backtest đo một hệ
#    bị cắt tay chân — không có lịch sử TradingView và tin tức nên 2
#    agent là hằng số, 2 agent là công tắc ba nấc. Sáu agent đầy đủ chỉ
#    đo được TIẾN VỀ PHÍA TRƯỚC.
#
# 2. Chờ thêm dữ liệu không phải một lựa chọn. Cả 113 lệnh trong sổ
#    được ghi trong 258 giây ngày 07/08/2026 — sổ chưa bao giờ tích luỹ
#    một lệnh nào từ quét tiến về phía trước. Giữ đóng thì bằng chứng
#    tiến-về-trước đứng mãi ở 0 lệnh, không phải '113 và chờ thêm'.
#
# 3. Điều kiện mở lại ghi trong chính khối này ĐÃ ĐẠT: Phase 5D chọn
#    ngưỡng 62 trên khoảng A, đo trên khoảng B, A ∩ B = ∅. Thứ không đạt
#    là ý nghĩa thống kê — vốn chưa bao giờ nằm trong điều kiện. Siết
#    thêm sau khi đã thấy kết quả là tự đổi thước.
#
# BA THỨ PHẢI DỰNG TRƯỚC, và cả ba đã dựng:
#   • TRAN_VON_CAM_KET_PCT = 100 — sổ thật từng chạm 208% vốn cam kết
#   • run_daily NHẬP BUY_THRESHOLD thay vì cầm 50,0 song song với 62
#   • paper_metrics.dieu_kien_dong_lai() — điều kiện đóng lại nêu TRƯỚC
#
# ĐÓNG LẠI KHI: ≥60 lệnh tiến-về-trước đã đóng VÀ cận trên KTC 95% của
# kỳ vọng < 0. `paper_metrics.report()` in trạng thái này mỗi phiên quét.
# Đừng chế điều kiện khác sau khi đã nhìn số.
#
# Backtest và test PHẢI bật công tắc này — chúng tồn tại để đo chính
# logic vào lệnh. `cmd_seed` bật nó trong suốt lượt chạy.

# ── Ô C5 ĐÓNG LẠI (29/08/2026) ──────────────────────────────────────
#
# ĐÓNG BẰNG TAY. Không phải do điều kiện dưới đây kích hoạt — điều kiện
# đó chưa bao giờ đóng được gì. Xem `docs/STATE.md`, mục "GỐC RỄ CỦA
# CỔNG C5", nguyên nhân 4.
#
# Đo ngày 29/08/2026 trên sổ THẬT kéo từ Google Sheets — KHÔNG phải
# `paper_trades.db` ở máy cá nhân, file đó đứng yên từ 20/08:
#
#   Sheet 117 lệnh · lượt quét 28/08 21:13 là lượt đầu tiên chạy ngưỡng
#   62 trên đường tự động, và nó mở 4 lệnh ngay:
#   NAF 62 · STB 65 · TCB 63 · HUT 65 — cùng tín hiệu 2026-08-28, PENDING
#
# Ba điều buộc phải đóng ngay:
#
# 1. `dieu_kien_dong_lai()` báo 0/60 trong khi sổ đã có 4 lệnh cam kết.
#    Nó chỉ đếm lệnh ĐÃ ĐÓNG, nên lệnh đang chờ và đang mở vô hình với
#    chính phép kiểm sinh ra để canh chúng.
# 2. Điều kiện hiệu chuẩn để bắt kỳ vọng −2,5%/lệnh, trong khi mức bất
#    lợi đo được là alpha −0,927%/lệnh. Lệch 8 lần độ lớn: nó cần 11,4
#    năm để đạt 80% lực phát hiện, alpha cần 13 tháng.
# 3. Kể cả khi đạt, KHÔNG CÓ GÌ THI HÀNH. Nó chỉ thêm một câu chữ vào
#    `latest_daily_report.md` — một tệp zip lưu 14 ngày.
#
# CỜ NÀY KHÔNG HUỶ LỆNH PENDING. `fill_pending()` khớp bằng giá mở cửa
# phiên sau và không đọc cờ này — cơ chế ấy vẫn đúng, và bốn lệnh trên
# vẫn được giữ có chủ đích làm điểm dữ liệu tiến-về-trước đầu tiên. Cờ
# chỉ chặn lệnh MỚI.
#
# NHƯNG CÂU "chúng khớp sáng 31/08" LÀ SAI — sửa 02/09/2026. Đo sổ thật:
# cả bốn VẪN `PENDING`, `entry_price` là None. Không phải vì cơ chế hỏng,
# mà vì CHƯA HỀ CÓ PHIÊN NÀO SAU 28/08 để lấy giá mở cửa — 31/08, 01/09
# và 02/09 đều không có nến ở cả ba endpoint vnstock. `fill_pending` bỏ
# qua đúng theo thiết kế (`session_date <= signal_date`).
#   -> Kết quả tiến-về-trước ĐÃ ĐÓNG vẫn là 0. Xem `docs/STATE.md`, BƯỚC 11.
#
# MỞ LẠI KHI cả ba xong, không sớm hơn:
#   • điều kiện dừng đo bằng ALPHA khớp từng lệnh (bất biến 6), ngưỡng
#     suy từ lực phát hiện ở MỨC HIỆU ỨNG THẬT, và định giá cả sai lầm
#     loại II chứ không chỉ loại I;
#   • có nơi HÀNH ĐỘNG khi điều kiện đạt, kèm test chứng minh trạng thái
#     đổi — không phải chỉ thêm một dòng chữ;
#   • đã đo lệch điểm giữa gói vnstock miễn phí (CI, Streamlit Cloud) và
#     gói tài trợ (máy cá nhân). Chưa đo thì σ và nhịp lệnh dùng để hiệu
#     chuẩn là số của một hệ thống khác.
#
# ── MỞ LẠI 26/09/2026 — `docs/STATE.md` BƯỚC 125 ─────────────────────
#
# Người dùng chốt 25/09/2026 (BƯỚC 122): agent TỰ đặt lệnh ảo rồi học từ
# sổ, nên "không có lợi thế" là thông tin cho agent học, không phải lý
# do tắt agent. Ba điều kiện ở trên đều đã xong, mỗi cái có địa chỉ:
#   • điều kiện dừng đo bằng alpha, ngưỡng suy từ lực — BƯỚC 3; và nó
#     ĐẾM ĐƯỢC lệnh thật từ BƯỚC 123 (ngày 19 ký tự làm nó đếm 0);
#   • nơi hành động: `run_daily.thi_hanh_dieu_kien_dung` và chuông
#     `tools/canh_cong_c5.py`, cùng ngày 29/08/2026;
#   • lệch giữa hai gói vnstock — BƯỚC 2; và đường quét nay đọc
#     `run_daily.NGAY_LICH_SU` ngày lịch thay cho 60 — BƯỚC 6.
# Thêm hai điều kế hoạch 25/09 đòi trước khi mở: sổ ghi đúng thứ đã xảy
# ra (BƯỚC 123), và mốc xuất phát trung thực đã đo (ĐO 18, BƯỚC 124).
#
# Cờ này CHƯA SINH LỆNH NÀO lúc mở: đường chạy thật tạm ngừng cùng
# `vnstock` (BƯỚC 122), và workflow quét chỉ bật lại khi người dùng cho.
CHO_PHEP_MO_LENH_MOI = True

#: Ngay cong C5 duoc dong lai bang tay — moc de DOI CHIEU, khong phai
#: mot ghi chu. Khoi chu thich tren da noi ngay nay tu 29/08/2026, nhung
#: mot ngay nam trong chu thich thi khong ai kiem duoc.
#: `tools/canh_cong_c5.py::kiem_ro_ri` dung no de tra loi cau hoi khac
#: han cau hoi "ma nguon khai gi": KE TU MOC NAY CO VI THE MOI NAO DUOC
#: MO KHONG. Mo lai cong roi dong lan nua thi phai cap nhat ngay nay.
NGAY_DONG_CONG_C5 = "2026-08-29"

#: Ngay cong C5 duoc MO LAI lan gan nhat (BUOC 125). Cung vai voi mot
#: moc de doi chieu: dong cong lan nua ma quen doi `NGAY_DONG_CONG_C5`
#: thi `kiem_ro_ri` dem MOI lenh cua thoi gian mo thanh "ro ri". Co va
#: hai moc phai ke cung mot cau chuyen -- khoa boi
#: `tests/test_c5_noi_that.py::test_ngay_dong_mo_KHOP_voi_trang_thai_co`.
NGAY_MO_LAI_CONG_C5 = "2026-09-26"

#: Muc chat luong du lieu con DUNG DUOC de vao lenh.
#:
#: "OK" la sach; "WARN" la co dau hieu la nhung van dung duoc (sau khi noi
#: lai cache ngay 20/08, ca 71 ma cua ro deu 0% BLOCK va 11,3% WARN, toan
#: bo la PRICE_JUMP). Moi muc KHAC deu chan -- ke ca mot chuoi la khong
#: nam trong bang Severity, vi "khong biet muc nay la gi" phai nghieng ve
#: phia chan chu khong phai phia cho qua.
#:
#: Ban cu chan moi thu khac "OK", tuc gop WARN vao cung BLOCK. Ban truoc do
#: nua thi nhanh nay la CODE CHET vi packet luon mang "OK" cung.
MUC_CHAT_LUONG_DUNG_DUOC = frozenset({"OK", "WARN"})

# Lý do ghi vào sổ khi cổng chặn. Bản cũ nói "chờ Phase 5D chọn ngưỡng
# bằng walk-forward" — đã sai từ 24/08/2026: ngưỡng 62 CHÍNH LÀ kết quả
# của Phase 5D. Một lý do sai ghi vào 13.589 dòng quyết định thì mọi lần
# đọc lại sổ sau này đều đọc nhầm.
LY_DO_C5 = ("ô C5 ĐÓNG (29/08/2026) — đủ điều kiện vào lệnh nhưng hệ thống "
            "dừng mở vị thế mới cho tới khi điều kiện dừng được viết lại "
            "theo alpha VÀ có nơi thi hành nó")
#: Trần vốn cam kết cùng lúc, tính theo % tài khoản.
#:
#: Bất biến 7b: đường vốn nhân dồn từng lệnh vào TOÀN BỘ vốn hiện có.
#: Phép nhân đó chỉ đúng khi mỗi thời điểm có một lệnh mở. Nhiều lệnh
#: chồng lên nhau thì tổng vốn cam kết vượt 100% và con số cộng dồn
#: trở thành lợi nhuận của một tài khoản VAY ĐƯỢC.
#:
#: Trước 24/08/2026 KHÔNG có gì chặn — `Performance.avg_capital_deployed_pct`
#: chỉ BÁO CÁO sau khi việc đã rồi. Đo được:
#:     so lenh that      29% trung binh · 208% DINH
#:     walk-forward OOS 145% trung binh · 524% dinh
#: Đó đúng là cơ chế sinh ra +636,11% ngày 12/08/2026.
#:
#: Trần theo VỐN chứ không theo SỐ vị thế: `size_pct` chạy từ 5% tới
#: 33,3% tuỳ khoảng cách stop, nên đếm vị thế không ràng buộc được
#: thứ cần ràng buộc. Ở mức trung bình 18,8% thì 100% ≈ 5,3 vị thế.
TRAN_VON_CAM_KET_PCT = 100.0

LY_DO_TRAN_VON = ("vốn cam kết đã chạm trần — mở thêm là dùng đòn bẩy "
                  "(bất biến 7b)")

#: Lý do của dòng quyết định cho mã ĐANG GIỮ. Hai chỗ ghi nó —
#: `consider_entry` và `paper_runner.run_session` (BƯỚC 146) — nên nó là
#: một hằng: bảng chấm bóng lọc theo đúng chuỗi này.
LY_DO_DANG_GIU = "đã có vị thế đang mở"

#: Nghỉ sau lệnh LỖ — ĐO 30 (BƯỚC 221; khai trước ở `docs/TIEU-CHI-DOC-TRUOC.md`).
#: > 0 thì `consider_entry` KHÔNG mở lại CÙNG mã khi ngày tín hiệu rơi trong
#: [ngày ra ; ngày ra + N ngày LỊCH] của một lệnh CLOSED có giá ra < giá vào
#: (mọi lý do ra). 0 = TẮT, và tắt là hành vi đang chạy: đường chạy thật không
#: đổi. Lượt B của ĐO 30 đặt 7 TRONG TIẾN TRÌNH (`tools/do30_nghi_sau_lo.py`),
#: không sửa nguồn — cùng lối `tools/do1_chi_phi_thuc_thi.py` đặt cờ trượt giá.
NGHI_SAU_LO_NGAY = 0

#: Tiền tố lý do ghi sổ khi cổng nghỉ-sau-lỗ chặn; ngày ra của lệnh lỗ đứng sau.
LY_DO_NGHI_SAU_LO = "nghỉ sau lệnh lỗ"

#: Lọc IMOM nhóm thấp — ĐO 31 (BƯỚC 223; khai trước ở `docs/TIEU-CHI-DOC-TRUOC.md`).
#: > 0 thì `consider_entry` KHÔNG mở mã có phân vị IMOM 12 tháng (`imom.py`) tại ngày
#: tín hiệu ≤ giá trị này; IMOM thiếu thì không chặn. 0 = TẮT, và tắt là hành vi đang
#: chạy: đường chạy thật không đổi, `imom` không được nạp. Lượt B của ĐO 31 đặt 0,20
#: TRONG TIẾN TRÌNH (`tools/do31_loc_imom.py`), không sửa nguồn.
LOC_IMOM_PHAN_VI = 0

#: Tiền tố lý do ghi sổ khi cổng lọc IMOM chặn; phân vị của mã đứng sau.
LY_DO_LOC_IMOM = "lọc IMOM nhóm thấp"


def phan_vi_imom_bi_loc(symbol: str, signal_date: str,
                        phan_vi: float | None = None) -> Optional[float]:
    """Phân vị IMOM của `symbol` tại ngày tín hiệu nếu nó ≤ `phan_vi` (bị lọc);
    None nếu không bị lọc hoặc IMOM thiếu — và None ngay, KHÔNG nạp `imom` hay đọc cache,
    khi cổng TẮT (0). ĐO 31, BƯỚC 223.

    `phan_vi` — ngưỡng; thiếu thì lấy `CauHinhVao.tu_module().loc_imom_phan_vi` (BƯỚC 239:
    chữ ký cũ gọi không tham số vẫn chạy đúng như trước)."""
    if phan_vi is None:
        phan_vi = CauHinhVao.tu_module().loc_imom_phan_vi
    if phan_vi <= 0:
        return None
    import imom
    pv = imom.phan_vi_mac_dinh(symbol, str(signal_date)[:10])
    return pv if pv is not None and pv <= phan_vi else None

#: Lý do ghi sổ khi cổng VN-INDEX chặn. Một hằng để dụng cụ ĐO 32 đếm theo đúng chuỗi.
LY_DO_VNI = "VN-INDEX nằm dưới MA50 (Downtrend/Điều chỉnh - Giữ 100% tiền mặt)"

#: Cổng VN-INDEX — ĐO 32 (BƯỚC 224; khai trước ở `docs/TIEU-CHI-DOC-TRUOC.md`).
#: True là hành vi đang chạy: `consider_entry` hỏi `market_filter.is_vni_bullish`, kể cả
#: phép kiểm cache quá hạn (ô C1) nằm trong nó. False = BỎ QUA hẳn cổng ấy — chỉ dùng
#: trong lượt đo: lượt B, C của ĐO 32 đặt TRONG TIẾN TRÌNH (`tools/do32_do_rong.py`),
#: không sửa nguồn. Đường chạy thật giữ True.
CONG_VNI_BAT = True

#: Cổng độ rộng thị trường — ĐO 32 (BƯỚC 224). > 0 thì `consider_entry` KHÔNG mở lệnh khi
#: tỉ lệ mã của cache đóng cửa ≥ MA50 của chính nó (`do_rong.py`) tại ngày tín hiệu NHỎ
#: HƠN giá trị này; độ rộng thiếu thì không chặn. 0 = TẮT, và tắt là hành vi đang chạy:
#: đường chạy thật không đổi, `do_rong` không được nạp. Lượt B của ĐO 32 đặt 0,50.
DO_RONG_NGUONG = 0

#: Tiền tố lý do ghi sổ khi cổng độ rộng chặn; độ rộng tại ngày tín hiệu đứng sau.
LY_DO_DO_RONG = "độ rộng thị trường thấp"


def do_rong_bi_chan(signal_date: str, nguong: float | None = None,
                    nguon: "NguonThiTruong | None" = None) -> Optional[float]:
    """Độ rộng thị trường tại ngày tín hiệu nếu nó < `nguong` (bị chặn); None nếu
    không bị chặn hoặc độ rộng thiếu — và None ngay, KHÔNG nạp `do_rong` hay đọc cache,
    khi cổng TẮT (0). ĐO 32, BƯỚC 224.

    `nguong` — thiếu thì lấy `CauHinhVao.tu_module().do_rong_nguong`. `nguon` — nguồn độ
    rộng TIÊM ĐƯỢC (BƯỚC 239); thiếu thì `do_rong.do_rong_mac_dinh` như trước."""
    if nguong is None:
        nguong = CauHinhVao.tu_module().do_rong_nguong
    if nguong <= 0:
        return None
    if nguon is None:
        import do_rong
        dr = do_rong.do_rong_mac_dinh(str(signal_date)[:10])
    else:
        dr = nguon.do_rong(str(signal_date)[:10])
    return dr if dr is not None and dr < nguong else None

#: Chốt sụt giảm của sổ — ĐO 33 (BƯỚC 226; khai trước ở `docs/TIEU-CHI-DOC-TRUOC.md`).
#: > 0 thì `consider_entry` KHÔNG mở lệnh khi sổ đang đóng băng: vốn đã chốt (lệnh ra TRƯỚC
#: ngày tín hiệu, công thức `paper_metrics.compute`) tụt hơn giá trị này so với đỉnh thì chặn
#: `CHOT_SUT_GIAM_PHIEN` phiên rồi đặt lại đỉnh (`chot_sut_giam.py`). 0 = TẮT, và tắt là hành vi
#: đang chạy: đường chạy thật không đổi, `chot_sut_giam` không được nạp. Lượt B của ĐO 33 đặt
#: 0,15 TRONG TIẾN TRÌNH (`tools/do33_chot_sut_giam.py`), không sửa nguồn.
CHOT_SUT_GIAM_NGUONG = 0
CHOT_SUT_GIAM_PHIEN = 20

#: Tiền tố lý do ghi sổ khi sổ đang đóng băng; mức sụt và phiên bắt đầu đứng sau.
LY_DO_CHOT_SUT_GIAM = "chốt sụt giảm của sổ"

#: Số vị thế MỤC TIÊU nắm đồng thời. ĐÂY LÀ QUYẾT ĐỊNH ĐO LƯỜNG, KHÔNG PHẢI
#: QUYẾT ĐỊNH LỢI NHUẬN — đọc kỹ trước khi vặn.
#:
#: `IR = TC × IC × √BR`. Nếu IC ≈ 0 thì IR = 0 bất kể BR: thêm vị thế KHÔNG
#: tạo ra alpha từ hư không. Cái nó làm là chia trung bình trên nhiều mẫu
#: hơn, tức thu hẹp nhiễu quanh alpha ĐANG CÓ. Alpha đo được ngày 31/08/2026
#: là −0,370% (chế độ theo ngày, vùng IS). Cần gạt này làm câu trả lời tới
#: NHANH HƠN, không phải ĐẸP HƠN.
#:
#: Lý do làm nó: trần vốn chặn theo thứ tự đến trước, nên nó loại đúng các
#: CỤM tín hiệu — mà cụm nổ ra lúc thị trường mạnh. Đo được: 820 lệnh khi
#: không có trần, 214 khi trần chặn thật. Trần đang cắt vào phần ngon.
#: Chi tiết: `docs/STATE.md`, mục "BƯỚC 8".
SO_VI_THE_MUC_TIEU = 15

#: Cỡ vị thế trung bình để đạt mục tiêu đó dưới trần vốn.
CO_MUC_TIEU_PCT = TRAN_VON_CAM_KET_PCT / SO_VI_THE_MUC_TIEU

#: Khoảng cách stop TRUNG VỊ — ĐO ĐƯỢC, không giả định. 820 lệnh trên vùng
#: IS ngày 31/08/2026: trung vị 0,0515 · trung bình 0,0543 · min 0,0028 ·
#: max 0,1375. Dùng TRUNG VỊ vì phân phối lệch phải.
#:
#: Con số này là ẢNH CHỤP của `RiskManagementAgent._sl_fraction` hiện tại
#: (`max(0.04, min(0.065, atr_fraction * 2))`). Sửa luật stop thì PHẢI đo
#: lại đây, nếu không số vị thế thật trôi khỏi mục tiêu mà không ai thấy.
SL_TRUNG_VI = 0.0515

#: Rủi ro mỗi lệnh — SUY RA từ ba con số trên. Trước 31/08/2026 nó là hằng
#: số 1,0 gõ thẳng trong `consider_entry`, cho cỡ trung bình 18,7% và
#: 4,2 vị thế đồng thời.
RUI_RO_MOI_LENH_PCT = CO_MUC_TIEU_PCT * SL_TRUNG_VI

#: Sàn và trần cỡ vị thế, cũng suy ra. Hai chốt cũ là 5,0 và 33,3 — với cỡ
#: mục tiêu 6,67% thì trần 33,3 cho phép MỘT lệnh ăn năm suất, còn sàn 5,0
#: bằng 75% cỡ trung bình nên nó ghì mọi lệnh stop rộng lên gần mức trung
#: bình. Để nguyên hai chốt đó thì đổi `RUI_RO_MOI_LENH_PCT` không tới đích.
CO_TOI_THIEU_PCT = round(CO_MUC_TIEU_PCT / 2, 1)
CO_TOI_DA_PCT = round(CO_MUC_TIEU_PCT * 2, 1)


#: Mô phỏng trượt giá, lô chẵn, biên độ và khớp một phần.
#:
#: `truot_gia.py` và `vong_doi_lenh.py` có từ lâu, có 29 test, và cho
#: tới 24/08/2026 KHÔNG file nào ngoài test của chính chúng import —
#: hai module mồ côi. Sổ lệnh vẫn coi mọi lệnh khớp TOÀN BỘ, NGAY, ở
#: đúng giá mong muốn. Cuối mỗi báo cáo có một câu cảnh báo về trượt
#: giá; câu đó đúng nhưng nó là lời cảnh báo, không phải phép đo.
#:
#: Bật lên thì MỌI chỉ số sẽ xấu đi. Đó là dấu hiệu ĐÚNG — con số đang
#: tiến gần thực tế, không phải chiến lược vừa tệ đi.
#:
#: BẬT từ 24/08/2026, sau khi đo hai lượt walk-forward đầy đủ trên cùng
#: dữ liệu. Giá phải trả, ổn định ở MỌI ngưỡng in-sample:
#:
#:     nguong   TAT      BAT      chenh
#:        45  +0,305   -0,141    -0,446
#:        50  +0,548   +0,116    -0,432
#:        55  +0,721   +0,300    -0,421
#:        62  +1,310   +0,888    -0,422
#:
#: −0,43 điểm phần trăm mỗi lệnh, gần như bằng nhau ở mọi ngưỡng — đó
#: là dấu hiệu mô hình hành xử đúng: chi phí thực thi là chi phí MỖI
#: LỆNH, không co giãn theo độ chọn lọc.
#:
#: NGOÀI MẪU thì nó đổi KẾT LUẬN, không chỉ đổi con số:
#:     TAT  390 lenh  ky vong +0,614%  alpha -0,011%  KTC chua 0
#:     BAT  385 lenh  ky vong -0,291%  alpha -0,927%  KTC [-1,689;-0,076]
#: Đây là kết quả CÓ Ý NGHĨA THỐNG KÊ đầu tiên của dự án, và nó âm.
#:
#: Mọi con số đo TRƯỚC 24/08/2026 trong docs đều KHÔNG có chi phí thực
#: thi. Đọc chúng thì phải trừ hao khoảng 0,43 điểm phần trăm mỗi lệnh.
MO_PHONG_TRUOT_GIA = True

#: Vốn danh mục giả định, đơn vị VNĐ. CHỈ dùng để đổi `size_pct` sang
#: SỐ CỔ PHIẾU — mà số cổ phiếu là thứ quyết định tác động thị trường
#: (`√(khối lượng lệnh / khối lượng nến)`).
#:
#: Đây là GIẢ ĐỊNH, không phải số đo, và nó điều khiển kết quả: danh
#: mục lớn gấp 100 lần thì tác động lớn gấp 10. Sổ lệnh không có khái
#: niệm vốn tuyệt đối (`paper_metrics` nhân dồn theo % nên không cần),
#: nên con số này phải nêu ra chứ không suy được từ đâu.
VON_DANH_MUC_VND = 1_000_000_000

LY_DO_TU_CHOI_LENH = "sàn từ chối lệnh"

#: Lệnh mua chờ khớp gặp phiên KỊCH TRẦN một giá (`vong_doi_lenh.khoa_bien`):
#: trắng bên bán, không khớp được — ĐO 28, BƯỚC 209. Lý do RIÊNG để đếm được.
LY_DO_KICH_TRAN = "kịch trần một giá — trắng bên bán"
#: `_lenh_dat_san` trả hằng này khi cắt lỗ chạm ở phiên KỊCH SÀN một giá: vị thế
#: chờ phiên mở khoá, và `evaluate_open` cũng không nâng stop ở phiên ấy (ĐO 28).
CHO_PHIEN_MO_KHOA = "CHO_PHIEN_MO_KHOA"

#: Biên kiểm GIÁ MỞ CỬA lúc khớp lệnh VÀO — biên độ RỘNG NHẤT của mọi sàn,
#: SUY RA từ `data_quality.EXCHANGE_LIMITS`, không gõ tay.
#:
#: Giá mở cửa trong dữ liệu là giá sở ĐÃ KHỚP, nên nó luôn nằm trong biên
#: độ thật của sàn — kiểm nó bằng ±7% của HOSE chỉ sinh lệnh bị từ chối
#: oan: 4 mã HNX + 3 mã UPCoM của rổ, 23 phiên làm tròn 7,00–7,09% ở mã
#: HOSE trong cache, BSR/VTP hồi còn ở UPCoM. Vượt biên rộng nhất thì
#: không sàn nào khớp được: đó là lỗi dữ liệu hoặc sự kiện doanh nghiệp
#: chưa điều chỉnh giá (MBB · SSI 10/08/2026). `docs/STATE.md` BƯỚC 136.
#:
#: Phần dư đã biết: UPCoM lấy tham chiếu là giá BÌNH QUÂN phiên trước, còn
#: ở đây tham chiếu là giá đóng cửa — 4 phiên UPCoM trong cache lệch > 15%
#: so với đóng cửa mà vẫn hợp lệ, và vẫn bị chặn.
BIEN_DO_KIEM_GIA_MO = max(EXCHANGE_LIMITS.values())

EXIT_SIGNAL_THRESHOLD = 45  # điểm rơi xuống dưới mức này -> đóng theo nguyên tắc
MAX_HOLD_SESSIONS = 60      # trần thời gian nắm giữ

#: LUẬT T+2 Ở SỔ ẢO (BƯỚC 347): lệnh mua khớp từ ngày này trở đi chỉ bán được khi cổ phiếu
#: đã về. T+1 không bán được gì; T+2 chỉ lệnh đặt sẵn (cắt lỗ, chốt lời cứng) khớp, ở
#: `min(SL, giá đóng cửa)`; từ T+3 như cũ. Lệnh mua khớp TRƯỚC ngày này giữ luật cũ, nên sổ
#: đã có và mọi phát lại quá khứ không đổi. Chỉ `CauHinhVao.tu_module()` đọc hằng này.
T2_TU_NGAY = "2026-12-28"
#: Hai mốc của phép đo: phủ MỌI lệnh mua (walk-forward mặc định) và tắt hẳn (lượt đối
#: chứng `--khong-t2`; thị trường giả mang ngày 2100, không lịch phiên nào phủ).
T2_MOI_LENH = "0000-00-00"
T2_TAT = "9999-12-31"
#: Phiên thứ mấy sau phiên mua thì lệnh đặt sẵn khớp được, và thì lệnh bán theo tín hiệu,
#: theo trần thời gian hay do người dùng bấm khớp được (ở giá mở cửa).
T2_PHIEN_DAT_SAN = 2
T2_PHIEN_BAN = 3

#: Luật VÀO của một cấu hình: `MO_CUA_SAU` là đường thật (khớp ở giá mở cửa phiên sau tín hiệu);
#: `KE_HOACH_B6` dành cho Lát 4 của C1 (`docs/thiet-ke-c1-san-dau.md` mục 7). Là CỜ CHỌN — đối
#: tượng `luat_khop` truyền cho `fill_pending` được dựng ở bộ phát lại, không nằm trong cấu hình.
LUAT_VAO = ("MO_CUA_SAU", "KE_HOACH_B6")


@dataclass(frozen=True)
class CauHinhVao:
    """Mọi cờ của luật VÀO / RA mà bộ máy sổ lệnh đọc, gom thành MỘT giá trị bất biến
    (BƯỚC 239, Lát 1 của C1; `docs/thiet-ke-c1-san-dau.md` mục 5).

    Tên trường = tên cờ ở nguồn, chữ thường. Bộ máy đọc `cau_hinh.<trường>`, KHÔNG đọc tên
    cờ module trần — sân đấu (Lát 2+) chạy nhiều tài khoản cùng lúc, mỗi tài khoản một cấu hình,
    điều không thể làm khi cờ là biến toàn cục. Mặc định (`cau_hinh=None`) là `tu_module()`, tức
    CHÍNH các biến module bên dưới, đọc LÚC GỌI: mọi nơi đặt cờ bằng gán biến module
    (`tools/do30_nghi_sau_lo.py` … `tools/do33_chot_sut_giam.py`, `run_daily`, `monkeypatch` của
    test) vẫn đúng nghĩa. Gác AST (`tests/test_cau_hinh_vao.py`): cờ chỉ được đọc ở `tu_module()`.
    """
    cho_phep_mo_lenh_moi: bool
    buy_threshold: float
    tran_von_cam_ket_pct: float
    cong_vni_bat: bool
    do_rong_nguong: float
    nghi_sau_lo_ngay: int
    loc_imom_phan_vi: float
    chot_sut_giam_nguong: float
    chot_sut_giam_phien: int
    exit_signal_threshold: float
    max_hold_sessions: int
    chot_loi_cung: bool
    t2_tu_ngay: str
    luat_vao: str = "MO_CUA_SAU"

    def __post_init__(self) -> None:
        if self.luat_vao not in LUAT_VAO:
            raise ValueError(f"luat_vao={self.luat_vao!r}: chỉ nhận {LUAT_VAO}")

    @classmethod
    def tu_module(cls) -> "CauHinhVao":
        """Cấu hình = giá trị HIỆN TẠI của các cờ module. Chỗ DUY NHẤT trong `paper_trading`
        đọc tên cờ trần (ngoài khai báo và phép suy `CO_MUC_TIEU_PCT`)."""
        return cls(
            cho_phep_mo_lenh_moi=CHO_PHEP_MO_LENH_MOI,
            buy_threshold=BUY_THRESHOLD,
            tran_von_cam_ket_pct=TRAN_VON_CAM_KET_PCT,
            cong_vni_bat=CONG_VNI_BAT,
            do_rong_nguong=DO_RONG_NGUONG,
            nghi_sau_lo_ngay=NGHI_SAU_LO_NGAY,
            loc_imom_phan_vi=LOC_IMOM_PHAN_VI,
            chot_sut_giam_nguong=CHOT_SUT_GIAM_NGUONG,
            chot_sut_giam_phien=CHOT_SUT_GIAM_PHIEN,
            exit_signal_threshold=EXIT_SIGNAL_THRESHOLD,
            max_hold_sessions=MAX_HOLD_SESSIONS,
            chot_loi_cung=CHOT_LOI_CUNG,
            t2_tu_ngay=T2_TU_NGAY,
            luat_vao="MO_CUA_SAU")


def dung_cau_hinh(cau_hinh: "CauHinhVao | None") -> "CauHinhVao":
    """`cau_hinh` nếu có; không thì `CauHinhVao.tu_module()` (hành vi trước BƯỚC 239)."""
    return CauHinhVao.tu_module() if cau_hinh is None else cau_hinh


class LichKhongPhu(RuntimeError):
    """Không đếm được phiên giữa hai ngày: luật T+2 không đoán."""


def so_phien_sau(ngay_mua: str, ngay: str, lich_phien: "tuple[str, ...] | None" = None) -> int:
    """Số phiên thị trường trong khoảng (`ngay_mua`, `ngay`].

    `lich_phien` — ngày phiên tăng dần mà bên gọi tự dựng (walk-forward: hợp ngày nến của dữ
    liệu đang chạy). Thiếu thì lịch phiên công bố (`lich_giao_dich`). Ngoài phạm vi thì NỔ.
    """
    a, b = str(ngay_mua)[:10], str(ngay)[:10]
    if lich_phien is None:
        from lich_giao_dich import cac_phien
        phien = cac_phien(a, b)
        if phien is None:
            raise LichKhongPhu(
                f"không đếm được phiên {a} -> {b}: ngoài lịch phiên công bố, cần thêm năm mới "
                "vào `lich_giao_dich.NGAY_NGHI`")
        return len(phien)
    if not lich_phien or a < lich_phien[0] or b > lich_phien[-1]:
        raise LichKhongPhu(f"không đếm được phiên {a} -> {b}: ngoài lịch phiên của lượt chạy")
    return bisect_right(lich_phien, b) - bisect_right(lich_phien, a)


def phien_thu(ngay_mua: str, so: int) -> Optional[str]:
    """Phiên thứ `so` sau `ngay_mua` theo lịch công bố; None khi lịch không phủ tới đó."""
    from datetime import date, timedelta

    from lich_giao_dich import co_phien
    d, con = date.fromisoformat(str(ngay_mua)[:10]), so
    while con > 0:
        d += timedelta(days=1)
        co = co_phien(d.isoformat())
        if co is None:
            return None
        if co:
            con -= 1
    return d.isoformat()


def ban_duoc_luc_mo_cua(sau_mua: Optional[int]) -> bool:
    """Ở phiên thứ `sau_mua` sau phiên mua, lệnh bán có khớp được ở GIÁ MỞ CỬA không (None = lệnh
    mua trước mốc T+2). MỘT chỗ cho `fill_closing` và trần vốn: hai công thức là lệch nhau (lỗi 220)."""
    return sau_mua is None or sau_mua >= T2_PHIEN_BAN


def ban_o_phien_dat_san(ngay_mua, ngay_ra, cau_hinh: "CauHinhVao | None" = None) -> bool:
    """Lệnh theo luật T+2 mà bán ở đúng phiên T+2 — phiên chỉ lệnh đặt sẵn bán được."""
    if str(ngay_mua or "")[:10] < dung_cau_hinh(cau_hinh).t2_tu_ngay:
        return False
    return so_phien_sau(ngay_mua, ngay_ra) == T2_PHIEN_DAT_SAN


class NguonThiTruong(Protocol):
    """Hai nguồn thị trường mà cổng vào lệnh hỏi, TIÊM ĐƯỢC (BƯỚC 239). Mặc định (`None`) là
    `market_filter.is_vni_bullish` và `do_rong.do_rong_mac_dinh` — đọc cache toàn cục, kể cả
    để `CacheQuaHanError` đi ra ngoài. Sân đấu tiêm nguồn riêng để phát lại một ngày cũ
    mà không phụ thuộc cache lúc chạy. IMOM và chốt sụt giảm CHƯA tiêm được (Lát 2+)."""

    def vni_tren_ma50(self, ngay: str) -> bool: ...

    def do_rong(self, ngay: str) -> Optional[float]: ...

# Chi phí thị trường VN (điều chỉnh theo công ty chứng khoán của bạn)
BROKER_FEE_PCT = 0.0015     # 0,15% mỗi chiều — CẬN DƯỚI của dải bán lẻ
SELL_TAX_PCT = 0.001        # 0,1% thuế trên giá trị bán

#: Phí Sở giao dịch, 0,03% MỖI CHIỀU. Khoản này bị bỏ sót từ đầu — bảng
#: phí của công ty chứng khoán tách riêng nó với hoa hồng, nên đọc lướt
#: thì chỉ thấy hai dòng. Nó nhỏ (0,06% một vòng) nhưng đi cùng chiều với
#: mọi khoản khác: làm kết quả XẤU đi, tức đúng chiều an toàn theo quy
#: tắc số 1.
#:
#: Lưu ý khi đọc `BROKER_FEE_PCT`: 0,15% là cận DƯỚI của dải bán lẻ thật
#: (0,15–0,35% mỗi chiều). Vòng đủ ở đây là 0,46%; với công ty đắt hơn có
#: thể tới 0,76%. Con số trong repo vì thế vẫn LẠC QUAN, không bi quan.
EXCHANGE_FEE_PCT = 0.0003


class Status:
    PENDING = "PENDING"     # đã có tín hiệu vào, chờ giá mở cửa phiên sau
    OPEN = "OPEN"
    CLOSING = "CLOSING"     # đã có tín hiệu ra, chờ giá mở cửa phiên sau
    CLOSED = "CLOSED"
    # Lệnh chờ không khớp được (sàn/thanh khoản). GIỮ dòng chứ không xoá:
    # xoá làm `trades` co lại, `sheets_store.push` từ chối đẩy, lượt sau kéo
    # lệnh chờ về rồi khớp TRỄ một phiên (BƯỚC 136). Không phải CLOSED: nó
    # chưa bao giờ là một giao dịch, nên không phép đo nào được đếm nó.
    HUY = "HUY"


class ExitReason:
    STOP_LOSS = "STOP_LOSS"
    TAKE_PROFIT = "TAKE_PROFIT"
    SIGNAL_REVERSED = "SIGNAL_REVERSED"
    MAX_HOLD = "MAX_HOLD"
    #: Hết dữ liệu của mã đó trong lượt mô phỏng — KHÔNG phải một quy
    #: tắc giao dịch. Chỉ `walkforward._mo_phong` sinh ra lý do này;
    #: đường chạy thật không bao giờ hết dữ liệu.
    HET_DU_LIEU = "HET_DU_LIEU"


def _lay_cot(r: Any, ten: str):
    """Đọc một cột có thể KHÔNG tồn tại trong hàng.

    `sqlite3.Row` ném `IndexError` chứ không trả None khi thiếu cột,
    và sổ cũ hơn schema hiện tại thì thiếu thật. Trả None ở đây là
    trung thực — "không biết" — chứ không phải nuốt lỗi: hàm gọi
    (`lo_ghi_hang_loat`) coi None là không kết luận được.
    """
    try:
        return r[ten]
    except (IndexError, KeyError):
        return None


@dataclass
class Trade:
    id: int
    symbol: str
    signal_date: str
    entry_date: Optional[str]
    entry_price: Optional[float]
    exit_date: Optional[str]
    exit_price: Optional[float]
    exit_reason: Optional[str]
    stop_loss: float
    take_profit: float
    size_pct: float
    entry_score: int
    status: str
    #: Dấu thời gian LÚC GHI VÀO ĐĨA (epoch giây) — khác hẳn
    #: `signal_date` là ngày mô phỏng. Chênh lệch giữa hai thứ này
    #: là thứ duy nhất phân biệt một sổ tích luỹ tiến về phía trước
    #: với một sổ sinh ra từ một lượt mô phỏng. Xem
    #: `paper_metrics.lo_ghi_hang_loat()`.
    created_at: Optional[float] = None

    def gross_return_pct(self) -> Optional[float]:
        if self.entry_price and self.exit_price:
            return (self.exit_price - self.entry_price) / self.entry_price * 100
        return None

    def net_return_pct(self) -> Optional[float]:
        """Lợi nhuận sau phí — con số duy nhất đáng tin."""
        g = self.gross_return_pct()
        if g is None:
            return None
        cost = ((BROKER_FEE_PCT + EXCHANGE_FEE_PCT) * 2 + SELL_TAX_PCT) * 100
        return g - cost


class PaperTradingJournal:
    """Sổ lệnh giấy, lưu SQLite. Bảng quyết định chỉ-thêm."""

    def __init__(self, path: str = DB_PATH, *,
                 cho_phep_so_that: bool = False) -> None:
        """Mở sổ. Mở `paper_trades.db` phải khai báo `cho_phep_so_that=True`.

        Mặc định TỪ CHỐI. Bản cũ đặt gác ở phía người gọi —
        `guard_not_real_ledger(SCRATCH_DB, ...)` — nên nó chỉ được gọi ở
        3/7 script tối ưu, và mỗi lần đều truyền hằng số tên file scratch,
        tức không bao giờ có thể kích hoạt. Gác ở phía người gọi là lời tự
        khai; gác ở đây là cái cửa, và script viết sau này cũng phải đi qua.
        """
        if not cho_phep_so_that:
            import sys as _sys
            try:
                nguoi_goi = Path(_sys._getframe(1).f_code.co_filename).name
            except Exception:
                nguoi_goi = "?"
            guard_not_real_ledger(path, caller=nguoi_goi)
        self.duong_dan = str(path)
        #: Lịch phiên để đếm T+2; None = lịch công bố (`lich_giao_dich`). Walk-forward gán
        #: hợp ngày nến của dữ liệu đang chạy, vì dữ liệu cũ hơn lịch công bố (BƯỚC 347).
        self.lich_phien: Optional[tuple[str, ...]] = None
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA synchronous = OFF;")
        self.db.execute("PRAGMA journal_mode = MEMORY;")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS decisions (
              seq INTEGER PRIMARY KEY AUTOINCREMENT,
              at REAL, symbol TEXT, signal_date TEXT,
              score INT, recommendation TEXT, acted INT,
              skip_reason TEXT, components TEXT, reasons TEXT,
              data_quality TEXT
            );
            CREATE TABLE IF NOT EXISTS trades (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              symbol TEXT, exchange TEXT,
              signal_date TEXT, entry_date TEXT, entry_price REAL,
              exit_date TEXT, exit_price REAL, exit_reason TEXT,
              stop_loss REAL, take_profit REAL, size_pct REAL,
              entry_score INT, entry_recommendation TEXT,
              components TEXT, reasons TEXT,
              status TEXT, created_at REAL
            );
            CREATE INDEX IF NOT EXISTS idx_trades_symbol ON trades(symbol, status);
        """)
        # Nhật ký "vì sao" (BƯỚC 134). Người dùng chốt 27/09/2026: CHỈ sổ THẬT
        # ghi — backtest/walkforward mở sổ không cờ, nên không phép đo nào đổi.
        # Bảng thì sổ nào cũng có (rỗng), để đẩy/kéo Sheets khỏi phải rẽ nhánh.
        from nhat_ky_vi_sao import DDL_NHAT_KY
        self.ghi_nhat_ky = bool(cho_phep_so_that)
        self.db.execute(DDL_NHAT_KY)
        # Kế hoạch vào lệnh ghi lúc quét (BƯỚC 195, B6 phần 2): cùng luật với
        # nhật ký — bảng sổ nào cũng có, CHỈ sổ thật ghi (`ghi_ke_hoach`).
        from so_ke_hoach import DDL_KE_HOACH
        self.db.execute(DDL_KE_HOACH)
        self.db.commit()

    # ─────────────────── Ghi quyết định (kể cả không vào lệnh) ────────
    def record_decision(self, symbol: str, signal_date: str, result: dict,
                        acted: bool, skip_reason: str = "") -> None:
        self.db.execute(
            "INSERT INTO decisions (at, symbol, signal_date, score, recommendation,"
            " acted, skip_reason, components, reasons, data_quality)"
            " VALUES (?,?,?,?,?,?,?,?,?,?)",
            (now_vn().timestamp(), symbol, signal_date,
             int(result.get("final_score", 0)), result.get("recommendation", ""),
             1 if acted else 0, skip_reason,
             json.dumps(result.get("score_breakdown", {}), ensure_ascii=False),
             json.dumps(result.get("key_reasons", []), ensure_ascii=False),
             result.get("data_quality", "")))
        self.db.commit()

    def nen_da_xu_ly(self, symbol: str, signal_date: str) -> Optional[dict]:
        """Dòng quyết định CUỐI của (mã, ngày nến), hoặc None nếu nến này CHƯA được xử lý — dấu
        "đã xử lý" của đường quét THẬT (BƯỚC 241, lỗi 196).

        Vì sao có hàm này: Actions quét 2–3 lần mỗi ngày và mỗi lượt sau giờ đóng cửa xử lý CÙNG
        MỘT nến đã đóng. `evaluate_open` không lặp lại được: lượt 1 nâng cắt lỗ theo giá đóng cửa
        của nến, lượt 2 xét đáy của CHÍNH nến ấy với cắt lỗ mới và cắt lệnh — trái bất biến 3
        (cắt lỗ dời chỉ có hiệu lực từ phiên sau). Người gọi (`run_daily`) bỏ qua mã đã có dấu.

        Dấu = một dòng `decisions` của (mã, ngày 10 ký tự). Mọi đường của `paper_runner.buoc_phien`
        trên sổ THẬT ghi đúng một dòng như vậy ở cuối lượt xử lý: mã chưa giữ → `consider_entry` ghi
        mọi nhánh (vào lệnh, bị cổng chặn, trần vốn); mã đang giữ → dòng "đã có vị thế" (từ BƯỚC 146,
        CHỈ sổ thật). Lượt nổ giữa chừng không ghi dòng nào nên lượt sau xử lý bù. Sổ không phải sổ
        thật (`ghi_nhat_ky` tắt) không ghi dòng cho mã đang giữ nên KHÔNG có dấu: trả None.
        Tên cột `signal_date` ở sổ cũ có thể mang giờ: so `substr(…, 1, 10)` (HANDOFF mục 3, ràng buộc 1).
        """
        if not self.ghi_nhat_ky:
            return None
        r = self.db.execute(
            "SELECT score FROM decisions"
            " WHERE symbol=? AND substr(signal_date, 1, 10)=? ORDER BY seq DESC LIMIT 1",
            (symbol, str(signal_date)[:10])).fetchone()
        return None if r is None else {"score": r["score"]}

    # ─────────────────── Kế hoạch vào lệnh (BƯỚC 195) ─────────────────
    def ghi_ke_hoach(self, dong: dict) -> bool:
        """Ghi MỘT dòng kế hoạch (`so_ke_hoach.dong_tu_ke_hoach`). True nếu là
        dòng mới; False nếu (mã, ngày nến) đã có, hoặc sổ không phải sổ thật.

        Không đọc, không đổi bảng nào khác: kế hoạch KHÔNG chạm việc khớp lệnh.
        """
        if not self.ghi_nhat_ky:
            return False
        from so_ke_hoach import COT_KE_HOACH
        cot = [c for c in COT_KE_HOACH if c != "seq"]
        cur = self.db.execute(
            f"INSERT OR IGNORE INTO ke_hoach ({', '.join(cot)}) "
            f"VALUES ({','.join('?' * len(cot))})", [dong[c] for c in cot])
        self.db.commit()
        return cur.rowcount == 1

    # ─────────────────── Mở lệnh ──────────────────────────────────────
    def dong_so_sach(self, symbol: str, session_date: str,
                     close_price: float) -> int:
        """Đóng nốt vị thế của `symbol` khi hết dữ liệu. Trả số lệnh đã xử lý.

        Chỉ dùng cho mô phỏng. `_mo_phong` chạy THEO MÃ — xong toàn bộ
        lịch sử của mã này rồi mới sang mã sau — nên lệnh còn mở lúc
        hết dữ liệu nằm lại trong DB suốt phần còn lại của lượt chạy.

        Trước khi có trần vốn điều đó vô hại: `[x for x in lenh if
        x.status == CLOSED]` lặng lẽ bỏ chúng ra. Có trần rồi thì chúng
        ĂN VÀO HẠN MỨC của mọi mã sau. Đo 24/08/2026 trên vùng OOS: 4
        lệnh mồ côi của 4 mã khác nhau chiếm 93,8% hạn mức, và số lệnh
        tụt từ 386 xuống 142 — con số đó là chỗ bị chiếm, KHÔNG phải
        giá của trần.

        PENDING bị XOÁ chứ không đóng: chúng chưa bao giờ khớp, nên
        ghi một lệnh lãi/lỗ cho chúng là bịa ra một giao dịch.
        """
        # Chan sai don vi TRUOC khi ghi. Mot gia dong cua lech qua 10 lan
        # so voi gia vao khong phai bien dong thi truong -- bien do san
        # la 7-15% mot phien. Do la nghin dong gap VND, dung cai bay
        # `NGUYEN-TAC-DO-LUONG.md` liet ke trong bang "hong am tham", va
        # no da xay ra that ngay 24/08/2026 khi ham nay vua ra doi.
        #
        # No o day chu khong sua lang le: sua lang le nghia la doan xem
        # nguoi goi DINH noi gi, va doan sai thi khong ai biet.
        for r in self.db.execute(
                "SELECT id, entry_price FROM trades"
                " WHERE symbol=? AND status=?",
                (symbol, Status.OPEN)).fetchall():
            vao = float(r["entry_price"] or 0.0)
            if vao > 0 and not (0.1 <= float(close_price) / vao <= 10.0):
                raise ValueError(
                    f"dong_so_sach({symbol}): gia dong {close_price:,.4f} "
                    f"lech {float(close_price) / vao:.4g} lan so voi gia "
                    f"vao {vao:,.2f}. Day la sai DON VI (nghin dong vs "
                    f"VND), khong phai bien dong gia — nhan "
                    f"data_quality.price_multiplier() truoc khi goi.")

        n = self.db.execute(
            "UPDATE trades SET exit_date=?, exit_price=?, exit_reason=?,"
            " status=? WHERE symbol=? AND status=?",
            (session_date, float(close_price), ExitReason.HET_DU_LIEU,
             Status.CLOSED, symbol, Status.OPEN)).rowcount
        self.db.execute(
            "DELETE FROM nhat_ky WHERE trade_id IN"
            " (SELECT id FROM trades WHERE symbol=? AND status=?)",
            (symbol, Status.PENDING))
        m = self.db.execute(
            "DELETE FROM trades WHERE symbol=? AND status=?",
            (symbol, Status.PENDING)).rowcount
        self.db.commit()
        return n + m

    def _gia_ban_that(self, gia: float, size_pct, bar: dict,
                      symbol: str, ngay: str) -> float:
        """Giá bán sau trượt. Trả nguyên giá khi công tắc tắt hoặc thiếu nến.

        `symbol` quyết định BƯỚC GIÁ: HNX và UPCoM là 100đ mọi mức, HOSE 10/50/100đ
        (`san_giao_dich.san_cua`, BƯỚC 143). Tra theo MÃ chứ không đọc cột
        `exchange` của lệnh, vì cột ấy ghi `HOSE` cho cả 125 dòng cũ. `ngay` là
        ngày của NẾN đang khớp (BƯỚC 326: mã chuyển sàn HNX -> HOSE từ 28/12/2026,
        nến cũ vẫn là nến HNX).

        Bán KHÔNG đi qua vòng đời lệnh của `vong_doi_lenh`: một vị thế đang
        mở phải thoát được, không thể "sàn từ chối" rồi kẹt lại vĩnh viễn. Cái
        đo được ở đây là trượt giá. Rủi ro không khớp chỉ được mô hình hoá ở
        MỘT chỗ, trước khi gọi hàm này: phiên KỊCH SÀN một giá thì lệnh bán
        chờ phiên sau (`evaluate_open`, `fill_closing`; ĐO 28, BƯỚC 209) —
        kẹt có hạn, hết khoá thì thoát.
        """
        # Sàn tra TRƯỚC `try`: một ngày hỏng phải NỔ, không được nuốt thành "không trượt giá"
        # (chiều làm số đẹp lên).
        from san_giao_dich import san_cua
        san = san_cua(symbol, ngay)
        if not MO_PHONG_TRUOT_GIA:
            return float(gia)
        if not bar or not bar.get("volume"):
            return float(gia)
        try:
            from truot_gia import BAN, khoi_luong_hop_le, truot_gia
            g = float(gia)
            if g <= 0:
                return float(gia)
            so_cp = khoi_luong_hop_le(
                int(VON_DANH_MUC_VND * (float(size_pct or 0.0) / 100.0) / g))
            if so_cp <= 0:
                return float(gia)
            return float(truot_gia(g, BAN, bar, so_cp, san)["gia_khop"])
        except Exception:
            # Không nuốt im lặng: trả nguyên giá và để cảnh báo nổi lên ở
            # test. Nhưng cũng không để một lỗi mô hình làm sập phiên quét.
            return float(gia)

    def dang_dong_bang(self, signal_date: str,
                       cau_hinh: "CauHinhVao | None" = None) -> Optional[tuple[float, str]]:
        """(mức sụt lúc đóng băng, phiên bắt đầu) nếu sổ ĐANG đóng băng ở ngày tín hiệu; None nếu
        không — và None ngay, KHÔNG nạp `chot_sut_giam` hay đọc sổ, khi cổng TẮT (0). ĐO 33, BƯỚC 226.

        Nhớ theo (ngày, số lệnh đã đóng, ngày ra cuối): trong một phiên, mỗi mã xét mở lệnh một lần
        mà kết quả chỉ phụ thuộc lệnh ra TRƯỚC ngày ấy.

        `cau_hinh` — thiếu thì `CauHinhVao.tu_module()` (BƯỚC 239)."""
        cau_hinh = dung_cau_hinh(cau_hinh)
        nguong, so_phien = cau_hinh.chot_sut_giam_nguong, cau_hinh.chot_sut_giam_phien
        if nguong <= 0:
            return None
        import chot_sut_giam
        t = str(signal_date)[:10]
        so_dong, ra_cuoi = self.db.execute(
            "SELECT COUNT(*), MAX(exit_date) FROM trades WHERE status=?", (Status.CLOSED,)).fetchone()
        khoa = (t, so_dong, ra_cuoi, nguong, so_phien)
        nho = self.__dict__.setdefault("_nho_dong_bang", {})
        if khoa not in nho:
            nho[khoa] = chot_sut_giam.may_trang_thai(
                chot_sut_giam.lich_phien_mac_dinh(),
                chot_sut_giam.he_so_lenh(self.all_trades(Status.CLOSED)),
                t, nguong, so_phien)
        return nho[khoa]

    def von_dang_cam_ket(self, ngay: Optional[str] = None,
                         cau_hinh: "CauHinhVao | None" = None) -> float:
        """Tổng `size_pct` của các lệnh ĐANG MỞ **và ĐANG CHỜ KHỚP**.

        Phải gồm cả PENDING. Lệnh chờ sẽ khớp ở phiên sau và cam kết
        vốn thật; bỏ nó ra thì xếp bao nhiêu lệnh chờ cũng lọt, rồi
        sáng hôm sau tất cả cùng khớp một lượt — trần thành vô hiệu
        đúng vào phiên nó cần chặn nhất.

        LUẬT T+2 (BƯỚC 347, lỗi 220): có `ngay` (ngày tín hiệu đang xét) thì tính thêm lệnh CLOSING mà
        lệnh bán chưa khớp được ở phiên mở cửa KẾ TIẾP vì cổ phiếu chưa về — vốn ấy còn nằm trong
        cổ phiếu đúng lúc lệnh mua mới khớp. Chờ vì kịch sàn hay mã không nến thì như cũ, không tính.
        """
        r = self.db.execute(
            "SELECT COALESCE(SUM(size_pct), 0) FROM trades WHERE status IN (?,?)",
            (Status.OPEN, Status.PENDING)).fetchone()
        tong = float(r[0] or 0.0)
        if ngay is None:
            return tong
        cau_hinh = dung_cau_hinh(cau_hinh)
        for x in self.db.execute("SELECT entry_date, size_pct FROM trades WHERE status=?",
                                 (Status.CLOSING,)).fetchall():
            sau_mua = self._phien_sau_mua(x["entry_date"], ngay, cau_hinh)
            if sau_mua is not None and not ban_duoc_luc_mo_cua(sau_mua + 1):
                tong += float(x["size_pct"])
        return tong

    def consider_entry(self, symbol: str, signal_date: str, result: dict,
                       exchange: str = "HOSE",
                       buy_threshold: float | None = None,
                       cau_hinh: "CauHinhVao | None" = None,
                       nguon: "NguonThiTruong | None" = None) -> Optional[int]:
        """Xét mở lệnh theo ngưỡng. Trả id lệnh, hoặc None kèm lý do đã ghi sổ.

        Lệnh ở trạng thái PENDING: giá vào lấy ở phiên SAU, không phải phiên
        có tín hiệu — nếu không thì đã nhìn trộm tương lai.

        BƯỚC 239 (Lát 1 của C1): cờ đi qua `cau_hinh` (thiếu thì `CauHinhVao.tu_module()`,
        tức đúng các biến module như trước) và hai nguồn thị trường đi qua `nguon` (thiếu thì
        `market_filter.is_vni_bullish` và `do_rong.do_rong_mac_dinh` như trước). `buy_threshold`
        tường minh thắng `cau_hinh.buy_threshold`.
        """
        cau_hinh = dung_cau_hinh(cau_hinh)
        score = int(result.get("final_score", 0))
        quality = result.get("data_quality", "")
        threshold = cau_hinh.buy_threshold if buy_threshold is None else buy_threshold

        skip = None
        # KHONG bat Exception o day nua. Ban cu nuot MOI loi thanh
        # `vni_ok = True`, tuc "hoi cong that bai" bien thanh "cong cho qua".
        # Cong VN-INDEX qua han nay nem CacheQuaHanError va no PHAI di ra
        # ngoai de dung ca phien quet -- do la o C1.
        from market_filter import is_vni_bullish
        if not cau_hinh.cong_vni_bat:
            vni_ok = True
        elif nguon is None:
            vni_ok = is_vni_bullish(signal_date)
        else:
            vni_ok = nguon.vni_tren_ma50(signal_date)

        if not vni_ok:
            skip = LY_DO_VNI
        elif (dr := do_rong_bi_chan(signal_date, cau_hinh.do_rong_nguong, nguon)) is not None:
            skip = f"{LY_DO_DO_RONG}: {dr:.3f} < {cau_hinh.do_rong_nguong:g}"
        elif (bang := self.dang_dong_bang(signal_date, cau_hinh)) is not None:
            skip = f"{LY_DO_CHOT_SUT_GIAM}: sụt {bang[0]:.1%} từ {bang[1]}"
        elif str(quality).upper() not in MUC_CHAT_LUONG_DUNG_DUOC:
            # CHAN theo muc BLOCK, khong chan ca WARN. Ban cu chan moi thu
            # khac "OK" -- gop hai muc lam mot la mat thong tin: WARN nghia
            # la "co dau hieu la, van dung duoc", BLOCK nghia la "khong dung
            # duoc". Sau khi noi lai cache ngay 20/08, ro 71 ma con 0% BLOCK
            # va 11,3% WARN (deu la PRICE_JUMP).
            skip = f"chất lượng dữ liệu {quality!r} — không dùng được"
        elif score < threshold:
            skip = f"điểm {score} dưới ngưỡng {threshold:g}"
        elif self.open_position(symbol) is not None:
            skip = LY_DO_DANG_GIU
        elif (ra_lo := self.ngay_ra_lo_gan(symbol, signal_date, cau_hinh)) is not None:
            skip = (f"{LY_DO_NGHI_SAU_LO}: ra lỗ ngày {ra_lo}, "
                    f"chưa qua {cau_hinh.nghi_sau_lo_ngay} ngày lịch")
        elif (pv := phan_vi_imom_bi_loc(symbol, signal_date,
                                        cau_hinh.loc_imom_phan_vi)) is not None:
            skip = f"{LY_DO_LOC_IMOM}: phân vị {pv:.3f} ≤ {cau_hinh.loc_imom_phan_vi:g}"
        else:
            risk = (result.get("analyses", {}).get("risk", {})
                    .get("recommendations", {}))
            sl, tp = risk.get("stop_loss_price"), risk.get("take_profit_price")
            if not sl or not tp:
                skip = "thiếu stop-loss/take-profit"

        # Chốt cuối cùng, ĐẶT SAU mọi cổng khác có chủ đích: lý do ghi vào sổ
        # khi đó cho biết lệnh này LẼ RA đã mở. Đặt trước thì cổng VN-INDEX và
        # cổng chất lượng dữ liệu không còn thống kê được nữa.
        if skip is None and not cau_hinh.cho_phep_mo_lenh_moi:
            skip = LY_DO_C5

        if skip:
            self.record_decision(symbol, signal_date, result, False, skip)
            return None

        risk = result["analyses"]["risk"]["recommendations"]
        
        # Phân bổ cỡ vị thế theo biến động (Fixed Fractional Risk).
        # Con số SUY RA từ `SO_VI_THE_MUC_TIEU`, xem chú thích ở đó — đừng
        # gõ lại ở đây.
        account_risk_pct = RUI_RO_MOI_LENH_PCT
        
        entry_price = float(risk["entry_price"])
        stop_loss = float(risk["stop_loss_price"])
        
        # Khoảng cách Stop Loss tính bằng %
        sl_pct_dist = (entry_price - stop_loss) / entry_price if entry_price > stop_loss else 0.05
        
        # Capping khoảng cách tối thiểu 3% để tránh chia cho số quá nhỏ dẫn đến all-in
        sl_pct_dist = max(0.03, sl_pct_dist)
        
        # Tính kích cỡ lệnh: (Rủi ro % / Khoảng cách SL %)
        size = account_risk_pct / sl_pct_dist
        
        # Sàn và trần cũng suy từ cỡ mục tiêu. Ghim 5,0 / 33,3 ở đây thì
        # đổi `SO_VI_THE_MUC_TIEU` không tới đích được.
        size = round(max(CO_TOI_THIEU_PCT, min(CO_TOI_DA_PCT, size)), 1)

        # Trần vốn — chốt cuối cùng, và bắt buộc nằm ở ĐÂY chứ không
        # nằm cùng chỗ với các cổng trên: nó cần `size`, mà `size` chỉ
        # tính được sau khi đã có stop-loss. Lý do ghi vào sổ vì thế
        # cho biết lệnh này đã qua MỌI cổng khác và chỉ dừng ở trần.
        dang_cam_ket = self.von_dang_cam_ket(signal_date, cau_hinh)
        if dang_cam_ket + size > cau_hinh.tran_von_cam_ket_pct:
            self.record_decision(
                symbol, signal_date, result, False,
                f"{LY_DO_TRAN_VON}: đang cam kết {dang_cam_ket:.1f}% "
                f"+ {size:.1f}% > {cau_hinh.tran_von_cam_ket_pct:.0f}%")
            return None

        cur = self.db.execute(
            "INSERT INTO trades (symbol, exchange, signal_date, entry_date,"
            " entry_price, exit_date, exit_price, exit_reason, stop_loss,"
            " take_profit, size_pct, entry_score, entry_recommendation,"
            " components, reasons, status, created_at)"
            " VALUES (?,?,?,NULL,NULL,NULL,NULL,NULL,?,?,?,?,?,?,?,?,?)",
            (symbol, exchange, signal_date,
             float(risk["stop_loss_price"]), float(risk["take_profit_price"]),
             size, int(result["final_score"]), result.get("recommendation", ""),
             json.dumps(result.get("score_breakdown", {}), ensure_ascii=False),
             json.dumps(result.get("key_reasons", []), ensure_ascii=False),
             Status.PENDING, now_vn().timestamp()))
        if self.ghi_nhat_ky:
            # Mở dòng nhật ký NGAY LÚC TÍN HIỆU — chỉ ở đây có `result`. Lệnh
            # chờ khớp đi qua Google Sheets (khớp ở lượt quét phiên sau, trên
            # runner vừa kéo sổ về), nên bối cảnh phải nằm trong một DÒNG thì
            # mới sống qua đêm. VN-INDEX qua `get_vni_df()` — đường của bộ lọc,
            # cache, tất định — và cắt bằng CÙNG `signal_date` cổng vừa hỏi.
            # KHÔNG `chi_so_moi_nhat()`: đường topbar, ưu tiên mạng (CLAUDE.md).
            import market_filter
            from nhat_ky_vi_sao import boi_canh_luc_tin_hieu
            boi_canh = boi_canh_luc_tin_hieu(
                result, signal_date, market_filter.get_vni_df(), threshold)
            self.db.execute(
                "INSERT INTO nhat_ky (trade_id, symbol, signal_date, boi_canh)"
                " VALUES (?,?,?,?)",
                (int(cur.lastrowid), symbol, str(signal_date)[:10],
                 json.dumps(boi_canh, ensure_ascii=False, sort_keys=True)))
        self.db.commit()
        self.record_decision(symbol, signal_date, result, True)
        return int(cur.lastrowid)

    def fill_pending(self, symbol: str, session_date: str,
                     open_price: float, nen: dict | None = None,
                     luat_khop=None) -> int:
        """Khớp các lệnh PENDING bằng giá MỞ CỬA của phiên sau ngày tín hiệu.

        `nen` — {"high", "low", "volume", "tham_chieu"} của phiên khớp. Chỉ
        cần khi `MO_PHONG_TRUOT_GIA` bật; thiếu nó thì khớp như cũ, ở đúng
        giá mở cửa. Tham số tuỳ chọn để mọi chỗ gọi cũ không phải đổi.

        `luat_khop` — chỗ móc của C1 (`docs/thiet-ke-c1-san-dau.md` mục 7, BƯỚC 257): None là
        hành vi hiện tại, từng bit (đường thật không bao giờ truyền nó). Khác None là một đối tượng có
        `xet(lenh, ngay, nen) -> (khop, gia_co_so, het_han)` và `dong_het_han(db, trade_id, ngay)`:
        `lenh` là dict `{id, symbol, signal_date, stop_loss}` (cắt lỗ BAN ĐẦU: phiên khớp chưa nâng nó),
        `nen` là nến phiên khớp (VNĐ) cộng `open`.
        Khớp thì lệnh vào ở `gia_co_so` (rồi qua `_khop_that` như mọi lệnh); chưa khớp mà chưa hết hạn
        thì lệnh ở lại PENDING; chưa khớp mà hết hạn thì `dong_het_han` đóng nó (trạng thái do đối
        tượng ấy chọn, KHÔNG thêm vào `Status`: đường thật không bao giờ sinh nó).
        """
        rows = self.db.execute(
            "SELECT id, symbol, signal_date, size_pct, stop_loss FROM trades"
            " WHERE symbol=? AND status=?",
            (symbol, Status.PENDING)).fetchall()
        filled = 0
        for r in rows:
            # So NGÀY (10 ký tự), không so chuỗi nguyên. Cùng một phiên,
            # hai nguồn trả hậu tố giờ khác nhau (`00:00:00` / `07:00:00`),
            # và `"…03 07:00:00" <= "…03 00:00:00"` là False -> lệnh chờ khớp
            # NGAY trong phiên tín hiệu. Audit 25/09/2026, ma_giao_dich-06.
            if session_date[:10] <= str(r["signal_date"] or "")[:10]:
                continue                      # chưa tới phiên sau -> chưa khớp

            gia = float(open_price)
            size = float(r["size_pct"] or 0.0)

            if luat_khop is not None:
                khop, gia_co_so, het_han = luat_khop.xet(
                    {"id": int(r["id"]), "symbol": r["symbol"], "signal_date": r["signal_date"],
                     "stop_loss": r["stop_loss"]},
                    session_date, dict(nen or {}, open=float(open_price)))
                if not khop:
                    if het_han:
                        luat_khop.dong_het_han(self.db, int(r["id"]), session_date[:10])
                    continue
                gia = float(gia_co_so)

            if MO_PHONG_TRUOT_GIA and nen:
                if self._khoa_bien(symbol, nen, session_date) == KICH_TRAN:
                    # Trắng bên bán: lệnh mua không khớp, cuối phiên sàn huỷ.
                    # Cùng đường `HUY` với lệnh bị từ chối (BƯỚC 136), lý do
                    # riêng (ĐO 28).
                    self.db.execute(
                        "UPDATE trades SET status=?, exit_date=?, exit_reason=?"
                        " WHERE id=?",
                        (Status.HUY, session_date[:10], LY_DO_KICH_TRAN,
                         r["id"]))
                    continue
                kq = self._khop_that(symbol, gia, size, nen, session_date)
                if kq is None:
                    # Sàn từ chối hoặc không khớp nổi một lô. Lệnh này không
                    # phải một giao dịch lãi/lỗ 0% — nhưng cũng KHÔNG được
                    # xoá: xoá làm `trades` co lại, `push()` từ chối đẩy, và
                    # lượt sau kéo lệnh chờ từ Sheets về rồi khớp TRỄ một
                    # phiên (BƯỚC 136). Đóng ở HUY, không giá vào; dòng nhật
                    # ký giữ nguyên — bối cảnh lúc tín hiệu vẫn là dữ liệu.
                    self.db.execute(
                        "UPDATE trades SET status=?, exit_date=?, exit_reason=?"
                        " WHERE id=?",
                        (Status.HUY, session_date[:10], LY_DO_TU_CHOI_LENH,
                         r["id"]))
                    continue
                gia, size = kq

            self.db.execute(
                "UPDATE trades SET entry_date=?, entry_price=?, size_pct=?,"
                " status=? WHERE id=?",
                (session_date, gia, size, Status.OPEN, r["id"]))
            if self.ghi_nhat_ky:
                self._ghi_nua_vao(int(r["id"]))
            filled += 1
        self.db.commit()
        return filled

    def _ghi_nua_vao(self, trade_id: int) -> None:
        """Nửa VÀO của nhật ký — NGAY LÚC KHỚP, trước mọi lần nâng stop.

        `evaluate_open` nâng `stop_loss` bằng UPDATE (trailing), nên từ phiên
        sau sổ lệnh không còn cắt lỗ BAN ĐẦU; không có nó thì không có R
        (`docs/STATE.md` BƯỚC 131). Lệnh chờ từ trước khi có nhật ký thì
        không có dòng mở sẵn — bối cảnh để RỖNG, không đoán.
        """
        from nhat_ky_vi_sao import COT_NHAT_KY, dong_vao_lenh
        r = self.db.execute("SELECT * FROM trades WHERE id=?",
                            (trade_id,)).fetchone()
        cu = self.db.execute("SELECT boi_canh FROM nhat_ky WHERE trade_id=?",
                             (trade_id,)).fetchone()
        boi_canh = json.loads(cu["boi_canh"]) if cu and cu["boi_canh"] else None
        dong = dong_vao_lenh(self._to_trade(r), r["components"], r["reasons"],
                             boi_canh)
        self.db.execute(
            f"INSERT OR REPLACE INTO nhat_ky ({', '.join(COT_NHAT_KY)})"
            f" VALUES ({','.join('?' * len(COT_NHAT_KY))})",
            [dong[c] for c in COT_NHAT_KY])

    def hoan_tat_nhat_ky(self, gia_chuan: dict | None) -> int:
        """Điền nửa ĐÓNG cho mọi lệnh ĐÃ ĐÓNG có nửa VÀO. Trả số dòng ĐÃ ĐỔI.

        `gia_chuan` — {ngày: giá đóng VN-INDEX}. Rổ dựng bằng đúng
        `paper_metrics.ro_chuan_tu_chuoi_gia`, như báo cáo phiên (bất biến 6).
        Thiếu một đầu ngày thì rổ None — nhãn máy nói ra — và lượt sau thử
        lại; dòng đã đủ thì không động.

        Khác nửa VÀO, nửa ĐÓNG ghi SAU được mà không mất gì: nó chỉ đọc thứ
        sổ lệnh không còn đổi khi lệnh đã CLOSED.
        """
        from nhat_ky_vi_sao import COT_NHAT_KY, dong_dong_lenh
        from paper_metrics import ro_chuan_tu_chuoi_gia
        rows = self.db.execute(
            "SELECT n.* FROM nhat_ky n JOIN trades t ON t.id = n.trade_id"
            " WHERE t.status=? AND n.entry_date IS NOT NULL"
            " AND (n.exit_date IS NULL OR n.ro_chuan_pct IS NULL)"
            " ORDER BY n.trade_id", (Status.CLOSED,)).fetchall()
        doi = 0
        for d in rows:
            dong = {c: d[c] for c in COT_NHAT_KY}
            t = self._to_trade(self.db.execute(
                "SELECT * FROM trades WHERE id=?", (dong["trade_id"],)).fetchone())
            ro = None
            if gia_chuan:
                ro = ro_chuan_tu_chuoi_gia([t], gia_chuan).get(
                    (str(t.entry_date)[:10], str(t.exit_date)[:10]))
            moi = dong_dong_lenh(dong, t, ro)
            if moi == dong:
                continue
            cot = [c for c in COT_NHAT_KY if c != "trade_id"]
            self.db.execute(
                f"UPDATE nhat_ky SET {', '.join(c + '=?' for c in cot)}"
                " WHERE trade_id=?",
                [moi[c] for c in cot] + [dong["trade_id"]])
            doi += 1
        self.db.commit()
        return doi

    @staticmethod
    def _khoa_bien(symbol: str, nen: dict | None, ngay: str) -> str | None:
        """`vong_doi_lenh.khoa_bien` với biên độ của SÀN của mã Ở NGÀY CỦA NẾN (tra theo
        MÃ và NGÀY, `san_giao_dich.san_cua`, như bước giá — BƯỚC 143, 326). Sàn không có trong
        `EXCHANGE_LIMITS` hoặc thiếu nến thì None: không phân được, giữ hành vi cũ.
        """
        if not nen:
            return None
        from san_giao_dich import san_cua
        from vong_doi_lenh import khoa_bien
        bien = EXCHANGE_LIMITS.get(str(san_cua(symbol, ngay)).upper())
        if bien is None:
            return None
        return khoa_bien(nen, bien)

    def _khop_that(self, symbol: str, gia_mo: float, size_pct: float,
                   nen: dict, ngay: str):
        """(giá bình quân, size_pct thực khớp) — hoặc None nếu không khớp.

        Đi qua `vong_doi_lenh` chứ không tự tính: module đó đã mô hình hoá
        lô chẵn, biên độ, trần thanh khoản mỗi nến và khớp một phần, kèm 29
        test. Viết lại ở đây là dựng bản sao thứ hai sẽ trôi đi.

        Biên độ là `BIEN_DO_KIEM_GIA_MO`, KHÔNG phải ±7% mặc định: lệnh đặt ở
        giá mở cửa đã khớp thật, nên phép kiểm ở đây chỉ còn là chốt dữ liệu.
        """
        from san_giao_dich import san_cua
        from vong_doi_lenh import KHOP_DU, KHOP_MOT_PHAN, dat_lenh, khop_trong_nen
        from truot_gia import MUA

        san = san_cua(symbol, ngay)           # TRƯỚC `try`: ngày hỏng phải nổ, không thành "không khớp"
        if gia_mo <= 0 or size_pct <= 0:
            return None
        so_cp = int(VON_DANH_MUC_VND * (size_pct / 100.0) / gia_mo)
        tham_chieu = float(nen.get("tham_chieu") or gia_mo)
        try:
            lenh = dat_lenh(symbol, MUA, so_cp, gia_mo, tham_chieu,
                            san=san, bien_do=BIEN_DO_KIEM_GIA_MO)
        except Exception:
            return None
        if lenh.trang_thai not in (KHOP_DU, KHOP_MOT_PHAN):
            khop_trong_nen(lenh, nen)
        if lenh.da_khop <= 0 or lenh.gia_binh_quan is None:
            return None
        # Khớp một phần -> vốn cam kết THẬT nhỏ hơn ý định. Giữ nguyên
        # size_pct sẽ ghi một vị thế chưa bao giờ tồn tại.
        ty_le = lenh.da_khop / lenh.khoi_luong
        return float(lenh.gia_binh_quan), round(size_pct * ty_le, 4)

    # ─────────────────── Đóng lệnh ────────────────────────────────────
    def _phien_sau_mua(self, ngay_mua, ngay: str, cau_hinh: "CauHinhVao") -> Optional[int]:
        """Số phiên sau phiên mua khi luật T+2 phủ lệnh này; None khi lệnh mua trước mốc."""
        if str(ngay_mua or "")[:10] < cau_hinh.t2_tu_ngay:
            return None
        return so_phien_sau(ngay_mua, ngay, self.lich_phien)

    def _lenh_dat_san(self, r, symbol: str, session_date: str, bar: dict,
                      cau_hinh: "CauHinhVao | None" = None):
        """Nhánh LỆNH ĐẶT SẴN của MỘT vị thế đang mở: cắt lỗ, và chốt lời khi bật
        `CHOT_LOI_CUNG`. Lệnh dừng đã nằm ở sàn nên khớp ở BẤT KỲ phiên nào giá
        chạm — không cần ai chấm điểm phiên ấy.

        `cau_hinh` — thiếu thì `CauHinhVao.tu_module()`; ở đây đọc `chot_loi_cung` và `t2_tu_ngay`.

        LUẬT T+2 (BƯỚC 347), chỉ với lệnh mua từ `t2_tu_ngay`: T+1 không bán được; T+2 khớp ở
        `min(SL, giá đóng cửa)` (chốt lời: `min(TP, giá đóng cửa)`) vì nến ngày không nói giá
        chạm trước hay sau lúc cổ phiếu về, nên lấy phía bất lợi; từ T+3 như cũ.

        MỘT bản cho hai đường (ĐO 29, BƯỚC 212): `evaluate_open` ở phiên chấm, và
        `xet_lenh_dat_san` ở phiên CHỈ-KHỚP của walk-forward. Trước BƯỚC 212 phiên
        chỉ-khớp trả về trước `evaluate_open`, nên một cây thủng cắt lỗ ở phiên ấy
        vô hình tới phiên chấm kế tiếp và khớp ở giá phiên sau — GIL 21/12/2022 mở
        13,59 dưới SL 18,139 mà lệnh ra 22/12 ở 16.200 (BƯỚC 209).

        Bên gọi tự bỏ qua phiên vào lệnh và tự commit. Trả:
        `CHO_PHIEN_MO_KHOA` — chạm SL ở phiên kịch sàn một giá: không đóng, không
        nâng stop (ĐO 28); dict của lệnh vừa đóng; hoặc None — không chạm gì.
        """
        cau_hinh = dung_cau_hinh(cau_hinh)
        low, high = float(bar["low"]), float(bar["high"])
        sl, tp = float(r["stop_loss"]), float(r["take_profit"])

        # SL là lệnh chờ đặt sẵn ở sàn -> khớp NGAY trong phiên.
        #
        # `elif` chứ không phải `if` thứ hai: cả hai cùng chạm thì
        # LẤY SL (bất biến 3). Đổi sang hai `if` rời là để TP ghi đè
        # SL — đúng cái giả định có lợi bị cấm.
        if low <= sl and MO_PHONG_TRUOT_GIA and \
                self._khoa_bien(symbol, bar, session_date) == KICH_SAN:
            # Phiên KỊCH SÀN một giá: trắng bên mua, lệnh dừng không khớp.
            # Không đóng, không nâng stop; phiên sau xét lại như thường — giá
            # còn dưới SL thì khớp ở min(SL, giá mở cửa) ngay dưới (ĐO 28).
            return CHO_PHIEN_MO_KHOA
        if not (low <= sl or (cau_hinh.chot_loi_cung and high >= tp)):
            return None
        sau_mua = self._phien_sau_mua(r["entry_date"], session_date, cau_hinh)
        if sau_mua is not None and sau_mua < T2_PHIEN_DAT_SAN:
            return None                   # T+1: cổ phiếu chưa về, không lệnh nào bán được
        vua_ve = sau_mua == T2_PHIEN_DAT_SAN

        if low <= sl:
            # Gap xuống DƯỚI SL: phiên MỞ CỬA đã dưới mức cắt lỗ, nên
            # lệnh dừng chỉ khớp được ở giá mở cửa, không phải ở SL.
            # Bản cũ luôn ghi đúng giá SL — giả định có lợi mà bất biến
            # 3 cấm. Audit 25/09/2026, ma_giao_dich-03.
            # Phiên cổ phiếu vừa về (T+2) thì giá mở cửa đã qua rồi: lấy giá đóng cửa.
            reason = ExitReason.STOP_LOSS
            price = min(sl, float(bar["close"] if vua_ve else bar["open"]))
        else:
            reason = ExitReason.TAKE_PROFIT
            price = min(tp, float(bar["close"])) if vua_ve else tp

        if reason == ExitReason.STOP_LOSS:
            try:
                from post_mortem_learning import get_learning_engine
                engine = get_learning_engine()
                if engine.enabled:
                    breakdown = json.loads(r["components"]) if r["components"] else {}
                    reasons = json.loads(r["reasons"]) if r["reasons"] else []
                    # signal_date, KHÔNG phải session_date: mẫu hình thuộc về
                    # thời điểm sinh tín hiệu, và đó là mốc dùng để so sánh
                    # thời gian ở get_penalty_for_pattern.
                    engine.record_sl_trade(
                        symbol, int(r["entry_score"] or 0), breakdown,
                        reasons, signal_date=r["signal_date"],
                        trade_id=r["id"], nguon=self.duong_dan,
                        # phien_hoc = phien LENH DONG, khac
                        # signal_date la phien sinh tin hieu. Day la
                        # truc thoi gian thu hai.
                        phien_hoc=session_date)

                    # CHI SO THAT moi duoc boi vao bo nho tren dia.
                    #
                    # Ba script optimize dat POST_MORTEM_ENABLED=1.
                    # Neu save_memory() chay cho ca so scratch thi moi
                    # lan backtest lai boi them mau vao bo nho that --
                    # dung co che da de ra khoi 6.327 mau, trong do
                    # 99,1% khong ung voi mot lenh that nao.
                    #
                    # Day la mat kia cua guard_not_real_ledger(): o do
                    # so that duoc bao ve khoi backtest GHI VAO; o day
                    # bo nho that duoc bao ve khoi backtest BOI THEM.
                    if Path(self.duong_dan).name == Path(DB_PATH).name:
                        engine.save_memory()
            except Exception:
                pass

        price = self._gia_ban_that(price, r["size_pct"], bar, symbol, session_date)
        self.db.execute(
            "UPDATE trades SET exit_date=?, exit_price=?, exit_reason=?,"
            " status=? WHERE id=?",
            (session_date, price, reason, Status.CLOSED, r["id"]))
        return {"id": r["id"], "symbol": symbol,
                "reason": reason, "exit_price": price}

    def xet_lenh_dat_san(self, symbol: str, session_date: str,
                         bar: dict,
                         cau_hinh: "CauHinhVao | None" = None) -> list[dict]:
        """Phiên CHỈ-KHỚP của walk-forward (ĐO 29, BƯỚC 212): CHỈ xét lệnh đặt sẵn
        (`_lenh_dat_san`) của các vị thế đang mở — cùng một bản với `evaluate_open`.

        Không nâng stop (trailing, hoà vốn), không thoát theo tín hiệu hay trần
        thời gian: những việc ấy cần một lượt CHẤM, và phiên chỉ-khớp không chấm.
        Không xét ở chính phiên vào lệnh, như `evaluate_open`. Đường chạy thật
        (`run_daily`) chấm mọi phiên nên không bao giờ đi qua hàm này.
        """
        cau_hinh = dung_cau_hinh(cau_hinh)
        closed = []
        rows = self.db.execute(
            "SELECT * FROM trades WHERE symbol=? AND status=?",
            (symbol, Status.OPEN)).fetchall()
        for r in rows:
            if session_date[:10] <= str(r["entry_date"] or "")[:10]:
                continue                      # không đóng ngay trong phiên vào
            ket = self._lenh_dat_san(r, symbol, session_date, bar, cau_hinh)
            if isinstance(ket, dict):
                closed.append(ket)
        if closed:
            self.db.commit()
        return closed

    def evaluate_open(self, symbol: str, session_date: str, bar: dict,
                      current_score: Optional[int] = None,
                      cau_hinh: "CauHinhVao | None" = None) -> list[dict]:
        """Xét đóng các lệnh đang mở theo quy tắc, dựa trên nến phiên hiện tại.

        Mặc định `CHOT_LOI_CUNG = False`, nên **không có lối thoát bằng
        chốt lời** — lệnh chỉ đóng bằng cắt lỗ, đảo tín hiệu, hoặc trần
        thời gian nắm giữ. Docstring bản trước hứa một nhánh TP mà thân
        hàm đã gỡ; đọc nó rồi tin là hiểu sai hệ thống đang chạy.

        Khi bật công tắc: thứ tự ưu tiên lúc cả SL và TP cùng chạm trong
        một phiên là LẤY SL. Nến ngày không cho biết cái nào chạm trước,
        nên chọn giả định bất lợi — giả định có lợi sẽ thổi phồng kết quả
        một cách có hệ thống (bất biến 3).

        `cau_hinh` — thiếu thì `CauHinhVao.tu_module()` (BƯỚC 239).
        """
        cau_hinh = dung_cau_hinh(cau_hinh)
        closed = []
        rows = self.db.execute(
            "SELECT * FROM trades WHERE symbol=? AND status=?",
            (symbol, Status.OPEN)).fetchall()

        for r in rows:
            if session_date[:10] <= str(r["entry_date"] or "")[:10]:
                continue                      # không đóng ngay trong phiên vào
            # Lệnh đặt sẵn (cắt lỗ; chốt lời khi bật) — MỘT bản với phiên
            # chỉ-khớp của walk-forward (`xet_lenh_dat_san`, ĐO 29).
            dat_san = self._lenh_dat_san(r, symbol, session_date, bar, cau_hinh)
            if dat_san is CHO_PHIEN_MO_KHOA:
                continue
            if dat_san is not None:
                closed.append(dat_san)
                continue

            entry_p = float(r["entry_price"]) if r["entry_price"] else None
            sl = float(r["stop_loss"])
            high = float(bar["high"])

            # TRAILING STOP & BREAK-EVEN: CHỈ CÓ HIỆU LỰC TỪ PHIÊN SAU.
            close_p = float(bar["close"])
            if entry_p:
                new_sl = sl
                # 1. Dời stop về hoà vốn khi giá đạt +5%
                if high >= entry_p * 1.05 and sl < entry_p:
                    new_sl = entry_p
                
                # 2. Trailing Stop 7% (Cho phép giá rung lắc 7% từ đỉnh gần nhất)
                trail_sl = close_p * 0.93
                if trail_sl > new_sl:
                    new_sl = trail_sl
                
                # Chỉ cập nhật database nếu SL được nâng lên
                if new_sl > sl:
                    self.db.execute("UPDATE trades SET stop_loss=? WHERE id=?",
                                    (new_sl, r["id"]))
                    # Commit NGAY. Bản cũ chỉ commit khi có lệnh ĐÓNG, nên
                    # phiên nào chỉ nâng stop mà không đóng lệnh thì lần
                    # nâng đó biến mất lúc đóng kết nối. Đo được: stop
                    # 100,0 trong phiên -> 90,0 sau khi đóng. Nặng hơn:
                    # run_daily.py gọi push() TRƯỚC db.close(), nên Sheets
                    # nhận stop mới còn DB local rollback về stop cũ, và
                    # pull() từ chối ghi đè sổ không rỗng -> hai kho lệch
                    # nhau vĩnh viễn.
                    self.db.commit()

            reason = None
            # Ý TƯỞNG A & D: Khai thác đuôi béo (Fat-Tail Exploitation)
            # Tắt đảo chiều bằng điểm số cho lệnh đang LÃI (unrealized_profit > 0).
            # Khi lệnh đã có lãi, để Trailing Stop & Stop-Loss quản trị việc thoát lệnh,
            # KHÔNG để biến động điểm số ngắn hạn ép chốt non cắt đuôi lãi chạy!
            close_p = float(bar["close"])
            is_profitable = entry_p is not None and close_p > entry_p

            if (current_score is not None and current_score < cau_hinh.exit_signal_threshold
                    and not is_profitable):
                reason = ExitReason.SIGNAL_REVERSED
            elif (self._sessions_held(r["entry_date"], session_date)
                    >= cau_hinh.max_hold_sessions):
                reason = ExitReason.MAX_HOLD

            if reason:
                # `exit_date` của một lệnh CLOSING = NGÀY TÍN HIỆU THOÁT.
                # `fill_closing` chỉ khớp ở phiên SAU ngày ấy, rồi ghi đè
                # nó bằng ngày khớp thật. Audit 25/09/2026, ma_giao_dich-01.
                self.db.execute(
                    "UPDATE trades SET exit_reason=?, status=?, exit_date=?"
                    " WHERE id=?",
                    (reason, Status.CLOSING, session_date[:10], r["id"]))
                closed.append({"id": r["id"], "symbol": symbol,
                               "reason": reason, "exit_price": None,
                               "pending": True})
        if closed:
            self.db.commit()
        return closed

    def fill_closing(self, symbol: str, session_date: str,
                     open_price: float, nen: dict | None = None,
                     cau_hinh: "CauHinhVao | None" = None) -> int:
        """Khớp các lệnh CLOSING ở giá mở cửa của phiên SAU phiên có tín hiệu ra.

        Hai chốt, cả hai do audit 25/09/2026 tìm ra (`docs/STATE.md` BƯỚC 121):

        • CHỐT NGÀY (ma_giao_dich-01). `evaluate_open` ghi ngày tín hiệu
          thoát vào `exit_date` của lệnh CLOSING; phiên khớp phải ĐI SAU
          ngày ấy. Không có chốt này thì trên đường chạy thật — nhiều lượt
          quét cùng một phiên — lệnh đặt CLOSING ở lượt trưa bị khớp ngay
          lượt tối CÙNG PHIÊN, ở giá mở cửa có TRƯỚC khi tín hiệu ra đời.
          Cả 3/3 lệnh tiến-về-trước đã đóng mang đúng hình dạng ấy.
        • TRƯỢT GIÁ BÁN (ma_giao_dich-07). `nen` là nến phiên khớp; bật
          `MO_PHONG_TRUOT_GIA` thì giá bán đi qua `_gia_ban_that`, như
          nhánh cắt lỗ. Bản cũ ghi thẳng giá mở cửa, nên mọi lệnh thoát
          theo tín hiệu được bán MIỄN PHÍ trượt giá.

        Lệnh CLOSING đời cũ không mang ngày tín hiệu (`exit_date` rỗng) thì
        khớp như trước — không có dữ kiện nào để chặn nó.

        LUẬT T+2 (BƯỚC 347): lệnh mua từ `cau_hinh.t2_tu_ngay` chờ tới phiên T+3, vì giá mở
        cửa của phiên T+2 có trước lúc cổ phiếu về. Chờ như chờ qua phiên kịch sàn.
        """
        cau_hinh = dung_cau_hinh(cau_hinh)
        rows = self.db.execute(
            "SELECT id, entry_date, exit_date, size_pct FROM trades"
            " WHERE symbol=? AND status=?",
            (symbol, Status.CLOSING)).fetchall()
        filled = 0
        for r in rows:
            ngay_tin_hieu = str(r["exit_date"] or "")[:10]
            if ngay_tin_hieu and session_date[:10] <= ngay_tin_hieu:
                continue                      # chưa tới phiên sau tín hiệu
            sau_mua = self._phien_sau_mua(r["entry_date"], session_date, cau_hinh)
            if not ban_duoc_luc_mo_cua(sau_mua):
                continue                      # cổ phiếu chưa về ở giá mở cửa phiên này
            if MO_PHONG_TRUOT_GIA and self._khoa_bien(symbol, nen, session_date) == KICH_SAN:
                continue                      # trắng bên mua: chờ phiên sau (ĐO 28)
            gia = self._gia_ban_that(float(open_price), r["size_pct"], nen,
                                     symbol, session_date)
            self.db.execute(
                "UPDATE trades SET exit_date=?, exit_price=?, status=?"
                " WHERE id=?",
                (session_date[:10], gia, Status.CLOSED, r["id"]))
            filled += 1
        self.db.commit()
        return filled

    @staticmethod
    def _sessions_held(entry_date: str, session_date: str) -> int:
        """Xấp xỉ số phiên nắm giữ từ khoảng cách ngày lịch (5/7 là ngày giao dịch)."""
        import datetime as _dt
        try:
            a = _dt.date.fromisoformat(entry_date[:10])
            b = _dt.date.fromisoformat(session_date[:10])
        except Exception:
            # bia-ok: ngày không đọc được -> coi như vừa vào lệnh, để một bản
            # ghi hỏng không làm sập cả phiên quét. Đánh đổi có chủ ý và cần
            # biết: lệnh đó sẽ KHÔNG bao giờ chạm MAX_HOLD.
            return 0
        return int((b - a).days * 5 / 7)

    # ─────────────────── Truy vấn ─────────────────────────────────────
    def open_position(self, symbol: str) -> Optional[Trade]:
        r = self.db.execute(
            "SELECT * FROM trades WHERE symbol=? AND status IN (?,?,?) LIMIT 1",
            (symbol, Status.OPEN, Status.PENDING, Status.CLOSING)).fetchone()
        return self._to_trade(r) if r else None

    def ngay_ra_lo_gan(self, symbol: str, signal_date: str,
                       cau_hinh: "CauHinhVao | None" = None) -> Optional[str]:
        """Ngày ra (YYYY-MM-DD) của lệnh LỖ gần nhất của `symbol` mà ngày tín hiệu
        còn nằm trong cửa sổ `cau_hinh.nghi_sau_lo_ngay` ngày lịch; None nếu không có —
        và None ngay, KHÔNG đọc sổ, khi cổng TẮT (0). ĐO 30, BƯỚC 221.
        `cau_hinh` thiếu thì `CauHinhVao.tu_module()` (BƯỚC 239).

        "Lỗ" = giá ra < giá vào, mọi lý do ra. Lệnh ra ĐÚNG ngày tín hiệu cũng
        tính: `paper_runner.run_session` xét thoát trước khi xét vào.
        """
        nghi = dung_cau_hinh(cau_hinh).nghi_sau_lo_ngay
        if nghi <= 0:
            return None
        from datetime import date
        ngay = str(signal_date)[:10]
        r = self.db.execute(
            "SELECT substr(exit_date, 1, 10) FROM trades WHERE symbol=? AND status=?"
            " AND exit_price < entry_price AND substr(exit_date, 1, 10) <= ?"
            " ORDER BY substr(exit_date, 1, 10) DESC LIMIT 1",
            (symbol, Status.CLOSED, ngay)).fetchone()
        if r is None:
            return None
        cach = (date.fromisoformat(ngay) - date.fromisoformat(r[0])).days
        return r[0] if cach <= nghi else None

    def all_trades(self, status: str | None = None) -> list[Trade]:
        sql = "SELECT * FROM trades"
        args: list = []
        if status:
            sql += " WHERE status=?"
            args.append(status)
        sql += " ORDER BY id"
        return [self._to_trade(r) for r in self.db.execute(sql, args).fetchall()]

    def decisions(self, acted: bool | None = None) -> list[dict]:
        sql = "SELECT * FROM decisions"
        args: list = []
        if acted is not None:
            sql += " WHERE acted=?"
            args.append(1 if acted else 0)
        return [dict(r) for r in self.db.execute(sql + " ORDER BY seq", args)]

    @staticmethod
    def _to_trade(r: Any) -> Trade:
        return Trade(
            id=r["id"], symbol=r["symbol"], signal_date=r["signal_date"],
            entry_date=r["entry_date"], entry_price=r["entry_price"],
            exit_date=r["exit_date"], exit_price=r["exit_price"],
            exit_reason=r["exit_reason"], stop_loss=r["stop_loss"],
            take_profit=r["take_profit"], size_pct=r["size_pct"],
            entry_score=r["entry_score"], status=r["status"],
            created_at=_lay_cot(r, "created_at"))
