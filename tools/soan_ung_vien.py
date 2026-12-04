"""Chạy TAY máy soạn ứng viên — C3 LÁT 1 (BƯỚC 317, ĐO 40). CHỈ ĐỌC cache; ghi đúng MỘT tệp khi có `--ghi`.

Tiêu chí ký trước: `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 40 (commit riêng, đẩy TRƯỚC khi file này tồn tại). Mọi số in
ra mang nhãn của ĐO: `[Da khai M#]` · `[Bao kem B#]`; số có nguồn là điểm tính lại mang thêm chữ "diem tinh lai".

KHÔNG SÀNG AI. Hàm thư viện `sang_ung_vien.diem_day` được gọi CHỈ để đo trần IC, σ và lực của năm điểm thành phần
(người dùng cho phép 03/12/2026, *"Cho dùng, chỉ để đo trần (Recommended)"*); khoá CLI của `tools/sang_ung_vien.py`
(`bang-day`, `sang`: ĐO 23 KHÔNG ĐẠT) còn nguyên. Điểm là điểm TÍNH LẠI, không phải điểm đã ghi (ρ(risk) = 0,7494).

CHẠY (MỘT lần chính thức; cache là thư mục của bản làm việc chính, CHỈ ĐỌC)
    ./.venv/Scripts/python.exe -X utf8 tools/soan_ung_vien.py --cache <.../backtest/cache> --ghi --commit-ky <sha>

Mã thoát: 0 đọc được (KHÔNG ĐẠT hoặc CÓ PHIẾU QUA) · 1 KHÔNG ĐỌC ĐƯỢC · 2 chưa kiểm được (đầu vào hỏng).
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))
sys.path.insert(0, str(GOC))      # gốc repo ĐỨNG TRƯỚC: `soan_ung_vien` phải là mô-đun gốc, không phải chính file này

import cham_bong as CB  # noqa: E402
import experiment_tran_dac_trung as E  # noqa: E402
import kiem_de_xuat as KD  # noqa: E402
import sang_ung_vien as S  # noqa: E402
import soan_ung_vien as SU  # noqa: E402

CACHE_MAC_DINH = GOC / "backtest" / "cache"
FILE_SO_HO = GOC / "docs" / "ho-de-xuat.json"
NHIP_B2 = 20


# ── nạp: cắt `< MOC_DA_NHIN` ngay lúc nạp, TRƯỚC mọi phép tính ───────────────────────────────────────────

def nap_gia(thu_muc: Path) -> tuple[dict, int, int]:
    """(giá đã cắt, số nến đọc, số nến bị cắt). Nến ngày ≥ `MOC_DA_NHIN` bị bỏ; lõi NÉM LỖI nếu còn sót."""
    tho = E.nap_gia(Path(thu_muc))
    gia = S.cat_gia(tho, S.MOC_DA_NHIN)
    S.kiem_khong_ro(gia=gia)
    n_tho = sum(len(d) for d in tho.values())
    return gia, n_tho, n_tho - sum(len(d) for d in gia.values())


def so_phien_mat_chan_troi(nhan: pd.DataFrame) -> int:
    """Số phiên ĐUÔI của bảng nhãn mà mọi nhãn là NaN (nhãn cần giá tới T+h+1): không điền từ nến ≥ mốc."""
    co = nhan.notna().any(axis=1).to_numpy()
    return int(len(co)) if not co.any() else int(len(co) - 1 - np.flatnonzero(co)[-1])


def bam_cache(thu_muc: Path, ma: list[str]) -> str:
    """sha256 của danh sách (mã, sha256 nội dung tệp CSV) theo thứ tự mã: băm tệp kê cache lúc chạy."""
    dong = []
    for m in sorted(ma):
        f = Path(thu_muc) / f"{m}.csv"
        dong.append(f"{m}:{hashlib.sha256(f.read_bytes()).hexdigest()}" if f.exists() else f"{m}:-")
    return hashlib.sha256("\n".join(dong).encode("utf-8")).hexdigest()


# ── lõi: MỘT đường cho mọi lượt chạy ─────────────────────────────────────────────────────────────────────

def chay(gia: dict, phan_tich, so_uv: dict, tien_do=None, bat_dau_hang: int = E.MIN_HIST,
         so_hoan_vi: int = SU.SO_HOAN_VI, hat: int = SU.HAT) -> dict:
    """Mọi số của ĐO 40 từ giá ĐÃ cắt. Không đọc đĩa, không ghi đĩa; `phan_tich` là máy chấm (thật hay giả)."""
    t0 = time.time()
    nhan = S.nhan_sach(gia)
    mat = so_phien_mat_chan_troi(nhan)
    bang = S.diem_day(gia, nhan, phan_tich, tien_do, bat_dau_hang=bat_dau_hang)
    S.kiem_khong_ro(bang=bang, gia=gia)
    kq = {"du_lieu": {"so_ma": len(gia), "so_phien_nhan": int(len(nhan)), "so_phien_mat_chan_troi": mat,
                      "n_hang_bang": int(len(bang)), "so_phien_bang": int(bang["ngay"].nunique()) if len(bang) else 0},
          "k": CB.so_da_sang(so_uv), "k_phay": SU.k_phay(so_uv)}
    cs = S.cua_so_sang(bang.pivot(index="ngay", columns="symbol", values="score"), nhan) if len(bang) else None
    if cs is None:
        kq.update(ket_cuc="KHONG DOC DUOC", ly_do=f"khong co cua so >= {CB.MIN_MA} ma du", phieu=[])
        return kq
    s, ma_du = cs
    bs = SU.bang_cua_so(bang, s, ma_du)
    X, y, chi_so = SU.lap_hang(bs, nhan)
    sigma = SU.sigma_nhan(y)
    tran = SU.tran_ic(X, y)
    kha_thi = SU.cong_kha_thi(tran, sigma)
    nhan20 = E.nhan_vuot_ro(gia, NHIP_B2)
    nhan20.index = nhan20.index.astype(str).str.slice(0, 10)
    _, y20, _ = SU.lap_hang(bs, nhan20)
    tran20 = SU.tran_ic(X, y20)
    gia_close = pd.DataFrame({m: d["close"] for m, d in gia.items()}).sort_index()
    xep = SU.de_xuat_den_moc(bs, gia_close, S.MOC_DA_NHIN)
    cua_so = SU.cac_cua_so(bang, nhan)
    hang_so = SU.hang_so_tieu_chi(kq["k"], S.MOC_DA_NHIN)
    phieu = []
    for it in xep:
        tn = SU.tom_tat_null(SU.sigma_null_cac_cua_so(bang, nhan, it["spec"], cua_so))
        dx = SU.dan_xuat_tu_ten(it["ten"])
        bk = KD.kiem_phieu({"spec": it["spec"], "dan_xuat": dx, "da_doc_ket_qua_som": False}, so_uv)
        p = SU.dung_phieu(it, kha_thi, tn, kq["k_phay"], bk, SU.bam_tieu_chi(it["spec"], dx, hang_so), len(xep))
        if p["qua_ca_hai"] and SU.kiem_tran_thang(so_uv, p["spec"], datetime.date.today().isoformat()):
            p["trang_thai"] = "TRAN_THANG"
        phieu.append(p)
    lech = abs(tran20 - SU.TRAN_BUOC7_H20)
    kq.update(s=s, so_ma_du=len(ma_du), n_hang_phep_do=int(len(y)), so_cua_so_252=len(cua_so),
              tran=tran, sigma=sigma, kha_thi=kha_thi, tran_h20=tran20, lech_b2=float(lech),
              nghi_ro=bool(lech > SU.DO_LECH_B2),
              rao={k: SU.rao_tai_chi_phi(sigma, c) for k, c in SU.cac_muc_c().items()},
              san_nhieu_p95=SU.san_nhieu_p95(X, y, chi_so, so=so_hoan_vi, hat=hat),
              phieu=phieu, ket_cuc=SU.ket_cuc(phieu), giay=round(time.time() - t0, 1))
    return kq


def in_ket_qua(kq: dict, in_dong=print) -> None:
    """In DỮ LIỆU THÔ trước, rồi từng số mang nhãn của ĐO 40."""
    in_dong("== DU LIEU [Bao kem B4] (so cua du lieu, khong phai cua phep do) ==")
    for k, v in kq["du_lieu"].items():
        in_dong(f"  {k} = {v}")
    if "tran" not in kq:
        in_dong(f"KET CUC (M8): {kq['ket_cuc']} - {kq['ly_do']}")
        return
    in_dong(f"  cua_so_s = {kq['s']} · so_ma_du = {kq['so_ma_du']} · n_hang_phep_do = {kq['n_hang_phep_do']}"
            f" · so_cua_so_252 = {kq['so_cua_so_252']} · K = {kq['k']} · K' = {kq['k_phay']}")
    in_dong("== SO DA KHAI (diem tinh lai, h = 21) ==")
    in_dong(f"  [Da khai M1] tran IC trong mau = {kq['tran']:.6f}")
    in_dong(f"  [Da khai M2] sigma nhan h=21 = {kq['sigma']:.4f} % (phai ~ 10, khong ~ 0,10)")
    kt = kq["kha_thi"]
    in_dong(f"  [Da khai M3] rao hoa von c={kt['c']:g} = {kt['rao']:.6f} · cong kha thi (M3 <= M1): "
            f"{'QUA' if kt['qua'] else 'LOAI'}")
    in_dong("  [Da khai M4-M6] theo spec: delta · z · ic · sigma_null(252: min/trung vi/max, so cua so) · MDE80")
    for p in kq["phieu"]:
        tn = p["sigma_null_252"]
        in_dong(f"    {p['ten']:<22} delta={p['delta']:+.5f} z={p['z']:+.3f} ic={p['ic_spec']:+.5f}"
                f" ic_diem_tinh_lai={p['ic_diem_tinh_lai']:+.5f} | sd_null252 min={tn['min']} tv={tn['trung_vi']}"
                f" max={tn['max']} ({tn['n_cua_so']}/{tn['n_cua_so_tong']}) | MDE80={p['mde80']}")
    n = len(kq["phieu"])
    n_kha = sum(p["cong_kha_thi"]["qua"] for p in kq["phieu"])
    n_luc = sum(p["cong_luc"]["qua"] for p in kq["phieu"])
    n_hai = sum(p["qua_ca_hai"] for p in kq["phieu"])
    n_rej = sum(p["qua_ca_hai"] and p["kiem_phieu"] == KD.REJECT for p in kq["phieu"])
    in_dong(f"  [Da khai M7] qua cong kha thi · qua cong luc · qua ca hai: {n_kha}/{n} · {n_luc}/{n} · {n_hai}/{n}"
            f" (trong so qua ca hai, bi bang kiem BUOC 305 gan REJECT: {n_rej})")
    in_dong("  [Bao kem B5] bang kiem BUOC 305 (chi in, khong loai) va trang thai tung phieu:")
    for p in kq["phieu"]:
        in_dong(f"    {p['ten']:<22} {p['trang_thai']:<14} kiem_phieu={p['kiem_phieu']:<6} {p['ly_do']}")
    in_dong("== BAO KEM (khong phan) ==")
    in_dong(f"  [Bao kem B1] san nhieu dich vong p95 (h=21) = {kq['san_nhieu_p95']:.6f}")
    in_dong(f"  [Bao kem B2] tran IC h=20 cung cua so = {kq['tran_h20']:.6f} · |lech so voi 0,0071| = "
            f"{kq['lech_b2']:.6f} · nghi ro/loi cua so (> {SU.DO_LECH_B2}): {'CO' if kq['nghi_ro'] else 'khong'}")
    c, r = SU.cac_muc_c(), kq["rao"]
    in_dong(f"  [Bao kem B3] rao c={c['do21']:g}: {r['do21']:.6f} · c={c['buoc7']:g}: {r['buoc7']:.6f} (khong phan)")
    in_dong(f"  [Bao kem B6] thoi gian chay = {kq['giay']} giay")
    in_dong(f"KET CUC (M8): {kq['ket_cuc']}")


def khoi_lan_chay(kq: dict, ngay: str, commit_ky: str, commit_ma: str, bam_cache_: str, cache: str) -> dict:
    return {"ngay": ngay, "commit_ky": commit_ky, "commit_ma": commit_ma, "bam_cache": bam_cache_,
            "cache": cache, "cua_so_s": kq["s"], "sigma": kq["sigma"], "tran": kq["tran"],
            "tran_h20": kq["tran_h20"], "rao": kq["rao"], "k": kq["k"], "k_phay": kq["k_phay"],
            "so_cua_so_252": kq["so_cua_so_252"], "ket_cuc": kq["ket_cuc"]}


def ghi_so_ho(duong: Path, kq: dict, khoi: dict) -> None:
    """Thêm MỘT lượt chạy vào sổ họ (chỉ-thêm), kiểm lại rồi ghi qua tệp tạm."""
    duong = Path(duong)
    cu = json.loads(duong.read_text(encoding="utf-8")) if duong.exists() else SU.so_ho_rong()
    moi = SU.them_vao_so(cu, khoi, kq["phieu"])
    loi = SU.kiem_chi_them(cu, moi) + SU.kiem_so_ho(moi, S.MOC_DA_NHIN)
    if loi:
        raise ValueError("so ho khong hop le: " + "; ".join(loi))
    tam = duong.with_name(duong.name + ".tam")
    tam.write_text(json.dumps(moi, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tam, duong)


def _git(*doi) -> str:
    r = subprocess.run(["git", *doi], cwd=str(GOC), capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip() if r.returncode == 0 else ""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cache", default=str(CACHE_MAC_DINH), help="thu muc cache gia (CHI DOC)")
    ap.add_argument("--ghi", action="store_true", help=f"ghi them mot luot vao {FILE_SO_HO.name}")
    ap.add_argument("--commit-ky", default="", help="ma bam commit KY (bat buoc khi --ghi)")
    ap.add_argument("--ngay", default=datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    if a.ghi and not a.commit_ky:
        print("CHUA KIEM DUOC: --ghi can --commit-ky", file=sys.stderr)
        return 2
    try:
        so_uv = CB.doc_so_ung_vien()
        gia, n_tho, n_cat = nap_gia(Path(a.cache))
    except (OSError, ValueError) as e:
        print(f"CHUA KIEM DUOC: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    if not gia:
        print("CHUA KIEM DUOC: khong nap duoc ma nao", file=sys.stderr)
        return 2
    print(f"nap: {len(gia)} ma · {n_tho} nen doc · {n_cat} nen BI CAT (>= {S.MOC_DA_NHIN}) · cache {a.cache}",
          flush=True)
    kq = chay(gia, S.phan_tich_that(), so_uv, tien_do=S._in_tien_do)
    in_ket_qua(kq)
    if kq["ket_cuc"] == "KHONG DOC DUOC":
        return 1
    if a.ghi:
        khoi = khoi_lan_chay(kq, a.ngay, a.commit_ky, _git("rev-parse", "HEAD"),
                             bam_cache(Path(a.cache), sorted(gia)), str(a.cache))
        ghi_so_ho(FILE_SO_HO, kq, khoi)
        print(f"da ghi them mot luot vao {FILE_SO_HO}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
