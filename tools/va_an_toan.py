"""Đường DUY NHẤT để vá một file trong repo, và để chạy một đột biến.

VÌ SAO CÓ FILE NÀY
──────────────────
Ngày 07/09/2026 rà lại một phiên làm việc: 11 lỗi quy trình, và **5 trong
số đó** đến từ đúng một chỗ — tự viết neo vá theo BYTE.

    neo dùng `\\n`   trên file CRLF   -> "neo khop 0 lan"  (3 lần)
    neo dùng `\\r\\n` trên file LF     -> "neo khop 0 lan"  (1 lần)
    tiếng Việt trong `b"..."`         -> SyntaxError       (1 lần)

Và trước đó, 05/09/2026, `Path.write_text(..., newline=<không hợp lệ>)`
làm `do_tre_khop.py` **rỗng 0 byte**: hàm mở file để ghi (cắt cụt) TRƯỚC
khi kiểm đối số.

Gốc chung: mỗi lượt vá lại tự chế một cách xử lý xuống dòng và mã hoá.

ĐO ĐƯỢC, VÀ NÓ BÁC MỘT LUẬT ĐANG CÓ
───────────────────────────────────
`CLAUDE.md` và skill từng ghi *"repo dùng CRLF"*. Đo 07/09/2026:

    trong INDEX (thứ thật sự được commit) : 412/412 file text là LF thuần
    trong working copy                    : 370 CRLF · 41 LF · 1 trộn lẫn
    core.autocrlf = true, không .gitattributes

Git quy đổi cả hai chiều. **Quy ước xuống dòng của bản trên đĩa không ảnh
hưởng tới thứ được commit.** Luật cũ không chỉ thừa — nó là nguyên nhân
của 5 lỗi kể trên, vì nó đẩy người ta sang thao tác byte.

Luật đúng: **đọc/ghi ở chế độ VĂN BẢN, để Python và git lo xuống dòng.**
Module này giữ nguyên quy ước cũ của từng file chỉ để diff khỏi nở ra —
đó là chuyện thẩm mỹ, không phải chuyện đúng sai.

CÁCH DÙNG

    from va_an_toan import thay, dot_bien

    thay("tools/do_token_phien.py", "NGUONG_GHI_LAI = 200_000",
         "NGUONG_GHI_LAI = 250_000")

    dot_bien("paper_metrics.py", "Z_BIEN_HAI = 2.30", "Z_BIEN_HAI = 1.00",
             ["-m", "pytest", "tests/test_dieu_kien_dung_alpha.py", "-q"])
"""
import os
import pathlib
import subprocess
import sys

GOC = pathlib.Path(__file__).resolve().parent.parent
# `sys.executable` chu KHONG phai duong dan .venv ghim cung: cai sau la
# duong Windows, va runner CI la Linux. Dung lop loi ma
# `tests/test_hang_rao_tu_dong.py` da ghi tu 31/08/2026 — xanh tai may,
# do tren CI. Mac lai 07/09/2026.
PY_HIEN_TAI = sys.executable


class NeoMoHo(Exception):
    """Neo khớp 0 lần hoặc nhiều hơn số lần đã khai — DỪNG, không đoán."""


class RacSauDotBien(Exception):
    """Một lượt đục thử để lại file MỚI ở gốc repo.

    VÌ SAO CÓ NGOẠI LỆ NÀY (17/09/2026, lỗi 76). `dot_bien` hoàn trả file
    nó VÁ, từng byte, và có `kiem_hoan_tra()` chứng minh. Nhưng một đột
    biến có thể làm mã chạy GHI RA CHỖ KHÁC — và hôm ấy đúng thế: phát
    *"đệm nằm trong cây repo"* đổi `duong_dan_dem()` thành `GOC / TEN_DEM`,
    lượt pytest chạy dưới đột biến ấy ghi một file đệm 32 KB vào gốc repo,
    và `git add -A` ngay sau đó quét nó vào commit.

    Cái gác của chính phép đệm — *"đệm không được nằm trong cây repo"* —
    kiểm ĐƯỜNG DẪN trong mã, nên nó xanh. Nó không biết gì về một file đã
    nằm sẵn trên đĩa.

    Nên phép hoàn trả nay canh **hai thứ**: file bị vá trở về nguyên byte,
    VÀ gốc repo không mọc thêm mục nào. Đo 17/09/2026: một lượt
    `pytest tests/ -q` đầy đủ không thêm và không mất mục nào ở gốc
    (112 mục trước và sau), nên phép so này không có báo động giả.
    """


class NenDoKhongXanh(Exception):
    """Lệnh đo ĐỎ trên file CHƯA đục — mọi con số "n/n đỏ" sau đó là vô nghĩa.

    VÌ SAO CÓ NGOẠI LỆ NÀY (lỗi 205, BƯỚC 289 20/11/2026 → BƯỚC 330). `dot_bien`
    chỉ hỏi *"lệnh có thất bại không"*, nên trên một nền đỏ MỌI phát đều "chết",
    kể cả phát vô hại: một bộ gác vừa đỏ vừa vô dụng báo cáo thành `37/37 do`.
    `dot_bien_bo` nay chạy lệnh MỘT lần trên file nguyên trạng trước phát đầu
    tiên; đỏ thì nổ ở đây, không đục gì, không in gì.
    """


#: Số dòng CUỐI của đầu ra lệnh nền đỏ đưa vào thông báo lỗi.
SO_DONG_DUOI_NEN_DO = 20


def _chay(lenh: list[str]):
    """Chạy `python <lenh>` ở gốc repo. Một chỗ cho `dot_bien` và nền của bộ.

    `PYTHONDONTWRITEBYTECODE=1` (lỗi 214, 20/12/2026): Python khớp một `.pyc` theo (mtime của nguồn tính
    bằng GIÂY NGUYÊN, kích thước). Hai lượt chạy liền nhau trong cùng một giây, nguồn cùng kích thước
    (`1` -> `2`), thì lượt sau chạy `.pyc` của lượt trước: đột biến bị giết báo SỐNG, và file đã hoàn trả có thể
    chạy bằng `.pyc` của đột biến."""
    return subprocess.run([PY_HIEN_TAI] + lenh, cwd=str(GOC),
                          capture_output=True, text=True,
                          encoding="utf-8", errors="replace",
                          env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})


def _quy_uoc(b: bytes) -> str:
    """Quy ước xuống dòng ĐANG CÓ của file: 'crlf', 'lf' hoặc 'tron'."""
    crlf = b.count(b"\r\n")
    lf = b.count(b"\n") - crlf
    if crlf and lf:
        return "tron"
    return "crlf" if crlf else "lf"


def doc(duong) -> str:
    """Đọc thành văn bản, mọi xuống dòng quy về '\\n'.

    Không bao giờ trả về `bytes`. Mọi phép so khớp phía trên đều làm trên
    văn bản đã chuẩn hoá, nên neo viết thế nào cũng khớp — đó chính là
    thứ 5 lỗi ngày 07/09 thiếu.
    """
    b = pathlib.Path(duong).read_bytes()
    return b.decode("utf-8").replace("\r\n", "\n")


def ghi(duong, noi_dung: str) -> None:
    """Ghi lại, GIỮ NGUYÊN quy ước xuống dòng cũ của file.

    Ghi qua file tạm rồi đổi tên: một lỗi giữa chừng không để lại file
    rỗng. Đó là đúng cách `do_tre_khop.py` mất sạch ngày 05/09/2026.
    """
    p = pathlib.Path(duong)
    cu = p.read_bytes() if p.exists() else b""
    qu = _quy_uoc(cu) if cu else "lf"        # file mới: LF, khớp index

    ra = noi_dung.replace("\r\n", "\n")
    if qu == "crlf":
        ra = ra.replace("\n", "\r\n")

    tam = p.with_suffix(p.suffix + ".dang-ghi")
    tam.write_bytes(ra.encode("utf-8"))
    tam.replace(p)


def thay(duong, cu: str, moi: str, *, so_lan: int = 1) -> None:
    """Thay `cu` bằng `moi`. Neo PHẢI khớp đúng `so_lan` lần, không thì nổ.

    Viết neo bằng '\\n' bình thường; hàm này so trên văn bản đã chuẩn hoá.
    """
    s = doc(duong)
    thay_duoc = s.count(cu)
    if thay_duoc != so_lan:
        raise NeoMoHo(
            f"{duong}: neo khớp {thay_duoc} lần, khai {so_lan}.\n"
            f"  neo: {cu[:120]!r}\n"
            f"Neo mơ hồ thì DỪNG, không đoán — một lượt vá đúng nửa còn "
            f"tệ hơn một lượt vá trượt hẳn, vì nó chạy được.")
    ghi(duong, s.replace(cu, moi, so_lan))


def dot_bien(duong, cu: str, moi: str, lenh: list[str],
             *, mo_ta: str = "", mong_doi: str = "DO") -> bool:
    """Đục thử: làm mã SAI đúng cách gác phải bắt, chạy, rồi HOÀN TRA.

    `lenh` là phần sau `python` (ví dụ `["-m", "pytest", "tests/x.py", "-q"]`).
    Trả True khi kết quả đúng `mong_doi` ("DO" = lệnh phải thất bại).

    Ba điều bắt buộc, cả ba đều từ sự cố thật:
      1. hoàn tra trong `finally` — dù test nổ giữa chừng
      2. so khớp TỪNG BYTE sau khi hoàn tra, không tin là đã trả đúng
      3. neo mơ hồ thì không chạy gì cả
    """
    p = pathlib.Path(duong)
    goc = p.read_bytes()
    ten = mo_ta or f"{p.name}: {cu[:40]}"

    s = doc(duong)
    if s.count(cu) != 1:
        raise NeoMoHo(f"{duong}: neo khớp {s.count(cu)} lần, phải đúng 1 "
                      f"({ten})")

    truoc = _muc_goc_repo()
    try:
        ghi(duong, s.replace(cu, moi, 1))
        that_bai = _chay(lenh).returncode != 0
    finally:
        p.write_bytes(goc)
        kiem_hoan_tra(p, goc)
        kiem_khong_de_rac(truoc, ten)

    return that_bai if mong_doi == "DO" else not that_bai


def dot_bien_bo(duong, phat: list[tuple[str, str, str]],
                lenh: list[str], *, in_ra: bool = True) -> list[str]:
    """Chạy một BỘ đột biến. Trả danh sách phát SỐNG SÓT — rỗng là đủ đỏ.

    Vì sao tồn tại, và vì sao nó trả SỐNG chứ không trả GIẾT:

    `dot_bien` trả `True` khi đột biến **bị giết**. Ngày 12/09/2026 tôi
    đọc ngược đúng quy ước ấy trong một script gọi nó, và nó in ra
    **"0/10 đỏ"** cho một bộ thật ra **10/10 đỏ**. Không ngoại lệ, không
    cảnh báo — một gác tốt báo cáo thành một gác vô dụng.

    Hàm này trả **danh sách phát sống sót** vì giá trị rỗng là giá trị
    LÀNH: `if song:` đọc xuôi, và một kết quả khác rỗng luôn nghĩa là có
    việc phải làm. Đọc ngược một danh sách khó hơn đọc ngược một `bool`.

    `phat` là các bộ ba `(tên, neo_cũ, neo_mới)`.

    Trước phát đầu tiên, `lenh` chạy MỘT lần trên file chưa đục (thêm đúng một
    lượt chạy mỗi lần gọi); đỏ thì nổ `NenDoKhongXanh` (lỗi 205). Bộ rỗng thì
    không có gì để canh nên không chạy nền. Kết quả trả và các dòng in khi nền
    xanh giữ nguyên.
    """
    if phat:
        nen = _chay(lenh)
        if nen.returncode != 0:
            dau_ra = (nen.stdout + nen.stderr).splitlines()
            raise NenDoKhongXanh(
                f"{duong}: lệnh đo ĐỎ trên file chưa đục — không chạy phát nào.\n"
                f"  lệnh: python {' '.join(lenh)}\n"
                f"  exit {nen.returncode}; {SO_DONG_DUOI_NEN_DO} dòng cuối:\n"
                + "\n".join(dau_ra[-SO_DONG_DUOI_NEN_DO:]))
    song: list[str] = []
    for ten, cu, moi in phat:
        da_giet = dot_bien(duong, cu, moi, lenh, mo_ta=ten)
        if not da_giet:
            song.append(ten)
        if in_ra:
            print(f"  {'DO  ' if da_giet else 'SONG'}  {ten}")
    if in_ra:
        print(f"\n{len(phat) - len(song)}/{len(phat)} do")
        if song:
            print("SONG SOT: " + ", ".join(song))
    return song


def _muc_goc_repo() -> set[str]:
    """Tên các mục ở GỐC repo. Rẻ — một lượt `iterdir`, 112 mục (17/09)."""
    try:
        return {q.name for q in GOC.iterdir()}
    except OSError:
        return set()


def kiem_khong_de_rac(truoc: set[str], ten: str) -> None:
    """Nổ nếu lượt đục thử làm gốc repo MỌC THÊM mục nào.

    KHÔNG tự xoá. `CLAUDE.md` cấm xoá file ở gốc repo mà chưa hỏi, và một
    công cụ tự dọn thì lần sau sẽ dọn đúng thứ đáng giữ. Nó chỉ gọi tên.

    Tách thành hàm riêng có chủ đích, cùng lý do với `kiem_hoan_tra`: để
    trong `finally` thì đột biến `if False:` sống sót mà không ai thấy.
    """
    moi = _muc_goc_repo() - truoc
    if moi:
        raise RacSauDotBien(
            f"đột biến `{ten}` để lại {len(moi)} mục MỚI ở gốc repo: "
            f"{sorted(moi)}. Xoá tay rồi chạy lại — `git add -A` sẽ quét "
            f"chúng vào commit (lỗi 76).")


def kiem_hoan_tra(duong, goc: bytes) -> None:
    """Nổ nếu file không trở về ĐÚNG TỪNG BYTE như trước khi đục.

    Tách thành hàm riêng CÓ CHỦ ĐÍCH. Để phép kiểm này nằm thẳng trong
    `finally` thì đột biến `if con_lai != goc:` -> `if False:` **sống
    sót** — đã đục thử 07/09/2026 và nó sống thật. Test bên ngoài chỉ
    khẳng định "file đã trở về", nên nó xanh dù lưới an toàn bị gỡ.

    Có hàm riêng thì `tests/test_cua_quy_trinh.py` gọi thẳng được với một
    nội dung KHÁC và bắt nó phải nổ.
    """
    con_lai = pathlib.Path(duong).read_bytes()
    if con_lai != goc:
        raise RuntimeError(
            f"HOÀN TRA HỎNG: {duong} không trở về nguyên trạng. "
            f"{len(goc)} byte -> {len(con_lai)} byte. Dùng "
            f"`git checkout -- {duong}` NGAY.")


def _tu_kiem() -> None:
    """Chứng minh module tự nó chạy đúng, trước khi ai đó tin nó."""
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        # 1. giữ CRLF
        f = pathlib.Path(d) / "crlf.txt"
        f.write_bytes(b"mot\r\nhai\r\nba\r\n")
        thay(f, "hai", "HAI")
        assert f.read_bytes() == b"mot\r\nHAI\r\nba\r\n", f.read_bytes()

        # 2. giữ LF
        g = pathlib.Path(d) / "lf.txt"
        g.write_bytes(b"mot\nhai\nba\n")
        thay(g, "hai", "HAI")
        assert g.read_bytes() == b"mot\nHAI\nba\n", g.read_bytes()

        # 3. NEO ĐI QUA ĐƯỢC CẢ HAI QUY ƯỚC — đây là điểm của cả module
        h = pathlib.Path(d) / "hai_dong.txt"
        for goc in (b"mot\r\nhai\r\n", b"mot\nhai\n"):
            h.write_bytes(goc)
            thay(h, "mot\nhai", "MOT\nHAI")     # neo viet bang \n
            assert b"MOT" in h.read_bytes(), (goc, h.read_bytes())

        # 4. neo mơ hồ thì nổ, không sửa gì
        k = pathlib.Path(d) / "mo_ho.txt"
        k.write_bytes(b"x\nx\n")
        try:
            thay(k, "x", "y")
        except NeoMoHo:
            pass
        else:
            raise AssertionError("neo khớp 2 lần mà không nổ")
        assert k.read_bytes() == b"x\nx\n", "nổ rồi mà file vẫn bị sửa"

        # 5. tiếng Việt có dấu đi qua nguyên vẹn
        v = pathlib.Path(d) / "viet.txt"
        v.write_text("cổng đang đóng\n", encoding="utf-8")
        thay(v, "đóng", "MỞ")
        assert v.read_text(encoding="utf-8") == "cổng đang MỞ\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    _tu_kiem()
    print("✅ va_an_toan tự kiểm xong: giữ CRLF · giữ LF · neo đi qua cả "
          "hai · neo mơ hồ thì nổ · tiếng Việt nguyên vẹn")
