# HANDOFF — bắt đầu từ đâu

**Viết lại 05/09/2026.** Bản trước ghi ngày 19/08 và **mọi khẳng định sự
kiện trong nó đã sai** — xem mục 6.

Ba tài liệu, ba vai (và thêm hai file đứng cạnh — lộ trình, và bản lưu):

| File | Là gì | Đổi nhiều không |
|---|---|---|
| `docs/HANDOFF.md` (file này) | *bắt đầu từ đâu* — đọc hết trong 5 phút | phải cập nhật mỗi khi trạng thái đổi |
| `docs/STATE.md` | *nhật ký từng bước* — đo được gì, cái gì chưa kiểm được | chỉ THÊM, không sửa mục cũ |
| `docs/LO-TRINH.md` | *đi tới đâu* — hai đích, năm giai đoạn, mã mốc A1…E3 (người dùng duyệt 08/10/2026); mỗi BƯỚC từ 164 khai `**Mốc:** <mã>` | đổi khi giai đoạn đổi; sửa nó là sửa một LUẬT (BƯỚC chạm nó phải hỏi sổ tay thật) |
| `CLAUDE.md` | *luật hiện hành* — chỉ luật, gọn (BƯỚC 145) | ít đổi nhất; một BƯỚC KHÔNG sửa nó trừ khi đổi một LUẬT |
| `docs/lich-su/` | bản NGUYÊN VĂN `CLAUDE.md` · `SKILL.md` trước khi rút gọn; **không tự nạp** | không sửa |

Hai file mâu thuẫn thì file mới hơn đúng: `HANDOFF` → `STATE` → `CLAUDE.md`.

> ⚠️ **Chính quy tắc ưu tiên đó là lý do file này nguy hiểm khi cũ.** Nó
> đứng đầu thứ tự, nên một câu lạc hậu ở đây đè lên hai file kia. Bản
> 19/08 sống 16 ngày và bảo người đọc *"nếu số test khác 218 thì dừng
> lại"* — trong khi bộ test đã đi từ 218 lên hơn 800.
>
> **Nguyên tắc cho bản này: KHÔNG ghim con số sẽ đổi.** Ghi *cách lấy*
> con số, đừng ghi con số. Chỗ nào buộc phải có số thì đó là **quyết
> định**, không phải phép đo — và quyết định thì hiếm khi đổi.

> 📁 **23/10/2026 — THƯ MỤC DỰ ÁN ĐÃ DỜI (BƯỚC 219).** Mọi thứ của dự án nằm ngoài repo trước ở
> `C:\Users\cuong\.gemini\antigravity\scratch\` nay ở `C:\Users\cuong\Vibe_Stock_Analysis\` — người dùng
> chốt, DỜI chứ không chép, tên thư mục con giữ nguyên; repo là `C:\Users\cuong\Vibe_Stock_Analysis\vibe_preview`.
> **Đọc `scratch/<X>` (hay `scratch\<X>`) ở mọi tài liệu và mục STATE cũ thành
> `C:\Users\cuong\Vibe_Stock_Analysis\<X>`** — ví dụ `scratch/vibe_cache_goc_20260911` (đừng xoá),
> `scratch/luu_cache/`, `scratch/luu_do28/`. Kho chụp cache tìm `luu_cache` ở thư mục CHỨA repo
> (`backtest/data.py`), nên vẫn đúng chỗ. Worktree mới đặt cạnh repo (`../vibe_wt_<việc>`).

---

## 1. NĂM LỆNH ĐẦU TIÊN

```bash
./.venv/Scripts/python.exe -m pytest tests/ -q
# So với lượt chạy gần nhất trên main, ĐỪNG so với một con số ghi sẵn.
# Đỏ ở đâu thì dừng ở đó. Bộ test này lớn dần mỗi ngày.

./.venv/Scripts/python.exe tools/kiem_cu_phap_311.py
# Chạy được CÙNG LÚC với các cổng khác: tools/nam_cong.py (BƯỚC 201). Máy dùng 3.13, CI dùng 3.11 --
# cú pháp 3.12 nạp được ở máy rồi làm CI đỏ ngay bước đầu.

./.venv/Scripts/python.exe tools/chan_bia_so_lieu.py --quet-repo
# Kỳ vọng: 0 CHẶN. Số cảnh báo thì đổi, không phải tiêu chí.

./.venv/Scripts/python.exe tools/kiem_test_chay_rieng.py
# MỌI file test phải xanh khi chạy MỘT MÌNH (mỗi file một tiến trình). Mặc định chạy nhiều file
# cùng lúc (ba phần tư số nhân, `tools/kiem_test_chay_rieng.py`, BƯỚC 201); thời gian tuỳ máy.
# Mã thoát 2 = CHƯA KIỂM ĐƯỢC, không phải sạch.
# CI cũng chạy; chạy tay khi vừa sửa hoặc thêm test.

./.venv/Scripts/python.exe tools/kiem_so_test_khong_giam.py
# Cổng THỨ NĂM, thêm 10/09/2026. Bốn cổng trên đo thứ ĐANG CÓ; cổng này
# là cổng đầu tiên đo thứ BỊ MẤT. Nó không cấm giảm, nó buộc khai lý do:
# `--cap-nhat --ly-do "<vì sao>"`. THÊM test cũng phải cập nhật mốc.
```

> 🔴 **Mục này ghi *"BỐN LỆNH"* và bốn dòng `python …` cho tới
> 14/09/2026.** Cả hai đều sai, và cái thứ hai sai theo kiểu buồn cười
> nhất: luật `python-he-thong` của `tools/cua_bash_an_toan.py` **khai
> nguồn của nó chính là mục này**, rồi mục này vi phạm nó ba lần. Nay có
> `tools/soat_lenh_tai_lieu.py` chạy chính `kiem()` của cửa Bash lên mọi
> khối lệnh trong tài liệu. `docs/STATE.md` BƯỚC 62.

**Trước khi sửa bất cứ thứ gì liên quan tới KẾT QUẢ, đọc hai file:**
`NGUYEN-TAC-DO-LUONG.md` (8 bất biến) và `MO-XE-KIEN-TRUC.md`.

> 🔴 **CẢ KHỐI CẢNH BÁO CŨ Ở ĐÂY ĐÃ BỊ BÁC — đo lại 10/09/2026, và
> nó vẫn nằm đây tới 14/09.** Bản 08/09 viết *"cửa chưa chạy lần nào"*
> và dạy một phép thử: *"chạy `python --version`; in ra số hiệu Python
> thì cửa chết"*.
>
> **Hai vế, hai cái sai khác nhau.** Cửa nay đăng ký ở
> `~/.claude/settings.json` bằng đường dẫn tuyệt đối nên **chạy bất kể
> phiên mở ở đâu** — sáu trên sáu. Còn phép thử kia đi qua **đúng MỘT**
> hook (`cua_bash_an_toan`, matcher `Bash`); nó không nói được gì về
> năm cửa `Read/Write/Edit` và `Stop`. Đó là **lỗi 25** — một phép thử
> đo một cửa bị đọc thành phán quyết về sáu.
>
> ⚠️ **14/10/2026 (BƯỚC 188): con số "sáu" ở đoạn trên đã trôi — nay là bảy cửa**
> (cửa thứ bảy `tools/cua_ho_so.py` vào ngày 15/09/2026, `git log -S` trên
> `docs/cua-du-an.json` ra `a42d8bd`). Câu cũ giữ nguyên làm sử liệu. Đừng ghim số
> cửa ở đâu cả: đọc bằng `./.venv/Scripts/python.exe tools/kiem_cua_song.py` (nó
> in số hook trong bản khai và số hook trong bản toàn cục).
>
> **Đọc trạng thái, đừng suy ra nó:**
>
> ```bash
> ./.venv/Scripts/python.exe tools/kiem_cua_song.py
> ```
>
> Mã thoát 0 đủ · 1 thiếu · 2 chưa kiểm được. Bản tin mở phiên cũng in
> một dòng `CUA: n/m song`. `docs/STATE.md` BƯỚC 40 · 48 · **62**.

> **Quy trình đầy đủ nằm ở skill `quy-trinh-lam-viec`** — gọi nó ngay khi
> bắt đầu bất cứ việc gì trong repo này, TRƯỚC khi đọc hay sửa file đầu
> tiên. Nó có: cách vá file (một đường duy nhất), vòng lặp đột biến, **năm**
> cổng gác (chạy cùng lúc bằng `tools/nam_cong.py`, BƯỚC 201), công thức chạy-và-chờ, và bảng **lỗi đã mắc** kèm
> cột "máy chặn được chưa".
>
> Nó thay skill `quy-trinh-do-luong` cũ (07/09/2026) — hai skill cùng tự
> nhận là quy trình hiện hành thì đúng lỗi mà dự án này gặp liên tục.

---

## 2. HỆ THỐNG ĐANG Ở TRẠNG THÁI NÀO

**Cách hỏi, thay vì tin con số ở đây:**

| Muốn biết | Hỏi bằng |
|---|---|
| cổng mở lệnh đang mở hay đóng | `paper_trading.py`, dòng gán `CHO_PHEP_MO_LENH_MOI` |
| sổ lệnh thật có gì | `tools/doc_so_that.py` — kéo từ Google Sheets vào một DB **tạm**; **KHÔNG** đọc `paper_trades.db` ở máy |
| bộ lọc VN-INDEX có thật sự bật | `market_filter.status()` |
| gói vnstock đang chạy ở hạng nào | `vnstock_goi.kiem_goi()` |
| điều kiện dừng đang ở đâu | `paper_metrics.dieu_kien_dong_lai()` |

**Ba điều là QUYẾT ĐỊNH, không phải phép đo — chúng ổn định:**

1. **Cổng mở lệnh mới MỞ LẠI từ 26/09/2026** (`docs/STATE.md` BƯỚC 125),
   sau thời gian đóng tay 29/08 → 26/09. Khoá bởi
   `tests/test_c5_noi_that.py`, và test ấy đọc từ NGUỒN chứ không đọc giá
   trị lúc chạy. Đóng lại là một hành vi có cân nhắc: sửa cả test lẫn
   `NGAY_DONG_CONG_C5`. **Cờ mở chưa sinh lệnh nào** — đường quét tự động
   tạm ngừng cùng `vnstock` (mục 5).
   🔴 **HẾT ĐÚNG từ 28/09/2026 — BƯỚC 138:** ba workflow bật lại, lượt quét đầu mở 6 lệnh
   ảo chờ khớp (HHP · MSR · PVT · DCL · HDB · GEL, tín hiệu 25/09).
   *(Bản trước ghi "đang ĐÓNG, đóng bằng tay từ 29/08/2026" — đúng tới
   BƯỚC 125. Sổ tay soát BƯỚC 125 KHÔNG chỉ ra câu này; `grep` bắt được.)*
2. **Sổ lệnh THẬT nằm trên Google Sheets.** File `.db` ở máy không phải sổ thật
   (⚠️ câu cũ "đứng yên từ 20/08/2026" SAI về ngày: `ls -l --time-style=long-iso paper_trades.db` cho
   29/09/2026, đo 05/11/2026, chỉ đọc mtime); đo trạng thái bằng nó là đo một bản sao chết. Đã sai đúng
   như vậy một lần ngày 28/08.
3. **Ngưỡng của điều kiện dừng được SUY RA, không gõ tay.** Muốn biết giá
   trị thì đọc mã, đừng đọc con số trong tài liệu — kể cả tài liệu này.

**Trạng thái đo lường, một câu:** dự án **CÓ một kết quả loại được số
0, và nó ÂM.** Chế độ theo ngày, trượt giá BẬT — alpha quanh **−0,8 tới
−0,9%**, KTC nằm trọn dưới 0, ở vốn đỉnh **đúng 100%**. Ba lượt độc lập
cho cùng kết luận: ĐO 1 (09/09) · ĐO 3 (10/09) · ĐO 4 (11/09).
`docs/STATE.md` BƯỚC 44 · 50 · 52. Con số hiện hành thì đọc bảng ĐO 3
trong `CLAUDE.md`, đừng đọc ở đây.

> 🔴 **ĐÃ ĐO LẠI TRÊN SỔ TRUNG THỰC — ĐO 18, 26/09/2026 (BƯỚC 124).** Bảng
> hiện hành nay là bảng ĐO 18 trong `CLAUDE.md`. Dòng theo ngày trượt giá
> BẬT ra **−1,48% [−2,05 ; −0,88]**; và **3 trên 4 dòng** loại được số 0,
> kể cả dòng TẮT trượt giá theo ngày (−0,72%). Nghĩa là thua rổ không chỉ
> vì chi phí thực thi.
>
> 🔴 **"Bảng ĐO 18" và −1,48% HẾT ĐÚNG từ 30/09/2026** (ĐO 22, sau BƯỚC 143
> sửa bước giá HNX/UPCoM): hai dòng BẬT trong `CLAUDE.md` nay là số ĐO 22 —
> theo ngày **−1,68% [−2,24 ; −1,08]**; hai dòng TẮT vẫn là ĐO 18. Vẫn 3/4
> dòng loại được số 0. Lượt soát 8, BƯỚC 151.

> 🔴 **CÂU CŨ Ở ĐÂY HẾT ĐÚNG TỪ 09/09/2026 VÀ VẪN ĐỨNG TỚI 14/09.** Nó
> ghi *"dự án hiện không có kết quả nào loại được số 0"* — viết
> 05/09 (`d1b100a3`), và đúng vào ngày ấy.
>
> **Phép sửa ĐÃ ĐƯỢC VIẾT — nhưng viết vào file THẤP HƠN.** Cùng câu ấy
> nằm ở `docs/STATE.md` BƯỚC 25, và ở đó nó được đánh dấu 🔴 ngay hôm
> **09/09** (`feb760d6`). File này thì không. Mà thứ tự ưu tiên của
> chính dự án là `HANDOFF` → `STATE` → `CLAUDE.md`, nên người đọc
> **đúng luật** dừng lại ở câu sai và không bao giờ tới chỗ đã sửa.
>
> Chiều của cái sai đáng chú ý: nó giấu một kết quả **XẤU**. Nó làm
> trạng thái dự án nghe như *chưa kết luận được gì*, trong khi phép đo
> đã kết luận — và kết luận ngược phía chiến lược. Lỗi 57.


**Trạng thái DỮ LIỆU, một câu — mới 22/09/2026:** ba nguồn độc lập mà dự
án nêu tên từ tháng Tám **nay đã đo hết**, và không nguồn nào cho một lợi
thế dùng được.

| nguồn | ở đâu | kết quả |
|---|---|---|
| BCTC theo quý | BƯỚC 53 | 2.099 quan sát · **0/5** qua Bonferroni — có dữ liệu, không tín hiệu |
| khối ngoại | BƯỚC 113 · **117** | 61.339 quan sát · cận trên **+0,0387** so với rào hoà vốn **0,1031** — **có** tín hiệu, nhỏ hơn phí **2,66 lần**. Ở h=21 **KHÔNG lặp lại ngoài mẫu**: IC **−0,0144** trên 51.771 quan sát chưa nhìn, đủ lực |
| giao dịch nội bộ | BƯỚC 114 | **0/71 mã** qua `Company(nguon, ma).insider_trading()` — không có dữ liệu qua đường này |

**Hệ quả cho việc lập kế hoạch, và nó khác hẳn hệ quả cũ.** `CLAUDE.md` và
`MO-XE-KIEN-TRUC.md` viết *"nguyên nhân gốc là thiếu dữ liệu độc lập"* khi
chưa nguồn nào được đo; cả hai chỗ nay đã đánh dấu. *(⚠️ `CLAUDE.md` viết lại
ở BƯỚC 145 nói lại câu ấy KHÔNG kèm dấu, nhưng ngay sau nó là bảng ba nguồn
đã đo, "không nguồn nào cứu được" — đọc là thiếu dữ liệu độc lập CÓ ÍCH.
Lượt soát 8, BƯỚC 151.)* Dữ liệu độc lập **có**
và **đo được** — thứ chặn là **chi phí thực thi**: tín hiệu 0,0387 hoà vốn
ở chi phí vòng **0,334%**, hiện hành **0,89%**.

Nên cách đọc *"cứ thêm nguồn là sẽ có tín hiệu"* đã đóng. Hướng còn mở đi
theo chiều ngược: **giảm số vòng quay**, không thêm agent — rổ chuẩn mua
một lần trả phí hai lần, chiến lược quay 500 lệnh trả 1.000 lần.

**Hiện thân cụ thể đầu tiên của hướng ấy đã đo và KHÔNG đứng (24/09/2026,
BƯỚC 117):** khối ngoại giữ 21 phiên. Tín hiệu trong mẫu của ĐO 15
(`kn_z_20` +0,0557, trên rào) cho **−0,0144** trên dữ liệu chưa nhìn, ở
lực 82%. Hướng *chung* chưa bị bác — nhưng nó không còn một ứng viên nào
đã đo được đứng sau.

> **Hai giới hạn phải đọc kèm, đừng bỏ:**
> - Cửa sổ 2021-10 → 2026-09 nằm trọn trong vùng **đã bị nhìn nhiều nhất**
>   (bất biến 8), nên 0,0387 là cận trên **TRONG MẪU**, không phải ước
>   lượng ngoài mẫu.
> - Ở nhịp 21 phiên phép đo **không đủ lực** — chứng cứ dương không bắt
>   nổi tín hiệu tiêm đúng bằng rào — nên con số ở nhịp ấy **không đọc
>   được**, kể cả khi nó đẹp hơn.
>
> 🔴 **VẾ THỨ HAI HẾT ĐÚNG TỪ 24/09/2026 (BƯỚC 117).** Chứng cứ dương của
> ĐO 15 là **một** lượt rút — lặp 30 lần thì bắt **21/30** (lỗi 99), nên
> *"không bắt nổi"* nói quá. Và nhịp 21 nay đã đo **ngoài mẫu**, đủ lực
> (41/50): `kn_z_20` cho IC **−0,0144** trên 51.771 quan sát chưa nhìn —
> **không lặp lại**. Kết cục 4 của ĐO 15 vẫn đứng như một bản ghi; câu
> hỏi nhịp 21 thì đã đóng.

> 🔴 **Ô này thêm 22/09/2026, và lý do nó phải nằm Ở ĐÂY chứ không chỉ ở
> `docs/STATE.md`:** sáng cùng ngày tôi viết BƯỚC 113 và 114 vào `STATE`,
> đánh dấu `CLAUDE.md` và `MO-XE-KIEN-TRUC.md`, rồi **để nguyên file
> này** — đúng hình dạng **lỗi 57** mà ô đỏ ngay trên mô tả: phép sửa
> viết vào file THẤP HƠN trong khi `HANDOFF` đứng đầu thứ tự ưu tiên.
> Người đọc **đúng luật** sẽ dừng ở đây và không bao giờ tới chỗ đã ghi.

**Chín workflow đang bật** (tám đầu đo bằng `gh workflow list --all` 05/11/2026, cái thứ chín là `gui-ban-tin-telegram.yml` của BƯỚC 258, chỉ chạy từ khi hợp nhất vào `main`; BƯỚC 255 chuyển bảng này từ `CLAUDE.md` vì trần ký tự; cron UTC, thứ Hai–thứ Sáu trừ khi ghi khác):

| Workflow | Cron | Làm gì | Secret |
|---|---|---|---|
| `quet-so-lenh.yml` | `35 8` · `5 10` (sau đóng cửa; BƯỚC 256) | kéo sổ → quét 71 mã → đối chiếu | `STREAMLIT_SECRETS_TOML` |
| `chuong-bao-quet.yml` | `23 9` | có lượt quét `success` trong ba ngày gần nhất? | `GITHUB_TOKEN` |
| `canh-cong-c5.yml` | `43 9` | điều kiện dừng đạt mà cổng mở lệnh còn mở? | `STREAMLIT_SECRETS_TOML` |
| `chuong-bai-hoc.yml` | `53 9` | lệnh đóng quá một phiên chưa có bài học? | `STREAMLIT_SECRETS_TOML` |
| `chuong-nguon-dung.yml` | `17 10` | có phiên giao dịch mà không có nến mới? | không |
| `hau-kiem-loi.yml` | sau `quet-so-lenh.yml` thành công (`workflow_run`, BƯỚC 320) · `17 11` làm dự phòng | hậu kiểm bằng lời (B1): thêm dòng vào tab `hau_kiem` | `STREAMLIT_SECRETS_TOML` · `GEMINI_API_KEY` |
| `gui-ban-tin-telegram.yml` | không cron: chạy sau `quet-so-lenh.yml` thành công (`workflow_run`); một bản tin mỗi ngày phiên | bản tin cuối ngày → Telegram (T3), kèm khối ngày không hưởng quyền 5 phiên tới (BƯỚC 340) và khối cổ phiếu mới được giao dịch 5 phiên tới (BƯỚC 342); thiếu secret thì `::warning::` và bỏ qua | `STREAMLIT_SECRETS_TOML` · `TELEGRAM_BOT_TOKEN` · `TELEGRAM_CHAT_ID` |
| `soat-tuan.yml` | `41 2` thứ Hai | phần máy của soát định kỳ (`::warning::`) | không |
| `kiem-dinh.yml` | trên `push` và `pull_request` | năm cổng gác, chia ba job: `bo-test` và `cong-con-lai` chạy CÙNG LÚC, `kiem-dinh` là job tổng hợp cuối (BƯỚC 331) | không |

---

## 3. NĂM RÀNG BUỘC KHI LÀM VIỆC

Ba cái đầu rút ra từ lỗi thật hồi tháng Tám, và **cả ba đều nghiêng cùng
một hướng: làm hệ thống trông đỡ hỏng hơn thực tế.** Cái thứ tư thêm ngày
05/09/2026, cái thứ năm ngày 07/09/2026.

1. **Truy vấn ngày phải dùng `substr(signal_date,1,10)`, không so chuỗi.**
   Bảng quyết định có hai định dạng thời gian. Một lượt kiểm chứng mất
   1.266/2.617 dòng vì đúng lỗi này, rồi báo con số hụt ra như bằng chứng.

2. **Cấm tự chế phép tính lợi nhuận.** Chỉ gọi `paper_metrics.compute()`.
   Tự cộng dồn phần trăm từng lệnh từng sinh ra một con số gấp 9 lần con
   số thật, bằng đúng cơ chế đã tạo ra bốn lần trước.

3. **Claim về HÀNH VI của một hàm phải chứng minh bằng CHẠY hàm đó.** Đọc
   thấy `_STATUS = {"active": False}` ở dòng khởi tạo không có nghĩa là
   `status()` trả `False`.

4. **Một gác mới thì phải ĐỤC THỬ trước khi tin, và phép đục phải đi qua
   đúng cái hàm đang phán.** Trong hai ngày 04–05/09 có **năm** lần một
   gác vừa viết xong, vừa xanh, và không kiểm gì cả. Bốn lần đầu phải để
   đột biến chứng minh; lần thứ năm ẩn sau THỨ TỰ CHẠY TEST và chỉ lộ ra
   vì tình cờ đỏ đúng chiều. Xem `docs/STATE.md` BƯỚC 29–31.

5. **Sửa xong một hình dạng lỗi thì phải QUÉT xem nó còn ở đâu nữa —
   trước khi ghi là đã xong.** Sửa một chỗ là sửa một chỗ, không phải sửa
   một lớp. Ngày 05/09 lỗi "gác đọc cờ lúc chạy" được vá tại chỗ đang
   viết rồi dừng; ngày 07/09 một lượt quét AST tìm ra nó **đã nằm sẵn**
   ở `test_tran_von_cam_ket.py`. Xem `docs/STATE.md` BƯỚC 33.

   Kèm theo, và đây là vế hay bị bỏ: **tìm xem repo đã giải chưa trước
   khi tự viết lời giải.** Cả hai lần — cờ C5 ngày 05/09 và chỗ này —
   lời giải nằm sẵn trong `tests/test_c5_noi_that.py` kèm docstring nói
   rõ lý do.

### Và một quy tắc về cách tìm

**Kiểm tĩnh chỉ bắt được thứ đã biết tên.** Grep và AST đều từng bỏ sót
một thẻ giao diện dán cứng con số; chỉ render rồi đọc màn hình mới thấy.
Muốn tìm cái chưa biết thì phải chạy thật, không chỉ đọc mã.

---

## 4. CÁC LỚP LỖI TÀI LIỆU — mỗi lớp một luật khác

Ngày 05/09/2026 vá xong bốn lớp đầu; chúng không thay thế nhau được.
Lớp cuối thêm **23/09/2026** (BƯỚC 116), và nó khác ba chỗ: quần thể
nằm **ngoài repo**, phép canh là một **máy đọc** chứ không phải một
cổng, và cách đánh dấu **không dùng được** quy ước bên dưới.

> **Tiêu đề mục này ghi "BỐN LỚP" cho tới 23/09.** Con số bị gỡ ra —
> cùng lý do *"bốn cổng"* và *"chín luật"*: **một con số đếm thứ có
> thật thì nó trôi, nên đừng ghim nó cạnh thứ nó đếm.**

| Lớp | Luật | Gác |
|---|---|---|
| tên trỏ tới thứ không tồn tại | phải tồn tại, không ngoại lệ | `tests/test_tai_lieu_khop_ten_ma.py` |
| giá trị hiện tại vắng mặt | phải có ở ≥1 chỗ kề tên | `tests/test_tai_lieu_khop_hang_so.py` |
| giá trị cũ để trần | được ở lại, **nhưng phải đánh dấu** | cùng file trên |
| giờ cron lệch mã | suy từ cron, phải kề tên workflow | `tests/test_lich_cron_chuong.py` |
| **đường dẫn NGOÀI repo đã chết** | trỏ lại đúng chỗ, **hoặc** khai cửa thoát kèm lý do | `tools/kiem_duong_ngoai_repo.py` — **máy ĐỌC, cố ý không phải cổng** |

**Quy ước đánh dấu:** một con SỐ cũ được giữ lại kèm ghi chú (🔴 / ⚠️ /
"đã bị thay" / "đo lại ngày…") — đó là lịch sử đo lường, đừng xoá. Nhưng
một cái TÊN đã chết thì **không** được viết dạng `` `module.tên` `` nữa,
vì máy quét không phân biệt được *nhắc lại* với *trỏ tới*.

> ⚠️ **QUY ƯỚC TRÊN DÀNH CHO NGƯỜI ĐỌC, VÀ MỘT MÁY KHÔNG DÙNG ĐƯỢC NÓ**
> — đo 23/09/2026. Bản đầu của `tools/kiem_duong_ngoai_repo.py` nhận mọi
> dấu 🔴 ⚠️ `~~` "đã xoá" ở **bất kỳ đâu trên dòng** là *"đã đánh dấu"*.
> Chạy thật thì **0/3** ca xếp đúng, và cả hai lần trượt đều trượt về
> phía **im lặng**:
>
> ```
> dau ⚠️ o do la GIA TRI mot o bang, khong noi gi ve duong dan
> chu "bi xoa" noi ve SAU FILE KHAC tren cung dong
> ```
>
> **Một dấu ở đâu đó trên dòng không phải một lời khai về thứ đang
> xét.** Nên lớp thứ năm dùng **cửa thoát tường minh kèm lý do**, đúng
> cơ chế `# bia-ok:` — rỗng thì không được nhận:
>
> ```
> <!-- duong-da-chet: <ly do> -->
> ```
>
> Và nó phải nằm **ngoài** đoạn mã inline: một dòng *mô tả* cú pháp ấy
> trong dấu nháy ngược từng bị đọc thành một dòng *dùng* nó.

---

## 5. VIỆC ĐANG TREO

> 🧭 **29/12/2026 — BƯỚC 349: NĂM SỬA NHỎ NGƯỜI DÙNG DUYỆT.** Leader đề xuất lô ngày 28/12 và hỏi một câu có/không; người dùng đáp ngày 29/12: *"tiếp đi"*. (1) Nhãn *"TradingView MCP"* → *"TradingView"* (`master_agent.py`, `data_collectors.py`, `paper_runner.py`): điểm không đổi (105 kết quả trên 7 mã, chỉ khác đúng một dòng lý do); **chữ lý do ghi vào sổ quyết định đổi từ BƯỚC này**, so chuỗi qua mốc thì phải biết. (2) `CLAUDE.md`: cache gốc ở `../vibe_cache_goc_20260911`. (3) **T1 CHƯA ĐẠT:** 19/20 phiên sạch (01/12–28/12), chuỗi hiện tại 1; cửa sổ đầu tiên không còn 25/12 kết thúc 25/01/2027 (ƯỚC LƯỢNG, nếu mọi phiên tới đó sạch). (4) `paper_metrics.report()` và `tools/doc_so_that.py` đếm, liệt kê cả lệnh `CLOSING`. (5) `tests/test_skill_quy_trinh.py` không còn báo oan khi không hỏi được git. **Chuyển sàn HNX→HOSE:** lần so thứ nhất 29/12 09:0x ICT 4/4 ĐẠT (leader chạy); lần hai sau 15:30 ICT ngày 29/12 còn chờ. **Số:** lỗi kế **223**; ĐO kế **43**. Chi tiết: `docs/STATE.md` BƯỚC 349.

> ⚠️ **29/12/2026 (BƯỚC 349): các câu sau của những khối 🧭 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Khối BƯỚC 348, mục *Còn chờ*: nhãn TradingView, đường cache gốc ở `CLAUDE.md` và lệnh `CLOSING` đã làm ở BƯỚC này; so mốc 28/12 đã làm sáng 29/12. (2) Khối BƯỚC 324: vế T1 ĐẠT không còn đúng (khối trên).

> 🧭 **26/12/2026 — BƯỚC 348: SOÁT ĐỊNH KỲ 23 (ĐÚNG HẠN) + ĐO 27 LƯỢT ĐỌC 12; MỘT LƯỢT QUÉT 25/12 TREO TỚI TRẦN 40 PHÚT.** 145 lời khai phủ định mở lại: 71 THẬT · 12 SAI (đều là câu cũ đã có dấu) · 62 SAI MỘT PHẦN; 75 câu ngoài tầm công cụ: 53 THẬT · 0 SAI · 16 SAI MỘT PHẦN · 6 KHÔNG KIỂM; phán từng mục ở `docs/soat-dinh-ky.json` (lượt 2026-12-26). **ĐO 27:** băm sổ `8649121a934ae459` BẰNG băm lượt 8 (133 lệnh) → băm sổ không đổi → kết cục giữ nguyên (CHƯA ĐỦ). **Người dùng 26/12:** *"duyệt"* — cắt lỗ chạm T+1 rồi hồi thì GIỮ (câu còn mở của BƯỚC 347 đã đóng; PR #390 đã vào `main`). **Lượt quét treo:** `quet-so-lenh.yml` 51810406453 (cron 25/12) bị huỷ ở trần 40 phút, `run_daily` không in dòng nào; hai lượt khác cùng ngày `success` nên không mất dữ liệu; nguyên nhân CHƯA BIẾT; bước quét nay chạy `PYTHONUNBUFFERED: "1"` để lần treo sau thấy chỗ đứng. ⚠️ **T1: 19/20 phiên sạch (30/11–25/12), chuỗi hiện tại 0 → CHƯA ĐẠT** theo luật chặt người dùng chọn 04/12; dòng ✅ ĐẠT ở `docs/LO-TRINH.md` hết đúng; cửa sổ 20 phiên đầu tiên không còn 25/12 kết thúc **25/01/2027**. **Còn chờ:** so mốc chuyển sàn 28/12 và 29/12 sau 15:30 ICT; bản nháp chữ "TradingView MCP" ở `../vibe_logs_348/cho_nguoi_dung/` (không áp); đường dẫn `scratch/` của cache gốc ở `CLAUDE.md`; `paper_metrics.report()` bỏ sót lệnh `CLOSING`. **Lỗi 222** (gác hạn soát đỏ oan qua giao thừa) đã sửa. **Số:** lỗi kế **223**; ĐO kế **43**. Chi tiết: `docs/STATE.md` BƯỚC 348.

> ⚠️ **26/12/2026 (BƯỚC 348, soát 23): các câu sau của những khối 🧭 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Mọi câu *"lỗi kế 213…222"*, *"BƯỚC kế 337"* và *"ĐO kế 41"* ở các khối 325–346 đã bị dùng (số hiện hành ở khối BƯỚC 348 trên). (2) Khối BƯỚC 347: *chờ người dùng một câu … PR chưa gộp* — đã đáp 26/12, đã gộp (#390). (3) Khối BƯỚC 326: lịch chụp mốc đã thay bằng khối 335 và đã chụp ngày 24/12; khối 335: bước CHỤP đã làm, bước SO 28–29/12 còn chờ. (4) Khối BƯỚC 328: *soát PR* đã làm, *lượt soát 23* là BƯỚC này. (5) Khối BƯỚC 332: *thứ tự hợp nhất* đã làm (#374 · #375 · #376). (6) Khối BƯỚC 333: `app.py` :759 · :849 nay :770 · :860. (7) Khối BƯỚC 334: hai việc (1) (2) đã sửa ở BƯỚC 337. (8) Khối BƯỚC 339: *chỉ `app.py` được nhập* — từ BƯỚC 340 thêm `tools/gui_ban_tin_telegram.py`. (9) Khối BƯỚC 340: *VNDirect CHƯA thử từ Actions* — đã chạy từ 22/12. (10) Khối BƯỚC 343: (2) là BƯỚC 344 đã làm; (3) (4) đã có ô ⚠️ tại chỗ (BƯỚC 347).

> 🧭 **25/12/2026 — BƯỚC 347: LUẬT T+2 Ở HAI SỔ ẢO; ĐO 41; MỐC D4.** Người dùng: *"duyệt"*. Lệnh mua khớp từ 28/12/2026: T+1 không bán; T+2 chỉ cắt lỗ, chốt lời cứng, ở `min(SL, giá đóng)`; từ T+3 như cũ. Lệnh cũ giữ nguyên. Walk-forward phủ mọi lệnh mua, nên dụng cụ ĐO cũ chạy lại sẽ khác (`--khong-t2` chỉ có ở do1); thị trường giả tầng 2 tắt luật. ĐO 41 ra **K0** (trần vốn không tính lệnh chờ bán chưa về, lỗi **220**, đã sửa); ĐO 42 chạy lại: năm đối chứng đạt; `CLAUDE.md` đã ghi; **chờ người dùng** một câu (cắt lỗ chạm T+1 rồi hồi: giữ hay bán ở giá đóng T+2), PR chưa gộp; dòng theo ngày có luật T+2: 617 lệnh, −1,31% [−1,87 ; −0,70] (**sau khi nhìn**, cùng cache). **Số:** lỗi kế **222**; ĐO kế **43**. Chi tiết: `docs/STATE.md` BƯỚC 347.

> 🧭 **25/12/2026 — BƯỚC 346: BẢN TIN TELEGRAM THÊM KHỐI "Lệnh ảo của bạn"; MỐC D4.** Leader đề xuất, người dùng: *"có"*. Ngay sau phần của agent: lệnh vừa khớp, đang giữ (lãi tạm tính sau phí), vừa bán, chờ, sàn không nhận; chỉ đọc tab `lua_chon`; log job không mang mã, giá, ngày hay số lệnh nào của người dùng. Đồng thời sửa hai câu trên app nói giá khớp là giá mở cửa (lỗi **218**: thật ra cộng trượt giá mô phỏng). **Còn lại:** chưa xem tin trên Telegram thật; xem bản tin đầu tiên sau merge. **Số:** lỗi kế **219**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 346.

> 🧭 **25/12/2026 — BƯỚC 345: TAB "🆚 Bạn so với agent" NÓI AGENT CÓ ĐANG ĐỨNG NGOÀI KHÔNG; MỐC D4.** Người dùng: *"Sửa tab so sánh (Recommended)"* · *"Theo mã đang xem (Recommended)"*. Một dòng dưới hai câu lệnh ảo, đọc từ sổ quyết định ở ngày tín hiệu mới nhất (hôm nay: đứng ngoài vì VN-Index dưới MA50); ô "Mã" theo mã đang xem, mã ngoài 71 thì ô trống và nút ghi khoá. Chỉ hiện: sổ, luật, đường quét không đổi. **Còn lại:** chưa xem trên trình duyệt và Streamlit Cloud. **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 345.

> 🧭 **24/12/2026 — BƯỚC 344: BẢNG "BẠN SO VỚI AGENT" (bước 2/2); MỐC D4.** Người dùng: *"Mỗi bên đủ 113 lệnh đóng (Recommended)"* · *"đồng ý công cổ tức"*. Dưới ba danh sách của tab, nút *"📊 So với agent"*: chênh so với rổ mỗi lệnh đã đóng của hai bên, khoảng tin cậy, một câu kết luận, số lệnh không tính; cổ tức tiền cộng cho agent CHỈ trong bảng này. Sổ, luật, C5, đường quét của agent không đổi. **Còn lại:** (1) chưa xem trên trình duyệt và Streamlit Cloud; (2) người dùng chưa ghi lệnh nào nên bảng chưa có kỳ so; (3) OIL: nguồn giá và nguồn sự kiện lệch ngày không hưởng quyền; (4) một mã không bao giờ tải được giá sẽ chặn kết luận. **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 344.

> 🧭 **24/12/2026 — BƯỚC 343: TAB "🆚 Bạn so với agent" (bước 1/2), LỆNH MUA/BÁN ẢO CỦA NGƯỜI DÙNG; MỐC D4.** Người dùng: *"App trên máy bạn (Recommended)"* · *"Bạn tự bấm bán (Recommended)"* · *"Duyệt, làm luôn (Recommended)"*. App ghi tab Sheets MỚI `lua_chon` (chỉ thêm: mã, hành động, giờ máy); giá suy lại từ phiên mở cửa kế tiếp, khớp bằng chính hàm của sổ agent; cửa ghi ĐÓNG trừ khi máy người dùng đặt `CHO_PHEP_GHI_LUA_CHON = true`. Sổ, luật, đường quét của agent không đổi. **Còn lại:** (1) người dùng bật khoá và ghi dòng đầu (tab chưa có trên sheet thật); (2) BƯỚC 344: bảng so với agent — cổ tức tiền mặt dưới 5% chỉ tính một bên; (3) câu của người dùng: hai sổ đều cho bán từ T+1 trong khi thực tế từ chiều T+2 (⚠️ HẾT ĐÚNG từ BƯỚC 347: lệnh mua khớp từ 28/12/2026 theo luật T+2); (4) **nợ tài liệu luật, làm ở BƯỚC chạm luật kế tiếp:** bảng *"Sổ ngoài"* trong `CLAUDE.md` cần một dòng `lua_chon`, và `docs/LO-TRINH.md` cần một ghi chú *"D4 mở sớm"* (⚠️ cả hai đã làm ở BƯỚC 347). **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 343.

> 🧭 **22/12/2026 — BƯỚC 342: APP VÀ BẢN TIN BÁO NGÀY CỔ PHIẾU MỚI ĐƯỢC GIAO DỊCH (📦, "GD bổ sung"), CHỈ ĐỂ ĐỌC; MỐC D1.** Người dùng: *"Cổ phiếu mới về sàn (Recommended)"* · *"Dòng riêng (Recommended)"* · *"20 phiên tới (Recommended)"*. App: một dòng 📦 dưới dòng 📅 (hôm nay + 20 phiên; không có đợt nào thì không có dòng, đọc hỏng thì có chữ). Bản tin: khối 📦 sau khối 📅 (5 phiên). Yêu cầu RIÊNG tới VNDirect nên dòng và khối 📅 giữ nguyên từng byte. **Còn lại:** (1) VNDirect CHƯA thử từ Streamlit Cloud và máy GitHub Actions; (2) chưa mở app xem; (3) nguồn sập thì lần xem đầu của một mã chờ CẢ HAI yêu cầu và hiện hai dòng lỗi; (4) từ khoảng 06/12/2027 mọi mã hiện dòng *"Chưa xác định được 20 phiên tới"* cho tới khi bảng lịch có 2028; (5) mốc D1 vẫn thiếu kỳ review ETF và ngày công bố kết quả kinh doanh — nguồn này KHÔNG có loại ngày công bố. **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 342.

> 🧭 **22/12/2026 — BƯỚC 341: DEVIL'S ADVOCATE KHÔNG CÒN NÓI "TIN QUÁ ÍT" KHI KHÔNG ĐỌC ĐƯỢC BÀI NÀO; CHỈ ĐỔI CHỮ.** 0 bài thì nói *"Lượt này không có tin nào được đọc"*; điểm, mức trừ −0,3 và lệnh ảo giữ nguyên. Câu hỏi gửi người dùng có tiền đề SAI: hai dòng lý do *TradingView* · *Tin tức* không hiện ở đâu trên app (chỉ dòng *Xu hướng* hiện) nên không sửa. **Còn lại:** một phần nguồn tin hỏng mà đọc được 1–9 bài thì câu vẫn nói *"quá ít"*; `news_collectors.NewsOrchestrator` không phân biệt được *mọi nguồn hỏng* với *nguồn trả rỗng*; chưa mở app xem. **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 341.

> 🧭 **22/12/2026 — BƯỚC 340: BẢN TIN TELEGRAM THÊM KHỐI "NGÀY KHÔNG HƯỞNG QUYỀN TRONG 5 PHIÊN TỚI" CỦA 71 MÃ, CHỈ ĐỂ ĐỌC; MỐC D1.** Người dùng: *"Sự kiện vào bản tin (Recommended)"*. Một lượt gọi VNDirect cho cả rổ; khối nối sau bản tin, ba trạng thái (có · chưa có · chưa đọc được), hỏng thì bản tin vẫn gửi và job vẫn xanh. Câu *"Chỉ `app.py` được nhập"* ở khối BƯỚC 339 bên dưới hết đúng: nay thêm `tools/gui_ban_tin_telegram.py`. **Còn lại:** (1) VNDirect CHƯA thử từ máy GitHub Actions — xem bản tin đầu tiên sau merge (khối *chưa đọc được* hoặc `::warning::` là bị chặn); (2) lượt quét thứ hai trong ngày gọi VNDirect thêm một lần dù không gửi (đã nhận); (3) khối đứng dưới dòng kết của bản tin. **Số:** lỗi kế **218**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 340.

> 🧭 **22/12/2026 — BƯỚC 338: `so_tay.py ghi` HẾT MẤT HÀNG PHÚT (104 LƯỢT `git log` → 1) VÀ BA CA TEST HẾT PHỤ THUỘC THỨ CHẠY TRƯỚC (LỖI 217).** Đo trên kho đã đóng gói: `ghi` 130,5 → 12,8 giây, `tests/test_buoc_cham_luat.py` 58,9 → khoảng 36 giây; số trên kho chưa đóng gói và đang tải ở `docs/STATE.md` BƯỚC 338. **Còn lại:** file test ấy từng mất 541 giây khi nhiều bộ cổng chạy cùng lúc (trần cổng 4 là 300 giây) — CHƯA giải. Kho git dùng chung đã được leader đóng gói (một `maintenance.lock` cũ chặn tự bảo trì từ 19/08). Python 3.11 đã trả lời hai dòng mở của BƯỚC 289 · 290. **Số:** lỗi kế **218**; ĐO kế **41**.
> 🧭 **22/12/2026 — BƯỚC 339: APP BÁO NGÀY GIAO DỊCH KHÔNG HƯỞNG QUYỀN SẮP TỚI CỦA MÃ ĐANG XEM (MỘT DÒNG DƯỚI TÊN MÃ), CHỈ ĐỂ HIỆN; MỐC D1 MỞ SỚM.** Người dùng: *"Lịch sự kiện (Recommended)"*, *"Một dòng dưới tên mã (Recommended)"*, *"Chỉ loại làm giá đổi (Recommended)"*. Module `lich_su_kien.py`, một nguồn VNDirect không khoá; ba trạng thái (có · chưa có · chưa đọc được), lỗi không bao giờ trông như "không có". Chỉ `app.py` được nhập (gác AST). **Còn lại:** (1) chưa kiểm nguồn trả lời trên Streamlit Cloud và chưa mở app xem (leader xem sau merge); (2) trước 28/12, *"còn N phiên"* của HUT · MBS · PVS · SHS đếm cả 24 và 25/12; (3) kỳ review ETF và ngày công bố KQKD của D1 chưa làm. **Số:** lỗi kế **217**; ĐO kế **41** (lúc viết; BƯỚC 338 chạy ở nhánh riêng). Chi tiết: `docs/STATE.md` BƯỚC 339.

> 🧭 **22/12/2026 — BƯỚC 337: BẢY CÂU CHỮ CÙNG LỚP LỖI 216 HẾT NÓI QUÁ SỐ LIỆU, CHỈ ĐỔI CHỮ, ĐIỂM KHÔNG ĐỔI.** Người dùng: *"Ghi "chưa có số liệu" (Recommended)"* và *"Sửa luôn (Recommended)"*. Sổ quyết định từ lượt quét đầu sau merge ghi *"(Sức mạnh: chưa có số liệu)"*, *"lượt quét không hỏi TradingView"*, *"lượt quét không thu tin"*; dòng cũ giữ nguyên, nên **đừng so chuỗi `reasons` qua mốc này**. Khung tranh luận: S1 ra VNĐ, hết *"dòng tiền vào"* và *"bẫy tăng"*. Bằng chứng: 962/962 hàng mốc trùng điểm; toàn bộ kết quả chấm không lệch ngoài bảy câu. **Còn lại:** app hỏi TradingView/tin mà hỏng thì dòng lý do vẫn ghi *"NEUTRAL"* / *"0 bài"*. `docs/STATE.md` BƯỚC 337.

> 🧭 **22/12/2026 — BƯỚC 336: MỐC C6 LƯỢT 1 — LUẬT "LÙI VỀ PHIÊN BẢN TRƯỚC" CHỐT BẰNG CHỮ, CHƯA CÓ MÃ.** Người dùng: *"Chốt luật bằng chữ trước (Recommended)"* và bốn câu về phép đo. Luật đầy đủ: `docs/LO-TRINH.md` mốc **C6**; câu nguyên văn: `docs/QUYET-DINH-CHO.md` Q2. Ngưỡng, phép đo và hành vi hôm nay không đổi. **Lượt 2** chờ bản thứ hai và phải vào `main` trước hoặc cùng PR đổi bộ cờ đầu tiên của đường thật. H2 nay ước 01/2028 – 06/2028 cho 113 lệnh (ƯỚC LƯỢNG). **Còn lại:** làm tươi 9 nguồn sổ tay CŨ ngày 26/12 cùng soát lượt 23. **Số:** BƯỚC kế **337**; lỗi kế **217**; ĐO kế **41**. Chi tiết: `docs/STATE.md` BƯỚC 336.

> 🧭 **22/12/2026 — BƯỚC 334: KHUNG TRANH LUẬN TRÊN APP HẾT NÓI NGƯỢC CON SỐ (LỖI 216), CHỈ ĐỔI CHỮ, ĐIỂM KHÔNG ĐỔI.** Người dùng: *"Sửa, chỉ đổi chữ (Recommended)"*. Sharpe theo dấu; thiếu số thì *"chưa có số liệu"*; kết luận hai phe nêu số lý do; `sức mạnh` chỉ in khi có ADX; S1 hết gắn *"VNĐ"*. Bằng chứng: 962/962 hàng mốc trùng điểm, 6.734 lời không lệch nhánh. **Ai sửa câu vòng 1 của một phe phải biết:** vòng 2 của phe kia dò chữ (*rủi ro · giảm · dòng tiền · hỗ trợ · mua*) để chọn nhánh và điểm; `tests/test_cau_tranh_luan_334.py` ghim chúng. **Còn lại:** (1) `master_agent.py:267` vẫn in *"(Sức mạnh: YẾU)"* khi không có ADX, dòng ấy vào cột `reasons` của sổ (đường quét luôn ghi *"YẾU"*) và hiện ở ô *Master Strategy*; (2) S1 chưa quy VNĐ (thiếu hệ số giá); (3) leader mở app xem lại ACB. **Số:** BƯỚC kế **337**; lỗi kế **217**. Chi tiết: `docs/STATE.md` BƯỚC 334.

> 🧭 **22/12/2026 — BƯỚC 335: PHÉP KIỂM CHUYỂN SÀN 28–29/12 HẾT BÁO "MẤT NẾN CŨ" OAN (LỖI 215) — LỊCH CHỤP VÀ SO Ở ĐÂY.** `tools/kiem_chuyen_san_28_12.py --so` từng báo LỆCH 4/4 mã chỉ vì cửa sổ giá 1095 ngày trượt (diễn tập 20/12); nay chỉ tính mất với nến còn nằm trong cửa sổ. **Lịch (thay đường dẫn và ngày chụp ở khối 🧭 BƯỚC 326 bên dưới; câu cũ giữ nguyên):** (1) CHỤP bản chính thức bất kỳ lúc nào SAU giờ đóng cửa 23/12 và TRƯỚC 28/12, tiện nhất **26/12 cùng soát lượt 23**: `./.venv/Scripts/python.exe tools/kiem_chuyen_san_28_12.py --chup ../vibe_logs_leader/chuyen_san/truoc_chuyen_san_<ngày chụp>.json`; kiểm dòng in ra có `đóng 23/12` KHÁC `None`. (2) SO đúng tệp ấy ngày **28/12 và 29/12, sau 15:30 ICT**: `--so` cùng đường dẫn; mã thoát 0 đạt · 1 lệch (DỪNG, không sửa mã theo cảm tính, báo leader) · 2 chưa kiểm được. (3) Đường lui nếu lỡ bước (1): bản diễn tập `../vibe_logs_leader/chuyen_san/truoc_chuyen_san_2026-12-19.json` (chưa có đóng cửa 23/12). Ba việc xem tay của khối 🧭 BƯỚC 326 vẫn còn. **Giới hạn:** công cụ đọc 743 nến còn `run_daily` giữ 783 (đo 22/12) nên 40 nến cũ nhất không được kiểm; câu *"đúng đường của `run_daily`"* trong docstring cũ là SAI, đã sửa. **Số:** BƯỚC kế **337**; lỗi **216** dành cho BƯỚC 334; **ĐO 41**. BƯỚC 334 (câu chữ khung tranh luận, người dùng duyệt 22/12) và BƯỚC 336 (luật C6 bằng chữ, người dùng duyệt 22/12) chạy song song ở nhánh riêng, vào `main` SAU BƯỚC 335. Chi tiết: `docs/STATE.md` BƯỚC 335.

> 🧭 **20/12/2026 — BƯỚC 332: HAI SỬA CHỮ Ở `CLAUDE.md` ĐÃ DUYỆT (TÁC VỤ 15:40 CHẠY BÙ; SÀN TRA THEO MÃ VÀ NGÀY), MỘT MỆNH ĐỀ LỊCH SỬ CHUYỂN RA, NHỊP ĐỌC ĐO 27 GIỮ HẰNG TUẦN.** Người dùng 20/12/2026, nguyên văn: *"Duyệt theo đề xuất của bạn"* cho *"Duyệt hai sửa chữ trong CLAUDE.md không? …"* và *"Giữ nhịp đọc ĐO 27 hằng tuần không? Tôi đề xuất giữ."*; *"xóa luôn đii"* cho bốn nguồn sổ tay cũ bị trùng (leader đã xoá: `CLAUDE.md @86d43d1`, `HANDOFF.md @c1e67f6`, `LO-TRINH.md @c1e67f6`, `STATE.md @c1e67f6 phan9/9 (BUOC 319-324)`; còn 27 nguồn). Áp ĐÚNG hai bản nháp của BƯỚC 328 (`CLAUDE.md` 25.996 → 25.967 ký tự, trần 26.000): *"… thì chỉ còn cron cho tới khi máy bật lại (tác vụ chạy bù)"*; *"… tra sàn theo MÃ và NGÀY: HUT · MBS · PVS · SHS sang HOSE từ 28/12/2026, BƯỚC 326"*; mệnh đề lịch sử 135 ký tự về bước `::warning::` nội phiên chuyển NGUYÊN VĂN sang `docs/lich-su/CLAUDE-md-2026-12-20.md`. Chạm file luật nên sổ tay hỏi thật một lượt (20/12/2026 15:31), trả lời ÂM, sha256 `ec50b46d…8ae4` KHỚP; sổ tay đọc 21/27 nguồn tươi, 6 CŨ. **Câu sổ tay không nêu:** `docs/TIEU-CHI-DOC-TRUOC.md` :4280 (ĐO 28) *"sàn tra theo MÃ bằng `san_giao_dich.san_cua`"* hết đúng từ BƯỚC 326 — KHÔNG sửa (đặc tả ký có ngày, file luật). **Việc kế (leader):** thứ tự hợp nhất 327 (PR #374) → 328 + 330 + 333 (PR #375) → 332; nhánh hợp nhất lại `origin/main`, chạy `tools/buoc_cham_luat.py 332` (mong đợi: CHAM LUAT `CLAUDE.md`, có mục hỏi thật), mở PR, năm cổng khi CI chạy. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 332.

> ⚠️ **20/12/2026 (BƯỚC 332): các mục *Chờ người dùng* của khối 🧭 BƯỚC 328 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (a) *"hai bản nháp sửa `CLAUDE.md`"* — người dùng duyệt 20/12/2026, đã áp ở BƯỚC 332 (chưa vào `main` lúc viết); bản nháp 2 *"chỉ áp khi BƯỚC 326 vào `main`"* — #372 đã vào `main`. (b) *"ĐO 27: tiếp tục kéo Sheets mỗi tuần … hay chỉ đọc khi băm đổi"* — người dùng chọn giữ hằng tuần (dòng `Lượt 23` ở mục *Việc kế* bên dưới). (c) *"bốn nguồn sổ tay cũ trùng chờ người dùng cho xoá"* — người dùng cho xoá, leader đã xoá (còn 27 nguồn).

> 🧭 **20/12/2026 — BƯỚC 333: TAB "🏟️ SÂN ĐẤU" HIỆN NHÃN TIẾNG VIỆT (`mua ngay` · `chờ vùng` · `bỏ qua` · `chưa lập được` · `theo dõi` · `không có dòng kế hoạch` · `kế hoạch lệch thang giá (không khớp)`) THAY MÃ THÔ Ở GHI CHÚ "KẾ HOẠCH B6"; CÂU CHỜ ĐỔI THÀNH "MẤT KHOẢNG 1–2 PHÚT".** Người dùng duyệt 20/12/2026: *"Duyệt theo đề xuất của bạn"*. Chỉ lớp hiển thị: `san_dau.TEN_PHAN_QUYET_HIEN` (dict kề `TEN_NHAN_HIEN`; `san_dau.py` không được nhập `ke_hoach_vao_lenh` nên chữ là văn bản thuần, buộc với `ke_hoach_vao_lenh.HIEN_THI` bằng test); số, thứ tự và `tools/san_dau.py bang` không đổi. **Phép đo chờ:** đường của nút "Tải giá và phát lại sân đấu" mất **81–84 giây** trên máy này (hai lần, 20/12/2026; đọc Sheets 6–8 s + tải giá và phát lại 74–76 s); **Streamlit Cloud CHƯA ĐO**; câu "mất vài chục giây" ở `app.py` :759 và :849 (tab khác) chưa đo, chưa đổi. Gác: ba test mới ở `tests/test_san_dau_tab.py`, đột biến 13/13 đỏ. Mốc số test 6974 (6968 + 3 + 3 của lỗi 214). **Một PR cho 328 + 330 + 333**; năm cổng chạy một lần trên cây gộp, kết quả ở mô tả PR (câu *"chưa chạy năm cổng"* và *"`test_O_KHONG_BAT_BUOC_…` đỏ"* ở khối BƯỚC 330 ngay dưới hết đúng từ 20/12/2026: BƯỚC 327 đã vào `main`). **Lỗi 214 (20/12/2026, CI của PR này đỏ khi năm cổng ở máy xanh): `va_an_toan._chay` nay đặt `PYTHONDONTWRITEBYTECODE=1`** — Python khớp `.pyc` theo (mtime nguồn tính bằng giây nguyên, kích thước), nên hai lượt chạy ngắn trong cùng một giây báo một đột biến bị giết là SỐNG (và ngược lại); lỗi kế **215** (câu *"lỗi kế 214"* ở khối BƯỚC 330 ngay dưới hết đúng). Chi tiết, lệnh và đột biến: `docs/STATE.md` BƯỚC 333 và đoạn bổ sung của BƯỚC 330.

> 🧭 **19/12/2026 — BƯỚC 330: BA LỖI CỦA DỤNG CỤ TEST — `va_an_toan.dot_bien_bo` NAY NỔ `NenDoKhongXanh` KHI NỀN ĐỎ (LỖI 205 ĐÓNG); TEST ĐỤC CỦA `tests/test_bo_dot_bien.py` CHẠY TRÊN GỐC GIẢ; `tests/conftest.py::pytest_collectstart` ĐƯA GỐC REPO LÊN TRƯỚC `tools/` (LỖI 213, BẢY TÊN CÓ Ở CẢ GỐC LẪN `tools/`).** Không đổi sản phẩm, điểm, ngưỡng, sổ hay file luật. Ba điều người đọc sau cần biết: (1) bộ đục `dot_bien_bo` tốn thêm MỘT lượt chạy lệnh mỗi lần gọi và nổ trên nền đỏ — kịch bản cũ `docs/do-307..309` chưa chạy lại; `dot_bien` (đơn) không đổi; (2) sản xuất KHÔNG dính vòng tròn nhập `hau_kiem_loi` (đo tĩnh `sys.path` của mọi điểm vào, một lần; giới hạn: nhập lười trong thân hàm không mô phỏng) — nó chỉ xảy ra ở thu thập test tuỳ thứ tự, và nay có một chỗ chặn cho cả bảy tên; (3) `tests/test_san_giao_dich_theo_ngay.py` (BƯỚC 326) vẫn nạp module theo đường dẫn — LẦN THẤY THỨ HAI của cùng lỗi 213, giữ nguyên có chủ đích. **Số:** lỗi mới **213**, lỗi kế **214** (câu *"lỗi kế 213"* ở ⚠️ BƯỚC 328 ngay dưới hết đúng); mốc số test `docs/moc_so_test.json` 6968 (6950 của BƯỚC 331 + 18). **Quy tắc T7 đã trượt ở tuần 51** từ trước BƯỚC này; lô được làm trong tuần có chủ đích (QUYẾT ĐỊNH CỦA LEADER). **Chưa chạy năm cổng** (chờ leader báo máy rỗi và BƯỚC 327 · 328 vào `main`; `tests/test_soat_notebooklm.py::test_O_KHONG_BAT_BUOC_…` đỏ trên cây xếp chồng cho tới khi đó). Chi tiết, lệnh và đột biến: `docs/STATE.md` BƯỚC 330.

> 🧭 **19/12/2026 — BƯỚC 328: SOÁT ĐỊNH KỲ 22 (TRỄ MỘT NGÀY) + ĐO 27 LƯỢT ĐỌC 11, TRÊN CÂY HỢP NHẤT 329 · 326 · 327; KHÔNG SỬA FILE LUẬT.** Hạn lượt 22 là 18/12/2026, làm 19/12/2026. Hai pha: pha A trên `origin/main` `a16a01b`, pha B trên cây hợp nhất (`a16a01b` + BƯỚC 329 đã vào `main` `8e7b0fe` + BƯỚC 326 + BƯỚC 327, hai bước sau chưa vào `main` lúc viết). 133 lời khai phủ định còn sống mở lại và phán bằng lệnh chạy hôm nay: 71 THẬT · 12 SAI · 50 SAI MỘT PHẦN (128 lời khai cũ giữ hướng phán của lượt 21 trừ khối 🧭 BƯỚC 325 chuyển THẬT → SAI MỘT PHẦN; năm lời khai mới hoặc đổi chữ là ba khối 🧭 BƯỚC 326 · 327 · 329 và hai bullet *Lịch nghỉ 2027* mà BƯỚC 327 đã thêm ô 🔴); 27 câu ngoài tầm công cụ chính: 14 THẬT · 0 SAI · 8 SAI MỘT PHẦN · 5 KHÔNG KIỂM; `tools/kiem_duong_ngoai_repo.py` → 0 chết · 20 sử liệu · 71 còn. Phán từng mục ở `docs/soat-dinh-ky.json` (lượt 2026-12-19). **ĐO 27 lượt đọc 11:** băm sổ `8649121a934ae459` BẰNG băm lượt 8 (133 lệnh) → băm sổ không đổi → kết cục giữ nguyên (CHƯA ĐỦ). **Phát hiện đáng nhớ:** (1) `decisions` ngày 2026-11-10 có **0** hàng (hai ngày kề 09/11 và 11/11: 71 hàng mỗi ngày) — suy luận của BƯỚC 329 về phiên 10/11 được sổ xác nhận, và câu *"chưa ai đọc sổ"* của nó sai từ 04/12 (`docs/LO-TRINH.md` :91, BƯỚC 319); (2) hai ô ngoài repo đánh dấu ở skill (`.claude/skills/dow-theory-analysis/SKILL.md` :69 nhận 326; `.claude/skills/quy-trinh-lam-viec/references/soat-cheo-notebooklm.md` ba điều đo ở sổ tay 11/12); (3) ba dòng `docs/TIEU-CHI-DOC-TRUOC.md` :5342 · :5385 · :5445 KHÔNG sửa — đúng lúc ký 27/11/2026, hết đúng khi BƯỚC 327 vào `main` (file luật; quyết định của leader). **Chờ người dùng (không ai quyết thay):** (a) hai bản nháp sửa `CLAUDE.md` đặt ở `../vibe_logs_328/cho_nguoi_dung/` — bản 1 (ghi chú tác vụ 15:40: *"…thì chỉ còn cron cho tới khi máy bật lại (tác vụ chạy bù)"*, nhường chỗ bằng chuyển một mệnh đề lịch sử 135 ký tự) và bản 2 (dòng *Thang đúng từ BƯỚC 143* của `CLAUDE.md` nói *tra sàn theo MÃ*, hết đúng khi BƯỚC 326 vào `main`: *tra sàn theo MÃ và NGÀY*); cả hai chạm file luật nên cần người dùng duyệt chữ và sổ tay thật; (b) ĐO 27: tiếp tục kéo Sheets mỗi tuần khi sổ không đổi (mới đóng lệnh cuối 04/11, mở lệnh cuối 27/10; ước lượng ~325 ngày tới ≥ 30 lệnh có lịch, tức ~11/2027, và vẫn cần ≥ 3 DƯƠNG THẬT) hay chỉ đọc khi băm đổi (`../vibe_logs_328/cho_nguoi_dung/03_DO27_nhip_doc_va_cau_hoi.md`); đề xuất giữ hàng tuần vì biết băm đổi hay chưa cũng cần một lượt kéo. **Đừng:** đọc *"băm sổ không đổi"* là *"ĐO 27 xong"*; đọc 14 THẬT / 27 câu ngoài tầm là *"STATE sạch"*. **Việc kế (leader):** soát PR `soat/soat-22-328` (không merge trong phiên con; hợp nhất `origin/main` vào nhánh sau khi #372 và BƯỚC 327 vào `main`, chạy lại `tools/soat_loi_khai_cu.py`, năm cổng và `tools/buoc_cham_luat.py 328` rồi mới merge); lượt soát 23 vào 26/12/2026. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 328.

> ⚠️ **19/12/2026 (BƯỚC 328, soát 22): các câu sau của các khối 🧭 BƯỚC 325 · 327 · 329 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Khối 🧭 BƯỚC 325: *"Lịch nghỉ 2027 … CHƯA thấy thông báo"* là kết quả của lượt TÌM sáng 11/12 (HOSE đăng thông báo lúc 16:39:48 cùng ngày theo BƯỚC 327); *"Việc kế: soát 22 vào 18/12"* làm ngày 19/12 (trễ một ngày); *"Lỗi kế 212"* hết đúng — 212 là lỗi của BƯỚC 329, lỗi kế **213**. (2) Khối 🧭 BƯỚC 329: *"Việc quyết định của phiên 10/11 chưa được ghi vào sổ là SUY LUẬN, không ai đọc sổ"* — vế *"không ai đọc sổ"* hết đúng: `docs/LO-TRINH.md` :91 (BƯỚC 319, 04/12) đã nêu *"sổ thật không có dòng `decisions` nào cho phiên 10/11"* và lượt đọc ĐO 27 ngày 19/12 đếm 0 hàng cho 2026-11-10; *"Việc kế (leader): soát PR `chuong/bao-quet-qua-nua-dem-329`"* đã làm (#371 vào `main` `8e7b0fe`). (3) Khối 🧭 BƯỚC 327: *"Việc kế (1): lượt soát 22 quyết có đánh dấu `docs/TIEU-CHI-DOC-TRUOC.md` :5342 · :5385 · :5445"* — quyết ở lượt 22: KHÔNG sửa (file luật; ba dòng đúng lúc ký); *"đang xếp chồng trên nhánh BƯỚC 326 (PR #372)"* hết đúng khi #372 vào `main` (lúc viết còn mở). (4) Câu *"lượt soát 22 · 18/12"* ở mục *Việc kế* cuối phần này (dòng `Lượt 22`) đã được đánh dấu ✅ tại chỗ.

> 🧭 **19/12/2026 — BƯỚC 331: `kiem-dinh.yml` CHIA BA JOB — `bo-test` VÀ `cong-con-lai` CHẠY CÙNG LÚC, `kiem-dinh` LÀ JOB TỔNG HỢP CUỐI.** Đo `gh run view 50481289304 --json jobs`: cả hàng rào một job 2.208 giây (36,8 phút, trần 45), trong đó "Bộ test" 1.372 giây và "chạy MỘT MÌNH" 786 giây, mọi bước khác dưới 50 giây. Ruleset của `main` KHÔNG đổi: check bắt buộc vẫn là `kiem-dinh`, nên job cuối giữ đúng tên, có `if: always()` (job bị BỎ QUA tính là ĐÃ QUA — không có nó thì một job con đỏ làm check xanh giả) và chỉ xanh khi cả hai job con đúng `success`. **Một lượt đỏ hiện thêm dòng `kiem-dinh` đỏ; đọc job con để biết cổng nào.** `gh pr checks` đọc HẾT: mỗi PR vẫn hai dòng `kiem-dinh` (push · pull_request), nay thêm các dòng `bo-test` và `cong-con-lai`. **23,5–24 phút là ƯỚC LƯỢNG** (cộng số bước); số thật đọc từ lượt CI của PR này — `docs/STATE.md` BƯỚC 331. Gác: `tests/test_kiem_dinh_chay_song_song.py` (chạy thật đoạn lệnh của job cuối bằng `bash -e` với `success` · `failure` · `cancelled` · `skipped`). Nhánh `ci/chay-song-song-331` xếp chồng trên `san/hnx-sang-hose-326` (PR #372); PR mở với đích `main`, diff hiện cả commit của #372 tới khi nó merge. ⚠️ **Đếm SÁU dòng xanh (2 lượt × 3 job) trước khi hợp nhất** (`gh pr checks <số>`): dòng `kiem-dinh` của một lượt chỉ hiện khi hai job con của lượt ấy xong, nên PR có thể hiện hợp nhất được (`UNSTABLE`) khi mới xong MỘT lượt (thấy ở PR #373, 19/12/2026 19:50).

> 🧭 **19/12/2026 — BƯỚC 327: `lich_giao_dich.NGAY_NGHI` NHẬN LỊCH NGHỈ 2027 CỦA SỞ (13 NGÀY), `PHU_TOI` → 2027-12-31; NGÀY PHÁN QUYẾT ĐẦU CỦA UV-001 05/11/2027 → 08/11/2027, VẪN LÀ ƯỚC LƯỢNG.** Nguồn: HOSE đăng 11/12/2026 16:39:48 *"Thông báo về việc công bố lịch nghỉ giao dịch trong năm 2027"* (https://www.hsx.vn/vi/lich-giao-dich, tệp `20261211 - HOSE - Thong bao thi truong ve lich nghi giao dich nam 2027.pdf`), leader đọc bằng trình duyệt 19/12/2026. **Chưa đọc thông báo gốc của HNX và VSDC**; chưa có nến 2027 nào để đối chiếu; Sở có thể thêm ngày nghỉ (như 24/11/2026, BƯỚC 298). 13 ngày: 01/01 · 04–05 và 08–10/02 (Tết Âm lịch) · 16/04 · 30/04 · 03/05 · 27/07 · 02–03/09 · 24/11; 2027 có 261 − 13 = **248 phiên** (lệnh: `./.venv/Scripts/python.exe -c "import lich_giao_dich as l; print(len(l.cac_phien('2027-01-01','2027-12-31')))"`). Bảng này nằm trên **đường lệnh** (`market_filter.is_vni_bullish` → `_tre_phien` → `CacheQuaHanError`, ô C1), không chỉ trên màn hình và chuông; từ 2027 số phiên trễ sau kỳ nghỉ chỉ nhỏ đi nên cổng không dừng oan một lượt quét sau Tết, và nguồn chết thật vẫn nổ (hai gác ở `tests/test_market_filter.py`). Ngày phán quyết (`docs/LO-TRINH.md`): phiên thứ 210 của 2027 = **08/11/2027, thứ Hai** (`./.venv/Scripts/python.exe -c "import lich_giao_dich as l, cham_bong as cb; n = cb.MOC_DOC + cb.NHIP + 1 - len(l.cac_phien('2026-10-01','2026-12-31')); p = l.cac_phien('2026-12-31','2027-12-31'); print(p[n-1])"` → `2027-11-08`); câu cũ (05/11/2027) giữ nguyên và đánh dấu HẾT ĐÚNG 19/12/2026. Sổ tay hỏi thật (`docs/soat-notebooklm.json` mục `BƯỚC 327`): ba chỗ hết đúng, hai đã xử lý (`docs/thiet-ke-c4-thi-truong-gia.md` :65 đánh dấu; HANDOFF :687 và :688 đóng), một **không sửa**: `docs/TIEU-CHI-DOC-TRUOC.md` ĐO 39 :5342 · :5385 · :5445 *"đúng lúc ký (27/11/2026), không sửa"*. **Thay thế các vế cũ:** khối 🧭 BƯỚC 298 (:405) ghi *05/11/2027* và khối :801 ghi *"ƯỚC LƯỢNG vì lịch nghỉ 2027 chưa công bố"* đều là câu có ngày của lúc ấy; câu cũ giữ nguyên. Quyết định ghi **QUYẾT ĐỊNH CỦA LEADER** theo ủy quyền 22/11/2026 (không phải của người dùng). `Mốc:` quy-trinh. Số BƯỚC 316 để trống. Đang xếp chồng trên nhánh BƯỚC 326 (PR #372): năm cổng, đẩy và PR chỉ sau khi 326 vào `main`. **Việc kế:** (1) lượt soát 22 quyết có đánh dấu `docs/TIEU-CHI-DOC-TRUOC.md` :5342 · :5385 · :5445 hay không; (2) khi nến 2027 đầu tiên về, so lịch với nến như BƯỚC 298 đã làm; (3) đọc thông báo gốc HNX và VSDC khi có thể; (4) phán quyết UV-001 vẫn chờ phiên 08/11/2027 (ƯỚC LƯỢNG).

> ⚠️ **19/12/2026 (BƯỚC 327): các câu *"ƯỚC LƯỢNG vì lịch nghỉ 2027 chưa công bố"* (khối :801), *"05/11/2027"* (khối 🧭 BƯỚC 298, :405) hết đúng theo thời gian**: lịch nghỉ 2027 của HOSE đã vào `lich_giao_dich` (13 ngày) và ngày phán quyết là 08/11/2027; câu cũ giữ nguyên.

> 🧭 **19/12/2026 — BƯỚC 326: SÀN GIAO DỊCH TRA THEO NGÀY — HUT · MBS · PVS · SHS TỪ HNX SANG HOSE NGÀY 28/12/2026.** Người dùng 05/12/2026: *"Chờ tới 18/12, rồi theo luật HoSE chuẩn (Recommended)"*; HOSE đã công bố (11/12/2026, Thông tư 139/2025/TT-BTC): phiên HOSE đầu 28/12, phiên HNX cuối 23/12, không giao dịch 24 và 25/12; giá tham chiếu phiên đầu = đóng cửa HNX cuối; giờ, loại lệnh, biên độ ±7% và bước giá như HOSE; chỉ cổ phiếu niêm yết HNX chuyển (ACV · MSR · OIL ở UPCoM). **Đã làm:** `san_giao_dich.CHUYEN_SAN` (bảng có ngày) và `tra_san(ma, ngay)` · `san_cua(ma, ngay)` — `ngay` BẮT BUỘC, không mặc định, ngày không đọc được thì NỔ; mọi nơi gọi sản xuất truyền ngày của nến/phiên đang xử lý (bảng nơi gọi ở `docs/STATE.md` BƯỚC 326); gác AST + 73 đột biến, 73 đỏ; phát lại sáu mã trên cache giá (dừng 21/10/2026) ở `a16a01b` và ở nhánh cho CÙNG sha256 `183fbec08c0eb7cc3595f157d38ced2497adf6c3dc25f73cfde76ca58503b420`; mô phỏng 23 → 24 → 25 → 28/12 qua hàm thật của `run_daily`: 24 và 25/12 không quyết định thứ hai, không báo động giả, 67 mã còn lại chạy như thường; lệnh từ tín hiệu 23/12 khớp ở 28/12 theo bước giá HOSE, vị thế mở bên HNX giữ cắt lỗ/chốt lời và không bị đọc thành sự kiện quyền; lệnh lớn nhất 85.034 cổ phiếu (17,0% trần 500.000; chạm trần chỉ ở giá 667đ). Việc treo "HNX → HOSE" của khối 🧭 BƯỚC 298 (*Khác loại, KHÔNG làm gì trong mã*) ĐÓNG ở đây; `docs/QUYET-DINH-CHO.md` không có mục nào về chuyển sàn nên không đổi (QUYẾT ĐỊNH CỦA LEADER, ủy quyền 22/11/2026). **Chưa đo / rủi ro (đừng nói là đã đúng):** (1) khối lượng có liền mạch qua ngày chuyển không; (2) ba điểm cuối giá công khai có còn phục vụ ĐỦ lịch sử trước 28/12 dưới cùng mã không; (3) `market_filter.ghi_nhan_lich_phien` lấy lịch phiên từ mã tải ĐẦU TIÊN được — nếu BSR và PVD cùng tải hỏng thì lịch đến từ PVS (không có nến 24 và 25/12); (4) dụng cụ/ô app phân loại cả cửa sổ bằng MỘT sàn (`kiem_co_so_cache`, `mo_ta_cau_truc_gia`, `do_dow_cau_truc`, ô Dow) sẽ đọc nến HNX cũ bằng biên độ HOSE khi cache vắt qua 28/12; (5) `tools/kiem_san_giao_dich.py` cần `vnstock` (đã khai tử) nên chưa chạy thật. **Việc kế — PHÉP KIỂM 28–29/12/2026 (chỉ-đọc, mạng công khai; đừng chạy `run_daily` thật để kiểm):** (a) NGÀY 24/12 hoặc 26/12, trước phiên đầu ở HOSE, chụp: `./.venv/Scripts/python.exe tools/kiem_chuyen_san_28_12.py --chup ../vibe_logs_<số>/truoc_chuyen_san.json` (ghi nguồn, số nến, nến cuối, đóng cửa 23/12 và đóng cửa + khối lượng từng nến ≤ 23/12 của HUT · MBS · PVS · SHS); (b) SAU phiên 28/12 và lại sau phiên 29/12: `./.venv/Scripts/python.exe tools/kiem_chuyen_san_28_12.py --so ../vibe_logs_<số>/truoc_chuyen_san.json`; mã thoát 0 đạt · 1 lệch (mất nến cũ, đóng cửa 23/12 đổi, khối lượng đổi, nguồn đổi, thiếu nến 28/12) · 2 chưa kiểm được; (c) xem tay thêm ba thứ: `./.venv/Scripts/python.exe tools/doc_so_that.py` (lệnh của bốn mã: `exchange` HNX ở lệnh đặt ≤ 23/12, HOSE ở lệnh đặt từ 28/12; lệnh PVS/HUT/MBS/SHS mở mang sang không bị đóng oan); lượt quét 28/12 của `quet-so-lenh.yml` có `quet_duoc` đủ (không báo `canh_bao_nguon`); và rủi ro 3: đọc log lượt quét 28/12 xem BSR hoặc PVD có tải được không (cả hai hỏng thì lịch phiên lấy từ PVS, thiếu 24 và 25/12). Lệch ở (b) thì DỪNG, không sửa mã theo cảm tính, báo leader. Hạn: 28/12/2026 (sáng, sau 15:30 ICT là nến 28/12 đã đóng) và 29/12/2026. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 326. Lỗi kế 213.

> ⚠️ **19/12/2026 (BƯỚC 326): câu ở khối 🧭 BƯỚC 298 bên dưới — *"Khác loại, KHÔNG làm gì trong mã: chuyển HNX → HOSE … 4/71 mã … sẽ không có nến 24 và 25/12 dù thị trường mở — đừng để lượt quét hay chuông đọc đó là nguồn hỏng"* — hết đúng về vế *"không làm gì trong mã"*: mã đã đổi (tra sàn theo ngày, `san_giao_dich.CHUYEN_SAN`) và đã mô phỏng 24 và 25/12; vế *"đừng để … đọc đó là nguồn hỏng"* vẫn đúng và nay có gác (`tests/test_san_giao_dich_theo_ngay.py`). Câu cũ giữ nguyên.**

> 🧭 **19/12/2026 — BƯỚC 329: CHUÔNG BÁO QUÉT KHÔNG HỎI VỀ MỘT PHIÊN CHƯA MỞ VÀ GHI CÔNG LƯỢT QUÉT THEO GIỜ NẾN ĐÓNG (`tools/chuong_bao_quet.py`).** Ca thật: lượt `48437386938` của `chuong-bao-quet.yml` (cron 09:23 UTC của 09/12) tạo lúc 2026-12-10T00:10:59Z nên soát 10/12, phiên chưa mở, và làm đỏ lượt chạy. Sửa hai chỗ cùng gốc: (1) ngày D chỉ bị hỏi khi `D 09:23 UTC` (`GIO_CHUONG_UTC`, gác khớp dòng cron của chuông) đã qua; `kiem_tra` nhận `datetime` có múi giờ và đồng hồ chỉ đọc ở `main`; (2) một lượt quét được ghi công cho ngày làm việc D mới nhất có `D 08:30 UTC ≤ lúc tạo` (`GIO_NEN_DONG_UTC` = giờ nến đóng 15:30 ICT, gác khớp `data_quality.GIO_NEN_DA_DONG`), vì 11/71 lượt `schedule` thành công gần nhất được tạo 00:00–07:59 UTC; **13/83 lượt thành công từ 05/11/2026 đổi ngày ghi công**. Không đổi `SO_NGAY_SOAT`, cron, hay thế nào là một lượt quét thành công. **Replay 60 lượt chuông thật:** bản cũ tái hiện đúng 60/60 kết luận thật; bản mới lật bốn lượt (12/10 và hai lượt 28–29/09 đỏ → xanh; **11/12 xanh → đỏ**) và đổi nhãn ngày hai lượt. Lượt 11/12 đỏ vì phiên 10/11 chỉ có hai lượt quét sau giờ đóng, cả hai `failure` ở bước cài thư viện (`No matching distribution found for vnstock==4.0.9`; hãng gỡ `vnstock` ngày 10/11, BƯỚC 267 sửa 11/11), còn lượt xanh cũ là một lượt chạy tay TRƯỚC giờ đóng; **luật mới làm chuông CHẶT HƠN cho ngày mà lượt thành công duy nhất được tạo trước 08:30 UTC.** Việc quyết định của phiên 10/11 chưa được ghi vào sổ là SUY LUẬN, không ai đọc sổ. `chuong_nguon_dung` đã chứng minh KHÔNG sai (ngưỡng 2 phiên chừa phiên chưa đóng) nên không sửa; `canh_cong_c5`, `chuong_bai_hoc`, `soat_tuan` chỉ báo cáo (`docs/STATE.md` BƯỚC 329 có `file:line`). **Thứ tự hợp nhất có chủ ý: 329 trước 326 · 327 · 328, số BƯỚC giữ như đã cấp**; lỗi mới **212** thuộc BƯỚC này nên câu *Lỗi kế 212* ở khối 🧭 BƯỚC 325 ngay dưới hết đúng, lỗi kế nay **213**. Có sẵn, không sửa: `tests/test_chuong_bai_hoc.py` lỗi thu thập (vòng nhập `hau_kiem_loi`) khi chạy chung với một số file khác, cũng trên `origin/main` `a16a01b` sạch (lệnh ở STATE). **Đừng:** đọc "chuông không còn đỏ oan" là đã đủ (lượt chuông trễ hơn 24 giờ hay hai chuông kia chưa đo). **Việc kế (leader):** soát PR `chuong/bao-quet-qua-nua-dem-329` (không merge trong phiên con); các BƯỚC 326–328 hợp nhất `origin/main` vào nhánh trước khi viết sổ chung; đọc `docs/STATE.md` BƯỚC 329 nếu muốn kiểm phiên 10/11 bằng `tools/doc_so_that.py`. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 329.

> 🧭 **11/12/2026 — BƯỚC 325: soát định kỳ 21 (trễ một ngày) + ĐO 27 lượt đọc 10 + lô sửa file luật (T2 · Q13 · ghi chú tác vụ 15:40).** 127 lời khai mở lại và phán bằng lệnh chạy hôm nay: 68 THẬT · 12 SAI · 47 SAI MỘT PHẦN (119 lời khai cũ giữ hướng phán của lượt 20, trừ khối 🧭 BƯỚC 315 chuyển THẬT → SAI MỘT PHẦN vì phần *Việc kế* của nó hết hạn; tám lời khai mới = tám khối 🧭 BƯỚC 317–324, cả tám SAI MỘT PHẦN vì *Việc kế* / *Chưa làm* của chúng hết đúng theo thời gian), cộng các dòng vừa viết ở lượt này (phán ở `docs/soat-dinh-ky.json`); 54 câu ngoài tầm công cụ chính: 36 THẬT · 0 SAI · 7 SAI MỘT PHẦN · 11 KHÔNG KIỂM. **Lô sửa file luật** (người dùng 11/12/2026, nguyên văn: *"Duyệt cả hai (Recommended)"* cho hai sửa ở `docs/LO-TRINH.md`, *"Duyệt, gộp vào 325 (Recommended)"* cho ghi chú ở `CLAUDE.md`, *"Chuyển ba câu (Recommended)"* cho chỗ chứa; sổ tay hỏi thật, trả lời ÂM): (1) dòng T2 của `docs/LO-TRINH.md` thêm một ô ⚠️ ghi quyết định 04/12/2026 *"Giữ luật, T2 ghi trượt (Recommended)"* và ba điều của nó (không đổi quy tắc đếm; #128 là một lần trượt vĩnh viễn; v1.0 nói thẳng T2 chưa đạt); (2) dòng *Ra khi* của giai đoạn B gạch *chờ người dùng* của Q13 và đánh dấu HẾT ĐÚNG 09/10/2026 (người dùng đã quyết *"đồng ý không tính"*); (3) `CLAUDE.md` mục *Quét tự động — Actions là nơi duy nhất* thêm một ô ghi tác vụ Windows `VibeStock_BamQuet_1540` BẤM `quet-so-lenh.yml` lúc 15:40 thứ Hai–Sáu (T1 phụ thuộc máy người dùng bật), kèm cron làm dự phòng; để khỏi vượt trần 26.000 ký tự, ba đoạn (hai đã HẾT ĐÚNG, một trùng `docs/lich-su/README.md`) chuyển nguyên văn sang `docs/lich-su/CLAUDE-md-2026-12-11.md` (25.999 → 25.996 ký tự). Hai đề xuất khác của báo cáo `don-ngu-canh` 08/12 (`.claude/skills/dow-theory-analysis/SKILL.md` :8 và `docs/LO-TRINH.md` :250) kiểm lại là báo nhầm: cả hai đã mang dấu HẾT ĐÚNG từ trước nên không sửa. **Phát hiện:** (a) `hau-kiem-loi.yml` từ #365 (04/12) tới 11/12: 19 lượt (14 `workflow_run` + 5 `schedule`), 19/19 `success`, 0 lần `429` trong log; (b) `docs/STATE.md` BƯỚC 324 viết *"cả 19 trích dẫn mang nhãn nguồn cũ"* nhưng chỉ 9/19 mang nhãn CŨ (8 `LO-TRINH.md @d61f874` + 1 `HANDOFF.md @eef5040`); (c) ảnh chụp của BƯỚC 323 chụp trước mục G nên còn in list Python ở dòng *"phiên bị LOẠI"*; (d) bảng dòng mã của STATE BƯỚC 322 trỏ `paper_runner.py:281-282` làm chỗ gọi `_analyze`, thật ra là :309; (e) `tools/so_ban_goi.py` nay LỆCH 46/79 (lượt 20: 44/79), `pyarrow` repo vẫn không nhập. **ĐO 27 lượt 10: CHƯA ĐỦ** — theo luật BƯỚC 303 (người dùng *"Sổ không đổi thì chỉ ghi băm (Recommended)"*) kéo sổ MỘT lần chỉ-đọc: 133 lệnh, băm `8649121a934ae459` BẰNG băm lượt 8, nên chỉ ghi MỘT dòng *"băm sổ không đổi → kết cục giữ nguyên"*. **Lịch nghỉ 2027:** tra 11/12/2026, CHƯA thấy thông báo của HOSE/HNX/VSDC (bullet riêng ở cuối mục này; không sửa `lich_giao_dich.py`). **Sổ tay:** hỏi thật một lượt (mục `BƯỚC 325` của `docs/soat-notebooklm.json`), trả lời ÂM; leader nạp lại năm nguồn ở `c1e67f6` và xoá bốn bản cũ (người dùng *"Xoá 4 bản cũ (Recommended)"*): 27 nguồn, 24 TƯƠI · 3 CŨ (`NGUYEN-TAC-DO-LUONG.md` · `thiet-ke-c4-thi-truong-gia.md` · `TIEU-CHI-DOC-TRUOC.md`, không liên quan câu hỏi). Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 325. **Việc kế:** lượt soát 22 và lượt đọc 11 vào 18/12/2026; leader mở BƯỚC riêng nếu thông báo lịch nghỉ 2027 xuất hiện (tra lại 17/12 và 24/12, hạn cứng 28/12). Lỗi kế 212.

> ⚠️ **11/12/2026 (BƯỚC 325, soát 21): các câu sau của các khối 🧭 BƯỚC 317 · 318 · 319 · 320 · 321 · 322 · 323 · 324 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Mọi *Việc kế (leader): soát PR* của các khối ấy đã làm: #362 `eef5040` (317) · #363 `d61f874` (318) · #364 `0a248ec` (319) · #365 `fe9314f` (320) · #366 `a46b581` (321) · #367 `e076f6e` (322) · #368 `b65a9bc` (323) · #369 `c1e67f6` (324); không còn PR mở. (2) Khối 317: *"`df34cf7` chưa là tổ tiên của `origin/main`"* — nay `git merge-base --is-ancestor` ra mã 0; *"sổ tay: ba nguồn CŨ chờ leader nạp lại"* — đã nạp; *"63 test"* là số lúc thu thập trước khi có mã, nay 64. (3) Khối 320: *"Chưa kiểm: `workflow_run` có kích thật không"* — có (14 lượt `workflow_run`, 19/19 lượt từ 04/12 `success`); *"một tuần sau đếm `429` trong log"* — làm, 0 lần; *"dòng trạng thái T2 vào lô sửa file luật sau"* — làm ở BƯỚC 325 (ô ⚠️ ở dòng T2). (4) Khối 322: *"BƯỚC 323 chạy song song, BƯỚC 322 gộp trước"* — đã xảy ra đúng thứ tự (#367 rồi #368). (5) Khối 324: *"BƯỚC 325 — sửa `CLAUDE.md` nếu người dùng duyệt câu chữ"* — người dùng duyệt và BƯỚC 325 làm; *"phiên 10/12 chưa có lượt lịch nào"* — nay có hai lượt lịch ngày 11/12 (08:51 và 10:19 ICT, cả hai `success`). (6) Khối 319 ở dưới: *"Hạn kế soát định kỳ (lượt 21): 10/12/2026, không đổi"* — làm ngày 11/12 (trễ một ngày); các vế khác đã có ô ⚠️ BƯỚC 324.

> 🧭 **11/12/2026 — BƯỚC 324: ĐO LẠI CHỈ-ĐỌC T1 VÀ T4 SAU PHIÊN 10/12 — CẢ HAI ĐẠT THEO CÁCH ĐẾM CỦA BƯỚC 319 (T1 20/20 PHIÊN SẠCH · T4 CẢ BA PHƯƠNG ÁN CÓ KTC); V1.0 CHƯA XONG.** Người dùng 07/12/2026: *"Chờ lịch (Recommended)"* (sau phiên 09/12 đo lại T4, sau phiên 10/12 xem T1); cách đếm 04/12/2026 giữ NGUYÊN, không đổi chữ nào. **Kết quả (đo 11/12/2026, lệnh và đầu ra thô ở `docs/STATE.md` BƯỚC 324):** T1 — 20 phiên gần nhất (12/11–10/12) **20/20 sạch**, chuỗi sạch 20; kèm: một lần đếm độc lập theo nến đóng 15:30 cho **19/20**, lệch ở đúng một lượt (dispatch 18/11 15:40:03, không dòng log, tính là tác vụ nhờ luật giờ người dùng ký; leader tìm trong mọi bản ghi phiên Claude Code ngày 18/11: 0 dòng, nên không phiên Claude nào bấm); kịch bản đếm của BƯỚC 319 bỏ sót năm dòng log dạng mới `lan=1` (11 thay vì 16), phân loại không đổi; tác vụ Windows được sửa 04/12 (thử lại + ghi log) NẰM TRONG cửa sổ nhưng không đổi số đếm; chuông đỏ 10/12 là lượt của `chuong-bao-quet.yml`, luật không tính; phiên 10/12 chưa có lượt lịch nào tới 08:20 ICT 11/12, nó sạch nhờ tác vụ; T1 vẫn phụ thuộc máy bật lúc 15:40. T4 — giá và quyết định tới 10/12 ở cả 71 mã: `PB-001` n=53 [−0,061 ; +0,067] · `PB-002` n=53 [−0,068 ; +0,026] · `PB-003` n=41 [−0,035 ; +0,000], không nhãn *"mẫu quá ngắn"*; KTC của hai phương án đầu CHỨA 0 và cận trên `PB-003` chạm 0: đạt tiêu chí *"kèm khoảng tin cậy"*, KHÔNG là lợi thế; cả ba thăm dò, `PB-001` trùng đường thật. **Chưa đạt/chưa đo (đọc từ `docs/LO-TRINH.md`):** T2 CHƯA ĐẠT (04/12, không đo lại), T5 KHÔNG ĐẠT, T7 chưa có dòng đo; T6 ✅ chỉ trong thị trường giả. **Sổ tay:** hỏi thật một lượt (mục `BƯỚC 324` của `docs/soat-notebooklm.json`): hai phát hiện — hàng C1 "15 phiên" SAI trên cây hiện tại (đã có dấu, sổ tay đọc bản `@d61f874`), `CLAUDE.md` mục "Quét tự động — Actions là nơi duy nhất" THẬT là thiếu việc tác vụ `VibeStock_BamQuet_1540` bấm lượt 15:40. **Đừng:** đọc "T1/T4 đạt" là "v1.0 xong" hay "agent có lợi thế"; sửa `CLAUDE.md` ở BƯỚC này (không làm). **Việc kế (leader):** soát PR `t1-t4/do-lai-324`; năm cổng chạy SAU khi BƯỚC 323 vào `main`; BƯỚC 325 — sửa `CLAUDE.md` nếu người dùng duyệt câu chữ. Lỗi kế 212 (không mở lỗi: kịch bản 319 đúng với log lúc viết). Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 324.

> 🧭 **08/12/2026 — BƯỚC 322: KHOÁ `_ANALYZE_CACHE` MANG NỘI DUNG GIÁ (`paper_runner._khoa_phan_tich`): HAI CHUỖI GIÁ KHÁC NHAU CÙNG MÃ · ĐỘ DÀI · NGÀY CUỐI KHÔNG CÒN CHUNG KẾT QUẢ; ĐÃ ĐO ĐIỂM GHI NHỚ 47, TÍNH THẬT 61 (ACB, nến cũ nhân 0,90).** Người dùng 08/12/2026: *"dư token quá nhiều, còn việc gì làm được thì làm luôn đi. Bạn tự trả lời rồi làm luôn theo đề xuất của bạn"*. **Nói thẳng:** đường THẬT (`run_daily`) KHÔNG chịu va chạm này hôm nay (một tiến trình quét, mỗi mã một lần): rủi ro ở đó là TIỀM ẨN; người chạm thật là thị trường giả C4 (tránh bằng xoá cache thủ công) — sân đấu C1 không gọi `_analyze`. **Làm gì:** khoá = bốn phần cũ + `exchange` + băm blake2b toàn bảng giá (kèm tên cột) + cờ `paper_trading.DUNG_MUC_FIBONACCI` (đọc lúc gọi); chi phí 0,413 ms một lần, khoảng 4,7–4,9% của một lần chấm trượt cache (8,36–8,81 ms lúc máy yên); gác `tests/test_khoa_bo_nho_phan_tich.py` (11 test, 8 đỏ trên khoá cũ), 14 đột biến → 12 đỏ + 2 sống sót tương đương (bỏ độ dài, bỏ ngày cuối: băm đã chứa); test va chạm cũ của BƯỚC 292 đổi thành test không-va-chạm. **Kết quả không đổi khi không va chạm** (cùng lệnh trên `main` và nhánh): phát lại C4 8 mã (4.840 lần chấm) giống từng byte; P2 `15 15 0 9 524 0`; ba mã × 100 phiên cùng băm. **Chưa kiểm:** lượt C4 đầy đủ 60 mã × 594 phiên; chi phí khoá trên máy bận; cột không băm được. **Không làm:** gỡ `_xoa_cache_phan_tich()` ở dụng cụ C4 (BƯỚC khác). **Việc kế (leader):** soát PR `san-pham/khoa-bo-nho-phan-tich-322`; BƯỚC 323 chạy song song (tab sân đấu), BƯỚC 322 gộp trước. Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 322.

> 🧭 **08/12/2026 — BƯỚC 323: TAB "🏟️ SÂN ĐẤU" DỄ ĐỌC — NHÃN VÀ GHI CHÚ CÓ DẤU, ĐƯỜNG THẬT VẼ SAU CÙNG KÈM CÂU "TRÙNG" TÍNH TỪ SỐ VẼ RA; CHỈ LỚP HIỂN THỊ, KHÔNG ĐỔI MỘT CON SỐ.** Người dùng 08/12/2026, `/grilling`: *"dư token quá nhiều, còn việc gì làm được thì làm luôn đi. Bạn tự trả lời rồi làm luôn theo đề xuất của bạn"*; **QUYẾT ĐỊNH CỦA LEADER** theo ủy quyền 22/11/2026 (mười câu, đồng ý cả mười). **Làm gì:** hàng "duong that phat lai" nay hiện "Đường thật phát lại" (bản chuẩn `tools/san_dau.py` vẫn in ASCII vì test đọc); ba ghi chú và hai thông báo lỗi của `bang_cho_app` có dấu; cột "Nhãn dữ liệu (lệnh)" hiện "đã nhìn / chưa nhìn / tiến về trước / mô phỏng" thay cho mã; ghi chú B6 không còn in dict Python. **Đường thật nhìn thấy được:** `duong_von` đặt đường thật SAU CÙNG, `st.line_chart` nhận màu theo thứ tự cột (đường thật cam), và dưới đồ thị có MỘT câu "PB-xxx trùng đường thật phát lại trong cửa sổ này…" khi và chỉ khi đường vốn cộng dồn ĐÃ VẼ của phương án bằng đường thật ở mọi ngày phương án có số, sai số `san_dau.SAI_SO_TRUNG` = 1e-9; liệt kê mọi phương án trùng, không in khi không có. **Gác:** `tests/test_san_dau_tab.py` 19 → 29 test; trên mã cũ 11 đỏ (lúc mở PR; test thứ 29, về dòng "phiên bị LOẠI", đỏ riêng); đột biến 21/21 đỏ. Dòng "N phiên bị LOẠI …" nối các ngày bằng ", " thay vì in list Python. **Ảnh chụp là BẢN DỰNG TỪ FIXTURE của test, KHÔNG phải tab sống** (`../vibe_logs_323/tab_san_dau_fixture.png`, Streamlit riêng cổng 8623, đã dừng; đường thật cam nằm trên `PB-003` và câu "trùng" hiện đúng). **Để lại:** `ValueError` ASCII ở đường lỗi (`tools/san_dau.py:296,307`), dấu chấm thập phân. **Chưa kiểm:** tab SỐNG và nền sáng. **Việc kế (leader):** soát PR; sau merge xem tab sống ở `http://localhost:8511/` (bấm "Tải giá và phát lại sân đấu"): câu "trùng" có hiện cho `PB-001` không (LO-TRINH T4 ghi `PB-001` trùng đường thật ở lượt đo 04/12/2026), đường cam có thấy không. Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 323.

> 🧭 **07/12/2026 — BƯỚC 321: CỔNG 4 ĐÁNG TIN LẠI — `tests/test_ho_so_dem.py` 122,6 → 17,2 GIÂY VÀ `tests/test_mo_ta_dow_hai_chi_so.py` 133,7 → 57,8 GIÂY (MỘT MÌNH), CHỈ SỬA TEST; `tests/test_soat_notebooklm.py` ĐÃ NHANH TỪ BƯỚC 312 (12 GIÂY, KHÔNG ĐỤNG).** Người dùng 04/12/2026 *"Dừng hôm nay, thứ Hai làm (Recommended)"* · 07/12/2026 *"Gộp vào 321 (Recommended)"* · *"Chỉ làm nhanh/tách file (Recommended)"* (giữ trần 300 giây một file, giữ mọi kiểm và mọi đầu vào). **Vì sao chậm:** `test_ho_so_dem` dựng cả bốn chỉ mục từ đầu 75 lần (một test 110,8 giây); `test_mo_ta_dow_hai_chi_so` chạy lại phần 1 (`doc_cau_truc`, O(n²)) ở ~40 test trên cùng ba bảng. **Làm gì:** bản nhớ CHỈ trong test; `test_ho_so_dem` thêm chốt ĐẾM lượt dựng (một lần mỗi lượt `dung_dem=False`, không lần nào ở phía `dung_dem=True`) và file đệm giống từng byte; `test_mo_ta_dow_hai_chi_so` nhớ phần 1 theo nội dung bảng và dấu vết mã, trả bản chép sâu, kèm 3 test canh chính bản nhớ (220 → 223; mốc cổng 5 6753). **Đột biến:** đỏ cả trên test cũ lẫn mới ở H1, H2 (`ho_so`) và D1–D6 (`mo_ta_dow`); H4, H5 SỐNG trên test chính cũ và nay ĐỎ; bốn đột biến chính bản nhớ đều đỏ (MM3 sống ở bản đầu, đã bịt). **Số đo (máy yên, tải CPU 6–20%):** cổng 4 đủ 258 s → 218 s; khi 12 file chạy cùng lúc `test_ho_so_dem` 196 s → dưới 39 s, `test_mo_ta_dow_hai_chi_so` 174 s → 91 s; KHÔNG file nào khác gần trần (chậm nhất 111 s). **Chưa tới đích:** `test_mo_ta_dow_hai_chi_so` qua cổng 4 một mình là 75 giây, chưa ≤ 60; đường còn lại là sửa mã sản xuất `cau_truc_gia.chuan_bi_nen` (KHÔNG làm, chờ leader); lượt đỏ 720–767 s ngày 04/12 chưa tái hiện, nên biên trên máy BẬN chưa đo. **Việc kế (leader):** soát PR; quyết định có sửa `chuan_bi_nen` không và có đo cổng 4 khi máy bận không. Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 321.

> 🧭 **04/12/2026 — BƯỚC 320: `hau-kiem-loi.yml` CHẠY NGAY SAU MỖI LƯỢT QUÉT THÀNH CÔNG (`workflow_run`, khuôn `gui-ban-tin-telegram.yml`), CRON `17 11` GIỮ LÀM DỰ PHÒNG; GÁC `tests/test_hau_kiem_sau_quet.py`; T2 VẪN GHI TRƯỢT.** Người dùng 04/12/2026: *"Hậu kiểm chạy ngay sau quét (Recommended)"* · *"Giữ luật, T2 ghi trượt (Recommended)"* (cách đếm KHÔNG đổi; #128 là lần trượt vĩnh viễn; v1.0 nói thẳng T2 chưa đạt, như T5) · *"Thêm thử lại và ghi log (Recommended)"* (tác vụ Windows `VibeStock_BamQuet_1540`, sửa NGOÀI repo, chạy thử 04/12 14:16 kết quả 0). **Làm gì:** workflow thêm `workflow_run` (`workflows: ["Quét sổ lệnh"]`, `types: [completed]`, `branches: [main]`) và `if` chỉ chạy khi lượt quét `success`; cron, `workflow_dispatch`, `concurrency` giữ nguyên; file test mới 7 test, 12 đột biến đều đỏ đúng khẳng định (5 đỏ trên workflow chưa sửa). **Hạn mức Gemini 20 request/ngày/model:** lượt không có lệnh mới KHÔNG gọi mô hình; chỉ chạm trần khi có ≥ 5 lệnh liên tục hỏng lỗi tạm (503/504 không ghi dòng nên thử lại ở mọi lượt; ƯỚC LƯỢNG từ mã); chạm trần thì 429 dừng lượt, thoát 0; KHÔNG thêm chốt trong mã (QUYẾT ĐỊNH CỦA LEADER). **Chưa kiểm:** `workflow_run` có kích thật không (GitHub chỉ đọc từ nhánh mặc định, nên chỉ kiểm được SAU merge); 503 có tính vào hạn mức không. **Việc kế (leader):** sau lượt quét thành công kế tiếp, `gh run list --workflow hau-kiem-loi.yml --event workflow_run --limit 5 --json databaseId,event,createdAt,conclusion`; một tuần sau đếm `429` trong log các lượt; dòng trạng thái T2 ở `docs/LO-TRINH.md` vào lô sửa file luật sau. Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 320.

> ⚠️ **11/12/2026 (BƯỚC 324): các câu của khối 🧭 BƯỚC 319 ngay dưới hết đúng theo thời gian** — *"T1 … 17/20 sạch"*, *"còn thiếu 5 phiên sạch"*, *"`PB-003` mẫu quá ngắn (n=36 < 40)"* và *"4 phiên nữa, đo lại sau phiên 09/12/2026"*: T1 nay 20/20 và T4 có KTC của cả ba (khối 🧭 BƯỚC 324 ở đầu mục này); câu cũ giữ nguyên.

> 🧭 **04/12/2026 — BƯỚC 319: NGHIỆM THU CHỈ-ĐỌC T1 · T2 · T4 CỦA ĐÍCH 1 — CẢ BA CHƯA ĐẠT; DÒNG TRẠNG THÁI Ở `docs/LO-TRINH.md`, KHÔNG ĐỔI MÃ, NGƯỠNG HAY VĂN BẢN KÝ.** Người dùng 04/12/2026: *"Đo nghiệm thu T1 T2 T4 (Recommended)"*; cách đếm: T1 *"20 phiên gần nhất, chặt (Recommended)"* rồi *"Tác vụ 15:40 là tự động (Recommended)"*, T2 *"Như chuông, thêm giờ ghi (Recommended)"*, T4 *"Tính 3 thăm dò, đòi KTC thật (Recommended)"*. **Kết quả (đo 04/12/2026, lệnh và đầu ra thô ở `docs/STATE.md` BƯỚC 319):** T1 — 20 phiên gần nhất (05/11–03/12) **17/20 sạch**, chuỗi sạch hiện tại 15; ba phiên dừng 09/11 · 10/11 · 11/11; sạch phụ thuộc tác vụ Windows `VibeStock_BamQuet_1540` (16/11 và 30/11 chỉ có lượt của tác vụ); còn thiếu 5 phiên sạch (ƯỚC LƯỢNG: hết phiên 10/12/2026 nếu không có lượt bấm tay hay lượt hỏng). T2 — 6 lệnh đóng từ 26/10, **5 đạt, 1 trượt** (#128 TCB: dòng `DAT` ghi trễ 28 phút so với hạn, do giờ chạy của lượt `hau-kiem-loi.yml`). T4 — `PB-001` và `PB-002` có KTC thật, `PB-003` *"mẫu quá ngắn (n=36 < 40)"* (ƯỚC LƯỢNG: 4 phiên nữa, đo lại sau phiên 09/12/2026); cả ba là thăm dò và `PB-001` trùng đường thật phát lại. **Sổ tay:** hỏi thật một lượt (mục `BƯỚC 319` của `docs/soat-notebooklm.json`). **Đừng:** đọc ba dòng ấy là "v1.0 sẽ đạt" — BƯỚC chưa đo điều đó. **Chưa làm:** PR chờ leader soát (không tự merge). Hạn kế soát định kỳ (lượt 21): 10/12/2026, không đổi.

> 🧭 **04/12/2026 — BƯỚC 318: LÔ SỬA FILE LUẬT — T5 "KHÔNG ĐẠT" VÀ C3 LÁT 1 Ở `docs/LO-TRINH.md`, CỬA THOÁT CHO CON TRỎ CHẾT Ở `NGUYEN-TAC-DO-LUONG.md`, CHÍN DÒNG HẾT ĐÚNG CỦA `docs/TIEU-CHI-DOC-TRUOC.md` ĐÁNH DẤU NGÀY (KHÔNG ĐỔI CHỮ ĐÃ KÝ, KHÔNG ĐỔI NGƯỠNG).** Người dùng 04/12/2026: *"Lô sửa file luật (Recommended)"*. **Làm gì:** `docs/LO-TRINH.md` T5 và C3 thêm câu `⚠️ Trạng thái` (T5 tháng 12/2026 KHÔNG ĐẠT theo BƯỚC 317 · ĐO 40; Lát 2–3 dừng tới giai đoạn D, từ 01/03/2027); `NGUYEN-TAC-DO-LUONG.md` :218 mang `<!-- duong-da-chet: … -->` và một khối `⚠️ SAI MỘT PHẦN` cho câu *"Bản báo cáo vẫn còn, NGOÀI repo"* (`tools/kiem_duong_ngoai_repo.py` → `0 chết · 20 sử liệu · 71 còn`); chín dòng TIEU-CHI: bảy dòng ĐO 39 có ⚠️ tại chỗ, hai dòng ĐO 38 nằm trong MỘT bảng ở phần mở đầu tệp vì băm thân ĐO 37 và ĐO 38 nằm ở bản ghi lượt chạy (băm ĐO 37 · 38 · 40 không đổi; mọi số kèm lệnh ở STATE BƯỚC 318); `docs/thiet-ke-c4-thi-truong-gia.md` :710 một dấu ⚠️. **Phát hiện:** T6 và C4 ở `docs/LO-TRINH.md` ĐÃ mang 🔴 HẾT ĐÚNG 27/11/2026 và ✅ *"T6 ĐÃ chứng minh — CHỈ trong thị trường giả"* từ BƯỚC 304, nên KHÔNG sửa; HANDOFF :339 mục (6) nói về khối 🧭 BƯỚC 302 trong tệp này, không phải LO-TRINH. **Sổ tay:** hỏi thật một lượt, trả lời ÂM, tự kiểm bằng lệnh; sổ tay trích nhầm ba địa chỉ (dòng LO-TRINH 88/238, danh sách tiền lệ SỬA ĐO, "BƯỚC 113"), không đổi kết luận nào. **Rủi ro đọc luật cần người dùng biết:** `docs/TIEU-CHI-DOC-TRUOC.md` :27 nói khối `### SỬA ĐO <n>` là con đường duy nhất được phép sửa; bảy dấu ⚠️ trong thân ĐO 39 chỉ THÊM dòng (không xoá, không đổi chữ), tiền lệ `:4929` (ĐO 36) — nếu muốn giữ thân ĐO 39 bất động tuyệt đối thì chuyển bảy dấu ấy vào bảng ở phần mở đầu. **Chưa làm:** PR chờ leader soát (không tự merge); STATE BƯỚC 314 trôi 3 dòng, `CLAUDE.md` đệm 1 ký tự, *B3* hai nghĩa chỉ ghi nhận ở STATE BƯỚC 318. Hạn kế soát định kỳ (lượt 21): 10/12/2026, không đổi.

> 🧭 **03/12/2026 — BƯỚC 317: C3 LÁT 1 — MÁY SOẠN ỨNG VIÊN (`soan_ung_vien.py` + `tools/soan_ung_vien.py`) VÀ ĐO 40, MỘT LƯỢT CHẠY CHÍNH THỨC: KẾT CỤC KHÔNG ĐẠT, 0/11 PHIẾU QUA; T5 THÁNG 12/2026 GHI "KHÔNG ĐẠT".** Người dùng 03/12/2026: *"C3: máy tự soạn ứng viên (Recommended)"* · *"Lát 1 nhỏ, ghi không đạt (Recommended)"* · *"K′ = 13, chặt hơn (Recommended)"* · *"Cho dùng, chỉ để đo trần (Recommended)"* (hàm thư viện `sang_ung_vien.diem_day` dùng CHỈ để đo trần, σ và lực; CLI `bang-day`/`sang` vẫn khoá) · *"Duyệt, giao viết mã (Recommended)"*. **Làm gì:** ký ĐO 40 ở commit riêng `df34cf7` TRƯỚC mã; máy soạn (rào `c / (σ · E[z | top 5%])` với c = `paper_metrics.ROUND_TRIP_COST_PCT`, cổng khả thi ở mức NGUỒN, cổng lực K′ = 13, băm tiền đăng ký, sổ họ chỉ-thêm `docs/ho-de-xuat.json`); 63 test viết đỏ trước, vòng đột biến 45 + 13 + 3 phát (phát đầu dựng lại lỗi `E.rao_hoa_von` c = 0,89; một đột biến tương đương còn sống, nói thẳng ở STATE); hai gác danh sách cho phép (`tests/test_kiem_de_xuat.py`, `tests/test_moc_doc.py`) thêm một dòng mỗi cái, và gác G2 hẹp của `tests/test_vong_hoc_thi_truong_gia.py`. **Số (một lượt, cache của bản làm việc chính cắt `< 2026-08-10`, điểm TÍNH LẠI; mỗi số kèm lệnh ở STATE):** trần IC trong mẫu 0,018313; σ nhãn 8,74 %; rào ở c = 0,46 là 0,025516 > trần ⇒ cổng khả thi LOẠI ở mức nguồn (rào/trần 1,393); cổng lực loại cả 11 spec (Δ < MDE₈₀, spec gần nhất `deu` Δ −0,00710 < 0,01999); 0/11 phiếu qua cả hai cổng. **Báo kèm:** sàn nhiễu dịch vòng p95 0,078631 (M1 dưới nó); trần h = 20 là 0,018936 (lệch 0,011836 so với 0,0071 của BƯỚC 7, trong ngưỡng 0,02 nên quy tắc dừng không kích hoạt); 3.450 nến bị cắt, 22 phiên mất vì chân trời nhãn; 708,3 giây. **Điều nên đọc kỹ (STATE BƯỚC 317, *Sau khi nhìn* mục 6):** trần M1 là trần của hồi quy OLS rồi lấy hạng, KHÔNG phải cận trên của IC hạng — spec `mono_risk_score` có IC(spec) 0,025361 > M1 trong cùng mẫu; kết cục không đổi (0,025361 vẫn dưới rào 0,025516, và cổng lực loại cả 11 spec). **UV-001 sẽ bị cổng khả thi loại** (cùng cấu hình là spec `bo_risk_score`, cũng bị loại ở cổng lực); dòng đã khai ở `docs/ung-vien.json` KHÔNG sửa. **T5 (`docs/LO-TRINH.md`) tháng 12/2026: "không đạt"; Lát 2 (soạn lập luận bằng mô hình) và Lát 3 (kênh duyệt một chạm) DỪNG tới giai đoạn D (nguồn dữ liệu mới, từ 03/2027)**; `docs/LO-TRINH.md` T5/T6 và `NGUYEN-TAC-DO-LUONG.md` :218 KHÔNG sửa ở BƯỚC này (chờ BƯỚC đổi luật riêng; câu hỏi §10 của đặc tả về cách T5 đếm nằm trong danh sách chờ ấy). Bằng chứng khai trước là YẾU (`df34cf7` đã ở GitHub trước mã nhưng chưa là tổ tiên của `origin/main` lúc chạy vì PR chưa gộp): leader gộp bằng `--merge`. **Chưa làm / chưa kiểm:** ba cửa sổ 252 phiên không đo được σ_null (30/33), chưa tra là ba cửa sổ nào; chưa chạy trên `cache_2018`; sổ tay: ba nguồn CŨ (`HANDOFF.md` · `references/loi-da-mac.md` · `STATE.md` phần 8/8 ở `e1f5eae`) chờ leader nạp lại. **Việc kế:** leader soát PR (`c3/soan-ung-vien-317`), nạp lại ba nguồn sổ tay nếu cần, gộp bằng `--merge`; sau đó không có BƯỚC C3 kế tiếp cho tới giai đoạn D. Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 317.

> 🧭 **03/12/2026 — BƯỚC 315: soát định kỳ 20 (đúng hạn) + ĐO 27 lượt đọc 9.** 116 lời khai mở lại và phán bằng lệnh chạy hôm nay: 66 THẬT · 12 SAI · 38 SAI MỘT PHẦN (100 lời khai cũ giữ nguyên tiền tố phán quyết của lượt 19; mười lăm lời khai mới: mười ba khối 🧭 BƯỚC 300–314 của tệp này — cả mười ba hết đúng một phần theo thời gian — và hai ô ⚠️ BƯỚC 304 · 307; ô ⚠️ của lượt 19 nay SAI MỘT PHẦN), cộng các dòng vừa viết ở lượt này (phán ở `docs/soat-dinh-ky.json`); 112 câu ngoài tầm công cụ chính: 58 THẬT · 0 SAI · 19 SAI MỘT PHẦN · 35 KHÔNG KIỂM. Mười ba lệnh của lượt 15–19 chạy lại trên cây cũ cho đúng số cũ trước khi tin số mới. Không sửa file luật nào; chín dòng của `docs/TIEU-CHI-DOC-TRUOC.md` hết đúng theo thời gian (khi soát: :5122 · :5152 · :5336 · :5377 · :5394 · :5430 · :5441 · :5473 · :5523) ghi ở `docs/STATE.md` BƯỚC 315 chờ quyết định; thêm hai điều ghi nhận: nhãn *B3* dùng hai nghĩa trong khối 🧭 BƯỚC 304, và bảng dòng mã của STATE BƯỚC 314 trôi 3 dòng. Báo cáo ngoài repo mà `NGUYEN-TAC-DO-LUONG.md` :218 và `loi-da-mac.md` :1539 nêu tên bị gỡ trong ngày 03/12 (thư mục con của `brain/` bên Antigravity; đường đầy đủ ở `docs/STATE.md` BƯỚC 315): `tools/kiem_duong_ngoai_repo.py` từ 0 thành 2 chết, đã thêm cửa thoát ở `loi-da-mac.md`, còn 1 chết ở file luật chờ quyết định. **ĐO 27 lượt 9: CHƯA ĐỦ** — theo luật BƯỚC 303 (`### SỬA ĐO 27`, người dùng *"Sổ không đổi thì chỉ ghi băm (Recommended)"*) kéo sổ MỘT lần chỉ-đọc: 133 lệnh, băm `8649121a934ae459` BẰNG băm lượt 8 (và lượt 6 · 7) nên chỉ ghi MỘT dòng *"băm sổ không đổi → kết cục giữ nguyên"*; không kéo giá, không đọc lịch sự kiện, không chạy ba đối chứng. Dụng cụ ngoài repo (`vibe_logs_315/chay_luot9_bam.py`). Sổ tay: BƯỚC không đổi luật hay kết luận đo nên mục `BƯỚC 315` khai `khong_bat_buoc_vi`; leader nạp lại ba nguồn ở `e1f5eae` (người dùng *"Xoá cả 3 bản cũ (Recommended)"*): 26 nguồn, 26 TƯƠI (trước đó 23 TƯƠI · 3 CŨ). Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 315. **Việc kế:** lượt soát 21 và lượt đọc 10 vào 10/12/2026; leader quyết chín chỗ hết đúng của file luật. Lỗi kế 212.

> ⚠️ **03/12/2026 (BƯỚC 315, soát 20): các câu sau của các khối 🧭 BƯỚC 300 · 301 · 303 · 304 · 305 · 306 · 307 · 308 · 309 · 311 · 312 · 313 · 314 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Khối 300 · 301 · 303: *"Chưa làm: ký ĐO 38 / dòng 6–9 / lượt chạy dòng 6 · 7 · 9 rồi 8"* — BƯỚC 303 ký ĐO 38, BƯỚC 304 chạy (`--ket-cuc --do 38` → KẾT CỤC: DAT). (2) Khối 304: *"Việc kế: BƯỚC 306 ký ĐO 39"* — đã ký (`6354a2e`); và nhãn *B3* trong khối ấy có hai nghĩa: *"B3 13"* là tiêu chí Chọn lọc của bảng ĐO 38, còn *"B3 không tính được"* là mục *Báo kèm* (độ lệch chuẩn của z ở NULL Tầng 2). (3) Khối 305: *"Chưa làm: năm cổng"* — PR #350 đã hợp nhất (`9dc7672`, 28/11). (4) Khối 306 · 307 · 308 · 309: *"MERGE CHỜ"*, *"CHƯA kiểm 2.307 hàng"*, *"Việc kế: Lát 2 · 3 · 4"*, *"Chưa làm: chữ khai Làm rõ 28/11"*, *"CHƯA CHẠY trên dữ liệu thật"* — BƯỚC 307 kiểm `high`/`low`, BƯỚC 310 (`c991568`) thêm SỬA ĐO 39, BƯỚC 311 chạy một lần, BƯỚC 313 làm Lát 4. (5) Khối 311 · 312 · 313 · 314: *"Việc kế: leader soát PR, merge, BƯỚC 311 chạy `--chinh-thuc`, BƯỚC 313 = Lát 4"* — đã hợp nhất #356 `62d7bef` · #357 `a149427` · #358 `9a6db90` · #359 `1342ea1` · #360 `e1f5eae`; *"Lỗi kế 209 / 210 / 211"* đã dùng, lỗi kế nay là 212. (6) Ô ⚠️ BƯỚC 302 (khối 🧭 BƯỚC 302 bên dưới): vế *"T6 CHƯA chứng minh"* và *"BƯỚC kế của C4 CHƯA làm"* hết đúng từ BƯỚC 304.

> 🧭 **02/12/2026 — BƯỚC 313: ĐO 39, DOW PHẦN 2, LÁT 4 — Ô TRẠNG THÁI CẶP VN30 – VNMidcap TRÊN APP (KHỐI `DOW2-…` TRONG `app.py`).** Ô HIỂN THỊ ở cuối lưới "Tín hiệu nhanh" cộng một `st.expander` nhãn "toàn thị trường" sau expander cấu trúc giá của phần 1; cửa sổ hiển thị w = 21; màu giống hai ô Dow cũ (chỉ "Đã xác nhận" có màu: tăng xanh, giảm đỏ; mọi nhãn khác trung tính); chân khối đúng câu người dùng chọn (*"Ngắn, chỉ w=21 (Recommended)"*): số 7/23 và trễ trung vị 2 phiên ĐỌC từ `docs/do39-ket-qua.json`, nêu "ĐO 39". Quy tắc dữ liệu 8a–8d: một chuỗi không đọc được thì ô nói thẳng và KHÔNG suy trạng thái từ chuỗi kia; kiểm lịch TỪNG chuỗi (trễ ≥ 2 phiên = "nguồn đứng"); lịch mâu thuẫn dữ liệu = "Không đọc được"; bỏ nến cuối chưa đóng. Từ 01/01/2027 `lich_giao_dich` không phủ ngày: người dùng chọn *"Vẫn hiện, kèm dòng cảnh báo (Recommended)"* (ô vẫn hiện nhãn, thêm dòng *"chưa đối chiếu được độ tươi: lịch giao dịch chưa phủ ngày này"*); bảng lịch vẫn phải được gia hạn trước 2027. Gác: `tests/test_dow_hai_chi_so_app.py` (46 test, 44/44 đột biến đỏ); đo thời gian mở lần đầu: phần DOW2 thêm khoảng 2 giây ở lần mở đầu (lệnh ở STATE). Leader xem bằng mắt ba tình huống (`thuc` · `thieu` · `dung`) ở cổng 8521–8523 của cây làm việc. Chỗ để người dùng quyết (leader sẽ nêu): ở trạng thái sống VNMidcap đã lật xuống (09/03/2026) mà cặp vẫn "Đang chờ · giảm", đúng định nghĩa đã ký (xác nhận là SỰ KIỆN lật trong w phiên, không phải chiều hiện tại). Sửa phụ: tiêu đề mục C của BƯỚC 311 nay nêu người dùng cũng tự đọc và xác nhận. Không sửa `dow_hai_chi_so.py`, dụng cụ đo, `docs/do39-ket-qua.json` hay `docs/TIEU-CHI-DOC-TRUOC.md`. **Việc kế:** leader soát PR; BƯỚC 313 vào `main` thì Dow phần 2 xong Lát 4 (ĐO 39 đã ở trạng thái kết quả, không kết cục K0/A/B/C). Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 313.

> 🧭 **02/12/2026 — BƯỚC 311: ĐO 39 — LƯỢT CHẠY CHÍNH THỨC DUY NHẤT (`--chinh-thuc`, MỘT LẦN, MÃ THOÁT 0) TRÊN `origin/main` 9a6db90; BA BẢNG SỐ MÔ TẢ HAI CHUỖI VN30 – VNMidcap, KHÔNG KẾT CỤC.** Lệnh `./.venv/Scripts/python.exe -X utf8 tools/mo_ta_dow_hai_chi_so.py --chinh-thuc` (cây `origin/main` @ `9a6db902b72be82d965a2ecded5e603bff0732bc`, sau PR #358 của BƯỚC 314; lượt nổ đầu trên `62d7bef` KHÔNG tính, người dùng *"Không tính (Recommended)"*), `--kiem-cua` trước đó CỬA MỞ. **Kết quả:** `docs/do39-ket-qua.json` (commit riêng `7ca2fd98432682970e3dcf8b8d60c9036f656a62`, nguyên từng byte như dụng cụ ghi, sha256 `bbafc5f886e5a0ef6cf313a6119bfb67d2737101d0e6dc522fd60c089f14154f`); mục `**Kết quả ĐO 39:**` ở `docs/STATE.md` BƯỚC 311 với ba khối *Đã khai · Báo kèm · Sau khi nhìn* dựng từ JSON bằng hàm của dụng cụ. **Số (mô tả, không kết cục K0/A/B/C, không lợi nhuận, không phép kiểm; mỗi con số kèm lệnh đọc ở STATE):** VN30 14 lật, VNMidcap 16 lật; số đoạn ở `w` = 0 · 5 · 10 · 21 · không giới hạn là 28 · 25 · 24 · 23 · 24; M4 ở ±3 hàng: nền 0,1151, lật VN30 0,2222 (2/9), lật VNMidcap 0,2500 (3/12) với nhãn *nguồn thứ cấp* (31 khe, ngày đổi rổ lấy từ bài báo, chưa đối chiếu thông báo HOSE); lật VN30 từ iBoard khớp VNDirect 14/14 (chỉ báo). **Kiểm tay (iv):** leader đọc trước (người dùng *"Leader đọc thay"*; 15 giá `close` của ba lật cố định bằng giá THÔ của VNDirect, 14 lật VN30 dựng lại độc lập), sổ tay chỉ ra rằng luật đòi MỘT NGƯỜI đọc, rồi người dùng tự đọc ba dòng ấy: *"Tôi đã đọc, khớp (Recommended)"*. **Ca sát biên:** lật cuối của VN30 (2026-11-19) dựa vào chênh 0,04 điểm ở phiên trước (dung sai 0,005). **Sổ tay hỏi thật:** một mâu thuẫn (điều 16, người đọc), đã gỡ trước khi ghi. **Hai câu mở của BƯỚC 310 đóng** (người dùng *"duyệt cả 3"*): bốn nguồn cũ của sổ tay đã xoá; người dùng không cần đọc các điều LEADER/PHIÊN CON. Không sửa `docs/TIEU-CHI-DOC-TRUOC.md`, dụng cụ hay `app.py`. **Mở lỗi 211:** lượt năm cổng trên commit chứa tệp làm 9 test của BƯỚC 309 và 314 đỏ (chúng khoá "tệp chưa có" như bất biến); sửa ở commit 3, CHỈ test (băm sha256 ghim của tệp, ghim `Path.exists` hẹp, một test "chỉ một lượt"); `docs/STATE.md` BƯỚC 311 mục G. **Việc kế:** leader soát PR (không tự merge trước khi xem; gộp bằng `--merge`), BƯỚC 313 = Lát 4 (ô trên `app.py`, chân khối mang số của ĐO 39 và nhãn *nguồn thứ cấp*). Lỗi kế 212. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 311.

> ⚠️ **02/12/2026 (BƯỚC 311): hai câu của khối 🧭 BƯỚC 314 ngay dưới hết đúng theo thời gian** — *"CHƯA CHẠY LẠI `--chinh-thuc`"* và *"Việc kế: … BƯỚC 311 chạy `--chinh-thuc` đúng MỘT lần"*: lượt ấy ĐÃ chạy (khối 🧭 BƯỚC 311 ngay trên). Câu cũ ở khối 🧭 BƯỚC 310 (*"người đọc ba lật cố định trước khi vào STATE"*) đã được thoả: người dùng đọc ba dòng ấy; câu cũ giữ nguyên.

> 🧭 **02/12/2026 — BƯỚC 314: ĐO 39 — SỬA ĐƯỜNG MẠNG CỦA DỤNG CỤ SAU KHI KÝ, TRƯỚC KHI THẤY SỐ (LỖI 210); CHƯA CHẠY LẠI `--chinh-thuc`.** Lượt chính thức ĐO 39 ngày 02/12/2026 (BƯỚC 311) nổ mã thoát 1 TRƯỚC mọi con số (`TypeError: 'NoneType' object is not callable` ở `bao` của `http_chi_nguon`, vì `chay_chinh_thuc` truyền `http=None`; log `vibe_logs_311/chay_chinh_thuc.log` 1401 byte; `docs/do39-ket-qua.json` KHÔNG ghi). Người dùng 02/12/2026: *"Không tính (Recommended)"* (lượt ấy không tính là MỘT lượt chạy) và *"BƯỚC 314 sửa đường mạng (Recommended)"*. **Làm gì:** MỘT dòng ở `tools/mo_ta_dow_hai_chi_so.py::http_chi_nguon` (`http=None` = mạng thật, cùng đường lui `nguon_gia_cong_khai.lay_ohlcv`), không đổi phép đo, hằng số, ngưỡng, định dạng hay tên file, không đụng `docs/TIEU-CHI-DOC-TRUOC.md`; nhãn *"bản sửa công cụ sau khi ký, trước khi thấy số"*. `tests/test_do39_duong_mang_that.py` (15 test) chạy dòng lệnh THẬT trong tiến trình con `python -I` với mạng, git, `time.sleep` và đường ghi bị thay ở tầng thấp nhất, dữ liệu TỔNG HỢP (KHÔNG kéo hay ghi lại dữ liệu VNDirect/iBoard thật trước lượt chính thức duy nhất); đột biến 7/7 đỏ. Sổ tay hỏi thật: trả lời ÂM, nhưng hai "tiền lệ" sổ tay nêu (BƯỚC 289 · 296) không đỡ được, và thân ĐO 39 có câu mơ hồ *"Không chạy lại ... sau khi thấy số"* (mục F của STATE). **Việc kế:** leader soát PR → merge → `--kiem-cua` phải CỬA MỞ → BƯỚC 311 chạy `--chinh-thuc` đúng MỘT lần. Lỗi kế 211. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 314.

> 🧭 **01/12/2026 — BƯỚC 312: MỞ KHOÁ CỔNG — LỖI 209 (ĐỒNG HỒ THẬT LỌT VÀO GOLDEN BƯỚC 288) VÀ `tests/test_soat_notebooklm.py` TỪ 230 GIÂY XUỐNG 11 GIÂY, KHÔNG NỚI GÁC.** Người dùng 01/12/2026 *"duyệt cả 3"* (việc 1: sửa hai test chặn merge, BƯỚC 312, merge TRƯỚC PR #356 của BƯỚC 310; số 311 giữ cho lượt chạy chính thức ĐO 39). **Lỗi 209:** `tests/test_gop_cua_so_288.py` đóng băng dữ liệu (chụp 20/11/2026) mà để đồng hồ chạy thật; `data_quality.py:283` so nến cuối với `today_vn()` và chặn từ 10 ngày, nên từ 30/11/2026 `main` sạch đỏ 7/29 test ở file ấy. Sửa chỉ ở test (đóng băng `data_quality.now_vn`; mã sản xuất không đổi) cộng gác: plugin `tests/dich_dong_ho_60_ngay.py` dịch đồng hồ +60 ngày và `tests/test_dong_ho_dich_60_ngay.py` chạy bốn file nhạy ngày dưới nó. **Tốc độ:** `tests/test_soat_notebooklm.py` 230,89 → 11,01 giây (cùng 50 test, cùng khẳng định): một test chạy MỘT lượt `git log -G` cho MỖI mục `khong_bat_buoc_vi` (88 x ~2,6 giây); nay `tools/buoc_cham_luat.py` có thêm `commit_dua_nhieu_buoc_vao` / `file_cua_cac_buoc` (một lượt `git log -p`), hàm cũ giữ nguyên, đáp án giống hệt trên BƯỚC 1–313. **Đục 22/22 đỏ** (gác +60 ngày đã được sửa một lần: pytest con ban đầu không cách ly nên flaky khi `%TEMP%` có thư mục biến mất — nay cách ly và có plugin giả lập chứng minh). Sổ tay: `khong_bat_buoc_vi` (không chạm file luật). **Việc kế:** leader soát PR và merge BƯỚC 312 TRƯỚC PR #356, rồi PR #356 cập nhật nhánh; BƯỚC 311 (ĐO 39 chạy chính thức) vẫn giữ số. Lỗi kế 210. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 312.

> 🧭 **01/12/2026 — BƯỚC 310: DOW PHẦN 2 — SỬA ĐO 39 (LÀM RÕ 28/11/2026) TRƯỚC LƯỢT CHẠY, VÀ LUẬT NGUỒN M4 THEO PHƯƠNG ÁN (a) CỦA NGƯỜI DÙNG; CHƯA CHẠY `--chinh-thuc`.** Người dùng 28/11/2026 *"duyệt"* (U2; đoạn trái chiều; thêm đoạn "Làm rõ 28/11" vào ĐO 39 ở commit riêng, trước lượt chạy) và *"duyet"* cho phương án (a) của M4: *"tính ngày lấy từ bài báo đưa tin kết quả, bỏ 3 bài dự báo; M4 ghi nhãn 'nguồn thứ cấp'"*. **Làm gì:** (1) khối `### SỬA ĐO 39` ở cuối mục ĐO 39 trong `docs/TIEU-CHI-DOC-TRUOC.md` (67 dòng thêm, 0 xoá; khuôn tiền lệ ĐO 34 và gác `tests/test_ket_qua_do_co_nhan.py`; **sổ tay thật bắt ra rằng tiêu đề "Làm rõ" là sai xe vì khối SỬA ĐO là con đường duy nhất**): năm điều khoản cũ → mới kèm hướng, 19 định nghĩa chốt có nhãn NGƯỜI DÙNG hay LEADER/PHIÊN CON, dòng lệnh chính thức nguyên văn `tools/mo_ta_dow_hai_chi_so.py --chinh-thuc`, ba dòng dự báo gọi tên theo ngày (2020-11-02 · 2022-02-07 · 2024-05-03); (2) `docs/ngay-ra-soat-ro-hose.json`: ba dòng ấy là `thu_cap_du_bao` (không đếm), `thu_cap` đếm ở mọi ngày; (3) dụng cụ: `NGUON_DUOC_DEM` mới, `Khe.thu_cap`, nhãn "nguồn thứ cấp" ở M4 và B1; 13 test mới, 19 phát đột biến (lượt đầu 16/19 đỏ, bịt ba phát sống: 3/3 đỏ). **Hôm nay tệp có 32 kỳ định kỳ đếm được (trước BƯỚC này 0), nên M4 sẽ BÁO được;** nhưng ngày ấy là *nguồn thứ cấp*, chưa đối chiếu thông báo HOSE. **Cửa `--kiem-cua` vẫn ĐỎ trên nhánh và ở `main` cho tới khi PR vào `main`** (cửa đọc `origin/main`); với `origin/main` giả là `HEAD` cửa MỞ. **Việc kế: leader soát PR; hỏi người dùng (a) xoá bốn nguồn cũ `@f46a910` của sổ tay (đang bỏ chọn, không xoá) và (b) có muốn đọc các điều LEADER/PHIÊN CON của khối sửa trước BƯỚC 311 không; thứ tự: merge PR #356 → `--kiem-cua` phải mở → BƯỚC 311 = lượt chạy chính thức ĐO 39 (MỘT lượt `--chinh-thuc`, người đọc ba lật cố định trước khi vào STATE) → BƯỚC 313 = Lát 4 (ô trên `app.py`; số 313 do leader chốt 02/12/2026). Lỗi kế 210.** Chi tiết, số và lệnh tái lập: `docs/STATE.md` BƯỚC 310.

> ⚠️ **01/12/2026 (BƯỚC 310): hai câu của khối 🧭 BƯỚC 309 ngay dưới hết đúng theo thời gian** — *"hôm nay cửa ĐỎ theo thiết kế vì ĐO 39 chưa nêu lệnh"* (BƯỚC 310 đã thêm lệnh vào khối `### SỬA ĐO 39`; cửa chỉ mở khi PR vào `main`) và *"Tệp kỳ rà soát hôm nay: 0 khe đếm được … M4 sẽ báo không báo được"* (người dùng chọn đếm bài báo kết quả: 32 kỳ định kỳ đếm được).

> 🧭 **28/11/2026 — BƯỚC 309: DOW PHẦN 2, LÁT 3a — DỤNG CỤ ĐO CỦA ĐO 39 (`tools/mo_ta_dow_hai_chi_so.py`), CÓ CỬA, CHƯA CHẠY TRÊN DỮ LIỆU THẬT; THÊM `docs/ngay-ra-soat-ro-hose.json`.** Người dùng 23/11/2026 *"làm phương án A"*, 25/11/2026 *"duyệt"*, 28/11/2026 *"duyệt"* (hai luật ghép của BƯỚC 308) và *"Tôi đồng ý và giao toàn quyền quyết định cho bạn. Đừng làm tôi thất vọng."* **Lượt chạy chính thức là BƯỚC 311; đoạn "Làm rõ 28/11" và lệnh chạy là BƯỚC 310** (chạm file luật, hỏi thật sổ tay, và hỏi NGƯỜI DÙNG có đếm tin báo chí `thu_cap` cho M4 không). **Dụng cụ:** cửa `kiem_cong` sáu điều, chín điều con (khuôn ĐO 38; hôm nay ĐỎ theo thiết kế vì ĐO 39 chưa nêu lệnh `tools/mo_ta_dow_hai_chi_so.py --chinh-thuc`), lõi đo một hàm cho cả chạy thử (chỉ bảng tổng hợp, đường người gọi, từ chối đường chính thức) lẫn chạy chính thức, đối chứng (i)–(v) chặn và (vi) chỉ báo, đối chứng không có gì để kiểm là "không kiểm được" (mã thoát 4), không xanh suông, ba khối STATE dựng từ JSON. **Tệp kỳ rà soát hôm nay: 0 khe đếm được** (36 `thu_cap` · 3 `khong_tim_duoc` · 0 `hose`), nên với luật nguồn chặt M4 sẽ báo *"không báo được vì …"* trừ khi người dùng đổi luật ở BƯỚC 310. **Thấy khi dựng:** `git diff` không thấy file ghim chưa theo dõi (đã siết điều 4c); phần 1 chọn cực trị theo ĐÓNG CỬA; `chuoi_chi_so` rơi nguồn im lặng (dụng cụ tự ghim VNDirect). **Số:** 207 test mới; đột biến 118/118 đỏ; (iii) trên 2.251 hàng tổng hợp mất 215,7 giây (ƯỚC LƯỢNG ≈ 4 phút cho dữ liệu thật). **Việc kế:** leader soát PR (không đổi luật, không tự merge); BƯỚC 310 chép danh sách "Định nghĩa chốt" (STATE BƯỚC 309, mục C) vào ĐO 39; BƯỚC 311; Lát 4. Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 309.

> 🧭 **28/11/2026 — BƯỚC 308: DOW PHẦN 2, LÁT 2 — GHÉP LẬT CỦA HAI CHUỖI (`dow_hai_chi_so.py`: `ghep_cap`, `trang_thai_cap_tai`, lời hiển thị); CHƯA DỮ LIỆU THẬT; PHẦN 1 VẪN CHƯA CHẠY TRÊN BA CHUỖI ẤY.** Người dùng 23/11/2026 *"làm phương án A"*, 25/11/2026 *"duyệt"*, 27/11/2026 *"Bắt đầu ngay (Recommended)"*, 28/11/2026 *"Giao Lát 2 sau 307 (Recommended)"*; 28/11/2026 *"duyệt"* cho ba điều leader chuyển: *"Chọn U2"* (lật của đoạn đóng `khong_xac_nhan` thành rảnh), *"Ghi một đoạn 'không xác nhận — trái chiều', trễ 0, đóng ngay, không mở đoạn chờ"* (hai chuỗi lật ngược chiều cùng hàng), *"Bước 308 ghi vào STATE, mã và test. Đầu bước 309 thêm đoạn 'Làm rõ 28/11' vào ĐO 39, commit riêng và trước lượt chạy."* **Mã:** `dow_hai_chi_so.py` (hàm thuần, nhập đúng `cau_truc_gia`): năm bước ghép đoạn của đặc tả §3.2, `ngay` bắt buộc (đoạn còn mở sau hàng cuối giữ `dang_cho`, `k_ket` None), bốn trạng thái, lời hiển thị; chân khối của ô ở Lát 4, không ở mô-đun (chữ ký cấm "dự báo" trong chuỗi hiển thị). **Đo (TỔNG HỢP, không dữ liệu thật):** bảng 3.5 từng hàng (`w` = 3, None, 0, 4, 5) khớp số tính tay; hai chuỗi giá dựng tay đi qua phần 1 cho lật biết trước (A ↓71 ↑116 ↓146; B ↓67 ↑121 ↓161), bất biến khi cắt trên 170 hàng × 6 ô `w` không dung sai; 278 test mới; đột biến 66/66 đỏ (lượt đầu 61/64: một phát tương đương đã gỡ cùng dòng mã chết, hai phát thiếu ca đã thêm). **Thấy khi dựng:** trạng thái "không xác nhận" nhìn thấy được chỉ còn `het_han` và trái chiều; "đoạn mới nhất" phải theo thứ tự TẠO (`k_tao`) chứ không theo `k_mo`; `CHO_PHEP_DOC_KET_QUA_THAT` nằm ở `tools/do_dow_cau_truc.py`. **Chưa làm:** chữ khai *"Làm rõ 28/11"* ở ĐO 39 (BƯỚC 309, commit riêng, TRƯỚC lượt chạy; `docs/TIEU-CHI-DOC-TRUOC.md` KHÔNG bị sửa ở BƯỚC này nên sổ tay chỉ `khong_bat_buoc_vi`); chưa chạy trên dữ liệu thật. **Việc kế:** leader soát PR (không đổi luật, không tự merge); BƯỚC 309; Lát 3 (dụng cụ M, MỘT lượt chạy ĐO 39), Lát 4 (ô trên `app.py`). Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 308.

> 🧭 **28/11/2026 — BƯỚC 307: DOW PHẦN 2, LÁT 1 — DỮ LIỆU SẠCH CHO VN30 · VNMidcap · VN100 (`chuoi_chi_so.py`) VÀ CHẾ ĐỘ CHỈ SỐ `la_chi_so` CỦA `cau_truc_gia.py`; PHẦN 1 VẪN CHƯA CHẠY TRÊN BA CHUỖI ẤY.** Người dùng 23/11/2026 *"làm phương án A"*, 25/11/2026 *"duyệt"* (khuyến nghị 5: `la_chi_so=False` và một dòng `CHO_PHEP_NHAP`), 27/11/2026 *"Bắt đầu ngay (Recommended)"*. **Kiểm `high`/`low` (điểm chưa kiểm của BƯỚC 306) xong trên cả cửa sổ:** VNDirect cho `high`/`low` THẬT ở 2.311/2.311 hàng của cả ba chuỗi (2017-08-24 → 2026-11-27; 0 hàng `high == low == close`); iBoard VNMidcap thì 94/1.983 = 4,74% hàng không có `high`/`low` thật và lịch sử bắt đầu 2018-12-11; iBoard VN100 và VPS VNMidcap/VN100 bị loại sẵn bởi ngày trùng. **⚠️ QUYẾT ĐỊNH CỦA LEADER, KHÔNG PHẢI CỦA NGƯỜI DÙNG:** *quy tắc dữ liệu bổ sung sau khi ký ĐO 39 (chỉ đường dự phòng)*: nguồn có > 0,5% nến `high == low == close` bị loại cho chuỗi ấy (`NGUONG_NEN_MOT_GIA = 0.005`); ngưỡng chọn SAU KHI thấy dữ liệu, là ngưỡng làm sạch chứ không phải ngưỡng đo; thân ĐO 39 không sửa; hệ quả: VNMidcap chỉ còn VNDirect, và ở iBoard chỉ VN30 là nguồn dự phòng dùng được. **Mã:** `chuoi_chi_so.py` (thuần, `http` truyền vào, không nhập `cau_truc_gia`): thang ×1000 + cổng độ lớn [0,2 ; 5], tên mã theo nguồn, VPS trùng/`close` = 0 bị loại, không cột `volume`, căn theo GIAO, ngày cuối lệch, bỏ nến cuối chưa đóng; `cau_truc_gia.py`: `la_chi_so=False` mặc định (cổ phiếu đúng từng byte, dấu vân tay sha256 tính trên mã chưa sửa), `True` = dung sai 0,005 điểm, không `khoa_bien`, không `khong_giao_dich`. **Số đo thật (chỉ dữ kiện, không trạng thái):** ba chuỗi từ VNDirect 2.311 hàng, trung vị close VNMidcap/VN30 = 1,1738, VN100/VN30 = 0,9642. Số test 6052 → 6101 (+49); đột biến 50/50 đỏ (một phát sống sót lượt đầu, đã thêm hàng thử). **Ghi nhận không sửa:** VNDirect VNMID ngày 2021-07-05 có `high` thấp hơn `open` 0,62 điểm; **hoãn sang ô trên app (Lát 4):** đặc tả §2 khoản 8(c), chuỗi trễ ≥ 2 phiên so với lịch. Sổ tay: `khong_bat_buoc_vi` (máy xác nhận không chạm file luật). **Việc kế:** leader soát PR (không đổi luật, KHÔNG tự merge trước khi xem); Lát 2 (`dow_hai_chi_so.py`: `ghep_cap`, `trang_thai_cap_tai`, bảng 16 hàng của §3.5 vào test), Lát 3 (dụng cụ M và MỘT lượt chạy ĐO 39), Lát 4 (ô trên `app.py`). Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 307.

> ⚠️ **28/11/2026 (BƯỚC 307): hai câu của khối 🧭 BƯỚC 306 bên dưới hết đúng theo thời gian — *"CHƯA kiểm 2.307 hàng"* (Lát 1 đã kiểm `high`/`low` trên cả cửa sổ 2.311 hàng, xem khối trên) và *"MERGE CHỜ"* (BƯỚC 306 đã vào `main` ngày 28/11/2026, PR #352); câu cũ giữ nguyên.**

> 🧭 **27/11/2026 — BƯỚC 306: DOW PHẦN 2, LÁT 0 — KÝ ĐO 39 (ĐO MÔ TẢ HAI CHUỖI CHỈ SỐ VN30 – VNMidcap, KHÔNG LỢI NHUẬN, KHÔNG MÃ) VÀ SỬA `docs/LO-TRINH.md`; PHẦN 1 CHƯA CHẠY TRÊN HAI CHUỖI ẤY.** Người dùng 23/11/2026 *"làm phương án A"* + *"đồng ý"*, 25/11/2026 *"duyệt"* (cả năm khuyến nghị của đặc tả), 27/11/2026 *"Bắt đầu ngay (Recommended)"*; thay *"Hoãn tới sau v1.0 (Recommended)"* của 05/11/2026 (nay 🔴 HẾT ĐÚNG ở `docs/LO-TRINH.md` và `docs/thiet-ke-dow-cau-truc.md` :336). **Không làm chậm mốc sản phẩm A/B/C**: hàng B7, ngoài lịch 30/11/2026, v1.0 vẫn 28/02/2027. ĐO 39 (đặc tả gọi nó "ĐO 38"; ĐO 38 là sửa C4) ký ở commit RIÊNG `6354a2e`, ngay sau ĐO 38, append-only (0 dòng xoá): bảng M1–M5, cấu hình ghim (ATR (2, 4), VNDirect, từ 2017-08-24, năm ô `w`), quy tắc dữ liệu và luật ghép đoạn, quy tắc đọc cỡ mẫu (n < 5 mỗi chuỗi chỉ liệt kê), đối chứng (i)–(vi), nhãn BƯỚC 299, kế hoạch năm lát; bức tường: không tín hiệu, không bộ lọc, `CHO_PHEP_DOC_KET_QUA_THAT` giữ `False`. **Phát hiện ngoài đặc tả:** phần 1 đòi `high`/`low`, mà bảng dữ liệu thô của đặc tả chỉ có `close` và `volume`; VNDirect cho `high`/`low` thật trên 37 phiên gần nhất, CHƯA kiểm 2.307 hàng (Lát 1 phải kiểm; thiếu thì dừng-hỏi). Sổ tay: hỏi thật, mở bằng ÂM nhưng bốn phát hiện đã tự kiểm (một câu cũ THẬT đã được sửa, một trích dẫn BỊA, hai bản ghi đúng). Số test KHÔNG đổi bởi BƯỚC này (5993 ở f46a910; 6052 = mốc của main sau PR #351); hai gác đổi có chủ đích (mục ≥ 38 là ĐO 38 và ĐO 39). **MERGE CHỜ:** không vào `main` trước khi lượt chạy chính thức ĐO 38 (BƯỚC 304) xong và kết cục C4 được đọc; năm cổng chạy khi máy rảnh. **Việc kế:** leader soát PR; Lát 1 (dữ liệu sạch, `la_chi_so`, kiểm `high`/`low`), Lát 2 (`dow_hai_chi_so.py`), Lát 3 (dụng cụ và MỘT lượt chạy), Lát 4 (ô trên app). Lỗi kế 209.

> 🧭 **27/11/2026 — BƯỚC 305: Ý 2 — BẢNG KIỂM XÁC ĐỊNH CHO ỨNG VIÊN DO MÁY SOẠN (`kiem_de_xuat.py`, `tools/kiem_phieu_de_xuat.py`); CHỈ THÊM FILE MỚI, CHỈ IN, KHÔNG CHẶN.** Người dùng 23/11/2026 *"làm ý 1 và 2"*; 25/11/2026 leader hỏi *"Đồng ý ý 2 và 3A"*? và người dùng trả *"duyệt"* (cả ba khuyến nghị mục 5 của `vibe_logs_y23/DAC-TA-Y2.md`: không lưu phiếu thành file; bảng ngưỡng giữ nguyên, là ƯỚC LƯỢNG; chạy cả cho đề xuất tay, chỉ in). Hàm thuần `kiem_phieu(phieu, so)` cho PASS · REVISE · REJECT qua năm mục (tham số tự do · độ chính xác · quá gần bản chạy · trùng lặp · khai bắt buộc); ket_luan = mục nặng nhất, không điểm tổng. Không đổi điểm, trọng số hay ngưỡng của sổ, không mở khoá ứng viên, không nhập `cham_bong` · `cham_xac_nhan` · `vong_hoc_gia` · `paper_*` · `run_daily` (gác AST đảo chiều quét cả repo). **Đối chứng thật:** UV-001 trên `docs/ung-vien.json` PASS cả năm mục, mã thoát 0, băm file trước = sau. 59 test mới (số test 5993 → 6052), đột biến trên bản sao 35/35 đỏ (một phát sống sót lượt đầu: công cụ không in số liệu thô — đã thêm khẳng định). Tám chỗ khác đặc tả: `docs/STATE.md` BƯỚC 305 mục E. Sổ tay: `khong_bat_buoc_vi` (máy xác nhận không chạm file luật). **Chưa làm:** năm cổng (máy đang chạy ĐO 38 của BƯỚC 304), chưa có phiếu C3 thật; ngưỡng chưa thấy cắn trên ứng viên máy thật. **Việc kế:** khi leader báo máy rảnh — năm cổng `--tuan-tu`, gộp `origin/main` sau BƯỚC 304 (dựng lại hai JSON sổ từ dict, lỗi 170), mở PR (KHÔNG tự merge); mô tả PR dán kết quả in của UV-001 và một phiếu VÍ DỤ ghi rõ là ví dụ. Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 305.

> 🧭 **27/11/2026 — BƯỚC 304: C4 CHẠY CHÍNH THỨC ĐO 38 — "KẾT CỤC: DAT" Ở CẢ 16 TIÊU CHÍ; T6 ĐÃ CHỨNG MINH TRONG THỊ TRƯỜNG GIẢ (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Leader chạy dòng hạt 6 · 7 · 9 · 8 MỘT lần bằng đúng lệnh của ĐO 38 (08:30–14:26 ngày 27/11/2026, tổng 21.327 s ≈ 5,92 giờ; ước lượng của ĐO là 6,87 giờ) và đọc kết cục MỘT lần (`--ket-cuc --do 38`). Kết cục: A 400 · A0 **281** (≤ 307) · B1 42 · B2 400 · B3 13 · B4 0 · C1 0 · C2 cận dưới 0,135 · C3 22 · P1 0 · P2 0 · P3 100 · P4 xanh · PT G′ `QUA` **41** trong [31 ; 62] (báo động NULL 7 ≤ 12) · M1 **3** (≤ 50) · M2 sd z′ **1,0409** trong [0,8 ; 1,25]; không hạ ngưỡng, không đổi bộ sinh. Bản ghi `docs/thi-truong-gia-ket-qua-do38.json`, sha256 `b51e955ce2083427ddac4501fe229918647d19c20b319ab9777edd2f365d991c`, commit nguyên từng byte; kết cục ghi vào `docs/STATE.md` BƯỚC 304 (khối Đã khai · Báo kèm · Sau khi nhìn) và `docs/LO-TRINH.md` (T6, :233, C4; câu cũ *"CHƯA chứng minh"* có dấu 🔴 HẾT ĐÚNG 27/11/2026, không xoá). **Quy tắc 1 chạy TRƯỚC khi viết:** A0 giảm 421 → 281 do bộ đề xuất chuẩn hoá của BƯỚC 300 (số lần khai của các spec `mono_*` từ 420–422 xuống 227–285), không do lỗi; PT 41 và báo động NULL 7 trùng ĐO 37 nhưng ở thị trường RỜI nhau (400/400 băm sinh khác nhau, sinh lại khớp bản ghi, ngưỡng cố định ở từng thị trường; xác suất trùng chung ≈ 0,6%, ƯỚC LƯỢNG). **Giới hạn nói thẳng:** A0 ĐẠT với biên 26; M1 = 3/1.000 qua gần như miễn phí (spec `mono_*` có ΔIC_true âm ở NULL-M), M2 mới có lực; PT phán theo tỷ lệ với dải rộng; **B3 không tính được** (bản ghi dòng 8 không lưu `z`/`sd_null`); và mục 11 của `docs/thiet-ke-c4-thi-truong-gia.md` (không nói thị trường thật, không nói mọi loại lợi thế, không đo lợi nhuận, không chứng minh đường thật nâng cấp). Lệnh, sha và bảng chứng cứ: `docs/STATE.md` BƯỚC 304. Sổ tay: hỏi thật (chạm `docs/LO-TRINH.md`), kết quả ÂM (không tìm thấy câu nào nói ngược hay thành sai khi ghi T6 ĐÃ chứng minh; bảy trích dẫn KHỚP, câu ÂM tự kiểm bằng `git grep` ở `f46a910` → 0 dòng chạm T6); chi tiết ở `docs/STATE.md` BƯỚC 304 mục D và mục `BƯỚC 304` của `docs/soat-notebooklm.json`. **Việc kế:** leader soát PR (đổi luật vì chạm `docs/LO-TRINH.md`; KHÔNG tự merge); BƯỚC 306 ký ĐO 39 (Dow phần 2) sau ĐO 38 ở `docs/TIEU-CHI-DOC-TRUOC.md`. Lỗi kế 209.

> ⚠️ **27/11/2026 (BƯỚC 304): các câu *"Chưa làm: lượt chạy dòng 6 · 7 · 9 rồi 8 (BƯỚC 304)"* và *"sau khi PR vào `main`, BƯỚC 304"* ở các khối 🧭 BƯỚC 303 · 301 · 300 · 299 bên dưới hết đúng theo thời gian (BƯỚC 304 đã chạy, xem khối trên); câu cũ giữ nguyên.**

> 🧭 **26/11/2026 — BƯỚC 303: C4 SỬA — KÝ ĐO 38 (A0 ≤ 307 · DẢI PT [31 ; 62] · M1 ≤ 50/1.000 · M2 sd gộp z′ ∈ [0,8 ; 1,25]), DỤNG CỤ CHẠY CHÍNH THỨC TỔNG QUÁT HOÁ CHO HAI ĐO, ĐO 27 "CHỈ GHI BĂM", HAI CHỖ HẾT ĐÚNG CỦA SOÁT 19 (CHƯA CHẠY dòng hạt 6 · 7 · 8 · 9).** Người dùng 25/11/2026 *"ok tiếp tục làm theo đề xuất của bạn"* và *"duyệt cả 4"*; 26/11/2026 *"Giữ M1 + phán thêm z′ (Recommended)"* (M2) và *"Sổ không đổi thì chỉ ghi băm (Recommended)"* (ĐO 27). ĐO 38 ký ở commit RIÊNG `9012887`, ngay sau ĐO 37 (không sửa chữ nào của ĐO 37); các số A0 = 307 · [31 ; 62] · κ_d = 0,018 tính lại bằng lệnh ở `docs/STATE.md` BƯỚC 303 mục B và khớp bản ghi của BƯỚC 301. `tools/chay_chinh_thuc_thi_truong_gia.py` nay phục vụ hai ĐO (`DO_37` mặc định, `DO_38`, `DO_THEO_LUONG`, file kết quả riêng `docs/thi-truong-gia-ket-qua-do38.json`); cửa ĐO 38 thêm: bản ghi hiệu chuẩn phải XONG và MỘT câu số đã ký phải khớp bản ghi; dòng 1 · 5 · 10 luôn chặn. **LỆNH ĐO 38 MANG `--do 38`** (`--do 38 --luong 6 --so-tien-trinh 12`; `--ket-cuc --do 38`): lệch đặc tả nháp mục 5 (*"`--luong 6` suy ĐO 39"*) để test ĐO 37 `main(["--luong","6"]) == 2` chạy không đổi. M1 · M2 đọc ở `tong_hop` (z′ = (Δ − ΔIC_true)/σ_hoán-vị, σ = `numpy.std` của 2.000 giá trị hoán vị). 72 test mới; hai test cũ đổi có chủ ý (`max(so) == 37` và "không có mục ≥ 38"); đột biến trên bản sao 33/33 đỏ (một phát sống sót lượt đầu, đã thêm test). `docs/LO-TRINH.md` :233 và ĐO 36 :4911 (Phát hiện 2 của soát 19) có dấu ⚠️; `### SỬA ĐO 27` viết lệ "chỉ ghi băm" (xem ⚠️ ở mục lịch soát bên dưới). Sổ tay: hỏi thật (mục `BƯỚC 303` của `docs/soat-notebooklm.json`; kết quả ở `docs/STATE.md` BƯỚC 303). **Chưa làm:** lượt chạy dòng 6 · 7 · 9 rồi 8 (BƯỚC 304, ≈ 6,87 giờ máy ƯỚC LƯỢNG; nên chạy thử ô NULL-M ở 9001 TRƯỚC: `--do 38 --luong 9001 --tang 1 --nho --ra <file>`). **Việc kế:** leader soát PR (đổi luật, KHÔNG tự merge); sau khi PR vào `main`, BƯỚC 304. Lỗi kế 209.

> 🧭 **26/11/2026 — BƯỚC 301: C4 SỬA, LÁT L2 — NULL CÓ NHỚ (NULL-M), DỤNG CỤ HIỆU CHUẨN `tools/hieu_chuan_sua_c4.py`, VÀ KẾT QUẢ HIỆU CHUẨN CỦA A0 · PT · κ_d · BẢNG 2×2 Ở DÒNG HẠT 1 (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Người dùng 23/11/2026 *"làm ý 1 và 2"*, 25/11/2026 *"ok tiếp tục làm theo đề xuất của bạn"* và *"duyệt cả 4"*; 26/11/2026 (khai trước ở `docs/thiet-ke-c4-thi-truong-gia.md` 21.7, cho BƯỚC 303 ký): *"Giữ M1 + phán thêm z′ (Recommended)"* và *"Sổ không đổi thì chỉ ghi băm (Recommended)"*. Đánh số của leader: ký ĐO 38 = BƯỚC 303, lượt chạy = BƯỚC 304. Bộ sinh NULL-M là hàm MỚI (thị trường cũ giữ từng bit, gác băm); oracle riêng `tinh_su_that_m`; dụng cụ chỉ dòng hạt 1 và 9001, mỗi việc MỘT khối của `docs/thi-truong-gia-hieu-chuan-do38.json`, đọc MỘT lần, cây git sạch. **Leader chạy bốn việc ở git `b9779b55f0` (một lần, không dừng):** κ_d = **0,018** (KIỂM IC 0,0965 ± 0,0010); **ngưỡng A0 = 307** (p̂ = 5.263/20.000 = 0,2631; ĐO 37: 317); **dải PT G′ [31 ; 62]** (k = 92/200); bảng 2×2 (Báo kèm): Tầng 1 G′ 930/1000 · G 1000/1000, Tầng 2 G′ 92/200 · G 7/200. Chi tiết, lệnh, log, nhãn: `thiet-ke` mục 22 và `docs/STATE.md` BƯỚC 301. Một số THỬ ở dòng 9001 (Sau khi nhìn, không hiệu chuẩn): M1 nguyên văn qua gần như miễn phí (xác nhận nhầm 1/200) vì ΔIC_true của các spec nằm xa 0 — cơ sở của M2. Đột biến trên BẢN SAO: tool 31/31 · bộ sinh 11/11 đỏ. Số test 5822 → 5921. Sổ tay: BƯỚC không chạm file luật (xem mục `BƯỚC 301` của `docs/soat-notebooklm.json`). **Chưa làm:** ký ĐO 38, dòng 6–9, M2 ở mã. **Việc kế:** leader soát PR (không tự merge); BƯỚC 303 ký ĐO 38 (nhớ dòng `max(số ĐO) == 37` ở `tests/test_chay_chinh_thuc_thi_truong_gia.py`). Lỗi kế 209.

> 🧭 **26/11/2026 — BƯỚC 302: soát định kỳ 19 (đúng hạn) + ĐO 27 lượt đọc 8.** 101 lời khai mở lại và phán bằng lệnh chạy hôm nay: 66 THẬT · 12 SAI · 23 SAI MỘT PHẦN (85 lời khai cũ giữ nguyên tiền tố phán quyết của lượt 18; mười sáu lời khai mới: mười bốn khối 🧭 BƯỚC 284–299 của tệp này — cả mười bốn hết đúng một phần theo thời gian —, ô ⚠️ của lượt 18 và ô ⚠️ vừa viết ở đây); 95 câu ngoài tầm công cụ chính: 66 THẬT · 0 SAI · 5 SAI MỘT PHẦN · 24 KHÔNG KIỂM. Không sửa file luật nào; hai chỗ của file luật hết đúng (`docs/TIEU-CHI-DOC-TRUOC.md` :4911 và `docs/LO-TRINH.md` :233) ghi ở `docs/STATE.md` BƯỚC 302 chờ quyết định, và một lỗi của lượt 18 được đính chính (câu :4821 của TIEU-CHI ĐÃ có ô ⚠️ từ 13/11). **ĐO 27 lượt 8: CHƯA ĐỦ** — quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT); băm sổ GIỐNG lượt 6 và 7 (không lệnh mới từ 12/11); lịch đọc được 44/54 mã (lượt 7: 39/54); #128 TCB không đọc được lịch lần thứ tư liên tiếp. Dụng cụ giữ ngoài repo (người dùng 12/11: *"Giữ script ngoài repo cho lượt 7 (Recommended)"*, áp tiếp cho lượt 8). Sổ tay: BƯỚC không đổi luật hay kết luận đo nên mục `BƯỚC 302` khai `khong_bat_buoc_vi`; độ tươi đo bằng nhãn. Chi tiết, lệnh, câu hỏi chờ người dùng: `docs/STATE.md` BƯỚC 302. **Việc kế:** lượt soát 20 và lượt đọc 9 vào 03/12/2026.
>
> ⚠️ **26/11/2026 (BƯỚC 302, soát 19): các câu sau của các khối 🧭 BƯỚC 284 · 285 · 287 · 288 · 289 · 290 · 291 · 292 · 293 · 294 · 296 · 297 · 298 · 299 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) *"PR này KHÔNG tự merge"* / *"leader đọc CI rồi quyết định merge"* / *"xếp chồng trên #…"* / *"gộp sau #343 và #344"* — đã merge: #330 `7416a4e` (284) · #331 `ee49373` (285) · #333 `9bd6831` (287) · #334 `a63e33f` (288) · #335 `1b02935` (289) · #336 `1ec934f` (290) · #337 `1e8fcc9` (291) · #338 `62c36ea` (292) · #339 `19ec8b3` (293) · #340 `64ec66b` (294) · #343 `e4eeebf` (296) · #341 `58c1d2f` (297) · #344 `d5b206e` (298) · #345 `3ceb248` (299). (2) Khối 289 · 290 · 292 · 293 · 294: *"Chưa làm: Tầng 2 / Lát 3–5 / tỷ lệ / Lát 5"* — Lát 3 = BƯỚC 290, Lát 4 = 292, bước chuẩn bị = 293, Lát 5 = 295–296 (ĐO 37 TRƯỢT ở A0 và PT, T6 CHƯA chứng minh); khối 292: *"chi phí của vòng trên Tầng 2 chưa đo"* — BƯỚC 293 mục (b) đo. (3) Khối 293: *"CHỜ NGƯỜI DÙNG chọn một trong ba phương án"* — người dùng chọn phương án 2 ở BƯỚC 294. (4) Khối 298: *"ĐÃ ÁP, CHỜ SỔ TAY"* và *"Việc kế: PHA 2 … sau '296 merged'"* — sổ tay đã hỏi thật (mục BƯỚC 298 của `docs/soat-notebooklm.json`), #343 và #344 đã merge. (5) Khối 288: *"câu hỏi 2 của BƯỚC 280 (ô VN-INDEX topbar) vẫn mở"* — BƯỚC 297: leader quyết KHÔNG làm; khối 287: *"`_loi_np` … dán chữ không thoát"* — BƯỚC 297 đã thoát (`app.py` :2372). (6) Khối 296 · 299: *"Việc kế"* trỏ tới PR đã merge; BƯỚC kế của C4 (một ĐO mới trên dòng hạt 6+) CHƯA làm. *"Chưa dựng app lên nhìn"* của khối 284–297 vẫn đúng.

> 🧭 **26/11/2026 — BƯỚC 300: C4 SỬA, LÁT L1 — BỘ ĐỀ XUẤT XẾP THEO z = (Δ − μ)/σ CHUẨN HOÁ, VÀ KHAI TRƯỚC ĐẶC TẢ ĐO 38 (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Người dùng 25/11/2026 *"ok tiếp tục làm theo đề xuất của bạn"* (hướng sửa) và *"duyệt cả 4"* (bốn câu của đặc tả: A0 đo ở dòng hiệu chuẩn, PT vẫn phán, M1 ≤ 50/1.000, P2 giữ 200 thị trường). Đánh số là của leader: **ĐO 38 = sửa C4**, ký ở **BƯỚC 303**, chạy ở **BƯỚC 304** (BƯỚC 302 là soát định kỳ 19; L2 = BƯỚC 301). BƯỚC này làm L1: (1) khai trước `docs/thiet-ke-c4-thi-truong-gia.md` mục **21** (TRƯỚC mọi mã; mỗi số mang nhãn Đã khai / Báo kèm / Sau khi nhìn / ƯỚC LƯỢNG; điều kiện DỪNG của A0 `p̂ + 3·SE ≥ 0,3` và của PT `k/n_cal` ngoài [0,2 ; 0,7]); (2) `vong_hoc_gia.py`: `thong_ke_null` (μ, σ đóng Hoeffding, mẫu số M − 1, hạng giữa của chính `so_cap`), `de_xuat` trả thêm `z` và `sd_null`, xếp `round(z, 12)` giảm rồi theo tên, `chon_khai` đòi **z > 0 VÀ Δ > 0**, không RNG; (3) biên bản mẫu sinh lại có chủ ý. **Số đo (Sau khi nhìn, dòng thử 9001, chỉ số 1.000.001–1.008.000, 8.000 thị trường NULL Tầng 1, mã THẬT):** luật cũ chọn G ở 40,51%; luật đã khai **2.141/8.000 = 26,76%** (SE 0,49); biến thể của `mp_a0.py` trong đặc tả (chỉ Δ > 0) **2.142/8.000 = 26,77%** — mã thật tái lập số của đặc tả, luật đã khai thấp hơn đúng một thị trường vì thêm z > 0. Quy tắc 1: ở mức 2× G vẫn được khai 1.996/2.000 = 99,80% (cũ 100%), không có gì đẹp lên. Đột biến 20/20 đỏ trên cơ sở xanh. **Chỗ khác đặc tả:** gác G6 cho `_hang_giua` đúng ba lần ở một hàm, G3 thêm `numpy`, một khẳng định xếp-Δ của một test cũ thành xếp-z, một dòng `z` giả ở `bo_ba_ep` (file thuộc `FILE_GHIM`); chi tiết `docs/STATE.md` BƯỚC 300 mục B. **ĐO 37 không bị chạm:** thân, file kết quả và hiệu chuẩn giống từng byte; `--ket-cuc` giống từng byte `vibe_logs_296/ket_cuc.log`; cửa `kiem_cong` NAY TỪ CHỐI (`vong_hoc_gia.py` và `tools/chay_vong_tang2_thi_truong_gia.py` khác `origin/main`) — đúng ý: dòng 2 · 3 · 4 đã xong, ĐO 38 đi qua L3. Không chạm file luật (`tools/buoc_cham_luat.py 300`: không chạm → sổ tay `khong_bat_buoc_vi`). Số test 5810 → 5822. **Chưa làm:** p̂ của A0, dải PT, NULL-M, ký ĐO 38, Tầng 2 cho bộ chuẩn hoá. **Việc kế:** leader soát PR; BƯỚC 301 (L2) rồi BƯỚC 303 (ký ĐO 38; nhớ dòng `max(số ĐO) == 37` ở `tests/test_chay_chinh_thuc_thi_truong_gia.py`). Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 300.

> 🧭 **25/11/2026 — BƯỚC 299: BA NHÃN CHO MỌI CON SỐ MỘT ĐO BÁO RA, TỪ ĐO 38 (Ý 3, PHƯƠNG ÁN A) — MỘT LUẬT, KHÔNG PHẢI MỘT ĐO, KHÔNG MANG SỐ ĐO.** Người dùng 23/11/2026 *"ok duyet"* (phương án A) và 25/11/2026 *"duyệt"* cho đặc tả `vibe_logs_y23/DAC-TA-Y3A.md` cùng ba khuyến nghị (mã B# cho Báo kèm; lối thoát *bằng chứng yếu: commit cục bộ*, nhãn rõ; giữ `--merge`). Thêm một khối 20 dòng vào PHẦN MỞ ĐẦU của `docs/TIEU-CHI-DOC-TRUOC.md` (sau `---` số 11, trước `## Đính chính`; KHÔNG vào cuối file vì chữ nối cuối thành thân ĐO 37): mỗi số một ĐO báo ra mang đúng một nhãn `Đã khai M#` · `Báo kèm` (B#) · `Sau khi nhìn`; bằng chứng khai trước là TỔ TIÊN trong `origin/main` ghi lúc chạy (`git merge-base --is-ancestor`), không phải giờ commit; thăng nhãn chỉ ở ĐO SAU trên dữ liệu MỚI; sửa sau số đối chứng chỉ khi số chính chưa đọc (`### SỬA ĐO`, năm trường). Gác cấu trúc `tests/test_ket_qua_do_co_nhan.py` (40 test) chỉ đọc ĐO ≥ 38 — hôm nay KHÔNG có mục nào, nên mỗi luật thử trên mẫu dựng tay; đột biến cơ sở xanh rồi 50/50 đỏ; tổ tiên thử trên repo tạm và lịch sử thật (`981aa25` so `19ec8b3` → yếu, so `64ec66b` → mạnh), ở repo nông thì ĐỎ chứ không xanh im. Thân ĐO 1–37 không đổi một byte. Hỏi sổ tay thật: ÂM; tự tìm BA chỗ sổ tay bỏ sót, leader quyết SIẾT hai chỗ bằng hai câu thêm vào khối (câu đầu tệp *"để nó không thể sửa sau"* vẫn là luật, `### SỬA ĐO` là con đường duy nhất và chỉ trước khi đọc số chính; dòng 8 vẫn là luật, `(leader)` chỉ kèm lời người dùng giao `(leader — người dùng giao: *"…"*)`, gác từ chối `(leader)` trơ trụi), chỗ ba (`docs/STATE.md` dòng 6137) là bản ghi có ngày, không đổi. Số test 5770 → 5810. **Việc kế:** leader soát PR (đổi luật, KHÔNG tự merge; gộp sau #343 và #344, bằng `--merge`); khi ký ĐO 38 phải đổi dòng `max(số ĐO) == 37` ở `tests/test_chay_chinh_thuc_thi_truong_gia.py`. Lỗi kế 209. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 299.

> 🧭 **25/11/2026 — BƯỚC 296: C4 LÁT 5 (b) — LƯỢT CHẠY CHÍNH THỨC CỦA ĐO 37; KẾT CỤC TRƯỢT Ở A0 VÀ PT; T6 CHƯA CHỨNG MINH (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Dòng hạt 2 · 3 · 4 chạy MỘT lần bằng đúng lệnh của ĐO 37 (796,5 s · 754,3 s · 22.423,1 s; dòng 4 bị ngắt 23/11 ở 100/200 vì tắt máy và chạy tiếp 25/11 bằng `--tiep-tuc`; P4 chạy một lần). **`--ket-cuc`: "KẾT CỤC: TRƯỢT ở A0, PT"** — A0 = 421/1000 (ngưỡng ≤ 317); PT: báo động NULL 7 ≤ 12 ĐẠT nhưng G′ `QUA` 41/100 ngoài dải [7 ; 26]; mười hai tiêu chí còn lại ĐẠT. Không hạ ngưỡng, không đổi bộ sinh. **Giả thuyết SAU KHI NHÌN (chưa kiểm trên dòng hạt mới):** sd của ΔIC quan sát phụ thuộc spec và tầng (Tầng 1, NULL: G 0,0225 · Z 0,0061 · H 0,0062; Tầng 2: G′ 0,0126), mà A0 và dải PT coi nó như nhau; phiên này đếm lại, kiểm rò nhãn (không thấy) và không bác được giả thuyết, nhưng chưa tách được spec khỏi tầng. **Người dùng, 25/11/2026, *"ok tiếp tục làm theo đề xuất của bạn"*:** bước kế là một BƯỚC MỚI + ĐO MỚI trên dòng hạt 6+ (xếp hạng theo ΔIC chia sai số · dải PT từ sd của G′ · chạy lại cả bảng, ≈ 7 giờ máy ƯỚC LƯỢNG); BƯỚC 296 không làm điều nào trong đó. `docs/LO-TRINH.md` T6 và hàng C4: CHƯA chứng minh. Hỏi sổ tay thật (chạm `docs/LO-TRINH.md`). **Mở lỗi 208** (19 test mô tả trạng thái TRƯỚC lượt chạy đọc file kết quả THẬT nên đỏ khi file có mặt; sửa CHỈ `tests/test_chay_chinh_thuc_thi_truong_gia.py`: fixture cách ly + ba test trên file thật, đột biến 10/10 đỏ, số test 5760 → 5763; dụng cụ ghim KHÔNG đổi); lỗi kế 209. **Việc kế:** leader soát PR (đổi luật, KHÔNG tự merge), rồi mở BƯỚC kế. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 296.

> 🧭 **25/11/2026 — BƯỚC 298: BẢNG LỊCH `lich_giao_dich.NGAY_NGHI` THIẾU NGÀY NGHỈ 24/11/2026 (NGÀY VĂN HÓA VIỆT NAM) → CHUÔNG NGUỒN ĐỨNG KÊU OAN (lượt `45482977642`); SỬA BẢNG, SỬA LỜI NHẮN, GHIM 58 PHIÊN THẬT.** Thêm `2026-11-24` (HOSE thông báo 11/11/2026, HNX 10/11/2026; Nghị quyết 28/2026/QH16; nguồn báo chí, chưa đọc văn bản gốc của Sở); bảng khớp 58/58 nến VN-INDEX thật 29/08 → 24/11 ở hai chiều; lời nhắn `NGUON_DUNG` không còn câu *"Thị trường KHÔNG nghỉ những ngày này."* mà nói kết luận đến từ bảng lịch trong repo và gọi tên cách giải thích khác; mã thoát, ngưỡng, bốn trạng thái giữ nguyên. Đột biến: cơ sở xanh, 10 phát, 10 đỏ. Càn quét chỉ-đọc 9 nơi dùng bảng: chỉ chữ tiến độ của `cham_xac_nhan` trên app hiện cao hơn 1 phiên từ 24/11 (≈ 17/252, đúng 16); không sổ, bản tin hay lệnh nào đổi (`docs/STATE.md` BƯỚC 298 mục D). **QUYẾT ĐỊNH CỦA LEADER 25/11/2026 (không phải của người dùng) — ĐÃ ÁP, CHỜ SỔ TAY:** `docs/LO-TRINH.md` ghi lệnh in `65 274` và *"209 phiên của năm 2027"*, phiên thứ 209 là 04/11/2027; sau 24/11 lệnh in **`64 274`**, **210** phiên, **05/11/2027** (một phiên — ước lượng, lịch 2027 chưa công bố). Leader quyết áp bản vá (`vibe_logs_298/lo_trinh_298.patch`, commit riêng; gác `test_CON_SO_65_va_274…` nay xanh) và vì LO-TRINH là file luật nên BƯỚC 298 PHẢI hỏi sổ tay thật: câu hỏi ở `vibe_logs_298/hoi_298_text.txt` (JS: `hoi_298.js`, 1.380 UTF-16), đã ghi mục hỏi thật (ba phát hiện; sổ tay bỏ sót `references/loi-da-mac.md` dòng lỗi 131, là lịch sử nên không sửa), thay `khong_bat_buoc_vi` của PHA 1. Hai dòng nhật ký STATE BƯỚC 162/164 mang con số cũ đã đánh dấu 🔴. **Còn ĐÓNG cửa nào khác tới 31/12/2026:** không thấy ngày nghỉ TOÀN thị trường nào (báo chí, chưa có văn bản gốc). **Khác loại, KHÔNG làm gì trong mã:** chuyển HNX → HOSE — 23/12/2026 (thứ Tư) phiên cuối của cổ phiếu niêm yết HNX; **24 và 25/12/2026 (thứ Năm, thứ Sáu) cổ phiếu trong phạm vi chuyển giao tạm ngừng giao dịch**; 28/12/2026 (thứ Hai) phiên đầu ở HOSE; HOSE và UPCoM vẫn chạy; nguồn `https://www.sggp.org.vn/co-phieu-hnx-ngung-giao-dich-2-ngay-truoc-khi-chuyen-sang-san-hose-post883393.html` (theo thông báo của VNX, Thông tư 139/2025/TT-BTC). 4/71 mã của bảng chụp thuộc HNX (HUT · MBS · PVS · SHS, `san_giao_dich.BANG_SAN`) sẽ không có nến 24 và 25/12 dù thị trường mở — đừng để lượt quét hay chuông đọc đó là nguồn hỏng. **Việc kế:** PHA 2 (xếp chồng trên BƯỚC 296 / PR #343) sau *"296 merged"* (gộp `origin/main`, dựng lại JSON từ dict, `--cap-nhat` mốc test, năm cổng `--tuan-tu`, PR). Lỗi kế 209.

> 🧭 **23/11/2026 — BƯỚC 295: C4 LÁT 5 (a) — ĐO 37 KÝ, DỤNG CỤ CHẠY CHÍNH THỨC VÀ CỬA CỦA NÓ, CHI PHÍ ĐO; KHÔNG CHẠY dòng hạt 2 · 3 · 4 (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Người dùng 23/11/2026 *"đồng ý"* cho câu *"BƯỚC 295: đồng ý đọc gộp phép kiểm máy đo ở thị trường NULL không? Ngưỡng: ít nhất 85% số ô trong 2 lần sai số, độ lệch chuẩn z trong 0,7–1,5, trị tuyệt đối trung bình z dưới 0,5."* (quyết định (a)); các điều (b)–(g) của ĐO 37 là quyết định của LEADER, mang nhãn từng điều. Bảng mục 6 (kể cả hàng PT của BƯỚC 294) chép nguyên văn vào `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 37, ở commit riêng; dụng cụ `tools/chay_chinh_thuc_thi_truong_gia.py` chỉ mở dòng hạt 2 · 3 · 4 khi ĐO 37 đã ở `origin/main` và nêu nguyên văn lệnh của dòng ấy (cửa `kiem_cong`; dòng 5 không bao giờ mở; 9001 là dòng thử). **Chi phí ƯỚC LƯỢNG (dòng thử 9001): Tầng 1 ≈ 21 phút, Tầng 2 ≈ 6,4 giờ (P2 ≈ 3,5 giờ), tổng ≈ 6,8 giờ.** Hỏi sổ tay thật: ÂM (không mâu thuẫn); tự kiểm tìm một câu sổ tay bỏ sót, *"Cloud chạy hạng silver"* ở `docs/QUYET-DINH-CHO.md` Q3, đã đánh dấu 🔴. `CLAUDE.md`: ba hàng Máy local · Cloud · Actions không còn nói Silver là sự thật hiện tại. Đột biến 50 + 6 phát, hai sống sót thật ở lượt đầu đã sửa; số test 5658 → 5760. **KHÔNG chạy một thị trường nào của dòng 2 · 3 · 4.** **Việc kế:** leader soát PR (đổi luật, KHÔNG tự merge) rồi mở BƯỚC 296: chạy MỘT lần dòng 2, 3, 4 bằng đúng các lệnh của ĐO 37 và `--ket-cuc`; kết cục ghi nguyên văn kể cả TRƯỢT. Lỗi kế 207. Chi tiết: `docs/STATE.md` BƯỚC 295.

> 🧭 **22/11/2026 — BƯỚC 297: APP — Ô DEVIL'S ADVOCATE TRONG KHUNG TRANH LUẬN, VÀ `html.escape` CHO `_loi_np` VÀ `symbol`; CHỈ HIỂN THỊ.** Lời người dùng 22/11/2026: *"tiếp đi. việc nào có thể quyết thay tôi thì làm nốt luôn đi"*; hai mục dưới là quyết định của LEADER dưới lời ấy, không phải lựa chọn riêng của người dùng cho từng mục. (1) Khung tranh luận nay có MỘT ô cho MỖI phát biểu của `DevilsAdvocateAgent` (stance NEUTRAL, chỉ ở vòng 2), đứng sau ô Bull và Bear của vòng ấy, cùng khuôn và cùng `html.escape` với ô vòng của BƯỚC 285/287; câu hỏi mở của BƯỚC 285 (*"ô Devil's Advocate … có muốn thêm không"*) ĐÃ ĐÓNG; hai câu của khối BƯỚC 285 bên dưới nói ô ấy "chưa có trên app" hết đúng theo thời gian, câu cũ giữ nguyên. (2) `app.py` thoát HTML ở 10 chỗ: lớp E1 (`_loi_np`, chữ lỗi mạng ở ô "Trong phiên") và lớp E2 (`symbol`, mã người dùng gõ, 9 chỗ vào `unsafe_allow_html=True`); mã hợp lệ hiện y hệt từng byte; 6 chỗ `symbol` là markdown thường (không HTML) giữ nguyên, lớp E3 (nhãn đóng nội bộ) cũng giữ nguyên. Ô VN-INDEX ở topbar (BƯỚC 280 mục I.2): leader quyết KHÔNG làm (lợi 0,33 giây, đổi một nguồn mà `CLAUDE.md` đang mô tả). Gác `tests/test_devil_va_escape_297.py` (21 test, đột biến 20/20 đỏ trên cơ sở xanh; có gác AST đòi mọi lần dán `symbol`/`_loi_np` vào HTML phải qua `html.escape`); hai gác cũ của BƯỚC 285 đổi theo (`test_1b`, `test_2c`); số test 5637 → 5658. **Chưa dựng app lên nhìn** (màu cam của ô Devil chưa được nhìn bằng mắt). Không đổi `debate_agents.py`, `master_agent`, điểm, ngưỡng, sổ, lượt quét hay file luật. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge); BƯỚC 295 song song ghi cùng sổ, PR merge sau phải `git merge origin/main` và dựng lại hai file JSON từ dict (lỗi 170). Lỗi kế vẫn 207. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 297.

> 🧭 **21/11/2026 — BƯỚC 294: C4 — ÁP DỤNG LỰA CHỌN CỦA NGƯỜI DÙNG CHO TẦNG 2 (PHƯƠNG ÁN 2): G′ = `bo_momentum_score`, DẢI PT [7 ; 26]/100 (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Việc chọn: người dùng *"làm theo đề xuất của bạn đi, phương án nào tốt nhất thì làm"* (21/11/2026) sau khi leader nêu ba phương án của `docs/thiet-ke-c4-thi-truong-gia.md` mục 19.5 và khuyến nghị phương án 2. Thứ tự: commit KHAI TRƯỚC `981aa25` (G′, dòng hạt 1, chỉ số 600001·600002 và 600101·600102, công thức dải, năm điều kiện DỪNG) rồi mới đo. **ΔIC_true(`bo_momentum_score`) ở dòng hạt 1, 2× = +0,0331 ± 0,0029** (dòng 9001: +0,0304 ± 0,0030; lệch 0,63 sai số gộp); NULL qua phép kiểm máy đo (12/12 spec trong 2 sai số, `data_quality` 0 dòng ≠ OK); không điều kiện DỪNG nào bị chạm. **Dải PT: p = Φ(a + b·ΔIC) = 0,1600 → 99% của 100 thị trường = [7 ; 26]**; hàng PT của mục 6 nay *báo động ở NULL ≤ 12/100; G′ `QUA` ở 2× nằm trong [7 ; 26]/100* (vế NULL, R = 100 và mọi hàng khác giữ nguyên). Câu mở về bộ ba Tầng 2 (mục 19.5) ĐÃ ĐÓNG. Ghi thêm: `bo_sr_score` ở dòng 1 = +0,0347 (cao hơn G′ 0,0016, trong một sai số; G′ đã cố định trước nên không đổi); G cũ `mono_volume_score` = +0,0199 ± 0,0033 ở dòng 1 (vẫn 13% đích Tầng 1). Dải dựa trên một điểm ước (P từ 13% tới 19% ở ± 1 sai số). Dụng cụ `tools/dai_pt_tang2_thi_truong_gia.py`, bản ghi `docs/thi-truong-gia-g-phay.json`; đột biến 8/8 + 19/19 (một phát sống sót đã sửa gác); số test 5624 → 5637. Không đổi κ, tiêu chí A · B · C, `docs/TIEU-CHI-DOC-TRUOC.md`, đường thật, điểm, ngưỡng, sổ hay file luật; chỉ dòng hạt 1 (và số cũ của 9001). **Chưa làm:** Lát 5, mọi tỷ lệ PT · P3, Z′ · H′ cho K = 3. **Việc kế:** PR xếp chồng trên #339 (merge #339 rồi `git merge origin/main`, chạy lại `tools/buoc_cham_luat.py 294`); sau đó Lát 5 (chạm file luật nên hỏi sổ tay thật). Lỗi kế 207. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 294 và `docs/thiet-ke-c4-thi-truong-gia.md` mục 19.8–19.9.

> 🧭 **21/11/2026 — BƯỚC 293: C4 BƯỚC CHUẨN BỊ LÁT 5 — LỆCH LỊCH TẦNG 2 SỬA, BẢNG SỰ THẬT TẦNG 2 ĐO, CHI PHÍ CỦA VÒNG TRÊN TẦNG 2 ĐO; BỘ BA G · Z · H CỦA TẦNG 2 CHỜ NGƯỜI DÙNG QUYẾT (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Việc chọn: người dùng *"Tiếp đi"* sau khi leader đề xuất BƯỚC chuẩn bị này. (a) `thi_truong_gia.dong_thoi_gian(lech)`, mặc định 0 giữ ĐÚNG đầu ra Tầng 1; Tầng 2 ra khai 139·160·183, đọc 412·433·456, tổng 605 phiên. (c) `tools/oracle_tang2_thi_truong_gia.py` (bảng sự thật Tầng 2 bằng `_analyze` thật, dòng hạt 9001; 3.057 s ≈ 51 phút ở 12 tiến trình): **ΔIC_true(G) ở 2× = +0,0066 ± 0,0047 so với đích Tầng 1 0,1513 (4,4%)**, vì điểm đã ghi đã đọc lợi thế qua giá (IC điểm +0,1038; trend +0,1253, volume +0,1103, sr −0,1038); Z = −0,0635 (không còn ≈ 0), H = −0,0215; NULL qua phép kiểm máy đo (12/12 spec trong 2 sai số). Vế "G `QUA` ở 2× ≥ 85/100" của PT không thể đạt nguyên văn; các hàng khác không chạm. **CHỜ NGƯỜI DÙNG chọn một trong ba phương án ở `docs/thiet-ke-c4-thi-truong-gia.md` mục 19.5** (1 bỏ vế G của PT; 2 thay G bằng G′ = `bo_momentum_score` đọc theo đường cong Tầng 1 — phiên con khuyến nghị phương án này; 3 tăng κ Tầng 2 lên ≈ 0,125); BƯỚC này KHÔNG làm theo phương án nào. (b) vòng trên Tầng 2: 1,7–2,9 s một thị trường (cận trên, ba lần `cham`), chạy NGUYÊN không đổi nghĩa; Lát 5 Tầng 2 (200 thị trường) tổng ≈ 2,6 giờ, gần như toàn chấm điểm. Đột biến 33/33; số test 5569 → 5624. Không đổi đường thật, điểm, ngưỡng, sổ, đường quét hay file luật; chỉ dòng hạt 9001. **Chưa làm:** tỷ lệ nào, đo lại ΔIC_true tham chiếu trên dòng hạt khác 9001, sửa mục 6 (thuộc người dùng). **Việc kế:** leader đưa ba phương án cho người dùng; sau đó một BƯỚC viết lại hàng PT và đo lại tham chiếu, rồi Lát 5 (chạm file luật nên hỏi sổ tay thật). CI của PR #339 đỏ một lần vì một test của tôi so danh sách file THEO THỨ TỰ duyệt cây (NTFS ≠ Linux) — đã sửa, lỗi 206; lỗi kế 207. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 293 và `docs/thiet-ke-c4-thi-truong-gia.md` mục 19.

> 🧭 **21/11/2026 — BƯỚC 292: C4 LÁT 4 — TẦNG 2 QUA ĐƯỜNG ỐNG THẬT; P1 · P2 · P4 XANH TRÊN MỘT THỊ TRƯỜNG, P3 THỬ NHỎ, CHI PHÍ ĐÃ ĐO (CHỈ TRONG THỊ TRƯỜNG GIẢ).** Việc chọn: người dùng *"TIẾP ĐI"* sau khi leader nêu Lát 4. Dựng `thi_truong_gia_tang2.py` (bộ sinh OHLCV mang `z` bằng khối lượng; chấm bằng `paper_runner._analyze` thật; P1, P2, P3) và `tools/chay_tang2_thi_truong_gia.py` (dòng hạt chỉ 1 và 9001). Kết quả (dòng 9001): **P1 ĐẠT** 0/35.640 dòng (lượt đầu trượt vì lỗi bộ sinh 1e-16, đã sửa); **P2 ĐẠT** 15 lệnh thật = 15 phát lại, 0 khác biệt ở mười hai cột (8 mã × 80 phiên); P4 xanh. **Chi phí ĐÃ ĐO: 306,6 s một thị trường một tiến trình (8,6 ms/lần), 200 thị trường ~2,5 giờ ở 12 tiến trình chỉ riêng chấm điểm** (ước lượng cũ 1–1,5 giờ; máy 8 lõi vật lý). **P3 thử nhỏ, đếm không tỷ lệ:** IC `volume_score` dương 6/6 thị trường 2× và 4/6 NULL; **nhưng `trend`/`sr` có IC cùng cỡ hay lớn hơn** (lợi thế đi vào cả giá; mục 4.1 khoản 1 không còn đúng ở Tầng 2). Hai quan sát về đường thật, KHÔNG sửa: `_ANALYZE_CACHE` va chạm giữa thị trường cùng tên mã; engine hậu nghiệm đọc `sl_pattern_memory.json` từ cwd kể cả khi tắt. Hai hằng KHAI 0,4/0,3 là khai của leader, không phải người dùng. Đột biến 23/24 (một phát tương đương); số test 5500 → 5569. Không đổi đường thật, `thi_truong_gia.py`, điểm, ngưỡng, sổ, đường quét hay file luật. **Chưa làm:** tỷ lệ nào (Lát 5), chi phí của vòng trên Tầng 2; chưa đọc CI. **Việc kế:** BƯỚC chuẩn bị trước Lát 5 (lệch lịch 250 phiên: ngày khai 128·150·172 → 139·160·183, tổng 594 → 605; chi phí vòng; G·Z·H của Tầng 2); PR xếp chồng trên #337, KHÔNG tự merge. Lỗi kế 206. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 292 và `docs/thiet-ke-c4-thi-truong-gia.md` mục 18.

> 🧭 **21/11/2026 — BƯỚC 291: TRẦN THỜI GIAN CỦA JOB `kiem-dinh` NỚI TỪ 30 LÊN 45 PHÚT.** Lượt `pull_request` của PR #336 (run 44853923747, lượt 1) bị GitHub huỷ ở đúng 30 phút (không test nào đỏ); lượt `push` cùng commit `64623c2` xanh sau 28,7 phút. Người dùng chọn *"Nới trần lên 45 phút (Recommended)"*. Số đo thời gian và lệnh đo ở `docs/STATE.md` BƯỚC 291. Gác mới: `tests/test_bo_cong_khop_CI.py::test_TRAN_job_kiem_dinh_khong_duoc_ha_duoi_45_phut`. Nhánh `ci/noi-tran-45-291` xếp chồng trên #336 (PR #336 merge xong thì `git merge origin/main`). Đề xuất "chỉ chạy trên push" vẫn là quyết định MỞ của người dùng, BƯỚC này không chạm nó.

> 🧭 **21/11/2026 — BƯỚC 290: C4 LÁT 3 — VÒNG HỌC KHÉP KÍN TRÊN TẦNG 1 (CHỈ TRONG THỊ TRƯỜNG GIẢ; MỘT THỊ TRƯỜNG MẪU, KHÔNG CÓ TỶ LỆ).** Việc chọn: người dùng *"C4 Lát 3 (Recommended)"* (21/11/2026). Dựng `vong_hoc_gia.py` (bộ đề xuất cơ sở `de_xuat`, sổ ứng viên giả, `nang_cap` một đời, huỷ ứng viên đang chờ với K vẫn đếm, kiểm tiến-về-trước, `chay_vong`; bước xác nhận là `cham_xac_nhan.cham` THẬT) và dụng cụ `tools/chay_vong_thi_truong_gia.py` (`chay-vong`; dòng hạt chỉ 1 và 9001, dòng 2–5 nổ). Thị trường mẫu (dòng 9001, chỉ số 1, mức 2×; `docs/vong-hoc-thi-truong-gia-mau.md`): đề xuất xếp `mono_volume_score` đầu (Δ +0,159), DX1 đọc phiên 401 → QUA (p 5e-11), nâng cấp hiệu lực từ phiên 402, DX2 và DX3 bị huỷ, ΔIC thực hiện tiến-về-trước +0,154; oracle (đọc sau): spec mang lợi thế được chọn đúng, hai spec khai sau thật chỉ +0,022 và +0,024. **Một thị trường, không tỷ lệ — không phải kết quả.** Một chỗ đặc tả mơ hồ (bộ đề xuất thấy 104 hay 106 phiên có nhãn): leader chọn cách chặt (104) ngày 21/11, KHÔNG phải quyết định của người dùng (`docs/thiet-ke-c4-thi-truong-gia.md` mục 17 khoản 1). Gác 5.4 và G2 · G4 · G6 · G7: `tests/test_vong_hoc_thi_truong_gia.py` (112 test, đột biến 52/53, một phát tương đương); số test 5386 → 5498. Không đổi `thi_truong_gia.py`, `cham_*`, `master_agent`, điểm, ngưỡng, sổ, đường quét hay file luật. **Chưa làm:** Tầng 2 (Lát 4), tiêu chí và lượt chạy chính (Lát 5, chạm file luật nên hỏi sổ tay thật); chưa đọc CI. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge); Lát 4. Lỗi kế 206. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 290.

> 🧭 **20/11/2026 — BƯỚC 289: C4 LÁT 2 — HIỆU CHUẨN MDE₈₀ VÀ ĐƯỜNG CONG LỰC TRÊN THỊ TRƯỜNG GIẢ (CHỈ DÒNG HẠT 1).** Việc chọn là của leader sau lời người dùng *"tiếp đi"* (Lát kế của C4 trên đường v1.0, không cần quyết định mới; Q1–Q7 đã chốt 06–07/11). Kết quả (`docs/thi-truong-gia-hieu-chuan.json`; đọc lại bằng `./.venv/Scripts/python.exe -X utf8 tools/hieu_chuan_thi_truong_gia.py --in-bang`): **MDE₈₀(K = 3, W = 252, M = 60) = ΔIC_true(G) 0,0756** (κ = 0,01982; bootstrap sai số 0,0007; nhiễu oracle ~1,3%); bốn mức 0× · 0,5× · 1× · 2× ở κ = 0 · 0,00960 · 0,01982 · 0,04459, lệch so với mục tiêu −5,3% · −3,1% · −2,5% trên mẫu oracle độc lập (**cả bốn trong ±10%**); lực đo 21,8% · 79,0% (316/400, trong dải 99% [299 ; 340]) · 100%; **NULL smoke 24/500 thị trường có ≥ 1 báo động (4,8%; ngưỡng B1 7,5% → ĐẠT)**. Ở 5.200 thị trường có lợi thế H không bao giờ `QUA` (B4) và Z báo động 2,19% (B3 ≤ 5%). Chạy `--chay`: 954,5 s (14 tiến trình); chạy lại `--kiem`: OK, mã thoát 0 (1259.6 s, 8 tiến trình; cùng bảng). Máy chặn dòng hạt 2–4 (dụng cụ nổ với mọi dòng khác 1, kể cả file kết quả bị sửa; không thị trường nào của dòng 2–4 được sinh). Gác `tests/test_hieu_chuan_thi_truong_gia.py` (90 test, đột biến 41/42, một phát tương đương); số test 5296 → 5386. **Mở lỗi 205** (một lượt đục báo "37/37 đỏ" trên baseline ĐỎ — máy chưa chặn, đề xuất `dot_bien_bo` tự kiểm baseline). Lát 2 phát hiện hai chỗ đặc tả sai (dải ngày giả tới 2102, không phải 2100; oracle một mẫu không đủ): `docs/thiet-ke-c4-thi-truong-gia.md` mục 16. **Chưa làm:** Tầng 2, bộ đề xuất, nâng cấp, gác G2 · G4 · G6 · G7 (Lát 3–5); chưa đọc CI. Không đổi `thi_truong_gia.py`, điểm, ngưỡng, sổ, đường quét hay file luật. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge); Lát 3 (vòng học khép kín trên Tầng 1). Lỗi kế 206. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 289.

> 🧭 **20/11/2026 — BƯỚC 288: MỘT LƯỢT TẢI GIÁ 1.583 NGÀY CHO BIỂU ĐỒ NGÀY, Ô DOW VÀ NẾN TUẦN/THÁNG; NẾN NGÀY/DOW CỦA APP GIỐNG HỆT NẾN `run_daily` CHẤM.** Người dùng chọn phương án C: *"C: một lượt Entrade (Recommended)"* sau khi thấy *"Nhanh thêm 1,48 s. Nến ngày và ô Dow giữ y nguyên. Nến tuần/tháng chuyển sang nguồn Entrade (chỉ để xem): khoảng 26% số nến lệch giá đóng cửa trên 5 đồng, lớn nhất 1.300 đồng; ba cặp nến tháng 4/2023 bị bỏ trùng sai."* ĐO (mạng thật, 71 mã, một IP nhà): ước lượng *"nhanh thêm khoảng 2,4 giây"* của BƯỚC 280/leader SAI — 2,4–2,5 s là TỔNG khối biểu đồ 3 khung; tiết kiệm thật 1,48 s ở đường dữ liệu và `S col_chart` 2,51 s → 1,00 s ở AppTest (mở lần đầu 11,60 s → 9,53 s; đổi mã 3,55 s → 1,95 s). Entrade trả hai nến một ngày ở 67/71 mã trong cửa sổ 1.583 ngày (ba ngày: 27/12/2022, 07/04/2023, 10/04/2023; 70 cặp) và 0/71 trong cửa sổ quét. Nay `nguon_gia_cong_khai.chuoi_cho_app` đặt Entrade KHỬ TRÙNG (giữ nến khối lượng lớn hơn; PHỎNG ĐOÁN, sai ở ba cặp AAA 10/04/2023 · DHG và MSR 07/04/2023) đứng đầu chuỗi CHỈ cho đường biểu đồ của app; `CHUOI_CO_PHIEU`/`CHUOI_CHI_SO`, `collect` mặc định, `run_daily` và `backtest/data.py::fetch_one` KHÔNG đổi một byte (gác AST toàn repo). Lượt mạng THẬT: `tools/doi_chieu_gop_cua_so_288.py` → nến Dow (785) và biểu đồ (131) của app **71/71 mã giống từng byte** nến `run_daily` chấm; nến tuần/tháng của cổ phiếu đổi nguồn từ VNDirect sang Entrade (chỉ để hiện, có ghi chú dưới chart; không vào điểm — lệnh grep ở STATE mục E). Gác `tests/test_gop_cua_so_288.py` (29 test, đột biến 29/29 đỏ); số test 5267 → 5296. **Chưa dựng app lên nhìn; Cloud chưa đo.** **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge); câu hỏi 2 của BƯỚC 280 (ô VN-INDEX topbar) vẫn mở. Lỗi kế vẫn 205. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 288 và `docs/do-toc-do-app-288/`.

> 🧭 **20/11/2026 — BƯỚC 287: BỎ TIN TRÙNG TRONG MỘT NHÓM CỦA GÓI TIN; THOÁT HTML Ở Ô PHÁT BIỂU TRANH LUẬN.** Việc chọn là của leader sau lời người dùng *"tiếp đi"*. ĐO (mạng thật, 6 mã VCB ACB HPG FPT SSI TNG): Google News lặp 0–3 bài mỗi mã, mọi cặp cùng tiêu đề + đường dẫn + nguồn (0 cặp cùng tiêu đề khác nguồn hay khác đường dẫn), nằm GIỮA ba câu hỏi theo mã chứ không trong một câu. Nay `news_collectors.NewsOrchestrator.collect_and_handoff` bỏ bản trùng TRONG từng nhóm (luật: cùng đường dẫn; không có thì cùng tiêu đề chuẩn hoá và cùng nguồn), trước khi đếm `total_articles`; điểm tin nhích ≤ 0,04 điểm, nhãn không đổi, và tin không vào `pre_debate_score`. **Còn nguyên và KHÔNG sửa:** 24 bài mỗi mã lặp GIỮA các nhóm (một địa chỉ RSS gắn cho nhiều ngành; gộp là đổi cách chấm điểm tin) — việc cho người dùng quyết. Ô Bull/Bear của khung tranh luận qua `html.escape`: chữ NGOÀI (tiêu đề tin) không tới được phát biểu hôm nay (tranh luận chỉ đọc sáu nhãn đóng và số), nhưng 40/560 phát biểu đã mang `&` (chuỗi viết cứng) và đường dán trước đó là thô. Danh sách các chỗ khác của `app.py` dán chữ không thoát, đáng chú ý nhất `_loi_np` (chữ lỗi mạng ở ô "Trong phiên"): `docs/STATE.md` BƯỚC 287 mục E. Gác `tests/test_tin_trung_va_escape_287.py` (13 test, đột biến 17/17 đỏ); số test 5254 → 5267. **Chưa dựng app lên nhìn.** Không đổi `debate_agents.py`, `master_agent`, "Dòng tiền lớn", `paper_*`, `run_daily`, `sheets_store`, cách chấm điểm tin, nguồn thu, file luật. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge). Lỗi kế vẫn 205. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 287.

> 🧭 **20/11/2026 — BƯỚC 286: RÀ MỌI ĐƯỜNG CÒN NHẮC TỚI `vnstock` KHI NÓ VẮNG; KHÔNG ĐƯỜNG SẢN XUẤT NÀO SẬP, SỬA CHỮ VÀ MỘT SCRIPT TAY.** Người dùng quyết (20/11/2026), câu hỏi của leader *"Việc sản phẩm kế tiếp (BƯỚC 286) làm gì? … vnstock đã bị bỏ khỏi requirements.txt từ 11/11, mà mã vẫn còn 34 dòng import vnstock ở 19 tệp … Đường nào còn gọi thì sẽ hỏng trên Cloud/Actions."*: *"Rà chỗ còn gọi vnstock (Recommended)"*; gói Silver của hãng (hết 22/11/2026): *"Không gia hạn nữa"*; hộp "🎫 Gói vnstock" ở app: *"Đổi chữ, giữ ô (Recommended)"*; `financial_collector.py`: *"Giữ nguyên (Recommended)"*. ĐO bằng CHẠY dưới bộ chặn `sys.meta_path` (không gỡ gì khỏi `.venv`, 0 lần chạm mạng): 34 dòng grep = 13 dòng nhập module của chính repo + 21 dòng nhập gói hãng; **không đường sản xuất nào sập** (BƯỚC 267 đã bọc `try` và đã có gác AST); 7 dòng chỉ nói SAI nguyên nhân (đổ cho khoá API khi gói vắng) và `fetch_fundamentals.py` (chạy tay) ném traceback. Nay hộp "Gói vnstock" ở thanh bên XÁM, ghi *"vnstock không còn cài ở đây"* (không `?`, không dòng cam; tab Sức khoẻ đổi theo; kiểm bằng chạy chính khối AST của `app.py`), chú thích Agent Cơ Bản nói đúng, `fetch_fundamentals.py` thoát mã 2 một dòng. Gác `tests/test_vnstock_vang_286.py` (26 test, đột biến 18/18 đỏ sau khi sửa hai gác lỏng) gồm gác AST toàn repo với danh sách cho phép tường minh (các script đo lịch sử `tools/do10` · `do13` · `do22` · `do26` và hai hàm trợ giúp). Số test 5228 → 5254. Kèm bản đọc lịch quét 10 ngày của BƯỚC 256: 2 ngày không có lượt `schedule` xanh (09 và 10/11, cùng nguyên nhân: kho hãng đóng ở bước `pip install`), 0 lượt tạo trước 08:35 UTC, trễ 7,4–10,6 giờ; 14/14 lượt `schedule` từ 11/11 xanh. **Không đổi** điểm, ngưỡng, sổ, đường quét, `financial_collector.py`, `kiem-dinh.yml`, `CLAUDE.md` (hàng Cloud *silver* ở `CLAUDE.md` còn đó và hết đúng theo thời gian từ 22/11; sửa nó là chạm file luật). BƯỚC 265 (vnstock 6) vẫn TẠM ĐỖ, không huỷ. **Chưa dựng app lên nhìn.** **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge). Lỗi kế vẫn 205. Chi tiết, lệnh, giả thuyết bị bác: `docs/STATE.md` BƯỚC 286.

> 🧭 **19/11/2026 — BƯỚC 285: KHUNG TRANH LUẬN TRÊN APP HIỆN ĐÚNG TỪNG VÒNG; CHỈ HIỂN THỊ.** Người dùng quyết (19/11/2026), câu hỏi của leader *"Khung tranh luận trên app hiện sai vòng: ô "🐂 Bull — Vòng 2" thực ra hiện lời của vòng cuối (vòng 3 ghi đè vòng 2), ô Bear cũng vậy. Phiên con mới đọc mã, chưa chạy trên kết quả thật. Có sửa không?"*: *"Sửa: hiện đúng từng vòng (Recommended)"*; và *"Giữ nguyên (Recommended)"* cho ô "Dòng tiền lớn" (KHÔNG đổi). Chạy `DebateModerator` trên dữ liệu dựng xác nhận lỗi: ô "Bull — Vòng 2" hiện Bull vòng 3, ô Bear hiện Bear vòng 3, Bear vòng 1 và 2 và Bull vòng 2 không hiện ở đâu. Nay `app.py` dựng MỘT ô cho MỖI phát biểu Bull/Bear của mỗi vòng (*"… — Vòng n"*, n từ `enumerate(rounds, start=1)`), ô Master Strategy giữ nguyên và đứng sau các ô vòng, tiêu đề số vòng của BƯỚC 284 giữ. Gác `tests/test_vong_tranh_luan_285.py` (9 test; 9/9 đỏ trên `app.py` cũ; đột biến 21/21 đỏ); số test 5219 → 5228. **Chưa dựng app lên nhìn.** Câu hỏi người dùng: ô Devil's Advocate (vòng 2) chưa có trên app, có muốn thêm không. Không đổi `debate_agents.py`, điểm, ngưỡng, ô "Dòng tiền lớn", sổ, lượt quét hay kết luận đo; không sửa file luật. Hai câu của khối BƯỚC 284 bên dưới (*"Phát hiện phụ KHÔNG sửa: ô Bull — Vòng 2 …"* và *"người dùng quyết có sửa ô Vòng 2"*) hết đúng theo thời gian; câu cũ giữ nguyên. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge). Lỗi kế vẫn 205. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 285.

> 🧭 **19/11/2026 — BƯỚC 284: SỬA SÁU CHỖ APP HIỆN SAI ĐIỀU NÓ ĐANG LÀM; CHỈ HIỂN THỊ.** Leader chọn việc này (người dùng 19/11/2026: *"tiếp đi"* sau câu *"Bạn muốn làm tiếp việc gì?"*; leader đã nêu *"Sửa lỗi hiển thị app Streamlit"* trong các lựa chọn buổi sáng — diễn giải của leader). Sáu chỗ (bản kiểm kê `KE-MAN-HINH.md` mục 0.1): gỡ ô chọn *"Chế độ phân bổ vốn"* (biến `capital_mode` không ai đọc); bỏ bốn giờ gõ tay `10:45` · `10:46` · `10:47` · `14:05` ở khung tranh luận và số vòng gõ tay (nay `len(rounds)`, không vòng thì không số); tiêu đề biểu đồ *"Khung D1 — nến chốt từ 15:30 ICT"* suy từ `data_quality.GIO_NEN_DA_DONG` (chữ cũ 15:00 lệch hằng số 30 phút); ô *"KL Trung Binh"* tính trên đúng 20 phiên như nhãn (`avg_vol_20`; `avg_vol` cả khung giữ nguyên vì còn là mẫu số của ô "Dòng tiền lớn"); ba chú thích *"làm mới mỗi 5 phút"* đọc `TTL_DOC_APP // 60` (30 phút, giá trị hằng số không đổi); chú thích HTML ở chân trang thành chú thích Python; địa chỉ tin tiếng Anh dùng `quote_plus(symbol)` (FPT · VNM · HPG giống từng byte). Gác `tests/test_sua_hien_thi_app_284.py` (9 test, đột biến 23/23 đỏ); số test 5210 → 5219. **Chưa dựng app lên nhìn.** Phát hiện phụ KHÔNG sửa: ô "🐂 Bull — Vòng 2" đang hiện phát biểu của vòng CUỐI (đọc mã, chưa chạy). Không đổi điểm, phân tích, sổ, lượt quét hay kết luận đo; không sửa file luật. **Việc kế:** leader đọc CI rồi quyết định merge (PR này KHÔNG tự merge); người dùng quyết có sửa ô "Vòng 2" và ô "Dòng tiền lớn". Lỗi kế vẫn 205. Chi tiết, lệnh, điều chưa kiểm: `docs/STATE.md` BƯỚC 284.

> 🧭 **19/11/2026 — BƯỚC 283: soát định kỳ 18 (đúng hạn) + ĐO 27 lượt đọc 7.** 85 lời khai mở lại và phán bằng lệnh chạy hôm nay: 64 THẬT · 12 SAI · 9 SAI MỘT PHẦN (77 lời khai cũ giữ nguyên tiền tố phán quyết của lượt 17, tám lời khai mới); 100 câu ngoài tầm công cụ chính: 69 THẬT · 0 SAI · 10 SAI MỘT PHẦN · 21 KHÔNG KIỂM (số KHÔNG KIỂM cao vì phần lớn là nhật ký đo của BƯỚC 269–282: mạng, Sheets, IP, lượt cổng). Không sửa file luật. **ĐO 27 lượt 7: CHƯA ĐỦ** — quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT); băm sổ GIỐNG lượt 6 (không lệnh mới từ 12/11); lịch đọc được 39/54 mã (lượt 6: 43/54); #128 TCB không đọc được lịch lần thứ ba liên tiếp (cả truy vấn ngắn ngoài lượt cũng hết giờ lần này). Dụng cụ giữ ngoài repo (người dùng 12/11: *"Giữ script ngoài repo cho lượt 7 (Recommended)"*). Sổ tay: BƯỚC không đổi luật hay kết luận đo nên mục `BƯỚC 283` khai `khong_bat_buoc_vi`; độ tươi đo bằng nhãn (24 nguồn: 20 TƯƠI · 4 CŨ), leader làm tươi bốn nguồn về `@fe269f2` (CLAUDE.md · HANDOFF.md · STATE khúc 7/7 · TIEU-CHI-DOC-TRUOC.md), đo độ đọc trọn khúc mới (ĐẠT) rồi xoá bốn bản cũ theo người dùng *"Xoá 4 bản cũ, sau khi đo bản mới (Recommended)"*: 24/24 TƯƠI so với `main`. Chi tiết, lệnh, câu hỏi chờ người dùng: `docs/STATE.md` BƯỚC 283. **Việc kế:** lượt soát 19 và lượt đọc 8 vào 26/11/2026.
>
> ⚠️ **19/11/2026 (BƯỚC 283, soát 18): các câu sau của các khối 🧭 BƯỚC 268 · 270 · 272 · 278 · 279 · 281 · 282 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) Khối BƯỚC 282 · 281 · 279: *"PR này KHÔNG tự merge"* / *"leader đọc CI một lần rồi merge"* — đã merge: #328 (`fe269f2`, 17/11) · #327 (`e7efad6`) · #325 (`485e8ed`). (2) Khối BƯỚC 279: *"gác `tests/test_sua_nguon_tin_279.py` (28 test …)"* — nay 26 test (BƯỚC 280 sửa gác; `pytest tests/test_sua_nguon_tin_279.py -q` → 26 passed). (3) Khối BƯỚC 278: *"CHƯA sửa gói tin"*, *"BẢNG SÁU ỨNG VIÊN THAY THẾ CHỜ NGƯỜI DÙNG DUYỆT"*, *"Câu hỏi chờ người dùng (mục D …)"* và *"Việc kế: BƯỚC 279 áp ứng viên được duyệt"* — người dùng duyệt và BƯỚC 279 đã áp (16/11); *"hiệu git so với main rỗng cho news_collectors và app"* đúng lúc ghi, nay `news_collectors.py` · `app.py` đã đổi ở BƯỚC 279–281. (4) Khối BƯỚC 272: *"mã chỉnh thang đã vào repo nhưng ĐƯỜNG THẬT TẮT; ĐO 36 (sửa dụng cụ) đã KÝ, chưa chạy"*, *"không ai trong đường quét gọi chúng (gác AST)"*, *"BƯỚC 273 chạy ĐO 36 (MỘT lần)"* — ĐO 36 chạy ở BƯỚC 273 (kết cục A) và `run_daily` gọi `chinh_thang_mot_ma` từ BƯỚC 276 (`run_daily.py` :581; ô ⚠️ BƯỚC 276 nói cùng điều ở mục (5)). (5) Khối BƯỚC 270: *"Người dùng còn phải trả lời ba câu ở mục Câu hỏi chờ người dùng"* — đã trả lời cả ba ngày 12/11/2026 (STATE BƯỚC 271, *Ba quyết định của người dùng*). (6) Khối BƯỚC 268: *"Còn chữ "vnstock" hết đúng ở `app.py` :2425 · :2626 và hai sơ đồ SVG (chưa sửa)"* — đã sửa ở BƯỚC 269 (commit `ec0388a`; `git grep -n -E 'giá vnstock|VNStock \+ TradingView|Giá ngày \(vnstock\)' -- app.py docs/hinh` → không dòng).

> 🧭 **16/11/2026 — BƯỚC 282: LỆNH CHỜ KHỚP QUA NGÀY GDKHQ ĐƯỢC CHỈNH THANG GIÁ (MODULE MỚI `chinh_lenh_cho.py`); SỔ THẬT HIỆN 0 LỆNH CHỜ, CHƯA CA NÀO CHẠY THẬT.** Người dùng 16/11/2026 (hai hộp hỏi do LEADER soạn; chữ câu hỏi và chữ dưới nhãn là lời của leader): *"Lệnh chờ qua ngày GDKHQ (Recommended)"* rồi, sau đợt 1 chỉ đọc, *"D1: chỉnh giá lệnh chờ (Recommended)"*. Lỗi đã chỉ ra (dựng trong bộ nhớ, không sổ thật): lệnh `PENDING` mang cắt lỗ và chốt lời ở thang lúc quét; nếu nến khớp là ngày GDKHQ thì giá khớp đúng nhưng cắt lỗ còn thang cũ, cao hơn giá mới, nên phiên kế bị `STOP_LOSS` GIẢ và nhãn Q14 nói `SACH` (lệnh ở lại mẫu C5 và bộ nhớ học). Sửa: hệ số f = `ke_hoach.gia_dong` (giá đóng cửa ngày tín hiệu, thang lúc quét) ÷ giá đóng cửa ngày ấy đã điều chỉnh; f > 1 + `NGUONG_LECH` thì chia cắt lỗ và chốt lời cho f, ghi dấu vào `nhat_ky.boi_canh` (chống chia hai lần); thiếu dữ liệu thì để nguyên và in `##[warning]chỉnh lệnh chờ`. `run_daily` gọi sau `chinh_thang_mot_ma`, trước `run_session`. Không huỷ lệnh theo gap, không đổi `chinh_thang_gia.py` (blob ghim). **Leader quyết (không phải người dùng):** không ĐO mới; không sửa `CLAUDE.md` (mục BƯỚC 276 vẫn đúng cho lệnh MỞ). Sổ thật khi đo: 133 lệnh đều đã đóng, 0 chờ, 0 mở; ước lượng THÔ vài ca mỗi năm (3 sự kiện, n = 3). Gác `tests/test_chinh_lenh_cho.py` (28 test, đột biến 27/27 đỏ). **Việc kế:** leader đọc CI một lần rồi quyết định merge (PR này KHÔNG tự merge); lượt quét thật kế có lệnh chờ lúc nguồn đã điều chỉnh: tìm *"🔧 chỉnh lệnh chờ"* trong log Actions. Lỗi kế vẫn 205. Chi tiết, lệnh và điều chưa đo: `docs/STATE.md` BƯỚC 282.

> ⚠️ **16/11/2026 (BƯỚC 282): hai câu của khối 🧭 BƯỚC 276 ngay dưới và dòng *"KHÔNG làm"* của docstring `chinh_thang_gia.py` đúng theo thời gian; câu cũ giữ nguyên.** *"Lệnh `PENDING` vẫn ở danh sách chờ."* — BƯỚC 282 đã làm (module khác, bộ 276 vẫn không chỉnh `PENDING`). Câu *"Cửa sổ chờ chỉ vài phiên"* của hộp 12/11 (STATE BƯỚC 272): thật ra MỘT phiên (STATE BƯỚC 282 mục B). Dòng *"KHÔNG làm: … lệnh `PENDING` …"* trong docstring `chinh_thang_gia.py` vẫn đúng cho CHÍNH file ấy; hệ thống có thêm `chinh_lenh_cho.py` (file ghim blob nên không sửa chữ).

> 🧭 **16/11/2026 — BƯỚC 281: NHÓM NGÀNH HÀNG KHÔNG & LOGISTICS CÓ LẠI TIN (HAI NGUỒN BÁO XÂY DỰNG); TIN CỦA NHÓM CHỈ HIỆN, KHÔNG VÀO ĐIỂM.** Người dùng 16/11/2026 (hộp hỏi do LEADER soạn; chữ câu hỏi là lời của leader): *"Thêm 1 và 2 (Recommended)"* — (1) `baoxaydung.vn/rss/giao-thong/hang-khong.rss`, (2) `baoxaydung.vn/rss/giao-thong/hang-hai.rss`; hai nguồn nước ngoài (Seatrade Maritime, Air Cargo News) người dùng không chọn. Việc coi *"tiếp đi"* là chấp thuận tìm nguồn là DIỄN GIẢI của leader. Mã: đúng hai dòng vào `aviation_logistics` (`news_collectors.py`, 41 → 43 dòng khai). Tìm nguồn: 107 địa chỉ khác nhau tải một lần với User-Agent sản xuất, trang mục của 12 tờ báo không có mục hàng không/cảng/logistics; chỉ Báo Xây dựng có (7/10 và 6/10 tiêu đề đầu đúng chủ đề). Gói tin thật (HVN ACV VSC ACB × 3 vòng): nhóm **0 → 8 bài** ở cả 12 cặp, `total_articles` +8; **`news_score` KHÔNG đổi vì nguồn mới** (đúng như đã biết: `news_sentiment_agent.py:138` chỉ lấy bốn nhóm khác vào điểm, `master_agent.py:178-184` giữ `news_norm` chỉ để hiển thị) — điểm có nhích 0,1–0,4 ở vòng 2 và 3 do ThanhNien hỏng một lượt và tiêu đề quốc tế đổi, cây cũ cũng nhích. **Thời gian tải lạnh: ba cặp đầu mới chậm hơn cũ 2,5–2,8 s, các cặp sau +0,0…+0,2 s; nguyên nhân chưa rõ** (nếu nguồn chậm ở Cloud thì lượt mở đầu chậm đi, ngược chiều một phần BƯỚC 280). Gác `tests/test_nguon_hang_khong_281.py` (15 test, đột biến 11/11 đỏ; gác cũ 7/7 đỏ). Đo từ MỘT IP nhà; chưa đo từ Cloud/Actions. Không câu hỏi chờ. Việc kế: leader đọc CI một lần rồi merge PR (PR này KHÔNG tự merge); sau đó đo lại thời gian lạnh từ nơi chạy thật nếu người dùng quan tâm tới tốc độ. Chi tiết: `docs/STATE.md` BƯỚC 281, `docs/do-nguon-hang-khong-281/`.

> ⚠️ **16/11/2026 (BƯỚC 281): một câu của khối 🧭 BƯỚC 279 ngay dưới đúng theo thời gian; câu cũ giữ nguyên.** *"Nhóm ngành Hàng không & Logistics nay không còn nguồn nào (0 bài, như trước)"* — BƯỚC 281 đã thêm hai nguồn baoxaydung.vn (nhóm có 8 bài mỗi lượt, tối đa 4 bài mỗi nguồn).

> 🧭 **16/11/2026 — BƯỚC 280: APP NHANH HƠN LẦN NỮA, KHÔNG ĐỔI ĐIỂM, SỔ HAY ĐƯỜNG QUÉT; HAI VIỆC NGƯỜI DÙNG CHỌN ĐƯỢC LÀM MỘT PHẦN VÀ CÓ CÂU HỎI CHỜ.** Người dùng 16/11/2026 ~11:20 (hai hộp hỏi do LEADER soạn; chữ câu hỏi và chữ dưới nhãn là lời của leader): *"Gộp đọc Sheets 1 lệnh,Chỉ đọc phần gần đây của decisions,Mỗi mã tải giá một lần"* và *"Bỏ investing.com (Recommended)"*. Làm: (A) đọc năm tab Sheets bằng MỘT `values_batch_get`; (B) `decisions` đọc MỌI dòng nhưng chỉ 8 cột đầu (4,35 MB thay 29,8 MB; người dùng duyệt) — KHÔNG làm "chỉ phần gần đây" vì cả ba chỗ app dùng cần lịch sử đủ và thứ tự dòng không phải thứ tự ngày; (C) biểu đồ ngày và ô Dow chung MỘT lượt tải giá, cắt khung — chỉ gộp được HAI trong BA lượt vì cửa sổ 1.583 ngày (nến tuần/tháng) do một NGUỒN GIÁ KHÁC phục vụ (Entrade bị bỏ, VNDirect thế chỗ, giá làm tròn khác), golden cũ/mới BẰNG NHAU trên 11 mã + VN-INDEX; (D) bỏ hai địa chỉ investing.com (đảo MỘT PHẦN quyết định 4 của BƯỚC 279; gói tin 3 mã × 2 vòng: 192 bài, điểm tin app giống hệt). Đo trên MÁY NÀY giả lập Cloud (không phải Cloud), 3 lượt xen kẽ, trung vị: mở lần đầu **15,74 → 10,95 s**, đổi mã **4,03 → 3,41 s**, chạy lại ấm không đổi (~0,5 s); đọc Sheets 3,51 → 0,92 s. Người dùng đã duyệt cách đọc `decisions` (*"Đọc đủ dòng, chỉ 8 cột (Recommended)"*, hộp hỏi do leader soạn). **Câu hỏi chờ người dùng (mục I của `docs/STATE.md` BƯỚC 280):** có làm nến tuần/tháng (cần sửa chuỗi nguồn giá, một BƯỚC có ĐO riêng) và ô VN-INDEX topbar. Không đổi luật nên không sửa `CLAUDE.md`. **Việc kế:** leader đọc CI một lần rồi quyết định merge (PR này KHÔNG tự merge). Lỗi kế vẫn 205. Chi tiết, lệnh, bảng trước/sau: `docs/STATE.md` BƯỚC 280 và thư mục `docs/do-toc-do-app-280`.

> ⚠️ **16/11/2026 (BƯỚC 280): hai câu của khối 🧭 BƯỚC 279 ngay dưới đúng theo thời gian; câu cũ giữ nguyên.** *"giữ nguyên … investing.com (hai địa chỉ)"* — hai địa chỉ investing.com đã bị XOÁ ở BƯỚC 280 theo lựa chọn *"Bỏ investing.com (Recommended)"* (ba nguồn chưa rõ còn lại giữ nguyên). *"điểm tin app `news_score` 49,11 → 48,88 …"* là số đo của BƯỚC 279; ở BƯỚC 280 điểm tin không đổi trên 3 mã (Investing.com không tải được lần nào trong lượt đo).

> 🧭 **16/11/2026 — BƯỚC 279: DANH SÁCH NGUỒN TIN ĐÃ SỬA THEO BỐN QUYẾT ĐỊNH CỦA NGƯỜI DÙNG; ĐIỂM TIN TRÊN APP CÓ THỂ ĐỔI (NHÍCH XUỐNG NHẸ, 0,1–0,3 TRÊN THANG 100).** Người dùng 16/11/2026 ~08:48 (bốn hộp hỏi do LEADER soạn; chữ câu hỏi và chữ dưới nhãn là lời của leader): *"Thay cả 4 (Recommended)"* · *"Dùng kinh-te-so (Recommended)"* · *"Bỏ dòng trùng (Recommended)"* · *"Xoá chết hẳn, giữ 4 nguồn chưa rõ (Recommended)"*. Mã (`news_collectors.py`, 68 → 43 dòng khai, chỉ các danh sách): đổi 5 địa chỉ chết sang địa chỉ còn sống (cafef ngân hàng, vietstock chứng khoán và ngân hàng, just-style, cafef công nghệ → kinh tế số), bỏ dòng cafef chung-khoan trùng của nhóm ngành chứng khoán, xoá 21 địa chỉ chết hẳn (Reuters ×4, Yahoo, NDH, IMF, World Bank, SBV, MOF, vnexpress chứng khoán, batdongsan, steelorbis, simpleflying và bảy mục ngành cafef); giữ baodautu · agweb · fiercepharma · investing.com (hai địa chỉ). Sáng 16/11 cả 22 địa chỉ xoá đều `dead_url`, `dead_host` hoặc `moved_to_html`, không địa chỉ nào `ok`. Đo gói tin thật, 8 mã, xen kẽ cũ-mới ×3: `total_articles` 160/165 → 197/192 (bài của nguồn mới gần như toàn trung tính nên chỉ pha loãng), điểm tin app `news_score` **49,11 → 48,88** (vòng 1) · **49,21 → 49,08** (vòng 2 và 3) — XUỐNG 0,1–0,3 trên cả 24 cặp, khoảng 0,0–0,1 nếu loại Investing.com chập chờn khỏi cả hai nhánh; thời gian tải lạnh trung vị 5,60 → 4,76 giây. Điểm cuối, ngưỡng mua, sổ ảo, đường quét và backtest KHÔNG đổi (AST chạy lại, y hệt BƯỚC 277). **Nhóm ngành Hàng không & Logistics nay không còn nguồn nào (0 bài, như trước)**; tìm nguồn thay là việc sau. Gác `tests/test_sua_nguon_tin_279.py` (28 test; đột biến 35/35 đỏ); gác "không khai lặp" của brief được THAY bằng bảng đếm số lần khai lặp có từ trước (nguyên nhân ở STATE). **IP của Actions và Cloud CHƯA đo.** Không đổi luật nên không sửa `CLAUDE.md`. **Việc kế:** leader đọc CI một lần rồi merge (PR này KHÔNG tự merge). Lỗi kế vẫn 205. Chi tiết, lệnh và bảng: `docs/STATE.md` BƯỚC 279 và thư mục `docs/do-nguon-tin-279`.

> ⚠️ **16/11/2026 (BƯỚC 279): ba câu của khối 🧭 BƯỚC 278 ngay dưới đúng theo thời gian; câu cũ giữ nguyên.** *"CHƯA SỬA GÓI TIN"* và *"BẢNG SÁU ỨNG VIÊN THAY THẾ CHỜ NGƯỜI DÙNG DUYỆT"* — người dùng đã duyệt cùng ngày và BƯỚC 279 đã áp (khối trên). *"Việc kế: BƯỚC 279 áp ứng viên được duyệt"* — đã làm.

> 🧭 **16/11/2026 — BƯỚC 278: CHẨN ĐOÁN 77 ĐỊA CHỈ NGUỒN TIN XONG, CHƯA SỬA GÓI TIN; BẢNG SÁU ỨNG VIÊN THAY THẾ CHỜ NGƯỜI DÙNG DUYỆT.** Người dùng 13/11/2026: *"đồng ý cả 3 đề xuất"* (đề xuất 3 là lời của LEADER); 14/11/2026: *"Chẩn đoán trước, sửa sau (Recommended)"* (chữ dưới nhãn là lời của LEADER); phiên con bị dừng ngày 14/11 khi đang ở checkpoint cuối, và 16/11/2026 người dùng chọn *"Làm luôn (Recommended)"* để làm nốt. Cái mới chỉ nằm ở công cụ và test: một hàm phân lớp thuần (13 lớp) và một công cụ đọc danh sách nguồn TỪ MÃ rồi tải mỗi địa chỉ một lần đúng như sản xuất; mã sản xuất, gói tin, điểm và sổ KHÔNG đổi (hiệu git so với main rỗng cho news_collectors và app). Đo từ MỘT IP nhà, hai ngày (14/11 và 16/11): 77 dòng khai = 68 nguồn cố định + 9 địa chỉ Google News (3 mã); **37/68 dòng cố định (32/59 địa chỉ duy nhất) không phải `ok`, tất cả 9 Google News `ok`**; phần lớn là địa chỉ ĐÃ CHẾT hoặc đổi chỗ (404 · tên máy chủ không còn · trả trang HTML), User-Agent trình duyệt không cứu nguồn nào trong 20 địa chỉ được thử lại; chỉ 6 địa chỉ thay thế (phủ 8 dòng khai) tải được và có bài hai ngày liền. **IP của Actions và Cloud CHƯA đo** — chặn theo IP trung tâm dữ liệu có thể có. Đột biến: bộ phân lớp 45/45 đỏ, công cụ 26/26 đỏ (mỗi bộ sống sót lượt đầu rồi được vá gác). **Câu hỏi chờ người dùng (mục D của STATE BƯỚC 278):** với từng ứng viên trong sáu — dùng, bỏ nguồn, hay giữ nguyên; kèm một câu thêm về 26 địa chỉ "bỏ". Không đổi luật nên không sửa CLAUDE.md. **Việc kế:** BƯỚC 279 áp ứng viên được duyệt, có so gói tin trước/sau như BƯỚC 277. Lỗi kế vẫn 205 (lượt đẩy đầu của BƯỚC này lại làm đỏ cửa duyệt đệ quy qua duyet_repo, cùng bẫy với BƯỚC 277 — khai ở mục G). Chi tiết, lệnh, bảng từng nguồn: STATE BƯỚC 278 và thư mục docs/do-nguon-tin-278.

> 🧭 **14/11/2026 — BƯỚC 277: ECB VÀ HAI CÂU GOOGLE NEWS TIẾNG VIỆT THEO MÃ ĐÃ VÀO GÓI TIN; ĐIỂM TIN TRÊN APP CÓ THỂ ĐỔI (NHÍCH XUỐNG NHẸ).** Người dùng 13/11/2026: *"đồng ý cả 3 đề xuất"* (đề xuất 2 là lời của LEADER: *"Ba nguồn chưa từng trả bài vì lỗi kỹ thuật (ECB và hai câu Google News tiếng Việt theo mã): bản mới tải được chúng, nhưng agent đang ghim về 0 bài như cũ để điểm tin không đổi. Tôi đề xuất cho chúng vào ở một BƯỚC nhỏ riêng, có so gói tin trước/sau."*). Mã: bỏ bảng ghim ECB và việc từ chối địa chỉ có khoảng trắng, mã hoá hai câu tiếng Việt bằng `quote_plus` (`news_collectors.py`; không đổi thời hạn, bộ nhớ hay danh sách nguồn). Đo gói tin thật, 8 mã (có PVS · SHS ở HNX), chạy xen kẽ cũ-mới-cũ-mới: `total_articles` 146 → 160 (ECB +4, tiếng Việt +10, gần như toàn bài trung tính), điểm tin app `news_score` **52,6 → 52,0** (HPG VCB FPT PVS) · 52,2 (SSI SHS) · 52,5 (VNM) · 52,2 (ACB, từ 52,9) — XUỐNG 0,1–0,7 trên thang 100, không phải lên; nhánh cũ dẫn xuất = nhánh cũ chạy thật ở 16/16 cặp. Điểm cuối, ngưỡng mua, sổ ảo, đường quét, backtest KHÔNG đổi: tin tức chỉ để HIỆN, và AST cho thấy chỉ `app.py:1248` và `top_stocks_screener.py:24` (`collect_news=False`) gọi `run_full_analysis` (gác mới `tests/test_cho_ba_nguon_tin_277.py`, đột biến 19/19 đỏ). 🔴 Câu *"Ba nguồn … được GIỮ 0 bài"* của khối BƯỚC 275 ngay dưới HẾT ĐÚNG từ BƯỚC này. Không đổi luật nên không sửa `CLAUDE.md`. **Việc kế:** BƯỚC 278 chẩn đoán 34/62 nguồn trả 0 bài (không đổi gói tin). Lỗi kế vẫn 205. Chi tiết, lệnh và đột biến: `docs/STATE.md` BƯỚC 277.

> 🧭 **14/11/2026 — BƯỚC 276: BỘ CHỈNH THANG GIÁ ĐÃ NỐI VÀO `run_daily` (ĐƯỜNG THẬT BẬT) VÀ C10 XONG; QUYỀN MUA ĐI CÙNG ĐƯỜNG VỚI THƯỞNG.** Người dùng 13/11/2026 (~16:45), hai hộp hỏi do LEADER soạn: *"Chấp nhận như đã ký (Recommended)"* cho luật quyền mua, và *"Sáng mai (Recommended)"* cho thời điểm giao; chữ dưới nhãn là lời của leader, không phải của người dùng (nguyên văn ở `docs/STATE.md` BƯỚC 276). Mã: `run_daily` gọi `chinh_thang_mot_ma` một lần cho mỗi mã, SAU khi tải khung giá và TRƯỚC `run_session` (`fill_closing`, rồi `evaluate_open`), không dưới `if` nào, không cờ tắt, không đổi ngưỡng nào; gác AST ở `tests/test_chinh_thang_gia.py` (đột biến 9/9 và 3/3 đỏ). C10: `tools/dung_lai_bo_nho.py` loại lệnh nhãn `SU_KIEN_TRONG_LUC_GIU` (cùng `tap_loai` với điều kiện dừng), `--ghi` TỪ CHỐI khi không đọc được nến; cờ Gap của sổ bài học và dòng "gap/trượt giá" ở app đọc nhãn, chuỗi `hau_kiem_may` đã ghi giữ nguyên (`tests/test_c10_lenh_lo_gia.py`, 18 test, đột biến 22/22 đỏ). `CLAUDE.md` thêm MỘT mục (luật hiện hành đổi: lệnh mở được chỉnh thang lúc quét). **Chưa thấy lần chỉnh nào chạy thật trên đường quét** — xem log Actions của lượt quét kế có dòng *"🔧 chỉnh thang giá"* hoặc `##[warning]chỉnh thang giá`. **Lệnh `PENDING` vẫn ở danh sách chờ.** Lỗi kế vẫn 205. Chi tiết, lệnh và đột biến: `docs/STATE.md` BƯỚC 276.

> ⚠️ **14/11/2026 (BƯỚC 276): các câu sau hết đúng (sổ tay chỉ ra ở lượt hỏi thật của BƯỚC 276); chữ cũ giữ nguyên.** (1) Khối BƯỚC 275, ⚠️ ngay dưới: *"… vẫn chờ người dùng chọn luật cho quyền mua (STATE BƯỚC 274 mục F)"* — người dùng đã chọn *"Chấp nhận như đã ký (Recommended)"* ngày 13/11/2026, và việc nối `run_daily` cùng C10 đã làm. (2) Khối BƯỚC 274: *"đường thật VẪN TẮT, không ĐO mới, không đổi luật"* — đường thật BẬT từ BƯỚC 276 (không ĐO mới, không đổi luật L1–L8); *"Câu hỏi chờ người dùng (mục F …): luật cho quyền mua — (i) … (ii) … (iii) …"* — đã chốt (i); *"Việc kế sau khi người dùng chọn: BƯỚC 275 nối bộ chỉnh vào `run_daily` …"* — số đúng là 276, và đã làm. (3) Khối BƯỚC 273: *"đường thật VẪN TẮT"*; *"(3) điểm MỞ cho BƯỚC 274: #125 BAF … đường thật có chấp nhận hay chỉ báo?"* — đóng bằng (i); *"không lời gọi nào trong `run_daily`, không C10, `test_duong_that_TAT_*` không đụng"* — ở BƯỚC 276 `run_daily` đã gọi, C10 đã làm, và `test_duong_that_TAT_*` đã thay bằng gác BẬT. (4) ⚠️ BƯỚC 273: *"Vế đường thật TẮT vẫn đúng."* — hết đúng từ BƯỚC 276. (5) Khối BƯỚC 272: *"mã chỉnh thang đã vào repo nhưng ĐƯỜNG THẬT TẮT"* và *"… không ai trong đường quét gọi chúng (gác AST)"* — hết đúng, `run_daily` gọi `chinh_thang_mot_ma` (gác `test_duong_that_BAT_bo_chinh_goi_o_run_daily_trong_vong_tung_ma_truoc_run_session`). (6) Khối BƯỚC 270 (12/11): *"… `tools/dung_lai_bo_nho.py --ghi` sẽ ghi cả hai vào bộ nhớ vì không lọc"* — hết đúng: C10 loại lệnh nhãn `SU_KIEN_TRONG_LUC_GIU` (đúng `tap_loai` của điều kiện dừng) và `--ghi` TỪ CHỐI khi không đọc được nến; *"BƯỚC thiết kế chỉnh giá vào và cắt lỗ ngày GDKHQ (ký tiêu chí trước) là việc kế"* — đã làm: BƯỚC 271 thiết kế và ký ĐO 35, BƯỚC 272 mã, BƯỚC 273 ĐO 36, BƯỚC 276 nối vào đường thật.

> 🧭 **13/11/2026 — BƯỚC 275: app Streamlit nhanh hơn, KHÔNG đổi điểm, sổ hay đường quét** (người dùng 13/11: *"App chạy rất chậm. hãy tìm hướng xử lý triệt để vấn đề đó giúp tôi."*; sau kế hoạch của leader: *"tiếp đi"* — việc đọc câu ấy là chấp thuận thứ tự làm tốc độ trước bộ chỉnh thang giá là diễn giải của LEADER). Ba lát: tin tức (tải có hạn thật + bộ nhớ dùng chung 20 phút cho nguồn không theo mã), đọc Google Sheets (một kết nối, mỗi tab một lần, hạn 30 phút, nút "Đọc lại sổ" + dấu giờ; CHỈ ĐỌC), bootstrap của tab hiệu quả (nhớ theo nội dung sổ). Đo trên MÁY LOCAL giả lập Cloud (không phải Cloud): mở lần đầu 83–93 s → 17–20 s, đổi mã 67 s → 9,3 s (lạnh) · 3,6 s (ấm), chạy lại 0,9–1,0 s → 0,4 s; gói tin `total_articles` 138 → 146 (nhóm vĩ mô được giữ lại, không phải ít bài đi). **Ba nguồn mã mới tải được mà mã cũ luôn 0 bài (ECB; hai câu Google News tiếng Việt theo mã) được GIỮ 0 bài** để điểm không đổi — cho qua là quyết định của người dùng. **Câu hỏi chờ người dùng (mục G của `docs/STATE.md` BƯỚC 275):** hạn 20/30 phút (phiên con chọn); cho qua ba nguồn kể trên; 34/62 nguồn tin trả 0 bài ở cả hai bộ tải. **Số hiệu:** BƯỚC 275 là lượt này; việc *"BƯỚC 275 nối bộ chỉnh vào `run_daily`"* ngay dưới thành **BƯỚC 276** (xem ⚠️ bên dưới). Lỗi kế vẫn 205. Chi tiết, số đo và lệnh: `docs/STATE.md` BƯỚC 275.
>
> ⚠️ **13/11/2026 (BƯỚC 275): câu *"Việc kế: BƯỚC 275 nối bộ chỉnh vào `run_daily` …"* ở khối BƯỚC 274 ngay dưới đúng theo thời gian; câu cũ giữ nguyên.** Số 275 đã được dùng cho việc tăng tốc app; nối bộ chỉnh vào `run_daily` và C10 là **BƯỚC 276**, vẫn chờ người dùng chọn luật cho quyền mua (STATE BƯỚC 274 mục F).
>

> 🧭 **13/11/2026 — BƯỚC 274: soát CHỈ-ĐỌC điểm mở #125 BAF (quyền mua 11,1%); nhãn đã khai trước = KHÔNG KIỂM ĐƯỢC (thiếu `P`, giá đóng cửa 26/10 thang CHƯA điều chỉnh); đường thật VẪN TẮT, không ĐO mới, không đổi luật.** Người dùng 13/11: *"Soát #125 trước (Recommended)"*. `S` = 15.000 đ (năm bài báo kể lại thông báo của BAF; không có nguồn chính đọc được), tỷ lệ 9:1, GDKHQ 27/10. Quy tắc HOSE (QĐ 352/QĐ-SGDHCM, Điều 10) KHÔNG viết công thức đóng và CHẶN điều chỉnh khi giá phát hành ≥ giá đóng cửa. Dữ kiện: hệ số của nguồn giá lên 50 ngày trước GDKHQ HẰNG (1,054767–1,055108) so với f đo của ĐO 36 (1,056761); hậu nghiệm (KHÔNG phải nhãn): mọi `P` khả dĩ cho `|f_đo / F_lt − 1|` ≤ 0,0052 < 0,007; bộ chỉnh đưa #125 về đúng ngày ra của sổ (02/10) còn bản không chỉnh cho lỗ GIẢ 01/10. **Câu hỏi chờ người dùng (mục F của `docs/STATE.md` BƯỚC 274):** luật cho quyền mua — (i) chấp nhận như đã ký (không đổi luật), (ii) loại, (iii) chỉ báo ((ii) và (iii) cần lịch sự kiện trong đường thật và một ĐO mới + câu hỏi sổ tay thật); khuyến nghị (i) là của phiên con. **Việc kế sau khi người dùng chọn:** BƯỚC 275 nối bộ chỉnh vào `run_daily` (theo mục D của BƯỚC 273) hoặc ký ĐO mới nếu chọn (ii)/(iii). Lỗi kế vẫn 205. Chi tiết: `docs/STATE.md` BƯỚC 274.
>

> 🧭 **13/11/2026 — BƯỚC 273: ĐO 36 chạy MỘT lần, KẾT CỤC A (C1–C9 và C11 đạt; quần thể (ii′) tính bằng luật = đúng 6 lệnh dự kiến #127 #129–#133, cả 6 tái lập từng chữ số); đường thật VẪN TẮT.** Sổ kéo 13/11 cùng băm với lượt của BƯỚC 272 (`1827ecf6…`, 133 lệnh đóng), khung giá giống hệt; blob `chinh_thang_gia.py` `e8bdc15…` KHỚP; dụng cụ (luật S2, phán S1, C3 · C4 trên quần thể) committed TRƯỚC lượt chạy (`48a3765`). **Đọc kỹ trước khi dùng A:** (1) A phụ thuộc S3 — đọc C4 trên cả 20 lệnh như ĐO 35 thì kích hoạt ở {#116 #122 #125 #128} và C4 TRƯỢT (B); (2) mẫu 6 lệnh nhỏ, chứng cứ chính của *không kích hoạt sai chỗ* là lưới tổng hợp C5; (3) **điểm MỞ cho BƯỚC 274:** #125 BAF (quyền mua, f 1,0568 sát ngưỡng 5%, hệ số lý thuyết không kiểm được với lịch) KÍCH HOẠT ngoài quần thể — đường thật có chấp nhận hay chỉ báo? (đổi luật L2/L3 nếu loại); (4) biên an toàn ×0,98 chỉ 0,6–0,7%. Chuông Quy tắc 1 không kêu (#122 + #128 sau sửa −4,23% gộp). **Phạm vi do leader đặt (không phải quyết định của người dùng):** BƯỚC này chỉ GHI kết cục; không lời gọi nào trong `run_daily`, không C10, `test_duong_that_TAT_*` không đụng. **Việc kế: BƯỚC 274** (leader giao sau khi người dùng thấy kết cục): nối bộ chỉnh vào `run_daily` (sửa `test_duong_that_TAT_*` và hai danh sách cho phép nhập ở `tests/test_su_kien_quyen.py` cùng lúc), C10, báo người dùng một dòng — sau khi đóng điểm mở #125. Chi tiết: `docs/STATE.md` BƯỚC 273.
>
> ⚠️ **13/11/2026 (BƯỚC 274): câu *"Việc kế: BƯỚC 274 … nối bộ chỉnh vào `run_daily` …"* ngay trên hết đúng theo thời gian; câu cũ giữ nguyên.** BƯỚC 274 là phép soát chỉ-đọc điểm mở #125 (khối ngay trên khối này); nối vào `run_daily` và C10 dời sang BƯỚC 275, sau khi người dùng chọn luật cho quyền mua.
>

> 🧭 **13/11/2026 — BƯỚC 272: ĐO 35 kết cục K0 (đối chứng trượt trên khung giá hôm nay); mã chỉnh thang đã vào repo nhưng ĐƯỜNG THẬT TẮT; ĐO 36 (sửa dụng cụ) đã KÝ, chưa chạy.** Bản cơ sở phát lại trên khung hôm nay không tái lập sổ: #122 ra 01/10 thay vì 09/10, 6/18 lệnh không tái lập (khung hôm nay mang điều chỉnh của sự kiện sau lượt; sổ thiếu điểm và `nhat_ky` cho lệnh cũ). Chưa số C1–C11 nào được tính. Người dùng 13/11: *"Ghi K0, ký Đo mới (Recommended)"*. `chinh_thang_gia.py` và `tools/do35_chinh_thang_gia.py` ở repo, không ai trong đường quét gọi chúng (gác AST). **Việc kế: BƯỚC 273 chạy ĐO 36 (MỘT lần), nên chạy SỚM sau khi BƯỚC 272 vào `main`** — luật quần thể E2 đọc lịch VCI tới ngày cuối khung lúc chạy, dự kiến 6 lệnh (#127 #129–#133), K0 dưới 5, nên một sự kiện quyền mới của các mã ấy đổi kết cục; **leader báo người dùng về sửa S3** (C3 · C4 đọc trên quần thể) trước khi giao. Chỉ khi kết cục A mới bật bộ chỉnh trên `run_daily` và làm C10 (lọc lệnh lệch thang khỏi `tools/dung_lai_bo_nho.py`, nhãn gap đọc `SU_KIEN_TRONG_LUC_GIU`). Chi tiết: `docs/STATE.md` BƯỚC 272.
>
> ⚠️ **13/11/2026 (BƯỚC 273): ba câu của khối 🧭 BƯỚC 272 ngay trên hết đúng theo thời gian; câu cũ giữ nguyên.** *"ĐO 36 (sửa dụng cụ) đã KÝ, chưa chạy."* — ĐO 36 đã chạy MỘT lần ở BƯỚC 273 (kết cục A). *"Chưa số C1–C11 nào được tính."* — C1–C9 và C11 đã tính và đạt (khối BƯỚC 273 ở trên). *"Việc kế: BƯỚC 273 chạy ĐO 36 (MỘT lần), nên chạy SỚM sau khi BƯỚC 272 vào `main`"* — đã làm; việc kế nay là BƯỚC 274. Vế *đường thật TẮT* vẫn đúng. (Sổ tay chỉ ra ba câu này, lượt hỏi thật của BƯỚC 273.)
>

> 🧭 **12/11/2026 — BƯỚC 270: kiểm kê chỉ-đọc nơi nào tiêu thụ hai lỗ giả ngày GDKHQ (#122 HDB, #128 TCB); PR chồng lên PR #315 (BƯỚC 269).** Sổ ảo lưu giá vào và cắt lỗ thang CHƯA điều chỉnh, nguồn giá điều chỉnh lùi sau sự kiện quyền, nên hai lệnh mang lỗ −23,18% và −34,33% không có thật. Số lúc đọc (12/11 14:32): sổ 133 lệnh, cả 133 đã đóng, **0 vị thế mở** (cổng VN-INDEX giữ tiền mặt từ 27/10), nên chưa có vị thế nào đối diện một GDKHQ. Hai lỗ giả hiện CÓ trong: tab Tài khoản và ô "Sổ lệnh (net)" (vốn net +2,672% so với +7,948% khi bỏ hai lệnh ra; kỳ vọng −0,251% đổi dấu thành +0,185%, KTC 95% chứa 0 cả hai), sổ bài học B3, nhật ký "vì sao" (nhãn "gap" sai), lời B1 (hai lệnh, hiện trên app, gọi nó là gap), bản tin của ngày ra, tiền lệ (đổi ≤ 0,4 điểm phần trăm) và một cảnh báo nội phiên giả; KHÔNG vào: điều kiện dừng C5 (đã loại, Q14), chốt sụt giảm và nghỉ sau lỗ (cả hai tắt), chấm bóng, tệp bộ nhớ tự học trên máy (44 mẫu, không có hai lệnh; trên Actions mẫu chết cùng runner — nhưng `tools/dung_lai_bo_nho.py --ghi` sẽ ghi cả hai vào bộ nhớ vì không lọc). Cửa sổ rủi ro đúng không kết thúc ở ngày ra mà ở LƯỢT XỬ LÝ nến ra (#128 ra 28/10, GDKHQ 29/10 vẫn lỗ giả). Lệnh tiến-về-trước đã đóng qua GDKHQ: đúng hai (#122, #128), hai phương pháp (lịch sự kiện, giá) cùng kết quả. Không kết luận đã ghi nào đổi chiều. Sổ, mã và máy đo giữ nguyên (người dùng: *"Giữ nguyên sổ (Recommended)"* · *"Đo ảnh hưởng trước (Recommended)"*). **Người dùng còn phải trả lời ba câu** ở mục *Câu hỏi chờ người dùng* của `docs/STATE.md` BƯỚC 270; BƯỚC thiết kế chỉnh giá vào và cắt lỗ ngày GDKHQ (ký tiêu chí trước) là việc kế. Chi tiết, lệnh tái lập: `docs/STATE.md` BƯỚC 270.
>

> 🧭 **12/11/2026 — BƯỚC 269: nguyên nhân ngày ra 28/10 của #128 TCB đã nhận ra (chỉ đọc); chữ "vnstock" hết đúng ở `app.py` và hai sơ đồ đã sửa.** Ngày ra của sổ là NGÀY CỦA NẾN đang xét, không phải giờ máy phát hiện: lượt quét 29/10 15:14 ICT (mã `9d04997`, trước BƯỚC 241) xét lại nến đóng 28/10 lần thứ hai, lúc nguồn giá đã chia lịch sử cho 1,5 (cổ phiếu thưởng 50%, GDKHQ 29/10) còn giá vào và cắt lỗ của lệnh ở thang cũ; phát lại bằng chính `evaluate_open` trên nến đã điều chỉnh cho đúng ngày 28/10 và giá 22.450, trên nến nhân 1,5 thì lệnh ở lại mở. Hai lệnh có hình lệch thang trên sổ: #122 HDB (ra đúng ngày GDKHQ) và #128; hai lệnh có dấu bị xét lại ở ngày ra: #119 MSR (ca BƯỚC 240) và #128. Sổ, máy đo, nhãn ĐO 27 và điều kiện dừng giữ nguyên; kết cục lượt 6 giữ CHƯA ĐỦ. **Người dùng còn phải trả lời ba câu** ở mục *Câu hỏi chờ người dùng* của `docs/STATE.md` BƯỚC 269 (đề nghị: giữ nguyên dòng #128 trên sổ). ⚠️ Hai câu của khối BƯỚC 268 ngay dưới hết đúng theo thời gian, câu cũ giữ nguyên: *"BƯỚC kế sau soát 17 điều tra vì sao sổ ghi ngày ra 28/10"* (đã làm) và *"Còn chữ \"vnstock\" hết đúng … (chưa sửa)"* (đã sửa). Chi tiết, lệnh tái lập, đột biến: `docs/STATE.md` BƯỚC 269.
>
> 🧭 **12/11/2026 — BƯỚC 268: soát định kỳ 17 (làm trễ 1 ngày) + ĐO 27 lượt đọc 6 + hai chỗ hết đúng ở `docs/LO-TRINH.md` (hàng C4, T3) và một ô ở `CLAUDE.md` (quét thật đã chạy).** 78 lời khai mở lại và phán bằng lệnh chạy hôm nay: 61 THẬT · 11 SAI · 6 SAI MỘT PHẦN; 70 câu ngoài tầm công cụ chính: 50 THẬT · 4 SAI · 7 SAI MỘT PHẦN · 9 KHÔNG KIỂM. **T3 ĐÃ ĐẠT** (lượt đầu 42776708495 ngày 10/11; người dùng 11/11: *"Đã nhận"*). **Quét thật trên Actions ĐÃ chạy bằng nguồn công khai** (ba lượt `success` 11/11, nhật ký `NGUỒN GIÁ: entrade 71`). **ĐO 27 lượt 6: CHƯA ĐỦ** — quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT); lịch sự kiện đọc qua điểm cuối công khai của VCI (chính thứ gói vnstock bọc; đối chiếu 8/8 giống tuyệt đối với đường cũ), nến qua Entrade; nhãn từ nến không đổi khi đổi nguồn nến trên sáu mã của quần thể. **#128 TCB:** không đọc được lịch trong lượt đọc (hết giờ), đọc được ngoài lượt — GDKHQ 29/10, ngày ra của sổ 28/10, nên nếu có lịch dụng cụ phân loại DƯƠNG TÍNH GIẢ (kết cục B, ghi riêng). Người dùng 12/11: *"Giữ loại #128, điều tra ngày ra riêng (Recommended)"* — BƯỚC kế sau soát 17 điều tra vì sao sổ ghi ngày ra 28/10 trong khi cắt lỗ chạy 29/10; không sửa nhãn hay dụng cụ. Còn chữ "vnstock" hết đúng ở `app.py` :2425 · :2626 và hai sơ đồ SVG (chưa sửa). Chi tiết, lệnh, câu hỏi chờ người dùng: `docs/STATE.md` BƯỚC 268.
>
> 🧭 **06/11/2026 — BƯỚC 258: đường giao bản tin cuối ngày qua Telegram (T3) đã DỰNG, chưa chạy lần nào.** Workflow `gui-ban-tin-telegram.yml` chạy sau mỗi lượt `quet-so-lenh.yml` thành công (không cron riêng), gửi tối đa MỘT bản tin mỗi ngày phiên; dấu "đã gửi" là mục cache `ban-tin-telegram-da-gui-<ngày>`; chỉ ĐỌC sổ. **Người dùng còn phải:** tạo bot và đặt hai secret của repo `TELEGRAM_BOT_TOKEN` · `TELEGRAM_CHAT_ID` (thiếu thì workflow chỉ `::warning::`, không email), rồi chạy tay workflow với ô `kiem_tra_kenh` để thử kênh. T3 CHƯA đạt cho tới khi một bản tin thật tới tay. Mọi chứng cứ của bước này là test với HTTP giả và đột biến; ngữ nghĩa cache chưa kiểm trên Actions. Chi tiết, lý do chọn kích hoạt và chống gửi lặp: `docs/STATE.md` BƯỚC 258.
>
> ⚠️ **12/11/2026 (BƯỚC 268, soát 17): khối BƯỚC 258 ở trên hết đúng theo thời gian; câu cũ giữ nguyên.** *"đã DỰNG, chưa chạy lần nào"* và *"T3 CHƯA đạt cho tới khi một bản tin thật tới tay"*: lượt `gui-ban-tin-telegram.yml` đầu tiên có bản tin là 42776708495 (10/11/2026, `gh run list --workflow gui-ban-tin-telegram.yml`), hai secret có từ 06–07/11 (`gh secret list`), và người dùng trả lời 11/11/2026: *"Đã nhận"* — **T3 ĐÃ ĐẠT**; *"Người dùng còn phải: tạo bot và đặt hai secret"* đã xong. Ngoài ra: `gh workflow list --all` hôm nay cho 10 mục (chín tệp ở `.github/workflows` của `main` + "Đo nguồn giá trên CI (dùng một lần)", một workflow thăm dò của commit `381c519` chưa vào `main`), nên *"chín workflow"* ở mục 2 đếm theo TỆP ở `main`.

> 🧭 **06/11/2026 — BƯỚC 257: Lát 4 của C1 (sân đấu) — PB-003 (luật vào theo kế hoạch B6) chạy trong sân đấu bằng bộ máy THẬT, `khop_gioi_han.py` (mô hình khớp lệnh giới hạn của ĐO 25 dùng chung), tab "🏟️ Sân đấu" trên app (chỉ đọc, biểu ngữ *"THĂM DÒ — không bao giờ lên bản"*, một nút tải giá và tính lại trong bộ nhớ).** Người dùng: *"C1 Lát 4 — sân đấu (Recommended)"*. PB-003 khai ở commit riêng `36de236` (`khai_ngay` 2026-11-06), cửa sổ RIÊNG từ ngày có dòng `ke_hoach` đầu tiên (14/10/2026): đường thật phát lại và PB-003 chạy lại từ ngày ấy cùng vị thế mang sang từ sổ thật. **Thêm hai thứ đặc tả không nêu:** `LECH_THANG_GIA` (vùng chờ ở thang chưa điều chỉnh quyền, khung giá tải hôm nay đã điều chỉnh: 5 dòng TCB lệch 33,3% sẽ "khớp" giả) và một đường đọc `decisions` đủ cột (bản tin bỏ `data_quality`, `components`, `reasons`). Trên sổ thật tới 03/11: 5 tín hiệu qua cổng trong cửa sổ riêng (4 `BO_QUA`, 1 `CHO_VUNG` bị `LECH_THANG_GIA`), 15 phiên, mọi KTC "mẫu quá ngắn" — chưa đọc được gì. Chưa chụp màn hình tab (phiên con không mở trình duyệt): cần người xem sau khi hợp nhất. **Không đổi đường thật; không đổi file luật; lỗi kế vẫn 204.** Việc kế: đọc PB-003 khi cửa sổ riêng đủ 40 phiên (ước lượng giữa 12/2026); kiểm ĐỘNG trên Actions xem `backtest/cache` có dữ liệu không trước mọi ý định bật PB-002 ngoài đời. **PR PHẢI hợp nhất bằng `--merge`.** Chi tiết, lệnh tái lập, đột biến: `docs/STATE.md` BƯỚC 257.
>
> 🧭 **05/11/2026 — BƯỚC 255: sửa lỗi tài liệu do soát pipeline chỉ đọc (4 SAI + 26 SAI MỘT PHẦN; một phát hiện, 2.33, BỊ BÁC khi đo lại) + `docs/LO-TRINH.md` (hàng mới B7 cho Dow, C1 mở sớm 28/10, D2 · D3 mở sớm, B1 thêm model dự phòng, T3 *"chưa có đường giao"*, tín dụng đám mây hết theo lời người dùng 28/10) + sơ đồ `docs/hinh/mot-ngay-cua-agent-*.svg` vẽ lại + `architecture_asbuilt.html` gắn nhãn bản chụp 13/08/2026.** Chỉ tài liệu, chú thích và dòng chú thích trên app; mã, workflow, cron, đường giao KHÔNG đổi. **Giờ ĐO thật (05/11/2026, `gh run list … --limit 40 --event schedule`): 0/40 lượt `quet-so-lenh` tạo trước 13:53 giờ VN, 10 lượt 13:53–14:59, 30 lượt từ 15:00; bốn chuông trễ trung vị 6,1–6,5 giờ.** Danh sách chờ (người dùng *"Ghi danh sách chờ, bàn sau (Recommended)"*): lượt quét chạy sau đóng cửa nên cảnh báo nội phiên hiếm kêu đúng phiên · bản tin B2 chưa có đường giao (T3) · chấm bóng và sân đấu không có cron. BƯỚC 244–253 khai mốc B5 khi hàng B7 chưa có (mượn mã; không viết lại mục cũ). **PR PHẢI hợp nhất bằng `--merge`.** Chi tiết, lệnh, giả thuyết bị bác: `docs/STATE.md` BƯỚC 255. ⚠️ **Danh sách chờ ở trên đã đổi (BƯỚC 256, 05/11/2026):** mục lịch quét ĐÃ XONG (cron `35 8` · `5 10`), mục chấm bóng · sân đấu ĐÃ ĐÓNG (không cần cron), bản tin B2 còn MỞ (repo công khai; người dùng chọn SMTP hoặc Telegram; 🔴 HẾT ĐÚNG 06/11/2026: BƯỚC 258 đã dựng đường giao qua Telegram, xem khối 🧭 BƯỚC 258 đầu mục này) — `docs/LO-TRINH.md`, *Danh sách chờ*.
>
> 🧭 **04/11/2026 — BƯỚC 254: soát định kỳ 16 (phần máy và phán, đúng hạn) + ĐO 27 lượt đọc 5.** 77 lời khai mở lại và phán bằng lệnh chạy hôm nay: 62 THẬT · 10 SAI (7 đã đánh dấu từ trước, 3 mới và nay đã đánh dấu) · 5 SAI MỘT PHẦN (3 đã đánh dấu từ trước, 2 mới và nay đã đánh dấu); sáu lời khai mới là sáu khối 🧭 BƯỚC 237–249 của chính tệp này, năm trong sáu hết đúng theo thời gian (ô ⚠️ ngay dưới). Phần ngoài công cụ chính chạy bằng `tools/soat_ngoai_cong_cu.py` (lệnh ghi kèm cây): 105 câu từ diff 11 tệp `.md` a877ca6 → cced339, gồm 90 THẬT · 5 KHÔNG KIỂM · 6 SAI · 4 SAI MỘT PHẦN; ba chỗ sửa tại chỗ (skill `dow-theory-analysis` dòng 8, hàng G2 của `docs/thiet-ke-c1-san-dau.md`, ô ⚠️ dưới đây). Đường ngoài repo 0 chết · 18 sử liệu · 72 còn. **ĐO 27 lượt đọc 5: CHƯA ĐỦ** — quần thể 5 lệnh đóng sau 15/10 (#128 TCB · #130 AAA · #131 GIL · #132 ACV · #133 HCM, cả năm đóng STOP_LOSS); 4 lệnh có lịch VCI và 0 lệnh trong số đó mang nhãn; riêng #128 TCB MANG nhãn `SU_KIEN_TRONG_LUC_GIU` (cùng #122) nhưng lịch VCI của TCB hết giờ đọc (read timeout 30 s), nên lượt này không phân loại được nó là dương thật hay dương tính giả — việc của người dùng quyết có đọc bổ sung lịch TCB hay đợi lượt kế. Ba đối chứng (i) (ii) (iii) QUA. Không file luật nào cần sửa; một đề xuất lỗi ở STATE. Lượt 17: 11/11. Chi tiết: `docs/STATE.md` BƯỚC 254.**
>
> ⚠️ **04/11/2026 (BƯỚC 254, soát 16): năm chỗ ở các khối 🧭 BƯỚC 237–249 bên dưới hết đúng theo thời gian; câu cũ giữ nguyên.** (1) BƯỚC 238 (câu nói mã chưa viết) và BƯỚC 239 (câu nói `san_dau.py` chưa xuất hiện): mã vào `main` từ 29/10/2026 (BƯỚC 239 lúc 09:44, BƯỚC 240 lúc 13:10, giờ VN). (2) BƯỚC 244 (hai câu nói mô-đun còn là đặc tả và repo vắng swing / internal / BOS / CHoCH / HH-HL): `cau_truc_gia.py` vào `main` từ 30/10 (BƯỚC 247). (3) BƯỚC 249 (câu "CHỈ ĐỂ ĐỌC" loại trừ app): phần app hết đúng từ 03/11 (BƯỚC 250, PR #296, hai ô trên app); phần điểm và sổ lệnh vẫn đúng. (4) BƯỚC 242 (câu nói KTC vắng): KTC có cặp dựng ở BƯỚC 243, sửa và khoá ở BƯỚC 248. (5) BƯỚC 237 ở STATE (câu nói chưa lượt B1 nào chạy với lời dặn mới): đã có 5 lượt B1 `success` từ khi BƯỚC 237 vào `main`; việc đọc xem model còn viết "VNI" hay không nằm ở tab `hau_kiem` trên Sheets, lượt soát này không làm. Đo lại: `tools/soat_ngoai_cong_cu.py diff a877ca6 cced339`; chi tiết `docs/STATE.md` BƯỚC 254.

> 🧭 **04/11/2026 — BƯỚC 253: Lát 4b của Dow — ĐO 34 chạy MỘT lần dưới văn bản đã sửa: KẾT CỤC A (dạng a: KTC của Δ_(i) chứa 0), nói đúng chữ S2 — "không phân biệt được lợi thế ≥ MDE₈₀ khỏi 0", KHÔNG phải "Dow không có lợi thế".** Cây `9b9ea3d` (commit mở khoá), 3 phút 42 giây, băm cache trước = sau = băm ký `acf6dca1…`, sáu đối chứng ĐẠT cùng lượt. Δ_(i) = +1,8153e-06 mỗi ngày, KTC [−3,9263e-05 ; +4,2636e-05] (= +0,39 [−8,33 ; +9,05] điểm % mỗi năm trên vốn đang đầu tư); H = 8,7 điểm %/năm; **MDE₈₀ ≤ 18,3 điểm % mỗi năm trên vốn đang đầu tư** (10× rào hoà vốn, lưới thô). Δ_(ii) SMA200 chứa 0; Δ_(iii) TSMOM loại 0 về phía dương nhưng không đủ cho A⁺; Dow thắng 18,3% / 25,1% lượt rút ngẫu nhiên (A⁺ đòi ≥ 95%). Báo kèm (lưới 10 ô, độ nhạy phí 0,76%, vùng sau mốc, H2 CHỈ mô tả) không vào kết cục; ô tốt nhất không phải một kết quả. Chân khối của hai ô Dow trên app nay mang ĐO 34 + kết cục A (chỉ để hiện, không vào điểm). Khoá `CHO_PHEP_DOC_KET_QUA_THAT` đã khoá lại (`False`, commit riêng sau commit mở). **Không ứng viên tầng 3; không đổi đường chạy thật; không câu nào treo cho người dùng quyết.** Bản ghi thô: `docs/do34-lat4b-ket-qua.json` (sha256 `1121ca6c…`). Mốc B5 (mượn). **PR PHẢI hợp nhất bằng `--merge`.** Chi tiết, lệnh tái lập, chọn lựa khi viết mã lượt chạy: `docs/STATE.md` BƯỚC 253.
>
> 🧭 **03/11/2026 — BƯỚC 252: SỬA văn bản ĐO 34 TRƯỚC lượt chạy duy nhất — NGƯỜI DÙNG ĐÃ DUYỆT 03/11/2026 (*"Duyệt sửa, chạy 4b"* · *"20× rào"* · *"2H"* · *"Duyệt cả theo đề xuất"*, nguyên văn ở STATE BƯỚC 252).** Khối `### SỬA ĐO 34` ở cuối mục ĐO 34 (`docs/TIEU-CHI-DOC-TRUOC.md`; bản ký 30/10 giữ nguyên): (ii) đối chiếu kỳ vọng GIẢI TÍCH liệt kê (độc lập động cơ; khoảng cách của BƯỚC 251 giải thích được, quy ước nửa ngày bị bác; gài lỗi chứng minh (ii) CÓ THỂ trượt) · (iii) lưới 9 ô × 100 lượt lặp, Wilson, MDE₈₀ = 10× rào (cận trên) ≈ 2,17 điểm % vốn / 18,3 điểm % vốn đang đầu tư mỗi năm, K0 chỉ ở ô 0 và ô 20× rào · kết cục toàn phần K0 → B → C → A⁺ → A với lớn = 2H (A⁺ nay tới được) · giữ 1/71 · bỏ R8, R9, alpha từng lệnh khỏi báo kèm, H2 chỉ mô tả · ghi hai chọn lựa động cơ. Sổ tay HỎI THẬT: kết quả ÂM, nhưng hai vế dương của nó KHÔNG có nguồn (không có "quy tắc" giữ bản gốc, không có "nguyên tắc sửa có kiểm soát" — chỉ là tiền lệ ĐO 8 · 24 · 30 · 33; đầu tệp tiêu chí nói ngược ý). **Hai khoản NỚI so với bản ký (ô K0 của (iii); ngưỡng lớn H → 2H) đã được nêu riêng và người dùng duyệt.** Không có Δ nào của Dow; `CHO_PHEP_DOC_KET_QUA_THAT` vẫn `False`. Lỗi 203. Mốc B5 (mượn). **Việc kế: BƯỚC 253 = Lát 4b — lật khoá trong commit riêng, chạy MỘT lần, A ghi đúng chữ S2; B ⇒ dừng, Quy tắc 1. PR PHẢI hợp nhất bằng `--merge`.** Chi tiết, lệnh tái lập: `docs/STATE.md` BƯỚC 252.
>
> 🧭 **03/11/2026 — BƯỚC 251: Lát 4a của Dow — dụng cụ ĐO 34 `tools/do_dow_cau_truc.py` (động cơ khớp vị thế, chuẩn (i) rổ · (ii) SMA200 · (iii) time-series momentum · (iv) vào–ra ngẫu nhiên, KTC chỉ qua hàm sân đấu và in cấu hình + `khop_cau_hinh_khoa` = KHỚP, hàm kết cục, hai định nghĩa "lật lại" đặt tên) + ĐỐI CHỨNG (i)–(vi) chạy trên cache thật `acf6dca1…`, vùng sạch (33/71 mã có vùng sạch). (i) · (iv) · (v) · (vi) ĐẠT; **(ii) VÀ (iii) TRƯỢT đúng chữ ký ĐO 34 ⇒ theo chữ ký là K0**: (ii) 30,47 SE vì chuẩn đồng bộ thời gian giữ tỷ lệ-trong-thị-trường riêng của từng mã, mà tỷ lệ ấy tương quan với độ trôi của mã (hoán vị mã cho 0,54 SE); (iii) nửa rào hoà vốn chỉ bắt 6,7% (đòi 80%), cần cỡ 10× rào. Chữ ký kết cục còn khe (A⁺ không đạt được với KTC đối xứng; có vùng không nhãn nào khớp). KHÔNG có con số Δ nào của danh mục Dow (ĐO 34 chưa chạy); lệnh `ket-qua` bị khoá bởi `CHO_PHEP_DOC_KET_QUA_THAT = False` + câu xác nhận. Người dùng 03/11: *"Sửa ĐO 34 trước khi đọc (Recommended)"* → **BƯỚC 252 sửa văn bản ĐO 34 (sổ tay HỎI THẬT, người dùng duyệt), rồi BƯỚC 253 = Lát 4b chạy MỘT lần.** Lỗi 202. Mốc B5 (mượn). **PR PHẢI hợp nhất bằng `--merge`.** Chi tiết, lệnh tái lập từng đối chứng: `docs/STATE.md` BƯỚC 251.
>
> 🧭 **02/11/2026 — BƯỚC 250: Lát 3 của Dow — HAI Ô trên app, "Thủy triều (cấu trúc)" và "Chu kỳ 4 giai đoạn", sát sau "Pha Wyckoff" + khối mở "📐 Cấu trúc giá (Dow, xấp xỉ)" ở cột biểu đồ (pivot hai cấp kèm ngày xảy ra / ngày biết, mốc phủ định, cảnh báo cấu trúc, nhịp ngược gần nhất). CHỈ ĐỂ HIỆN: không vào điểm, sổ lệnh hay kế hoạch; chân khối cố định *"Đọc cấu trúc giá, không dự báo…"*. Cửa sổ GHIM 784 phiên (bảng đếm pivot swing ở 124 · 285 · 784 phiên: 14,08% · 88,73% · 97,18% số mã đủ hai đỉnh + hai đáy; biểu đồ 124 phiên KHÔNG đọc được cấp swing); ô chu kỳ ghép với chính lần `doc_pha` của ô Pha Wyckoff (0/71 mã khác nhau giữa 131 và 784 phiên). Gác lời (đột biến 16) + gác định danh (lỗi 201) + gác nhập cho `app.py`; leader xem tay PNJ (kết luận) và GEL (chưa đủ bằng chứng). Mốc B5 (mượn). **PR PHẢI hợp nhất bằng `--merge`.** Việc kế: Lát 4 (ĐO 34) chờ BƯỚC 248 (KTC sân đấu). Ba câu hỏi cho người dùng ở STATE BƯỚC 250: cửa sổ 784 hay 285, nến chưa đóng, nhịp ngược đang chạy.
>
> 🧭 **30/10/2026 — BƯỚC 248: cách tính KTC của sân đấu (C1) đã SỬA và KHOÁ — ĐO 34 (Dow) mở khoá Lát 4. Mô hình sinh của phép thử độ phủ (BƯỚC 243) SAI: nó cho tự tương quan bậc 1 cỡ 0,9 mà chuỗi thật (tài khoản vào lệnh ngẫu nhiên trên cache `acf6dca1…`) chỉ có 0,04; thay bằng nhiễu GARCH(1,1)-t. Dưới mô hình đúng, ứng viên ĐẦU TIÊN đạt ≥ 90% ở cả 9 ô (3 dạng × n = 40 · 113 · 252, 10.000 lần lặp) là bootstrap khối vòng CÓ CẶP với độ dài khối theo Politis–White (`DO_DAI_KHOI` = "PW", 5.000 lần rút, phân vị 2,5–97,5, hạt 0): ô thấp nhất 91,22%; L = 42 · 63 · 21 không đạt, khối 10 phiên (người dùng chốt 28/10) hỏng ở n = 40 (84–87%). Khai trước ở một commit riêng (`docs/thiet-ke-c1-san-dau.md` mục 8.4b), bản ghi ở `docs/san-dau-do-phu.json` khoá `cau_hinh_khoa`, Lát 4 gọi `khop_cau_hinh_khoa`. Hạt 1 và 2: 9/9 ô ≥ 90%; mô hình CĂNG THẲNG (φ = 0,15): hai ô n = 40 ở 89,3%.** Chi tiết, lệnh, giả thuyết bị bác ("tự tương quan dài"), bốn câu hỏi cho người dùng: `docs/STATE.md` BƯỚC 248. Lỗi 200.
>
> 🧭 **30/10/2026 — BƯỚC 249: Lát 2 của Dow — BOS / CHoCH / KHOI_DAU theo cấp, trạng thái Dow (thủy triều tăng/giảm/lẫn/chưa đủ, mốc phủ định, cảnh báo đảo chiều, con sóng 3/8 VÀ 10 phiên) và chu kỳ 4 giai đoạn `ghep_chu_ky` (trong vùng: `pha_wyckoff`; ngoài vùng: thủy triều, KHÔNG BAO GIỜ suy Tích luỹ / Phân phối từ nó; mâu thuẫn hiển thị, không ghi đè), trong `cau_truc_gia.py`; mỗi sự kiện / trạng thái mang `ngay_xay_ra` và `ngay_biet`. CHỈ ĐỂ ĐỌC: không vào điểm, sổ lệnh hay app; `pha_wyckoff.py` không đổi; không một con số lợi nhuận (bất biến 7). Bất biến khi cắt mở rộng xanh trên chuỗi tổng hợp (mọi `t`) và trên cache thật `acf6dca1…` (6.586 phép so, 14.562 sự kiện, 4.135 con sóng, 0 lệch, băm trước = sau); đối chiếu ĐỘC LẬP 4.042 sự kiện trên 71 mã, 0 vi phạm; 37/37 phát đột biến đỏ — riêng đột biến 4 của đặc tả TƯƠNG ĐƯƠNG trên đường pivot thật (gác bằng test hợp đồng). Mốc B5 (mượn). **PR PHẢI hợp nhất bằng `--merge`.** Việc kế: Lát 3 (ô trên app) · BƯỚC sửa KTC sân đấu (Lát 4 chờ nó). Ba câu hỏi cho người dùng, sáu chỗ khác đặc tả và các số mô tả: `docs/STATE.md` BƯỚC 249.
>
> 🧭 **30/10/2026 — BƯỚC 247: Lát 1 của Dow — lõi pivot `cau_truc_gia.py` (mỗi dòng nhật ký mang `ngay_xay_ra` VÀ `ngay_biet`, hai cấp nội bộ/swing, ba họ bộ dò × 10 ô lưới), CHỈ ĐỂ ĐỌC: không vào điểm, sổ lệnh hay app; dụng cụ chỉ-đọc `tools/mo_ta_cau_truc_gia.py` (số mô tả + Tầng B). Bất biến khi cắt xanh trên chuỗi tổng hợp (mọi `t`) và trên cache thật `acf6dca1…` (72 chuỗi, 6.586 phép so, 0 lệch, băm trước = sau); 26 phát đột biến đều đỏ. "Đáy xoay": SONG SONG (`ke_hoach_vao_lenh.tim_day_xoay` không đổi), nửa bước giá GIỮ (đo ở STATE). Không đọc lợi nhuận, không BOS/CHoCH (Lát 2). Mốc B5 (mượn). **PR PHẢI hợp nhất bằng `--merge`.** Việc kế: Lát 2 · BƯỚC sửa KTC sân đấu (Lát 4 chờ nó). Ba câu hỏi cho người dùng và chi tiết: `docs/STATE.md` BƯỚC 247.
>
> 🧭 **30/10/2026 — BƯỚC 246: luồng sổ tay NotebookLM được làm chắc (hướng A, người dùng: *"A ngay, thử notebooklm-py sau bằng tài khoản riêng (Recommended)"*): độ tươi đo bằng NHÃN nguồn so với git (`tools/so_tay.py lay-nhan` + `do-tuoi`, không hỏi mô hình), xoá nhật ký chat có ĐỌC hộp xác nhận bằng mã (`xoa-nhat-ky --buoc 1..4`, quyền thường trực 29/10), câu gửi ≤ 3.800 đơn vị UTF-16 (nút Gửi khoá từ 3.901, không báo), MỌI lệnh JS đồng bộ vì khung ẩn bóp `setTimeout` (lỗi 198) và không `\uXXXX` (lỗi 199), "xong" = ba lần chụp cùng sha256 + nút sao chép, lưu trả lời qua bắt tay SHA-256 (`kiem-tra-loi`; ô `tra_loi` của mục sổ). `SKILL.md` đổi nên đã HỎI THẬT qua chính luồng mới: DƯƠNG, hai trúng là chữ cũ của đoạn bị thay. `notebooklm-py`: chờ người dùng tạo tài khoản riêng. Chờ người dùng: có buộc mọi mục hỏi thật từ một mốc phải mang `tra_loi` + `nhan_nguon_tep`? Chi tiết: `docs/STATE.md` BƯỚC 246.**
>
> 🧭 **30/10/2026 — BƯỚC 245: Lát 0b của Dow — ĐO 34 (cấu trúc giá theo Lý thuyết Dow, chỉ mua / đứng ngoài, 71 mã, cache `acf6dca1…`, vùng trước mốc dữ liệu sạch) ĐÃ KÝ trong `docs/TIEU-CHI-DOC-TRUOC.md`, KHÔNG có dòng mã. Mục 9.2 của đặc tả được chép nguyên văn, trừ số hiệu, băm cache đọc lại (khớp) và MỘT câu: KTC không còn ghim "khối 10 phiên" mà là hàm `san_dau.ktc_khoi_co_cap` ở cấu hình do BƯỚC sửa cách tính KTC khoá (cấu hình ĐẦU TIÊN đạt độ phủ mô phỏng ≥ 90%, chọn chỉ trên mô phỏng sân đấu, không nhìn số Dow); Lát 4 KHÔNG chạy trước khi cấu hình ấy được khoá và ghi vào STATE; không cấu hình nào đạt → dừng, hỏi người dùng.** Lý do: BƯỚC 243 đo khối 10 phủ 0,5425–0,774, 27/27 ô lưới dưới 0,9. Người dùng 30/10: *"Duyệt, sửa câu KTC (Recommended)"*. Sổ tay hỏi thật (câu trả lời ÂM; sổ chỉ thấy STATE tới BƯỚC 234, hai chỗ nó nói rộng hơn nguồn đã ghi); khung chat khoá nút Gửi khi câu > 3.900 ký tự. **Phát hiện:** tra trùng của bản nháp bỏ sót chữ tiếng Việt "đáy xoay" — `ke_hoach_vao_lenh.py` có bộ dò đáy một phía cho cắt lỗ (không phải Dow, nhưng mục 3 của đặc tả nói quá). Mốc B5 (mượn); KHÔNG sửa `LO-TRINH.md`. **PR PHẢI hợp nhất bằng `--merge`.** Việc kế: BƯỚC sửa KTC sân đấu (Lát 4 Dow chờ nó) · Lát 1 Dow · BƯỚC 246 (công cụ sổ tay). Chi tiết: `docs/STATE.md` BƯỚC 245.
>
> 🧭 **29/10/2026 — BƯỚC 243: Lát 3b của C1 — KTC bootstrap khối VÒNG CÓ CẶP (`san_dau.ktc_khoi_co_cap`, L = 10, 5000 lần rút, hạt 0), phép thử độ phủ ở n = 40 · 113 · 252 (`docs/san-dau-do-phu.json`, lệnh `tools/san_dau.py do-phu`), nhãn độ phủ trên MỌI KTC của `bang` (hàm `dinh_dang_ktc` là nơi duy nhất ghép chuỗi KTC danh nghĩa). **Độ phủ đo được dưới 90% ở CẢ 27/27 ô** (L = 10: 54,2–77,4%; L = 21, n = 252: 83,2–84,6%) nên mọi KTC của sân đấu mang nhãn "mẫu quá ngắn"; trên sổ thật cửa sổ chỉ 24 phiên (< 40) nên `bang` KHÔNG in con số KTC nào. Người dùng 29/10: *"71 mã, ghi rõ khác ĐO 32 (Recommended)"* (độ rộng PB-002 trên 71 mã đã quét). Ghi chú của leader: cổng độ rộng của đường thật `do_rong.do_rong_mac_dinh` đọc `backtest.data.CACHE_DIR` (không có trong repo) — kiểm trên GitHub Actions trước khi PB-002 có thể bật ngoài đời. Câu chờ người dùng: chấp nhận nhãn "mẫu quá ngắn" vĩnh viễn hay sửa đặc tả (mục 8.3/8.4) TRƯỚC lượt đọc KTC đầu tiên. **PR PHẢI hợp nhất bằng `--merge`.** Việc kế: Lát 4 (B6/PB-003 + tab app). Chi tiết: `docs/STATE.md` BƯỚC 243.**
>
> 🧭 **29/10/2026 — BƯỚC 242: Lát 3a của C1 — `docs/phuong-an-bong.json` (PB-001 nghỉ 7 ngày sau lỗ; PB-002 độ rộng 0,50 THAY cổng VN-INDEX, một cặp cờ) với luật git (a)–(f) ở `tests/test_phuong_an_bong_git.py`, nguồn độ rộng dựng từ CHÍNH khung giá của bản phát lại (ngày vẫn thiếu thì phiên bị loại khỏi cửa sổ của MỌI tài khoản và PB-002 không mở lệnh ở đó), đường vốn mỗi phiên + gác bảo toàn, rổ, hai thước ở dạng GIÁ TRỊ ĐIỂM, `tools/san_dau.py bang`. Người dùng: *"Giữ tất cả, chỉ ghi nhận (Recommended)"* (chín lệnh #119, #126–#133 ở lại mẫu điều kiện dừng), *"Nhận Δgiá/giá vào (Recommended)"* (lỗi 197: mục 8.1 của đặc tả tự mâu thuẫn, đã sửa), *"Tính từ cùng nguồn giá của bản phát lại (Recommended)"*. Trên sổ thật 28/09–28/10: PB-001 trùng đường thật (luật nghỉ chặn 0 tín hiệu), PB-002 hơn đường thật +0,55 điểm% nhờ tránh hai lệnh cắt lỗ — chưa có KTC. **PR PHẢI hợp nhất bằng `--merge`** (squash đổi mã băm và ngày khai, làm cổng đỏ). Việc kế: BƯỚC 243 (KTC có cặp + độ phủ). Chi tiết: `docs/STATE.md` BƯỚC 242.**
>
> 🧭 **29/10/2026 — BƯỚC 244: đặc tả đọc cấu trúc giá theo Lý thuyết Dow (swing / internal, BOS / CHoCH, thủy triều – con sóng) và ghép chu kỳ Wyckoff 4 giai đoạn, cộng skill `dow-theory-analysis` viết lại từ bản nháp của người dùng. KHÔNG có dòng mã mô-đun nào.** Kiểm kê: repo CHƯA có swing / internal / BOS / CHoCH / HH-HL (chỉ có pha Wyckoff và pivot sàn cổ điển); đặc tả định nghĩa mô-đun thuần có hai thời điểm `ngày xảy ra` / `ngày biết` trên mọi pivot và sự kiện, bất biến khi cắt, ô cạnh "Pha Wyckoff" (chỉ để hiện), phép đo chỉ-đọc ký trước ở dạng BẢN NHÁP (chưa đưa vào `TIEU-CHI-DOC-TRUOC.md`: file luật, chờ người dùng duyệt), và để phần hai chỉ số lại. Người dùng chọn *"Module + hiển thị + đo chỉ-đọc (Recommended)"* · *"Trong repo, .claude/skills (Recommended)"* · *"Ghép chu kỳ 4 giai đoạn, chưa thêm sự kiện (Recommended)"*. Skill thứ hai buộc sửa `tools/cua_mo_phien.py` (danh sách `SKILL_PHU`) và một gác của `tests/test_skill_quy_trinh.py` — bản tin mở phiên sẽ gọi nhầm nó là quy trình bắt buộc nếu không. **Bảy câu ĐÃ CHỐT 29/10/2026** (ký ĐO ở BƯỚC riêng trước Lát 1 · mượn mốc B5, dòng riêng ở lần sửa `LO-TRINH.md` kế · ô chỉ swing + chu kỳ · phần hai chỉ số sau ĐO phần một · giữ ATR (2,4) · chỉ mua · `SKILL_PHU`). Việc kế: BƯỚC khai ĐO (sổ tay hỏi thật, commit riêng), rồi Lát 1. Chi tiết: `docs/thiet-ke-dow-cau-truc.md`, `docs/STATE.md` BƯỚC 244.**
>
> 🧭 **29/10/2026 — BƯỚC 241: hai lỗi của bộ máy sổ THẬT đã sửa — cổng VN-INDEX đọc nến CÙNG NGÀY (lỗi 195; cũ: nguồn mạng kèm giờ làm cổng trễ một phiên, 3/24 ngày tín hiệu đổi phán quyết: 30/09 · 23/10 · 26/10) và MỖI NẾN CHỈ XỬ LÝ MỘT LẦN (lỗi 196; `run_daily` bỏ qua mã đã có dòng quyết định của nến; 1/7 lệnh STOP_LOSS từ 28/09 — MSR #119 — bị cắt bởi cắt lỗ lượt trước vừa nâng). Người dùng: *"Sửa sổ thật dùng nến cùng ngày, làm trước Lát 3 (Recommended)"* và *"Mỗi nến chỉ xử lý một lần, làm trước Lát 3 (Recommended)"*. Lịch sử sổ KHÔNG bị viết lại; hai câu hỏi cho người dùng (có đánh dấu loại #126–#133 và #119 khỏi mẫu điều kiện dừng không) nằm ở PR. Việc kế: Lát 3. Chi tiết: `docs/STATE.md` BƯỚC 241.**
>
> 🧭 **29/10/2026 — BƯỚC 240: Lát 2 của C1 — `san_dau.py` (phát lại thuần qua `paper_runner.buoc_phien`, dựng lại rủi ro từ giá, không chấm lại điểm) + `tools/san_dau.py tuong-duong`. Tầng A (CI) xanh: 7 cấu hình cờ + phiên chỉ-khớp + cổng VN-INDEX thật, bằng nhau TỪNG Ô với `run_session`. Tầng B trên sổ thật KHÔNG đóng nhưng không sai khác nào còn vô danh: 10/16 lệnh thật tái lập đúng 12 cột; phần lệch quy về giá điều chỉnh (HDB · BAF · TCB, ước lượng từ tỷ lệ), mã đang giữ vắng dòng quyết định trước BƯỚC 146, cột `time` kèm giờ làm cổng VN-INDEX chạy thật trễ MỘT phiên so với cache/backtest, và quét nhiều lần một nến cho phép cắt lỗ vừa nâng cắt ngay nến ấy (MSR 01/10). Ba câu chờ người dùng (cổng VN-INDEX trễ một phiên · quét nhiều lần · tiêu chí đóng Tầng B). Việc kế: Lát 3. Chi tiết: `docs/STATE.md` BƯỚC 240.**
>
> 🧭 **29/10/2026 — BƯỚC 239: Lát 1 của C1 (tái cấu trúc, HÀNH VI KHÔNG ĐỔI) — `CauHinhVao` gom mười hai cờ của bộ máy sổ lệnh, nguồn VN-INDEX và độ rộng tiêm được, `buoc_phien` giữ thứ tự bốn bước ở MỘT chỗ, `run_session` là vỏ mỏng. Bảng vàng sinh từ cây `09f7980` (14 kịch bản, 10 mã × 95 phiên) khớp từng ô; đổi mặc định của bất kỳ cờ nào → đỏ. Đặc tả đòi cả "không sửa test cũ" lẫn "vỏ mỏng" nhưng hai gác AST cũ đòi thân `run_session`: đã trỏ chúng sang `buoc_phien`, không đổi khẳng định nào. Chưa có `san_dau.py`. Việc kế: Lát 2. Chi tiết: `docs/STATE.md` BƯỚC 239.**
>
> 🧭 **28/10/2026 — BƯỚC 238: đặc tả C1 (sân đấu) ĐÃ CHỐT, chờ giao mã — người dùng chọn *"Bắt đầu C ngay, C1 trước (Recommended)"* và *"Hoãn việc quy trình không chặn (Recommended)"*. Ba phương án bóng THĂM DÒ (nghỉ sau lỗ 7 ngày, độ rộng thay cổng VN-INDEX, vào lệnh theo kế hoạch B6), phát lại thuần bằng bộ máy THẬT (cách A, gác đầu tiên là phép thử tương đương với sổ thật), KTC bootstrap khối có cặp với độ phủ đo trước khi in. Đã chốt cùng ngày: khối *"10 phiên (Recommended)"*, thước *"Khớp mức giải ngân (Recommended)"*, cửa sổ *"28/09/2026, khi cổng mở (Recommended)"*, bốn điểm còn lại *"Duyệt cả bốn (Recommended)"*; chưa có dòng mã nào. Việc kế: giao Lát 1. Chi tiết: `docs/thiet-ke-c1-san-dau.md`, `docs/STATE.md` BƯỚC 238.**
>
> 🧭 **28/10/2026 — BƯỚC 237: lời dặn B1 nói thẳng tên chỉ số — câu của luật `ma-co-nguon` thêm *"chỉ số thị trường luôn viết đủ tên VN-INDEX"*; máy kiểm (`VIET_TAT`, `_MA`) KHÔNG đổi, "VNI" vắng khỏi dữ kiện vẫn bị bác (BƯỚC 234: VNI là mã niêm yết thật). Người dùng: *"làm nốt"*. Chỉ đổi `bam_loi_dan` của các dòng `hau_kiem` viết từ nay (chỉ được ghi vào dòng, không dùng để chọn lệnh nào viết lại — đã grep).** Chi tiết: `docs/STATE.md` BƯỚC 237.
>
> 📌 **Ghi chép theo yêu cầu người dùng 28/10/2026 (*"note lại"*) — LẦN SỬA `docs/LO-TRINH.md` KẾ TIẾP phải làm gộp một việc:** thêm model dự phòng `gemini-3.5-flash-lite` (BƯỚC 233, `hau_kiem_loi.MODEL_DU_PHONG`: khi 3.8 Flash quá tải B1 gọi MỘT lần model này) vào dòng B1 (:195). `LO-TRINH.md` là file luật nên BƯỚC chạm nó phải hỏi sổ tay thật (Quy tắc 3) — vì thế không sửa riêng ở BƯỚC 237 mà đợi một lần chạm khác. Dòng B1 hiện chỉ nêu 3.8 Flash: không sai (model chính), chỉ thiếu model dự phòng. ✅ **LÀM Ở BƯỚC 255 (05/11/2026):** dòng B1 của `docs/LO-TRINH.md` đã nêu model dự phòng.

> 🧭 **28/10/2026 — BƯỚC 235: soát định kỳ 15 (phần máy và phán), làm sớm 5 ngày. 71/71 lời khai mở lại và phán bằng lệnh hôm nay: 61 THẬT · 7 SAI đã đánh dấu · 3 SAI MỘT PHẦN đã đánh dấu · 0 chưa dấu; đường ngoài repo 0 chết · 18 sử liệu · 72 còn. Phần ngoài công cụ chạy bằng `tools/soat_ngoai_cong_cu.py` (lệnh ghi kèm cây): 17 câu diff, 14 câu STATE BƯỚC 230–233, hàng bảng 68 · 47 — không câu sai chưa xử lý, không lỗi mới, không file luật nào cần sửa (một dòng tuỳ chọn ở `docs/LO-TRINH.md` B1). ĐO 27 lượt đọc 4: CHƯA ĐỦ (quần thể 0 lệnh — sổ có lệnh mới MỞ 27/10, chưa lệnh nào đóng sau 15/10). Sổ tay NotebookLM tươi về `a877ca6` (19 nguồn, STATE tới BƯỚC 234). Lượt 16: 04/11 ✅ (làm đúng 04/11, BƯỚC 254).** Chi tiết: `docs/STATE.md` BƯỚC 235.
>
> ⚠️ **28/10/2026 (BƯỚC 235, soát 15): hai chỗ ở các khối 🧭 BƯỚC 230–233 bên dưới hết đúng; câu cũ giữ nguyên.** (1) *"Soát 15 đúng hạn 02/11 (người dùng chọn)"* / *"Lượt 15 + ĐO 27 lượt đọc 4: hạn 02/11"* (BƯỚC 230–232): người dùng đổi ý 28/10 (*"làm đi"*), phần soát đã LÀM 28/10; hạn kế là Lượt 16: 04/11 ✅ (làm đúng 04/11, BƯỚC 254; khối *Hạn kế* ở dưới). (2) BƯỚC 233, *"5 bị bác vì Flash-Lite trượt luật viết"* và *"chất lượng văn của model dự phòng là câu chờ người dùng"*: BƯỚC 234 đo 9 trong 10 dòng bác là do chính máy kiểm (số viết kiểu Anh, phủ định theo mệnh đề), đã sửa — hai số 2 ĐẠT · 5 BỊ BÁC không còn là số đo chất lượng văn của Flash-Lite; câu chờ ấy còn hay không là việc của người dùng.

> 🧭 **28/10/2026 — BƯỚC 234: máy kiểm lời của B1 nhận văn đúng — số viết kiểu Anh (`17,500`, `1,775.09`) khi một trong hai cách đọc khớp nguồn, cụm cấm nằm trong mệnh đề "không/chưa chứng minh"; trần 2 lần chỉ đếm lần hỏng THẬT (`hau_kiem_loi.lan_hong_that`, tab giữ nguyên). Phát lại 16 dòng thật của tab: đạt 5/16 → 15/16; năm lệnh kẹt (#118 · #119 · #120 · #122 · #126) hồi sinh, viết lại ở lần 3. "VNI" KHÔNG vào danh sách viết tắt (là mã niêm yết thật). Lỗi 193.** Chi tiết: `docs/STATE.md` BƯỚC 234.

> 🧭 **27/10/2026 — BƯỚC 233: B1 lui sang `gemini-3.5-flash-lite` khi 3.8 Flash quá tải (lỗi tạm → gọi dự phòng một lần), hạn chờ 90 s, SDK không thử lại. Lượt đo trên nhánh (run 40530072923): 7/7 lệnh có phản hồi (ba lượt trước liền 0), 2 ĐẠT · 5 bị bác vì Flash-Lite trượt luật viết.** Chất lượng văn của model dự phòng là câu chờ người dùng. Chi tiết: `docs/STATE.md` BƯỚC 233.

> 🧭 **27/10/2026 — BƯỚC 232: công cụ cho lỗi 191 — `tools/soat_ngoai_cong_cu.py` (`diff` · `state` · `hang-bang`, đọc cây bằng `git show`) tái lập đúng mọi số ngoài tầm của lượt soát 14; công cụ soát chính in con trỏ sang nó.** Soát 15 đúng hạn 02/11 (người dùng chọn). Chi tiết: `docs/STATE.md` BƯỚC 232.

> 🧭 **27/10/2026 — BƯỚC 231: `CLAUDE.md` nêu hai ngoại lệ có gác (`run_daily.ghi_ke_hoach_tin_hieu` → `ke_hoach_vao_lenh`; `sheets_store` → `hau_kiem_loi`), hai ô ⚠️ có ngày ở `TIEU-CHI` (ĐO 31 · ĐO 33), lỗi 192 (ô `nguon` của mục sổ tay BƯỚC 230 vỡ thành 524 ký tự — `so_tay.kiem_muc` nay chặn, mục đã dựng lại).** Sổ tay tươi về `bbb516b` (5 nguồn nạp lại, 19 nguồn). Lượt B1 26/10: 0/7 lệnh, cả bảy `503` (model quá tải). Secret `ANTHROPIC_API_KEY` đã xoá theo người dùng (khoá Console: người dùng tự xoá). Lượt 15 + ĐO 27 lượt 4: hạn 02/11. Chi tiết: `docs/STATE.md` BƯỚC 231.

> 🧭 **26/10/2026 — BƯỚC 230: soát 14 xong sớm 2 ngày (71/71 lời khai), ĐO 27 lượt đọc 3 CHƯA ĐỦ (quần thể 0; băm sổ trùng 21/10), sổ tay NotebookLM tươi về `61221db` (19 nguồn, STATE 5 khúc tới BƯỚC 229), ba câu hết đúng ở `docs/LO-TRINH.md` đánh dấu.** Người dùng: B1 giữ mức suy nghĩ *"medium"*. Lỗi 191 (số soát ngoài công cụ không tái lập được). Chờ BƯỚC 231: `CLAUDE.md` :112 và hai ô ⚠️ ở `TIEU-CHI` — mỗi chỗ một câu hỏi sổ tay thật. Lượt 15 + ĐO 27 lượt 4: hạn 02/11. Chi tiết: `docs/STATE.md` BƯỚC 230.

> 🧭 **26/10/2026 — BƯỚC 229: giai đoạn B MỞ, B1 BẬT bằng Gemini 3.8 Flash bậc miễn phí** (API Anthropic cần nạp tín dụng; người dùng: *"Đổi sang Gemini 3.8 Flash (Recommended)"*). Secret `GEMINI_API_KEY`, workflow `hau-kiem-loi.yml` BẬT, chạy 18:17 VN mỗi ngày làm việc. Bậc miễn phí: **20 request/ngày/model** (lỗi 429 thật) và model đang quá tải (503/504) — lệnh hỏng lượt sau viết lại. Hai lượt đo: 4 lệnh được viết, 3 đạt. `NGAY_HAU_KIEM_LOI_BAT_DAU` = 2026-10-26. W43: 57%, không đạt 2/3. Dòng B1 của `docs/LO-TRINH.md` (ANTHROPIC_API_KEY) HẾT ĐÚNG — sửa ở soát 14. Chi tiết: `docs/STATE.md` BƯỚC 229.

> 🧭 **24/10/2026 — BƯỚC 228: luật nghỉ sau lệnh lỗ GÁC theo người dùng (*"Gác luật nghỉ (Recommended)"*), KHÔNG khai UV-002.** Ở ngưỡng 62 của đường thật, nhóm luật nghỉ chặn −0,21% [−2,66 ; +2,76] (n 71) so với −1,34% phần còn lại — cơ chế thấy ở 45/50 không còn; lực xác nhận ước lượng cần ≈ 7 năm; khai thì ngưỡng của UV-001 giảm một nửa. Họ ĐO 30–33 đóng hết, không ý nào đổi đường thật. `NGHI_SAU_LO_NGAY` vẫn 0, `docs/ung-vien.json` không đổi. Chi tiết: `docs/STATE.md` BƯỚC 228.

> 🧭 **24/10/2026 — BƯỚC 227, ĐO 30b (chẩn đoán, khai sau kết quả ĐO 30): không nghỉ ở ngưỡng GHIM 50 −1,56% [−2,17 ; −0,92] — gần lượt A (−1,73), xa lượt B (−1,22): phần tốt lên của ĐO 30 đi với LUẬT NGHỈ, không với ngưỡng. CHỜ NGƯỜI DÙNG: khai ứng viên tầng 3 cho luật nghỉ hay gác. ĐO 32 GÁC (người dùng: *"Gác ĐO 32; chẩn đoán ĐO 30 trước (Recommended)"*).** Ở ngưỡng 50, 166 lệnh vào lại ngay sau một lệnh lỗ −2,45% so với −1,21% phần còn lại. Kết cục A⁺ của ĐO 30 đứng nguyên; `NGHI_SAU_LO_NGAY` vẫn 0. Lỗi 189 (băm M0 thư mục vắng ra băm rỗng) đã chặn ở `bam_thu_muc`. Chi tiết: `docs/STATE.md` BƯỚC 227.

> 🧭 **24/10/2026 — BƯỚC 226, ĐO 33 (chốt sụt giảm của sổ: vốn đã chốt tụt > 15% thì chặn mua 20 phiên): kết cục A — không phân biệt được; ý gác lại. XONG HỌ BA PHÉP — CHỜ NGƯỜI DÙNG quyết ứng viên tầng 3 (ĐO 30 A⁺, ĐO 32 A⁺).** A −1,73% · B −1,62% [−2,19 ; −1,02], ngưỡng IS 45 cả hai; Δ +0,11; 3 lần đóng băng; 55 lệnh bị chặn là nhóm đỡ tệ (−0,23%); sụt giảm tối đa không đổi (37,1% · 37,7%). ĐO 32: phần tốt lên đi với ngưỡng 62 (ĐO 32b), không với cổng độ rộng. `CHOT_SUT_GIAM_NGUONG` vẫn 0. Chi tiết: `docs/STATE.md` BƯỚC 226.

> 🧭 **24/10/2026 — BƯỚC 225, ĐO 32b (chẩn đoán, khai sau kết quả ĐO 32): cổng VN-INDEX ở ngưỡng GHIM 62 −1,11% [−1,99 ; −0,16] — gần lượt B (−1,26), xa lượt A (−1,73).** Phần tốt lên của ĐO 32 đi với ngưỡng 62, không với cổng độ rộng. Kết cục A⁺ của ĐO 32 đứng nguyên; người dùng quyết ứng viên sau khi xong họ 3 phép. Không dùng để đổi ngưỡng (chọn ngưỡng bằng OOS là bất biến 7). Chi tiết: `docs/STATE.md` BƯỚC 225.

> 🧭 **24/10/2026 — BƯỚC 224, ĐO 32 (độ rộng thị trường thay cổng VN-INDEX): kết cục A⁺ — CHỜ NGƯỜI DÙNG.** A −1,73% [−2,28 ; −1,17] · B −1,26% [−2,10 ; −0,41], ngưỡng IS B = **62**; Δalpha +0,46 — gộp cả phần đổi ngưỡng, và 105 lệnh bị chặn không tệ hơn phần còn lại (−1,75 · −1,72). Lượt C không cổng thị trường −2,16%: cổng VN-INDEX đỡ 0,43. Phép 2 trong họ 3; ĐO 33 (chốt sụt giảm của sổ) bản nháp chờ duyệt. Người dùng cho ĐO 30: *"Chờ xong họ 3 phép rồi quyết (Recommended)"*. `CONG_VNI_BAT` vẫn True, `DO_RONG_NGUONG` vẫn 0. Chi tiết: `docs/STATE.md` BƯỚC 224.

> 🧭 **23/10/2026 — BƯỚC 223, ĐO 31 (lọc IMOM nhóm thấp): kết cục A — không phân biệt được; ý IMOM gác lại.** A −1,73% [−2,28 ; −1,17] · B −1,63% [−2,26 ; −0,93], ngưỡng IS B = 52; Δalpha +0,10. Nhóm bị lọc lại là nhóm đỡ tệ nhất (−0,65%). Phép 1 trong họ 3 trên cùng vùng OOS; ĐO 32 (độ rộng thị trường) · ĐO 33 (chốt sụt giảm của sổ) chưa khai. `LOC_IMOM_PHAN_VI` ở nguồn vẫn 0. Chi tiết: `docs/STATE.md` BƯỚC 223.

> 🧭 **23/10/2026 — BƯỚC 221, ĐO 30 (nghỉ 7 ngày lịch sau lệnh lỗ): kết cục A⁺ — CHỜ NGƯỜI DÙNG.** Dòng "BẬT · theo ngày" trên cache `acf6dca1…`: A (không nghỉ) −1,73% [−2,28 ; −1,17] · B (nghỉ 7) −1,22% [−1,90 ; −0,55], ngưỡng IS B = 50; Δalpha +0,51; vẫn THUA chuẩn. Theo kết cục ký trước: người dùng quyết có khai ứng viên tầng 3 (`docs/LO-TRINH.md` C7, sớm nhất 11/2026) hay gác. `NGHI_SAU_LO_NGAY` ở nguồn vẫn 0 — đường chạy thật không đổi. Chi tiết: `docs/STATE.md` BƯỚC 221, `docs/TIEU-CHI-DOC-TRUOC.md` ĐO 30.

> 🧭 **09/10/2026 — BƯỚC 166: người dùng chốt phiên quyết định A5.** Câu trả lời NGUYÊN VĂN, hệ quả và việc kế ở
> `docs/QUYET-DINH-CHO.md` (Q1–Q12) và `docs/STATE.md` BƯỚC 166. Tóm tắt:
>
> - ✅ **Q1** đường quét thật **giữ 0 mẫu** (*"Giữ 0 mẫu (Recommended)"*); mọi báo cáo so backtest với sổ thật nêu chỗ lệch 44↔0.
> - ✅ **Q2** giữ vế 3 điều kiện dừng tạm, thiết kế lại ở giai đoạn C (mốc **C6**, `docs/LO-TRINH.md`), chốt bằng văn bản TRƯỚC khi sổ thật chạm `N_TOI_THIEU`.
> - ✅ **Q3** Streamlit Cloud ĐÃ KIỂM: app chạy từ `main`, nhật ký cài `vnai==2.6.2` · `vnstock==4.0.9` từ `requirements.txt` ⇒ dòng `--extra-index-url` CÓ hiệu lực; Cloud chạy hạng **silver** (không phải free) — 🔴 **HẾT ĐÚNG từ 22/11/2026:** gói Silver hết hạn ngày ấy và người dùng 20/11/2026 *"Không gia hạn nữa"* (BƯỚC 286). URL do người dùng đưa, **cố ý không lưu trong repo công khai**.
> - ✅ **Q4** chờ số đếm thật của bộ kéo giá trước khi nới "từ chối cả bảng".
> - ✅ **Q5** `luu_do18` · `luu_do20`: người dùng *"Xoá cả hai (Recommended)"* (02/10), xác nhận lại *"Đưa lại vào Thùng rác"* (09/10); nay ở Thùng rác Windows, `luu_do22` giữ nguyên. Đường `luu_do18/…` (BƯỚC 142) và `luu_do20/…` (ĐO 22) KHÔNG chạy lại được từ đường đã ghi.
> - ✅ **Q6** chấp nhận `vnii` gửi `operation`; **Q8** báo lỗi `vnstock_ezchart` soạn lại NGOÀI repo, người dùng gửi hãng. **Q10 (A4)** không tách `docs/STATE.md`.
> - **KHÔNG CÒN CÂU NÀO CHỜ (BƯỚC 172, cùng ngày 09/10/2026):** người dùng trả lời nốt bốn câu. ✅ **Q7** *"Gỡ khỏi repo (Recommended)"* — `backtest/fundamentals/` gỡ khỏi chỉ mục git và vào `.gitignore` (lịch sử git cũ vẫn chứa tệp; dữ liệu còn ở máy người dùng). ✅ **Q11** *"Tắt bằng mã ở cả hai (Recommended)"* — `VNSTOCK_TELEMETRY=off` đặt trong `app.py`, `run_daily.py` và `env:` cấp job của mọi workflow cài `requirements.txt`. ✅ **Q12** bỏ hẳn thanh trượt ngưỡng mua; app chỉ ĐỌC `paper_trading.BUY_THRESHOLD`; phán quyết vào lệnh giao cho agent — mốc **B6** · **C7** ở `docs/LO-TRINH.md` (B6 chưa dựng — ⚠️ HẾT ĐÚNG: B6 phần 1 dựng ở BƯỚC 173 ngày 10/10/2026; ĐO 25 ra kết cục B ở BƯỚC 179 ngày 12/10/2026). ✅ **Q13** *"đồng ý không tính"* — lệnh mở trước nhật ký "vì sao" không tính vào tiêu chí ra khỏi giai đoạn B (chuông `chuong-bai-hoc.yml` đã chạy đúng như vậy).

⛔ **TẠM NGỪNG `vnstock` / `vnai` từ 25/09/2026** — `docs/STATE.md`
BƯỚC 122. PyPI đặt hai gói ở trạng thái *quarantined*. Người dùng chốt:
không chạy app hay bất kỳ mã/test nào NHẬP hai gói; không cài, nâng, gỡ
gói; ba workflow `quet-so-lenh` · `canh-cong-c5` · `chuong-nguon-dung`
đang TẮT. Mở lại chỉ khi hãng giải thích VÀ người dùng cho phép — PyPI
gỡ quarantine thôi chưa đủ. Trong lúc này CI của mọi PR đỏ ở bước cài
gói, nên **không PR nào merge được**. Việc làm được: mã không chạm hai
gói, chạy dưới rào chặn nạp gói (cách dựng: BƯỚC 122).

> 🟡 **ĐỔI 26/09/2026 — hai điều kiện mở lại đã có, PyPI thì CHƯA.** Hãng
> phát hành `vnstock` 4.0.9 · `vnai` 2.6.2 trên kho riêng
> (`vnstocks.com/api/simple`), CHANGELOG mục *Security* giải thích: bản cũ ghi
> khối lệnh vào file luật toàn cục của trợ lý AI mỗi lần import. Người dùng
> cho phép: **nâng máy qua ĐO 19** (`docs/TIEU-CHI-DOC-TRUOC.md`), rồi CI và
> Streamlit Cloud **cài từ kho hãng** — bước riêng, sau ĐO 19. ✅ **Cả hai
> đã làm:** ĐO 19 ra NÂNG ĐƯỢC ở cả hai chặng (BƯỚC 126); `requirements.txt`
> thêm kho hãng và ghim đúng bản (BƯỚC 127). PyPI lúc 07:27
> UTC vẫn *quarantined*. Ba workflow **vẫn TẮT** — bật lại cần người dùng cho
> phép riêng, vì cổng lệnh ảo đã mở (BƯỚC 125) — và từ 27/09 nó mở trên `main`.
> 🔴 **HẾT ĐÚNG từ 28/09/2026 — BƯỚC 138:** người dùng cho phép (*"Bật lại đi"*), bật ~07:15 UTC.

> 🧭 **CUỐI NGÀY 26/09/2026 — đọc trước khi làm tiếp.**
>
> - **#171 ĐÃ MERGE vào `p0/harness-chat-che`** (`1a84379`, 17:03). Hai
>   check `kiem-dinh` xanh trên `c6f1ecd`; năm cổng ở máy xanh — 1440
>   passed — **chạy với `PYTHONUTF8=1`** (gạch thứ ba).
> - ~~**Chưa vào `main`:** #170 (nháp, `p0/…` → `audit/…`) rồi #169
>   (`audit/…` → `main`). CI cũ của cả hai ĐỎ từ thời tạm ngừng (8–12 giây,
>   chết ở bước cài gói). Commit ghi khối này đẩy lên `p0/…` nên CI của #170
>   chạy lại; #169 cần một lượt chạy lại riêng. Qua được bước cài từ kho
>   hãng hay không: **CHƯA đo** trên hai nhánh ấy. Bỏ nháp #170 là việc của
>   người dùng.~~ **XONG 27/09** — khối ngay dưới.
> - **Cổng 1 ở máy ĐỎ 2 test nếu shell thiếu `PYTHONUTF8=1`** (đo 26/09):
>   `test_doi_chung_ngoai_venv.py::test_DUNG_CU_DAN_khong_chet_khi_THIEU_venv_doi_chung`
>   và `test_nhat_ky_cua_bash.py::test_DUNG_CU_DOC_chay_duoc_va_THOAT_2_khi_luat_khong_co`.
>   Tiến trình con in stderr bằng cp1252 (byte `0x97` = `—`), test đọc
>   UTF-8 nên `stderr` thành `None`. CI (Linux) không gặp. Hai file ấy không
>   nằm trong diff #171 — lỗi có từ trước, lộ ra theo môi trường shell.
>   **Chưa sửa**; sửa đúng là cho dụng cụ `reconfigure` stderr sang UTF-8
>   hoặc cho test truyền `encoding` — việc riêng, cần một BƯỚC.
>   ✅ **ĐÃ SỬA 27/09 — BƯỚC 129.** Và câu *"lộ ra theo môi trường shell"*
>   đo lại được: hôm ấy cổng chạy KHÔNG theo công thức
>   `export PYTHONIOENCODING=utf-8` (`references/cong-thuc-chay.md`); dụng
>   cụ cũ + biến ấy thì xanh. Nay dụng cụ xanh cả khi không có biến nào.
> - **Hai worktree ĐO 18 đã gỡ** (người dùng cho phép). 18 file dữ liệu
>   (`wf_*.db` · `sl_pattern_memory.json`) **không xoá** — chuyển sang
>   `C:\Users\cuong\.gemini\antigravity\scratch\luu_do18\`. Xoá hẳn thì hỏi <!-- duong-da-chet: người dùng quyết xoá 02/10/2026 (Q5, BƯỚC 166); thư mục đã chuyển vào Thùng rác Windows, đường cũ không còn -->
>   người dùng.

> 🧭 **27/09/2026 — CHUỖI PR ĐÃ VÀO `main`.**
>
> - Người dùng cho bỏ nháp #170; năm cổng xanh trên `b5518a4` (1440 passed,
>   `PYTHONUTF8=1`) → #170 merge vào `audit/…` (`c310cd7`, cùng tree
>   `c0c6057` với `b5518a4`) → CI #169 chạy lại, **qua được bước cài từ kho
>   hãng**, hai check xanh → #169 **tự merge** (bật trên thanh PR, không phải
>   agent bật) kiểu squash thành `41bb329` trên `main`. BƯỚC 121–127 nay ở
>   `main`.
> - ~~**Streamlit Cloud chưa kiểm:** BƯỚC 127 ghi *"nó có đọc
>   `--extra-index-url` hay không thì chỉ biết sau khi #169 vào `main` — mở
>   app và đọc, đừng suy"*. Nay tới lúc ấy.~~ ✅ **ĐÃ KIỂM 09/10/2026 (BƯỚC 166):** leader đọc nhật ký "Manage app": `vnai==2.6.2` · `vnstock==4.0.9` cài bằng `uv` từ `requirements.txt` ⇒ `--extra-index-url` CÓ hiệu lực; hạng silver. 🔴 **Silver hết hạn 22/11/2026, người dùng 20/11/2026 *"Không gia hạn nữa"* (BƯỚC 286);** từ 10/11/2026 `vnstock` còn không cài được nữa (BƯỚC 267).
> - Lượt soát định kỳ 6 + BƯỚC 128 (gác sổ soát phạt việc soát xong) — PR
>   riêng từ nhánh `soat/27-09-luot-6`.
> - Vế `PYTHONUTF8` ở khối trên: **đã sửa, BƯỚC 129** — sáu dụng cụ đặt lại
>   cả stderr, gác AST mới canh.
> - **Soát chéo NotebookLM có công cụ (BƯỚC 130):** cách làm ở
>   `.claude/skills/quy-trinh-lam-viec/references/soat-cheo-notebooklm.md`;
>   dựng câu hỏi `tools/so_tay.py hoi`, ghi sổ `tools/so_tay.py ghi`. Không
>   thêm skill thứ hai (gác `test_CHI_CO_MOT_skill_quy_trinh`), không hook,
>   không workflow — lý do ở BƯỚC 130.
>
> **CUỐI NGÀY 27/09.** #173 (BƯỚC 128) · #174 (BƯỚC 129) · #175 (BƯỚC 130)
> đã vào `main`, cả ba squash; năm cổng xanh trên từng cây, **không** đặt
> biến UTF-8 nào từ BƯỚC 129.
>
> - **Sổ tay NotebookLM đã nạp lại 27/09** từ `main` `a19915a`: **11 nguồn**
>   (10 cũ + `references/soat-cheo-notebooklm.md`), đổi tên gọn. 10 nguồn
>   cũ — bản chụp dừng ở BƯỚC 120, kiểm bằng nội dung — đã XOÁ, người dùng
>   cho phép. Hỏi lại sau khi nạp: sổ tay trích đúng tiêu đề BƯỚC 130.
>   Nạp lại lần sau khi `main` đi xa: `references/soat-cheo-notebooklm.md`.
> - **Chờ người dùng:** ~~(1) địa chỉ app Streamlit Cloud — repo không lưu —
>   để kiểm việc treo từ BƯỚC 127; (2) vế 3 điều kiện dừng của cổng lệnh ảo;~~ ✅ đã quyết 09/10 (BƯỚC 166, Q3 · Q2);
>   ~~(3) bật lại ba workflow~~ ✅ bật 28/09 (BƯỚC 138) — cổng lệnh ảo nay MỞ trên `main`, nên bật
>   `quet-so-lenh` là bắt đầu sinh lệnh ảo thật; ~~(4) xoá hẳn
>   `scratch/luu_do18/` hay giữ~~ ✅ đã quyết 09/10 (BƯỚC 166, Q5: xoá, đã ở Thùng rác). <!-- duong-da-chet: nguoi dung quyet xoa 09/10/2026 (Q5, BUOC 166), thu muc o Thung rac -->
> - **Hạn kế:** 29/09 — đọc ĐO 14 (khối dưới; ✅ BƯỚC 139) và lượt soát định kỳ 7 (nhịp
>   2 ngày từ lượt 6 ngày 27/09; ✅ BƯỚC 140). Lượt 8: 01/10 (✅ BƯỚC 151).
>   Lượt 9: 03/10 (✅ BƯỚC 158, 06/10). Lượt 10: 08/10 (✅ BƯỚC 160, 07/10).
>   Lượt 11: 09/10 (✅ BƯỚC 163, 08/10). Lượt 12: 15/10 (✅ BƯỚC 188, 14/10; nhịp 7 ngày
>   kể từ NGÀY LÀM lượt 11, 08/10 — BƯỚC 164; hạn 10/10 cũ bị thay bởi quyết định người dùng 08/10).
>   Lượt 13: 21/10 (✅ BƯỚC 213, 21/10; nhịp 7 ngày kể từ NGÀY LÀM lượt 12, 14/10 — BƯỚC 188), làm kèm
>   **lượt đọc 2 ĐO 27** (ĐO 27 chỉ đọc kèm lượt soát, cộng dồn — `docs/TIEU-CHI-DOC-TRUOC.md`,
>   mục *Nhịp đọc*; BƯỚC 197): kết cục CHƯA ĐỦ, quần thể 0 lệnh.
>   Lượt 14: 28/10 (✅ BƯỚC 230, 26/10 — làm sớm 2 ngày theo người dùng; nhịp 7 ngày kể từ
>   NGÀY LÀM lượt 13, 21/10 — BƯỚC 213), làm kèm
>   **lượt đọc kế của ĐO 27** (cùng quy ước cộng dồn).
>   Lượt 15: 02/11 (✅ BƯỚC 235, 28/10 — làm sớm 5 ngày theo người dùng *"làm đi"*; nhịp 7 ngày kể từ
>   NGÀY LÀM lượt 14, 26/10 — BƯỚC 230), làm kèm
>   **lượt đọc 4 ĐO 27**: kết cục CHƯA ĐỦ, quần thể 0 lệnh.
>   Lượt 16: 04/11 (✅ BƯỚC 254, 04/11 — đúng hạn; nhịp 7 ngày kể từ NGÀY LÀM lượt 15, 28/10 — BƯỚC 235), làm kèm
>   **lượt đọc 5 ĐO 27**: kết cục CHƯA ĐỦ, quần thể 5 lệnh (4 có lịch, 0 mang nhãn; #128 TCB mang nhãn nhưng lịch không đọc được).
>   Lượt 17: 11/11 (✅ BƯỚC 268, 12/11 — trễ 1 ngày; nhịp 7 ngày kể từ NGÀY LÀM lượt 16, 04/11 — BƯỚC 254), làm kèm
>   **lượt đọc 6 ĐO 27**: kết cục CHƯA ĐỦ, quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT; #128 TCB không đọc được lịch trong lượt đọc).
>   Lượt 18: 19/11 (✅ BƯỚC 283, 19/11 — đúng hạn; nhịp 7 ngày kể từ NGÀY LÀM lượt 17, 12/11 — BƯỚC 268), làm kèm
>   **lượt đọc 7 ĐO 27**: kết cục CHƯA ĐỦ, quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT; #128 TCB không đọc được lịch lần thứ ba; băm sổ không đổi từ lượt 6).
>   Lượt 19: 26/11 (✅ BƯỚC 302, 26/11 — đúng hạn; nhịp 7 ngày kể từ NGÀY LÀM lượt 18, 19/11 — BƯỚC 283), làm kèm
>   **lượt đọc 8 ĐO 27**: kết cục CHƯA ĐỦ, quần thể 6 lệnh (5 có lịch, 0 DƯƠNG THẬT; #128 TCB không đọc được lịch lần thứ tư; băm sổ không đổi từ lượt 6).
>   Lượt 20: 03/12 (✅ BƯỚC 315, 03/12 — đúng hạn; nhịp 7 ngày kể từ NGÀY LÀM lượt 19, 26/11 — BƯỚC 302), làm kèm
>   **lượt đọc 9 ĐO 27**: kết cục CHƯA ĐỦ (băm sổ `8649121a934ae459` BẰNG băm lượt 8, 133 lệnh; luật BƯỚC 303: chỉ ghi băm).
>   Lượt 21: 10/12 (✅ BƯỚC 325, 11/12 — trễ 1 ngày; nhịp 7 ngày kể từ NGÀY LÀM lượt 20, 03/12 — BƯỚC 315), làm kèm
>   **lượt đọc 10 ĐO 27**: kết cục CHƯA ĐỦ (băm sổ `8649121a934ae459` BẰNG băm lượt 8, 133 lệnh; luật BƯỚC 303: chỉ ghi băm).
>   Lượt 22: 18/12 (✅ BƯỚC 328, 19/12 — trễ 1 ngày; nhịp 7 ngày kể từ NGÀY LÀM lượt 21, 11/12 — BƯỚC 325), làm kèm
>   **lượt đọc 11 ĐO 27**: kết cục CHƯA ĐỦ (băm sổ `8649121a934ae459` BẰNG băm lượt 8, 133 lệnh; luật BƯỚC 303: chỉ ghi băm).
>   Lượt 23: 26/12 (✅ BƯỚC 348, 26/12 — đúng hạn; nhịp 7 ngày kể từ NGÀY LÀM lượt 22, 19/12 — BƯỚC 328), làm kèm
>   **lượt đọc 12 ĐO 27**: kết cục CHƯA ĐỦ (băm sổ `8649121a934ae459` BẰNG băm lượt 8, 133 lệnh; luật BƯỚC 303: chỉ ghi băm).
>   Lượt 24: 02/01/2027 (nhịp 7 ngày kể từ NGÀY LÀM lượt 23, 26/12 — BƯỚC 348), làm kèm
>   **lượt đọc 13 của ĐO 27** nếu ĐO chưa đủ. ✅ **Nhịp đọc hằng tuần GIỮ (người dùng 20/12/2026, BƯỚC 332):** trả lời *"Giữ nhịp đọc ĐO 27 hằng tuần không? Tôi đề xuất giữ."* bằng *"Duyệt theo đề xuất của bạn"*. ⚠️ **Từ BƯỚC 303 (26/11/2026, người dùng *"Sổ không đổi thì chỉ ghi băm (Recommended)"*; `### SỬA ĐO 27` ở `docs/TIEU-CHI-DOC-TRUOC.md`):** lượt đọc 9 kéo sổ MỘT lần chỉ-đọc để lấy băm; nếu băm BẰNG băm của lượt đọc đầy đủ gần nhất (lượt 8) thì chỉ ghi MỘT dòng *"băm sổ không đổi → kết cục giữ nguyên"* (CHƯA ĐỦ) — không kéo giá, không đọc lịch sự kiện, không chạy ba đối chứng; có lệnh mới đóng thì chạy ĐỦ như trước.
> - **Lịch nghỉ 2027 của `lich_giao_dich` (bảng chỉ phủ tới 2026-12-31) — tra lại 10/12 (kèm soát 21), 17/12, 24/12; hạn cứng 28/12/2026.** Tra 03/12/2026: CHƯA thấy thông báo 2027 của HOSE/HNX/VSDC. Tiền lệ: TB 2079/TB-SGDHCM ngày 26/12/2024 (lịch 2025); 2294/TB-SGDHCM ngày 09/12/2025 (lịch 2026, `docs/STATE.md` BƯỚC 298). Nguồn chính thức cho khu vực công, chỉ dùng để đối chiếu (KHÔNG phải lịch của Sở): Thông báo 11483/TB-BNV ngày 09/10/2026 (Tết Đinh Mùi 04–10/02/2027, Quốc khánh 02–03/09/2027). Hết hạn mà chưa có thông báo của Sở thì hỏi người dùng có mở rộng lịch một phần hay không. Số BƯỚC 316 giữ cho lượt nhập lịch; lượt ấy chạm số của `docs/LO-TRINH.md` nên phải hỏi thật sổ tay. Ghi chép tra cứu: `vibe_logs_316/tra_cuu_2027_0312.md` (ngoài repo). 🔴 **ĐÃ XONG 19/12/2026 (BƯỚC 327): bullet này HẾT ĐÚNG ở mọi câu nói bảng "chỉ phủ tới 2026-12-31", "CHƯA thấy thông báo 2027" và "hạn cứng 28/12/2026"; giữ nguyên làm lịch sử.** HOSE đăng thông báo lịch nghỉ 2027 lúc 11/12/2026 16:39:48; leader đọc trong trình duyệt 19/12/2026; bảng `lich_giao_dich` nay phủ tới 2027-12-31 (13 ngày nghỉ). Số BƯỚC 316 KHÔNG dùng (để trống, giữ thứ tự STATE): lượt nhập lịch mang số 327; lượt ấy đã hỏi thật sổ tay vì chạm `docs/LO-TRINH.md` (`docs/soat-notebooklm.json`, BƯỚC 327).
> - **Lịch nghỉ 2027 — tra 11/12/2026 (soát 21, trễ một ngày).** CHƯA thấy thông báo 2027 của HOSE/HNX/VSDC: năm lượt tìm web và bốn lần đọc trực tiếp (`vsdc.vn` liệt kê tin tới 11/12/2026 08:30, không có thông báo lịch nghỉ 2027; `hsx.vn/vi/tin-tuc` trả khung rỗng; `hnx.vn` lỗi chứng chỉ; `vsd.vn` sai tên máy chủ); thêm lời leader, đọc trực tiếp `https://www.hsx.vn/vi/lich-giao-dich` ngày 11/12/2026: chỉ có thông báo ngày 24/11/2026, chưa có lịch 2027 (`hnx.vn` chưa đọc được). *"Chưa thấy"* là kết quả của lượt TÌM, không phải *"chưa có"*. Bảng `lich_giao_dich` vẫn phủ tới 2026-12-31, KHÔNG sửa; nếu thông báo xuất hiện thì leader mở BƯỚC riêng (chạm số của `docs/LO-TRINH.md`, nên hỏi thật sổ tay). Tra tiếp 17/12 và 24/12, hạn cứng 28/12/2026 như bullet trên. 🔴 **ĐÃ XONG 19/12/2026 (BƯỚC 327): *"CHƯA thấy thông báo 2027"*, *"`lich_giao_dich` vẫn phủ tới 2026-12-31, KHÔNG sửa"* và *"nếu thông báo xuất hiện thì leader mở BƯỚC riêng"* HẾT ĐÚNG; giữ nguyên làm lịch sử.** Thông báo của HOSE được đăng 16:39:48 ngày 11/12/2026; bullet này không ghi giờ của lượt đọc `hsx.vn/vi/lich-giao-dich`, nên không biết nó nằm trước hay sau giờ đăng. BƯỚC riêng là BƯỚC 327 (đã hỏi thật sổ tay).
> - **P2 bắt đầu — BƯỚC 131 (P2a):** module thuần `nhat_ky_vi_sao.py`
>   (dòng VÀO lúc khớp · dòng ĐÓNG: R trên cắt lỗ BAN ĐẦU, so rổ, hậu kiểm
>   máy). **Chưa nối** vào `paper_trading` — việc kế là **P2b**: ghi dòng VÀO
>   trong `fill_pending` (trước mọi lần nâng stop), dòng ĐÓNG khi lệnh
>   đóng, bảng SQLite + tab Sheets mới theo `COT_NHAT_KY`. P2c (hậu kiểm
>   lời bằng Claude) cần người dùng tự đặt khoá API.
>   🔴 **"Chưa nối" HẾT ĐÚNG từ 28/09 — BƯỚC 134** (khối dưới).
> - **BƯỚC 132 (P2b-1):** `boi_canh_luc_tin_hieu` — bối cảnh GIÀU (người
>   dùng chọn): VN-INDEX so MA50 + số đo rủi ro + khối lượng, đọc từ kết
>   quả phân tích và VN-INDEX cắt đúng biểu thức `is_vni_bullish`. Người
>   dùng chọn: **chỉ sổ THẬT ghi nhật ký** (`cho_phep_so_that`), backtest
>   không. Nối dây: gọi hàm này trong `consider_entry` (lúc có `result`),
>   truyền `market_filter.get_vni_df()` — KHÔNG `chi_so_moi_nhat()`.
>
> **28/09/2026 — BƯỚC 134 (P2b-2): NHẬT KÝ ĐÃ NỐI vào sổ thật.** Dòng mở
> lúc tín hiệu (`consider_entry`, bối cảnh), nửa VÀO lúc khớp
> (`fill_pending`, cắt lỗ BAN ĐẦU), nửa ĐÓNG ở `run_daily` trước khi đẩy
> (`hoan_tat_nhat_ky`, rổ VN-INDEX). Tab Google Sheets thứ ba `nhat_ky`,
> tạo ở lần `push()` kế tiếp. Chưa có dòng thật nào — ba workflow vẫn tắt.
> 🔴 **HẾT ĐÚNG từ 28/09/2026 — BƯỚC 138:** 6 dòng thật trên tab `nhat_ky` (lệnh 118–123).
> Việc tách ra: sàn HOSE ±7% áp cho cả mã HNX/UPCoM lúc khớp (BƯỚC 134,
> mục *Việc tách ra*).
>
> **28/09/2026 — BƯỚC 136: việc tách ra ở trên ĐÃ ĐO VÀ ĐÃ SỬA.** Rổ có 4 mã
> HNX + 3 mã UPCoM (VCI = KBS). Sổ thật chưa từng dính (117/117 lệnh mở có
> dòng); walkforward thì có (7/582 lệnh OOS của lượt 4 ĐO 18). Người dùng
> chọn: giá MỞ CỬA không kiểm biên độ sàn — chỉ chặn khi lệch vượt biên rộng
> nhất 15%; lệnh không khớp đóng ở `HUY` thay vì bị xoá, nên `trades` chỉ
> thêm và `push()` không còn bị từ chối vì nó. **ĐO 20: kết cục 1** — Δ alpha
> +0,03 (theo mã) và 0,00 (theo ngày), nhỏ hơn nửa bề rộng KTC; đối chứng ra
> lại ĐO 18 từng chữ số. Hai dòng BẬT trong `CLAUDE.md` nay là số ĐO 20.
> Còn treo, việc riêng: cột `exchange` ghi `HOSE` cho mọi mã; bước giá mã
> HNX tính theo thang HOSE.
> ✅ **Đã ĐO và ĐÃ SỬA ở BƯỚC 143 (29/09/2026)** — người dùng chọn phương án A;
> ĐO 22 (30/09) đo lại hai dòng bật chi phí: **kết cục 1** — Δ alpha −0,07 (theo mã) ·
> −0,20 (theo ngày), trong nửa bề rộng KTC; hai dòng BẬT mới: 397 lệnh −1,16% ·
> 619 lệnh −1,68% (`docs/STATE.md` BƯỚC 143). `CLAUDE.md` chưa cập nhật bảng.
> 🔴 **HẾT ĐÚNG từ 30/09 — BƯỚC 145:** `CLAUDE.md` viết lại mang hai dòng BẬT
> ĐO 22 (câu "nay là số ĐO 20" ở trên cũng hết đúng). Lượt soát 8, BƯỚC 151.
> **CUỐI NGÀY 28/09.** #180 (BƯỚC 134, `60d6598`) và #181 (BƯỚC 135,
> `617eef1`) đã vào `main`; BƯỚC 137 lên PR riêng.
>
> - **#180 suýt vào `main` với một lỗi làm MỌI lượt quét kẹt**: `pull()` nổ
>   trên Google Sheet thật (gspread trả `[[]]` cho tab rỗng; `read_rows` tạo
>   tab khi đọc). Một phiên song song bắt được trước merge; đã sửa, lỗi 107.
>   ⚠️ **Lượt đo ấy để lại một tab `nhat_ky` RỖNG trên Google Sheet thật** —
>   bản đã sửa coi nó là rỗng và lần đẩy kế tiếp ghi tiêu đề vào.
>   ✅ **Người dùng đã quyết 28/09: ĐỂ YÊN** (BƯỚC 136).
> - **BƯỚC 135:** cửa `push-thang-main` hết chặn nhầm tên nhánh `…-main`.
> - **BƯỚC 136 (phiên song song, chưa merge):** sàn ±7% cho HNX/UPCoM + lệnh
>   không khớp đóng ở trạng thái huỷ thay vì xoá — có ĐO 20, người dùng duyệt.
>   ✅ **Đã merge 28/09** — #183, `96f6d46`.
> - **BƯỚC 137:** sổ tay NotebookLM nạp lại, 11 nguồn ghim mã băm
>   `60d6598a…`, nhãn `<file> @60d6598`; độ tươi BƯỚC 134. Cách nạp đúng
>   (thêm trước, xoá sau) nay ở `references/soat-cheo-notebooklm.md`.
> - **Chờ người dùng (không đổi từ 27/09):** ~~URL Streamlit Cloud · vế 3 điều
>   kiện dừng~~ · ~~bật ba workflow~~ (✅ BƯỚC 138) · ~~`scratch/luu_do18/`~~ (✅ cả ba đã quyết 09/10, BƯỚC 166). <!-- duong-da-chet: nguoi dung quyet xoa 09/10/2026 (Q5, BUOC 166), thu muc o Thung rac --> ~~Thêm: tab
>   `nhat_ky` rỗng ở trên.~~ Đã quyết: để yên.
> - **Hạn 29/09:** ĐO 14 (khối dưới; ✅ BƯỚC 139) và lượt soát định kỳ 7 (✅ BƯỚC 140).
>
> **29/09/2026 — BƯỚC 141 và BƯỚC 142.**
>
> - **BƯỚC 141 (#187):** tab *Lịch sử giao dịch* của app hiện nhật ký "vì sao"
>   — CHỈ ĐỌC hai tab Sheets, trạng thái lấy từ sổ lệnh.
> - **BƯỚC 142 (ĐO 21): tầng 3 bắt đầu bằng một phép đo, và nó ra kết cục C.**
>   Ở nhịp giữ lệnh (21 phiên), một ứng viên đúng bằng rào hoà vốn cần hơn một
>   năm dữ liệu chưa nhìn để xác nhận nếu điểm của nó bền (13/30 ở 252 phiên),
>   63 phiên nếu kém bền. *"Xác nhận ≤ 1 mỗi tháng"* là một trần không bao giờ
>   chạm. **Cần người dùng chọn hướng** — (a) chặt, hiếm nâng cấp · (b) *"không
>   thua"* thay cho *"hơn"* · (c) ít ứng viên + (a) — TRƯỚC khi dựng vòng nào.
>   ✅ **Người dùng chọn 29/09: "chấm bóng công khai"** — BƯỚC 144 dựng sổ đăng
>   ký ứng viên (`docs/ung-vien.json`) và phép so cặp (`cham_bong.py`), CHƯA chạy
>   trên dữ liệu thật. P3b xong: dòng quyết định cho mã đang giữ (BƯỚC 146) và
>   tab app "🧪 Chấm bóng" công khai sổ ứng viên (BƯỚC 148). Việc kế: P3c vòng
>   sàng + ứng viên đầu tiên.
>   🔴 **Tên hiển thị ĐỔI từ BƯỚC 157 (02/10/2026):** tab là *"🔬 Kiểm định chiến lược"*, "ứng viên" hiển thị là *"phương án chấm điểm"*.
>   *"Chấm bóng"* chỉ còn là tên NỘI BỘ (module `cham_bong`, sổ `ung-vien.json`, khoá, test); không đổi chúng.
>   ✅ **P3c-1 xong (BƯỚC 153):** khai với `qua_sang: null`, commit sàng điền
>   true/false một lần; K đếm cả dòng chưa sàng. Cổng `tests/test_tien_dang_ky_git.py`
>   đọc lịch sử git (đỏ ở repo nông; CI `fetch-depth: 0`). **PR khai ứng viên phải
>   merge `--merge`, không squash** (squash đổi ngày commit → luật (e) đỏ trên
>   `main`). Việc kế: P3c-2 vòng sàng, P3c-3 ứng viên đầu tiên.
>   🟡 **P3c-2 (BƯỚC 154, 02/10): dụng cụ vào, phép đối chiếu KHÔNG ĐẠT.** Dòng seeded quá thưa cho
>   `ma_tran_cap` (mật độ ô 17,1%, 0 mã đầy đủ); leader chọn sàng trên bảng điểm DÀY tính lại (ĐO 23), nhưng
>   đối chiếu với điểm đã ghi ra `risk_score` ρ 0,749 < 0,95 (giá đổi giữa các lần kéo, chưa chứng minh).
>   `docs/sang-doi-chieu.json` mang KHÔNG ĐẠT nên `sang`/`bang-day` từ chối chạy. ~~**Cần người quyết hướng
>   (ĐO 24 mới · hướng B · dừng) trước P3c-3.**~~ Chi tiết: `docs/STATE.md` BƯỚC 154.
>   ✅ **ĐÃ QUYẾT 02/10/2026 — BƯỚC 155: "Bỏ vòng sàng".** Tầng 3 MỘT vòng: ứng viên khai thẳng vào xác nhận, ≤ 1 mỗi
>   THÁNG dương lịch, `qua_sang: null` nghĩa *vào thẳng xác nhận* (không bao giờ điền); dòng khai trước 02/10 giữ luật
>   cũ. `tools/sang_ung_vien.py` NGỪNG DÙNG nhưng GIỮ để ĐO 23 tái lập. Việc kế: P3c-3 — đề xuất ứng viên đầu tiên cho
>   người dùng duyệt TRƯỚC khi khai (dòng khai không xoá được, tăng K vĩnh viễn).
>   ✅ **UV-001 ĐÃ KHAI 02/10/2026 — BƯỚC 156** (người dùng chọn phương án (a)): bỏ `risk_score` khỏi điểm mua, giữ tỷ lệ chế độ mặc định;
>   K = 1, ngưỡng 0,05; kỳ vọng hợp lý là `DANG CHAM`, KHÔNG phải QUA; lý do là lập luận cấu trúc, rho risk −0,094 trong mẫu chỉ dùng để CHỌN.
>   Việc kế: BƯỚC 157 đổi tên hiển thị tab; biên *"phiên khai_ngay có tính không"* phải ký trước khi nối kết quả vào app.
>   ✅ **ĐO 24 XONG 06/10/2026 — BƯỚC 159:** `close` của `backtest/cache` và `cache_2018` lệch thật (> 0,0101) ở 21,6% nến chung; kết cục ký trước **K2** (`P_adj` 0,409)
>   (con số tính theo đoạn 0,544 là chẩn đoán SAU kết cục, không ký trước). **Giá của P3d (CHƯA làm): một bảng giá kéo MỘT lượt, phủ [T+1, T+22], cùng họ nguồn với agent sống — đừng nối nhiều lượt, đừng đọc cache backtest.** Lợi suất UV-001 chưa có.
>   🔴 **"Giá của P3d (CHƯA làm)" và "biên phải ký trước" HẾT ĐÚNG từ 07/10/2026 — BƯỚC 161 (P3d phần MÃ, chưa merge lúc viết):** `cham_xac_nhan.py` (module thuần) ghép dòng
>   quyết định + MỘT bảng giá thành `ket` cho từng ứng viên; bảng giá là CSV dài `symbol,date,close,nguon,keo_luc` (hai `keo_luc` bị từ chối, giá thiếu bị từ chối và gọi tên, không bao giờ điền giá);
>   `tools/cham_xac_nhan.py` chỉ IN. Biên `khai_ngay` đề xuất ký `>=` (phiên khai_ngay CÓ tính) — **người dùng DUYỆT 07/10/2026**. Chưa chạy trên dữ liệu thật; việc kế (trên máy): phần KÉO giá thật
>   (MỘT lượt, vci rồi kbs), rồi nối vào tab "🔬 Kiểm định chiến lược".
>   ✅ **BƯỚC 162 (07/10/2026, chưa merge lúc viết) — P3d phần 2:** người dùng chọn *"Một mốc cố định"*: vòng xác nhận phán MỘT lần, ở đúng
>   252 phiên CÓ NHÃN đầu tiên (`cham_bong.MOC_DOC`); trước mốc KHÔNG tính Δ/p/z, chỉ hiện tiến độ n/252. Bộ kéo bảng giá một lượt
>   (`keo_bang_gia.py`, `tools/keo_bang_gia.py`) và tiến độ ước theo lịch trên tab app đã dựng — **chưa chạy thật** (cần máy có vnstock).
>   🔴 **Mọi câu cũ nói *"vòng xác nhận phán `QUA` khi p < 0,05/K"* mà không nhắc mốc HẾT ĐÚNG từ BƯỚC 162:** nay là *"khi p < 0,05/K, đọc đúng MỘT lần ở mốc 252
>   phiên có nhãn"*. ⚠️ **Rủi ro CHƯA đo, nêu ở `docs/STATE.md` BƯỚC 162:** phép so chỉ giữ mã có điểm ở MỌI phiên của cửa sổ; trên 252 phiên mã có thời gian đang giữ lệnh
>   (không có dòng quyết định) có thể làm số mã đủ rơi dưới `MIN_MA` — *chưa đo trên dữ liệu thật*; `tools/cham_xac_nhan.py` in số mã đủ trước mốc để theo dõi.
>   🔴 **Leader 08/10: tiền đề *mã đang giữ không có dòng quyết định* HẾT ĐÚNG từ BƯỚC 146 (30/09)** — mã còn vị thế có dòng `acted = 0` (`paper_runner.py`, `LY_DO_DANG_GIU`); dữ liệu UV-001 từ 02/10. Nguồn thiếu ô còn lại (mã lỗi dữ liệu từng phiên, ra/vào rổ) chưa đo — một ĐO độ phủ ký trước.
> - Phiên song song: BƯỚC 140 (#186, soát định kỳ 7) · BƯỚC 143 (bước giá và
>   cột `exchange` theo sàn, phần dư BƯỚC 136; ĐO 22 nếu cần).

> 🧭 **08/10/2026 — GIAI ĐOẠN A của lộ trình ĐANG LÀM (BƯỚC 164).**
> `docs/LO-TRINH.md` vào repo: hai đích (v1.0 vào 28/02/2027; phán quyết UV-001
> vào đầu tháng 11/2027, ƯỚC LƯỢNG vì lịch nghỉ 2027 chưa công bố) và năm giai
> đoạn A–E. Người dùng duyệt khung, "Đồng ý" giảm việc quy trình, hoãn khoá API
> tới giai đoạn B, và bảo bắt đầu. Đã vào máy ở BƯỚC 164: gác `**Mốc:**` cho mỗi
> BƯỚC (A1); nhịp soát 7 ngày và workflow `soat-tuan.yml` cho phần máy (A2); Quy
> tắc 3 thu hẹp, máy phán "có đổi luật" bằng git (A3). A4 (tách `docs/STATE.md`
> theo tháng) và A5 (hàng đợi quyết định) là phần còn lại của giai đoạn. Lượt 12:
> 15/10 (✅ BƯỚC 188, 14/10; dòng hạn ở khối "Hạn kế" trên). Lượt 13:
> 21/10 (✅ BƯỚC 213, 21/10; hạn lượt 14 = 28/10, dòng hạn ở khối "Hạn kế" trên). File ngoài repo
> `~/.claude/rules/vibe-preview.md` còn ghi luật Quy tắc 3 cũ — leader sửa sau
> khi PR của BƯỚC 164 được merge.
>
> ⚠️ **21/10/2026 (BƯỚC 213): câu "còn ghi luật Quy tắc 3 cũ" hết đúng từ 08/10/2026.**
> `grep -n "THU HẸP" ~/.claude/rules/vibe-preview.md` ra dòng 53 (*"Sổ tay NotebookLM (chốt
> 18/09/2026; THU HẸP 08/10/2026, từ BƯỚC 164)"*), và `ls -la` cho tệp 4711 byte, sửa lúc
> 2026-10-08 15:48. Công cụ soát không thấy câu này vì cụm "còn ghi" không thuộc `PHU_DINH`;
> câu cũ giữ nguyên làm sử liệu.

> 🧭 **15/10/2026 — BƯỚC 192–197: hai ĐO về nhãn sự kiện quyền; B6 phần 2 chạy thật.**
>
> - **ĐO 26 (BƯỚC 192–193) ra K0**, nên chưa kết luận được gì về hai ngưỡng của nhãn sự kiện quyền.
>   Bản ký giả định lệnh trong sổ mang giá khớp CHƯA điều chỉnh. Thực tế 113 lệnh MÔ PHỎNG mang giá
>   của cache đã điều chỉnh tới ngày ghi sổ, nên đó là tiền đề sai (lỗi 178). Nguồn giá điều chỉnh
>   LÙI cả lịch sử, kể cả cổ tức tiền. Lệnh duy nhất bị loại khỏi mẫu điều kiện dừng (#122) có sự
>   kiện thật trong lúc giữ, nên không bị loại oan.
> - **ĐO 27 (BƯỚC 194) đo theo chiều tiến.** Quần thể chỉ gồm lệnh tiến-về-trước đóng SAU
>   15/10/2026. ĐO 27 đọc kèm MỖI lượt soát định kỳ, cộng dồn, không đọc lẻ. Lượt đọc 1 ra CHƯA ĐỦ.
>   Lượt đọc 2 đi cùng lượt soát 13 (dòng hạn ở khối "Hạn kế" trên). Lệnh đọc:
>   `./.venv/Scripts/python.exe tools/do27_su_kien_quyen_chieu_tien.py`. Chạy từ repo chính vì
>   worktree không có tệp khoá Sheets.
> - Chú thích chart D-W-M trên app đã sửa: câu "giá chưa điều chỉnh" sai từ 10/10. Tab soát sự
>   kiện quyền nay ghi giới hạn của nhãn trên lệnh mô phỏng.
> - **B6 phần 2 (BƯỚC 195–196) đang chạy thật.** `run_daily` ghi kế hoạch vào lệnh của mọi mã
>   có điểm ≥ ngưỡng vào tab MỚI `ke_hoach` trên Google Sheets. Tab này chỉ thêm dòng, khoá theo
>   mã + ngày nến. Lượt quét đầu tiên chạy mã mới (15/10) đã tạo tab, và đối chiếu tay khớp
>   (BƯỚC 197). Đây là dữ liệu tiến về phía trước cho C7. Phần app hiện kế hoạch đã ghi thì
>   người dùng chọn để sau. ⚠️ HẾT ĐÚNG cùng ngày: hỏi lại, người dùng chọn làm — BƯỚC 198
>   hiện bảng ở tab "📜 Lịch sử giao dịch" (chỉ đọc; cột "Sổ ảo" nói sổ ảo đã mở lệnh
>   nào, hay vì sao không mở).
> - **Sổ tay NotebookLM:** nạp `docs/STATE.md` bản ghim `9ec0556` thì bị CẮT CỤT ở BƯỚC 122,
>   hai lần, chưa rõ vì sao. Sổ đang giữ bản `@3194422`, đọc tới BƯỚC 193. Lần làm tươi kế: đo
>   độ tươi bản MỚI trước, rồi mới xoá bản cũ (lỗi 179).
>   ⚠️ HẾT ĐÚNG 16/10/2026 (BƯỚC 202): đã đo — bộ nạp lưu ĐỦ, cái cụt là góc nhìn của mô hình
>   khi trả lời; `docs/STATE.md` nay vào sổ bằng DÁN thành khúc, không bằng URL.

> 🧭 **16/10/2026 — BƯỚC 199: −1,68% (ĐO 22) thành −1,51% khi chạy lại là do CACHE, không do mã.**
>
> - Phép thử chéo 2×2 (mã ĐO 22 / mã hiện tại × cache cũ / cache mới): đổi mã thì sổ OOS giống hệt
>   619/619 lệnh, đổi cache thì alpha nhảy. Bảng hiện hành trong `CLAUDE.md` gắn với cache `acf6dca1…`;
>   kết luận "THUA chuẩn" đứng ở cả hai cache. Hai lần đo trên hai cache khác nhau lệch thêm một khoản
>   mà KTC không chứa (ở đây ≈ 0,17 điểm).
> - **Đừng xoá `scratch/vibe_cache_goc_20260911`**: bản DUY NHẤT của cache `acf6dca1…` (dữ liệu ĐO 18–25).
>   Cache hiện tại `01e9d9c7…` chưa có bản sao; làm tươi lại là mất khả năng tái lập −1,51%. Chính sách
>   sao lưu cache: người dùng yêu cầu nghiên cứu lại (16/10), CHƯA quyết.
>   ⚠️ HẾT ĐÚNG cùng ngày (BƯỚC 200): kho `scratch/luu_cache/` giữ `01e9d9c7…`, `e900a91d…` (dựng lại) và một
>   bản không rõ gốc `b74e0028…` (`DANH_MUC.md` trong kho). Người dùng chọn MÁY tự chụp: mọi lượt ghi cache đi
>   qua `backtest.data.ghi_cache`, chụp cache cũ vào kho trước. Sổ đo BƯỚC 199: `scratch/luu_tra_168_151/`.
> - **BƯỚC 201: năm cổng chạy CÙNG LÚC** — `./.venv/Scripts/python.exe tools/nam_cong.py --thu-muc-log <dir>`
>   (`--tuan-tu`: đường lui). Cổng 4 tự chạy ¾ số nhân. File tạm của test CHỈ được ở `.tam_test/`.
> - **BƯỚC 202: `docs/STATE.md` vào sổ tay bằng DÁN khúc ≤ 350.000 ký tự, KHÔNG bằng URL** — nạp URL
>   thì mô hình chỉ đọc khúc đầu (@3c2fd2c dừng ở ký tự ~352.490). Lệnh: `./.venv/Scripts/python.exe
>   tools/so_tay.py chia-state --bam <băm> --js`; cách dán và đo độ tươi từng khúc ở
>   `references/soat-cheo-notebooklm.md` bước 2 và 5. Lúc BƯỚC 202 hỏi, sổ tươi theo `main` `3c2fd2c`
>   (18 nguồn: 14 file + STATE bốn khúc).

> 🧭 **17/10/2026 — B1 (hậu kiểm bằng lời) bắt đầu, người dùng chọn thay cho các mục chờ của bàn giao 16/10.**
> Thiết kế người dùng duyệt từng phần: `docs/thiet-ke-b1-hau-kiem-loi.md` — Opus 5.5, bốn phần mỗi lệnh,
> CHỈ ĐỂ HIỆN, trần 5 $/tháng, workflow riêng ghi tab Sheets mới `hau_kiem`. BƯỚC 203: module thuần
> `hau_kiem_loi.py` (luật viết + máy kiểm, chưa gọi API). Việc kế: tab + phần chạy + workflow TẮT (BƯỚC 204),
> rồi hiện ra + chuông (BƯỚC 205); 26/10 người dùng đặt khoá. Bốn mục chờ của 16/10 (7 ý tưởng · kịch
> trần/sàn · hướng C · hướng D) VẪN CHỜ.
> **BƯỚC 204:** tab `hau_kiem`, phần chạy `./.venv/Scripts/python.exe tools/hau_kiem_loi.py --thu` (in lời dặn +
> dữ kiện, không gọi API, không cần khoá), workflow `hau-kiem-loi.yml` merge rồi TẮT; gói `anthropic` ghim ở
> `requirements-hau-kiem.txt` (máy đã cài 1.15.0). Bật ngày 26/10: người dùng đặt secret, agent `gh workflow enable`.
> ⚠️ HẾT ĐÚNG 26/10/2026 (BƯỚC 229): B1 chạy Gemini 3.8 Flash, gói `google-genai`, secret `GEMINI_API_KEY` — không còn `anthropic` / Opus 5.5.
> **BƯỚC 205:** app (chi tiết nhật ký + bản tin) hiện bản `DAT` mới nhất; chuông bài học có vế "có lời" — CHƯA BẬT
> (hằng `NGAY_HAU_KIEM_LOI_BAT_DAU` của `hau_kiem_loi.py` ở gốc = None) nên chưa đo, chưa đổi mã thoát. Ngày bật: đặt hằng số ấy bằng một BƯỚC nhỏ.
> ⚠️ HẾT ĐÚNG 26/10/2026 (BƯỚC 229; soát 14, BƯỚC 230): `NGAY_HAU_KIEM_LOI_BAT_DAU` ở `hau_kiem_loi.py` nay là "2026-10-26" (không còn None), nên vế "có lời" của chuông bài học ĐÃ BẬT; workflow `hau-kiem-loi.yml` ở trạng thái `active` (`gh workflow list --all`), không còn TẮT. Hai câu trên giữ nguyên làm sử liệu của BƯỚC 204–205.

**Chờ tới ngày, đừng đọc sớm:**

- ~~**29/09/2026 — chuỗi khối ngoại có bị SỬA LẠI về sau không.**~~ **ĐÃ ĐỌC
  ĐÚNG HẠN 29/09/2026 — BĂM GIỐNG HỆT** (119 dòng, `bf5c67d2…f81332`, hai
  lượt trùng nhau; không có bộ đệm đĩa). Cửa sổ ấy không bị sửa lại trong 7
  ngày — thu hẹp được, không chứng minh *"không bao giờ sửa"*. BƯỚC 139.
  *(Bản ghi hẹn gốc, giữ nguyên:)* ĐO 14 đã
  chụp cửa sổ cố định `2025-01-02` → `2025-06-30` của FPT: **119 dòng**,
  sha256 `bf5c67d2…f81332`. Kéo lại đúng cửa sổ ấy rồi so băm. Giống hệt
  thì thu hẹp được khả năng chuỗi bị restate — **không** chứng minh được
  *"không bao giờ sửa"*. Khác thì mọi phép đo dùng nó phải chụp dữ liệu
  tại thời điểm, không kéo lại về sau. Lệnh đọc:
  `tools/do14_kha_thi_khoi_ngoai.py`. `docs/STATE.md` BƯỚC 112.
  **Đọc được trên `vnstock_data` 3.3.1** (máy nâng 24/09): ĐO 17 ô E cho
  đường `goi_thu` → `foreign_flow` **cùng byte** giữa 3.3.0 và 3.3.1, trên
  ba mã ngoài rổ. Băm khác ngày 29/09 thì là NGUỒN, không phải thư viện.
  `docs/STATE.md` BƯỚC 118.
  ⛔ **Phép đọc này cần `vnstock_data` — đang tạm ngừng** (khối trên).
  Tới ngày mà chưa mở lại thì **HOÃN**, không kéo bằng đường khác: một
  nguồn khác cho băm khác là đo NGUỒN, không đo việc restate.
  🔴 **"đang tạm ngừng" HẾT ĐÚNG từ 26/09/2026** (BƯỚC 126) — máy chạy
  `vnstock_data` 3.3.1 · `vnai` 2.6.2; phép đọc đã chạy đúng hạn, cùng
  đường `goi_thu` → `foreign_flow` (BƯỚC 139).

- ~~**12/09/2026** — tiêu chí về cơ chế rơi nhịp cron~~ **ĐÃ ĐỌC ĐÚNG
  HẠN 12/09/2026:** A = 258,05 phút · B = 2 lượt/ngày → **ô thứ tư,
  TƯƠNG HỢP, chưa phân biệt được**. Không đại lượng nào động đậy so với
  BƯỚC 20/28, nên không có thông tin phân biệt. Dự đoán thứ hai ĐÚNG:
  ba chuông **rơi 0/15 ngày-chuông**, và không commit nào chạm file
  chuông trong tuần ấy nên số 0 ấy sạch. Lệnh đọc:
  `tools/do_roi_nhip.py`. BƯỚC 54.
- ~~**17/09/2026** — tiêu chí về việc dời cron ba chuông~~ **ĐÃ ĐỌC ĐÚNG
  HẠN 17/09/2026: DỜI KHÔNG CÓ TÁC DỤNG.** Trung vị trễ **263,13 phút** so
  với nền **247**, tức tăng +16,13 — trong khi ngưỡng đã ký là *dưới 60 thì
  có tác dụng, trên 120 thì không*. Con số mới **không bước ra khỏi dải
  4–4,7 giờ** BƯỚC 19 đo trên lịch cũ, nên giả thuyết *"trễ do phút trong
  giờ"* bị bác. **KHÔNG dời lại** — lịch hiện tại vô hại, chỉ là không có
  ích, và điều kiện *"không nhịp nào sớm hơn bản cũ"* vẫn có lý do của nó.
  Đọc lúc n = 9/10 và chứng minh được ngày thứ mười không lật được phán
  quyết (cận 260,59–277,01, cùng một ô). Lệnh đọc:
  `tools/do20_doi_cron.py`. BƯỚC 89.
  **Đã đọc lại ở n = 10 ngày 18/09/2026:** trung vị **277,01 phút**, chênh
  nền **+30,01**, 0 ngày rơi nhịp — **bằng đúng cận trên đã ký**, không dư
  một phần trăm phút. Phán quyết giữ nguyên. BƯỚC 101.

**Cần người quyết:**

> **Hàng đợi gom một chỗ từ 08/10/2026 (BƯỚC 165): `docs/QUYET-DINH-CHO.md`** (mã Q1…Qn, nguồn, lựa chọn, đề xuất; xem bằng `tools/quyet_dinh_cho.py`). Danh sách dưới đây là bản ghi lịch sử, không còn là nơi cập nhật.

- ~~**Bộ nhớ hậu nghiệm trên đường quét thật (29/09/2026, BƯỚC 140).**~~ ✅ **ĐÃ QUYẾT 09/10/2026 (BƯỚC 166, Q1): *"Giữ 0 mẫu (Recommended)"*** — phương án (a) dưới đây; mọi báo cáo so backtest với sổ thật nêu chỗ lệch 44↔0. Bản hỏi lúc chưa quyết:
  Tài liệu viết đường thật *"dùng 44 mẫu"*; đo ra runner CI dùng **0 mẫu**
  ở cả 71/71 lượt quét từ 21/08, vì `sl_pattern_memory.json` bị gitignore và
  workflow không khôi phục nó. Nên chọn: (a) giữ như đang chạy — đường thật
  không phạt, lệch với backtest; (b) cho workflow nạp 44 mẫu chỉ-đọc —
  khớp backtest, và 3 lệnh đã mở (STB · TCB · DCL) lẽ ra bị chặn. Cả hai đổi
  hoặc giữ hành vi giao dịch thật, nên là quyết định của người dùng.
- ~~**Bước giá theo sàn (29/09/2026, BƯỚC 143).**~~ **ĐÃ QUYẾT 29/09 (qua phiên song song): phương án A · chạy ĐO 22 · đổi cả ngưỡng cảnh báo `PRICE_JUMP` (chỉ cảnh báo, không đổi quyết định); ĐÃ SỬA.** Bản hỏi lúc chưa quyết: mã HNX/UPCoM (4 + 3 mã) đang
  bị tính bước giá theo thang HOSE: 81/399 và 154/612 lệnh OOS ĐO 20 bị
  chạm, giá vào lệch +0,19–0,21% (phía VÀO đo được; phía RA không). Đã có 7
  test đỏ dưới `xfail(strict)`; chưa đổi mã. Chọn: (A, khuyên) sàn theo MÃ từ
  một snapshot 71 mã có ngày + nguồn · (C) sàn theo cột `exchange`, phải sửa
  tay 2 dòng cũ trên Sheets · đổi cả ngưỡng cảnh báo `PRICE_JUMP` hay không ·
  có chạy ĐO 22 không. Mọi hướng đổi số đo nên là quyết định của người dùng.
- **Audit toàn hệ thống 25/09/2026 (BƯỚC 121): 19 phát hiện CAO chờ sửa
  theo lộ trình.** Báo cáo đầy đủ là Artifact riêng tư của người dùng; repo
  chỉ giữ bản tóm tắt ở `docs/STATE.md` BƯỚC 121. Hai việc nặng nhất chạm
  đường tiến-về-trước: lệnh thoát khớp ngay trong phiên ra tín hiệu (3/3
  lệnh đã đóng), và điều kiện dừng C5 đếm 0 lệnh. Sửa chúng làm đổi số đo
  nên phải qua một ĐO có tiêu chí ký trước.
  **14/19 đã vá** — BƯỚC 123 thêm bảy phát hiện của đường giao dịch ảo
  (khớp lệnh thoát cùng phiên · trượt giá bán · gap dưới SL · ngày 19 ký
  tự · hậu tố giờ · nâng stop trên nến dở · việc treo trailing stop).
  **7/19 đã vá ở BƯỚC 122** (phần hàng rào: cửa lệnh shell canh cả
  PowerShell · tên đích trong nháy · heredoc mọi thứ tự · `cua_ho_so` thôi
  tự duyệt · bản tin mở phiên hiện mốc 29/09 · test không chạm
  `secrets.toml` thật · `pytest.ini`) — **vào `main` 27/09/2026** qua #169
  (trước đó treo vì tạm ngừng).
- ~~**Chọn hướng chiến lược** (BƯỚC 121, mục *Đường hướng*): (A) công cụ hỗ
  trợ quyết định cho chính người dùng, không phát khuyến nghị mua tự động;
  hay (B) tiếp tục săn alpha, chỉ thiết kế vòng quay thấp, sau khi sửa
  đường tiến-về-trước.~~ **ĐÃ CHỌN 25/09/2026 — và KHÔNG phải A:** người
  dùng bác A vì nó bỏ mất lõi của ý tưởng. Hướng mới: agent tự giao dịch
  ảo, học có kiểm soát qua hai vòng, tự lên phiên bản và báo người dùng.
  `docs/STATE.md` BƯỚC 122.
  🔴 **"Hai vòng" THAY THẾ từ 02/10/2026 (BƯỚC 155):** tầng 3 chỉ còn MỘT vòng xác nhận.
  **Tiến độ:** P0 hàng rào — BƯỚC 122 · P1 sổ trung thực — BƯỚC 123 ·
  ĐO 18 — BƯỚC 124 · mở lại cổng lệnh ảo — BƯỚC 125. **P1 xong, vào
  `main` 27/09/2026** qua #169. Việc kế: P2, nhật ký *"vì sao"*.
- ~~**Nâng stop trên nến chưa đóng — treo từ 20/08/2026, trước nay chưa lên
  đây.** `docs/STATE.md` mục *"Còn treo sau 5A/5B"*: chỉ ghi trailing stop
  ở ATC, hay chấp nhận rằng sổ không tái lập được. Audit 25/09 đo được hệ
  quả: stop nâng giữa phiên rồi bị cắt bằng cái đáy có trước lúc nâng.~~
  **ĐÃ QUYẾT 25/09, ĐÃ LÀM 26/09 (BƯỚC 123):** người dùng duyệt *"quét
  trong phiên chỉ để cảnh báo, không ghi sổ"*; `run_daily` nay chỉ ghi
  sổ trên nến đã đóng.
- ~~**Dữ liệu `backtest/fundamentals/` trong repo công khai**: giữ hay chuyển
  ra ngoài. Người dùng kiểm điều khoản; chi tiết trong báo cáo audit.~~ **09/10/2026 (BƯỚC 166, Q7):** người dùng chọn *"Tôi đọc điều khoản rồi báo (Recommended)"* — CHỜ. ✅ **ĐÃ GỠ KHỎI REPO 09/10/2026 (BƯỚC 172, Q7):** người dùng bảo leader đọc điều khoản thay, rồi chọn *"Gỡ khỏi repo (Recommended)"*. 217 tệp ra khỏi chỉ mục git (`git rm -r --cached`), `backtest/fundamentals/` vào `.gitignore`. **Lịch sử git cũ VẪN chứa các tệp** (không viết lại lịch sử, không chuyển repo sang riêng tư). Dữ liệu còn trên đĩa của người dùng — **kéo commit này về máy sẽ XOÁ bản `backtest/fundamentals/` ở máy: sao lưu trước khi `git pull`.**

- ~~**`vnstock_data` 3.2.8 KHÔNG import được nữa**~~ **XONG 18/09/2026:**
  nâng **3.3.0**, `vnstock_ta` khỏi theo (nó vỡ vì `import vnstock_data`,
  một gốc hai symptom). **Không cần người dùng đưa gì** — khoá nằm sẵn ở
  `~/.vnstock/api_key.json` và `vnii` tự đọc. Repo **không nhập
  `vnstock_data` ở đâu cả**, nên không có con số nào đổi và không cần bảng
  tiêu chí. `docs/STATE.md` BƯỚC 104.
  🔴 **Vế "repo không nhập" HẾT ĐÚNG từ 22/09/2026 (ĐO 14):**
  `fetch_khoi_ngoai.py` nhập nó. Nên lượt nâng **3.3.1** (24/09) đi qua
  bảng ký trước — ĐO 17, cùng `vnai` 2.6.1 và `vnii` 0.2.6, ba chặng, cả ba
  `NANG DUOC`. `docs/STATE.md` BƯỚC 118.
- **`vnii` 0.2.6 gửi thêm tên hàm đang gọi** (trường `operation`) mỗi lần
  kiểm giấy phép — docstring ghi *"used only for telemetry"*. Công tắc
  `disable_telemetry()` bật 18/09 là của `vnai`, **không phủ** đường này.
  Chưa đo, chưa chặn. Người dùng quyết. `docs/STATE.md` BƯỚC 118.
  ✅ **Người dùng chấp nhận 09/10/2026 (BƯỚC 166, Q6)** — ranh giới: telemetry `vnai` tắt, đường `vnii` vẫn gửi tên hàm. ~~Telemetry `vnstock` trên Cloud và Actions còn BẬT (nhật ký Cloud in dòng số liệu đo lường tuỳ chọn) → hỏi ở Q11.~~ ✅ **09/10/2026 (BƯỚC 172, Q11):** Cloud và Actions đã TẮT telemetry `vnstock` bằng mã (`VNSTOCK_TELEMETRY=off`); đường `vnii` vẫn gửi tên hàm — biến này không phủ nó.
- 🔴 **HẾT ĐÚNG 10/11/2026 (BƯỚC 264) cho CI và Streamlit Cloud:** PyPI GỠ `vnstock_ezchart` ngày
  09/11/2026 (`https://pypi.org/pypi/vnstock-ezchart/json` trả 404) mà `vnstock==4.0.9` khai bắt buộc
  `vnstock_ezchart>=1.0.2`, nên hai lượt `quet-so-lenh` 09/11 chết ở bước cài. `requirements.txt` nay cài
  gói từ kho công khai `github.com/vnstock-hq/vnstock_chart` (MIT) GHIM commit `23d5129` — vá TẠM, xoá khi
  BƯỚC 260 (vnstock 5.x) xong; gác `tests/test_requirements.py`. CI và Cloud cài MÃ NGUỒN của hãng ở commit
  ấy, KHÔNG phải bản vá `1.0.2+vibe1` dưới đây (bản vá chỉ còn ở máy local). `docs/STATE.md` BƯỚC 264.
- **NGOẠI LỆ TẠM của `kiem-dinh` từ 11/11/2026 (BƯỚC 266):** kho hãng đóng ngày 10/11/2026 (HTTP 410 cho
  `vnstock` và `vnai`), nên `kiem-dinh.yml` cài BẢN LỌC của `requirements.txt` (bỏ `vnstock`, `vnai`,
  `vnstock_ezchart` và dòng kho hãng) và ba test cần vnstock đang cài bỏ qua có lý do (*"gỡ khi BƯỚC 265
  vào"*); ở máy mọi test chạy đủ, trên CI ba test ấy KHÔNG chạy. Gác `tests/test_bo_qua_khi_vang_vnstock_266.py`
  ĐỎ khi BƯỚC 265 đổi ghim `vnstock==4.0.9` mà ngoại lệ còn — gỡ CÙNG LÚC (cách gỡ ở docstring của gác).
  `docs/STATE.md` BƯỚC 266.
- 🔴 **HẾT ĐÚNG 11/11/2026 (BƯỚC 267) cho hai dòng trên và dòng 10/11:** `requirements.txt` KHÔNG còn `vnstock` ·
  `vnai` · kho hãng · `vnstock_ezchart`; ngoại lệ BƯỚC 266 nay RỖNG (ba test cần vnstock đã xoá; gác của 266
  xanh vì danh sách rỗng). Giá NGÀY đi qua `nguon_gia_cong_khai` (cổ phiếu Entrade → VNDirect → VPS, VN-Index
  VNDirect → iBoard → VPS; iBoard KHÔNG vào chuỗi cổ phiếu vì sai giá UPCoM), `collect` giữ cửa sổ 784 nến của VCI
  cũ. Bảng giá trần/sàn/tham chiếu, BCTC, khối ngoại, nến nội phiên: "không có nguồn" ở CI/Cloud. Đường chính thức
  vẫn là BƯỚC 265 (vnstock 6 + khoá SSI, chưa có). Lệnh xem lượt quét chạy trên nguồn nào: dòng `NGUỒN GIÁ:` của
  `run_daily`. `docs/STATE.md` BƯỚC 267.
- ~~**`vnstock_ezchart` chạy bằng BẢN VÁ tại máy (`1.0.2+vibe1`, 24/09).**~~ *(còn đúng ở máy local; HẾT ĐÚNG ở CI/Cloud, xem dòng trên)* Bản
  phát hành 1.0.2 của hãng thiếu gói con `static/` và khai hai phụ thuộc
  bắt buộc là tuỳ chọn. Báo lỗi đã soạn, **người dùng gửi**. 09/10/2026 (BƯỚC 166, Q8): lỗi chưa sửa (PyPI vẫn 1.0.2); báo lỗi soạn lại NGOÀI repo, người dùng gửi hãng. Hãng phát hành
  bản sửa thì cài bản chính thức thay — tới lúc ấy `tools/so_ban_goi.py`
  báo lệch ở hạng `QUYET DINH SO` là báo đúng. `docs/STATE.md` BƯỚC 119.
- ~~**`urllib3` máy 1.26.20 · CI 2.8.0 — khoảng cách bản CHÍNH, CHƯA AI ĐO.**~~
  **ĐÃ ĐO 18/09/2026 (ĐO 13): NÂNG ĐƯỢC.** Máy nay 2.8.0. Dữ liệu OHLCV
  **không đổi một ô** — băm CSV ba mã giống hệt từng chữ, và ô đối chứng
  D0 đạt ở cả hai chân nên phép so quy được về một vế. `docs/STATE.md`
  BƯỚC 106.
- ~~**`pyarrow` 24.0.0 → 25.0.1** — vế lệch bản CHÍNH cuối cùng~~
  **NGƯỜI DÙNG CHỐT BỎ QUA (18/09/2026).** Lý do đo được, không phải
  cảm tính:

  ```
  repo nhap pyarrow          : KHONG  (AST, tools/so_ban_goi.goi_repo_nhap)
  pyarrow la phu thuoc cua   : streamlit · vnstock_news
  streamlit nhap no o        : 7 file, deu trong dataframe/ va elements/arrow.py
  ```

  Nên phần đáng lo — tuần tự hoá dataframe khi vẽ bảng — nằm **bên trong
  Streamlit**, chỗ dự án không gọi rời được để đo. Một ĐO 14 dựng ra sẽ đo
  được vế *"import có nổ không"* và **không** đo được vế đáng lo; câu trả
  lời trung thực nhất của nó là *"không đo được phần quan trọng"*.
  **Một bảng tiêu chí chỉ có ô không-đọc-được là diễn kịch** — cùng lý do
  ĐO 13 không cần bảng cho `vnstock_data`.

  Hệ quả phải nhớ: máy local ở 24.0.0, CI và Streamlit Cloud ở 25.0.1, và
  **khoảng cách ấy CỐ Ý để lại**. `tools/so_ban_goi.py` vẫn in nó ở hạng
  `con lai` mỗi lượt chạy — nó không im, chỉ là không ai định đóng.
  ⚠️ **21/10/2026 (BƯỚC 213): số hiệu CI ở đoạn trên đã trôi.** `./.venv/Scripts/python.exe
  tools/so_ban_goi.py` hôm nay ra pyarrow máy 24.0.0, CI 26.0.0 (lượt CI 39397230690, ngày
  20/10); "25.0.1" là số đo của tháng 9. Quyết định để lại khoảng cách vẫn đứng. Đừng ghim số
  hiệu CI ở đâu: đọc bằng lệnh trên. Câu cũ giữ nguyên làm sử liệu.
- *(đoạn cũ, giữ để đối chiếu)*
  Nó nằm ở hạng `con lai` nên công cụ không kêu, nhưng `requests` — gói
  repo **CÓ** nhập — chạy trên nó, và 1.x với 2.x khác hành vi. Nâng là
  một phép **ĐO**, cần tiêu chí ký trước; cùng hạng với `pyarrow`
  24.0.0 → 25.0.1. `docs/STATE.md` BƯỚC 105.
- *(đoạn cũ, giữ để đối chiếu)* Không
  phải *"chưa nâng"* — **import là nổ**:

  ```bash
  ./.venv/Scripts/python.exe -c "import vnstock_data"
  ```

  ```
  ImportError: cannot import name 'ProxyConfig'
               from 'vnstock.core.utils.client'
  ```

  Vỡ từ lượt nâng `vnstock` 4.0.8 (ĐO 10, 17/09). **Repo không hề gì** —
  luật cấm `import vnstock_data` ở mức module và mọi chỗ dùng đều bọc
  `try/except`, nên 1.202 test vẫn xanh. Nhưng nó đổi hạng việc nâng lên
  3.3.0 từ *nên làm* thành *phải làm*, và bản 3.3.0 **đổi CON SỐ** (ROE
  23,59 so với 0,2359) nên phải đo lại. Trình cài đòi **khoá của người
  dùng**, và khoá không đi qua tay agent. `docs/STATE.md` BƯỚC 103.
- ~~**Bảng số mục "CHI PHÍ THỰC THI" trong `CLAUDE.md`** cần một lượt đo
  đầy đủ ở cấu hình hiện hành.~~ **XONG** — ĐO 3 (10/09) cho cấu hình mặc
  định, ĐO 4 (11/09) cho cỡ mẫu rộng hơn. Hai bảng, hai câu hỏi, cùng kết
  luận. `docs/STATE.md` BƯỚC 50 và **BƯỚC 52**.
- ~~**Cache BCTC bảng `ratio` chỉ có 2–4 kỳ**~~ **ĐÃ TRUY 11/09/2026:**
  NGUỒN cắt (VCI chỉ phục vụ 4 quý cho bảng ấy), công cụ không hỏng. Và
  **không ai đọc bảng đó** — phép đo IC dùng `_income`+`_balance`, còn
  `fundamental_agent` gọi KBS/năm qua mạng. Điều kiện xem lại agent cơ
  bản **ĐÃ THOẢ** (19 → 31 kỳ) và **đã đo xong**: không chỉ số nào phân
  biệt được với 0, `leverage` mất tín hiệu khi cỡ mẫu tăng. BƯỚC 53.
- ~~**HT1 và TCH đến từ `vci`**~~ **ĐÃ TRUY:** `kbs` trả đủ dữ liệu cho
  cả hai — lượt kéo gặp một lần hỏng tạm thời. Giá hai nguồn KHÁC nhau
  (TCH: 1988/1995 dòng, tỷ lệ TB 0,9971), nên bảng ĐO 4 có **2/71 mã
  trên hệ số khác**. KHÔNG kéo lại — sửa cache là làm ĐO 4 không tái lập
  được. Gốc đã sửa: `fetch_one(nguon=...)` ghim được nguồn.
- ~~**Chạy lại walk-forward với `stride=1`.**~~ **XONG 10/09/2026, và
  KHÔNG bằng `stride=1`** — bằng `--do-tre-khop 1`, vì `stride=1` đổi cùng
  lúc hai thứ. Δ alpha +0,13 / +0,12 điểm, cả hai nhỏ hơn một phần sáu bề
  rộng KTC. `docs/STATE.md` BƯỚC 46.
- ~~**Đổi mặc định `do_tre_khop` sang 1**~~ **XONG 10/09/2026 — và xong
  CÙNG NGÀY dòng này được viết ra đây.** Mặc định đổi ở `1d4a43c`
  (14:41), bảng số thay ở `c7d335b` (17:22), **cùng một PR (#86)** —
  đúng chốt của người dùng. Dòng *"cần người quyết"* này viết lúc
  **08:59** cùng ngày (`955fc6b`), tức nó sống hơn việc của nó **5 giờ
  42 phút**, rồi ở lại thêm **bốn ngày**. Đọc trạng thái, đừng tin dòng
  này:

  ```bash
  ./.venv/Scripts/python.exe -c "import walkforward as w, inspect; print(inspect.signature(w.chay).parameters['do_tre_khop'].default)"
  ```

  Chốt của người dùng thì **giữ lại, vì nó là LÝ DO và lý do không hết
  hạn**: đổi mặc định và thay bảng số phải ra đời cùng một lúc, để không
  có quãng tài liệu ghi một đằng chạy ra một nẻo — đúng hình dạng lệch
  đã cắn dự án này nhiều lần (`N_DAY_DU` 596/451, cờ C5).

**Chưa truy:**

- ~~chênh lệch số lệnh 385 so với 376~~ **ĐÃ TRUY 12/09/2026 (ĐO 5):**
  **mã bị LOẠI bằng phép đo** — commit 28/08 và commit 31/08 chạy trên
  cùng cache hôm nay cho **tập lệnh giống hệt từng dòng**, 376/376, cùng
  ngưỡng 62. Và **tiền đề của câu hỏi bị bác bằng số học**: 9/385 mang
  trọng số 2,3%, nên 9 lệnh chênh có kỳ vọng TB −0,207% là hoàn toàn
  bình thường — *"alpha khớp nên 9 lệnh không thật"* chưa bao giờ đứng
  vững. Không còn dị thường nào cần giải thích. Vế cache **không đo
  được**: lượt kéo 03/09 đã ghi lại đúng toàn bộ rổ 71 mã. BƯỚC 55.
- ~~**khoảng cách chi phí thực thi IS/OOS** — hai giả thuyết chưa ai
  đo~~ **ĐÃ ĐO 12/09/2026 (ĐO 6): CẢ HAI ĐỀU ĐÚNG.** Chúng chưa bao giờ
  là đối thủ. Nến ngoài mẫu mỏng **2,5 lần** (7,32 → 2,93 triệu CP) VÀ
  giá vào thấp hơn **35%** (24.750đ → 16.000đ), mà giá thấp còn làm lệnh
  nhiều cổ phiếu hơn 1,54 lần — ba đường cộng dồn, tỷ trọng khối lượng
  tăng 3,1 lần. Phán quyết theo bảng đã ký là **kết cục 3 (chưa tách
  được)**, và lý do nó không tách được chính là *cả hai cơ chế cùng
  chạy*. BƯỚC 56.
- ~~**72 file mang một nến cuối DỞ**~~ **ĐÃ ĐO 11/09/2026:** sai số
  `close` trung vị **0,721%**, lớn nhất 5,76% — cùng bậc với alpha, nên
  không nhỏ. Nhưng phiên ấy nằm **SAU mọi mốc**, tức trọn trong vùng
  TRONG MẪU, nên **không chạm được một con số alpha ngoài mẫu nào**. Nó
  chỉ có thể dịch ngưỡng IS — mà ĐO 4 chạy trên cache KHÔNG có nến dở
  **chọn lại đúng 62/45**, y hệt ĐO 3. Phép so đã chạy, không phải lập
  luận. Cache cũ giữ nguyên. BƯỚC 53.

---

## 6. BẢN TRƯỚC ĐÃ SAI Ở ĐÂU

Giữ danh sách này để thấy một file "bắt đầu từ đâu" mục ruỗng nhanh thế
nào. Bản 19/08 khẳng định, và tới 05/09 thì:

| Bản trước ghi | Thực tế 05/09 |
|---|---|
| `pytest` kỳ vọng **218 passed**, khác thì dừng | hơn 800 |
| nhánh `sua-chua/phase-0`, chưa merge vào `main` | đã merge từ lâu; nay làm trên nhánh + PR |
| `kiem-dinh.yml` **chưa vào repo** | đã có trong `.github/workflows/` |
| `walkforward_vn100.py` **vẫn còn trong repo** | đã đổi đuôi `.broken` từ 20/08 |
| `truot_gia` và `vong_doi_lenh` là **module mồ côi** | đã nối vào đường khớp lệnh từ 24/08 |
| `sl_pattern_memory.json` có **6.327 mẫu** | 44 mục |
| `_phase0_snapshot.tar.gz` còn trong repo, cần dọn | đã dọn |
| **14 ngày không mở được lệnh** vì cache VN-INDEX đóng băng | đã sửa |
| sổ: 113 lệnh, 1 vị thế mở, `+14,24%` | 117 lệnh, 3 vị thế mở; và `+14,24%` là một trong năm con số đã bị bác |
| **năm ô C1–C5 đang chặn**, cần người quyết | cả năm đã có câu trả lời |

Lịch sử đầy đủ nằm ở `docs/STATE.md` — file này không giữ lịch sử.

---

## 7. CÁCH LÀM VIỆC ĐÃ DÙNG — nên giữ

```
viết test -> CHẠY, phải ĐỎ -> sửa tối thiểu -> test XANH
   -> pytest toàn bộ -> ĐỤC THỬ gác mới -> commit trên NHÁNH -> PR
```

Bước "phải ĐỎ trước" không phải hình thức: có lần **204 test xanh mà
không bắt được một lỗi nghiêm trọng nào** — cổng đóng băng mười ba ngày,
điểm báo cáo là hằng số, giao diện công bố một con số đã bị bác. Sửa
trước rồi viết test sau chỉ sinh ra một test nữa cũng xanh và cũng vô
dụng.

Bước "đục thử" cũng vậy, và nó mới là bước hay bị bỏ. Xem ràng buộc 4.

**Không push thẳng lên `main`** — nhánh, rồi PR. Lý do KHÔNG phải
branch protection (`main` không hề được bảo vệ — đo 08/09/2026): mà vì
`.github/workflows/kiem-dinh.yml` chạy cả trên `push`, nên đẩy thẳng thì
CI chạy **sau**
khi mã đã vào `main`.

> 🔴 **VẾ "`main` KHÔNG bị khoá" SAI TỪ NGÀY VIẾT — BƯỚC 133, 27/09/2026.**
> Phép đo 08/09 chỉ hỏi API khoá nhánh CỔ ĐIỂN
> (`branches/main/protection`). `gh api
> repos/Siner0808/vibe-stock-analysis/rulesets` trả ruleset `main`
> **active từ 21/08/2026** — trước cả ngày đo; cập nhật cuối 21/08 10:33 —
> bắt PR, bắt check `kiem-dinh` xanh ở chế độ `strict` (nhánh phải cập
> nhật theo `main` trước khi merge), cấm force-push và xoá, 0 người đi
> vòng. Nên đẩy thẳng `main` bị GitHub **CHẶN**; lý do *CI chạy sau cánh
> cửa* vẫn đúng, nhưng là lý do thứ hai. Lỗi 106.

Merge thì agent tự làm được từ 08/09/2026, với ba điều kiện ở
`SKILL.md` Bước 5 — quan trọng nhất: **mọi** check `pass`, vì mỗi PR có
hai dòng `kiem-dinh` và dòng thứ hai hay còn `pending`.
