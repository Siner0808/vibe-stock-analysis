"""Gác BƯỚC 320 — `hau-kiem-loi.yml` chạy NGAY SAU mỗi lượt "Quét sổ lệnh" thành công.

VÌ SAO CÓ FILE NÀY. Mốc T2 trượt một lệnh (#128 TCB): dòng `DAT` của hậu kiểm viết trễ 28
phút so với hạn vì cron `17 11 * * 1-5` (18:17 ICT) chạy trễ ~6 giờ (GitHub gộp và trễ nhịp;
`docs/STATE.md` BƯỚC 319 mục C). Người dùng chọn 04/12/2026 *"Hậu kiểm chạy ngay sau quét
(Recommended)"*: thêm `workflow_run` (khuôn `gui-ban-tin-telegram.yml`), GIỮ cron làm dự
phòng. Gác này khoá năm thứ mà một lần sửa tay dễ làm mất mà không test nào khác đỏ:

  1. tên workflow trong `workflows: [...]` là ĐÚNG `name:` của `quet-so-lenh.yml` (đọc từ
     file ấy, không gõ lại) — sai một ký tự thì GitHub KHÔNG báo lỗi, chỉ không bao giờ kích;
  2. `types: [completed]` và `branches: [main]`;
  3. job chỉ chạy khi lượt quét THÀNH CÔNG (hoặc bấm tay) — không có điều kiện này thì lượt
     quét đỏ vẫn kích hậu kiểm;
  4. cron dự phòng và `workflow_dispatch` còn nguyên;
  5. `concurrency` riêng, không huỷ lượt đang chạy, không chung nhóm với `quet-so-lenh`.

Đọc VĂN BẢN theo thụt lề (bỏ dòng chú thích), không `import yaml`: PyYAML không nằm trong
`requirements.txt` nên trên CI một `import yaml` là `ModuleNotFoundError`
(`tests/test_cua_so_du_lieu_quet.py`, ghi chú đầu). Cùng cách với `tests/test_ban_tin_telegram.py`
mục 8. Lưu ý: PyYAML đọc khoá `on:` thành `True`; đọc văn bản thì khỏi vướng chuyện đó.

`test_workflow_doc_duoc_cau_truc` là phép thử "máy đo còn đo được": nó xanh dưới MỌI đột
biến của bộ, nên một đột biến làm đỏ gác khác là đỏ vì ĐÚNG khẳng định, không vì file hỏng.
"""
from __future__ import annotations

import re
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
WF = GOC / ".github" / "workflows" / "hau-kiem-loi.yml"
WF_QUET = GOC / ".github" / "workflows" / "quet-so-lenh.yml"

CRON_DU_PHONG = "'17 11 * * 1-5'"
DIEU_KIEN_JOB = ("if: github.event_name != 'workflow_run' || "
                 "github.event.workflow_run.conclusion == 'success'")


def _dong(duong: Path = WF) -> list[str]:
    """Các dòng có nội dung, bỏ dòng chú thích; giữ nguyên thụt lề."""
    return [d for d in duong.read_text(encoding="utf-8").splitlines()
            if d.strip() and not d.lstrip().startswith("#")]


def _thut(d: str) -> int:
    return len(d) - len(d.lstrip(" "))


def _khoi(dong: list[str], khoa: str, thut: int = 0) -> list[str]:
    """Các dòng CON của khoá `khoa:` đứng ở cột `thut` (đúng một khoá, không thì nổ)."""
    dau = [i for i, d in enumerate(dong) if _thut(d) == thut and d.strip() == f"{khoa}:"]
    assert len(dau) == 1, f"khoá {khoa!r} ở cột {thut}: thấy {len(dau)} chỗ"
    con = []
    for d in dong[dau[0] + 1:]:
        if _thut(d) <= thut:
            break
        con.append(d)
    return con


def _ten_workflow_quet() -> str:
    m = re.search(r"^name:\s*(.+)$", WF_QUET.read_text(encoding="utf-8"), re.M)
    assert m, "quet-so-lenh.yml không có dòng name:"
    return m.group(1).strip()


# ─────────────────────────────────────────────────────────────────────
def test_workflow_doc_duoc_cau_truc():
    """Máy đo còn đo được: bốn khoá cấp cao và một job. CỐ Ý không nhắc `workflow_run`,
    `schedule` hay `workflow_dispatch` (xoá một trong chúng phải đỏ ĐÚNG gác của nó, không
    đỏ cái máy đo này), nên chỉ kiểm thứ mà đột biến nào của bộ cũng để nguyên."""
    d = _dong()
    for khoa in ("on", "permissions", "concurrency", "jobs"):
        assert _khoi(d, khoa), khoa
    assert _khoi(_khoi(d, "jobs"), "hau-kiem-loi", 2)


def test_bam_vao_dung_ten_workflow_quet():
    ten = _ten_workflow_quet()
    wr = _khoi(_khoi(_dong(), "on"), "workflow_run", 2)
    assert [x.strip() for x in wr if x.strip().startswith("workflows:")] == \
        [f'workflows: ["{ten}"]'], f"tên workflow quét đang là {ten!r}"


def test_workflow_run_chi_khi_completed():
    wr = _khoi(_khoi(_dong(), "on"), "workflow_run", 2)
    assert [x.strip() for x in wr if x.strip().startswith("types:")] == ["types: [completed]"]


def test_workflow_run_chi_nhanh_main():
    wr = _khoi(_khoi(_dong(), "on"), "workflow_run", 2)
    assert [x.strip() for x in wr if x.strip().startswith("branches:")] == ["branches: [main]"]


def test_job_chi_chay_khi_luot_quet_success_hoac_bam_tay():
    job = _khoi(_khoi(_dong(), "jobs"), "hau-kiem-loi", 2)
    dieu_kien = [x.strip() for x in job if _thut(x) == 4 and x.strip().startswith("if:")]
    assert dieu_kien == [DIEU_KIEN_JOB], dieu_kien


def test_cron_du_phong_va_bam_tay_con_nguyen():
    on = _khoi(_dong(), "on")
    lich = _khoi(on, "schedule", 2)
    assert [x.strip() for x in lich] == [f"- cron: {CRON_DU_PHONG}"], lich
    assert any(_thut(x) == 2 and x.strip() == "workflow_dispatch:" for x in on)


def test_concurrency_rieng_va_khong_huy_luot_dang_chay():
    cc = [x.strip() for x in _khoi(_dong(), "concurrency")]
    assert cc == ["group: hau-kiem-loi", "cancel-in-progress: false"], cc
    nhom_quet = re.search(r"^\s*group:\s*(\S+)", WF_QUET.read_text(encoding="utf-8"), re.M)
    assert nhom_quet is None or nhom_quet.group(1) != "hau-kiem-loi"
