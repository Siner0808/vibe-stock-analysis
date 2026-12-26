"""Bước quét phải chạy KHÔNG đệm đầu ra (BƯỚC 348).

Lượt `quet-so-lenh.yml` 51810406453 (25/12/2026) bị huỷ ở trần 40 phút mà log không có MỘT dòng nào của
`run_daily.py`: đầu ra của Python không phải terminal thì được đệm theo khối (lượt tốt 51819964826 cùng ngày
in 149 dòng trong đúng một giây cuối), nên một lượt treo không để lại dấu chỗ nó đứng. `PYTHONUNBUFFERED`
trong `env` của CHÍNH bước ấy sửa đúng chỗ đó. Gác đọc cấu trúc bước, không tìm chữ trong cả file: chú thích
và `env` của bước khác không tính. Đọc tay, không PyYAML (CI chỉ cài `requirements.txt`)."""
from __future__ import annotations

from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
LENH_QUET = "python run_daily.py"


def cac_buoc(yml: str) -> list[list[str]]:
    """Các bước dưới `    steps:`, mỗi bước là danh sách dòng ĐÃ BỎ dòng trống và dòng chú thích."""
    buoc: list[list[str]] = []
    trong = False
    for d in yml.splitlines():
        if not d.strip() or d.lstrip().startswith("#"):
            continue
        if d.rstrip() == "    steps:":
            trong = True
        elif trong and d.startswith("      - "):
            buoc.append([" " * 8 + d[8:]])
        elif trong and d.startswith("        ") and buoc:
            buoc[-1].append(d.rstrip())
        elif trong:
            trong = False
    return buoc


def env_cua_buoc(buoc: list[str]) -> dict[str, str]:
    """`env:` của một bước: khoá thụt đúng 10, giá trị đã bỏ ngoặc kép."""
    env: dict[str, str] = {}
    trong = False
    for d in buoc:
        if d == "        env:":
            trong = True
        elif trong and d.startswith(" " * 10) and ":" in d:
            khoa, _, gia_tri = d.strip().partition(":")
            env[khoa] = gia_tri.strip().strip('"').strip("'")
        else:
            trong = False
    return env


def buoc_chay(yml: str, lenh: str) -> list[list[str]]:
    return [b for b in cac_buoc(yml) if f"        run: {lenh}" in b]


def test_BUOC_QUET_chay_khong_dem_dau_ra():
    yml = (GOC / ".github" / "workflows" / "quet-so-lenh.yml").read_text(encoding="utf-8")
    quet = buoc_chay(yml, LENH_QUET)
    assert len(quet) == 1, f"cần ĐÚNG một bước `run: {LENH_QUET}`, thấy {len(quet)}"
    assert env_cua_buoc(quet[0]).get("PYTHONUNBUFFERED") == "1", (
        'bước quét thiếu `env: PYTHONUNBUFFERED: "1"`: một lượt treo sẽ không để lại dòng log nào'
    )


YML_GIA = """jobs:
  quet:
    steps:
      - name: Khác
        env:
          PYTHONUNBUFFERED: "1"
        run: python khac.py
    # chú thích thụt nông giữa hai bước: YAML cho phép, gác không được coi là hết steps
      - name: Quét
        # PYTHONUNBUFFERED: "1"
        run: python run_daily.py
"""


def test_env_cua_BUOC_KHAC_va_chu_thich_khong_tinh():
    quet = buoc_chay(YML_GIA, LENH_QUET)
    assert len(quet) == 1
    assert env_cua_buoc(quet[0]) == {}
    khac = buoc_chay(YML_GIA, "python khac.py")
    assert env_cua_buoc(khac[0]) == {"PYTHONUNBUFFERED": "1"}
