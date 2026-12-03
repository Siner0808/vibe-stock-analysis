"""C3 LÁT 1 — MÁY SOẠN ỨNG VIÊN (BƯỚC 317, ĐO 40): hai cổng, băm tiền đăng ký, sổ họ.

Tiêu chí ký trước: `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 40 (commit riêng, đẩy TRƯỚC khi file này tồn tại).
Mọi số, ngưỡng và kết cục của lượt chạy tay đọc ở đó; file này chỉ HIỆN THỰC HOÁ chúng.

VIỆC CỦA FILE NÀY (hàm THUẦN, không đọc đĩa, không ghi đĩa, không mạng):
  1. RÀO HOÀ VỐN ở chi phí HIỆN TẠI (`paper_metrics.ROUND_TRIP_COST_PCT`) và CỔNG KHẢ THI (≤: bằng thì qua).
  2. LỰC: MDE₈₀ ở K′ = K + 12 và CỔNG LỰC (≥: bằng thì qua).
  3. Dựng PHIẾU cho MỌI spec của họ F (kể cả bị loại), BĂM tiền đăng ký, SỔ HỌ chỉ-thêm.

BA CHỖ MỘT MÁY SOẠN CÓ THỂ TỰ KHEN MÌNH
  1. **Dùng nhầm hàm rào cũ.** Hàm rào của `experiment_tran_dac_trung` GÕ CỨNG chi phí 0,89 (= 0,46 + 0,43 trượt giá
     tầng 2); dùng nó làm rào ở c = 0,46 thì cao hơn rào thật 1,93 lần và cổng khả thi loại oan MỌI thứ. Ở đây c là
     THAM SỐ, đọc từ `ROUND_TRIP_COST_PCT`; `e_z_tren` dùng lại, không bản sao.
  2. **Rò dữ liệu ≥ mốc.** Việc cắt nằm ở bên nạp (`tools/soan_ung_vien.py`) VÀ ở `de_xuat_den_moc` (lớp thứ hai, qua
     `cat_den_phien` của `vong_hoc_gia`): một đường nạp thứ hai làm rò thì lớp này còn giữ.
  3. **Phiếu bị bác biến mất khỏi mẫu số.** Sổ họ ghi MỌI phiếu đã quét; `m` in trên mỗi phiếu.

GÁC NHẬP (`tests/test_vong_hoc_thi_truong_gia.py`, G2): file này nhập `vong_hoc_gia` CHỈ ba hàm đọc; KHÔNG nhập hàm
chạy vòng học, nâng cấp hay khai ứng viên, và không nhập `thi_truong_gia` trực tiếp.
"""
from __future__ import annotations

import copy
import hashlib
import json
from statistics import NormalDist

import numpy as np
import pandas as pd

import cham_bong as cb
import cham_xac_nhan as cx
import experiment_tran_dac_trung as E
from paper_metrics import ROUND_TRIP_COST_PCT
from vong_hoc_gia import cat_den_phien, de_xuat, thong_ke_null

#: Nhóm trên cùng dùng cho E[z | top p] (ƯỚC LƯỢNG chọn trước, như BƯỚC 7 và ĐO 21).
P_TOP = 0.05
#: Trượt giá tầng 2 của ĐO 21 (0,46 + 0,76 = 1,22). CHỈ để in rào báo kèm, KHÔNG phán.
CHI_PHI_THUC_THI_ODO21 = 0.76
#: Lực mục tiêu và z của nó (z_{0,80} = 0,842, viết thẳng theo bảng đã ký).
LUC = 0.80
HE_SO_LUC = 0.842
#: K′ = K + K_THEM: +1 chính phiếu, +11 vì chờ đọc ≈ 13 tháng sau ngày khai (ƯỚC LƯỢNG chọn trước, chiều chặt).
K_THEM = 12
#: Bước của các cửa sổ 252 phiên (phiên) = nhịp nhãn.
BUOC_CUA_SO = cb.NHIP
#: Hạt cố định của sàn nhiễu dịch vòng, số hoán vị và phân vị đọc.
HAT = 20261203
SO_HOAN_VI = E.SO_HOAN_VI
PHAN_VI_SAN = 0.95
#: Trần h = 20 của BƯỚC 7 (số trong tài liệu, không có lệnh tái lập ở repo) và độ lệch làm dừng niềm tin (B2).
TRAN_BUOC7_H20 = 0.0071
DO_LECH_B2 = 0.02

TRANG_THAI = ("QUA_HAI_CONG", "LOAI_KHA_THI", "LOAI_LUC", "LOAI_CA_HAI", "KHONG_DOC_DUOC", "TRAN_THANG")
TEN_KET_CUC = ("KHONG DAT", "CO PHIEU QUA", "KHONG DOC DUOC")


# ── RÀO và cổng khả thi ──────────────────────────────────────────────────────────────────────────────────

def rao_tai_chi_phi(sigma: float, c: float, p: float = P_TOP) -> float:
    """IC hoà vốn = c / (σ · E[z | top p]); c, σ cùng đơn vị % (nhãn `nhan_vuot_ro` đã nhân 100)."""
    return c / (sigma * E.e_z_tren(p))


def cac_muc_c() -> dict:
    """Ba mức chi phí in trên phiếu. CHỈ `hien_tai` phán; hai mức kia là báo kèm (B3)."""
    return {"hien_tai": ROUND_TRIP_COST_PCT,
            "do21": ROUND_TRIP_COST_PCT + CHI_PHI_THUC_THI_ODO21,
            "buoc7": E.chi_phi_vong()}


def sigma_nhan(y) -> float:
    """σ nhãn (numpy, ddof = 0), đơn vị %. Cùng vector `y` mà trần dùng."""
    return float(np.std(np.asarray(y, dtype=float)))


def cong_kha_thi(tran: float, sigma: float) -> dict:
    """QUA ⇔ rào ở c hiện tại ≤ trần (bằng thì qua). Phán ở mức NGUỒN."""
    c = ROUND_TRIP_COST_PCT
    rao = rao_tai_chi_phi(sigma, c)
    return {"c": c, "sigma": float(sigma), "rao": float(rao), "tran": float(tran), "qua": bool(rao <= tran)}


# ── LỰC ──────────────────────────────────────────────────────────────────────────────────────────────────

def k_phay(so: dict) -> int:
    """K′ = K + `K_THEM`; K = số dòng ĐÃ KHAI của sổ ứng viên (`cham_bong.so_da_sang`)."""
    return cb.so_da_sang(so) + K_THEM


def he_so_luc(kp: int) -> float:
    """z_{1 − α/2/K′} + z_{lực}: hai phía, α = `cham_bong.ALPHA`."""
    return NormalDist().inv_cdf(1 - cb.ALPHA / 2 / kp) + HE_SO_LUC


def mde80(sd_null: float | None, kp: int) -> float | None:
    """Δ nhỏ nhất bắt được ở lực 80%: hệ số × σ_null. `None` nếu không đo được σ_null."""
    return None if sd_null is None else float(he_so_luc(kp) * sd_null)


def cong_luc(delta: float, mde: float | None) -> dict:
    """QUA ⇔ Δ ≥ MDE₈₀ (bằng thì qua). MDE không đo được thì KHÔNG qua và nói rõ."""
    if mde is None:
        return {"delta": float(delta), "mde80": None, "qua": False, "khong_doc_duoc": True}
    return {"delta": float(delta), "mde80": float(mde), "qua": bool(delta >= mde), "khong_doc_duoc": False}


def trang_thai_phieu(kha_thi: dict, luc: dict) -> str:
    if luc.get("khong_doc_duoc"):
        return "KHONG_DOC_DUOC"
    if kha_thi["qua"] and luc["qua"]:
        return "QUA_HAI_CONG"
    if not kha_thi["qua"] and not luc["qua"]:
        return "LOAI_CA_HAI"
    return "LOAI_KHA_THI" if not kha_thi["qua"] else "LOAI_LUC"


def ket_cuc(phieu: list[dict]) -> str:
    """Ba loại đã ký (M8): KHONG DAT · CO PHIEU QUA · KHONG DOC DUOC."""
    if phieu and all(p["trang_thai"] == "KHONG_DOC_DUOC" for p in phieu):
        return "KHONG DOC DUOC"
    return "CO PHIEU QUA" if any(p["qua_ca_hai"] for p in phieu) else "KHONG DAT"


# ── bảng điểm → các hàng của phép đo ─────────────────────────────────────────────────────────────────────

def bang_cua_so(bang: pd.DataFrame, s: str, ma_du: list[str]) -> pd.DataFrame:
    """Các hàng (mã đủ từ `s`, phiên ≥ `s`) của bảng điểm, theo (mã, ngày)."""
    b = bang[(bang["ngay"] >= s) & bang["symbol"].isin(list(ma_du))]
    return b.sort_values(["symbol", "ngay"]).reset_index(drop=True)


def lap_hang(bang_s: pd.DataFrame, nhan: pd.DataFrame):
    """(X, y, chi_so) cho mọi hàng của `bang_s`. Hàng không có nhãn hữu hạn là LỖI (cửa sổ đã bảo đảm đủ)."""
    ngay = bang_s["ngay"].to_numpy()
    ma = bang_s["symbol"].to_numpy()
    hang = nhan.index.get_indexer(ngay)
    cot = nhan.columns.get_indexer(ma)
    if (hang < 0).any() or (cot < 0).any():
        raise ValueError("hang cua bang diem khong co trong bang nhan")
    y = nhan.to_numpy(dtype=float)[hang, cot]
    if not np.isfinite(y).all():
        raise ValueError(f"{int((~np.isfinite(y)).sum())} hang khong co nhan huu han trong cua so")
    X = bang_s[list(cb.THANH_PHAN)].to_numpy(dtype=float)
    chi_so = {m: np.flatnonzero(ma == m) for m in np.unique(ma)}
    return X, y, chi_so


def tran_ic(X: np.ndarray, y: np.ndarray) -> float:
    """Trần IC TRONG MẪU của mọi cách gộp tuyến tính các cột `X` (OLS không ràng buộc, rồi tương quan hạng)."""
    return float(E.khop_va_rho(X, y))


def san_nhieu_p95(X: np.ndarray, y: np.ndarray, chi_so: dict, h: int = cb.NHIP,
                  hat: int = HAT, so: int = SO_HOAN_VI) -> float:
    """Phân vị 95 của trần dưới nhãn DỊCH VÒNG theo mã (hạt cố định)."""
    rng = np.random.default_rng(hat)
    ps = E.san_nhieu(lambda yp: E.khop_va_rho(X, yp), y, chi_so, h, rng, so)
    return float(ps[int(PHAN_VI_SAN * so)])


# ── σ_null ở cỡ 252 phiên ────────────────────────────────────────────────────────────────────────────────

def cac_cua_so(bang: pd.DataFrame, nhan: pd.DataFrame, so_phien: int = cb.MOC_DOC,
               buoc: int = BUOC_CUA_SO) -> list[tuple[str, str]]:
    """(ngày đầu, ngày cuối) của MỌI cửa sổ `so_phien` phiên CÓ NHÃN liên tiếp, bước `buoc` phiên."""
    ngay = sorted(set(bang["ngay"]))
    co = nhan.reindex(ngay).notna().any(axis=1).to_numpy()
    phien = [d for d, k in zip(ngay, co) if k]
    return [(phien[i], phien[i + so_phien - 1]) for i in range(0, len(phien) - so_phien + 1, buoc)]


def sigma_null_cac_cua_so(bang: pd.DataFrame, nhan: pd.DataFrame, spec: dict,
                          cua_so: list[tuple[str, str]]) -> list[float | None]:
    """σ_null của Δ (`thong_ke_null`) ở từng cửa sổ; `None` nếu cửa sổ chưa đủ phiên hay có < MIN_MA mã đủ."""
    ra = []
    for d0, d1 in cua_so:
        sub = bang[(bang["ngay"] >= d0) & (bang["ngay"] <= d1)]
        B, C, Y, phien, cot = cb.ma_tran_cap(sub, spec, nhan, phien_toi_da=cb.MOC_DOC)
        if len(phien) < cb.MOC_DOC or len(cot) < cb.MIN_MA:
            ra.append(None)
            continue
        ra.append(float(thong_ke_null(B, C, Y)[1]))
    return ra


def tom_tat_null(sds: list[float | None]) -> dict:
    """min · trung vị · max của các σ_null đo được (TRUNG VỊ là số phán). Không có cửa sổ nào thì tất cả None."""
    tot = [x for x in sds if x is not None]
    if not tot:
        return {"n_cua_so": 0, "n_cua_so_tong": len(sds), "min": None, "trung_vi": None, "max": None}
    return {"n_cua_so": len(tot), "n_cua_so_tong": len(sds), "min": float(min(tot)),
            "trung_vi": float(np.median(tot)), "max": float(max(tot))}


# ── Δ trong mẫu: đi qua `de_xuat`, có cắt lớp thứ hai ────────────────────────────────────────────────────

def dong_tu_bang(bang: pd.DataFrame) -> list[dict]:
    """Bảng điểm dày → dòng khuôn tab `decisions` (đúng khuôn `cham_bong.doc_quyet_dinh` đọc)."""
    cot = list(cb.THANH_PHAN)
    ra = []
    for i, r in enumerate(bang.to_dict("records")):
        ra.append({"signal_date": r["ngay"], "symbol": r["symbol"], "score": r["score"],
                   "components": json.dumps({k: r[k] for k in cot}), "at": 0, "seq": i})
    return ra


def de_xuat_den_moc(bang: pd.DataFrame, gia_close: pd.DataFrame, moc: str) -> list[dict]:
    """`de_xuat` trên dữ liệu CẮT `< moc` bằng `cat_den_phien` (lớp thứ hai của chặn rò).

    `gia_close`: ngày × mã (cột `close`); mọi phiên `>= moc` bị bỏ, kể cả khi bên gọi quên cắt. Dòng của `bang`
    sau phiên cuối trước mốc do `cat_den_phien` bỏ (nó là chỗ DUY NHẤT cắt dòng)."""
    ngay = gia_close.index.astype(str).str.slice(0, 10)
    phien_cuoi = int((ngay < moc).sum()) - 1
    dong, gia = cat_den_phien(dong_tu_bang(bang), gia_close, phien_cuoi)
    return de_xuat(dong, gia)


# ── PHIẾU: dẫn xuất từ TÊN spec, băm tiền đăng ký ────────────────────────────────────────────────────────

def dan_xuat_tu_ten(ten: str) -> dict:
    """Khuôn `dan_xuat` của bảng kiểm BƯỚC 305, SUY từ tên spec của họ F (không gõ tay)."""
    if ten == "deu":
        return {"loai": "deu", "tham_so": []}
    for tien_to, loai in (("mono_", "mono"), ("bo_", "bo_mot")):
        if ten.startswith(tien_to) and ten[len(tien_to):] in cb.THANH_PHAN:
            return {"loai": loai, "tham_so": [ten[len(tien_to):]]}
    raise ValueError(f"ten spec khong thuoc ho F: {ten!r}")


def hang_so_tieu_chi(k: int, moc_da_nhin: str) -> dict:
    """Mọi hằng số tiêu chí ĐỌC lúc chạy (không `khai_ngay`). `k` = K của sổ lúc chạy."""
    return {"alpha": cb.ALPHA, "luc": LUC, "he_so_luc": HE_SO_LUC, "p": P_TOP, "c": ROUND_TRIP_COST_PCT,
            "h": cb.NHIP, "k_phay": k + K_THEM, "moc_doc": cb.MOC_DOC, "min_ma": cb.MIN_MA,
            "moc_da_nhin": moc_da_nhin, "bien_khai_ngay": cx.BIEN_KHAI_NGAY, "buoc_cua_so": BUOC_CUA_SO,
            "hat": HAT, "so_hoan_vi": SO_HOAN_VI, "phan_vi_san": PHAN_VI_SAN}


def bam_tieu_chi(spec: dict, dan_xuat: dict, hang_so: dict) -> str:
    """sha256 của JSON chuẩn tắc (khoá sắp, `ensure_ascii=False`): spec, dẫn xuất, hằng số, N cần = 252, cửa sổ đọc."""
    goi = {"spec": spec, "dan_xuat": dan_xuat, "hang_so": hang_so, "n_can": cb.MOC_DOC,
           "cua_so_doc": {"so_phien": cb.MOC_DOC, "tu": "khai_ngay", "bien": cx.BIEN_KHAI_NGAY}}
    van = json.dumps(goi, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(van.encode("utf-8")).hexdigest()


def kiem_tran_thang(so: dict, spec: dict, khai_ngay: str) -> str | None:
    """Gọi `cham_bong.kiem_so_ung_vien` trên bản sổ GIẢ ĐỊNH có thêm phiếu; vượt trần tháng thì "TRAN_THANG"."""
    gia_dinh = copy.deepcopy(so)
    gia_dinh["ung_vien"]["UV-GIA-DINH"] = {"khai_ngay": khai_ngay, "mo_ta": "gia dinh", "ly_do": "gia dinh",
                                          "qua_sang": None, "spec": spec}
    try:
        cb.kiem_so_ung_vien(gia_dinh)
    except ValueError:
        return "TRAN_THANG"
    return None


def ly_do_phieu(kha_thi: dict, luc: dict) -> str:
    ra = []
    if not kha_thi["qua"]:
        ra.append(f"rao {kha_thi['rao']:.4f} > tran {kha_thi['tran']:.4f} (c = {kha_thi['c']:g})")
    if luc.get("khong_doc_duoc"):
        ra.append("khong co cua so 252 phien >= MIN_MA ma de do sigma_null")
    elif not luc["qua"]:
        ra.append(f"delta {luc['delta']:.4f} < MDE80 {luc['mde80']:.4f}")
    return "; ".join(ra) if ra else "qua ca hai cong"


def dung_phieu(muc: dict, kha_thi: dict, tom_null: dict, kp: int, bang_kiem: dict, bam: str, m: int) -> dict:
    """MỘT phiếu (mọi phiếu của họ F, kể cả bị loại). `muc` là một phần tử của kết quả `de_xuat`."""
    mde = mde80(tom_null["trung_vi"], kp)
    luc = cong_luc(muc["delta"], mde)
    trang_thai = trang_thai_phieu(kha_thi, luc)
    return {"ten": muc["ten"], "spec": muc["spec"], "dan_xuat": dan_xuat_tu_ten(muc["ten"]),
            "delta": float(muc["delta"]), "z": float(muc["z"]), "sd_null": float(muc["sd_null"]),
            "ic_spec": float(muc["ic_spec"]), "ic_diem_tinh_lai": float(muc["ic_da_ghi"]),
            "n_phien": int(muc["n_phien"]), "n_ma": int(muc["n_ma"]),
            "sigma_null_252": tom_null, "mde80": mde,
            "kiem_phieu": bang_kiem["ket_luan"],
            "kiem_phieu_muc": [[x["stt"], x["ket_qua"]] for x in bang_kiem["muc"]],
            "cong_kha_thi": kha_thi, "cong_luc": luc, "qua_ca_hai": trang_thai == "QUA_HAI_CONG",
            "bam": bam, "trang_thai": trang_thai, "m": int(m), "ly_do": ly_do_phieu(kha_thi, luc)}


# ── SỔ HỌ chỉ-thêm ───────────────────────────────────────────────────────────────────────────────────────

GHI_CHU_SO_HO = ("So ho de xuat cua may soan (C3 Lat 1, BUOC 317, DO 40). CHI THEM, khong sua, khong xoa. MOI lan "
                 "chay co mot khoi lan_chay va MOI phieu cua ho F (ke ca phieu bi loai): mau so cua viec chon. "
                 "K cua so ung vien van la so dong da KHAI (docs/ung-vien.json); phieu bi loai khong vao K.")


def so_ho_rong() -> dict:
    return {"_ghi_chu": GHI_CHU_SO_HO, "lan_chay": [], "phieu": []}


def them_vao_so(so_ho: dict, khoi: dict, phieu: list[dict]) -> dict:
    """Bản MỚI của sổ họ có thêm một lượt chạy: `khoi` (lan_chay) + MỌI `phieu`, kể cả bị loại. Không sửa đầu vào."""
    moi = copy.deepcopy(so_ho)
    lan = len(moi["lan_chay"]) + 1
    moi["lan_chay"].append(dict(khoi, lan=lan, so_phieu=len(phieu)))
    moi["phieu"].extend(dict(p, lan=lan) for p in phieu)
    return moi


def kiem_chi_them(cu: dict, moi: dict) -> list[str]:
    """Bản `moi` giữ nguyên TỪNG phần tử của `cu` (chỉ thêm ở cuối). Trả danh sách lỗi (rỗng là sạch)."""
    loi = []
    for khoa in ("lan_chay", "phieu"):
        a, b = cu.get(khoa, []), moi.get(khoa, [])
        if len(b) < len(a) or b[:len(a)] != a:
            loi.append(f"{khoa}: co phan tu cu bi sua/xoa")
    return loi


def kiem_so_ho(so_ho: dict, moc_da_nhin: str) -> list[str]:
    """Gác sổ họ: mỗi lượt chạy đủ phiếu họ F; mọi phiếu CÓ băm tính lại khớp (tính từ hằng số Ở HEAD)."""
    loi = []
    ten_dau = None
    for k in so_ho.get("lan_chay", []):
        ps = [p for p in so_ho.get("phieu", []) if p.get("lan") == k["lan"]]
        if len(ps) != k["so_phieu"]:
            loi.append(f"lan {k['lan']}: so_phieu {k['so_phieu']} != {len(ps)} phieu trong so")
        for p in ps:
            if p.get("m") != k["so_phieu"]:
                loi.append(f"lan {k['lan']} {p['ten']}: m {p.get('m')} != so_phieu {k['so_phieu']}")
            tinh = bam_tieu_chi(p["spec"], p["dan_xuat"], hang_so_tieu_chi(k["k"], moc_da_nhin))
            if tinh != p["bam"]:
                loi.append(f"lan {k['lan']} {p['ten']}: bam luu {p['bam'][:12]} != tinh lai {tinh[:12]} "
                           f"(hang so tieu chi o HEAD da doi sau luot chay?)")
        ten = sorted(p["ten"] for p in ps)
        if ten_dau is None:
            ten_dau = ten
        elif ten != ten_dau:
            loi.append(f"lan {k['lan']}: tap phieu khac lan dau")
    return loi
