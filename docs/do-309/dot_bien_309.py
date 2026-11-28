"""Vong dot bien BUOC 309 (Dow phan 2, Lat 3a: tools/mo_ta_dow_hai_chi_so.py) — chay tren BAN SAO cua cay lam viec.

Chay tu goc ban sao:  <python cua .venv chinh> -X utf8 docs/do-309/dot_bien_309.py <dung_cu|gac_nhap|tat_ca>
Ma thoat 1 neu con phat SONG (rong la du do). Moi phat chay pytest tren file gac cua no, roi HOAN TRA tung byte.
GIT_DIR duoc tro vao thu muc khong co that: neu mot phat lam gac "khong chay duoi pytest" mat tac dung thi `git` that
cung KHONG chay (khong fetch, khong doc cay that).

Nhom `dung_cu`: dot bien len `tools/mo_ta_dow_hai_chi_so.py` voi `tests/test_mo_ta_dow_hai_chi_so.py` lam gac. Ba phat cua
dac ta §6 hang 3 (confirmed_ts sai ngay · dem trung lat · cua so M4 ±3 -> ±1) nam dau danh sach.
Nhom `gac_nhap`: bo dong cho phep cua dung cu trong hai danh sach nhap (`tests/test_dow_hai_chi_so_buc_tuong.py` va
`tests/test_cau_truc_gia.py`): hai gac ay phai do.

PHAT TUONG DUONG (khong the do, ghi o day de khong ai tim): duong `duong.exists()` trong `chay_chinh_thuc` la lop phong thu thu hai
sau dieu 6a cua cua; xoa no khong doi hanh vi vi `kiem_cong` da chan truoc.
"""
from __future__ import annotations

import os
import pathlib
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
WT = pathlib.Path(__file__).resolve().parents[2]
os.environ["GIT_DIR"] = str(WT / "khong-co-git-that")
sys.path.insert(0, str(WT / "tools"))
os.chdir(WT)
from va_an_toan import dot_bien_bo  # noqa: E402

DC = str(WT / "tools" / "mo_ta_dow_hai_chi_so.py")
LENH = ["-m", "pytest", "tests/test_mo_ta_dow_hai_chi_so.py", "-q", "-x", "-n", "4", "-p", "no:cacheprovider"]

DUNG_CU = [
    # ── ba phat cua dac ta §6 hang 3 ──
    ("S1. confirmed_ts sai ngay o bang M2 (ngay_ket = ngay mo)", '"k_ket": d.k_ket, "ngay_ket": d.ngay_ket,', '"k_ket": d.k_ket, "ngay_ket": d.ngay_mo,'),
    ("S2. dem trung lat o M1 (danh sach)", '"chieu": x.chieu} for x in lat]', '"chieu": x.chieu} for x in tuple(lat) + tuple(lat)]'),
    ("S2b. dem trung lat o M1 (so n)", '"n": len(lat), "cach_doc"', '"n": 2 * len(lat), "cach_doc"'),
    ("S2c. dem trung lat o M4", "m4_tap([x.k for x in lat], khe, c.ngay)", "m4_tap([x.k for x in lat] * 2, khe, c.ngay)"),
    ("S2d. dem trung lan doi trang thai o M3", '"so_lan_doi": len(doi), "doi_o_hang": doi}', '"so_lan_doi": 2 * len(doi), "doi_o_hang": doi}'),
    ("S2e. dem trung lan doi trang thai o M4", "m4_tap(doi_trang_thai(c.gia_tri[w]), khe, c.ngay)", "m4_tap(doi_trang_thai(c.gia_tri[w]) * 2, khe, c.ngay)"),
    ("S3. cua so M4 chinh ±3 -> ±1", '"M4": {CAP_CHINH: _loc_m4(m4, (3,))},', '"M4": {CAP_CHINH: _loc_m4(m4, (1,))},'),
    ("S3b. B1 ±1/±5 -> ±1/±3", '"B1": {CAP_CHINH: _loc_m4(m4, (1, 5))}', '"B1": {CAP_CHINH: _loc_m4(m4, (1, 3))}'),
    ("S3c. lưới cua so doi 3 -> 1", "CUA_SO_M4 = (1, 3, 5)", "CUA_SO_M4 = (1, 1, 5)"),
    ("S3d. dem trong cua so dung < thay vi <=", "sum(1 for _, d in giu if d <= k)", "sum(1 for _, d in giu if d < k)"),
    # ── sau dieu cua cua, bo tung dieu ──
    ("G1. bo dieu 1 (fetch)", '    if rc != 0:\n        thieu.append(f"git fetch origin main', '    if False:\n        thieu.append(f"git fetch origin main'),
    ("G2. bo dieu 2 (muc ĐO 39 o origin/main)", '    if do_main is None:\n        thieu.append(f"origin/main:{DUONG_TIEU_CHI}', '    if False:\n        thieu.append(f"origin/main:{DUONG_TIEU_CHI}'),
    ("G3. bo dieu 3 (lenh nguyen van)", "        if chuan_hoa(LENH_CHINH_THUC) not in chuan_hoa(do_main):", "        if False:"),
    ("G4a. bo dieu 4a (ĐO 39 cay = origin/main)", "        if do_cay is None or chuan_hoa(do_cay) != chuan_hoa(do_main):", "        if False:"),
    ("G4b. bo dieu 4b (moi file ghim)", "    for f in FILE_GHIM:\n        rc, _ = git(", "    for f in ():\n        rc, _ = git("),
    ("G4c. chi kiem file ghim dau", "    for f in FILE_GHIM:\n        rc, _ = git(", "    for f in FILE_GHIM[:1]:\n        rc, _ = git("),
    ("G4d. bo dieu 4c (file ghim phai co o origin/main)", '        rc, _ = git("cat-file", "-e", f"origin/main:{f}")\n        if rc != 0:\n            thieu.append(f"{f} khong co o origin/main',
     '        rc, _ = git("cat-file", "-e", f"origin/main:{f}")\n        if False:\n            thieu.append(f"{f} khong co o origin/main'),
    ("G5. bo dieu 5 (to tien)", '    if rc != 0:\n        thieu.append("origin/main khong phai to tien cua HEAD")', '    if False:\n        thieu.append("origin/main khong phai to tien cua HEAD")'),
    ("G6a. bo dieu 6a (file da co o cay)", "    if co:\n", "    if False:\n"),
    ("G6b. bo dieu 6b (file da co o origin/main)", '    if rc == 0:\n        thieu.append(f"{TEN_KET_QUA} da co o origin/main', '    if False:\n        thieu.append(f"{TEN_KET_QUA} da co o origin/main'),
    ("G7. cua chi in dieu thieu dau tien", "        raise CongTu(thieu)\n    rc, head = git", "        raise CongTu(thieu[:1])\n    rc, head = git"),
    ("G8. tem phep chay luon hop le", "        return self.tem == _tem(self.sha_do, self.head, self.goc_main)", "        return True"),
    ("G9. FILE_GHIM bo data_quality.py", '"nguon_gia_cong_khai.py", "data_quality.py")', '"nguon_gia_cong_khai.py")'),
    ("G9b. FILE_GHIM bo nguon_gia_cong_khai.py", '"nguon_gia_cong_khai.py", "data_quality.py")', '"data_quality.py")'),
    ("G10. chay chinh thuc khong qua cua", "    phep = kiem_cong(git=git, van_ban_cay=van_ban_cay, ton_tai_cay=ton_tai_cay)", '    phep = PhepChay("", "", "", "")'),
    ("G11. ghim nguon khong goi", "    kiem_ghim_nguon(kq)\n    iboard =", "    iboard ="),
    ("G12. rao pytest bo", '    if "pytest" in sys.modules and (git is git_that or http is None):', "    if False:"),
    ("G12b. rao pytest chi git", "(git is git_that or http is None)", "(git is git_that)"),
    ("G12c. rao pytest chi http", "(git is git_that or http is None)", "(http is None)"),
    # ── chay thu ──
    ("D1. chay thu bo tu choi duong chinh thuc", "    if ra == Path(DUONG_KET_QUA).resolve():", "    if False:"),
    ("D2. chay thu ghi duong chinh thuc", "    ra.parent.mkdir(parents=True, exist_ok=True)\n    va_an_toan.ghi(ra, _json(ket))",
     "    Path(DUONG_KET_QUA).parent.mkdir(parents=True, exist_ok=True)\n    va_an_toan.ghi(DUONG_KET_QUA, _json(ket))"),
    ("D3. doi chung truot van ghi file (chay thu)", '    ket = do_tren_bang(kq, ky, vn30_iboard=vn30_iboard)\n    ket["che_do"] = "thu"',
     '    try:\n        ket = do_tren_bang(kq, ky, vn30_iboard=vn30_iboard)\n    except DoiChungTruot as e:\n        ket = e.ket\n    ket["che_do"] = "thu"'),
    ("D3b. doi chung truot van ghi file (chinh thuc)", "    ket = do_tren_bang(kq, _doc_ky() if ky is None else ky, vn30_iboard=iboard)",
     "    try:\n        ket = do_tren_bang(kq, _doc_ky() if ky is None else ky, vn30_iboard=iboard)\n    except DoiChungTruot as e:\n        ket = e.ket"),
    ("D3c. do_tren_bang khong nem DoiChungTruot", "    if that_bai:\n        raise DoiChungTruot(ket, that_bai)", "    if False:\n        raise DoiChungTruot(ket, that_bai)"),
    # ── luat nguon M4 ──
    ("N1. thu_cap dem truoc 2025-03", 'NGUON_DUOC_DEM = {"truoc_v4": ("hose",),', 'NGUON_DUOC_DEM = {"truoc_v4": ("hose", "thu_cap"),'),
    ("N1b. thu_cap dem tu 2025-03", '"tu_v4": ("hose", "tinh_theo_luat")}', '"tu_v4": ("hose", "tinh_theo_luat", "thu_cap")}'),
    ("N1c. thu_cap dem o dem_duoc (gõ cứng)", '    return nguon_loai in NGUON_DUOC_DEM[', '    return nguon_loai == "thu_cap" or nguon_loai in NGUON_DUOC_DEM['),
    ("N2. bien ngay luat v4 > thay vi >=", 'ngay_hieu_luc >= NGAY_V4 else "truoc_v4"', 'ngay_hieu_luc > NGAY_V4 else "truoc_v4"'),
    ("N2b. tinh_theo_luat dem ca truoc 2025-03", '"truoc_v4": ("hose",),', '"truoc_v4": ("hose", "tinh_theo_luat"),'),
    ("N3. khong_tim_duoc dem duoc", '"tu_v4": ("hose", "tinh_theo_luat")}', '"tu_v4": ("hose", "tinh_theo_luat", "khong_tim_duoc")}'),
    # ── hai lang gieng, ky thieu ngay ──
    ("K1. bo dieu lang gieng sau dem duoc", "    if truoc is None or sau is None or not truoc.dem_duoc or not sau.dem_duoc:", "    if truoc is None or sau is None or not truoc.dem_duoc:"),
    ("K1b. bo dieu lang gieng truoc dem duoc", "    if truoc is None or sau is None or not truoc.dem_duoc or not sau.dem_duoc:", "    if truoc is None or sau is None or not sau.dem_duoc:"),
    ("K1c. thieu lang gieng sau van giu", "    if truoc is None or sau is None or not truoc.dem_duoc or not sau.dem_duoc:", "    if truoc is None or not truoc.dem_duoc or (sau is not None and not sau.dem_duoc):"),
    ("K2. bo qua ky thieu ngay giua hai khe", "    if truoc is not sau and truoc.sau_co_thieu:", "    if False:"),
    ("K2b. khe_hang bo qua dong ky khong ngay", "        if d is None:\n            kho.append([None, False, False])\n            continue\n", "        if d is None:\n            continue\n"),
    ("K2c. khe_hang khong danh dau thieu-sau", "            if cuoi_co_ngay is not None:\n                cuoi_co_ngay[2] = True", "            pass"),
    ("K2d. khe_hang bo dong ro null", '        if e["loai"] == "dinh_ky" and (e["ro"] is None or set(e["ro"]) & set(RO_CUA_M4)):', '        if e["loai"] == "dinh_ky" and e["ro"] is not None and set(e["ro"]) & set(RO_CUA_M4):'),
    ("K2e. khe_hang khong loc theo ro", '        if e["loai"] == "dinh_ky" and (e["ro"] is None or set(e["ro"]) & set(RO_CUA_M4)):', '        if e["loai"] == "dinh_ky":'),
    ("K2f. khe_hang khong loc ngoai_ky", '        if e["loai"] == "dinh_ky" and (e["ro"] is None', '        if (e["ro"] is None'),
    ("K3. khoang cach lay xa nhat", "    return True, min(t - truoc.row, sau.row - t)", "    return True, max(t - truoc.row, sau.row - t)"),
    ("K4. khe dau bang tinh sai (< thanh <=)", "        if d is None or d < ngay[0] or d > ngay[-1]:", "        if d is None or d <= ngay[0] or d > ngay[-1]:"),
    ("K4b. khe cuoi bang tinh sai (> thanh >=)", "        if d is None or d < ngay[0] or d > ngay[-1]:", "        if d is None or d < ngay[0] or d >= ngay[-1]:"),
    ("K5. ngay roi vao hang ke tiep (>= thanh >)", "        row = next(i for i, x in enumerate(ngay) if x >= d)", "        row = next(i for i, x in enumerate(ngay) if x > d)"),
    ("K6. gop cung hang dem neu MOT dem duoc", "(cu[1] if cu else True) and dem, ", "(cu[1] if cu else False) or dem, "),
    ("K7. cung ngay chi dem khi ca hai dem", "            gop[1] = gop[1] or dem", "            gop[1] = gop[1] and dem"),
    # ── doc ky truoc (n < 5) ──
    ("R1. NGUONG_LAT 5 -> 4", "NGUONG_LAT = 5 ", "NGUONG_LAT = 4 "),
    ("R1b. NGUONG_LAT 5 -> 6", "NGUONG_LAT = 5 ", "NGUONG_LAT = 6 "),
    ("R2. m4_tap du: >= thanh >", "    du = len(giu) >= NGUONG_LAT", "    du = len(giu) > NGUONG_LAT"),
    ("R3. M2 du dung max thay vi min", "def _m2(c: _Cap) -> dict:\n    du = min(", "def _m2(c: _Cap) -> dict:\n    du = max("),
    ("R3b. M3 du dung max thay vi min", "def _m3(c: _Cap) -> dict:\n    du = min(", "def _m3(c: _Cap) -> dict:\n    du = max("),
    ("R3c. M2 in ty le ca khi n < 5", "len(xn) / len(ds) if du and ds else None", "len(xn) / len(ds) if ds else None"),
    ("R3d. M3 in ty le ca khi n < 5", '"ty_le_hang": {g: v / n for g, v in dem.items()} if du else None,', '"ty_le_hang": {g: v / n for g, v in dem.items()},'),
    ("R3e. M2 trung vi ca khi n < 5", "_trung_vi([d.tre for d in xn]) if du else None", "_trung_vi([d.tre for d in xn])"),
    ("R3f. M3 dem hang theo trang thai ca khi n < 5", "if du else None,\n            \"ty_le_hang\"", ",\n            \"ty_le_hang\""),
    ("R4. _cach_doc >= thanh >", '    return "dem_va_liet_ke" if n >= NGUONG_LAT else "chi_liet_ke"', '    return "dem_va_liet_ke" if n > NGUONG_LAT else "chi_liet_ke"'),
    ("R5. ty le xac nhan chia sai", "len(xn) / len(ds) if du", "len(xn) / (len(ds) + 1) if du"),
    ("R6. ty le trong chia sai", "{k: v / len(giu) for k, v in so_trong.items()}", "{k: v / (len(giu) + 1) for k, v in so_trong.items()}"),
    # ── M2: trai chieu, ly do, tre ──
    ("T1. tre cua doan khong xac nhan lo ra", '"tre": d.tre if d.ket_qua == D.XAC_NHAN else None, "ly_do": d.ly_do}', '"tre": d.tre, "ly_do": d.ly_do}'),
    ("T2. trai chieu dem nguoc", '"trai_chieu": sum(1 for d in ds if d.chieu is None),', '"trai_chieu": sum(1 for d in ds if d.chieu is not None),'),
    ("T3. ly do dem nguoc", "d.ket_qua == D.KHONG_XAC_NHAN and d.ly_do == ly)", "d.ket_qua == D.KHONG_XAC_NHAN and d.ly_do != ly)"),
    ("T4. tre_xac_nhan lay moi doan", '"tre_xac_nhan": [d.tre for d in xn],', '"tre_xac_nhan": [d.tre for d in ds],'),
    ("T5. doi trang thai tinh ca doi chieu", "    return [D.trang_thai_cap_tai(doan, t).gia_tri for t in range(n)]",
     "    return [(D.trang_thai_cap_tai(doan, t).gia_tri, D.trang_thai_cap_tai(doan, t).chieu) for t in range(n)]"),
    ("T6. doi trang thai bat dau tu hang 0", "    return [t for t in range(1, len(gia_tri)) if gia_tri[t] != gia_tri[t - 1]]", "    return [t for t in range(0, len(gia_tri)) if gia_tri[t] != gia_tri[t - 1]]"),
    # ── doi chung ──
    ("C1. (i) khong kiem moi doan xac_nhan tre 0", "            tot = len(ds) == len(c.lat_a) and all(d.ket_qua == D.XAC_NHAN and d.tre == 0 for d in ds)", "            tot = True"),
    ("C1b. (i) bo ca hai thanh phan chong rong", '    if not c.lat_a:\n        loi.append(_khong_kiem_duoc(f"{c.a} không có lật nào để tự ghép"))\n    else:',
     "    if False:\n        pass\n    else:"),
    ("C2. (ii) khong so sanh", "            if [_khoa_doan(d, True) for d in xuoi] != [_khoa_doan(d, False) for d in nguoc]:", "            if False:"),
    ("C2b. (ii) bo chong rong", "    if tong == 0 and not loi:", "    if False:"),
    ("C3. (iii) chi mot hang t trong hai", "        for t in range(n):\n            la = lat_tien_to", "        for t in range(0, n, 2):\n            la = lat_tien_to"),
    ("C3b. (iii) khong so sanh", "                if D.trang_thai_cap_tai(cat, t) != D.trang_thai_cap_tai(c.doan[w], t):", "                if False:"),
    ("C3c. (iii) chi mot o w", "            for w in LUOI_W:\n                cat = D.ghep_cap", "            for w in LUOI_W[:1]:\n                cat = D.ghep_cap"),
    ("C3d. (iii) chi cap chinh", "    for c in caps.values():\n        n = len(c.ngay)\n        if n == 0:", "    for c in list(caps.values())[:1]:\n        n = len(c.ngay)\n        if n == 0:"),
    ("C4. (iv) bo kiem gia_dong", "    if abs(dong - e.gia_dong) > 1e-9:", "    if False:"),
    ("C4b. (iv) bo kiem pha moc theo chieu", "    elif not ((dong - p.gia > DUNG_SAI_CHI_SO) if dinh else (p.gia - dong > DUNG_SAI_CHI_SO)):", "    elif False:"),
    ("C4c. (iv) bo kiem gia pivot", "        if abs(gia_bang - p.gia) > 1e-9:", "        if False:"),
    ("C4d. (iv) bo kiem chieu/loai moc", "    if not ((e.chieu == C.TANG and dinh) or (e.chieu == C.GIAM and p.loai == C.DAY)):", "    if False:"),
    ("C4e. (iv) chi lat dau", "        for e in ev:\n            loi += _kiem_may_mot_lat(e, df, c.ngay, ten)", "        for e in ev[:1]:\n            loi += _kiem_may_mot_lat(e, df, c.ngay, ten)"),
    ("C4f. (iv) chon ba lat bo lat giua", "    return tuple(sorted({0, n // 2, n - 1}))", "    return tuple(sorted({0, n - 1}))"),
    ("C4g. (iv) dung sai pha moc 0.005 -> 0", "DUNG_SAI_CHI_SO = 0.005 ", "DUNG_SAI_CHI_SO = 0.0 "),
    ("C5. (v) khong so bam", '    loi_v = [f"{k}: băm đầu vào đổi trong lúc đo" for k in truoc if truoc[k] != sau.get(k)]', "    loi_v = []"),
    ("C5b. bam_bang co chi muc", "df.to_csv(index=False, ", "df.to_csv(index=True, "),
    ("C6. (vi) hop thay vi giao ngay chung", "pd.Index(vn30_vndirect.df[\"time\"]).intersection(", "pd.Index(vn30_vndirect.df[\"time\"]).union("),
    # ── nguon ghim ──
    ("P1. ghim: khong kiem nguon vndirect", '        elif r.nguon != "vndirect":', "        elif False:"),
    ("P1b. ghim: khong kiem lich su ngan hon", "        elif r.lich_su_ngan_hon:", "        elif False:"),
    ("P1c. ghim: chuoi khong doc duoc bi bo qua", "        if r.df is None:\n            loi.append(r.thong_bao())", "        if r.df is None:\n            pass"),
    ("P2. (vi) khong bao boc http iBoard", "http=http_chi_nguon(http, ng.NGUON_IBOARD)", "http=http"),
    ("P2b. http_chi_nguon cho qua moi URL", "        if not url.startswith(tien_to):", "        if False:"),
    ("P2c. http_chi_nguon nem loi tam (thu lai)", "            raise ng.NguonGiaLoi(f\"đối chứng (vi) chỉ dùng", "            raise ng._LoiTam(f\"đối chứng (vi) chỉ dùng"),
    # ── dong lenh va ma thoat ──
    ("X1. doi chung truat tra ma cua", "        return THOAT_DOI_CHUNG", "        return THOAT_CUA"),
    ("X1b. du lieu khong dung tra ma cua", "        return THOAT_DU_LIEU", "        return THOAT_CUA"),
    ("X1c. cua tu choi tra ma doi chung", "        return THOAT_CUA\n    except DoiChungTruot", "        return THOAT_DOI_CHUNG\n    except DoiChungTruot"),
    ("X2. --kiem-cua khong doc cua", '            kiem_cong(git=git, van_ban_cay=kw.get("van_ban_cay"), ton_tai_cay=kw.get("ton_tai_cay"))', "            pass"),
    ("X3. ban_dau.git doi cho", '{"head": phep.head, "origin_main": phep.goc_main}', '{"head": phep.goc_main, "origin_main": phep.head}'),
    ("X4. ve_ba_khoi bo dong khong bao duoc", '        d.append(f"- **M4** — không báo được vì {m4[\'khong_bao_duoc\']}")', '        d.append("- **M4** ghi chú")'),
    ("X5. M4 khong_bao_duoc khi n_giu == 0 thanh <= 5", 'if nen["n_giu"] == 0 else None', 'if nen["n_giu"] <= 5 else None'),
    # ── schema ──
    ("Y1. kiem_ky: ngay null cho moi nguon", "            if not khong_tim:\n                raise ValueError(f\"dòng {i}: ngay_hieu_luc null", "            if False:\n                raise ValueError(f\"dòng {i}: ngay_hieu_luc null"),
    ("Y2. kiem_ky: ky_ten xet ca ngoai ky", '        if ten is not None and e["loai"] == "dinh_ky":', "        if ten is not None:"),
    ("Y3. kiem_ky: trich toi da 16 tu", 'len(e["trich"].split()) > 15', 'len(e["trich"].split()) > 16'),
    ("Y4. kiem_ky: chi hose can url", 'if e["nguon_loai"] in ("hose", "thu_cap") and not', 'if e["nguon_loai"] in ("hose",) and not'),
    ("Y5. kiem_ky: ro null cho moi nguon", "            if not khong_tim:\n                raise ValueError(f\"dòng {i}: ro null", "            if False:\n                raise ValueError(f\"dòng {i}: ro null"),
    ("Y6. kiem_ky: khong kiem thu tu ngay", '            if truoc is not None and e["ngay_hieu_luc"] < truoc:', "            if False:"),
    ("Y7. kiem_ky: KHOA_BAT_BUOC bo tieu_de", '"nguon_loai", "url", "tieu_de", "ngay_thong_bao", "trich")', '"nguon_loai", "url", "ngay_thong_bao", "trich")'),
    # ── nhap ──
    ("I1. import do_dow_cau_truc", "import va_an_toan  # noqa: E402\n", "import va_an_toan  # noqa: E402\nimport do_dow_cau_truc  # noqa\n"),
    ("I1b. import paper_trading", "import va_an_toan  # noqa: E402\n", "import va_an_toan  # noqa: E402\nimport paper_trading  # noqa\n"),
    ("I1c. import statistics (phep thong ke)", "import va_an_toan  # noqa: E402\n", "import va_an_toan  # noqa: E402\nimport statistics  # noqa\n"),
    ("I1d. import numpy (ngoai danh sach trang)", "import va_an_toan  # noqa: E402\n", "import va_an_toan  # noqa: E402\nimport numpy  # noqa\n"),
    ("I2. dung cu goi dong ho trong loi do", "    kiem_ky(ky)\n    bam_truoc = _bam_dau_vao_truoc =", "    kiem_ky(ky)\n    data_quality.now_vn()\n    bam_truoc = _bam_dau_vao_truoc ="),
]

NHAP_BT = str(WT / "tests" / "test_dow_hai_chi_so_buc_tuong.py")
NHAP_CG = str(WT / "tests" / "test_cau_truc_gia.py")
LENH_BT = ["-m", "pytest", "tests/test_dow_hai_chi_so_buc_tuong.py", "tests/test_mo_ta_dow_hai_chi_so.py", "-q", "-x", "-k", "nhap or NHAP or buc_tuong", "-p", "no:cacheprovider"]
LENH_CG = ["-m", "pytest", "tests/test_cau_truc_gia.py", "tests/test_dow_hai_chi_so_buc_tuong.py", "-q", "-x", "-k", "nhap or NHAP", "-p", "no:cacheprovider"]
GAC_NHAP = [
    ("N-A. bo phep dung cu o danh sach nhap cua dow_hai_chi_so (BUOC 308)", 'CHO_PHEP_NHAP = {"app.py", "tools/mo_ta_dow_hai_chi_so.py"}', 'CHO_PHEP_NHAP = {"app.py"}'),
]
GAC_NHAP_CG = [
    ("N-B. bo phep dung cu o CHO_PHEP_NHAP cua cau_truc_gia", '"dow_hai_chi_so.py",\n                 "tools/mo_ta_dow_hai_chi_so.py"}', '"dow_hai_chi_so.py"}'),
]

if __name__ == "__main__":
    che_do = sys.argv[1] if len(sys.argv) > 1 else "tat_ca"
    # Mảnh `i/n` (tuỳ chọn, đối số 2): chỉ chạy phát có chỉ số ≡ i (mod n); chạy n bản sao song song cho nhanh.
    manh = sys.argv[2] if len(sys.argv) > 2 else "0/1"
    i_manh, n_manh = (int(x) for x in manh.split("/"))
    song: list[str] = []
    tong = 0
    if che_do in ("dung_cu", "tat_ca"):
        phat = [p for k, p in enumerate(DUNG_CU) if k % n_manh == i_manh]
        tong += len(phat)
        song += dot_bien_bo(DC, phat, LENH)
    if che_do in ("gac_nhap", "tat_ca") and i_manh == 0:
        tong += len(GAC_NHAP) + len(GAC_NHAP_CG)
        song += dot_bien_bo(NHAP_BT, GAC_NHAP, LENH_BT)
        song += dot_bien_bo(NHAP_CG, GAC_NHAP_CG, LENH_CG)
    print(f"\nTONG: {tong - len(song)}/{tong} do")
    if song:
        print("SONG SOT: " + ", ".join(song))
        sys.exit(1)
