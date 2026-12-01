"""Máy phán "BƯỚC này có đổi LUẬT không" bằng LỊCH SỬ GIT — BƯỚC 164 (giai đoạn A3).

Người dùng "Đồng ý" ngày 08/10/2026 thu hẹp Quy tắc 3: chỉ BƯỚC đổi luật hoặc
kết luận đo phải hỏi sổ tay thật. Nếu vế "có đổi luật không" là lời khai thì nó
thành ô thoát mới (lỗi 86), nên `tools/buoc_cham_luat.py` đọc thứ không nằm trong
tay người khai: danh sách file mà PR đưa BƯỚC vào đã đổi.

Mọi ca dựng trên repo git tạm (`tmp_path`) — gồm đủ ba hình dạng PR (commit
gộp một cục, `--no-ff` nhiều commit, nhánh chưa gộp), vì một máy đo git chỉ thử
trên MỘT hình dạng thì xanh trên bản hỏng ở hai hình dạng kia. Ba ca cuối chạy
trên lịch sử THẬT (ca BƯỚC 162/163 đã nằm trong `main`); chúng đỏ ở repo nông
(CI đặt `fetch-depth: 0`), chủ ý.
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "tools"))

import buoc_cham_luat as b  # noqa: E402

STATE = "docs/STATE.md"


# ── repo tạm ─────────────────────────────────────────────────────────────

def _git(repo, *args) -> str:
    env = dict(os.environ)
    env.pop("GIT_DIR", None)
    r = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false",
                        *args], cwd=str(repo), env=env, capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, f"git {' '.join(args)} loi: {r.stderr}"
    return r.stdout


def _ghi(repo, ten: str, noi_dung: str, them: bool = False) -> None:
    p = repo / ten
    p.parent.mkdir(parents=True, exist_ok=True)
    if them and p.exists():
        noi_dung = p.read_text(encoding="utf-8") + noi_dung
    p.write_text(noi_dung, encoding="utf-8", newline="\n")


def _cam(repo, thong_diep="x") -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", thong_diep)
    return _git(repo, "rev-parse", "HEAD").strip()


def _tieu_de(n: int, rest: str = "mot buoc") -> str:
    return f"## BƯỚC {n} — {rest}\nnoi dung\n"


@pytest.fixture
def kho(tmp_path):
    repo = tmp_path / "kho"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _ghi(repo, STATE, "# So\n" + _tieu_de(163, "truoc moc"))
    _ghi(repo, "CLAUDE.md", "luat 1\n")
    _ghi(repo, "docs/x.md", "x\n")
    _cam(repo, "goc")                   # commit goc = neo (xem `_neo`)
    return repo


def _neo(repo) -> str:
    """Neo lịch sử của repo tạm: commit gốc duy nhất. Mọi BƯỚC thêm sau nó."""
    return _git(repo, "rev-list", "--max-parents=0", "HEAD").strip()


# ── hình dạng 1: commit gộp một cục (squash) ──────────────────────────────

def test_SQUASH_commit_dua_BUOC_vao_cung_voi_CLAUDE_md_thi_CHAM(kho):
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _ghi(kho, "CLAUDE.md", "luat 1\nluat 2\n")
    _cam(kho)
    cham, files, nguon = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert cham and files == ["CLAUDE.md"], (files, nguon)
    assert "da vao" in nguon


def test_SQUASH_commit_chi_sua_tai_lieu_thuong_thi_KHONG_cham(kho):
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _ghi(kho, "docs/x.md", "x\ny\n")
    _ghi(kho, "tools/moi.py", "pass\n")
    _cam(kho)
    cham, files, _ = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert not cham and files == [], files
    assert set(b.file_cua_buoc(kho, 164, neo=_neo(kho))[0]) == {
        STATE, "docs/x.md", "tools/moi.py"}


# ── hình dạng 2: `--no-ff` nhiều commit (PR gộp kiểu merge) ───────────────

def test_NO_FF_luat_sua_o_commit_TRUOC_tieu_de_o_commit_SAU_van_CHAM(kho):
    """Ca khiến một máy chỉ nhìn commit chứa tiêu đề mù: CLAUDE.md đổi ở commit
    đầu của nhánh, tiêu đề BƯỚC vào ở commit cuối, hai commit khác nhau."""
    _git(kho, "checkout", "-q", "-b", "pr")
    _ghi(kho, "CLAUDE.md", "luat 1\nluat doi\n")
    _cam(kho, "sua luat")
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _cam(kho, "ghi BUOC")
    _git(kho, "checkout", "-q", "main")
    _git(kho, "merge", "-q", "--no-ff", "-m", "gop pr", "pr")
    cham, files, nguon = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert cham and "CLAUDE.md" in files, (files, nguon)
    # va commit ma may chon la commit GOP, khong phai commit chua tieu de
    assert b.commit_dua_buoc_vao(kho, 164, neo=_neo(kho)) == \
        _git(kho, "rev-parse", "HEAD").strip()


# ── hình dạng 3: nhánh chưa gộp, và cây làm việc ──────────────────────────

def test_NHANH_CHUA_GOP_tinh_ca_commit_nhanh_va_sua_chua_commit(kho):
    _git(kho, "checkout", "-q", "-b", "pr")
    _ghi(kho, "docs/TIEU-CHI-DOC-TRUOC.md", "## ĐO 1 — x\n")
    _cam(kho, "them DO")
    _ghi(kho, STATE, _tieu_de(164), them=True)          # CHUA commit
    cham, files, nguon = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert cham and files == ["docs/TIEU-CHI-DOC-TRUOC.md"], (files, nguon)
    assert "CHUA vao" in nguon


def test_FILE_CHUA_THEO_DOI_cung_tinh(kho):
    _git(kho, "checkout", "-q", "-b", "pr")
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _cam(kho)
    _ghi(kho, "docs/LO-TRINH.md", "moi tinh\n")          # untracked
    cham, files, _ = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert cham and files == ["docs/LO-TRINH.md"], files


def test_DIEM_TACH_khong_phai_dau_nhanh_goc__sua_luat_cua_main_khong_tinh_cho_PR(kho):
    """`main` tiến lên và đổi CLAUDE.md SAU khi PR tách ra. Cây PR vì thế lệch
    CLAUDE.md so với đầu `main`, nhưng đó không phải việc của PR."""
    _git(kho, "checkout", "-q", "-b", "pr")
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _ghi(kho, "docs/x.md", "x\npr\n")
    _cam(kho, "pr")
    _git(kho, "checkout", "-q", "main")
    _ghi(kho, "CLAUDE.md", "luat 1\nluat cua main\n")
    _cam(kho, "main doi luat")
    _git(kho, "checkout", "-q", "pr")
    cham, files, _ = b.buoc_cham_luat(kho, 164, neo=_neo(kho))
    assert not cham and "CLAUDE.md" not in files, files


# ── hình dạng 4: nhánh PR đã GỘP `main` vào (BƯỚC 181) ────────────────────

STATE_NEN = "# So\n" + "\n".join(f"dong dem {i}" for i in range(6)) + "\n" \
    + _tieu_de(163, "truoc moc")


@pytest.fixture
def su_co(tmp_path):
    """Dựng đúng hình dạng sự cố 12/10/2026 (PR #224) trên repo tạm.

    `main`: gốc R, rồi A đưa `## BƯỚC 1 ` vào cuối STATE và đổi `docs/x.md`.
    `pr`: tách TRƯỚC A; commit B đưa `## BƯỚC 2 ` vào ĐẦU STATE (cách xa chỗ A
    thêm nên gộp không xung đột) và đổi `CLAUDE.md` — một file LUẬT.
    HEAD đứng ở `pr`, chưa gộp gì. Trả (repo, neo, hash_A, hash_B)."""
    repo = tmp_path / "su-co"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _ghi(repo, STATE, STATE_NEN)
    _ghi(repo, "CLAUDE.md", "luat 1\n")
    _ghi(repo, "docs/x.md", "x\n")
    neo = _cam(repo, "goc")
    _git(repo, "checkout", "-q", "-b", "pr")
    p = repo / STATE
    p.write_text(p.read_text(encoding="utf-8").replace(
        "# So\n", "# So\n" + _tieu_de(2, "buoc cua PR"), 1), encoding="utf-8", newline="\n")
    _ghi(repo, "CLAUDE.md", "luat 1\nluat doi boi PR\n")
    hash_b = _cam(repo, "B: BUOC 2 + doi file luat")
    _git(repo, "checkout", "-q", "main")
    _ghi(repo, STATE, _tieu_de(1, "buoc cua main"), them=True)
    _ghi(repo, "docs/x.md", "x\nmain doi\n")
    hash_a = _cam(repo, "A: BUOC 1, chi dong file thuong")
    _git(repo, "checkout", "-q", "pr")
    return repo, neo, hash_a, hash_b


FILE_CUA_A = [STATE, "docs/x.md"]


def test_GOP_MAIN_vao_PR__BUOC_cua_main_khong_bi_quy_cho_file_luat_cua_PR(su_co):
    """CA GỐC của BƯỚC 181. Sau `git merge main` vào nhánh PR, commit gộp (cha đầu =
    nhánh PR) là commit CŨ NHẤT trên đường cha-đầu của HEAD mà diff có `## BƯỚC 1 `
    — nó không phải tổ tiên của `main`, nên mã cũ rơi xuống nhánh "CHƯA vào gốc" và
    quy cho BƯỚC 1 mọi file của PR, gồm CLAUDE.md (đỏ GIẢ). BƯỚC 1 đã vào `main` ở
    commit A: phải phán bằng A."""
    repo, neo, hash_a, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    cha = _git(repo, "rev-list", "--parents", "-n", "1", "HEAD").split()
    assert len(cha) == 3, "gia dinh cua test: HEAD phai la commit GOP"
    cham, files, nguon = b.buoc_cham_luat(repo, 1, neo=neo)
    assert not cham and files == [], (files, nguon)
    assert sorted(b.file_cua_buoc(repo, 1, neo=neo)[0]) == FILE_CUA_A
    assert "da vao" in nguon and hash_a[:7] in nguon, nguon


def test_GOP_MAIN_vao_PR__khong_neo_van_tim_tren_NHANH_GOC_khong_tren_HEAD(su_co):
    """Không `neo` (BƯỚC trước `TU_BUOC`) thì khoảng tìm chỉ còn là ref: ref phải là
    nhánh gốc, không rơi về HEAD ngầm định của `git log`."""
    repo, _, hash_a, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    assert b.commit_dua_buoc_vao(repo, 1, tren="main") == hash_a
    cham, files, nguon = b.buoc_cham_luat(repo, 1)
    assert not cham and files == [], (files, nguon)
    assert sorted(b.file_cua_buoc(repo, 1)[0]) == FILE_CUA_A


def test_DONG_LENH_tren_nhanh_PR_da_gop_main__BUOC_cua_main_ra_KHONG_cham(su_co, monkeypatch,
                                                                       capsys):
    """Đi qua `main()` (đường người dùng gọi) chứ không chỉ hàm thư viện."""
    repo, _, _, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    monkeypatch.setattr(b, "GOC", repo)
    assert b.main(["1", "2"]) == 0
    ra = capsys.readouterr().out
    assert "BƯỚC 1: khong cham luat" in ra and "BƯỚC 2: CHAM LUAT ['CLAUDE.md']" in ra, ra


def test_GOP_MAIN_vao_PR__BUOC_cua_PR_van_thay_file_luat(su_co):
    """Không được "chữa" bằng cách làm mù BƯỚC chưa vào gốc: BƯỚC 2 chỉ có trên PR,
    và PR sửa CLAUDE.md — phải CHẠM, nguồn là nhánh "CHƯA vào"."""
    repo, neo, _, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    cham, files, nguon = b.buoc_cham_luat(repo, 2, neo=neo)
    assert cham and files == ["CLAUDE.md"], (files, nguon)
    assert "CHUA vao" in nguon
    assert sorted(b.file_cua_buoc(repo, 2, neo=neo)[0]) == ["CLAUDE.md", STATE]


def test_REBASE_thay_vi_gop__ket_qua_nhu_gop(su_co):
    repo, neo, hash_a, _ = su_co
    _git(repo, "rebase", "-q", "main")
    cha = _git(repo, "rev-list", "--parents", "-n", "1", "HEAD").split()
    assert len(cha) == 2, "gia dinh cua test: rebase khong de commit gop"
    cham, files, nguon = b.buoc_cham_luat(repo, 1, neo=neo)
    assert not cham and files == [], (files, nguon)
    assert sorted(b.file_cua_buoc(repo, 1, neo=neo)[0]) == FILE_CUA_A
    assert hash_a[:7] in nguon, nguon
    cham2, files2, nguon2 = b.buoc_cham_luat(repo, 2, neo=neo)
    assert cham2 and files2 == ["CLAUDE.md"] and "CHUA vao" in nguon2, (files2, nguon2)


def test_MERGE_REF_cua_CI__cha_dau_la_main_cha_hai_la_PR(su_co):
    """CI checkout merge-ref của `pull_request`: HEAD tách rời, cha đầu = `main`,
    cha hai = đầu PR. BƯỚC của main phải ra file của A; BƯỚC của PR phải chạm luật."""
    repo, neo, hash_a, _ = su_co
    _git(repo, "checkout", "-q", "--detach", "main")
    _git(repo, "merge", "-q", "--no-ff", "-m", "merge-ref", "pr")
    cha = _git(repo, "rev-list", "--parents", "-n", "1", "HEAD").split()
    assert cha[1] == _git(repo, "rev-parse", "main").strip(), "cha dau phai la main"
    cham, files, nguon = b.buoc_cham_luat(repo, 1, neo=neo)
    assert not cham and files == [], (files, nguon)
    assert sorted(b.file_cua_buoc(repo, 1, neo=neo)[0]) == FILE_CUA_A
    cham2, files2, nguon2 = b.buoc_cham_luat(repo, 2, neo=neo)
    assert cham2 and "CLAUDE.md" in files2 and "CHUA vao" in nguon2, (files2, nguon2)


def test_GOP_MAIN_vao_PR__tieu_de_sua_o_commit_sau_tren_main_van_lay_commit_CU_NHAT(su_co):
    """BƯỚC 1 được sửa tiêu đề ở một commit A2 SAU trên `main` (A2 cũng đổi
    `docs/y.md`). Trên nhánh đã gộp, commit gộp, A2 và A đều khớp `-G`; phải lấy A."""
    repo, neo, hash_a, _ = su_co
    _git(repo, "checkout", "-q", "main")
    p = repo / STATE
    p.write_text(p.read_text(encoding="utf-8").replace("buoc cua main", "sua tieu de"),
                 encoding="utf-8", newline="\n")
    _ghi(repo, "docs/y.md", "y\n")
    _cam(repo, "A2: sua tieu de BUOC 1")
    _git(repo, "checkout", "-q", "pr")
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    assert b.commit_dua_buoc_vao(repo, 1, neo=neo, tren="main") == hash_a
    cham, files, nguon = b.buoc_cham_luat(repo, 1, neo=neo)
    assert not cham and files == [], (files, nguon)
    assert sorted(b.file_cua_buoc(repo, 1, neo=neo)[0]) == FILE_CUA_A, nguon


def test_NEO_phai_la_to_tien_cua_NHANH_GOC_dang_tim_khong_chi_cua_HEAD(su_co):
    """Tìm trên `main` mà neo chỉ là tổ tiên của HEAD (một commit riêng của PR) thì
    khoảng `neo..main` rỗng nghĩa — phải NỔ, không im lặng trả None."""
    repo, _, _, _ = su_co
    _ghi(repo, "docs/z.md", "z\n")
    chi_pr = _cam(repo, "commit chi co tren pr")
    with pytest.raises(b.LoiLichSu, match="neo"):
        b.file_cua_buoc(repo, 1, neo=chi_pr)
    with pytest.raises(b.LoiLichSu, match="neo"):
        b.commit_dua_buoc_vao(repo, 1, neo=chi_pr, tren="main")


# ── tìm tiêu đề ───────────────────────────────────────────────────────────

def test_BUOC_16_khong_khop_BUOC_164_va_tieu_de_cap_ba_khong_tinh(kho):
    _ghi(kho, STATE, _tieu_de(16, "ngan"), them=True)
    _ghi(kho, "CLAUDE.md", "luat 1\nluat boi BUOC 16\n")
    c16 = _cam(kho, "BUOC 16")
    _ghi(kho, STATE, "### BƯỚC 164 — cap ba, khong phai muc\n", them=True)
    _cam(kho, "cap ba")
    assert b.commit_dua_buoc_vao(kho, 164, neo=_neo(kho)) is None
    _ghi(kho, STATE, _tieu_de(164, "that"), them=True)
    _ghi(kho, "docs/x.md", "x\n164\n")
    c164 = _cam(kho, "BUOC 164")
    assert b.commit_dua_buoc_vao(kho, 164, neo=_neo(kho)) == c164
    assert b.commit_dua_buoc_vao(kho, 16, neo=_neo(kho)) == c16
    assert not b.buoc_cham_luat(kho, 164, neo=_neo(kho))[0]
    assert b.buoc_cham_luat(kho, 16, neo=_neo(kho))[0]


def test_BUOC_16_khong_khop_BUOC_164_khi_164_vao_TRUOC_va_16_chua_co(kho):
    """Phát đục P3 (BƯỚC 164, lô A): bỏ dấu cách cuối mẫu `-G^## BƯỚC {n} ` sống sót ở
    ca trên vì ở đó BƯỚC 16 vào TRƯỚC 164 — lấy commit CŨ NHẤT thì vô tình ra đúng.
    Hai ca dưới đảo thứ tự: 164 vào trước, hỏi về 16 (chưa có, hoặc vào sau) thì
    mẫu cụt `BƯỚC 16` sẽ trả commit của 164. Với mẫu đúng: None / commit của 16."""
    _ghi(kho, STATE, _tieu_de(164, "vao truoc"), them=True)
    _ghi(kho, "CLAUDE.md", "luat 1\nluat boi BUOC 164\n")
    c164 = _cam(kho, "BUOC 164")
    assert b.commit_dua_buoc_vao(kho, 16, neo=_neo(kho)) is None
    assert b.commit_dua_buoc_vao(kho, 164, neo=_neo(kho)) == c164
    _ghi(kho, STATE, _tieu_de(16, "vao sau"), them=True)
    c16 = _cam(kho, "BUOC 16")
    assert b.commit_dua_buoc_vao(kho, 16, neo=_neo(kho)) == c16
    assert not b.buoc_cham_luat(kho, 16, neo=_neo(kho))[0]
    assert b.buoc_cham_luat(kho, 164, neo=_neo(kho))[0]


def test_COMMIT_CU_NHAT_la_commit_dua_BUOC_vao__sua_tieu_de_ve_sau_khong_dich_no(kho):
    _ghi(kho, STATE, _tieu_de(164, "ban dau"), them=True)
    _ghi(kho, "CLAUDE.md", "luat 1\nluat doi\n")
    c_dau = _cam(kho, "dua vao")
    p = kho / STATE
    p.write_text(p.read_text(encoding="utf-8").replace("ban dau", "sua tieu de"),
                 encoding="utf-8", newline="\n")
    _cam(kho, "sua tieu de")
    assert b.commit_dua_buoc_vao(kho, 164, neo=_neo(kho)) == c_dau
    assert b.buoc_cham_luat(kho, 164, neo=_neo(kho))[0]


def test_LUAT_sua_SAU_khi_BUOC_da_vao_main_khong_tinh_nguoc_cho_BUOC(kho):
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _cam(kho, "BUOC 164")
    _ghi(kho, "CLAUDE.md", "luat 1\nluat doi o BUOC sau\n")
    _cam(kho, "BUOC 165 sua luat")
    assert not b.buoc_cham_luat(kho, 164, neo=_neo(kho))[0]


def test_BUOC_nam_ngay_o_COMMIT_GOC_khong_cha_van_doc_duoc(tmp_path):
    repo = tmp_path / "goc"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _ghi(repo, STATE, "# So\n" + _tieu_de(1))
    _ghi(repo, "CLAUDE.md", "luat\n")
    _cam(repo, "goc")
    cham, files, nguon = b.buoc_cham_luat(repo, 1)
    assert cham and "da vao" in nguon, (files, nguon)
    assert set(b.file_cua_buoc(repo, 1)[0]) == {STATE, "CLAUDE.md"}


# ── chỗ máy phải NỔ, không xanh im ────────────────────────────────────────

def test_REPO_NONG_thi_NO(kho, tmp_path):
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _cam(kho)
    nong = tmp_path / "nong"
    _git(tmp_path, "clone", "-q", "--depth", "1", kho.resolve().as_uri(), str(nong))
    with pytest.raises(b.LoiLichSu, match="NONG"):
        b.file_cua_buoc(nong, 164)


def test_KHONG_co_nhanh_goc_thi_NO(kho):
    _git(kho, "branch", "-q", "-m", "main", "thanh-lam-nhanh-chinh")
    with pytest.raises(b.LoiLichSu, match="nhanh goc"):
        b.file_cua_buoc(kho, 164)


def test_NEO_khong_phai_to_tien_cua_HEAD_thi_NO(kho):
    _git(kho, "checkout", "-q", "-b", "la")
    _ghi(kho, "docs/x.md", "la\n")
    la = _cam(kho)
    _git(kho, "checkout", "-q", "main")
    with pytest.raises(b.LoiLichSu, match="neo"):
        b.commit_dua_buoc_vao(kho, 164, neo=la)


# ── phép phán thuần ───────────────────────────────────────────────────────

@pytest.mark.parametrize("ly_do", ["khong can", "không cần", "khong quan trong",
                                   "n/a", "-", "sau", "Khong Can"])
def test_LY_DO_mo_ho_ngan_deu_bi_chan_boi_DO_DAI_nen_khong_can_danh_sach_rieng(ly_do):
    """Phát đục P14 (BƯỚC 164, lô A): phép kiểm `ly.lower() in LY_DO_MO_HO` sống sót vì
    mọi phần tử của nó đều < `LY_DO_TOI_THIEU` ký tự — phép kiểm độ dài đã bắt hết
    trước khi nó được hỏi. Đó là mã CHẾT, nên đã gỡ cả danh sách chứ không thêm ca
    giả. Ca này khoá lý do gỡ: mọi câu thần chú ngắn vẫn bị chặn, bằng độ dài."""
    loi = b.loi_khong_bat_buoc("BƯỚC 170", {"khong_bat_buoc_vi": ly_do}, [])
    assert loi and "qua ngan" in loi[0], (ly_do, loi)
    assert not hasattr(b, "LY_DO_MO_HO"), "danh sach chet duoc them lai"


def test_LY_DO_dung_NGUONG_25_ky_tu_la_hop_le():
    """Biên của phép kiểm độ dài (`<` chứ không `<=`): 24 ký tự đỏ, 25 ký tự xanh."""
    assert b.loi_khong_bat_buoc("BƯỚC 170", {"khong_bat_buoc_vi": "x" * 24}, [])
    assert b.loi_khong_bat_buoc("BƯỚC 170", {"khong_bat_buoc_vi": "x" * 25}, []) == []
    # khoang trang hai dau khong duoc cong vao do dai
    assert b.loi_khong_bat_buoc("BƯỚC 170",
                                {"khong_bat_buoc_vi": "  " + "x" * 24 + "  "}, [])


def test_FILE_LUAT_la_dung_sau_file_nguoi_dung_duyet_va_deu_ton_tai():
    assert b.FILE_LUAT == (
        "CLAUDE.md", "NGUYEN-TAC-DO-LUONG.md", "MO-XE-KIEN-TRUC.md",
        ".claude/skills/quy-trinh-lam-viec/SKILL.md",
        "docs/TIEU-CHI-DOC-TRUOC.md", "docs/LO-TRINH.md")
    thieu = [f for f in b.FILE_LUAT if not (GOC / f).is_file()]
    assert not thieu, (
        f"file luat khong ton tai: {thieu} — doi ten/xoa mot file luat se lang "
        f"le go no khoi danh sach canh; sua FILE_LUAT CO CHU DICH")


def test_file_luat_bi_cham_khop_DUNG_DUONG_DAN_khong_khop_chuoi_con():
    assert b.file_luat_bi_cham(["CLAUDE.md", "docs/STATE.md"]) == ["CLAUDE.md"]
    assert b.file_luat_bi_cham(["docs/CLAUDE.md", "tests/CLAUDE.md.bak",
                                "CLAUDE.md.old", "tools/LO-TRINH.md"]) == []
    assert b.file_luat_bi_cham([]) == []


def test_so_buoc_doc_dung_ten_muc_so():
    assert b.so_buoc("BƯỚC 164") == 164
    assert b.so_buoc("BƯỚC 70-73") == 70
    assert b.so_buoc("ĐO 5") is None and b.so_buoc("BƯỚC") is None
    assert b.so_buoc("BƯỚC 16x") is None


def test_bang_doi_chieu_xep_dung_bon_o_va_bo_BUOC_chua_hoi():
    so = {"BƯỚC 1": {"cau_hoi": "c", "phat_hien": [{"phan_quyet": "THẬT. ok"}]},
          "BƯỚC 2": {"cau_hoi": "c", "phat_hien": [{"phan_quyet": "SAI. x"}]},
          "BƯỚC 3": {"cau_hoi": "c", "phat_hien": [], "khong_tim_thay_gi": True},
          "BƯỚC 4": {"cau_hoi": "c", "phat_hien": [{"phan_quyet": "thật. thuong"}]},
          "BƯỚC 5": {"khong_bat_buoc_vi": "ly do"}}
    kq = b.bang_doi_chieu({1: True, 2: True, 3: False, 4: False, 5: False, 9: True}, so)
    assert kq == {"cham_that": [1], "cham_khong_that": [2],
                  "khong_cham_that": [4], "khong_cham_khong_that": [3]}, kq


# ── lịch sử THẬT ──────────────────────────────────────────────────────────

def test_LICH_SU_THAT_BUOC_162_chinh_CLAUDE_md_nen_CHAM_luat():
    """PR #208 (hợp nhất bằng `--merge`) sửa MỘT câu luật trong CLAUDE.md — ghi ở
    `docs/STATE.md` BƯỚC 162 (*"`CLAUDE.md` đổi MỘT câu (nó là một LUẬT)"*). Máy
    đọc git phải thấy điều người viết tự khai."""
    cham, files, nguon = b.buoc_cham_luat(GOC, 162, neo="13c32a0")
    assert cham and "CLAUDE.md" in files, (files, nguon)
    assert "da vao" in nguon


def test_LICH_SU_THAT_BUOC_163_chi_soat_tai_lieu_nen_KHONG_cham_luat():
    """PR #209: lượt soát định kỳ 11 — sửa HANDOFF, sổ, tool; không file luật nào."""
    cham, files, nguon = b.buoc_cham_luat(GOC, 163, neo="0334323")
    assert not cham and files == [], (files, nguon)
    assert "docs/STATE.md" in b.file_cua_buoc(GOC, 163, neo="0334323")[0]


def test_BUOC_164_that_cham_file_luat():
    """BƯỚC 164 đổi chính Quy tắc 3 (SKILL.md, CLAUDE.md) và thêm LO-TRINH.md."""
    cham, files, nguon = b.buoc_cham_luat(GOC, 164, neo=b.NEO_LICH_SU)
    assert cham, (files, nguon)
    assert {"docs/LO-TRINH.md", ".claude/skills/quy-trinh-lam-viec/SKILL.md",
            "CLAUDE.md"} <= set(files), files


# ── MỘT lượt git cho nhiều BƯỚC (BƯỚC 312) ────────────────────────────────
#
# `tests/test_soat_notebooklm.py` từng chạy MỘT lượt `-G` cho MỖI mục
# `khong_bat_buoc_vi` (88 mục x ~2,6 giây = 230 giây, và dài thêm mỗi BƯỚC).
# `commit_dua_nhieu_buoc_vao` thay bằng MỘT lượt `git log -p`. Mọi test dưới đây
# so hai đường trên CÙNG repo: đáp án của đường mới phải GIỐNG HỆT đường cũ.
# Đường cũ (`commit_dua_buoc_vao`) không bị sửa — nó là thước đo.

def _gom_le(repo, ns, **kw) -> dict:
    return {n: b.commit_dua_buoc_vao(repo, n, **kw) for n in ns}


def test_MOT_LUOT_16_khong_khop_164_cap_ba_khong_tinh_va_lay_commit_CU_NHAT(kho):
    """Cùng ba bẫy của đường cũ: `16` vs `164` (dấu cách cuối mẫu), tiêu đề cấp ba
    `###`, và sửa tiêu đề về sau không được dịch commit (lấy commit CŨ NHẤT)."""
    _ghi(kho, STATE, _tieu_de(164, "vao truoc"), them=True)
    c164 = _cam(kho, "BUOC 164")
    _ghi(kho, STATE, "### BƯỚC 77 — cap ba, khong phai muc\n", them=True)
    _cam(kho, "cap ba")
    _ghi(kho, STATE, _tieu_de(16, "vao sau"), them=True)
    c16 = _cam(kho, "BUOC 16")
    p = kho / STATE
    p.write_text(p.read_text(encoding="utf-8").replace("vao truoc", "sua tieu de"),
                 encoding="utf-8", newline="\n")
    _cam(kho, "sua tieu de 164 ve sau")
    _ghi(kho, STATE, "## BƯỚC 70-73 — muc gop, khong phai BUOC 70\n", them=True)
    _cam(kho, "muc gop")
    ns = [16, 164, 77, 70, 1, 9999]
    moi = b.commit_dua_nhieu_buoc_vao(kho, ns, neo=_neo(kho))
    assert moi == _gom_le(kho, ns, neo=_neo(kho)), moi
    assert moi == {16: c16, 164: c164, 77: None, 70: None, 1: None, 9999: None}, moi


def test_MOT_LUOT_tieu_de_BI_XOA_cung_la_dong_doi_nhu_G(kho):
    """`-G` khớp cả dòng BỚT. Khoảng tìm bắt đầu SAU commit đưa vào thì commit xoá
    tiêu đề là commit duy nhất khớp — cả hai đường phải cùng trả nó; còn khi khoảng
    gồm cả commit đưa vào thì commit cũ hơn thắng."""
    _ghi(kho, STATE, _tieu_de(164, "se bi xoa"), them=True)
    c_vao = _cam(kho, "BUOC 164")
    p = kho / STATE
    p.write_text(p.read_text(encoding="utf-8").replace(_tieu_de(164, "se bi xoa"), ""),
                 encoding="utf-8", newline="\n")
    c_xoa = _cam(kho, "xoa tieu de")
    assert b.commit_dua_buoc_vao(kho, 164, neo=c_vao) == c_xoa
    assert b.commit_dua_nhieu_buoc_vao(kho, [164], neo=c_vao) == {164: c_xoa}
    assert b.commit_dua_nhieu_buoc_vao(kho, [164], neo=_neo(kho)) == {164: c_vao}


def test_MOT_LUOT_hinh_dang_PR_da_gop_main__BUOC_cua_main_va_cua_PR(su_co):
    repo, neo, hash_a, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    ns = [1, 2, 3]
    for tren in ("main", "HEAD"):
        assert b.commit_dua_nhieu_buoc_vao(repo, ns, neo=neo, tren=tren) == \
            _gom_le(repo, ns, neo=neo, tren=tren), tren
    assert b.commit_dua_nhieu_buoc_vao(repo, ns, neo=neo, tren="main") == \
        {1: hash_a, 2: None, 3: None}
    # không neo (BƯỚC trước TU_BUOC): khoảng tìm chỉ còn là ref
    assert b.commit_dua_nhieu_buoc_vao(repo, ns, tren="main") == \
        _gom_le(repo, ns, tren="main")


def test_MOT_LUOT_file_cua_cac_buoc_bang_file_cua_buoc_tung_BUOC(su_co):
    """Cả đường `file_cua_cac_buoc` (một lượt) lẫn từng cặp (file, nguồn), gồm BƯỚC
    ĐÃ vào gốc (so với cha đầu) và BƯỚC CHƯA vào (cây làm việc so với điểm tách)."""
    repo, neo, hash_a, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    ns = [1, 2, 3]
    moi = b.file_cua_cac_buoc(repo, ns, neo=neo)
    assert set(moi) == set(ns), "mot BUOC bi roi khoi ket qua"
    for n in ns:
        assert moi[n] == b.file_cua_buoc(repo, n, neo=neo), n
    assert sorted(moi[1][0]) == FILE_CUA_A and hash_a[:7] in moi[1][1]
    assert "CLAUDE.md" in moi[2][0] and "CHUA vao" in moi[2][1]


def test_MOT_LUOT_van_NO_o_repo_nong_va_neo_la(kho, tmp_path):
    """Hai chỗ đường cũ phải NỔ (repo nông, neo không phải tổ tiên) thì đường mới
    cũng nổ, không im lặng trả `{n: None}`."""
    _ghi(kho, STATE, _tieu_de(164), them=True)
    _cam(kho)
    nong = tmp_path / "nong"
    _git(tmp_path, "clone", "-q", "--depth", "1", kho.resolve().as_uri(), str(nong))
    with pytest.raises(b.LoiLichSu, match="NONG"):
        b.file_cua_cac_buoc(nong, [164])
    _git(kho, "checkout", "-q", "-b", "la")
    _ghi(kho, "docs/x.md", "la\n")
    la = _cam(kho)
    _git(kho, "checkout", "-q", "main")
    with pytest.raises(b.LoiLichSu, match="neo"):
        b.commit_dua_nhieu_buoc_vao(kho, [164], neo=la)


def test_COMMIT_da_biet_None_nghia_la_CHUA_vao_goc_khong_phai_tu_tim_lai(su_co):
    """`file_cua_buoc(commit=None)` phán bằng cây làm việc dù BƯỚC có trong lịch sử:
    `None` là một đáp án, không phải dấu "chưa tìm"."""
    repo, neo, _, _ = su_co
    _git(repo, "merge", "-q", "--no-ff", "-m", "gop main vao pr", "main")
    _, nguon = b.file_cua_buoc(repo, 1, neo=neo, commit=None)
    assert "CHUA vao" in nguon, nguon
    _, nguon = b.file_cua_buoc(repo, 1, neo=neo)
    assert "da vao" in nguon, nguon


def test_MOT_LUOT_LICH_SU_THAT_cung_dap_an_voi_tung_BUOC():
    """Trên lịch sử THẬT của repo (BƯỚC đã vào `main`, kèm một BƯỚC chưa tồn tại):
    đáp án commit VÀ danh sách file của đường một lượt == đường từng BƯỚC.
    Đường từng BƯỚC tốn ~2,6 giây mỗi BƯỚC nên chỉ lấy năm BƯỚC rải khắp khoảng."""
    ns = [164, 200, 250, 309, 9999]
    neo = b.NEO_LICH_SU
    goc = b.nhanh_goc(GOC)
    assert b.commit_dua_nhieu_buoc_vao(GOC, ns, neo=neo, tren=goc) == \
        _gom_le(GOC, ns, neo=neo, tren=goc)
    moi = b.file_cua_cac_buoc(GOC, ns, neo=neo)
    for n in ns:
        assert moi[n] == b.file_cua_buoc(GOC, n, neo=neo), n
