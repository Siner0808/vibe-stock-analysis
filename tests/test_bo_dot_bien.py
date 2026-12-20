"""`va_an_toan.dot_bien_bo` phải trả PHÁT SỐNG SÓT, không trả phát bị giết.

VÌ SAO CÓ FILE NÀY
──────────────────
Lỗi 37 (12/09/2026): `dot_bien` trả `True` khi đột biến **bị giết**. Một
script gọi nó đọc ngược đúng quy ước ấy và in ra **"0/10 đỏ"** cho một bộ
thật ra **10/10 đỏ**. Không ngoại lệ, không cảnh báo.

`dot_bien_bo` gom quy ước ấy về một chỗ. Nhưng gom về một chỗ chỉ có giá trị
nếu **chính chỗ ấy được kiểm theo CẢ HAI chiều** — một hàm trả danh sách rỗng
cho mọi đầu vào sẽ báo "đủ đỏ" mãi mãi, tức đúng lỗi 31 dịch sang chỗ khác.

Nên hai phép kiểm dưới đây phải đi thành cặp: một đột biến PHẢI chết, một đột
biến PHẢI sống, và hàm phải phân biệt được hai cái.
"""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))

import va_an_toan as vat  # noqa: E402


def _bai_thu(tmp_path: Path) -> tuple[Path, list[str]]:
    """Một file bé và một lệnh phán về nó. Không đụng gì trong repo."""
    muc_tieu = tmp_path / "muc_tieu.py"
    muc_tieu.write_text("GIA_TRI = 1\n", encoding="utf-8")
    lenh = ["-c", f"import sys; sys.path.insert(0, {str(tmp_path)!r}); "
                  "import muc_tieu; "
                  "sys.exit(0 if muc_tieu.GIA_TRI == 1 else 1)"]
    return muc_tieu, lenh


def test_DOT_BIEN_BI_GIET_khong_nam_trong_danh_sach_tra_ve(tmp_path):
    muc_tieu, lenh = _bai_thu(tmp_path)
    song = vat.dot_bien_bo(muc_tieu,
                           [("doi gia tri", "GIA_TRI = 1", "GIA_TRI = 2")],
                           lenh, in_ra=False)
    assert song == [], f"dot bien BI GIET ma van bao song: {song}"
    print("PASS  dot bien bi giet -> danh sach rong")


def test_DOT_BIEN_SONG_SOT_PHAI_co_ten_trong_danh_sach(tmp_path):
    """Chiều thứ hai. Thiếu nó thì `return []` qua được phép kiểm trên."""
    muc_tieu, lenh = _bai_thu(tmp_path)
    song = vat.dot_bien_bo(muc_tieu,
                           [("chi them chu thich",
                             "GIA_TRI = 1", "GIA_TRI = 1  # khong doi gi")],
                           lenh, in_ra=False)
    assert song == ["chi them chu thich"], (
        f"dot bien SONG SOT ma khong duoc goi ten: {song}")
    print("PASS  dot bien song sot -> co ten trong danh sach")


def test_MOT_BO_TRON_hai_kieu_thi_CHI_ke_ten_phat_song(tmp_path):
    """Phép kiểm thật sự: hàm phải PHÂN BIỆT, không phải luôn rỗng hay luôn đủ."""
    muc_tieu, lenh = _bai_thu(tmp_path)
    song = vat.dot_bien_bo(
        muc_tieu,
        [("chet", "GIA_TRI = 1", "GIA_TRI = 99"),
         ("song", "GIA_TRI = 1", "GIA_TRI = 1  # vo hai")],
        lenh, in_ra=False)
    assert song == ["song"], f"phan biet sai: {song}"
    print(f"PASS  bo tron hai kieu -> chi ke ten phat song: {song}")


def test_HOAN_TRA_nguyen_trang_sau_ca_bo(tmp_path):
    """Mỗi phát phải trả file về đúng từng byte — kể cả phát sống sót."""
    muc_tieu, lenh = _bai_thu(tmp_path)
    goc = muc_tieu.read_bytes()
    vat.dot_bien_bo(
        muc_tieu,
        [("chet", "GIA_TRI = 1", "GIA_TRI = 5"),
         ("song", "GIA_TRI = 1", "GIA_TRI = 1  # vo hai")],
        lenh, in_ra=False)
    assert muc_tieu.read_bytes() == goc, "file khong tro ve nguyen trang"
    print("PASS  file tro ve dung tung byte sau ca bo")

# ══ Rác sau đột biến — lỗi 76 ══════════════════════════════════════════
# `dot_bien` hoàn trả file nó VÁ, từng byte. Nhưng một đột biến có thể làm
# mã chạy GHI RA CHỖ KHÁC. Ngày 17/09/2026 phát *"đệm nằm trong cây repo"*
# đổi `ho_so.duong_dan_dem()` thành `GOC / TEN_DEM`; lượt pytest dưới đột
# biến ấy ghi một file đệm 32 KB vào gốc repo, và `git add -A` ngay sau đó
# quét nó vào commit. Cái gác của chính phép đệm kiểm ĐƯỜNG DẪN TRONG MÃ
# nên nó xanh — nó không biết gì về một file đã nằm sẵn trên đĩa.

import pytest  # noqa: E402


#: Test DUY NHẤT của file này cần gốc repo THẬT: nó kiểm chính phép đọc gốc thật.
_DUNG_GOC_THAT = frozenset({"test_MUC_GOC_REPO_doc_duoc_va_KHONG_rong"})


@pytest.fixture(autouse=True)
def _goc_gia_mac_dinh(request, tmp_path, monkeypatch):
    """MỌI test của file này chạy `dot_bien*` trên gốc GIẢ, trừ `_DUNG_GOC_THAT`.

    Lỗi (BƯỚC 330, thấy ở PR #337): `dot_bien` canh `GOC` — gốc repo thật — xem có mục
    MỚI không. Dưới `pytest -n auto` một worker khác tạo `.tam_test/` (nó chỉ mọc ở
    worktree MỚI, mà `test_chan_bia_so_lieu.py::test_quet_repo_bat_duoc_mau_chan` tạo) đúng
    lúc một lượt đục của test này đang chạy, và `RacSauDotBien` nổ oan; chạy lại thì xanh vì
    `.tam_test/` đã có sẵn. Cùng cơ chế BƯỚC 211 đã xử cho hai test rác — nay áp cho cả file."""
    if request.node.name in _DUNG_GOC_THAT:
        return
    _goc_gia(tmp_path, monkeypatch)


def _goc_gia(tmp_path: Path, monkeypatch) -> Path:
    """`vat.GOC` trỏ sang một gốc GIẢ trong `tmp_path` cho riêng test này.

    Tệp rác tên cố định ở gốc repo THẬT là thứ tiến trình KHÁC nhìn thấy: cổng 1 và
    cổng 4 chạy file này cùng lúc, và phép canh rác của mỗi bên thấy rác của bên kia.
    Đo 21/10/2026 (BƯỚC 211): hai lượt chạy lặp file này song song 120 s → 42 dòng
    đỏ / 153 lượt, kể cả các test lượt SẠCH; test chụp cây của `tests/test_suc_khoe.py`
    đỏ 2/72 với `vibe-rac-thu-nghiem-2.tmp`. Cơ chế được thử y nguyên — `dot_bien`
    đọc `GOC` lúc chạy cho cả `cwd` lẫn `_muc_goc_repo()`."""
    goc = tmp_path / "goc_gia"
    goc.mkdir(exist_ok=True)        # fixture mặc định đã tạo; test rác gọi lại cho rõ nghĩa
    monkeypatch.setattr(vat, "GOC", goc)
    return goc


def _bai_de_rac(tmp_path: Path, ten_rac: str) -> tuple[Path, list[str]]:
    """Một bài thử mà lượt chạy GHI một file vào gốc repo (`vat.GOC`)."""
    muc_tieu = tmp_path / "muc_tieu_rac.py"
    muc_tieu.write_text("DE_RAC = 0\n", encoding="utf-8")
    rac = vat.GOC / ten_rac
    lenh = ["-c", f"import pathlib; "
                  f"pathlib.Path({str(rac)!r}).write_text('rac', "
                  f"encoding='utf-8')"]
    return muc_tieu, lenh


def test_DUC_THU_DE_LAI_FILE_o_GOC_REPO_thi_NO(tmp_path, monkeypatch):
    """Ca thật của lỗi 76, dựng lại nguyên văn — trên gốc giả (`_goc_gia`)."""
    ten_rac = "vibe-rac-thu-nghiem.tmp"
    _goc_gia(tmp_path, monkeypatch)
    muc_tieu, lenh = _bai_de_rac(tmp_path, ten_rac)
    rac = vat.GOC / ten_rac
    try:
        with pytest.raises(vat.RacSauDotBien) as e:
            vat.dot_bien(muc_tieu, "DE_RAC = 0", "DE_RAC = 1", lenh)
        assert ten_rac in str(e.value), "loi khong GOI TEN muc moi"
        assert rac.exists(), (
            "gac KHONG duoc tu xoa — CLAUDE.md cam xoa file o goc repo "
            "ma chua hoi, va mot cong cu tu don se don nham")
        assert not (GOC / ten_rac).exists(), "rac roi vao goc repo THAT"
    finally:
        rac.unlink(missing_ok=True)


def test_FILE_BI_VA_VAN_duoc_HOAN_TRA_khi_no_vi_RAC(tmp_path, monkeypatch):
    """Phép canh rác không được NUỐT phép hoàn trả.

    Trong `finally`, `p.write_bytes(goc)` đứng TRƯỚC `kiem_khong_de_rac`.
    Đưa phép canh rác lên trên nó thì một lượt để rác sẽ nổ trước khi kịp
    hoàn trả, và file bị vá **ở lại dạng đột biến** — đúng thứ `dot_bien`
    sinh ra để không bao giờ xảy ra.
    """
    ten_rac = "vibe-rac-thu-nghiem-2.tmp"
    _goc_gia(tmp_path, monkeypatch)
    muc_tieu, lenh = _bai_de_rac(tmp_path, ten_rac)
    goc = muc_tieu.read_bytes()
    rac = vat.GOC / ten_rac
    try:
        with pytest.raises(vat.RacSauDotBien):
            vat.dot_bien(muc_tieu, "DE_RAC = 0", "DE_RAC = 1", lenh)
        assert muc_tieu.read_bytes() == goc, (
            "file bi va KHONG tro ve nguyen trang khi lo rac no")
        assert not (GOC / ten_rac).exists(), "rac roi vao goc repo THAT"
    finally:
        rac.unlink(missing_ok=True)


def test_LUOT_DUC_THU_SACH_thi_KHONG_no(tmp_path):
    """Vế còn lại của cặp: một lượt sạch phải đi qua êm.

    Thiếu vế này thì một `kiem_khong_de_rac` nổ với MỌI đầu vào vẫn xanh
    ở phép kiểm trên — đúng lỗi 31 dịch sang chỗ khác.
    """
    muc_tieu, lenh = _bai_thu(tmp_path)
    da_giet = vat.dot_bien(muc_tieu, "GIA_TRI = 1", "GIA_TRI = 2", lenh)
    assert da_giet is True


def test_MOI_test_dot_bien_chay_tren_GOC_GIA(tmp_path):
    """Ca thật của B: trước khi có fixture mặc định, `vat.GOC` là gốc repo THẬT."""
    assert vat.GOC != GOC, "test dot_bien chay tren goc repo THAT"
    assert tmp_path in vat.GOC.parents, f"goc gia nam ngoai tmp_path: {vat.GOC}"


def test_CHI_test_khong_goi_dot_bien_moi_duoc_dung_goc_THAT():
    """Miễn trừ `_DUNG_GOC_THAT` không được che một test GỌI `dot_bien*` (AST, không `in`)."""
    import ast

    cay = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    goi = set()
    for f in ast.walk(cay):
        if isinstance(f, ast.FunctionDef) and f.name.startswith("test_"):
            for n in ast.walk(f):
                if (isinstance(n, ast.Attribute) and n.attr in ("dot_bien", "dot_bien_bo")
                        and isinstance(n.value, ast.Name) and n.value.id == "vat"):
                    goi.add(f.name)
    assert goi, "AST khong thay test nao goi dot_bien — may do cam"
    # Hai vế: miễn trừ không giao với test gọi; và test được miễn trừ có thật trong file.
    assert not (goi & _DUNG_GOC_THAT), sorted(goi & _DUNG_GOC_THAT)
    ten_test = {f.name for f in ast.walk(cay) if isinstance(f, ast.FunctionDef)}
    assert _DUNG_GOC_THAT <= ten_test, sorted(_DUNG_GOC_THAT - ten_test)


def test_MUC_GOC_REPO_doc_duoc_va_KHONG_rong():
    """Một `_muc_goc_repo()` trả rỗng làm phép trừ luôn rỗng — gác câm."""
    muc = vat._muc_goc_repo()
    assert len(muc) > 20, f"goc repo chi thay {len(muc)} muc — doc hong?"
    assert "tools" in muc and "tests" in muc


# ══ Nền đo phải XANH — lỗi 205 ═════════════════════════════════════════
# BƯỚC 289 (20/11/2026): một bộ đột biến chạy trên baseline ĐỎ in "37/37 do"
# và `SONG: []` — vì `dot_bien` chỉ hỏi "lệnh có thất bại không". BƯỚC 330 cho
# `dot_bien_bo` chạy lệnh MỘT lần trên file chưa đục; đỏ thì nổ, không đục gì.


def _bai_dem_lan_chay(tmp_path: Path, *, xanh: bool, so_dong_in: int = 0):
    """File đích + lệnh GHI THÊM một dòng vào `dem.txt` mỗi lần chạy.

    Số dòng của `dem.txt` là số lần lệnh đã chạy — thứ duy nhất phân biệt
    được "không đục gì" với "đục rồi mới thấy". `xanh=False` làm baseline đỏ
    (GIA_TRI = 2, lệnh đòi 1)."""
    muc_tieu = tmp_path / "muc_tieu.py"
    muc_tieu.write_text(f"GIA_TRI = {1 if xanh else 2}\n", encoding="utf-8")
    dem = tmp_path / "dem.txt"
    lenh = ["-c",
            f"import sys; sys.path.insert(0, {str(tmp_path)!r}); "
            f"open({str(dem)!r}, 'a').write('x\\n'); "
            f"[print('dong', i) for i in range({so_dong_in})]; "
            "import muc_tieu; "
            "sys.exit(0 if muc_tieu.GIA_TRI == 1 else 1)"]
    return muc_tieu, lenh, dem


def _so_lan_chay(dem: Path) -> int:
    return len(dem.read_text().splitlines()) if dem.exists() else 0


def test_NEN_DO_thi_NO_va_KHONG_duc_phat_nao(tmp_path):
    """Ca thật của lỗi 205: nền đỏ + bộ đột biến -> nổ, và lệnh chạy ĐÚNG 1 lần."""
    muc_tieu, lenh, dem = _bai_dem_lan_chay(tmp_path, xanh=False)
    goc = muc_tieu.read_bytes()
    with pytest.raises(vat.NenDoKhongXanh) as e:
        vat.dot_bien_bo(
            muc_tieu,
            [("chet", "GIA_TRI = 2", "GIA_TRI = 99"),
             ("vo hai", "GIA_TRI = 2", "GIA_TRI = 2  # vo hai")],
            lenh, in_ra=False)
    assert _so_lan_chay(dem) == 1, (
        f"lenh chay {_so_lan_chay(dem)} lan: nen do ma van duc phat")
    assert muc_tieu.read_bytes() == goc, "nen do ma file bi dong vao"
    assert "exit 1" in str(e.value), "loi khong neu ma thoat"
    # `duong` cũng chứa "muc_tieu" nên phải tìm phần CHỈ lệnh mới có.
    assert "python -c import sys" in str(e.value), "loi khong neu LENH da chay"


def test_LOI_co_ca_STDERR_vi_mot_traceback_nam_o_do(tmp_path):
    """Nền đỏ vì mã nổ (ImportError…) in ra stderr — đó là thứ người đọc cần nhất."""
    muc_tieu = tmp_path / "muc_tieu.py"
    muc_tieu.write_text("GIA_TRI = 1\n", encoding="utf-8")
    # Chuỗi ghép lúc chạy: nếu viết liền thì chính LỆNH (có trong thông báo) đã chứa nó.
    lenh = ["-c", "import sys; print('NOI_DUNG_' + 'STDERR', file=sys.stderr); "
                  "sys.exit(3)"]
    with pytest.raises(vat.NenDoKhongXanh) as e:
        vat.dot_bien_bo(muc_tieu, [("a", "GIA_TRI = 1", "GIA_TRI = 2")],
                        lenh, in_ra=False)
    assert "NOI_DUNG_STDERR" in str(e.value) and "exit 3" in str(e.value)


def test_NEN_DO_khong_IN_gi_ra_tay(tmp_path, capsys):
    """Nổ thì không được in dòng "0/n do" hay "n/n do" nào — chính thứ gây lỗi."""
    muc_tieu, lenh, _ = _bai_dem_lan_chay(tmp_path, xanh=False)
    with pytest.raises(vat.NenDoKhongXanh):
        vat.dot_bien_bo(muc_tieu, [("a", "GIA_TRI = 2", "GIA_TRI = 3")], lenh)
    assert capsys.readouterr().out == ""


def test_LOI_chi_giu_20_dong_CUOI_cua_dau_ra(tmp_path):
    muc_tieu, lenh, _ = _bai_dem_lan_chay(tmp_path, xanh=False, so_dong_in=50)
    with pytest.raises(vat.NenDoKhongXanh) as e:
        vat.dot_bien_bo(muc_tieu, [("a", "GIA_TRI = 2", "GIA_TRI = 3")],
                        lenh, in_ra=False)
    thong_bao = str(e.value)
    assert "dong 49" in thong_bao and "dong 30" in thong_bao
    assert "dong 29" not in thong_bao, "giu nhieu hon 20 dong cuoi"


def test_NEN_XANH_chay_them_DUNG_mot_lan_va_ket_qua_nhu_cu(tmp_path, capsys):
    """Vế còn lại của cặp: nền xanh đi qua êm; giá phải trả là ĐÚNG 1 lần chạy."""
    muc_tieu, lenh, dem = _bai_dem_lan_chay(tmp_path, xanh=True)
    song = vat.dot_bien_bo(
        muc_tieu,
        [("chet", "GIA_TRI = 1", "GIA_TRI = 99"),
         ("song", "GIA_TRI = 1", "GIA_TRI = 1  # vo hai")],
        lenh)
    assert song == ["song"]
    assert _so_lan_chay(dem) == 3, "nen xanh: 1 (nen) + 2 (phat)"
    assert capsys.readouterr().out == (
        "  DO    chet\n  SONG  song\n\n1/2 do\nSONG SOT: song\n")


def test_BO_RONG_khong_chay_nen(tmp_path):
    """Không có phát nào thì không có gì để canh — khỏi trả một lượt chạy."""
    muc_tieu, lenh, dem = _bai_dem_lan_chay(tmp_path, xanh=False)
    assert vat.dot_bien_bo(muc_tieu, [], lenh, in_ra=False) == []
    assert _so_lan_chay(dem) == 0


# ── LỖI 214 (CI 20/12/2026): `.pyc` cũ khớp theo (mtime nguồn tính bằng GIÂY NGUYÊN, kích thước) ──────────────
# Hai lượt chạy liền nhau trong cùng một giây trên cùng một file cùng kích thước (`GIA_TRI = 1` -> `= 2`) thì lượt
# sau chạy `.pyc` của lượt trước: đột biến BỊ GIẾT báo SỐNG (nền của BƯỚC 330 thêm đúng một lượt chạy liền trước phát
# đầu, trên runner nhanh nó rơi vào cùng giây). Gác ở đây KHÔNG dùng đồng hồ: nó đọc `sys.dont_write_bytecode` BÊN TRONG
# tiến trình con, nên xanh hay đỏ không phụ thuộc máy nhanh hay chậm.
LENH_PHAI_KHONG_GHI_BYTECODE = ["-c", "import sys; sys.exit(0 if sys.dont_write_bytecode else 1)"]


def _bai_khong_ghi_bytecode(tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)   # máy phát triển/CI không đặt sẵn biến này
    muc_tieu = tmp_path / "muc_tieu.py"
    muc_tieu.write_text("GIA_TRI = 1\n", encoding="utf-8")
    return muc_tieu


def test_BO_chay_lenh_voi_PYTHONDONTWRITEBYTECODE_nen_va_phat_deu_xanh(tmp_path, monkeypatch):
    """Lệnh chỉ xanh khi tiến trình con KHÔNG ghi bytecode. Nền đỏ nếu bộ quên đặt biến (NenDoKhongXanh)."""
    muc_tieu = _bai_khong_ghi_bytecode(tmp_path, monkeypatch)
    song = vat.dot_bien_bo(muc_tieu, [("chi them chu thich", "GIA_TRI = 1", "GIA_TRI = 1  # khong doi")],
                           LENH_PHAI_KHONG_GHI_BYTECODE, in_ra=False)
    assert song == ["chi them chu thich"]


def test_DOT_BIEN_don_cung_chay_voi_PYTHONDONTWRITEBYTECODE(tmp_path, monkeypatch):
    """`dot_bien` (đơn) đi qua cùng `_chay`: với `mong_doi` khác "DO", True nghĩa là lệnh XANH dưới đột biến."""
    muc_tieu = _bai_khong_ghi_bytecode(tmp_path, monkeypatch)
    assert vat.dot_bien(muc_tieu, "GIA_TRI = 1", "GIA_TRI = 2", LENH_PHAI_KHONG_GHI_BYTECODE, mong_doi="XANH") is True
    assert muc_tieu.read_text(encoding="utf-8") == "GIA_TRI = 1\n"


def test_MOI_TRUONG_cua_tien_trinh_goi_van_den_tay_tien_trinh_con(tmp_path, monkeypatch):
    """`env=` mà quên gộp `os.environ` làm mất PATH, SYSTEMROOT, biến của người dùng: biến khác vẫn phải qua."""
    muc_tieu = _bai_khong_ghi_bytecode(tmp_path, monkeypatch)
    monkeypatch.setenv("VIBE_BIEN_THU_214", "co")
    lenh = ["-c", "import os, sys; sys.exit(0 if os.environ.get('VIBE_BIEN_THU_214') == 'co' else 1)"]
    assert vat.dot_bien(muc_tieu, "GIA_TRI = 1", "GIA_TRI = 2", lenh, mong_doi="XANH") is True
