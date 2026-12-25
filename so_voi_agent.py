"""Bảng "bạn so với agent" (D4, BƯỚC 344) — CHỈ ĐỂ HIỆN.

Module THUẦN: không mạng, không đĩa, không đồng hồ, không ghi sổ. `app.py` đưa vào lệnh của người dùng (đã khớp
bằng `lua_chon_nguoi_dung.dien_bien`), sổ agent (đã đọc), nhật ký, nến đã đóng, sự kiện quyền và tập lệnh mang nhãn
`SU_KIEN_TRONG_LUC_GIU`. BƯỚC 345 thêm `cau_dung_ngoai`: dòng ở đầu tab nói agent có được mở lệnh mới không, đọc
từ sổ quyết định. Chỉ `app.py` nhập file này (gác AST ở `tests/test_so_voi_agent.py`): không điểm, ngưỡng,
lệnh ảo, C5, backtest, quét hay bản tin nào đọc nó.

THƯỚC (người dùng chốt 24/12/2026): lãi ròng mỗi lệnh ĐÃ ĐÓNG trừ lãi của rổ đều trọng số cùng ngày vào – ngày ra,
bằng CHÍNH `paper_runner.build_benchmark` và `paper_metrics.vs_benchmark`. Kỳ so: lệnh agent có ngày tín hiệu từ ngày
người dùng ghi lệnh mua đầu tiên chưa huỷ.

CỔ TỨC TIỀN — chỉ trong bảng này, chỉ cho agent (người dùng: *"đồng ý công cổ tức"*). Chuỗi giá đã điều chỉnh mà rổ
và lệnh của người dùng dùng đã mang cổ tức; sổ agent lưu giá THÔ lúc khớp nên thiếu nó.
  · Cùng cơ sở: sổ agent ghi VNĐ (giá nguồn × hệ số giá); `so_tien` của VNDirect là đ trên MỘT cổ phiếu chưa điều
    chỉnh. Kiểm ngày 24/12/2026: tại 13 trong 14 ngày GDKHQ cổ tức tiền kiểm được, chuỗi Entrade lệch giá thô đúng
    (P − D)/P (P = giá đóng thô phiên trước, lệch ≤ 0,001); ca còn lại OIL, chuỗi giá đặt bậc ở ngày khác ngày
    GDKHQ (`docs/STATE.md` BƯỚC 344).
  · Công thức: cộng tổng D vào giá ra của BẢN SAO lệnh rồi để `Trade.net_return_pct` tính, tức
    (ra + ΣD − vào)/vào × 100 − phí, D có vào < ngày GDKHQ ≤ ra. Không tái đầu tư, không trừ thuế 5% (GỘP, như rổ).
  · Lệnh đã bị `chinh_thang_gia` chỉnh thang (`nhat_ky.boi_canh`): sự kiện có ngày GDKHQ ≤ ngày quét của lần chỉnh
    cuối đã nằm trong giá vào, KHÔNG cộng lại; sự kiện sau đó tính trên giá vào đã chỉnh.

LOẠI khỏi mẫu agent, đếm ra: nhãn `SU_KIEN_TRONG_LUC_GIU` (như C5); cổ tức cổ phiếu, cổ phiếu thưởng, quyền mua
trong lúc giữ mà chưa nằm trong giá vào; cổ tức tiền mà nguồn chưa ghi số tiền; nhật ký không đọc được. Không đọc
được sự kiện (`su_kien` = None) thì KHÔNG coi là "không có cổ tức": dòng agent để nguyên, nói ra, và chặn kết luận.
"""
from __future__ import annotations

import json
import random
import statistics
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
from typing import Mapping, Optional

import pandas as pd

import lua_chon_nguoi_dung as lc
import paper_metrics as pm
from data_quality import VN_TZ
from market_filter import MA_WINDOW
from nhat_ky_vi_sao import vni_so_voi_ma50
from paper_runner import build_benchmark
from paper_trading import LY_DO_C5, LY_DO_DANG_GIU, LY_DO_VNI, Status, Trade

CO_TUC = "DIVIDEND"                                     # = loại cổ tức tiền của `lich_su_kien.LOAI`
SU_KIEN_CO_PHIEU = ("STOCKDIV", "KINDDIV", "ISSUE")     # ba loại còn lại
KHOA_NHAT_KY = "dieu_chinh_thang"                       # = `chinh_thang_gia.KHOA_NHAT_KY`
SO_VONG = 5000

CHUA_DU = "chưa đủ để kết luận"
BAN_HON = "bạn hơn"
AGENT_HON = "agent hơn"


@dataclass(frozen=True)
class Ben:
    """Một bên: số lệnh đóng có cặp rổ, chênh trung bình mỗi lệnh (None dưới 10 lệnh) và KTC 95%."""
    n: int = 0
    alpha: Optional[float] = None
    ci: Optional[tuple] = None


@dataclass(frozen=True)
class KhongTinh:
    """Số lệnh KHÔNG vào bảng, theo lý do."""
    ban_dang_giu: int = 0
    ban_chua_ro: int = 0            # không tải được giá nên không biết đã khớp chưa
    ban_khong_cap: int = 0          # không có cặp ngày trong rổ
    agent_dang_giu: int = 0
    agent_khong_cap: int = 0
    agent_su_kien_quyen: int = 0
    agent_thieu_co_tuc: int = 0     # nguồn chưa ghi số tiền cổ tức
    agent_nhat_ky_loi: int = 0
    agent_thieu_gia_so: int = 0     # dòng đã đóng mà sổ thiếu giá vào hoặc giá ra


@dataclass(frozen=True)
class KetQuaSo:
    ngay_dau: str
    ban: Ben
    agent: Ben
    chenh: Optional[float]          # bạn trừ agent; None khi một bên chưa có trung bình
    ci_chenh: Optional[tuple]
    phan_quyet: str
    khong_tinh: KhongTinh
    so_ma_ro: int                   # số mã tải được giá, tức số mã của rổ
    tong_ma: int
    co_su_kien: bool                # False: dòng agent CHƯA cộng cổ tức


#: Dòng "agent có đang đứng ngoài không" ở đầu tab (BƯỚC 345) khi sổ không nói được gì.
CAU_KHONG_DOC_SO = "Chưa đọc được sổ của agent nên chưa biết agent có đang đứng ngoài hay không."


def _so_viet(x: float, le: int) -> str:
    """Số theo cách viết Việt: 1571.11 → "1.571,11"."""
    return f"{x:,.{le}f}".translate(str.maketrans(",.", ".,"))


def _duoi_ma50(nen_vni, ngay: str) -> Optional[tuple]:
    """(giá đóng, % dưới MA50) của VN-Index ĐÚNG phiên `ngay`. None khi chuỗi thiếu phiên ấy, chưa đủ phiên để có
    MA50, hay giá đóng không nằm dưới MA50 (trái với sổ) — khi ấy không nói số."""
    if nen_vni is None or ngay not in set(nen_vni["time"].astype(str).str[:10]):
        return None
    v = vni_so_voi_ma50(nen_vni.assign(vni_ma50=nen_vni["close"].rolling(MA_WINDOW).mean()), ngay)
    pct = v["vni_pct_tren_ma50"]
    return None if pct is None or pct >= 0 else (v["vni_close"], -pct)


def cau_dung_ngoai(quyet_dinh: Optional[list], nen_vni=None) -> str:
    """Agent có được mở lệnh mới không, theo dòng CUỐI mỗi mã ở ngày tín hiệu MỚI NHẤT của sổ quyết định.

    Cổng VN-Index là phép kiểm ĐẦU TIÊN của `consider_entry`: một dòng bị nó từ chối đủ chứng minh cổng đóng, một
    dòng mang lý do khác chứng minh cổng mở. Mã đang giữ không đi qua cổng nên không nói được gì. Điều kiện dừng
    chỉ để lại dấu khi có mã đủ điều kiện, nên câu "không bị chặn" chỉ nói về thị trường.
    """
    dong = [r for r in quyet_dinh or [] if r["signal_date"]]
    if not dong:
        return CAU_KHONG_DOC_SO
    ngay = max(str(r["signal_date"])[:10] for r in dong)
    cuoi = {r["symbol"]: r["skip_reason"] for r in sorted(dong, key=lambda r: r["seq"])
            if str(r["signal_date"])[:10] == ngay}
    ly_do = set(cuoi.values())
    ngay_viet = f"ngày {ngay[8:10]}/{ngay[5:7]}"
    if LY_DO_VNI in ly_do:
        so = _duoi_ma50(nen_vni, ngay)
        vni = ("VN-INDEX nằm dưới MA50" if so is None
               else f"VN-INDEX {_so_viet(so[0], 2)} thấp hơn MA50 {_so_viet(so[1], 1)}%")
        return f"Agent đang đứng ngoài: {ngay_viet}, {vni}. Dưới MA50 thì agent không mở lệnh mới."
    if LY_DO_C5 in ly_do:
        return f"Agent đang đứng ngoài: {ngay_viet}, điều kiện dừng đang đóng việc mở lệnh mới."
    if ly_do - {LY_DO_DANG_GIU}:
        return (f"Agent không bị thị trường chặn: {ngay_viet}, VN-INDEX không nằm dưới MA50. "
                "Mã nào đủ điều kiện thì agent mở lệnh mới.")
    return CAU_KHONG_DOC_SO


def ngay_bat_dau_tai(ngay_dau: str) -> str:
    """Đầu cửa sổ giá: lùi để phiên khớp đầu tiên luôn có nến liền trước."""
    return (date.fromisoformat(ngay_dau) - timedelta(days=lc.NGAY_LUI_TAI_GIA)).isoformat()


def lenh_agent_trong_ky(lenh: list, ngay_dau: str) -> list:
    """Lệnh agent có ngày tín hiệu từ `ngay_dau` trở đi (mọi trạng thái)."""
    return [t for t in lenh if str(t.signal_date or "")[:10] >= ngay_dau]


def _moc_chinh_thang(boi_canh) -> str:
    """Ngày quét của lần chỉnh thang cuối, "" khi chưa chỉnh lần nào. Không đọc được thì ném ValueError."""
    if boi_canh is None or boi_canh == "":
        return ""
    bc = json.loads(boi_canh)
    if not isinstance(bc, dict):
        raise ValueError("boi_canh không phải object")
    cac_lan = bc.get(KHOA_NHAT_KY, [])
    if not isinstance(cac_lan, list):
        raise ValueError(f"{KHOA_NHAT_KY} không phải danh sách")
    ngay = []
    for lan in cac_lan:
        if not isinstance(lan, dict) or not isinstance(lan.get("ngay_quet"), str):
            raise ValueError("lần chỉnh thiếu ngày quét")
        ngay.append(date.fromisoformat(lan["ngay_quet"]).isoformat())
    return max(ngay, default="")


def _agent_da_dong(dong_trong_ky: list, nhat_ky: list, su_kien: Optional[Mapping],
                   id_quyen) -> tuple[list, dict]:
    """(bản sao các lệnh đã đóng vào mẫu, đã cộng cổ tức; {trường của `KhongTinh`: số lệnh loại}).

    Lệnh của người gọi KHÔNG bị sửa: cộng cổ tức là `dataclasses.replace`.
    """
    boi_canh = {d["trade_id"]: d.get("boi_canh") for d in nhat_ky}
    ra, loai = [], {"agent_su_kien_quyen": 0, "agent_thieu_co_tuc": 0, "agent_nhat_ky_loi": 0,
                    "agent_thieu_gia_so": 0}
    for t in dong_trong_ky:
        if t.id in id_quyen:
            loai["agent_su_kien_quyen"] += 1
            continue
        if t.net_return_pct() is None:
            loai["agent_thieu_gia_so"] += 1
            continue
        if su_kien is None:
            ra.append(t)
            continue
        try:
            moc = _moc_chinh_thang(boi_canh.get(t.id))
        except ValueError:
            loai["agent_nhat_ky_loi"] += 1
            continue
        vao, ra_ngay = str(t.entry_date)[:10], str(t.exit_date)[:10]
        trong = [s for s in su_kien.get(t.symbol, ()) if vao < s.ngay <= ra_ngay and s.ngay > moc]
        if any(s.loai in SU_KIEN_CO_PHIEU for s in trong):
            loai["agent_su_kien_quyen"] += 1
            continue
        co_tuc = [s.so_tien for s in trong if s.loai == CO_TUC]
        if any(x is None for x in co_tuc):
            loai["agent_thieu_co_tuc"] += 1
            continue
        ra.append(replace(t, exit_price=t.exit_price + sum(co_tuc)) if co_tuc else t)
    return ra, loai


def _lenh_ban(lenh_nguoi_dung) -> list:
    """Lệnh ĐÃ BÁN của người dùng ở hình `Trade`, để đi qua cùng một hàm phí và cùng một phép so."""
    return [Trade(id=i, symbol=x.ma, signal_date="", entry_date=x.ngay_vao, entry_price=x.gia_vao,
                  exit_date=x.ngay_ra, exit_price=x.gia_ra, exit_reason=None, stop_loss=0.0, take_profit=0.0,
                  size_pct=x.co_khop_pct, entry_score=0, status=Status.CLOSED)
            for i, x in enumerate(lenh_nguoi_dung, 1) if x.trang_thai == lc.DA_BAN]


def _chenh_ro(lenh: list, ro: Mapping) -> list[float]:
    """Chênh so với rổ của từng lệnh có cặp ngày — đúng các số mà `vs_benchmark` lấy trung bình."""
    ra = []
    for t in lenh:
        chuan = ro.get((str(t.entry_date)[:10], str(t.exit_date)[:10]))
        if chuan is not None:
            ra.append(t.net_return_pct() - chuan)
    return ra


def khoang_chenh(a: list[float], b: list[float], z: float = pm.Z_BIEN_HAI, vong: int = SO_VONG) -> tuple:
    """KTC bootstrap của (trung bình `a` − trung bình `b`), hai nhóm rút độc lập; hạt giống 0.

    `z` mặc định là `paper_metrics.Z_BIEN_HAI`: bảng được mở đi mở lại nên rộng hơn 95% (QUYẾT ĐỊNH CỦA LEADER).
    Cách lấy phân vị giống `vs_benchmark`.
    """
    rng = random.Random(0)
    m = sorted(statistics.fmean(rng.choices(a, k=len(a))) - statistics.fmean(rng.choices(b, k=len(b)))
               for _ in range(vong))
    duoi = int(statistics.NormalDist().cdf(-z) * vong)
    return m[duoi], m[vong - 1 - duoi]


def _ben(lenh: list, ro: Mapping) -> tuple[Ben, int]:
    """(một bên, số lệnh không có cặp ngày trong rổ)."""
    b = pm.vs_benchmark(lenh, ro)
    return Ben(b["n"], b["alpha"], b.get("ci")), b["bo_qua"]


def phan_quyet(ban: Ben, agent: Ben, ci_chenh: Optional[tuple], bi_chan: bool) -> str:
    """Một trong ba câu. Chỉ nghiêng về một bên khi CẢ HAI đủ `N_TOI_THIEU` lệnh VÀ KTC của phần chênh không chứa 0."""
    if bi_chan or ci_chenh is None or ban.n < pm.N_TOI_THIEU or agent.n < pm.N_TOI_THIEU:
        return CHUA_DU
    lo, hi = ci_chenh
    if lo > 0:
        return BAN_HON
    if hi < 0:
        return AGENT_HON
    return CHUA_DU


def so_sanh(*, lenh_nguoi_dung, lenh_agent: list, nhat_ky: list, nen: Mapping[str, list],
            su_kien: Optional[Mapping], id_quyen, ngay_dau: str, tong_ma: int) -> KetQuaSo:
    """Dựng bảng so.

    `lenh_nguoi_dung` — `KetQua.lenh` của `lua_chon_nguoi_dung.dien_bien`; `lenh_agent` — MỌI `Trade` của sổ agent;
    `nen` — {mã: `nen_da_dong(...)`} của những mã tải được, là rổ CHUNG cho hai bên; `su_kien` — {mã: sự kiện quyền}
    hoặc None khi đọc hỏng; `id_quyen` — id lệnh agent mang nhãn `SU_KIEN_TRONG_LUC_GIU`; `tong_ma` — số mã của rổ
    đầy đủ. Thiếu một mã hay không đọc được sự kiện thì vẫn hiện số nhưng kết luận bị chặn ở "chưa đủ".
    """
    trong_ky = lenh_agent_trong_ky(lenh_agent, ngay_dau)
    agent, loai = _agent_da_dong([t for t in trong_ky if t.status == Status.CLOSED], nhat_ky, su_kien, id_quyen)
    ban = _lenh_ban(lenh_nguoi_dung)
    du_lieu = {m: pd.DataFrame({"time": [n["ngay"] for n in cac], "close": [n["close"] for n in cac]})
               for m, cac in nen.items() if cac}
    ro = build_benchmark(ban + agent, du_lieu)
    ben_ban, ban_khong_cap = _ben(ban, ro)
    ben_agent, agent_khong_cap = _ben(agent, ro)
    chenh = ci_chenh = None
    if ben_ban.alpha is not None and ben_agent.alpha is not None:
        chenh = ben_ban.alpha - ben_agent.alpha
        ci_chenh = khoang_chenh(_chenh_ro(ban, ro), _chenh_ro(agent, ro))
    khong_tinh = KhongTinh(
        ban_dang_giu=sum(x.trang_thai in (lc.DANG_GIU, lc.CHO_BAN) for x in lenh_nguoi_dung),
        ban_chua_ro=sum(x.trang_thai == lc.CHUA_RO for x in lenh_nguoi_dung),
        ban_khong_cap=ban_khong_cap,
        agent_dang_giu=sum(t.status in (Status.OPEN, Status.CLOSING) for t in trong_ky),
        agent_khong_cap=agent_khong_cap, **loai)
    bi_chan = su_kien is None or len(du_lieu) < tong_ma
    return KetQuaSo(ngay_dau, ben_ban, ben_agent, chenh, ci_chenh, phan_quyet(ben_ban, ben_agent, ci_chenh, bi_chan),
                    khong_tinh, len(du_lieu), tong_ma, su_kien is not None)


# ── Chữ cho app ──────────────────────────────────────────────────────
def _phan_tram(z: float) -> str:
    """Độ tin cậy hai phía của `z`, dạng chữ Việt: 1,959964 → "95%", 2,30 → "97,9%"."""
    return f"{round((2 * statistics.NormalDist().cdf(z) - 1) * 100, 1):g}".replace(".", ",") + "%"


def _so(x: Optional[float]) -> str:
    return "—" if x is None else f"{x:+.2f}"


def _khoang(ci: Optional[tuple], z: float) -> str:
    return "—" if ci is None else f"[{ci[0]:+.2f}; {ci[1]:+.2f}] ({_phan_tram(z)})"


def bang(ket: KetQuaSo) -> list[dict]:
    """Ba dòng: bạn, agent, bạn trừ agent."""
    cot = "Chênh so với rổ, mỗi lệnh (điểm %)"
    ra = [{"Bên": ten, "Lệnh đóng đã tính": str(b.n), cot: _so(b.alpha),
           "Khoảng tin cậy": _khoang(b.ci, pm.Z_LOI_THE)}
          for ten, b in (("Bạn", ket.ban), ("Agent", ket.agent))]
    ra.append({"Bên": "Bạn trừ agent", "Lệnh đóng đã tính": "", cot: _so(ket.chenh),
               "Khoảng tin cậy": _khoang(ket.ci_chenh, pm.Z_BIEN_HAI)})
    return ra


def cau_phan_quyet(ket: KetQuaSo) -> str:
    return (f"Kết luận: **{ket.phan_quyet}** · lệnh đóng đã tính: bạn {ket.ban.n}/{pm.N_TOI_THIEU}, "
            f"agent {ket.agent.n}/{pm.N_TOI_THIEU}")


def cau_khong_tinh(ket: KetQuaSo) -> str:
    k = ket.khong_tinh
    phan = [f"đang giữ: bạn {k.ban_dang_giu}, agent {k.agent_dang_giu}",
            f"không có cặp ngày trong rổ: bạn {k.ban_khong_cap}, agent {k.agent_khong_cap}",
            f"agent có sự kiện quyền: {k.agent_su_kien_quyen}",
            f"giá không tải được: {ket.tong_ma - ket.so_ma_ro}/{ket.tong_ma} mã"]
    phan += [f"{ten}: {so}" for ten, so in (
        ("lệnh của bạn chưa biết đã khớp chưa", k.ban_chua_ro),
        ("agent thiếu số tiền cổ tức", k.agent_thieu_co_tuc),
        ("agent không đọc được nhật ký chỉnh giá", k.agent_nhat_ky_loi),
        ("agent thiếu giá trong sổ", k.agent_thieu_gia_so)) if so]
    return "Không tính — " + " · ".join(phan) + "."


def canh_bao(ket: KetQuaSo) -> list[str]:
    """Những gì đang chặn kết luận; rỗng khi dữ liệu đủ."""
    ra = []
    if not ket.co_su_kien:
        ra.append("Không đọc được sự kiện quyền nên dòng agent CHƯA cộng cổ tức tiền và chưa loại lệnh có cổ phiếu "
                  "thưởng hay quyền mua; chưa kết luận.")
    if ket.so_ma_ro < ket.tong_ma:
        ra.append(f"Rổ tính trên {ket.so_ma_ro}/{ket.tong_ma} mã (phần còn lại chưa tải được giá); chưa kết luận. "
                  "Bấm “📊 So với agent” để tải lại.")
    return ra


def ghi_chu(ket: KetQuaSo) -> list[str]:
    """Cách tính và giới hạn, gom vào một ô gập."""
    ngay = date.fromisoformat(ket.ngay_dau).strftime("%d/%m/%Y")
    return [
        f"Kỳ so bắt đầu {ngay}, ngày bạn ghi lệnh mua đầu tiên chưa huỷ; chỉ tính lệnh agent có tín hiệu từ ngày ấy.",
        f"Mỗi lệnh đã đóng: lãi sau phí trừ lãi của rổ đều trọng số {ket.tong_ma} mã cùng ngày vào và ngày ra. "
        "Dưới 10 lệnh thì chưa hiện trung bình.",
        f"Chỉ viết “{BAN_HON}” hay “{AGENT_HON}” khi mỗi bên đủ {pm.N_TOI_THIEU} lệnh đóng và khoảng tin cậy của "
        "phần chênh không chứa 0.",
        f"Khoảng tin cậy: mỗi bên {_phan_tram(pm.Z_LOI_THE)}; phần chênh {_phan_tram(pm.Z_BIEN_HAI)} vì bảng được mở "
        "đi mở lại. Cả hai coi các lệnh là độc lập, mà lệnh chồng thời gian lên nhau, nên khoảng thật rộng hơn; mức "
        f"{_phan_tram(pm.Z_BIEN_HAI)} cũng không bảo đảm gì khi xem không giới hạn số lần.",
        "Cổ tức tiền tính GỘP (chưa trừ thuế 5%) ở mọi bên. Lệnh agent được cộng cổ tức CHỈ trong bảng này; sổ và "
        "luật của agent không đổi.",
        "Lệnh agent có cổ tức cổ phiếu, cổ phiếu thưởng hay quyền mua trong lúc giữ mà giá vào chưa chỉnh thì không "
        "tính.",
        "Nguồn giá và nguồn sự kiện có lúc đặt ngày không hưởng quyền khác nhau vài phiên (đã thấy ở OIL), nên một "
        "lệnh của bạn hoặc rổ có thể thiếu một đợt cổ tức.",
        "Một mã không tải được giá thì chưa có kết luận; mã nào không bao giờ tải được nữa sẽ chặn kết luận cho tới "
        "khi danh sách mã được đổi.",
        "Sửa tay trên Google Sheets (xoá dòng, đổi giờ ghi) app không phát hiện được.",
    ]


def cau_gio_tai(gio: datetime) -> str:
    return (f"Giá tải lúc {gio.astimezone(VN_TZ):%H:%M ngày %d/%m/%Y}; ba danh sách ở trên có thể mới hơn. "
            "Bấm “📊 So với agent” để tải lại.")
