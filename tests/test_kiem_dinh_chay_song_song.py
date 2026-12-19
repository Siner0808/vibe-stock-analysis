"""Gác của `.github/workflows/kiem-dinh.yml` sau khi tách thành job chạy CÙNG LÚC (BƯỚC 331).

VÌ SAO CÓ FILE NÀY
──────────────────
Đo 19/12/2026: `gh run view 50481289304 --json jobs` cho bước "Bộ test" 1.372 giây, bước "Mỗi file
test phải xanh khi CHẠY MỘT MÌNH" 786 giây, mọi bước khác dưới 50 giây; cả job 36 phút, trần 45, và số
test tăng mỗi BƯỚC. Hàng rào được tách thành `bo-test` + `cong-con-lai` chạy cùng lúc, và một job cuối
tên đúng `kiem-dinh` — check mà ruleset của `main` bắt (app 15368, strict). Ruleset KHÔNG đổi, nên
job cuối giữ nguyên tên.

CÁI BẪY CỦA CHÍNH THIẾT KẾ NÀY
──────────────────────────────
GitHub tính một job BỊ BỎ QUA (skipped) là ĐÃ QUA với check bắt buộc. Job cuối mà thiếu `if: always()`
thì khi một job con đỏ nó bị bỏ qua, và PR merge được với một cổng đỏ. Vì vậy gác này khoá cả hình dạng
(tên job, `needs`, `if: always()`, không `continue-on-error`) LẪN hành vi: chạy THẬT đoạn lệnh của job cuối
bằng `bash -e` (đúng cách Actions chạy một bước `run:`) cho từng giá trị `success` · `failure` ·
`cancelled` · `skipped` · rỗng, và đòi chỉ `success` mới thoát 0.

Đọc YAML bằng tay theo thụt lề, KHÔNG `import yaml`: PyYAML không nằm trong `requirements.txt` và
runner của `kiem-dinh.yml` chỉ cài thứ đó (cùng bài học `tests/test_cua_so_du_lieu_quet.py`). Hàm đọc là
hàm THUẦN, thử bằng mẫu dựng tay ở cuối file.

Bộ test KHÔNG chia mảnh, KHÔNG xdist: MỘT tiến trình, đúng thứ tự thu thập, là thứ làm nó thấy rò rỉ
giữa các file (`tests/test_nam_cong.py::test_CI_cong1_van_MOT_tien_trinh` canh phần ấy).
"""
import itertools
import os
import re
import shutil
import subprocess
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
CI_YML = GOC / ".github" / "workflows" / "kiem-dinh.yml"

JOB_TONG_HOP = "kiem-dinh"
JOB_DAI = ("bo-test", "cong-con-lai")
THUT_JOB = 4      # khoá của job thụt lề đúng 4
THUT_BUOC = 6     # `- name:` của bước thụt lề đúng 6

#: {job: [(lệnh, kèm xử lý mã thoát 2 = "chưa kiểm được" -> ĐỎ)]} — năm cổng, mỗi cổng ĐÚNG MỘT chỗ.
CONG = {
    "bo-test": [("python -m pytest tests/ -q --tb=short > kq.txt 2>&1", False)],
    "cong-con-lai": [
        ("python tools/kiem_cu_phap_311.py", True),
        ("python tools/kiem_test_chay_rieng.py --im", True),
        ("python tools/chan_bia_so_lieu.py --quet-repo", None),
        ("python tools/kiem_so_test_khong_giam.py", True),
    ],
}


# ── bộ đọc YAML theo thụt lề: các hàm THUẦN ─────────────────────────────

def hieu_luc(dong: list[str]) -> list[str]:
    """Bỏ dòng trống và dòng chú thích; giữ thụt lề."""
    return [d for d in dong if d.strip() and not d.strip().startswith("#")]


def tach_job(yml: str) -> dict[str, list[str]]:
    """{id job: các dòng THÔ của job} — job là khoá thụt lề đúng 2 dưới `jobs:`."""
    ra: dict[str, list[str]] = {}
    trong, hien = False, None
    for d in yml.splitlines():
        if re.match(r"^jobs:\s*$", d):
            trong = True
            continue
        if not trong:
            continue
        if d.strip() and not d.strip().startswith("#") and re.match(r"^\S", d):
            break                                   # khoá cấp 0 mới = hết `jobs:`
        m = re.match(r"^  ([\w-]+):\s*$", d)
        if m:
            hien = m.group(1)
            ra[hien] = []
        elif hien is not None:
            ra[hien].append(d)
    return ra


def khoa_cap_job(dong: list[str], khoa: str) -> str | None:
    """Giá trị THÔ của khoá thụt lề đúng 4 của job; None nếu không có."""
    for d in hieu_luc(dong):
        m = re.match(rf"^ {{{THUT_JOB}}}{re.escape(khoa)}:\s*(.*?)\s*$", d)
        if m:
            return m.group(1)
    return None


def needs_cua(dong: list[str]) -> set[str] | None:
    """Tập `needs` — viết nội tuyến `[a, b]`, một tên trần, hoặc danh sách gạch đầu dòng."""
    v = khoa_cap_job(dong, "needs")
    if v is None:
        return None
    if v.startswith("["):
        return {x.strip() for x in v.strip("[]").split(",") if x.strip()}
    if v:
        return {v}
    ra: set[str] = set()
    dang = False
    for d in hieu_luc(dong):
        if re.match(rf"^ {{{THUT_JOB}}}needs:\s*$", d):
            dang = True
            continue
        if dang:
            m = re.match(r"^      -\s*(\S+)\s*$", d)
            if not m:
                break
            ra.add(m.group(1))
    return ra


def tach_buoc(dong: list[str]) -> list[list[str]]:
    """Mỗi bước là danh sách dòng THÔ, bắt đầu ở dòng `      - ...`."""
    ra: list[list[str]] = []
    trong = False                       # chỉ tính sau khoá `steps:` (danh sách `needs` cũng gạch đầu dòng)
    for d in dong:
        if d.strip() and not d.strip().startswith("#") and re.match(rf"^ {{{THUT_JOB}}}\S", d):
            trong = bool(re.match(rf"^ {{{THUT_JOB}}}steps:", d))
            continue
        if not trong:
            continue
        if re.match(rf"^ {{{THUT_BUOC}}}-\s", d):
            ra.append([d])
        elif ra:
            ra[-1].append(d)
    return ra


def env_va_kich_ban(buoc: list[str]) -> tuple[dict[str, str], str]:
    """(`env` cấp bước, nội dung khối `run: |` đã bỏ thụt lề) của MỘT bước."""
    env: dict[str, str] = {}
    kb: list[str] = []
    che = ""
    for d in buoc:
        s = d.strip()
        thut = len(d) - len(d.lstrip())
        if thut < 10 and s.startswith("#"):
            continue
        if re.match(r"^ {8}env:\s*$", d):
            che = "env"
            continue
        if re.match(r"^ {8}run:\s*\|\s*$", d):
            che = "run"
            continue
        if thut <= 8 and s:
            che = ""
            continue
        if che == "env" and s:
            m = re.match(r"^\s+([A-Za-z_]\w*):\s*(.*?)\s*$", d)
            if m:
                env[m.group(1)] = m.group(2)
        elif che == "run":
            kb.append(d[10:] if s else "")
    return env, "\n".join(kb) + "\n"


# ── chạy THẬT đoạn lệnh của job cuối ───────────────────────────────────

def tim_bash() -> str | None:
    """Git Bash trên Windows (tên `bash` trần có thể rơi vào bộ khởi chạy WSL ở System32 — không
    phải thứ Actions chạy); `bash` trên PATH ở nơi khác. None nếu không có."""
    if os.name != "nt":
        return shutil.which("bash")
    ung_vien: list[Path] = []
    git = shutil.which("git")
    if git:
        for cha in list(Path(git).resolve().parents)[:4]:
            ung_vien += [cha / "bin" / "bash.exe", cha / "usr" / "bin" / "bash.exe"]
    for bien in ("ProgramFiles", "ProgramFiles(x86)"):
        goc = os.environ.get(bien)
        if goc:
            ung_vien += [Path(goc) / "Git" / "bin" / "bash.exe", Path(goc) / "Git" / "usr" / "bin" / "bash.exe"]
    for p in ung_vien:
        if p.is_file():
            return str(p)
    return None


def chay_kich_ban(bash: str, kich_ban: str, env_them: dict[str, str]) -> tuple[int, str]:
    """Chạy `bash -e` với kịch bản qua stdin (Actions chạy bước `run:` là `bash -e {0}`)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("KQ_")}
    env.update(env_them)
    ra = subprocess.run([bash, "-e", "-s"], input=kich_ban.encode("utf-8"), env=env,
                        capture_output=True, timeout=60)
    return ra.returncode, (ra.stdout + ra.stderr).decode("utf-8", errors="replace")


def phan_xet_kich_ban(bash: str, kich_ban: str, bien: dict[str, str]) -> list[str]:
    """Chạy kịch bản với từng tổ hợp kết quả; trả danh sách chỗ SAI (rỗng = đúng).
    `bien` = {id job: tên biến môi trường}. Đúng chỉ khi mọi job `success` mới thoát 0, còn lại thoát khác
    0 VÀ gọi đúng tên job lỗi trong dòng `::error::`."""
    gia_tri = ("success", "failure", "cancelled", "skipped", "")
    ids = list(bien)
    ca: list[dict[str, str | None]] = [{j: "success" for j in ids}]
    for j in ids:
        for v in gia_tri[1:]:
            ca.append({**{k: "success" for k in ids}, j: v})
        ca.append({**{k: "success" for k in ids}, j: None})          # biến không tồn tại
    ca.append({j: "failure" for j in ids})
    ca.append(dict(zip(ids, itertools.cycle(("cancelled", "skipped")))))
    sai: list[str] = []
    for tohop in ca:
        env = {bien[j]: v for j, v in tohop.items() if v is not None}
        ma, ra = chay_kich_ban(bash, kich_ban, env)
        dung = all(v == "success" for v in tohop.values())
        if dung and ma != 0:
            sai.append(f"{tohop}: toàn success mà thoát {ma}\n{ra}")
        elif not dung:
            if ma == 0:
                sai.append(f"{tohop}: có job KHÔNG success mà thoát 0 (cổng xanh giả)")
            for j, v in tohop.items():
                if v != "success" and not re.search(rf"::error::.*\b{re.escape(j)}\b", ra):
                    sai.append(f"{tohop}: không có dòng ::error:: gọi tên job {j}")
    return sai


def _yml() -> str:
    return CI_YML.read_text(encoding="utf-8")


def _job_tong_hop_buoc() -> tuple[dict[str, str], str]:
    buoc = [b for b in tach_buoc(tach_job(_yml())[JOB_TONG_HOP]) if env_va_kich_ban(b)[1].strip()]
    assert len(buoc) == 1, f"job {JOB_TONG_HOP} phải có đúng MỘT bước chạy lệnh, thấy {len(buoc)}"
    return env_va_kich_ban(buoc[0])


# ── gác hình dạng ──────────────────────────────────────────────────────

def test_job_cuoi_ten_dung_kiem_dinh_va_khong_job_nao_khac_mang_ten_ay():
    """Ruleset bắt check `kiem-dinh`: đổi tên job cuối là mở cửa (check bắt buộc không bao giờ tới)."""
    jobs = tach_job(_yml())
    assert set(jobs) == {JOB_TONG_HOP, *JOB_DAI}, f"tập job đổi: {sorted(jobs)}"
    assert list(jobs)[-1] == JOB_TONG_HOP, "job tổng hợp phải là job CUỐI trong file"
    for ten, dong in jobs.items():
        ten_hien_thi = khoa_cap_job(dong, "name")
        if ten == JOB_TONG_HOP:
            assert ten_hien_thi in (None, JOB_TONG_HOP), f"job {ten} đặt `name:` khác: {ten_hien_thi!r}"
        else:
            assert ten_hien_thi != JOB_TONG_HOP, f"job {ten} mang check name `{JOB_TONG_HOP}`"


def test_job_cuoi_cho_DUNG_moi_job_con_va_chay_ca_khi_job_con_do():
    jobs = tach_job(_yml())
    can = needs_cua(jobs[JOB_TONG_HOP])
    assert can == set(JOB_DAI), f"`needs` của {JOB_TONG_HOP} phải đúng {sorted(JOB_DAI)}, thấy {can}"
    dieu_kien = khoa_cap_job(jobs[JOB_TONG_HOP], "if")
    assert dieu_kien in ("always()", "${{ always() }}"), (
        f"job {JOB_TONG_HOP} thiếu `if: always()` (thấy {dieu_kien!r}): job con đỏ thì nó bị BỎ QUA, "
        "mà GitHub tính check bị bỏ qua là ĐÃ QUA")
    for ten in JOB_DAI:
        assert needs_cua(jobs[ten]) is None, f"job dài {ten} không được chờ job khác — mất chạy song song"
        assert khoa_cap_job(jobs[ten], "if") is None, (
            f"job dài {ten} có `if:` cấp job: nó có thể bị BỎ QUA mà check vẫn tính là qua")


def test_khong_cho_nao_trong_workflow_co_continue_on_error():
    """`continue-on-error` làm một job/bước đỏ báo thành công: lỗ cùng loại với skipped."""
    cac = [d.strip() for d in hieu_luc(_yml().splitlines()) if re.search(r"continue-on-error", d)]
    assert not cac, f"workflow có continue-on-error: {cac}"


def test_buoc_cua_job_dai_khong_co_if_rieng():
    """Một `if:` ở cấp bước cũng bỏ qua một cổng mà job vẫn xanh."""
    jobs = tach_job(_yml())
    for ten in JOB_DAI:
        cac = [d.strip() for d in hieu_luc(jobs[ten]) if re.match(r"^\s*(-\s+)?if:", d)]
        assert not cac, f"job {ten} có `if:` ở cấp bước: {cac}"


def test_job_dai_giu_fetch_depth_0_va_checkout():
    """Cổng lịch sử git (`tests/test_tien_dang_ky_git.py`) mù ở repo nông; chạy một mình cũng cần."""
    jobs = tach_job(_yml())
    for ten in JOB_DAI:
        dong = [d.strip() for d in hieu_luc(jobs[ten])]
        assert any(d.startswith("- uses: actions/checkout@") for d in dong), f"job {ten} thiếu checkout"
        assert "fetch-depth: 0" in dong, f"job {ten} mất `fetch-depth: 0`"  # van-ban-ok: tuple chuỗi, `dong` là danh sách dòng
        assert any(d.startswith("- uses: actions/setup-python@") for d in dong)
        assert "python-version: '3.11'" in dong, f"job {ten} không chạy Python 3.11"  # van-ban-ok: danh sách dòng YAML


def test_moi_cong_co_mat_DUNG_MOT_lan_o_dung_job_voi_xu_ly_ma_thoat():
    """Cổng biến mất, trùng, hoặc chuyển nhầm sang job tổng hợp đều đỏ; xử lý mã thoát 2 và
    annotation `::error::` còn nguyên (None = cổng không có mã 2 riêng)."""
    jobs = tach_job(_yml())
    tat_ca = {ten: [d.strip() for d in hieu_luc(dong)] for ten, dong in jobs.items()}
    for job, danh_sach in CONG.items():
        for lenh, ma2 in danh_sach:
            cho = [(j, i) for j, ds in tat_ca.items() for i, d in enumerate(ds)
                   if d == lenh or d == "run: " + lenh]
            assert [j for j, _ in cho] == [job], f"cổng `{lenh}` phải có đúng MỘT lần, ở job {job}; thấy {cho}"
            buoc = next(b for b in tach_buoc(jobs[job]) if any(d.strip() in (lenh, "run: " + lenh) for d in b))
            dong_b = [d.strip() for d in hieu_luc(buoc)]
            if lenh.endswith("--quet-repo"):
                assert "run: " + lenh in dong_b
                continue
            assert "set +e" in dong_b and "ma=$?" in dong_b and "exit $ma" in dong_b, (  # van-ban-ok: danh sách dòng YAML
                f"cổng `{lenh}` mất xử lý mã thoát: {dong_b}")
            if ma2:
                assert 'if [ "$ma" -eq 2 ]; then' in dong_b and "exit 1" in dong_b, (  # van-ban-ok: danh sách dòng YAML
                    f"cổng `{lenh}` không coi mã 2 (chưa kiểm được) là ĐỎ: {dong_b}")
                assert any(d.startswith('echo "::error::') for d in dong_b)
            else:
                assert any("::error::" in d and "while read" in d for d in dong_b), (
                    f"cổng `{lenh}` mất annotation ::error:: cho dòng FAILED")
    for ten in (JOB_TONG_HOP,):
        assert not [d for d in tat_ca[ten] if re.search(r"pytest|tools/", d)], (
            "job tổng hợp không được chạy cổng nào — nó chỉ phán kết quả")


def test_job_tong_hop_khong_cai_dat_khong_checkout():
    """Nó phải nhẹ và không có gì để hỏng ngoài chính phép phán."""
    job = tach_job(_yml())[JOB_TONG_HOP]
    dong = [d.strip() for d in hieu_luc(job)]
    assert not [d for d in dong if d.startswith("- uses:") or d.startswith("pip ")], dong
    # `strategy.matrix` đổi tên check thành `kiem-dinh (giá trị)` — ruleset không bao giờ thấy `kiem-dinh`
    assert khoa_cap_job(job, "strategy") is None, "job tổng hợp có `strategy:` — check đổi tên"


def test_moi_job_con_di_vao_job_tong_hop_qua_env_dung_ten():
    """Biến môi trường nào cũng ánh xạ ĐÚNG `needs.<job>.result` của một job con, và kịch bản dùng nó."""
    env, kich_ban = _job_tong_hop_buoc()
    anh_xa = {}
    for ten_bien, gia_tri in env.items():
        m = re.fullmatch(r"\$\{\{\s*needs\.([\w-]+)\.result\s*\}\}", gia_tri)
        assert m, f"biến {ten_bien} = {gia_tri!r} không phải `${{{{ needs.<job>.result }}}}`"
        anh_xa[m.group(1)] = ten_bien
    assert set(anh_xa) == set(JOB_DAI), f"job được ánh xạ {sorted(anh_xa)} != {sorted(JOB_DAI)}"
    for j, ten_bien in anh_xa.items():
        assert re.search(rf"\${{?{ten_bien}\b", kich_ban), f"kịch bản không đọc ${ten_bien} (job {j})"


# ── gác HÀNH VI: chạy thật đoạn lệnh của job cuối ───────────────────────

def _bash_hoac_do() -> str:
    bash = tim_bash()
    assert bash, ("không tìm thấy bash (Git Bash trên Windows, hoặc `bash` trên PATH): gác này CHẠY THẬT "
                  "đoạn lệnh của job cuối nên không có bash thì phải ĐỎ, không bỏ qua")
    return bash


def _bien() -> dict[str, str]:
    env, _ = _job_tong_hop_buoc()
    return {re.fullmatch(r"\$\{\{\s*needs\.([\w-]+)\.result\s*\}\}", v).group(1): k for k, v in env.items()}


def test_kich_ban_job_cuoi_CHI_xanh_khi_moi_job_con_la_success():
    """Chạy thật với success / failure / cancelled / skipped / rỗng / biến vắng, ở từng vị trí."""
    _, kich_ban = _job_tong_hop_buoc()
    sai = phan_xet_kich_ban(_bash_hoac_do(), kich_ban, _bien())
    assert not sai, "kịch bản job cuối phán sai:\n" + "\n".join(sai)


def test_phep_phan_xet_KIEM_LAI_CHINH_NO_bat_duoc_ba_kich_ban_hong():
    """Phát đầu tiên: dựng lại nguyên văn lỗi. Máy phán không bắt được kịch bản hỏng thì mọi
    chữ "xanh" ở trên vô nghĩa."""
    bash = _bash_hoac_do()
    _, tot = _job_tong_hop_buoc()
    bien = _bien()
    assert not phan_xet_kich_ban(bash, tot, bien)
    # 1. chỉ chặn `failure`: cancelled/skipped lọt (đúng hình dạng lỗi `skipped` = đã qua)
    hong1 = tot.replace('!= "success"', '= "failure"')
    assert hong1 != tot and phan_xet_kich_ban(bash, hong1, bien), "kịch bản chỉ chặn failure mà gác vẫn xanh"
    # 2. luôn thoát 0
    hong2 = tot.replace("exit $loi", "exit 0")
    assert hong2 != tot and phan_xet_kich_ban(bash, hong2, bien), "kịch bản luôn thoát 0 mà gác vẫn xanh"
    # 3. không ghi nhận lỗi vào cờ
    hong3 = tot.replace("loi=1", "loi=0")
    assert hong3 != tot and phan_xet_kich_ban(bash, hong3, bien), "kịch bản bỏ cờ lỗi mà gác vẫn xanh"


# ── bộ đọc là hàm THUẦN: thử bằng mẫu dựng tay ───────────────────────────

_MAU = """name: x
on:
  push:
jobs:
  a:
    runs-on: u
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
  # chú thích cấp job
  b:
    needs:
      - a
      # chú thích
      - c
    if: always()
    steps:
      - name: tong
        # chú thích trong bước
        env:
          KQ_A: ${{ needs.a.result }}
        run: |
          echo "$KQ_A"

          exit 0
  d:
    needs: [a, b]
    steps: []
other: 1
"""


def test_bo_doc_yaml_la_ham_THUAN_va_khong_bi_chu_thich_danh_lua():
    jobs = tach_job(_MAU)
    assert list(jobs) == ["a", "b", "d"]
    assert needs_cua(jobs["b"]) == {"a", "c"}, "danh sách gạch đầu dòng, bỏ qua dòng chú thích"
    assert needs_cua(jobs["d"]) == {"a", "b"}, "danh sách nội tuyến"
    assert needs_cua(jobs["a"]) is None
    assert khoa_cap_job(jobs["b"], "if") == "always()"
    assert khoa_cap_job(jobs["a"], "if") is None
    buoc = [b for b in tach_buoc(jobs["b"])]
    assert len(buoc) == 1
    env, kb = env_va_kich_ban(buoc[0])
    assert env == {"KQ_A": "${{ needs.a.result }}"}
    assert kb == 'echo "$KQ_A"\n\nexit 0\n', repr(kb)
    # khoá cấp 0 sau `jobs:` không bị nuốt vào job cuối
    assert all("other" not in " ".join(ds) for ds in jobs.values())


def test_tim_bash_khong_tra_bo_khoi_chay_WSL_cua_system32():
    bash = tim_bash()
    assert bash, "không tìm thấy bash"
    thap = bash.lower().replace("/", "\\")
    assert "\\windows\\system32\\" not in thap and "\\windowsapps\\" not in thap, bash
