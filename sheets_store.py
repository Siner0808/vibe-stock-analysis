"""
sheets_store.py
──────────────────────────────────────────────────────────────────────
Đẩy sổ lệnh giấy ra Google Sheets để nó sống sót trên Streamlit Cloud.

VÌ SAO CẦN
──────────
Ổ đĩa Streamlit Cloud là tạm. App ngủ khi không dùng, redeploy mỗi lần
push, và mọi file app tự ghi ra đều mất. Nghĩa là trên cloud, sổ lệnh chỉ
đọc được bản .db lúc deploy — mọi lệnh ghi sau đó bốc hơi. Không có kho
ngoài thì vòng học không thể chạy trên cloud.

Google Sheets được chọn vì miễn phí, và vì **mở ra soi tay được**: sổ lệnh
là bằng chứng, nên việc người kiểm tra được từng dòng bằng mắt quan trọng
hơn tốc độ.

MÔ HÌNH ĐỒNG BỘ
───────────────
SQLite vẫn là máy chạy. Sheets chỉ là kho bền. Không đồng bộ hai chiều —
hai chiều sinh xung đột, mà xung đột trên sổ lệnh nghĩa là mất bằng chứng.

    decisions  → CHỈ THÊM. Đẩy các dòng có seq lớn hơn seq lớn nhất đã
                 nằm trên sheet. Không bao giờ sửa hay xoá dòng cũ.
    trades     → SOI GƯƠNG TOÀN PHẦN. Lệnh có đổi trạng thái
                 (PENDING → OPEN → CLOSING → CLOSED) và stop_loss được
                 nâng theo trailing, nên phải ghi đè cả bảng. Ghi đè toàn
                 phần cũng làm phép đẩy tự idempotent.
    nhat_ky    → SOI GƯƠNG TOÀN PHẦN, cùng chốt co-lại với trades (BƯỚC
                 134). Một dòng mở LÚC TÍN HIỆU rồi được điền dần — nửa
                 VÀO lúc khớp, nửa ĐÓNG sau khi đóng — nên cũng phải ghi đè.
                 Lệnh chờ khớp qua đêm trên một runner sạch: dòng không lên
                 Sheets thì bối cảnh lúc tín hiệu mất.

BẤT BIẾN CỦA MODULE NÀY
───────────────────────
1. `pull()` TỪ CHỐI ghi vào sổ đã có dữ liệu, trừ khi gọi kèm
   allow_overwrite=True. Ghi đè sổ thật bằng dữ liệu nơi khác đúng là
   cách 96/113 lệnh biến mất ngày 12/08/2026.
2. Sai lệch cấu trúc cột phải NỔ, không được đoán. Header trên sheet
   chính là lược đồ; lệch một cột là dừng.
3. id và seq được giữ NGUYÊN khi khôi phục. Đánh số lại sẽ làm lần đẩy
   sau nhân đôi dữ liệu.
4. Không có credential thì tính năng TẮT sạch, app chạy như cũ — không
   nuốt lỗi, nhưng cũng không bắt người dùng local phải có Google Cloud.

Xem NGUYEN-TAC-DO-LUONG.md.
"""
from __future__ import annotations

import pathlib
import sqlite3
from typing import Any, Optional, Protocol

from nhat_ky_vi_sao import COT_NHAT_KY, COT_SO_NGUYEN, COT_SO_THUC
import hau_kiem_loi
import so_ke_hoach

# ── Lược đồ: thứ tự cột ở đây LÀ hợp đồng với Google Sheet ───────────
# Đổi thứ tự hoặc đổi tên cột là đổi lược đồ -> pull() sẽ nổ chứ không
# âm thầm đọc sai cột, và đó là hành vi mong muốn.
TRADE_COLS: tuple[str, ...] = (
    "id", "symbol", "exchange", "signal_date", "entry_date", "entry_price",
    "exit_date", "exit_price", "exit_reason", "stop_loss", "take_profit",
    "size_pct", "entry_score", "entry_recommendation", "components",
    "reasons", "status", "created_at",
)

DECISION_COLS: tuple[str, ...] = (
    "seq", "at", "symbol", "signal_date", "score", "recommendation",
    "acted", "skip_reason", "components", "reasons", "data_quality",
)

#: Lược đồ tab nhật ký "vì sao" — suy từ `nhat_ky_vi_sao`, không gõ lại.
NHAT_KY_COLS: tuple[str, ...] = COT_NHAT_KY

#: Lược đồ tab kế hoạch vào lệnh (BƯỚC 195) — suy từ `so_ke_hoach`.
KE_HOACH_COLS: tuple[str, ...] = so_ke_hoach.COT_KE_HOACH

#: Lược đồ tab hậu kiểm bằng lời (B1, BƯỚC 204) — suy từ `hau_kiem_loi`.
HAU_KIEM_COLS: tuple[str, ...] = hau_kiem_loi.COT_HAU_KIEM

_INT_COLS = ({"id", "seq", "entry_score", "score", "acted"} | COT_SO_NGUYEN
             | so_ke_hoach.COT_SO_NGUYEN | hau_kiem_loi.COT_SO_NGUYEN)
_FLOAT_COLS = ({"entry_price", "exit_price", "stop_loss", "take_profit",
                "size_pct", "created_at", "at"} | COT_SO_THUC | so_ke_hoach.COT_SO_THUC
               | hau_kiem_loi.COT_SO_THUC)

# Ô rỗng trên sheet mang HAI nghĩa khác nhau tuỳ cột, nên phải khai báo rõ
# cột nào được phép NULL. Không khai báo thì buộc phải chọn bừa một nghĩa,
# và vòng đẩy-kéo sẽ mất dữ liệu âm thầm ở nửa còn lại:
#
#   entry_date/exit_date/exit_reason  NULL khi lệnh chưa khớp/chưa đóng
#                                     (từ BƯỚC 123 lệnh CLOSING mang sẵn
#                                     exit_date = NGÀY TÍN HIỆU THOÁT)
#   skip_reason và cột chữ khác       luôn được ghi, mặc định chuỗi rỗng
#
# Nhờ tách bạch, vòng đẩy-kéo không mất gì — khoá bởi
# test_day_roi_keo_ve_ra_dung_so_cu và test_giu_nguyen_null_cot_chu.
_NULLABLE_TEXT_COLS = {"entry_date", "exit_date", "exit_reason"}
# Nhật ký: mọi cột chữ trừ hai cột có từ lúc mở dòng đều NULL được — dòng mở
# lúc tín hiệu chưa có nửa VÀO, dòng chưa đóng chưa có nửa ĐÓNG. Ô rỗng ở đó
# chưa bao giờ là chuỗi rỗng hợp lệ.
_NULLABLE_TEXT_COLS |= ({c for c in NHAT_KY_COLS
                         if c not in COT_SO_NGUYEN | COT_SO_THUC}
                        - {"symbol", "signal_date"})
_NULLABLE_TEXT_COLS |= so_ke_hoach.COT_CHU_RONG_DUOC
_NULLABLE_TEXT_COLS |= hau_kiem_loi.COT_CHU_RONG_DUOC

TAB_TRADES = "trades"
TAB_DECISIONS = "decisions"
TAB_NHAT_KY = "nhat_ky"
TAB_KE_HOACH = "ke_hoach"
TAB_HAU_KIEM = "hau_kiem"
#: Lệnh mua/bán ẢO do người dùng tự ghi (BƯỚC 343). KHÔNG thuộc sổ của agent: `push`/`pull` không chạm.
#: Chỉ lưu quyết định, không lưu giá; luật ở `lua_chon_nguoi_dung` (file này KHÔNG nhập module ấy).
TAB_LUA_CHON = "lua_chon"
LUA_CHON_COLS = ("seq", "ghi_luc", "symbol", "hanh_dong")
#: Khoá trong `.streamlit/secrets.toml` CỦA MÁY NGƯỜI DÙNG mở đường ghi tab `lua_chon`.
KHOA_GHI_LUA_CHON = "CHO_PHEP_GHI_LUA_CHON"


class SheetError(RuntimeError):
    """Lỗi đồng bộ — luôn ném ra, không bao giờ nuốt."""


class SheetSchemaError(SheetError):
    """Cấu trúc cột trên sheet lệch với lược đồ trong mã."""


# ─────────────────────────────────────────────────────────────────────
# Backend
# ─────────────────────────────────────────────────────────────────────
def _chu_cot(n: int) -> str:
    """Số cột (1 = A) → chữ cột A1. Chỉ tới Z: lược đồ ở đây chưa bao giờ rộng hơn."""
    if not 1 <= n <= 26:
        raise ValueError(f"số cột ngoài A..Z: {n}")
    return chr(64 + n)


def _nhu_get_all_values(vung: dict) -> list[list[str]]:
    """Một phần tử `valueRanges` của `values_batch_get` → ĐÚNG thứ `Worksheet.get_all_values()` trả.

    gspread 6: `values = response.get("values", [[]])` rồi `fill_gaps(values)` (đệm mỗi dòng bằng
    chuỗi rỗng tới độ dài dòng dài nhất, vì API cắt ô rỗng ở CUỐI dòng); `KeyError` → `[[]]`.
    Làm y hệt để `_doc_tab` và `_co_du_lieu` thấy cùng hình dạng như đường từng-tab.
    """
    from gspread.utils import fill_gaps
    gia_tri = vung.get("values", [[]])
    try:
        return fill_gaps(gia_tri)
    except KeyError:
        return [[]]


class SheetBackend(Protocol):
    """Tối giản có chủ ý: đủ để đẩy/kéo, và đủ để dựng bản giả cho test.

    Nhờ lớp này mà toàn bộ logic đồng bộ kiểm thử được offline, không cần
    mạng và không cần credential Google.
    """

    def read_rows(self, tab: str) -> list[list[str]]: ...
    def write_all(self, tab: str, rows: list[list[str]]) -> None: ...
    def append_rows(self, tab: str, rows: list[list[str]]) -> None: ...


class InMemorySheet:
    """Bản giả cho test. Giữ đúng đặc tính khó chịu nhất của Sheets:
    **mọi ô đều là chuỗi**. Nếu chuyển đổi kiểu sai, test sẽ bắt được."""

    def __init__(self) -> None:
        self.tabs: dict[str, list[list[str]]] = {}

    def read_rows(self, tab: str) -> list[list[str]]:
        return [list(r) for r in self.tabs.get(tab, [])]

    def write_all(self, tab: str, rows: list[list[str]]) -> None:
        self.tabs[tab] = [[str(c) for c in r] for r in rows]

    def append_rows(self, tab: str, rows: list[list[str]]) -> None:
        self.tabs.setdefault(tab, [])
        self.tabs[tab].extend([str(c) for c in r] for r in rows)


class GoogleSheet:
    """Backend thật, dùng gspread. Import gspread nằm trong hàm để máy
    local không cài gspread vẫn nạp được module này."""

    def __init__(self, spreadsheet_key: str, credentials: dict) -> None:
        try:
            import gspread
        except ImportError as e:
            raise SheetError(
                "Thiếu gspread. Cài bằng: pip install gspread") from e

        self._gc = gspread.service_account_from_dict(credentials)
        self._sh = self._gc.open_by_key(spreadsheet_key)

    def _tab(self, tab: str):
        try:
            return self._sh.worksheet(tab)
        except Exception:
            return self._sh.add_worksheet(title=tab, rows=1000, cols=30)

    def read_rows(self, tab: str) -> list[list[str]]:
        """ĐỌC không TẠO gì: tab chưa có thì trả `[]`.

        Bản cũ đi qua `_tab()`, mà `_tab()` gọi `add_worksheet` khi tab chưa
        có — một nhánh GHI ẩn trong mọi đường chỉ đọc (`tools/doc_so_that.py`,
        `keo_so_co_thu_lai`). Vô hại khi `pull()` chỉ đọc hai tab luôn có sẵn;
        từ tab thứ ba (BƯỚC 134) nó tạo tab trên sheet THẬT — đo 28/09/2026.
        Chỉ bắt đúng `WorksheetNotFound`: lỗi mạng vẫn phải nổ.
        """
        import gspread
        try:
            ws = self._sh.worksheet(tab)
        except gspread.exceptions.WorksheetNotFound:
            return []
        return ws.get_all_values()

    def read_rows_nhieu(self, tabs, hep=None) -> dict:
        """ĐỌC nhiều tab bằng MỘT lệnh gọi `values_batch_get` (BƯỚC 280; chỉ cho app, đường quét không gọi).

        BƯỚC 275 đọc năm tab bằng 1 lần `worksheets()` + 5 lần `get_all_values()` (đo 16/11/2026:
        3,36 giây, 6 lượt hỏi). Một `values_batch_get` cả năm vùng là MỘT lượt hỏi (đo: 1,70 giây).
        Từng tab đi qua `_nhu_get_all_values` nên dòng trả về GIỐNG HỆT `get_all_values()` (cùng
        `fill_gaps`: dòng được đệm chuỗi rỗng cho đều cột; tab rỗng là `[[]]`).
        Trả `{tab: [dòng…]}`. Tab chưa có: API từ chối cả lượt (lỗi 400 "Unable to parse range"),
        nên rơi về đường cũ từng-tab (`_doc_tung_tab`, tab chưa có → `[]` như `read_rows`).
        Lỗi khác (mạng, hạn mức): chính ngoại lệ ấy là giá trị của MỌI tab (người gọi tự nổ khi
        cần tab nào). Không tạo gì, không ghi gì.

        `hep` = `{tab: số cột đầu}`: tab ấy chỉ đọc N CỘT ĐẦU của các dòng dữ liệu, kèm dòng tiêu đề ĐỦ cột (vùng
        riêng `1:1`) để tiêu đề vẫn được kiểm trọn. Tab `decisions` là 99% số byte của sổ (22.466 dòng, 29,8 MB đo
        16/11/2026), mà ba cột JSON nặng nằm ở cuối: bản tin chỉ đọc 8 cột đầu (4,35 MB). Dòng trả về: tiêu đề đủ
        cột rồi các dòng dữ liệu ĐỆM tới độ rộng của chính chúng (≤ N); `_doc_tab` đệm tiếp tới độ rộng lược đồ.
        Người cần cột ngoài N phải KHÔNG đi qua đường này (`_doc_tab` nổ `SheetError` nếu bị hỏi — xem `cot_hep`).
        """
        tabs = list(tabs)
        hep = dict(hep or {})
        vung, so_vung = [], {}
        for t in tabs:
            ten = "'" + t.replace("'", "''") + "'"
            if t in hep:
                vung += [f"{ten}!1:1", f"{ten}!A2:{_chu_cot(hep[t])}"]
                so_vung[t] = 2
            else:
                vung.append(ten)
                so_vung[t] = 1
        try:
            kq = self._sh.values_batch_get(vung)
        except Exception as e:
            if getattr(e, "code", None) == 400:
                return self._doc_tung_tab(tabs)
            return {t: e for t in tabs}
        gia_tri = kq.get("valueRanges", [])
        if len(gia_tri) != len(vung):
            raise SheetError(f"values_batch_get trả {len(gia_tri)} vùng cho {len(vung)} vùng đã hỏi")
        ra: dict = {}
        i = 0
        for t in tabs:
            if so_vung[t] == 1:
                ra[t] = _nhu_get_all_values(gia_tri[i])
            else:
                tieu_de = _nhu_get_all_values(gia_tri[i])
                du_lieu = _nhu_get_all_values(gia_tri[i + 1])
                ra[t] = tieu_de + ([] if du_lieu == [[]] else du_lieu)
            i += so_vung[t]
        return ra

    def _doc_tung_tab(self, tabs) -> dict:
        """Đường cũ của BƯỚC 275: `worksheets()` một lần rồi mỗi tab một `get_all_values()`.

        Lỗi đọc MỘT tab → chính ngoại lệ ấy làm giá trị của tab đó. Tab chưa có → `[]`.
        """
        theo_ten = {w.title: w for w in self._sh.worksheets()}
        ra: dict = {}
        for tab in tabs:
            ws = theo_ten.get(tab)
            if ws is None:
                ra[tab] = []
                continue
            try:
                ra[tab] = ws.get_all_values()
            except Exception as e:
                ra[tab] = e
        return ra

    def write_all(self, tab: str, rows: list[list[str]]) -> None:
        """Ghi đè bảng bằng MỘT lệnh gọi duy nhất.

        KHÔNG dùng clear() rồi update(): giữa hai lệnh đó có một khoảng
        thời gian tab rỗng. Mạng đứt đúng lúc ấy là sổ lệnh trên kho ngoài
        mất sạch — đúng kiểu mất bằng chứng mà dự án này đã dính một lần.

        Thay vào đó ghi đè tại chỗ, đệm thêm dòng trống để xoá phần dư của
        lần ghi trước. Thất bại giữa chừng thì cùng lắm là ghi thiếu, chứ
        không có trạng thái trung gian rỗng.
        """
        ws = self._tab(tab)
        if not rows:
            return

        so_dong_cu = len(ws.get_all_values())
        so_cot = max(len(r) for r in rows)
        day_du = [list(r) + [""] * (so_cot - len(r)) for r in rows]
        for _ in range(max(0, so_dong_cu - len(rows))):
            day_du.append([""] * so_cot)

        ws.update(day_du, "A1")

    def append_rows(self, tab: str, rows: list[list[str]]) -> None:
        if rows:
            self._tab(tab).append_rows(rows, value_input_option="RAW")


# ─────────────────────────────────────────────────────────────────────
# Chuyển đổi kiểu
# ─────────────────────────────────────────────────────────────────────
def _to_cell(col: str, value: Any) -> str:
    """SQLite -> ô sheet. Mọi ô là chuỗi."""
    return "" if value is None else str(value)


def _from_cell(col: str, cell: str) -> Any:
    """Ô sheet -> giá trị SQLite. Ô rỗng nghĩa là NULL, trừ các cột chữ
    không-null (ở đó ô rỗng đúng là chuỗi rỗng)."""
    if cell != "":
        if col in _INT_COLS:
            return int(cell)
        if col in _FLOAT_COLS:
            return float(cell)
        return cell
    if col in _INT_COLS or col in _FLOAT_COLS or col in _NULLABLE_TEXT_COLS:
        return None
    return ""


def _co_bang(db: sqlite3.Connection, ten: str) -> bool:
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
                      (ten,)).fetchone() is not None


def _dong_nhat_ky(db: sqlite3.Connection) -> list:
    """Dòng nhật ký của sổ local. Sổ dựng bằng connection thô, đời trước
    BƯỚC 134, không có bảng — nó có 0 dòng, và chốt co-lại xử lý đúng ca ấy:
    sheet đang có dòng thì từ chối đẩy."""
    if not _co_bang(db, "nhat_ky"):
        return []
    return db.execute(f"SELECT {', '.join(NHAT_KY_COLS)} FROM nhat_ky"
                      " ORDER BY trade_id").fetchall()


def _co_du_lieu(rows: list[list[str]]) -> list[list[str]]:
    """Bỏ dòng rỗng — gspread trả `[[]]` cho tab rỗng (BƯỚC 134)."""
    return [r for r in rows if r and any(c != "" for c in r)]


def doc_nhat_ky(backend: SheetBackend) -> list[dict]:
    """CHỈ ĐỌC tab nhật ký, kèm trạng thái lệnh đọc từ tab `trades` (BƯỚC 141).

    Cho app HIỆN nhật ký mà không kéo cả bảng quyết định (hàng chục nghìn
    dòng) mỗi lần mở trang, và không chạm sổ SQLite nào. Tab rỗng hay chưa
    có thì `[]`; tiêu đề lệch thì NỔ như `pull()`. Dòng mới nhất đứng đầu.

    Cùng một phép nối với `trades` còn đưa ra `ngay_vao_lenh` và `ngay_dong_lenh`
    (BƯỚC 169): ngày của SỔ LỆNH, không phải của nhật ký. Dòng nhật ký chưa có nửa
    ĐÓNG thì `exit_date` của nó rỗng dù lệnh đã đóng — đo hạn "bài học trong một
    phiên" cần ngày đóng thật, và chỉ `trades` có nó.
    """
    nk = _co_du_lieu(backend.read_rows(TAB_NHAT_KY))
    if not nk:
        return []
    _kiem_tra_header(TAB_NHAT_KY, nk[0], NHAT_KY_COLS)
    tr = _co_du_lieu(backend.read_rows(TAB_TRADES))
    trang_thai: dict[int, str] = {}
    ngay_so_lenh: dict[int, tuple] = {}
    if tr:
        _kiem_tra_header(TAB_TRADES, tr[0], TRADE_COLS)
        i_id, i_st = TRADE_COLS.index("id"), TRADE_COLS.index("status")
        i_vao, i_ra = TRADE_COLS.index("entry_date"), TRADE_COLS.index("exit_date")
        for r in tr[1:]:
            r = list(r) + [""] * (len(TRADE_COLS) - len(r))
            trang_thai[int(r[i_id])] = r[i_st]
            ngay_so_lenh[int(r[i_id])] = (_from_cell("entry_date", r[i_vao]),
                                          _from_cell("exit_date", r[i_ra]))
    ra = []
    for r in nk[1:]:
        r = list(r) + [""] * (len(NHAT_KY_COLS) - len(r))
        d = {c: _from_cell(c, r[i]) for i, c in enumerate(NHAT_KY_COLS)}
        d["trang_thai_lenh"] = trang_thai.get(d["trade_id"])
        d["ngay_vao_lenh"], d["ngay_dong_lenh"] = ngay_so_lenh.get(d["trade_id"], (None, None))
        ra.append(d)
    return sorted(ra, key=lambda d: d["trade_id"], reverse=True)


#: Cột `decisions` mà bản tin cuối ngày cần (BƯỚC 174). Bỏ ba cột JSON nặng
#: (`components`, `reasons`, `data_quality`): bảng quyết định có hàng chục nghìn
#: dòng, và bản tin không đọc chúng. Header vẫn được kiểm ĐỦ cột.
COT_QUYET_DINH_BAN_TIN: tuple[str, ...] = (
    "seq", "at", "symbol", "signal_date", "score", "recommendation",
    "acted", "skip_reason",
)


#: Cột của tab `decisions` mà bộ phát lại của SÂN ĐẤU cần (BƯỚC 257): `chon_quyet_dinh` đọc `seq`, `at`, `symbol`,
#: `signal_date`; `ket_qua_tu_dong` đọc `score`, `recommendation`, `data_quality`, `components`, `reasons`. Bản tin
#: (`COT_QUYET_DINH_BAN_TIN`) bỏ ba cột cuối, nên KHÔNG đủ: thiếu `data_quality` thì cổng chất lượng dữ liệu chặn
#: mọi tín hiệu.
COT_QUYET_DINH_SAN_DAU: tuple[str, ...] = (
    "seq", "at", "symbol", "signal_date", "score", "recommendation", "data_quality", "components", "reasons",
)


def _doc_tab(backend: SheetBackend, tab: str, cols: tuple[str, ...],
             giu: tuple[str, ...] | None = None) -> list[dict]:
    """Một tab -> list dict, qua `_from_cell`. Tab rỗng -> `[]`; header lệch thì NỔ.

    Backend đọc HẸP (`cot_hep`, BƯỚC 280) chỉ có N cột đầu của tab: hỏi cột ngoài N thì NỔ `SheetError` — nếu đệm
    chuỗi rỗng thì mọi ô JSON của `decisions` thành rỗng một cách lặng lẽ.
    """
    giu = cols if giu is None else giu
    hep = getattr(backend, "cot_hep", None) or {}
    if tab in hep:
        ngoai = [c for c in giu if cols.index(c) >= hep[tab]]
        if ngoai:
            raise SheetError(f"Tab '{tab}': backend này chỉ đọc {hep[tab]} cột đầu, không có {ngoai}. "
                             "Dùng một backend đọc đủ cột.")
    rows = _co_du_lieu(backend.read_rows(tab))
    if not rows:
        return []
    _kiem_tra_header(tab, rows[0], cols)
    ra = []
    for r in rows[1:]:
        r = list(r) + [""] * (len(cols) - len(r))
        ra.append({c: _from_cell(c, r[i]) for i, c in enumerate(cols) if c in giu})
    return ra


def doc_so_ban_tin(backend: SheetBackend) -> dict[str, list[dict]]:
    """CHỈ ĐỌC ba tab cho bản tin cuối ngày (BƯỚC 174), không chạm sổ SQLite nào.

    `{"quyet_dinh": [...], "lenh": [...], "nhat_ky": [...]}` — dòng đúng như sổ
    lưu (`quyet_dinh` chỉ giữ `COT_QUYET_DINH_BAN_TIN`). Tab chưa có dòng nào
    thì `[]`; tiêu đề lệch với lược đồ thì NỔ như `pull()`. Chỉ gọi `read_rows`.
    """
    return {
        "quyet_dinh": _doc_tab(backend, TAB_DECISIONS, DECISION_COLS,
                               COT_QUYET_DINH_BAN_TIN),
        "lenh": _doc_tab(backend, TAB_TRADES, TRADE_COLS),
        "nhat_ky": _doc_tab(backend, TAB_NHAT_KY, NHAT_KY_COLS),
        # B1 (BƯỚC 205): hậu kiểm bằng lời đã viết — bản tin hiện bản DAT mới nhất.
        "hau_kiem": _doc_tab(backend, TAB_HAU_KIEM, HAU_KIEM_COLS),
    }


def doc_quyet_dinh_san_dau(backend: SheetBackend) -> list[dict]:
    """CHỈ ĐỌC tab `decisions` với các cột mà bộ phát lại của sân đấu cần (BƯỚC 257, `COT_QUYET_DINH_SAN_DAU`).

    Cho tab "🏟️ Sân đấu" của app, chạy khi người dùng bấm nút (không chạy lúc tải trang). Tab rỗng hay chưa có
    thì `[]`; tiêu đề lệch thì NỔ. Chỉ gọi `read_rows`."""
    return _doc_tab(backend, TAB_DECISIONS, DECISION_COLS, COT_QUYET_DINH_SAN_DAU)


def doc_ke_hoach(backend: SheetBackend) -> list[dict]:
    """CHỈ ĐỌC tab `ke_hoach` cho app (BƯỚC 198) — kế hoạch agent ĐÃ GHI lúc quét.

    Không tính lại kế hoạch nào: tính lại trên chuỗi giá hôm nay là tính trên một
    chuỗi KHÁC chuỗi agent đã thấy (`so_ke_hoach`). Tab rỗng hay chưa có thì `[]`;
    tiêu đề lệch thì NỔ (app bắt và báo; lượt quét không đi qua hàm này). Mới nhất
    đứng đầu: ngày nến giảm dần, cùng ngày thì `seq` giảm dần. Chỉ gọi `read_rows`.
    """
    ra = _doc_tab(backend, TAB_KE_HOACH, KE_HOACH_COLS)
    return sorted(ra, key=lambda d: (str(d["signal_date"])[:10],
                                     -1 if d["seq"] is None else d["seq"]),
                  reverse=True)


def doc_hau_kiem(backend: SheetBackend) -> list[dict]:
    """CHỈ ĐỌC tab `hau_kiem` (B1, BƯỚC 204) — MỌI lần viết hậu kiểm bằng lời, kể cả lần
    bị bác, bị từ chối, bị cắt (đúng như phần chạy đã ghi). Thứ để HIỆN là
    `hau_kiem_loi.ban_moi_nhat`. Tab rỗng hay chưa có thì `[]`; tiêu đề lệch thì NỔ.
    Chỉ gọi `read_rows`."""
    return _doc_tab(backend, TAB_HAU_KIEM, HAU_KIEM_COLS)


def them_hau_kiem(backend: SheetBackend, dong: list[dict]) -> int:
    """CHỈ THÊM dòng vào tab `hau_kiem` (B1, BƯỚC 204). Khoá (`trade_id`, `lan`).

    Tab rỗng thì ghi tiêu đề trước. Một khoá đã có trên tab, hoặc lặp trong chính lô
    này, thì `SheetError` và KHÔNG ghi gì: hai lượt viết đè nhau là lỗi phải kêu, không
    phải việc lặng lẽ bỏ qua (tiền đã tiêu cho cả hai). Trả số dòng đã thêm.
    """
    if not dong:
        return 0
    hien_co = _co_du_lieu(backend.read_rows(TAB_HAU_KIEM))
    da_co: set[tuple[str, str]] = set()
    if hien_co:
        _kiem_tra_header(TAB_HAU_KIEM, hien_co[0], HAU_KIEM_COLS)
        i_id, i_lan = HAU_KIEM_COLS.index("trade_id"), HAU_KIEM_COLS.index("lan")
        da_co = {(r[i_id], r[i_lan]) for r in hien_co[1:]}
    khoa = [(_to_cell("trade_id", d["trade_id"]), _to_cell("lan", d["lan"])) for d in dong]
    trung = sorted({k for k in khoa if k in da_co or khoa.count(k) > 1})
    if trung:
        raise SheetError(f"Tab '{TAB_HAU_KIEM}': khoá (trade_id, lan) đã có hoặc lặp: "
                         f"{trung}. Không ghi dòng nào.")
    if not hien_co:
        backend.write_all(TAB_HAU_KIEM, [list(HAU_KIEM_COLS)])
    backend.append_rows(
        TAB_HAU_KIEM, [[_to_cell(c, d.get(c)) for c in HAU_KIEM_COLS] for d in dong])
    return len(dong)


def cho_phep_ghi_lua_chon(duong: Optional[pathlib.Path] = None) -> bool:
    """Cửa ghi tab `lua_chon`, ĐÓNG mặc định: chỉ mở khi file secrets của máy này có khoá
    `CHO_PHEP_GHI_LUA_CHON = true` ở mức ngoài cùng.

    Đọc THẲNG file (không `st.secrets`). File vắng, khoá vắng, sai kiểu (chữ "true", số 1)
    hay không đọc được đều là ĐÓNG: ở đây mọi nghi ngờ nghiêng về chỉ-xem.
    """
    p = pathlib.Path(DUONG_SECRETS if duong is None else duong)
    try:
        import toml
        return toml.load(str(p)).get(KHOA_GHI_LUA_CHON) is True
    except Exception:
        return False


def doc_lua_chon(backend: SheetBackend) -> list[dict]:
    """CHỈ ĐỌC tab `lua_chon`. Tab rỗng hay chưa có thì `[]`; tiêu đề lệch thì NỔ."""
    return _doc_tab(backend, TAB_LUA_CHON, LUA_CHON_COLS)


def them_lua_chon(backend: SheetBackend, dong: dict,
                  duong_secrets: Optional[pathlib.Path] = None) -> None:
    """CHỈ THÊM một dòng vào tab `lua_chon` (BƯỚC 343). Không sửa, không xoá dòng nào.

    Tự từ chối khi cửa ghi đóng, không tin nút bấm ở app. `seq` phải lớn hơn mọi `seq` đang có
    (đọc lại ngay trước khi ghi), tiêu đề lệch thì NỔ; tab rỗng thì ghi tiêu đề trước.
    """
    if not cho_phep_ghi_lua_chon(duong_secrets):
        raise SheetError(f"Máy này chưa bật {KHOA_GHI_LUA_CHON} nên không ghi tab '{TAB_LUA_CHON}'.")
    hien_co = _co_du_lieu(backend.read_rows(TAB_LUA_CHON))
    if hien_co:
        _kiem_tra_header(TAB_LUA_CHON, hien_co[0], LUA_CHON_COLS)
        i = LUA_CHON_COLS.index("seq")
        lon_nhat = max((int(r[i]) for r in hien_co[1:]), default=0)
        if int(dong["seq"]) <= lon_nhat:
            raise SheetError(f"Tab '{TAB_LUA_CHON}': seq {dong['seq']} không lớn hơn {lon_nhat} đang có "
                             "(có dòng vừa được ghi nơi khác). Không ghi.")
    else:
        backend.write_all(TAB_LUA_CHON, [list(LUA_CHON_COLS)])
    backend.append_rows(TAB_LUA_CHON, [[_to_cell(c, dong.get(c)) for c in LUA_CHON_COLS]])


def _dem_dong(rows: list[list[str]]) -> int:
    """Bỏ header và các dòng trống đệm do write_all() để lại."""
    return sum(1 for r in rows[1:] if r and any(c != "" for c in r))


def _kiem_tra_header(tab: str, header: list[str], mong_doi: tuple[str, ...]) -> None:
    if tuple(header) != mong_doi:
        raise SheetSchemaError(
            f"Cấu trúc cột tab '{tab}' lệch với lược đồ trong mã.\n"
            f"  trên sheet: {header}\n"
            f"  mong đợi  : {list(mong_doi)}\n"
            f"Dừng lại thay vì đoán — đọc lệch cột là hỏng sổ lệnh.")


# ─────────────────────────────────────────────────────────────────────
# Đẩy lên
# ─────────────────────────────────────────────────────────────────────
def push(db: sqlite3.Connection, backend: SheetBackend,
         cho_phep_co_lai: bool = False) -> dict:
    """Đẩy sổ lệnh lên sheet.

    trades: ghi đè toàn phần (lệnh có đổi trạng thái).
    decisions: chỉ thêm dòng mới (bảng chỉ-thêm).

    TỪ CHỐI đẩy nếu số lệnh local ÍT HƠN số đang có trên sheet, trừ khi
    gọi kèm cho_phep_co_lai=True. Bảng trades chỉ có tăng: lệnh được thêm
    vào, không bao giờ bị xoá. Co lại nghĩa là sổ local không phải bản đầy
    đủ — và vì trades ghi đè toàn phần, đẩy tiếp là xoá sạch bằng chứng.

    Câu "không bao giờ bị xoá" SAI tới BƯỚC 136 (28/09/2026) đúng ở một ca:
    `fill_pending` XOÁ lệnh chờ không khớp được, nên một lượt không mở lệnh
    mới bị từ chối đẩy và lượt sau khớp lệnh ấy TRỄ một phiên. Nay lệnh
    ấy đóng ở `Status.HUY`. `dong_so_sach` vẫn xoá lệnh chờ — nhưng chỉ
    chạy trong mô phỏng, trên sổ không bao giờ được đẩy.

    Đây không phải lo xa. Runner CI sạch không có paper_trades.db sẽ tạo
    một sổ RỖNG, và nếu quy trình quên bước kéo về trước thì cú đẩy đầu
    tiên xoá trắng toàn bộ lệnh thật trên sheet — đúng cơ chế đã làm mất
    96/113 lệnh ngày 12/08/2026, chỉ khác là tự động và lặp lại mỗi giờ.

    Trả về báo cáo số dòng đã ghi. Gọi hai lần liên tiếp thì lần thứ hai
    thêm 0 decision — phép đẩy là idempotent.
    """
    db.row_factory = sqlite3.Row

    # ── trades: soi gương toàn phần ──────────────────────────────────
    rows = db.execute(
        f"SELECT {', '.join(TRADE_COLS)} FROM trades ORDER BY id").fetchall()

    tren_sheet = backend.read_rows(TAB_TRADES)
    so_tren_sheet = sum(1 for r in tren_sheet[1:] if r and any(c != "" for c in r))
    if len(rows) < so_tren_sheet and not cho_phep_co_lai:
        raise SheetError(
            f"TỪ CHỐI ĐẨY: sổ local có {len(rows)} lệnh, sheet đang có "
            f"{so_tren_sheet}.\n"
            f"Bảng trades ghi đè toàn phần, nên đẩy bản ít hơn là XOÁ MẤT "
            f"{so_tren_sheet - len(rows)} lệnh.\n"
            f"Gần như chắc chắn sổ local chưa được kéo về từ sheet — gọi "
            f"pull() trước.\n"
            f"Nếu thật sự muốn thay bằng bản nhỏ hơn: push(..., "
            f"cho_phep_co_lai=True).")

    # Chốt co-lại của nhật ký đứng TRƯỚC mọi lần ghi: từ chối giữa chừng,
    # sau khi trades đã ghi, là để lại hai tab lệch nhau.
    nk = _dong_nhat_ky(db)
    so_nk_tren_sheet = _dem_dong(backend.read_rows(TAB_NHAT_KY))
    if len(nk) < so_nk_tren_sheet and not cho_phep_co_lai:
        raise SheetError(
            f"TỪ CHỐI ĐẨY: nhật ký local có {len(nk)} dòng, sheet đang có "
            f"{so_nk_tren_sheet}.\n"
            f"Tab nhật ký ghi đè toàn phần, nên đẩy bản ít hơn là XOÁ MẤT "
            f"{so_nk_tren_sheet - len(nk)} dòng — gọi pull() trước.")

    bang_trades = [list(TRADE_COLS)]
    bang_trades += [[_to_cell(c, r[c]) for c in TRADE_COLS] for r in rows]
    backend.write_all(TAB_TRADES, bang_trades)

    # ── decisions: chỉ thêm phần mới ─────────────────────────────────
    hien_co = backend.read_rows(TAB_DECISIONS)
    seq_lon_nhat = 0
    # Khoá nhận dạng là (seq, symbol, signal_date), KHÔNG phải mình seq.
    # Khi hai nơi cùng ghi, chúng sinh ra cùng DẢI seq cho nội dung khác
    # nhau — so mình seq thì thấy "đủ" trong khi thật ra là hai bản ghi
    # khác nhau đội cùng một số.
    tren_sheet: set[tuple] = set()
    if hien_co and hien_co[0]:
        _kiem_tra_header(TAB_DECISIONS, hien_co[0], DECISION_COLS)
        for r in hien_co[1:]:
            if r and r[0] != "":
                v = int(r[0])
                tren_sheet.add((v, str(r[2]), str(r[3])))
                seq_lon_nhat = max(seq_lon_nhat, v)
    else:
        backend.write_all(TAB_DECISIONS, [list(DECISION_COLS)])

    # Dòng local có seq <= mốc trên sheet nhưng KHÔNG có trên sheet thì
    # vĩnh viễn không bao giờ được đẩy — `WHERE seq > seq_lon_nhat` bỏ qua
    # chúng. Đây đúng là cơ chế đã làm mất 70 dòng ngày 14/08/2026: sheet
    # ở 9.422, sổ máy ở 9.142, máy sinh seq 9.143–9.212, push() in "thêm 0
    # quyết định mới" rồi exit 0, và lần pull() kế tiếp DELETE sạch chúng.
    # Bước đối chiếu trong workflow không bắt được vì chỉ so bảng `trades`.
    bo_sot = [int(r[0]) for r in db.execute(
        "SELECT seq, symbol, signal_date FROM decisions WHERE seq <= ?"
        " ORDER BY seq", (seq_lon_nhat,)).fetchall()
        if (int(r[0]), str(r[1]), str(r[2])) not in tren_sheet]
    if bo_sot:
        raise SheetError(
            f"{len(bo_sot)} quyết định trong sổ local KHÔNG có trên sheet và "
            f"sẽ không bao giờ được đẩy (seq {bo_sot[0]}"
            f"{'..' + str(bo_sot[-1]) if len(bo_sot) > 1 else ''}, "
            f"mốc sheet {seq_lon_nhat}).\n"
            f"Nghĩa là hai nơi cùng ghi mà không kéo trước. Kéo sổ về "
            f"(restore_journal_from_google_sheets) rồi quét lại, ĐỪNG đẩy "
            f"chồng lên — xem NGUYEN-TAC-DO-LUONG.md.")

    moi = db.execute(
        f"SELECT {', '.join(DECISION_COLS)} FROM decisions"
        f" WHERE seq > ? ORDER BY seq", (seq_lon_nhat,)).fetchall()
    if moi:
        backend.append_rows(
            TAB_DECISIONS,
            [[_to_cell(c, r[c]) for c in DECISION_COLS] for r in moi])

    # ── nhật ký: soi gương toàn phần ─────────────────────────────────
    bang_nk = [list(NHAT_KY_COLS)]
    bang_nk += [[_to_cell(c, r[c]) for c in NHAT_KY_COLS] for r in nk]
    backend.write_all(TAB_NHAT_KY, bang_nk)

    # ── kế hoạch vào lệnh: chỉ thêm, khoá (mã, ngày nến) — BƯỚC 195 ──
    # Đứng CUỐI và tự bắt lỗi: tab này là bản ghi phụ, hỏng nó không được
    # làm ba tab trên (đã ghi xong) bị báo là "đẩy thất bại".
    try:
        kh_moi, kh_loi = _day_ke_hoach(db, backend), ""
    except Exception as e:
        kh_moi, kh_loi = 0, f"{type(e).__name__}: {e}"

    return {"trades": len(rows), "decisions_moi": len(moi),
            "decisions_da_co": seq_lon_nhat, "decisions_bo_sot": 0,
            "nhat_ky": len(nk), "ke_hoach_moi": kh_moi,
            "ke_hoach_loi": kh_loi}


def _dong_ke_hoach(db: sqlite3.Connection) -> list:
    """Dòng kế hoạch của sổ local, theo `seq`. Sổ đời trước BƯỚC 195 không có
    bảng thì 0 dòng."""
    if not _co_bang(db, "ke_hoach"):
        return []
    return db.execute(f"SELECT {', '.join(KE_HOACH_COLS)} FROM ke_hoach"
                      " ORDER BY seq").fetchall()


def _day_ke_hoach(db: sqlite3.Connection, backend: SheetBackend) -> int:
    """Thêm lên tab `ke_hoach` mọi dòng local chưa có trên sheet. Khoá nhận dạng
    là (mã, ngày nến) — cùng khoá duy nhất của bảng — nên dòng nào chưa lên
    sheet thì lượt sau vẫn lên, không phụ thuộc mốc `seq` (bài học 14/08 của
    `decisions`). Tab rỗng thì ghi tiêu đề trước. Trả số dòng đã thêm."""
    hien_co = _co_du_lieu(backend.read_rows(TAB_KE_HOACH))
    tren_sheet: set[tuple] = set()
    if hien_co:
        _kiem_tra_header(TAB_KE_HOACH, hien_co[0], KE_HOACH_COLS)
        i_ma = KE_HOACH_COLS.index("symbol")
        i_ngay = KE_HOACH_COLS.index("signal_date")
        tren_sheet = {(r[i_ma], r[i_ngay]) for r in hien_co[1:]}
    moi = [r for r in _dong_ke_hoach(db)
           if (str(r["symbol"]), str(r["signal_date"])) not in tren_sheet]
    if not moi:
        return 0
    if not hien_co:
        backend.write_all(TAB_KE_HOACH, [list(KE_HOACH_COLS)])
    backend.append_rows(
        TAB_KE_HOACH, [[_to_cell(c, r[c]) for c in KE_HOACH_COLS] for r in moi])
    return len(moi)


# ─────────────────────────────────────────────────────────────────────
# Kéo về
# ─────────────────────────────────────────────────────────────────────
def pull(db: sqlite3.Connection, backend: SheetBackend,
         allow_overwrite: bool = False) -> dict:
    """Dựng lại sổ lệnh từ sheet.

    TỪ CHỐI ghi vào sổ đã có dữ liệu trừ khi allow_overwrite=True. Ghi đè
    sổ thật bằng dữ liệu nơi khác đúng là cách 96/113 lệnh thật biến mất
    ngày 12/08/2026 — mặc định phải là từ chối.

    id và seq giữ nguyên: đánh số lại sẽ làm lần push sau nhân đôi dữ liệu.
    """
    db.row_factory = sqlite3.Row
    dang_co = (db.execute("SELECT COUNT(*) FROM trades").fetchone()[0]
               + db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0]
               + len(_dong_nhat_ky(db)) + len(_dong_ke_hoach(db)))
    if dang_co and not allow_overwrite:
        raise SheetError(
            f"Sổ lệnh đích đang có {dang_co} bản ghi. pull() từ chối ghi đè.\n"
            f"Nếu thật sự muốn thay toàn bộ, gọi pull(..., allow_overwrite=True).")

    # MỌI lời gọi mạng đứng TRƯỚC lệnh DELETE đầu tiên — điều kiện để
    # `keo_so_co_thu_lai` thử lại an toàn (tests/test_keo_so_thu_lai.py).
    bang_trades = backend.read_rows(TAB_TRADES)
    bang_dec = backend.read_rows(TAB_DECISIONS)
    # Bỏ dòng rỗng TRƯỚC khi kiểm tiêu đề: gspread trả `[[]]` cho một tab
    # rỗng, và `GoogleSheet._tab()` TẠO tab khi ĐỌC. Trên sheet đời trước
    # BƯỚC 134 lần kéo đầu tiên gặp đúng `[[]]` — bản đầu coi đó là tiêu đề
    # lệch và nổ, mà `push()` (thứ duy nhất ghi tiêu đề) đứng SAU `pull()`
    # trong `run_daily`, nên mọi lượt quét sẽ kẹt ở bước kéo. Đo 28/09/2026
    # trên sheet thật. Một tab không có dòng nào là tab RỖNG, không phải
    # lược đồ lệch; tab có dòng thì vẫn kiểm tiêu đề như cũ.
    bang_nk = _co_du_lieu(backend.read_rows(TAB_NHAT_KY))
    # Kế hoạch vào lệnh (BƯỚC 195): đọc cùng chỗ, TRƯỚC mọi DELETE. Tab chưa có
    # (sheet đời trước BƯỚC 195) thì rỗng. Tab lệch tiêu đề thì KHÔNG nạp và
    # báo ra — bản ghi phụ không được làm dừng lượt quét (bước kéo hỏng là
    # dừng phiên); ba tab sổ lệnh vẫn nổ như cũ.
    kh_loi = ""
    bang_kh = _co_du_lieu(backend.read_rows(TAB_KE_HOACH))
    if bang_kh:
        try:
            _kiem_tra_header(TAB_KE_HOACH, bang_kh[0], KE_HOACH_COLS)
        except SheetError as e:
            kh_loi, bang_kh = str(e), []

    n_trades = n_dec = n_nk = n_kh = 0
    db.execute("DELETE FROM trades")
    db.execute("DELETE FROM decisions")
    if _co_bang(db, "nhat_ky"):
        db.execute("DELETE FROM nhat_ky")
    if _co_bang(db, "ke_hoach"):
        db.execute("DELETE FROM ke_hoach")

    if bang_trades:
        _kiem_tra_header(TAB_TRADES, bang_trades[0], TRADE_COLS)
        cho = ",".join("?" * len(TRADE_COLS))
        for r in bang_trades[1:]:
            if not r or all(c == "" for c in r):
                continue
            r = list(r) + [""] * (len(TRADE_COLS) - len(r))
            db.execute(
                f"INSERT INTO trades ({', '.join(TRADE_COLS)}) VALUES ({cho})",
                [_from_cell(c, r[i]) for i, c in enumerate(TRADE_COLS)])
            n_trades += 1

    if bang_dec:
        _kiem_tra_header(TAB_DECISIONS, bang_dec[0], DECISION_COLS)
        cho = ",".join("?" * len(DECISION_COLS))
        for r in bang_dec[1:]:
            if not r or all(c == "" for c in r):
                continue
            r = list(r) + [""] * (len(DECISION_COLS) - len(r))
            db.execute(
                f"INSERT INTO decisions ({', '.join(DECISION_COLS)})"
                f" VALUES ({cho})",
                [_from_cell(c, r[i]) for i, c in enumerate(DECISION_COLS)])
            n_dec += 1

    if bang_nk:
        _kiem_tra_header(TAB_NHAT_KY, bang_nk[0], NHAT_KY_COLS)
        cho = ",".join("?" * len(NHAT_KY_COLS))
        for r in bang_nk[1:]:
            if not r or all(c == "" for c in r):
                continue
            r = list(r) + [""] * (len(NHAT_KY_COLS) - len(r))
            db.execute(
                f"INSERT INTO nhat_ky ({', '.join(NHAT_KY_COLS)}) VALUES ({cho})",
                [_from_cell(c, r[i]) for i, c in enumerate(NHAT_KY_COLS)])
            n_nk += 1

    if bang_kh and _co_bang(db, "ke_hoach"):
        cho = ",".join("?" * len(KE_HOACH_COLS))
        for r in bang_kh[1:]:
            r = list(r) + [""] * (len(KE_HOACH_COLS) - len(r))
            db.execute(
                f"INSERT INTO ke_hoach ({', '.join(KE_HOACH_COLS)}) VALUES ({cho})",
                [_from_cell(c, r[i]) for i, c in enumerate(KE_HOACH_COLS)])
            n_kh += 1

    db.commit()
    return {"trades": n_trades, "decisions": n_dec, "nhat_ky": n_nk,
            "ke_hoach": n_kh, "ke_hoach_loi": kh_loi}


# ─────────────────────────────────────────────────────────────────────
# Mở backend thật từ secrets
# ─────────────────────────────────────────────────────────────────────
# File cấu hình đọc khi chạy NGOÀI Streamlit (run_daily.py, cron). Là hằng
# số MỨC MODULE để test trỏ được nó sang thư mục tạm. Bản trước dựng đường
# ngay trong hàm, nên test duy nhất đo nhánh đọc-file phải GHI ĐÈ file bí
# mật THẬT rồi khôi phục trong `finally` — một lượt bị giết giữa chừng là
# mất credential thật. Audit 25/09/2026, `docs/STATE.md` BƯỚC 121, tests-01.
DUONG_SECRETS = pathlib.Path(__file__).parent / ".streamlit" / "secrets.toml"


def open_from_secrets(secrets: Optional[dict] = None) -> Optional[GoogleSheet]:
    """Dựng backend Google từ st.secrets. Trả None nếu chưa cấu hình.

    Không có credential thì tính năng TẮT sạch — người dùng local không
    bắt buộc phải có Google Cloud. Nhưng cấu hình SAI thì phải nổ, vì
    "tưởng đã sao lưu mà thật ra không" là trạng thái tệ nhất.
    """
    # Chỉ tự đi tìm khi hàm gọi KHÔNG chỉ định gì. Truyền vào một mapping
    # tường minh nghĩa là "đây là toàn bộ cấu hình" — kể cả khi nó rỗng.
    # Trước đây phần dự phòng chạy cả khi đã truyền mapping, nên
    # open_from_secrets({}) vẫn mở được kết nối thật: test mô phỏng "chưa
    # cấu hình" lại âm thầm nói chuyện với Google Sheet thật.
    if secrets is None:
        try:
            import streamlit as st
            if "GOOGLE_SHEET_KEY" in st.secrets:
                secrets = st.secrets
        except Exception:
            pass

        # Chạy ngoài Streamlit (run_daily.py, cron) thì không có st.secrets,
        # đọc thẳng file cấu hình.
        if secrets is None:
            p = DUONG_SECRETS
            if p.exists():
                # File CÓ mặt thì mọi lỗi đọc nó đều là "cấu hình hỏng",
                # không phải "chưa cấu hình". Bản cũ bọc `except Exception:
                # pass` quanh cả `import toml` lẫn `toml.load()`, nên hai
                # tình huống rất thật bị nuốt: (a) `toml` KHÔNG có trong
                # requirements.txt nên máy nào thiếu nó thì secrets.toml bị
                # bỏ qua lặng lẽ; (b) file sai cú pháp sau một lần sửa tay.
                # Cả hai đều dẫn tới run_daily.py quét mà KHÔNG kéo sổ về
                # trước — đúng tiền đề của sự cố mất 70 dòng ngày 14/08.
                try:
                    import toml
                except ModuleNotFoundError as e:
                    raise SheetError(
                        f"Có {p} nhưng thiếu thư viện `toml` ({e}). Kho ngoài "
                        f"sẽ TẮT lặng lẽ và phiên quét chạy trên sổ cũ. "
                        f"Cài: pip install toml") from e
                try:
                    secrets = toml.load(str(p))
                except Exception as e:
                    raise SheetError(
                        f"Không đọc được {p}: {type(e).__name__}: {e}. "
                        f"Đây KHÁC với 'chưa cấu hình' — sửa file rồi chạy "
                        f"lại, đừng quét tiếp.") from e

    # "Chưa cấu hình" và "cấu hình hỏng" là HAI trạng thái khác nhau.
    # Bản cũ gộp cả hai thành None, nên secrets.toml sai cú pháp, thiếu
    # thư viện `toml` (không có trong requirements.txt) hay key rỗng đều
    # in "Kho ngoài chưa cấu hình", quét bình thường, rồi lần pull() thành
    # công kế tiếp DELETE sạch phần vừa ghi. Exit code 0, không dòng nào
    # chứa chữ "LỖI".
    if not isinstance(secrets, dict) and not hasattr(secrets, "get"):
        return None

    co_key = "GOOGLE_SHEET_KEY" in secrets
    co_creds = "gcp_service_account" in secrets
    if not co_key and not co_creds:
        return None                       # chưa cấu hình — tắt sạch, đúng ý

    if not co_key or not co_creds:
        raise SheetError(
            "Cấu hình kho ngoài KHÔNG đầy đủ: thiếu "
            + ("GOOGLE_SHEET_KEY" if not co_key else "[gcp_service_account]")
            + ". Đây KHÁC với 'chưa cấu hình' — nửa vời nghĩa là bạn tưởng "
              "đã sao lưu mà thật ra không. Xem .streamlit/secrets.toml.example.")

    key = secrets["GOOGLE_SHEET_KEY"]
    creds = secrets["gcp_service_account"]
    if not key:
        raise SheetError(
            "GOOGLE_SHEET_KEY rỗng. Bản cũ coi đây là 'chưa cấu hình' và "
            "chạy tiếp — mọi quyết định ghi ra sẽ nằm lại local rồi bị "
            "lần pull() kế tiếp xoá.")

    creds = dict(creds)
    # secrets.toml giữ private_key nhiều dòng bằng \n theo nghĩa đen
    pk = creds.get("private_key", "")
    if "\\n" in pk:
        creds["private_key"] = pk.replace("\\n", "\n")

    return GoogleSheet(str(key), creds)


def trang_thai(backend: Optional[SheetBackend]) -> dict:
    """Kho ngoài có thật sự bật không — cùng tinh thần market_filter.status().

    Một đường sao lưu hỏng âm thầm còn tệ hơn không có đường nào.
    """
    if backend is None:
        return {"bat": False, "ghi_chu": "Chưa cấu hình GOOGLE_SHEET_KEY / "
                                         "gcp_service_account — sổ lệnh chỉ "
                                         "nằm trên ổ đĩa tạm"}
    try:
        return {"bat": True,
                "trades": _dem_dong(backend.read_rows(TAB_TRADES)),
                "decisions": _dem_dong(backend.read_rows(TAB_DECISIONS)),
                "ghi_chu": "Kho ngoài hoạt động"}
    except Exception as e:
        return {"bat": False, "ghi_chu": f"Kho ngoài LỖI: {type(e).__name__}: {e}"}
