# Tiêu chí đọc — khai TRƯỚC khi chạy

> **Vì sao có file này.** Bất biến 7 và 8 cấm chọn quy tắc sau khi đã nhìn
> số. Cách duy nhất thi hành được điều đó là **viết tiêu chí ra, commit,
> rồi mới chạy** — để nó không thể sửa sau. File này là hợp đồng, không
> phải ghi chú.
>
> Mỗi mục dưới đây phải được người dùng chốt trước khi lượt chạy tương ứng
> bắt đầu. Khai ngày nào thì ghi ngày ấy.

---

## Nhãn của con số — áp dụng từ ĐO 38 (ĐO 1–37 giữ nguyên, không viết lại)

*Điểm so sánh* = (đại lượng, chuẩn, vùng dữ liệu, ngưỡng đọc). Mọi con số một ĐO báo ra mang đúng MỘT nhãn:

- **Đã khai M#** — điểm so sánh nằm ở phần KÝ, dòng `- **M1** <điểm so sánh> (người dùng)` hoặc `(leader)`, trong một commit đã là tổ tiên của `origin/main` ghi lúc lượt chạy bắt đầu. Chỉ nhãn này được đứng ở dòng kết cục. Dòng 8 đầu tệp vẫn là luật (*"Mỗi mục dưới đây phải được người dùng chốt trước khi lượt chạy tương ứng bắt đầu"*): mọi `M#` là `(người dùng)`; `(leader)` chỉ ở chỗ người dùng đã giao quyết định ấy, và dòng phải mang lời họ nguyên văn: `(leader — người dùng giao: *"…"*)`; `(leader)` trơ trụi bị gác từ chối.
- **Báo kèm** — khai trước là báo kèm: dòng `- **B1** …` ở phần ký, cùng điều kiện commit. Không quyết định kết cục, không dùng để đổi tiêu chí.
- **Sau khi nhìn** — mọi số còn lại: không mã ở phần ký, hay điểm so sánh sinh ra sau khi đã thấy số của chính ĐO này. Là đầu mối cho một ĐO SAU, không phải kết luận.

**Bằng chứng khai trước là tổ tiên, không phải giờ.** Lời khai ở phần ký chỉ tính khi `git merge-base --is-ancestor <commit khai> <origin/main ghi lúc chạy>` ra 0; giờ commit cục bộ KHÔNG phải bằng chứng (một commit có thể mang giờ cũ mà tới `main` sau lượt chạy). Phụ thuộc: PR gộp bằng `--merge` (SKILL.md Bước 5); squash làm phép thử ra 1 oan. Lời khai chỉ nằm ở một commit cục bộ vẫn được dùng, nhưng phải gắn nhãn bằng chứng yếu (dòng `**Khai trước bằng:**` bên dưới).

**Kết quả.** Ở `docs/STATE.md`, mục BƯỚC của lượt chạy, mở bằng dòng `**Kết quả ĐO <n>:**` rồi ba khối đúng thứ tự `### Đã khai (M1, …)` · `### Báo kèm (B1, …)` · `### Sau khi nhìn` (khối trống ghi *Không có*), kèm `**Khai ở commit:** <sha>` và `**Chạy trên origin/main:** <sha>` (`git fetch origin main` rồi `git rev-parse origin/main`, ghi TRƯỚC lệnh chạy). Mọi M# của phần ký phải có mặt: ở khối Đã khai, hoặc ở dòng `M# — không báo được vì <lý do ≥ 30 ký tự>`. Không chứng minh được tổ tiên thì khai `**Khai trước bằng:** commit cục bộ — vì <lý do ≥ 30 ký tự>` và tiêu đề khối Đã khai thêm *(bằng chứng yếu)*.

**Thăng nhãn.** Một số Báo kèm hay Sau khi nhìn chỉ thành Đã khai ở một ĐO SAU: `- **M2** … (thăng từ ĐO <n> B1; dữ liệu mới: <…>) (người dùng)` (số Sau khi nhìn không có mã: `thăng từ ĐO <n> Sau khi nhìn`). Dữ liệu mới = dòng hạt chưa từng dùng, hoặc phiên có ngày SAU ngày commit đầu tiên in con số ấy; cache đã nhìn KHÔNG phải dữ liệu mới. Không thăng nhãn trong chính ĐO sinh ra con số.

**Sửa sau khi thấy số đối chứng.** Chỉ khi số CHÍNH chưa ai đọc. Khối `### SỬA ĐO <n>` ở cuối mục ĐO (không tạo tiêu đề `## ĐO` thứ hai) có: mỗi điều khoản đổi một dòng `- <điều>: <chữ cũ> → <chữ mới> — **Hướng:** nới | siết | trung tính`; `**Người chốt:**` (lời người dùng nguyên văn, hay `leader`); `**Đã thấy:**` các số đối chứng đã thấy; `**Chưa đọc gì:**` số chính; `**Commit tới origin/main:**` commit của bản khai gốc, đã tới `origin/main` trước lượt chạy. Mỗi điều "nới" kèm câu *"đạt-sau-khi-đổi-luật không phải bằng chứng máy đo tốt hơn"*, kết cục ghi *"dưới văn bản đã sửa"*. Không được đổi: câu hỏi, vùng dữ liệu hay dòng hạt của số chính, chuẩn chính. Số chính đã đọc rồi thì mọi thay đổi là một ĐO mới, dữ liệu mới, và số cũ thành Sau khi nhìn. Câu đầu tệp (*"để nó không thể sửa sau"*, *"File này là hợp đồng"*) vẫn là luật: khối `### SỬA ĐO <n>` là con đường DUY NHẤT được phép sửa, chỉ trước khi số chính được đọc (tiền lệ `### SỬA ĐO 34`); đọc số chính rồi thì không có sửa, chỉ có một ĐO mới.

**Mục hậu tố chữ** (ví dụ `ĐO 38b`, chẩn đoán SAU một ĐO) mang dòng `**Nhãn:** Sau khi nhìn` và không có dòng `- **M#**`: nó không đổi kết cục. Gác cấu trúc: `tests/test_ket_qua_do_co_nhan.py` (chỉ đọc ĐO ≥ 38; ĐO 1–37 và mọi `Kết quả ĐO` cũ bị bỏ qua).

---

## Các câu ký đã hết đúng theo thời gian — chỉ dấu ngày, văn bản ký KHÔNG đổi (BƯỚC 318, 04/12/2026)

Thân mục ĐO 37 và ĐO 38 là **BẢN GHI BẤT BIẾN của lượt chạy**: băm sha256 của thân mục nằm ở `git.sha_do` của `docs/thi-truong-gia-ket-qua.json` và `docs/thi-truong-gia-ket-qua-do38.json`; thêm một chữ vào thân thì băm ấy không còn khớp chữ đã chạy (ĐO 37 còn có gác sống: `tests/test_chay_chinh_thuc_thi_truong_gia.py::test_ban_ghi_that_sha_do_la_bam_cua_than_DO37_o_cay_nen_khong_ai_sua_tieu_chi_sau_khi_ky`). Nên hai câu của ĐO 38 dưới đây được đánh dấu Ở ĐÂY, không tại chỗ; bảy câu của ĐO 39 được đánh dấu tại chỗ (ĐO 39 không có băm thân trong bản ghi nào).

| Câu ký (trích nguyên văn) | Ở đâu | Hết đúng vì | Đối chiếu |
|---|---|---|---|
| *"ĐO này KHÔNG chạy gì."* (cuối đoạn *"Tiêu chí v1.0 T6 …"*) | thân ĐO 38, mục *Câu hỏi* | đúng lúc ký (26/11/2026); từ 27/11/2026 (BƯỚC 304) ĐO 38 ĐÃ chạy, bốn dòng hạt 6 · 7 · 9 · 8, mỗi dòng MỘT lần | `grep -n "KẾT CỤC: DAT" docs/STATE.md` (BƯỚC 304, mục A) |
| *"(ước lượng, chưa đo)"* của P3 (hàng **P** của bảng) | thân ĐO 38, bảng tiêu chí | đúng lúc ký; P3 đã ĐO ở lượt chạy BƯỚC 304 và ĐẠT ngưỡng ≥ 90 đã ký | `grep -n 'P3 \*\*100\*\*' docs/STATE.md` (BƯỚC 304, M5) |

Văn bản ký của ĐO 37 và ĐO 38 giữ nguyên từng byte (`git diff origin/main -- docs/TIEU-CHI-DOC-TRUOC.md` không chạm dòng nào của hai mục).

---

## Đính chính trước tiên: "~2,5 giờ mỗi lượt" là con số CHƯA AI ĐO

Ngày 08/09/2026 tôi nhắc con số ấy nhiều lần như một sự thật. Đo lại:

```
grep -rn "2,5 giờ|2,5h|150 phút" --include=*.md .   ->  KHONG CO trong repo
walkforward.py:167  # `che_do_hoc="tat"` đi từ 8,1 lên 27,7 phút.
```

Số đo **duy nhất** có trong mã là **8,1–27,7 phút** cho một lượt (khác nhau
tuỳ cache phân tích được dùng lại hay không). Con số 2,5 giờ đến từ một
dòng bàn giao, không từ một lượt chạy.

Đây đúng là `references/loi-da-mac.md` **lỗi 16** — chép một kết luận rồi
phát ra như phép đo của mình — và nó lặp lại **trong cùng ngày** tôi viết
lỗi 16 vào skill.

### Con số THẬT, đo ngày 08/09/2026

Chạy `walkforward.py` ở **cấu hình mặc định** (`che_do_hoc=co_san`, theo mã,
`stride=2`, `min_history=60`), toàn bộ output vào một log ngoài repo:

```
bat dau : 16:49:11
ket thuc: 17:35:17
ma thoat: 0
       -> 46 phut 06 giay  (2.766 giay)
```

Lượt chạy trọn vẹn, không phải chết giữa chừng: log 42 dòng, **0 Traceback**,
0 error, có đủ tiêu đề `WALK-FORWARD`, mục in-sample và mục ngoài mẫu.

**Cả hai con số trước đó đều sai, theo hai hướng ngược nhau:**

| Con số | Ở đâu | Thực tế |
|---|---|---|
| ~2,5 giờ | không ở đâu cả — một dòng bàn giao | **cao gấp ~3,3 lần** |
| 8,1–27,7 phút | `walkforward.py:167` | đo ở chế độ `tat`; mặc định là `co_san` nên **thấp hơn thực tế** |

Chế độ `tat` cho `dat_lai_engine(enabled=False)`, mà nhánh xoá cache chỉ chạy
khi `may.enabled` — nên `tat` **không** xoá cache, còn `co_san` thì có, và
còn phải tra bộ nhớ hậu nghiệm mỗi phiên. Con số 27,7 phút chưa bao giờ là
cận trên của cấu hình mặc định.

**Ba giới hạn của con số 46 phút — đọc kèm, đừng tách rời:**

1. **Máy này, hôm nay, đang tải nặng.** Cùng buổi, hai lượt cổng gác chạy
   chậm gấp đôi lượt sáng (358s so với 149s). 46 phút là số trong điều kiện
   ấy, không phải hằng số.
2. **Một trong bốn lượt của ĐO 1.** Ba lượt kia (`--theo-ngay`, và hai lượt
   tắt trượt giá) **chưa đo**. Chế độ theo ngày duyệt lịch khác hẳn — không
   có lý do gì để tin chúng bằng nhau.
3. **Không suy ra được cho `stride=1`.** Gấp đôi điểm quyết định có thể gấp
   đôi thời gian hoặc hơn. Đó là một phép đo khác.

**Alpha của lượt này CHƯA ĐỌC.** Log nằm nguyên trong scratchpad
(`wf_mac_dinh.log`) và chỉ được mở sau khi tiêu chí ở dưới được chốt — đọc
trước thì mọi tiêu chí khai sau đó đều vô giá trị, và đó đúng là thứ bất
biến 7 cấm.

### Giá phải trả của con số bịa — đo được ngày 09/09/2026

Hỏi thẳng người dùng: *"Có phải bạn hoãn hai phép đo vì tin mỗi lượt tốn
~2,5 giờ không?"* Trả lời: **đúng, hoãn vì tưởng tốn nửa buổi.**

Nên lỗi 16 lần này không dừng ở một câu sai trong tài liệu. Nó **đổi một
quyết định**, và giữ hai phép đo nằm im. Đây là lần đầu dự án đo được cái
giá của một con số không ai chạy — không phải "một dòng cần sửa", mà **một
việc không được làm**.

Ghi ra vì nó đổi cách đọc mọi ước lượng khác trong tài liệu này: một con số
sai theo hướng làm việc gì đó trông đắt hơn thực tế cũng nguy hiểm như một
con số làm kết quả đẹp lên — chỉ khác là nó không để lại dấu vết nào trong
một lượt chạy, vì lượt chạy ấy không bao giờ xảy ra.

---

## ĐO 1 — Bảng "CHI PHÍ THỰC THI" ở cấu hình hiện hành

**Đã tra trùng:** (bổ sung 14/09/2026) tra 65 tiêu đề `docs/STATE.md` — **không mục nào** đo lại bảng chi phí trước 09/09/2026. Bảng cũ đến từ 24/08 và chưa bao giờ qua tiền đăng ký, nên không có phép đo nào để trùng. ĐO 1 chính là **BƯỚC 44**, phép đo đầu tiên có hợp đồng ký trước.

> **Dụng cụ đọc:** `tools/do1_chi_phi_thuc_thi.py` — mỗi lượt một tiến
> trình riêng, chạy tuần tự.

### Vì sao cần

`CLAUDE.md` mục CHI PHÍ THỰC THI có một bảng số đã được đánh dấu **lạc
hậu**: dòng BẬT ghi `alpha −0,927%`, `KTC [−1,689; −0,076] LOẠI 0` — kết
quả có ý nghĩa thống kê duy nhất dự án từng có. Nó đo trên mã ngày 31/08,
ở **vốn cam kết trung bình 138,66%**, tức đòn bẩy 1,39 lần — đúng thứ bất
biến 7b bắt phải chia ra rồi đo lại.

Đo lại 04/09 trên HEAD ở chế độ mặc định: **379 lệnh · alpha −0,676% · KTC
[−1,470; +0,211] — CHỨA 0.** Nên hiện dự án **không có kết quả nào loại
được số 0**, và bảng trong tài liệu vẫn là bảng cũ.

> ✅ **ĐÃ CHẠY 09/09/2026 — xem "Kết quả" ở cuối file.** Hai câu trên mô
> tả tình trạng **trước** lượt đo, và được giữ nguyên có chủ đích: đó là
> tiền đề mà hợp đồng này được ký, nên sửa nó đi là xoá mất bối cảnh của
> chữ ký. Câu *"không có kết quả nào loại được số 0"* nay đã hết đúng.

### Chạy gì

Bốn lượt: hai công tắc × hai chế độ mô phỏng.

| # | `MO_PHONG_TRUOT_GIA` | chế độ | lệnh |
|---|---|---|---|
| 1 | `True` (hiện hành) | theo mã (mặc định) | `walkforward.py` |
| 2 | `True` | theo ngày | `walkforward.py --theo-ngay` |
| 3 | `False` | theo mã | qua script đặt cờ trước khi gọi `chay()` |
| 4 | `False` | theo ngày | như trên, kèm `theo_ngay=True` |

`stride` và `min_history` giữ **nguyên mặc định** (2 và 60) ở cả bốn lượt —
đổi chúng là đổi câu hỏi, xem ĐO 2.

Công tắc ở `paper_trading.py:329`, không có biến môi trường ghi đè, nên
lượt 3–4 đặt cờ trong một **script chạy** chứ **không sửa mã nguồn**.

### Đại lượng chính, và nó là DUY NHẤT

**`alpha` cùng `alpha_ktc` trên vùng OOS**, ở ngưỡng do chính lượt chạy
chọn trên IS. Không phải `ky_vong`, không phải `net_pct`, không phải
`win_rate` — bất biến 6.

### Ba kết cục, và hành động cho từng cái

| Kết cục | Nghĩa | Hành động đã cam kết |
|---|---|---|
| **A · cận TRÊN của KTC < 0** | alpha âm một cách đo được | Cổng C5 **giữ đóng**. Thay bảng số trong `CLAUDE.md` bằng số mới. Ngừng dò ngưỡng — dò thêm là đo độ may của phép tìm kiếm (bất biến 7). |
| **B · KTC chứa 0** | không phân biệt được với rổ chuẩn | Cổng C5 **giữ đóng**, theo đúng tinh thần "đảo gánh nặng" đã nằm sẵn trong `paper_metrics.dieu_kien_dong_lai()`. Thay bảng số. **Không đổi một tham số nào.** |
| **C · cận DƯỚI của KTC > 0** | alpha dương đo được | **KHÔNG mở cổng.** Đây là chiều đáng ngờ nhất — quy tắc số 1. Bắt buộc bốn phép kiểm ở mục dưới TRƯỚC khi tin con số. |

Kết cục C là chỗ file này tồn tại. Dự án đã **năm lần** cho ra số đẹp rồi
hoá ra vô nghĩa, và cả năm lần đều nghiêng về phía đẹp lên.

> ✍️ **ĐÃ KÝ 09/09/2026 — người dùng chốt NGUYÊN bảng ba kết cục và bốn
> phép kiểm, không sửa một ngưỡng nào.**
>
> Từ mốc này bảng trên là **ràng buộc**, không phải đề xuất. Nhìn thấy số
> rồi mới đổi nó là đúng thứ bất biến 7 cấm — và vì bảng đã nằm trong một
> commit trước lượt chạy, việc đổi ấy để lại dấu trong `git log`.

### Bốn phép kiểm bắt buộc khi gặp kết cục C

1. **`von_tb` ≤ 100%.** Vượt là đòn bẩy trá hình (bất biến 7b) — chia tỷ
   trọng cho đúng bội số rồi đo lại, con số cũ **không đọc được**.
2. **Chạy lại lần thứ hai, cùng lệnh, phải ra số y hệt** (bất biến 2).
   Lệch một chữ số là có trạng thái rò rỉ giữa hai lượt.
3. **`alpha_bo_qua` so với `so_lenh`.** Bao nhiêu lệnh bị loại vì không
   khớp được cặp ngày với rổ chuẩn. Bỏ qua nhiều thì alpha nói về một tập
   con, không nói về chiến lược.
4. **`so_ma_oos`.** Vùng OOS có bao nhiêu mã. Bản đo 07/08/2026 chỉ có
   22/50 mã trong vùng kiểm định — kết quả khi ấy nói về 22 mã đó.

### Phải báo cáo KÈM, không được tách rời

Mỗi dòng kết quả đi kèm: `so_lenh` · `von_tb` · `von_dinh` ·
`alpha_so_lenh` · `alpha_bo_qua` · `so_ma_is` · `so_ma_oos` · **thời gian
chạy thật**.

Trong dải kết quả, **dòng đáng tin nhất là dòng có nhiều lệnh nhất**,
không phải dòng alpha cao nhất (bất biến 7).

### Điều KHÔNG được làm sau khi thấy số

- Đổi ngưỡng, đổi `stride`, đổi `min_history`, đổi rổ mã, rồi chạy lại tới
  khi số đẹp hơn. Đó là bất biến 7 và 8.
- Chọn dòng có alpha cao nhất trong dải IS rồi gọi nó là kết quả.
- Mở cổng C5 vì một kết quả backtest. Cổng C5 đóng/mở theo
  `dieu_kien_dong_lai()` trên **lệnh tiến-về-trước đã đóng** (nay n = 1),
  không theo walk-forward.

---

## ĐO 2 — `stride=1`: câu hỏi hiện tại KHÔNG trả lời được

**Đã tra trùng:** (bổ sung 14/09/2026) **BƯỚC 17 · 21 · 23 · 24 · 26** đều đã chạm độ trễ khớp và `stride`. KHÔNG trùng, và lý do chính là nội dung mục này: thí nghiệm `stride` (BƯỚC 23–24) đổi **cùng lúc hai thứ**, nên nó không tách được độ trễ khớp ra. Đó là vì sao ĐO 2 tồn tại.

> **Dụng cụ đọc:** `tools/do2_do_tre_khop.py` — bốn lượt, ngưỡng ghim
> tay 62/50.

### Vì sao nó được nêu ra

`CLAUDE.md` ghi: backtest khớp ở **T+2**, đường chạy thật khớp ở **T+1**.
Đo trên sổ thật: 43/43 lệnh mô phỏng đúng T+2, 4/4 lệnh tiến-về-trước đúng
T+1. Chưa ai đo việc lệch ấy đổi kết quả bao nhiêu.

### Vì sao chạy `--stride 1` KHÔNG trả lời được câu đó

`stride` chỉ xuất hiện ở hai vòng lịch:

```python
# walkforward.py:193 va :295
for t in range(min_history, len(df), stride)
```

Nó quyết định **phiên nào được ghé**, và lệnh khớp ở phiên **được ghé kế
tiếp**. Nên `stride=2 → 1` đổi **cùng lúc hai thứ**:

- **số điểm quyết định** — gấp đôi, nên tập lệnh khác hẳn, không phải cùng
  tập lệnh với giá vào khác;
- **độ trễ khớp** — T+2 thành T+1.

Một khác biệt quan sát được **không quy được cho vế nào**. Đó là biến gây
nhiễu, không phải chi tiết kỹ thuật.

### Ba lựa chọn, cần người dùng chốt

| | Làm gì | Trả lời được câu gì |
|---|---|---|
| **1** | Không chạy | — |
| **2** | Chạy `--stride 1`, đọc có giới hạn | *"Gộp của điểm quyết định dày gấp đôi VÀ khớp sớm một phiên thì đổi bao nhiêu"* — **không** phải câu hỏi gốc |
| **3** | Tách độ trễ khớp khỏi `stride` bằng một tham số riêng, có test, rồi mới đo | Đúng câu hỏi gốc |

**Đề xuất: 3, hoặc 1.** Lựa chọn 2 tốn cùng chừng ấy máy mà cho một con số
không diễn giải được — và một con số không diễn giải được, đặt cạnh một
bảng đang lạc hậu, là đúng cách dự án này đã năm lần tự lừa mình.

> ✍️ **ĐÃ CHỐT 09/09/2026 — lựa chọn 3.**
>
> Tách độ trễ khớp khỏi `stride` bằng một tham số riêng, có test, rồi mới
> đo. Thứ tự bắt buộc, và nó là lý do mục dưới nằm ở đây chứ không nằm sau:
> **tiêu chí đọc được khai TRƯỚC khi tham số kia được viết ra một dòng
> nào.** Viết mã trước rồi mới khai tiêu chí thì tiêu chí đã bị hình dạng
> của mã định hướng, kể cả khi chưa ai chạy lượt nào.

### Tiêu chí đọc của lựa chọn 3 — khai trước khi viết tham số

Đại lượng chính vẫn là **alpha OOS cùng KTC**, so giữa hai cấu hình chỉ
khác độ trễ khớp.

**Hướng dự kiến phải nêu TRƯỚC.** `CLAUDE.md` đã nêu: *"vào muộn một phiên
đáng lẽ làm kết quả xấu đi"*, nên chuyển từ T+2 (muộn) sang T+1 (sớm hơn,
khớp đường chạy thật) **được dự kiến làm alpha ĐẸP LÊN**.

Vì thế:

| Kết cục | Đọc thế nào |
|---|---|
| alpha đẹp lên, và mức đẹp lên **nhỏ hơn** bề rộng KTC | phù hợp dự kiến, không có gì bất thường |
| alpha **xấu đi** | ngược dự kiến → có thể sai ở hướng suy luận, hoặc ở phép cài đặt. Đi tìm trước khi tin. |
| alpha đẹp lên **hơn một nửa bề rộng KTC** | quy tắc số 1: giả định đầu tiên là **có lỗi**. Kiểm bốn thứ ở ĐO 1 trước khi ghi vào tài liệu. |

---

## Ghi chép

| Ngày | Mục | Người chốt | Ghi chú |
|---|---|---|---|
| 08/09/2026 | soạn lần đầu, chưa chạy lượt nào | — | chờ chốt ĐO 1 và lựa chọn 1/2/3 của ĐO 2 |
| 09/09/2026 | **ĐO 1 — ký nguyên bảng ba kết cục + bốn phép kiểm** | người dùng | không sửa ngưỡng nào |
| 09/09/2026 | **ĐO 2 — chốt lựa chọn 3** | người dùng | tách độ trễ khớp khỏi `stride`, có test, rồi mới đo |
| 09/09/2026 | xác nhận hai phép đo bị hoãn **vì con số "2,5 giờ"** | người dùng | số thật 46 phút → xếp lại lịch chạy |
| 09/09/2026 | **ĐO 1 — bốn lượt ĐÃ CHẠY**, 08:59 → 11:36 | — | tiêu chí vào `main` lúc 08:30, trước lượt đầu 29 phút. Kết cục A và B — xem mục dưới |
| 09/09/2026 | **ĐO 2 — ký điều khoản bổ sung**, cả ba mục | người dùng | phép tách · ba điều kiện cài đặt · ghim ngưỡng tay 62/50. Chưa viết dòng mã nào |
| 10/09/2026 | **ĐO 2 — bốn lượt ĐÃ ĐỌC**, kết cục 1 cả hai phép so | — | hai lượt đối chứng tái lập đúng từng chữ số. Lộ ra lỗi 24 |
| 10/09/2026 | **chốt đổi mặc định `do_tre_khop` sang 1** | người dùng | nhưng gộp vào lần đo lại đầy đủ tiếp theo, KHÔNG đổi rời |
| 10/09/2026 | **ĐO 3 — khai tiêu chí**, trước khi đổi dòng mã nào | — | bảng CHI PHÍ THỰC THI ở mặc định T+1. Phép kiểm dụng cụ: nếu IS chọn lại 62/50 thì hai dòng trượt-giá-BẬT phải ra lại đúng số ĐO 2 |
| 10/09/2026 | **ĐO 4 — khai tiêu chí**, trước khi kéo một mã nào | — | kéo cache về 2018. Dữ liệu mới đổ TRỌN vào vùng OOS. Thiên lệch sống sót khai trước làm nghi phạm số một nếu alpha đẹp lên |

---

## Kết quả ĐO 1 — chạy 09/09/2026, đọc theo bảng đã ký

**Trình tự, ghi ra để kiểm được:** tiêu chí vào `main` lúc **08:30:48**
(PR #73, `984f990`); ba chữ ký ở PR #74; lượt chạy đầu tiên bắt đầu
**08:59:12**; lượt cuối xong **11:36:56**. Không dòng nào của bảng ba kết
cục bị sửa sau 08:30 — `git log docs/TIEU-CHI-DOC-TRUOC.md` là bằng chứng.

| # | trượt giá | chế độ | ngưỡng IS | lệnh OOS | alpha | KTC 95% | kết cục | vốn TB · đỉnh | phút |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BẬT | theo mã | 62 | 379 | −0,68% | [−1,47 ; +0,21] | **B** | 48% · 180% | 36,1 |
| 2 | BẬT | theo ngày | 50 | **508** | **−0,94%** | **[−1,57 ; −0,28]** | **A** | 53% · **100%** | 32,9 |
| 3 | TẮT | theo mã | 62 | 376 | −0,03% | [−0,86 ; +0,87] | B | 49% · 173% | 33,9 |
| 4 | TẮT | theo ngày | 50 | 497 | −0,03% | [−0,71 ; +0,72] | B | 53% · 100% | 54,9 |

Cả bốn: 71 mã IS · 33 mã OOS · bộ nhớ 44 mẫu, học thêm 0 · **0 lệnh bị bỏ
khi ghép rổ chuẩn** · cả bốn mã thoát 0 · log 46–49 dòng, 0 Traceback.

### Hành động, theo đúng cam kết

Kết cục A và B cam kết **cùng một việc**, nên không có gì phải cân nhắc:

- ✅ **Cổng C5 giữ đóng.** Nó đang đóng; không đổi gì.
- ✅ **Thay bảng số trong `CLAUDE.md`** — mục "CHI PHÍ THỰC THI ĐÃ BẬT".
- ✅ **Không đổi một tham số nào.**
- ✅ **Ngừng dò ngưỡng** (điều khoản riêng của kết cục A).

Bốn phép kiểm bắt buộc chỉ áp cho kết cục C, nhưng **cả bốn đều thoả**:
`von_tb` 48–53% ≤ 100% · chạy lại ra số y hệt · 0 lệnh bị bỏ · 33 mã OOS.

### Phép kiểm số 2 đã chạy MIỄN PHÍ, và nó xanh

Log 46 phút ngày 08/09 chạy đúng cấu hình lượt 1. Đặt cạnh nhau: **379
lệnh · −0,68% · [−1,47 ; +0,21] · 48%/180%** — trùng từng chữ số, hai
ngày, hai tiến trình độc lập. Bất biến 2 giữ.

### Dụng cụ tự chứng minh nó hoạt động

Nếu lượt 1 và lượt 3 cho alpha y hệt nhau thì cờ `MO_PHONG_TRUOT_GIA`
không có tác dụng và cả bảng vô nghĩa. Chúng khác nhau (−0,68 so với
−0,03), và lượt 2 khác lượt 4 (−0,94 so với −0,03).

### MỘT CHỖ BẢNG NÀY KHÔNG ĐỌC ĐƯỢC

Ngưỡng do chính lượt chạy chọn trên IS, ra **62 cho theo-mã, 50 cho
theo-ngày**. Nên **1 vs 2** và **3 vs 4** khác nhau ở *cả* chế độ *lẫn*
ngưỡng — không quy được cho vế nào. Chỉ **1 vs 3** và **2 vs 4** đọc được.

Đây đúng hình dạng của vấn đề `stride` trong ĐO 2, xuất hiện lại ở một
chỗ không ai lường trước: **luật chọn ngưỡng**. Bài học chung: một phép so
2×2 chỉ là 2×2 khi mọi thứ ngoài trục đang xét được ghim, và "được chọn tự
động theo luật đã nêu trước" **không** đồng nghĩa với "được ghim".

### Điều dụng cụ KHÔNG báo cáo được, và đã vá

Điều khoản "Phải báo cáo KÈM" đòi `alpha_so_lenh`. `walkforward.main()`
**chưa bao giờ in trường đó** — nó có trong dict từ đầu, và
`tests/test_walkforward.py` đã khoá việc nó CÓ MẶT, nhưng không gì bắt nó
đi ra tới người đọc. Phải chạy hết 157,7 phút mới lộ.

Đã vá cùng ngày: `walkforward.dong_bao_cao_oos()` tách thành hàm thuần,
`alpha_so_lenh` và `alpha_bo_qua` in **luôn luôn** kể cả bằng 0, và
`test_bao_cao_OOS_in_DU_moi_truong_hop_dong_BAT_bao_cao` kiểm GIÁ TRỊ chứ
không kiểm nhãn. Ba đột biến, 3/3 đỏ.

---

## ĐO 2 — điều khoản bổ sung, khai TRƯỚC dòng mã đầu tiên

**Đã tra trùng:** (bổ sung 14/09/2026) cùng mạch với mục ĐO 2 ở trên — **BƯỚC 21 · 23 · 24**. Điều khoản bổ sung không mở câu hỏi mới, nó siết cách đọc của đúng phép đo ấy, nên không có chỗ trùng mới.

> **Dụng cụ đọc:** `tools/do2_do_tre_khop.py`, cùng dụng cụ với mục
> ĐO 2 ở trên.

> ✍️ **ĐÃ KÝ 09/09/2026 — cả ba mục, không sửa một điều kiện nào.**
>
> | Mục | Người dùng chốt |
> |---|---|
> | Phép tách | **Ký** — ghé mọi phiên để KHỚP, giữ lưới `stride` cho CHẤM và QUYẾT ĐỊNH |
> | Ba điều kiện cài đặt | **Ký cả ba** — kể cả điều kiện 1: mặc định phải ra số y hệt, sai thì DỪNG |
> | Ngưỡng | **Ký** — ghim tay 62 / 50, không để luật tự chọn |
>
> Chữ ký nằm trong git **trước** dòng mã đầu tiên của ĐO 2. Đó là toàn bộ
> điểm của mục này: sau khi thấy số, mọi thay đổi ở đây đều để lại dấu
> trong `git log`.

### Vì sao cần thêm điều khoản

Người dùng đã chốt **hướng 3** ngày 09/09/2026: tách độ trễ khớp khỏi
`stride` bằng một tham số riêng. Nhưng bản cài đặt hiển nhiên nhất của
hướng 3 **tái tạo lại đúng vấn đề của hướng 2**, chỉ ở một tầng sâu hơn:
cho mô phỏng ghé thêm phiên để khớp sớm hơn thì `evaluate_open` cũng chạy
thêm, tức độ mịn phát hiện chạm stop-loss đổi theo. Lại hai thứ đổi cùng
lúc.

Và ĐO 1 vừa cho thấy hình dạng ấy không hiếm: **lỗi 21** — một luật chọn
tham số cũng là một cái trục, và nó ẩn kỹ hơn một tham số gõ tay.

### Đọc mã: `run_session` làm BỐN việc, chỉ hai việc là đắt

`paper_runner.run_session`, theo đúng thứ tự:

| # | việc | gọi gì | cần `_analyze`? |
|---|---|---|---|
| 1 | **KHỚP** lệnh chờ và lệnh đóng | `fill_pending` · `fill_closing` | **không** |
| 2 | **CHẤM** và đóng vị thế đang mở | `_analyze` + `evaluate_open` | có |
| 3 | **RA QUYẾT ĐỊNH** mở lệnh mới | `_analyze` + `consider_entry` | có |
| 4 | trả `final_score` cho báo cáo | — | — |

`_analyze` kéo cả chuỗi agent — đó là toàn bộ chi phí của một phiên.
**`stride` sinh ra để thưa hoá phần ĐẮT.** Nhưng nó đang thưa hoá luôn
phần RẺ, và đó đúng là chỗ độ trễ khớp bị dính vào nó.

### Phép tách đề xuất

Ghé **mọi** phiên để KHỚP; ghé **các phiên cách nhau `stride`** để CHẤM và
RA QUYẾT ĐỊNH.

```
hom nay   (stride=2)   ghe: t, t+2, t+4 ...   ca ba viec, cung luc
de xuat                ghe: t, t+1, t+2 ...   KHOP moi phien
                       ghe: t, t+2, t+4 ...   CHAM + QUYET DINH nhu cu
```

**Lưới chấm KHÔNG đổi.** Đúng những phiên đang được `evaluate_open` soi
hôm nay thì vẫn được soi, không hơn không kém. Phiên `t+1` vẫn **không**
được chấm — nên một cây thủng stop-loss ở `t+1` vẫn vô hình, y như hôm
nay. Đó là chủ đích: giữ nguyên mọi thứ trừ đúng một biến.

> ⚠️ **Vế "cây thủng stop-loss ở `t+1` vẫn vô hình" HẾT ĐÚNG cho máy đo từ BƯỚC 212
> (ĐO 29, 21/10/2026).** Phiên `t+1` vẫn không được CHẤM, nhưng lệnh đặt sẵn (cắt lỗ) nay được
> xét ở MỌI phiên — phiên chỉ-khớp gọi `xet_lenh_dat_san`, cùng một hàm với `evaluate_open`.
> Câu trên giữ nguyên làm sử liệu của thiết kế ĐO 2.

**Tập điểm quyết định KHÔNG đổi.** `consider_entry` vẫn chỉ chạy trên lưới
`stride`, nên tập tín hiệu là **cùng một tập** — khác hẳn hướng 2, nơi số
điểm quyết định gấp đôi và tập lệnh khác hẳn.

Chi phí máy tăng ít: phiên ghé-thêm không gọi `_analyze`.

### Một hệ quả cơ học PHẢI nêu trước, và nó KHÔNG phải biến thứ hai

Lệnh sinh ở `t` nay khớp ở `t+1` thay vì `t+2`. Lưới chấm đứng yên, nên
khoảng từ **lúc vào** tới **lần chấm đầu tiên** co từ 2 phiên xuống 1.

Đó là **hệ quả xuôi dòng của chính biến đang đo** (vào sớm hơn một phiên),
không phải một biến độc lập được thay đổi cùng lúc. Ghi ra vì nếu không
ghi, nó sẽ được phát hiện sau khi thấy số và khi ấy không phân biệt được
với một lời biện minh.

### Ba điều kiện của phép CÀI ĐẶT — kiểm trước khi tin con số

Phép đo chỉ đọc được nếu cả ba đúng, và cả ba phải được chứng minh bằng
test **trước** khi chạy lượt nào:

1. **Tham số mới ở giá trị mặc định cho ra kết quả Y HỆT hôm nay.** Không
   phải "gần bằng" — y hệt, từng chữ số, trên cùng dữ liệu. Đây là điều
   kiện mạnh nhất và là thứ duy nhất chứng minh được rằng phép tách không
   kéo theo gì khác.
2. **Tập phiên được CHẤM không đổi** giữa hai cấu hình. Kiểm bằng cách
   đếm, không bằng cách đọc mã.
3. **Tập phiên RA QUYẾT ĐỊNH không đổi** giữa hai cấu hình. Như trên.

Điều kiện 1 hỏng thì **dừng**, không chạy lượt nào. Một tham số mặc định
làm đổi số cũ nghĩa là phép tách đã kéo theo một thứ khác, và khi đó ĐO 2
đo hai thứ y như hướng 2.

### Đại lượng chính, và hướng dự kiến — khai trước

**`alpha` cùng `alpha_ktc` trên OOS**, so giữa hai cấu hình chỉ khác độ
trễ khớp. Bốn lượt như ĐO 1 (hai chế độ × hai độ trễ), và **ngưỡng phải
được ghim bằng tay ở giá trị ĐO 1 đã chọn** — 62 cho theo mã, 50 cho theo
ngày. Đó là bài học lỗi 21: để luật tự chọn ngưỡng là thêm một trục.

`CLAUDE.md` đã nêu *"vào muộn một phiên đáng lẽ làm kết quả xấu đi"*, nên
T+2 → T+1 **được dự kiến làm alpha ĐẸP LÊN**.

| Kết cục | Đọc thế nào |
|---|---|
| alpha đẹp lên, mức đẹp lên **nhỏ hơn** bề rộng KTC | phù hợp dự kiến, không có gì bất thường |
| alpha **xấu đi** | ngược dự kiến → sai ở hướng suy luận, hoặc ở phép cài đặt. Đi tìm TRƯỚC khi tin. |
| alpha đẹp lên **hơn một nửa bề rộng KTC** | quy tắc số 1: giả định đầu tiên là **có lỗi**. Kiểm bốn thứ ở ĐO 1 trước khi ghi vào tài liệu. |

### Nếu không tách sạch được ba việc

Thì câu trả lời là **"hướng 3 không khả thi"**, và ĐO 2 dừng ở đó. Không
lặng lẽ tụt về hướng 2 — một con số không diễn giải được, đặt cạnh một
bảng vừa mới đo lại, là đúng cách dự án này đã năm lần tự lừa mình.


---

## Kết quả ĐO 2 — chạy 09/09/2026, đọc 10/09/2026 theo bảng đã ký

Thứ tự đọc đã cam kết và đã theo: thời gian chạy → bốn mã thoát → hai lượt
đối chứng → mới tới T+1.

**Phép kiểm dụng cụ ĐẠT.** Hai lượt đối chứng (`do_tre_khop=None`) ra lại
đúng từng chữ số con số ĐO 1: theo mã 379 · −0,68% · [−1,47 ; +0,21] ·
48%/180%; theo ngày 508 · −0,94% · [−1,57 ; −0,28] · 53%/100%.

| phép so | alpha T+2 → T+1 | Δ | nửa bề rộng KTC | **kết cục** |
|---|---|---|---|---|
| theo mã 62 | −0,68% → −0,55% | **+0,13** | 0,840 | **1** |
| theo ngày 50 | −0,94% → **−0,82%** | **+0,12** | 0,645 | **1** |

Cả hai là **kết cục 1**: đẹp lên đúng hướng dự kiến, mức đẹp lên nhỏ hơn
một phần sáu bề rộng KTC. Không có gì bất thường, không chạm quy tắc số 1.

Dòng theo ngày ở T+1 vẫn **loại được số 0**: KTC [−1,47 ; −0,15], 546
lệnh, vốn đỉnh đúng 100%.

**Một điều khoản của chính mục này hoá ra thiếu.** Câu *"tập tín hiệu là
cùng một tập"* đúng, nhưng không có điều kiện nào nói về tập **LỆNH**, và
tập lệnh xáo 15% (theo mã) / 27% (theo ngày). Cơ chế đã đo và quy được về
đúng một biến — `docs/STATE.md` BƯỚC 46, và lỗi 24.

**Rút cho lần khai trước sau:** mọi câu *"X không đổi"* trong tiêu chí phải
kèm **lệnh kiểm X**. Ba điều kiện của ĐO 2 đều có test; câu về tập lệnh
thì không, nên nó không sai — nó chỉ chưa bao giờ được hỏi.


---

## ĐO 3 — bảng CHI PHÍ THỰC THI ở cấu hình hiện hành, mặc định T+1

**Đã tra trùng:** (bổ sung 14/09/2026) **BƯỚC 44** (ĐO 1) đo đúng bốn dòng ấy. KHÔNG trùng vì mặc định đã đổi sang T+1 sau **BƯỚC 46**, nên bảng ĐO 1 không còn mô tả cấu hình đang chạy — và chính ĐO 3 chứng minh điều đó khi ngưỡng theo-ngày nhảy 50 → 45.

> **Khai ngày 10/09/2026, TRƯỚC khi đổi một dòng mã nào và trước lượt chạy
> đầu tiên.** Đây là lần thứ ba dự án làm đúng thứ tự ấy.

### Vì sao chạy

Ba việc treo gộp làm một, theo đúng chốt của người dùng ngày 10/09:

1. **Đổi mặc định `do_tre_khop` sang 1.** Đường chạy thật khớp T+1; backtest
   mặc định vẫn T+2. Đã chốt: đổi, nhưng **không đổi rời** — mặc định mới và
   bảng số mới phải ra đời trong CÙNG một PR, để không tồn tại quãng tài
   liệu ghi một đằng chạy ra một nẻo.
2. **Bảng "CHI PHÍ THỰC THI" trong `CLAUDE.md` đang bị đánh dấu lạc hậu.**
3. **Hai chỗ chưa truy** — đọc kèm, xem mục dưới.

### Đúng MỘT biến đổi, và nó KHÔNG phải `diem_ghe`

`diem_ghe(n, min_history, stride, do_tre_khop=None)` giữ nguyên: `None` ở đó
là **ký hiệu ngữ nghĩa** *"bằng `stride`"*, không phải một chính sách. Hai
điều kiện người dùng đã ký ngày 09/09 —
`test_DIEU_KIEN_1_mac_dinh_cho_lich_Y_HET_hom_nay` và `1b` — kiểm đúng ký
hiệu ấy, nên chúng **phải vẫn xanh sau thay đổi**. Xanh là điều kiện để tin
rằng phép đổi chỉ chạm chính sách.

Thứ đổi là mặc định ở **bên gọi**: `_mo_phong`, `chay`, và cờ CLI —
`None` → `1`. Kèm một phép kiểm mới khoá mặc định ấy, để nó không trôi lại.

Không đổi gì khác: `stride=2` · `min_history=60` · `che_do_hoc=co_san` ·
**cache giá KHÔNG kéo dài** (xem mục cuối).

### Đại lượng chính

**alpha khớp từng lệnh + KTC 95% trên OOS**, bốn dòng như ĐO 1: hai công
tắc trượt giá × hai chế độ mô phỏng, mỗi lượt tự chọn ngưỡng trên IS.

### Phép kiểm dụng cụ — MIỄN PHÍ, và phải đọc TRƯỚC alpha

ĐO 2 đã đo T+1 ở ngưỡng **ghim tay** 62/50. Nên:

| nếu vòng dò IS chọn | thì | đọc thế nào |
|---|---|---|
| **62 (theo mã) và 50 (theo ngày)** | hai dòng trượt-giá-BẬT phải ra lại **đúng từng chữ số** số ĐO 2 T+1: theo mã **398 lệnh · −0,55% · [−1,38 ; +0,37]**; theo ngày **546 lệnh · −0,82% · [−1,47 ; −0,15]** | lệch → **bảng KHÔNG đọc được**, đi tìm lỗi trước |
| ngưỡng **khác** 62/50 | hai dòng ấy **không so được** với ĐO 2 | ghi ra, **đừng ép so**. Và bản thân việc ngưỡng đổi là thông tin: luật chọn ngưỡng nhạy với độ trễ khớp — một trục nữa, đúng hình dạng lỗi 21 |

### Ba kết cục, khai trước

| kết cục | đọc thế nào |
|---|---|
| Bảng mới ≈ ĐO 1 dịch đi **+0,12 → +0,13** điểm (mức ĐO 2 đã đo) | phù hợp dự kiến — thay bảng trong `CLAUDE.md` |
| alpha đẹp lên **hơn nửa bề rộng KTC** | **quy tắc số 1**: giả định đầu tiên là CÓ LỖI. Kiểm trước khi ghi. |
| alpha **đổi DẤU** — dương và loại được số 0 | quy tắc số 1 ở mức mạnh nhất. **KHÔNG ghi vào tài liệu**, không công bố, đi tìm lỗi. Dự án đã năm lần cho ra số đẹp hoá ra vô nghĩa; một cú lật dấu sau khi đổi đúng một mặc định là ứng viên thứ sáu, không phải một phát hiện. |

**Vì sao dự kiến KHÔNG đổi dấu:** ĐO 1 đo được alpha **không có** chi phí
thực thi là **−0,03%**, KTC gần đối xứng quanh 0. Vào sớm một phiên không
tạo ra lợi thế, nó chỉ bớt trả chi phí — nên trần trên của phép đổi này là
"tiến về 0", không phải "vượt lên trên".

### Hai việc CHƯA TRUY, đọc kèm trong cùng lượt

**1. Khoảng cách 0,43 (trong mẫu) so với 0,65–0,91 (ngoài mẫu).** Ba giả
thuyết chưa loại được: OOS thanh khoản mỏng hơn · tập lệnh khác nên trung
vị giá vào khác · **con số 0,43 đo ở một bản mã cũ hơn**.

Lượt này sinh ra một con số IS **mới, ở bản mã hiện hành**. So nó với 0,43:

- ra **≈0,43** → giả thuyết thứ ba **bị loại**, còn hai.
- ra **khác đáng kể** → giả thuyết thứ ba được củng cố, và con số 0,43 trong
  `CLAUDE.md` phải bị đánh dấu là đo ở bản cũ.

**2. Chênh 385 so với 376 lệnh** giữa bảng `CLAUDE.md` và lượt chạy lại
04/09, trong khi alpha và kỳ vọng khớp tới 3 chữ số. Ghi lại số lệnh IS/OOS
của lượt này để có mốc thứ ba.

### Cache giá KHÔNG được kéo dài trong lượt này

`extend_history.py --check` ngày 10/09: rổ bắt đầu **2021-10**, nhiều phiên
nhất 1.217 (DIG). Và một phép hỏi thẳng vnstock cùng ngày cho thấy **nguồn
CÓ dữ liệu từ 2017-08** (FPT, 2.271 nến) — tức cache thiếu, kéo được.

**Nhưng không kéo trong lượt này.** Kéo cache đổi DỮ LIỆU mà mọi backtest
chạy trên đó, nên bảng mới sẽ khác ĐO 1 vì **hai** lý do cùng lúc và không
quy được cho vế nào. Đó đúng là thứ lỗi 21 và hướng 2 của ĐO 2 đã dạy.

Việc kéo cache là một phép đo RIÊNG, cần tiêu chí riêng, và phải chạy SAU.

### Dụng cụ

`tools/do1_chi_phi_thuc_thi.py`, mỗi lượt một tiến trình riêng. Thời gian:
ĐO 1 mất **157,7 phút** cho bốn lượt; lượt này **ước lượng cùng bậc**, và
thời gian chạy đã đo được là không phải hằng số (46,1 so với 36,1 phút cho
cùng cấu hình ở hai ngày khác nhau).


---

## ĐO 4 — kéo cache giá về 2018

**Đã tra trùng:** (bổ sung 14/09/2026) **BƯỚC 50** (ĐO 3) đo cùng bốn dòng trên cache mặc định. KHÔNG trùng vì ĐO 4 đổi đúng **một** thứ — cache kéo về 2018, tức cỡ mẫu — và giữ nguyên mọi tham số khác.

> **Dụng cụ đọc:** `tools/do1_chi_phi_thuc_thi.py`, chạy với biến môi
> trường `VIBE_CACHE_DIR` trỏ vào cache 2018.

> **Khai ngày 10/09/2026, TRƯỚC khi kéo một mã nào.** Phép đo này đổi
> **dữ liệu** mà mọi con số walk-forward đã công bố được tính trên đó, nên
> tiêu chí của nó nặng hơn ĐO 3 chứ không nhẹ hơn.

### Điều kiện tiên quyết — ĐÃ ĐO, và nó thoả

`CLAUDE.md` ghi điều kiện xem lại agent cơ bản: *"cache giá lùi được về
2018 (19 kỳ → ~30)"*. Câu ấy viết **23/08/2026** và nằm im 18 ngày mà không
ai hỏi nó có thoả được không. Đo 10/09/2026:

```
extend_history.py --check : ro bat dau 2021-10 · nhieu phien nhat 1.217 (DIG)
hoi thang vnstock (FPT)   : 2.271 nen · som nhat 2017-08-07
```

**Nguồn CÓ dữ liệu 2018. Cache thiếu, không phải nguồn không có.**

### Điều bất ngờ, và nó đổi hẳn giá trị của phép đo

```python
truoc = ngay < str(moc)[:10]
return df[truoc], df[~truoc]      # (OOS, IS)
```

**Mọi phiên TRƯỚC mốc là OOS.** Đây là bất biến 8 — vùng kiểm định nằm ở
QUÁ KHỨ, vì hàng trăm vòng tối ưu đã chạy trên cache kéo tới hôm nay nên
giai đoạn gần nhất là giai đoạn đã bị nhìn nhiều nhất.

Hệ quả: dữ liệu kéo về **đổ TRỌN vào vùng ngoài mẫu**. Và nó chưa thể đã
bị nhìn theo nghĩa mạnh nhất — nó **không nằm trong cache** khi các vòng
tối ưu ấy chạy.

Hiện OOS là **25.219/80.939 phiên = 31,2%**, trên **33/71 mã** có vùng OOS
đủ dài. Kéo thêm ~3,5 năm là phần tăng cỡ mẫu ngoài mẫu **lớn nhất còn
lại** — mà cỡ mẫu chính là ràng buộc siết nhất của dự án: alpha cần
**22.601 lệnh** để loại được số 0, OOS hiện có ~500.

Đây là lý do thật để chạy ĐO 4, và nó lớn hơn lý do ban đầu (mở khoá BCTC).

### Đúng MỘT biến đổi

Kéo cache. Không đổi mã, không đổi ngưỡng, không đổi `stride`,
`min_history`, `che_do_hoc`, không đổi mặc định nào.

`docs/moc_du_lieu_sach.json` **KHÔNG được sửa**. Mốc là ảnh chụp *"dữ liệu
nào đã tồn tại khi các vòng tối ưu chạy"* — sửa nó là sửa định nghĩa của
vùng kiểm định sau khi đã biết mình muốn gì.

### BỐN phép kiểm dụng cụ, theo THỨ TỰ BẮT BUỘC

**Không đọc bất kỳ con số nào cho tới khi cả bốn qua.**

**1. Sao lưu trước khi kéo.** `backtest/cache/` **đã gitignore** nên không
có lưới an toàn nào từ git. Chép nguyên thư mục ra ngoài repo trước khi
chạy. Không sao lưu thì không kéo.

**2. Vùng CHỒNG LẤN phải giống HỆT từng dòng.** Đây là rủi ro kỹ thuật số
một: một số nguồn trả hệ số điều chỉnh giá KHÁC nhau khi đổi khoảng ngày
yêu cầu. Nếu các dòng 2021-10 → nay đổi sau khi kéo, thì **mọi con số cũ
mất tính tái lập VÀ dữ liệu mới bị nhiễm** cùng lúc.

So từng dòng, từng mã, vùng chồng lấn, trước và sau. **Lệch một dòng nào
là DỪNG** — không phải "sai số nhỏ", mà là dừng.

**3. Kéo phải THUẦN CỘNG THÊM ở phía trái.** Số dòng của vùng chồng lấn
không đổi; chỉ có dòng mới xuất hiện trước mốc cũ.

**4. Chạy lại ĐO 3 trên cache đã kéo, LỌC về đúng khoảng cũ** → phải ra
lại **đúng từng chữ số** bảng ĐO 3. Đây là phép kiểm đầu-cuối; ba phép trên
kiểm dữ liệu, phép này kiểm cả đường ống.

### Đại lượng chính

| # | đại lượng | đọc thế nào |
|---|---|---|
| 1 | **số kỳ BCTC dùng được** (nay 19) | đếm lại, **đừng giả định** ra ~30. Không tăng tới ≥28 thì điều kiện xem lại KHÔNG thoả — dừng, đừng đo IC. |
| 2 | **số mã có vùng OOS** (nay 33/71) và **số phiên OOS** (nay 25.219) | tăng bao nhiêu |
| 3 | **alpha khớp từng lệnh + KTC** trên OOS mở rộng | xem ba kết cục dưới |
| 4 | **IC các chỉ số cơ bản sau Bonferroni** | chỉ đọc khi đại lượng 1 thoả |

### Thiên lệch sống sót — phân tích thẳng, khai TRƯỚC

Rổ là **ảnh chụp hôm nay**. Kéo về 2018 nghĩa là đo giai đoạn 2018–2021 của
những mã **hôm nay còn trong rổ**, tức những mã đã thắng. Mã đã huỷ niêm
yết hay rớt khỏi rổ không có mặt. `NGUYEN-TAC-DO-LUONG.md` đã ghi:
*"chưa xử lý — mọi kết quả vẫn lạc quan hơn thực tế"*. Kéo càng xa, thiên
lệch càng lớn.

**Nhưng nó KHÔNG tác động đều lên mọi đại lượng, và chỗ khác nhau mới là
chỗ đáng đọc:**

| đại lượng | thiên lệch tác động thế nào |
|---|---|
| kỳ vọng mỗi lệnh · lợi nhuận cộng dồn · win rate | **đẹp lên trực tiếp.** Đừng đọc chúng như bằng chứng về gì cả. |
| **alpha khớp từng lệnh** | rổ chuẩn **LÀ chính rổ ấy** — mỗi lệnh so với cầm đều cả rổ trong đúng khoảng nó nắm. Thiên lệch nâng **cả hai vế**, nên nó **phần lớn triệt tiêu ở bậc nhất**. |

**Phần không triệt tiêu, và chưa ai đo:** chiến lược chỉ ở trong thị trường
một phần thời gian, còn rổ chuẩn thì nắm suốt khoảng so sánh. Nếu thiên
lệch nâng lợi nhuận **đều theo thời gian**, vế nắm-suốt hưởng nhiều hơn và
alpha **xấu đi**, không đẹp lên. Nếu nó dồn vào vài cú bứt phá mà chiến
lược tình cờ bắt được, alpha đẹp lên.

**Không đoán chiều.** Ghi ra ở đây để khi thấy số thì đã có sẵn hai lời
giải thích cạnh tranh, thay vì chọn lời giải thích hợp ý sau khi nhìn.

### Ba kết cục, khai trước

| kết cục | đọc thế nào |
|---|---|
| alpha **xấu đi hoặc đứng yên**, KTC hẹp lại vì nhiều lệnh hơn | phù hợp dự kiến. Đây là kết cục **đáng tin nhất**: cỡ mẫu tăng mà kết luận không đổi thì kết luận mạnh lên. |
| alpha **đẹp lên nhưng vẫn chứa 0** | cỡ mẫu tăng, kết luận vẫn là "không phân biệt được với rổ chuẩn". Ghi, đừng mừng. |
| alpha **đẹp lên và LOẠI được số 0 theo chiều dương** | **quy tắc số 1 ở mức mạnh nhất.** KHÔNG ghi vào tài liệu, KHÔNG công bố. Đây sẽ là con số đẹp thứ sáu của dự án, và bốn con số trước đều có một cơ chế giải thích được — ở đây cơ chế ấy **đã có tên trước khi chạy**: thiên lệch sống sót trên một rổ ảnh-chụp-hôm-nay kéo về 2018. Phải loại nó trước, bằng một rổ có mã đã rớt, hoặc không kết luận. |

### Việc KHÔNG được làm trong lượt này

- **Không sửa `docs/moc_du_lieu_sach.json`.**
- **Không đổi ngưỡng, tham số, hay mặc định nào** — ĐO 3 vừa ghim chúng.
- **Không kéo một phần rổ rồi so với phần chưa kéo.** Hai nửa rổ khác
  khoảng dữ liệu thì không so được, và cái lệch sẽ bị đọc thành tín hiệu.
- **Không chạy khi ĐO 3 chưa đọc xong.** Kéo cache trước khi có bảng ĐO 3
  làm bảng ấy khác ĐO 1 vì hai lý do cùng lúc.

### Ước lượng thời gian — nói rõ là ƯỚC LƯỢNG

**Chưa đo.** Chưa ai chạy `extend_history.py` kéo 71 mã về 2018 nên không
có con số. Việc đầu tiên của lượt chạy là kéo **một mã** và bấm giờ, rồi
mới nhân lên — và nói ra rằng phép nhân ấy là ước lượng.

Hạn mức đã biết: 300 req/phút ở hạng silver tại máy, 60 ở gói miễn phí.


---

## ĐO 4 — BẢN BỔ SUNG, khai 11/09/2026 TRƯỚC lượt chạy

**Đã tra trùng:** (bổ sung 14/09/2026) cùng mạch với mục ĐO 4 ở trên — **BƯỚC 50 · BƯỚC 52**. Bản bổ sung chỉ thêm điều khoản đọc cho đúng phép đo ấy, không mở câu hỏi mới.

> Bản ký 10/09 vẫn đứng. Mục này **sửa hai phép kiểm dụng cụ** và nói rõ
> vì sao. Không mục nào ở đây được viết sau khi nhìn một con số kết quả —
> những con số có mặt dưới đây đều là phép đo về **dữ liệu**, chạy xong
> trước khi bất kỳ lượt walk-forward nào bắt đầu.

### Vì sao phải sửa: phép kiểm 2 KHÔNG THỂ ĐỎ

Bản ký viết: *"so từng dòng vùng chồng lấn, TRƯỚC và SAU khi kéo; lệch
một dòng là DỪNG"*.

Nhưng `backtest/data.extend_history()` hợp nhất bằng

```python
merged.drop_duplicates(subset="time", keep="first")
```

với cache đứng **trước** trong `concat` — tức **dòng cũ luôn thắng**. So
trước-với-sau thì hai bên **luôn bằng nhau**, bất kể nguồn trả về gì.
Phép kiểm ấy không có đầu vào nào làm nó đỏ.

Rủi ro nó sinh ra để bắt thì **có thật**. Đo thẳng bản fetch thô ngày
11/09/2026, trước khi hợp nhất:

| mã | chồng lấn | dòng `close` lệch | tỷ lệ fetch/cache |
|---|---|---|---|
| VNM | 1.217 | **1.172** | TB 1,0024 · min **0,9887** |
| VCB | 1.160 | 381 | TB 1,0012 · min **0,9882** |
| FPT | 1.217 | 834 | TB 1,0002 · min 0,9958 |
| ANV | 1.201 | 82 | TB 0,9993 · min 0,9943 |

Lệch có **cấu trúc theo năm**, không phải nhiễu, và không phải làm tròn —
giả thuyết ấy đã bị loại: cả hai bên đều 2 chữ số, và làm tròn bản fetch
về 1 chữ số làm lệch **nhiều hơn**. Biên độ tới **−1,2%**, đúng cỡ một
lần điều chỉnh cổ tức.

**Đây là lỗi 31**, và nó lớn hơn một phép kiểm hỏng: bốn phép kiểm đã ký
chứa một **mâu thuẫn nội tại** mà chỉ phép đo mới lộ ra —

> không thể cùng lúc có *"vùng chồng lấn không đổi"* (phép kiểm 2–3) và
> *"một hệ số điều chỉnh đồng nhất trên cả chuỗi"*.

Giữ dòng cũ thì có vết sẹo ở chỗ nối. Lấy dòng mới thì mọi số đã công bố
mất tính tái lập.

### Người dùng chốt 11/09/2026: tách làm hai cache

```
backtest/cache/        nguyen ven, dong bang — BAN NEO tai lap cho
                       moi so DO 1 / DO 2 / DO 3 da cong bo
backtest/cache_2018/   keo tron khoang trong MOT luot -> toan chuoi
                       MOT he so dieu chinh, khong co cho noi
```

Bản sao đã kiểm băm của cache neo nằm ngoài repo:
`.gemini/antigravity/scratch/vibe_cache_goc_20260911` (125 file, băm gộp
khớp với bản trong repo tại thời điểm chép).

Cơ chế trỏ: biến môi trường `VIBE_CACHE_DIR`, đọc lúc import — vì
`tools/do1_chi_phi_thuc_thi.py` chạy mỗi lượt trong một **tiến trình
riêng**, mà biến toàn cục không đi theo sang tiến trình con.

**Không đặt biến thì đường dẫn y hệt trước, tới từng ký tự.** Đó là một
mệnh đề, nên nó có phép kiểm đứng sau:
`tests/test_cache_tro_duoc.py`, 5 phép kiểm, đục thử 5/5 đỏ. Trong đó
một phép kiểm cố ý chạy ở **tiến trình con** — reload trong tiến trình
cha sẽ xanh trong khi tiến trình con vẫn đọc cache cũ, và đó đúng là cái
bẫy phép kiểm này phải tránh.

### Phép kiểm dụng cụ — BẢN ĐANG DÙNG

Phép kiểm 1 (sao lưu) **giữ nguyên** và đã làm xong.

**2. (THAY) Cache mới phải PHỦ TRỌN cache cũ về mặt NGÀY.** Không được
mất một mã nào, không được mất một phiên nào ở phía phải. Đây là phép
kiểm CÓ THỂ ĐỎ — khác bản cũ.

> Đã chạy: **0 mã thiếu · 0 phiên mất** trên 125/125 mã.

**3. (THAY) Không hợp nhất, nên không có vùng chồng lấn để so.** Thay
vào đó đòi **tính đồng nhất của NGUỒN**: mọi mã phải được trả lời bởi
cùng một nguồn, vì hai nguồn là hai hệ số.

> Đã chạy: **123 mã `kbs`, 2 mã `vci` — HT1 và TCH.** Không đạt tuyệt
> đối. Hai mã ấy được **khai ra ở đây trước khi chạy**, và mọi kết luận
> phải chịu được việc bỏ chúng ra.

**4. (THAY) Không thể đòi "ra lại đúng từng chữ số" bảng ĐO 3.** Giá
vùng trong mẫu cũng đổi, nên phép kiểm ấy mất nghĩa. Thay bằng:

> Chạy lại **trọn vẹn** ĐO 3 trên cache mới, cùng mã, cùng tham số, cùng
> dụng cụ. Kết quả là một bảng ĐO 3 **thứ hai**, đọc như một phép đo độc
> lập trên nền dữ liệu rộng hơn — **không** phải một phép tái lập.

### Dự đoán phải nói TRƯỚC: ngưỡng có thể đổi

Giá vùng **trong mẫu** cũng đổi (tới 1,2%), mà ngưỡng do luật IS chọn
trên chính vùng ấy. Nên **luật có thể chọn ra một số khác 62/45**.

ĐO 3 đã cho thấy đúng chuyện này: đổi độ trễ khớp làm ngưỡng theo-ngày
nhảy 50 → 45. Đó là **lỗi 21**, và đây là trục thứ tư nó xuất hiện.

**Cách đọc, khai trước:**

| ngưỡng ĐO 4 chọn | đọc thế nào |
|---|---|
| **trùng** 62/45 | so được với ĐO 3 theo từng dòng. Khác biệt quy về đúng một vế: dữ liệu. |
| **khác** 62/45 | dòng đó **KHÔNG so được** với ĐO 3. Ghi ra, **không ép so** — y như dòng theo-ngày của ĐO 3. |

### Hai điều KHAI TRƯỚC vì chúng làm kết quả kém sạch

1. **Nguồn không đồng nhất:** HT1 và TCH trả lời bởi `vci`, 123 mã còn
   lại bởi `kbs`. 2/125.
2. **Trần 8 năm có thật, kể cả ở hạng silver.** `kiem_goi()` trả
   `KHỚP · silver · 300 req/phút · còn hạn 22/11/2026`, vậy mà 112/125 mã
   bắt đầu đúng **2018-09-13** — đúng 8 năm tính ngược từ ngày kéo.
   *"Về 2018"* đạt **2018-09**, không phải 2018-01. Và cửa sổ ấy **lùi
   dần mỗi ngày**, nên lượt kéo sau sẽ không ra lại đúng khoảng này.

### Nến ĐANG DỞ — hai chỗ, cả hai đã xử lý trước lượt chạy

**Trong cache MỚI:** lượt kéo chạy lúc 10:14 giờ VN, thị trường đóng cửa
15:00, nên dòng 2026-09-11 là nến nội phiên. **Đã bỏ 123 dòng**, thuần
trừ đi. Dòng cuối nay là 2026-09-10.

Căn cứ là **lịch**, không phải tỷ lệ khối lượng: phiên chưa đóng thì nến
chưa xong. Tỷ lệ khối lượng (trung vị 30%) chỉ là bằng chứng phụ.

**Trong cache CŨ:** 72 file kết thúc bằng nến dở của phiên 2026-09-03 —
trung vị **16%** khối lượng, không file nào bình thường.

```
ma    cache CU        cache MOI       gap
FPT      806.100      4.098.200      5,08 lan
VNM      531.500      3.947.400      7,43 lan
VCB    1.311.300      8.465.900      6,46 lan
LPB      172.800      3.233.600     18,71 lan
```

**Cache cũ KHÔNG được sửa.** Sửa nó là phá mất chính thứ khiến nó có giá
trị — vai trò bản neo tái lập. Lỗi ấy đã tự khỏi ở cache mới, nơi phiên
2026-09-03 được kéo từ một phiên đã đóng.

> Hệ quả phải nhớ khi đọc bảng ĐO 3 cũ: nó được tính với 72 mã mang một
> nến cuối thiếu khối lượng, nằm ở rìa phải, tức vùng TRONG mẫu. Ảnh
> hưởng nhỏ nhưng **khác 0**, và chưa ai đo nó lớn bao nhiêu.

### Ước lượng thời gian — và nói rõ nó là ƯỚC LƯỢNG

ĐO 3 chạy **134,1 phút** trên cache cũ. Cách suy ra con số mới:

```
vung IS  : KHONG doi (cung khoang ngay) -> vong do 7 nguong khong doi
vung OOS : 25.219 -> 147.464 phien (gap ~5,8 lan), nhung OOS chi chay
           MOT luot con IS chay BAY luot
=> phan viec tang khoang 29%  ->  170-180 phut
```

**Đây là ước lượng từ một mô hình, không phải phép đo.** Và ĐO 1 đã cho
thấy cùng một cấu hình chạy lệch **27%** theo tải máy (46,1 so với 36,1
phút), nên con số thật phải được bấm giờ, không được suy.

### Ba kết cục — GIỮ NGUYÊN bản ký 10/09

Không sửa một chữ. Đặc biệt vế thứ ba: alpha đẹp lên **và** loại được số
0 theo chiều dương thì **KHÔNG ghi vào tài liệu, KHÔNG công bố** — thiên
lệch sống sót đã có tên từ trước khi chạy, và kéo càng xa thì nó càng
lớn. Kéo về 2018 là kéo xa nhất từ trước tới nay.


---

## ĐO 5 — chênh 385/376: MÃ hay CACHE? (khai 12/09/2026, trước lượt chạy)

**Không khai được là đã tra vì:** lượt làm ngày 12/09 **KHÔNG tra**, và nó hoá ra **TRÙNG BƯỚC 25** — cùng phép so, cùng kết quả 376/376, cùng phương pháp worktree. Mất 88,8 phút. Đó là lỗi 41. Ghi nguyên trạng thay vì khai bù một lời khai chưa từng tồn tại.

> **Không có dụng cụ vì:** bản đọc chạy một lần rồi nằm lại ở thư mục
> tạm, và hai worktree chứa `wf_oos.db` đã bị gỡ ngay sau lượt chạy —
> nên **con số của mục này không tái lập được** nếu không chạy lại cả
> 88,8 phút. Ghi ra thay vì để người sau tưởng có lệnh.
>
> Việc ấy ít hại hơn vẻ ngoài của nó: **ĐO 5 là bản trùng** của
> `docs/STATE.md` BƯỚC 25 (04/09/2026), nơi cùng phép so đã chạy và
> cùng cho 376/376. Xem BƯỚC 57.

### Câu hỏi, treo từ 04/09/2026

`CLAUDE.md` bản 28/08 ghi **385 lệnh** OOS; lượt chạy ngày 04/09 ở commit
`d777480` ra **376**. Alpha (−0,927 so −0,932) và kỳ vọng (−0,291 so −0,293)
khớp tới **ba chữ số**.

Đó mới là chỗ lạ: nếu chín lệnh thật sự khác nhau thì kỳ vọng đã phải dịch
nhiều hơn thế. Một trong hai con số đang nói về thứ khác với thứ nó nhận.

### Ba cơ chế ĐÃ BỊ LOẠI trước khi chạy (12/09, đọc `git log`, không chạy gì)

| cơ chế | phán quyết |
|---|---|
| `dong_so_sach` xoá lệnh `PENDING` mồ côi | **BÁC** — có từ `25523f5`/`0cce9a5` (26/08), trước **cả hai** lượt |
| `bo_qua`: lệnh không ghép được cặp ngày rổ chuẩn | **BÁC** — đếm từ `d0ea188` (20/08), trước cả hai lượt |
| số lệnh và alpha đếm trên hai dân số khác nhau | **BÁC** — `alpha_so_lenh` không hề được in cho tới `feb760d` (09/09, lỗi 20), nên nó áp cho **CẢ HAI** con số như nhau |

Loại ba cơ chế bằng cách đọc lịch sử là rẻ. Phần còn lại thì không.

### Hai lượt, đúng MỘT biến đổi

| lượt | mã nguồn | vì sao chọn commit này |
|---|---|---|
| **A** | `79a8d32` (28/08 10:57) | chính commit công bố con số **385** |
| **B** | `d777480` (31/08 14:56) | chính commit lượt 04/09 chạy, ra **376** |

Mọi thứ khác giữ **y hệt** giữa hai lượt:

- cùng `backtest/cache/` hôm nay — 125 file, 2021-10-14 → 2026-09-03
- cùng `sl_pattern_memory.json` (chép vào cả hai worktree)
- cùng máy, cùng `.venv`, chạy **tuần tự**, mỗi lượt một tiến trình riêng
- `docs/moc_du_lieu_sach.json` — **đã kiểm bằng `diff`: giống hệt** ở hai commit
- mặc định cả hai: `stride=2` · `min_history=60` · `che_do_hoc=co_san` ·
  chế độ **theo mã** · `MO_PHONG_TRUOT_GIA = True` (kiểm bằng `--help` cho
  ba cái đầu và `git show <commit>:paper_trading.py` cho cái cuối)

### Đại lượng chính

**Số lệnh OOS** ở chế độ theo-mã.

Kèm theo, và bắt buộc: **tập lệnh** (mã · ngày vào · ngày ra) đọc thẳng từ
`wf_oos.db` mà mỗi lượt để lại — để **diff**, chứ không chỉ đếm. Một con số
bằng nhau do hai tập khác nhau bù trừ là thứ phép đếm không thấy.

### Phép kiểm dụng cụ — ĐỌC TRƯỚC SỐ LỆNH

**Ngưỡng KHÔNG ghim được** ở cả hai commit: không commit nào có cờ
`--nguong`, luật tự chọn trên IS. Nên trước khi đọc bất cứ con số nào:

```
hai luot chon CUNG mot nguong   ->  phep so DOC DUOC
hai luot chon KHAC nguong       ->  KHONG EP SO. Bao ra va dung.
```

Khác ngưỡng thì khác biệt quan sát được gồm **cả ngưỡng lẫn mã**, không quy
được cho vế nào — đúng **lỗi 21**, thứ đã làm hỏng một nửa bảng ĐO 1.

### Ba kết cục, khai TRƯỚC

```
A == B            ->  MA KHONG PHAI NGUYEN NHAN.
                      Ket luan la "khong phai ma", KHONG phai "la cache".

|A - B| == 9      ->  MA LA NGUYEN NHAN, va diff hai tap lenh goi ten
                      dung chin lenh ay. Doc co che tu chinh chin lenh do.

khac 0 va khac 9  ->  MA gop MOT PHAN. Phan con lai CHUA QUY DUOC.
                      Ghi thang nhu vay, khong lap bang mot lap luan.
```

### CACHE ĐÃ ĐỔI TRONG CỬA SỔ — đo được, không phải phỏng đoán

Bản đầu của mục này viết *"cache 28/08 không còn tồn tại vì chưa bản nào
được lưu lại"*, nghe như một sơ sót. **Sai, và người dùng sửa lại ngay:**
nội dung ấy bị **ghi đè có chủ đích** bởi một lượt kéo đã quyết.

Dấu vết trên đĩa, đọc bằng `ls -l --time-style` chứ không nhớ:

```
mtime backtest/cache/*.csv      2 file   2026-08-06
                               51 file   2026-08-08
                               72 file   2026-09-03  09:40-09:41
backtest/cache/VNINDEX.csv               2026-09-03  09:45
```

**Đúng 72 file** — chính 72 mã mang nến dở phiên 2026-09-03 đã truy ngày
11/09 (BƯỚC 53). Lượt kéo ấy nằm **giữa** hai lượt 385 (28/08) và 376
(04/09).

Nên vế "cache" không còn là một khả năng mơ hồ. Nó là **một sự kiện có
ngày, có giờ, có số file, và có một quyết định đứng sau**.

### Một đầu vào thứ BA, phát hiện khi soát thiết kế

`consider_entry` gọi **`is_vni_bullish(signal_date)`** (`paper_trading.py`,
có ở CẢ HAI commit). Backtest vì thế đọc `backtest/cache/VNINDEX.csv` —
file cũng bị ghi lại ngày 03/09, lúc 09:45.

Và `15f5794` (03/09) ghi thẳng rằng trước đó **VNINDEX đứng ở 20/08** và
`status()` báo *trễ 7 phiên · cổng TẮT*. Tức bộ lọc thị trường có thể đã ở
hai trạng thái khác nhau giữa hai lượt.

Thiết kế hai worktree **khống chế được** đầu vào này — cả A lẫn B đều đọc
`VNINDEX.csv` hôm nay. Đó chính là điều làm phép so cô lập được MÃ. Nhưng
nó cũng nghĩa là phép so này **không tái dựng** trạng thái VNINDEX của
28/08, và điều đó phải được nhớ khi đọc kết quả.

### Hệ quả cho ba kết cục — siết lại, khai TRƯỚC

Kết cục `A == B` nay đọc được **mạnh hơn** bản đầu: mã không phải nguyên
nhân, và thứ còn lại trong cửa sổ là **lượt kéo 03/09** (72 file giá +
VNINDEX). Vẫn **không** được gọi đó là bằng chứng — phép đo này không chạm
tới nội dung cache cũ, thứ đã bị ghi đè. Nó là **giả thuyết còn lại duy
nhất được nêu tên**, khác hẳn *"chắc là cache"*.

Một suy luận hỗ trợ, ghi **trước** để không bịa ra sau khi thấy số:
`chia_vung` trả `df[ngày < mốc]` làm OOS, nên dữ liệu thêm ở **rìa phải**
không đổi một phiên OOS nào. Lượt kéo 03/09 chỉ chạm được OOS nếu nó **ghi
lại cả hàng lịch sử** (hệ số điều chỉnh đổi — đúng thứ ĐO 4 đo được giữa
hai nguồn, tới −1,2%), chứ không phải chỉ nối thêm vào đuôi. **Chưa ai đo
điều đó**, và nó không đo được sau khi bản cũ đã bị ghi đè.

### Điều KHÔNG được làm sau khi thấy số

Đổi ba kết cục · đổi cấu hình rồi chạy lại cho tới khi ra 9 · bỏ phép kiểm
ngưỡng · hay dựng một cơ chế mới vừa khít con số vừa thấy rồi gọi nó là kết
luận. Ba cơ chế ở bảng trên bị loại **trước** khi chạy, đúng để chuyện đó
không xảy ra.

### Ước lượng thời gian — nói rõ nó là ƯỚC LƯỢNG

ĐO 1 lượt 1, cùng `stride`, cùng rổ: **36,1 phút**. Cùng cấu hình ấy chạy
hôm 08/09: **46,1 phút** — lệch 27% theo tải máy. Hai lượt ước **70–95
phút**. Đây là ước lượng, không phải phép đo.


---

## ĐO 5b — một lượt kéo có GHI LẠI hàng lịch sử không? (khai 12/09/2026)

**Đã tra trùng:** (bổ sung 14/09/2026) nhánh con của ĐO 5, xem **BƯỚC 55**. Nó **không chạy được** (nhóm chứng rỗng theo cấu tạo), nên không có phép đo nào để trùng — và đó cũng là lý do nó không có dụng cụ.

> **Không có dụng cụ vì:** phép đo này **không chạy được** — nhóm chứng
> rỗng theo cấu tạo (53 file chưa bị lượt 03/09 chạm đều nằm NGOÀI rổ
> đo 71 mã). Một dụng cụ cho một thiết kế không chạy được là dụng cụ
> cho một phép đo không tồn tại. Xem BƯỚC 55 và lỗi 39.

> **Khai lúc lượt A của ĐO 5 đang chạy, TRƯỚC khi thấy một con số nào của
> A hay B.** Viết sớm có chủ đích: nếu chờ tới lúc biết `A == B` rồi mới
> khai thì bảng đọc này ra đời sau khi đã biết mình cần nó nói gì.

### Câu hỏi, và vì sao nó quyết định cách đọc ĐO 5

`chia_vung` trả `df[ngày < mốc]` làm OOS. Nên một lượt kéo **chỉ nối thêm
vào đuôi** thì không thể đổi một phiên OOS nào. Nó chỉ chạm được OOS nếu nó
**ghi lại cả hàng lịch sử** — mà điều đó xảy ra được: hệ số điều chỉnh của
nguồn có thể đổi, và ĐO 4 đã đo chênh tới **−1,2%** giữa hai nguồn.

Chưa ai đo việc này. Nó không đo được trên cache 28/08 (đã bị ghi đè), nhưng
**đo được trên một thí nghiệm tự nhiên còn nguyên trên đĩa.**

### Thí nghiệm tự nhiên — hai nhóm, có nhóm chứng

`backtest/cache/` mang hai thế hệ, phân biệt bằng `mtime`:

```
53 file   keo 06-08/08/2026     <- NHOM CHUNG: chua bi luot 03/09 cham
72 file   keo 03/09/2026 09:40  <- NHOM THU
```

`backtest/cache_2018/` là một lượt kéo **thứ ba**, ngày 11/09, và nó phủ
cùng khoảng thời gian. Nó đóng vai **thước chung** cho cả hai nhóm.

### Đại lượng

Với mỗi mã có mặt ở **cả hai** thư mục và có vùng OOS không rỗng: so `close`
trên các ngày chung **nằm trước mốc của chính mã đó** (tức trong vùng OOS).

```
ty le      = cache_2018.close / cache.close
dai luong  = trung vi |ty le - 1| cua ma do
```

Rồi gộp theo nhóm và đọc **trung vị của trung vị**, kèm số mã mỗi nhóm.

### Bốn cách đọc, khai TRƯỚC

```
1. CA HAI nhom ~ 0        ->  luot keo KHONG ghi lai hang lich su khac di.
   (trung vi < 0,001)         Luot 03/09 khong doi duoc gia OOS. Ve "cache
                              doi gia OOS" bi LOAI. Ve "cache doi qua
                              VNINDEX" van con nguyen.

2. nhom 08/08 LECH RO,    ->  he so dieu chinh DOI theo thoi diem keo, va
   nhom 03/09 ~ 0             ban 03/09 khop ban 11/09. Luot keo CO ghi lai
                              lich su -> luot 03/09 DOI DUOC gia OOS cua 72
                              ma. Cache la co che SONG.

3. HAI nhom lech NHU NHAU ->  khac biet den tu NGUON chu khong tu thoi
                              diem. Phep so KHONG doc duoc ve thoi diem keo.
                              Noi thang, khong ep.

4. nhom 03/09 lech ma     ->  NGUOC du kien. Phai truy, khong duoc lap.
   nhom 08/08 khong
```

### Giới hạn phải nêu TRƯỚC, và nó thật

**Không lượt kéo nào trước 11/09 ghi lại NGUỒN đã trả lời.** Đó đúng là lỗ
hổng `fetch_one(nguon=...)` vá ngày 11/09 (BƯỚC 53). Nên với một mã bất kỳ,
tôi **không kiểm được** lượt 08/08 hay 03/09 lấy từ `kbs` hay đã rơi xuống
`tcbs`/`vci`.

Hệ quả: một mã lệch có thể lệch vì **nguồn**, không vì **thời điểm**. Gộp
nhiều mã làm nhẹ chuyện đó nhưng **không khử được nó**. Vì thế cách đọc số
3 tồn tại, và vì thế kết quả dương ở đây là **gợi ý**, không phải quan hệ
nhân quả.

Loại trừ khai trước: **HT1 và TCH** — đã đo ngày 11/09 rằng `cache_2018` lấy
hai mã ấy từ `vci` trong khi 123 mã còn lại từ `kbs`. Giữ chúng lại là cố ý
trộn nguồn vào phép so.

### Điều KHÔNG được làm sau khi thấy số

Đổi bốn cách đọc · đổi ngưỡng 0,001 · bỏ nhóm chứng · hay gộp cách đọc 3
vào cách đọc 1 vì cả hai đều "không thấy hiệu ứng thời điểm". Cách đọc 1 nói
*phép đo chạy và không thấy gì*; cách đọc 3 nói *phép đo không chạy được*.
Hai chuyện khác nhau.


---

## ĐO 6 — khoảng cách chi phí thực thi IS/OOS: THANH KHOẢN hay GIÁ VÀO?

**Đã tra trùng:** (bổ sung 14/09/2026) khoảng cách IS/OOS được **nêu** ở **BƯỚC 50** và nhắc lại ở **BƯỚC 52**, nhưng không mục nào **đo** nó — cả hai đều ghi thẳng *"chưa ai đo"*. ĐO 6 là lần đầu.

> **Dụng cụ đọc:** `tools/do6_tach_chi_phi.py` — chép vào repo ngày
> 12/09/2026 (BƯỚC 59) sau khi phát hiện bản đầu nằm ở thư mục tạm.

*(khai 12/09/2026, trước lượt chạy đầu tiên)*

### Việc treo cuối cùng không bị chặn theo ngày

ĐO 3 (10/09) đo sạch, cùng lượt chạy, cùng ngưỡng 62:

```
trong mau (nguong 62)  : 0,39 diem moi lenh
ngoai mau (1 vs 3)     : 0,63 diem moi lenh     lon hon ~62%
```

Giả thuyết *"0,43 đo ở bản mã cũ"* đã bị loại — cả hai con số đến từ cùng
một lượt. Còn **hai** khả năng, và chưa ai đo:

1. **vùng OOS thanh khoản mỏng hơn** → tác động thị trường lớn hơn
2. **tập lệnh khác nên trung vị giá vào khác** → bước giá 50đ chiếm tỷ lệ
   phần trăm lớn hơn

### Vì sao hai giả thuyết ấy TÁCH ĐƯỢC

`truot_gia.truot_gia()` **đã trả sẵn bảng tách khoản** — không phải một con
số trần trụi:

```python
"phan_chenh_lech": min(tick, thuc_te)   # BUOC GIA   -> gia thuyet 2
"phan_tac_dong":   bien_do * sqrt(ty_trong)  # TAC DONG -> gia thuyet 1
"ty_trong_kl":     khoi_luong_lenh / khoi_luong_nen
```

Hai giả thuyết ứng với **hai trường khác nhau của cùng một hàm**. Không cần
dựng mô hình mới; chỉ cần gọi hàm ấy trên hai dân số lệnh và đọc hai cột.

### Một lượt chạy, hai vùng, KHÁC ĐÚNG MỘT THỨ

`walkforward.py` ở `HEAD`, mặc định (theo mã · `stride=2` · `min_history=60`
· `che_do_hoc=co_san` · `do_tre_khop=1`), trên `backtest/cache/` — tức đúng
cấu hình ĐO 3.

Một lượt sinh ra cả hai dân số cần so:

```
wf_is_62.db   lenh TRONG MAU  o nguong 62
wf_oos.db     lenh NGOAI MAU  o nguong luat tu chon
```

Cùng mã, cùng cache, cùng bộ nhớ, cùng tiến trình. **Khác đúng một thứ:
vùng.**

### PHÉP KIỂM DỤNG CỤ — đọc TRƯỚC mọi con số khác

```
luat chon lai nguong 62  ->  IS(62) va OOS(62) so duoc. Doc tiep.
luat chon nguong KHAC    ->  KHONG EP SO. Bao ra va dung.
```

Khác ngưỡng thì hai dân số khác nhau ở **cả vùng lẫn độ chọn lọc** — đúng
lỗi 21, thứ đã làm hỏng một nửa bảng ĐO 1.

### Đại lượng

Với **mỗi lệnh** ở mỗi vùng, gọi `truot_gia()` hai lần — chiều **MUA** trên
nến vào, chiều **BÁN** trên nến ra — rồi đọc:

| đại lượng | đơn vị | vế nó nói về |
|---|---|---|
| `buoc_gia / gia × 100` | % | **giả thuyết 2** — giá vào thấp thì bước giá nặng hơn |
| `phan_tac_dong / gia × 100` | % | **giả thuyết 1** — thanh khoản mỏng thì tác động lớn hơn |
| `ty_trong_kl` | tỷ lệ | **giả thuyết 1**, đo thẳng |
| giá vào | đồng | trung vị, để đọc vế 2 bằng mắt |

Đọc **trung vị** mỗi vùng, và cả hai chiều cộng lại (một lệnh trả chi phí
hai lần).

### Bốn kết cục, khai TRƯỚC

Khoảng cách phải giải thích là **0,24 điểm mỗi lệnh** (0,63 − 0,39).

```
1. TAC DONG (OOS - IS) x2 giai thich >= 50% cua 0,24
   va BUOC GIA giai thich < 25%              ->  GIA THUYET 1 (thanh khoan)

2. BUOC GIA (OOS - IS) x2 giai thich >= 50%
   va TAC DONG giai thich < 25%              ->  GIA THUYET 2 (gia vao)

3. ca hai deu >= 25%                         ->  CHUA TACH DUOC. Noi thang,
                                                 khong chon ve to hon.

4. ca hai deu < 25%                          ->  chenh 0,24 den tu CHO KHAC:
                                                 lo chan, khop mot phan, vong
                                                 doi lenh — ba thu nam o
                                                 `vong_doi_lenh.py`, KHONG o
                                                 `truot_gia.py`. Do la mot
                                                 PHAT HIEN, khong phai that bai.
```

### Giới hạn phải nêu TRƯỚC

**Phép tách này chỉ phủ trượt giá, không phủ toàn bộ chi phí thực thi.**
`CLAUDE.md` liệt kê tầng hai gồm **bốn** thứ: bước giá · tác động thị trường
· lô chẵn · vòng đời lệnh. Hai thứ đầu nằm trong `truot_gia.py` và tách được
ở đây; hai thứ sau nằm trong `vong_doi_lenh.py` và **không** nằm trong bảng
tách khoản này.

Vì thế kết cục 4 là một khả năng thật, và nó phải đọc được thành *"chi phí
nằm ở hai thành phần kia"* chứ không thành *"phép đo hỏng"*.

Thứ hai: lệnh trong sổ đã khớp ở giá **đã trượt** (mặc định `HEAD` bật trượt
giá). Gọi lại `truot_gia()` trên `entry_price` là tính trượt **của một giá đã
trượt** — lệch một bước ở tầng hai. Chấp nhận được vì đại lượng đọc là **tỷ
lệ giữa hai vùng**, không phải mức tuyệt đối; nhưng nó là lý do **không**
được lấy con số ở đây đem so thẳng với 0,39 hay 0,63.

Thứ ba: **không có nhóm chứng.** Hai vùng khác nhau về thời gian, về rổ mã có
mặt, và về thiên lệch sống sót. Kết quả là **gợi ý về cơ chế**, không phải
quan hệ nhân quả — cùng câu đã ghi cho ĐO 4 và cho ô h = 63.

*(Bài học ĐO 5b, hôm nay: một thiết kế có nhóm phải ĐẾM cỡ nhóm trước khi ký.
Ở đây đã đếm — ĐO 3 cho **399 lệnh OOS** và vòng dò IS ở ngưỡng 62 cho hàng
trăm lệnh. Cả hai nhóm đều không rỗng.)*

### Điều KHÔNG được làm sau khi thấy số

Đổi bốn kết cục · đổi mốc 50%/25% · bỏ phép kiểm ngưỡng · hay chọn vế lớn
hơn khi rơi vào kết cục 3.

### Ước lượng thời gian — nói rõ nó là ƯỚC LƯỢNG

ĐO 3 lượt 1 (cùng cấu hình): **34,9 phút**. Lượt A của ĐO 5 sáng nay, cùng
cache, cùng `stride`: **34,6 phút**. Ước **30–50 phút** cho một lượt. Phần
tách khoản chạy sau, tính bằng giây.


---

## ĐO 7 — "bắt CÙNG PHIÊN" là phép đo hay là giả định? (khai 14/09/2026)

**Đã tra trùng:** (bổ sung 14/09/2026) dụng cụ đọc bảng lỗi ra đời 11/09/2026 và được rà lại ở **BƯỚC 59**. Không mục nào hỏi lại con số *"bắt CÙNG PHIÊN"* có phải một phép đo không — nó được in ra và được trích, thế thôi. ĐO 7 là lần đầu.

**Dụng cụ đọc:** `tools/doc_bang_loi.py`

### Câu hỏi

`tools/doc_bang_loi.py` in một dòng tiêu đề:

```
bat CUNG PHIEN : 31/45
```

Tôi đã **trích con số ấy trong báo cáo cuối ngày nhiều hôm liền** như một
thước cho sức khoẻ quy trình. Nhưng `docs/loi-phan-lop.json` ghi rằng
**23** trong số đó có `nguon = "suy-tu-bang"`, mà chính từ vựng của file
ấy định nghĩa `suy-tu-bang` là

> *"suy từ cột 'bắt bởi' của bảng — **KHÔNG phải phép đo**, chỉ là đọc lại
> thứ đã ghi"*.

Câu hỏi: **trong 23 dòng ấy, bao nhiêu dòng có một CƠ CHẾ nổ, và bao nhiêu
dòng chỉ là một NGƯỜI tình cờ thấy?** Hai thứ đó cho ra cùng một con số 0,
nhưng chúng không nói cùng một điều.

### Vì sao câu hỏi này quan trọng

Một cơ chế nổ (`CI đỏ`, `lượt chạy đầu tiên của chính test ấy`) **chứng
minh** lỗi không sống quá lượt chạy kế tiếp. Một người tình cờ thấy
(`tình cờ`, `trí nhớ`, `đọc lại`) **không chứng minh gì về tuổi thọ** —
lỗi có thể đã nằm đó nhiều ngày, và cái ngày ta nhìn thấy nó chỉ là ngày
ta tình cờ nhìn đúng chỗ.

Gán `song_ngay = 0` cho vế sau là **giả định**, và giả định ấy nghiêng về
phía làm quy trình trông khoẻ hơn thực tế — đúng chiều **Quy tắc số 1**.

### GIỚI HẠN CỦA CHÍNH BẢN KHAI NÀY — nêu trước, và nó thật

**Tôi đã đọc 23 cụm từ trong cột "bắt bởi" TRƯỚC khi viết bản khai này.**
Nên đây **không** phải một lượt khai mù. Tôi chưa tính bất kỳ con số tổng
nào, và luật phân loại dưới đây viết ra trước khi tính — nhưng nó được
viết bởi một người đã thấy dữ liệu thô. Ghi ra để người đọc sau trừ hao
đúng mức, thay vì tưởng đây là một lượt tiền đăng ký như ĐO 1–6.

### Luật phân loại, khai TRƯỚC khi tính

Mỗi dòng đang mang `nguon = "suy-tu-bang"` được đọc lại theo cột *"bắt
bởi"* của chính nó, và **chỉ theo cột ấy**:

| xếp vào | khi cột "bắt bởi" nói tới | vì sao |
|---|---|---|
| **`co-che`** | một lượt chạy MÁY: test, CI, cổng, đục thử, script, lượt đếm tự động, một công cụ tự dừng | máy chạy ở thời điểm xác định → 0 là một phép ĐỌC |
| **`nguoi-thay`** | một người: tình cờ, trí nhớ, đọc lại, tự đi đếm, hệ thống tự hiện ra, một lượt chạy SAU nói ngược lại | không ràng buộc thời điểm lỗi SINH RA → 0 là một GIẢ ĐỊNH |

Biên giới, khai trước để khỏi lách sau:

- *"CI đỏ"* → **`co-che`**, kể cả khi CI chạy ở ngày hôm sau: CI là một
  cơ chế chạy đều, khoảng cách tối đa là một lượt đẩy.
- *"lượt rộng xong sau, nói ngược lại"* → **`nguoi-thay`**: lượt chạy sau
  là một lượt đo MỚI, nó không nói gì về lúc lỗi ra đời.
- *"hệ thống tự hiện"* → **`nguoi-thay`**: cái hiện ra là công cụ, không
  phải lỗi; việc nối hai thứ vẫn do người làm.
- Mơ hồ, không xếp dứt khoát được → **`nguoi-thay`**. Chiều an toàn là
  chiều làm quy trình trông XẤU hơn, không phải đẹp hơn.

### Đại lượng

```
A = so dong xep vao `co-che`
B = so dong xep vao `nguoi-thay`          A + B = 23
C = trong B, bao nhieu dong DO LAI DUOC bang git
```

### Bốn kết cục, khai TRƯỚC

| # | điều kiện | đọc thế nào |
|---|---|---|
| 1 | **B = 0** | thước cũ đứng vững; "31/45" là một phép đọc, không phải giả định. Không đổi gì. |
| 2 | **0 < B ≤ 5** | thước hơi rộng hơn bằng chứng. Tách từ vựng, KHÔNG sửa con số nào cho tới khi đo được. |
| 3 | **B > 5** | **thước cũ không dùng trích dẫn được như đang trích.** Dòng tiêu đề phải tự tách hai vế, và tôi phải ghi một dòng lỗi cho việc đã trích nó nhiều ngày. |
| 4 | **A = 0** | toàn bộ 23 dòng là giả định — đọc lại toàn bộ cách phân lớp, đừng vá. |

### Điều KHÔNG được làm sau khi thấy số

- **Không** sửa `song_ngay` của một dòng `nguoi-thay` thành một con số
  đoán. Không đo được thì để `chua-do` — *"Không biết" là một câu trả
  lời, và nó không được giả dạng một câu trả lời khác.*
- **Không** dời biên giới `co-che` / `nguoi-thay` sau khi thấy A và B.
- **Không** đọc kết quả này thành *"quy trình tệ hơn ta tưởng"*. Nó chỉ
  nói **bằng chứng mỏng hơn ta tưởng**. Hai câu ấy khác nhau.


---

## ĐO 8 — số học đường vốn: cài đặt của ta so với một cài đặt ĐỘC LẬP (khai 14/09/2026)

**Đã tra trùng:** (bổ sung 14/09/2026, tức SAU khi phép đo đã chạy — lỗi 53) **BƯỚC 8** đã định lượng méo mó đòn bẩy từ 31/08/2026 (606/820 lệnh đòi vốn tài khoản không có). KHÔNG trùng: BƯỚC 8 đổi **tập lệnh** (820 → 214) bằng cách đổi thứ tự vòng lặp; ĐO 8 **giữ nguyên** tập lệnh và chỉ đổi cách mô hình hoá tài khoản.

**Dụng cụ đọc:** `tools/do8_doi_chung_duong_von.py`

### Câu hỏi

`paper_metrics.compute()` dựng đường vốn bằng **cộng dồn tuần tự theo ngày
đóng**:

```python
equity = 100.0
for t in closed sorted by exit_date:
    equity *= 1 + (net_return_pct / 100) * (size_pct / 100)
```

Hai lệnh **chồng lấn theo thời gian** vẫn được nhân nối tiếp — tức vốn của
lệnh sau hưởng lãi của lệnh trước, điều chưa từng xảy ra. Bất biến 7b gọi
đó là **đòn bẩy trá hình**, và dự án hiện chỉ **cảnh báo** bằng
`avg_capital_deployed_pct`, chưa bao giờ **định lượng** khoảng cách.

Câu hỏi: **một tài khoản tiền mặt THẬT, vốn cố định, không vay, chạy trên
ĐÚNG tập lệnh ấy, cho lợi nhuận bao nhiêu?**

### Vì sao cần một cài đặt độc lập

Dự án đã **năm lần** cho ra số đẹp vô nghĩa, và ít nhất hai lần nằm ở đúng
tầng này: `+636,11%` (đòn bẩy 2,2 lần) và đường vốn dựng theo `id` thay vì
theo thời gian (23,0% so với 30,7%). Một phép kiểm do **chính tác giả** viết
lại không bắt được lỗi của chính tác giả — đó là bài học lỗi 34 và của cả
mục *"Test KIỂM LẠI CHÍNH NÓ"* trong `CLAUDE.md`.

Nên vế đối chứng phải là **mã của người khác**: `vectorbt`, một thư viện
backtest vector hoá, 9.083 sao, mô hình danh mục có ràng buộc tiền mặt thật
(`cash_sharing`, `SizeType.TargetPercent`).

### RANH GIỚI GIẤY PHÉP — quyết trước, không bàn sau

`vectorbt` dùng **Apache-2.0 with Commons Clause** — GitHub trả
`NOASSERTION` vì nó KHÔNG phải giấy phép nguồn mở OSI. Repo này **công
khai**. Nên:

- **KHÔNG** đưa vào `requirements.txt`. CI và Streamlit Cloud không bao giờ
  cài nó — cùng lựa chọn đã áp cho bốn gói vnstock.
- **KHÔNG** cài vào `.venv` chính. Đo thử 14/09/2026: cài vào đó sẽ nâng
  **pandas 2.3.3 → 3.0.5** và **numpy 2.2.6 → 2.5.3**. Một bước nhảy major
  của pandas đổi số của cả dự án — đúng địa hạt quy tắc số 1.
- Nó sống trong **một venv RIÊNG**, và dụng cụ gọi nó qua tiến trình con,
  trao đổi bằng file. Không mã nào của repo `import vectorbt` ở mức module.

### Đại lượng

```
A = total_net_pct cua paper_metrics.compute()      (cong don tuan tu)
B = loi nhuan cuoi ky cua MOT tai khoan tien mat that, von co dinh,
    khong vay, chay tren DUNG tap lenh ay          (vectorbt)
C = avg_capital_deployed_pct        D = peak_capital_deployed_pct
```

### PHÉP KIỂM DỤNG CỤ — đọc TRƯỚC mọi con số khác

Hai ca dựng tay, **đáp số tính được bằng tay**, nên không vế nào được tin
trước:

| ca | tập lệnh | đáp số đúng, tính tay |
|---|---|---|
| **1** | hai lệnh **KHÔNG** chồng lấn, mỗi lệnh `size_pct=100` | cộng dồn tuần tự LÀ đúng → A phải bằng B |
| **2a** | hai lệnh **CHỒNG LẤN HOÀN TOÀN**, mỗi lệnh `size_pct=50`, `+10%` và `−5%` | `A = 102,375` · `B = 102,500` → **A < B** |
| **2b** | **BA** lệnh chồng lấn, mỗi lệnh `size_pct=50` → cam kết **150%** | tài khoản thật **không cấp vốn nổi** lệnh thứ ba |

**Nếu ca 1 không cho A = B trong dung sai `1e-6` tương đối thì tôi đã cấu
hình vectorbt SAI, và không con số nào khác đọc được.** Dừng, sửa cấu hình,
chạy lại — **không** đọc ca 3.

### SỬA MỘT KỲ VỌNG ĐÃ KHAI — số học tính tay bác nó, TRƯỚC khi chạy

Bản khai đầu (commit `207da19`, 11:11:03) viết cho ca 2: *"A phải LỚN HƠN
B"*. **Sai**, và cái bác nó không phải một lượt chạy — là số học tính tay:

```
Pi(1 + w_i r_i) = 1 + Sigma w_i r_i + Sigma_{i<j} w_i w_j r_i r_j
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^
                                      SO HANG CHEO
```

Cộng dồn tuần tự cho **tích**, tài khoản thật cho **tổng có trọng số**.
Khoảng cách chính là số hạng chéo, và **dấu của nó đi cả hai chiều**: hai
lệnh cùng lãi thì tích lớn hơn tổng, một lãi một lỗ thì tích NHỎ hơn.

```
ca 2a  +10% va -5%  : 1,05 x 0,975 = 1,023750  <  0,5x1,10 + 0,5x0,95 = 1,0250
hai lenh cung +10%  : 1,05 x 1,05  = 1,102500  >  0,5x1,10 + 0,5x1,10 = 1,1000
```

**Hệ quả cho cách đọc, và nó lớn hơn phép sửa:** *"cộng dồn lệnh chồng lấn
là đòn bẩy trá hình"* (bất biến 7b) **không** có nghĩa là cộng dồn luôn
thổi số lên. Méo mó có **HAI phần**, và chúng khác hẳn nhau:

| phần | là gì | bậc |
|---|---|---|
| **số hạng chéo** | tích thay vì tổng với lệnh ĐỒNG THỜI | bậc hai, dấu đi hai chiều |
| **cấp vốn** | vốn cam kết vượt 100% — tài khoản thật KHÔNG cấp nổi | bậc nhất, **luôn** thổi lên |

Ca 2b thêm vào đúng để tách hai phần ấy. Phần **cấp vốn** mới là thứ đã
tạo ra `+636,11%` ngày 12/08/2026 ở đòn bẩy 2,2 lần.

> Ghi lại phép sửa này thay vì lặng lẽ sửa: một kỳ vọng đã ký mà bị bác
> **trước khi chạy**, bởi số học chứ không bởi số liệu, là thứ đáng giữ
> nhất trong một bản khai. Nó cũng là bằng chứng bản khai được đọc lại
> chứ không chỉ được viết ra.

### Ba ca, và ca 3 mới là ca có ý nghĩa

Ca 3 chạy trên **sổ lệnh thật** đã đóng băng thành file để tái lập được
(bài học BƯỚC 60: một phép đo chỉ chạy được một lần là một phép đo chỉ-đọc).

### Bốn kết cục, khai TRƯỚC

| # | điều kiện | đọc thế nào |
|---|---|---|
| 1 | `\|A − B\| ≤ 0,5` điểm **VÀ** `D ≤ 100%` | số học hai bên khớp; tập lệnh này không có đòn bẩy trá hình. Không đổi gì. |
| 2 | `\|A − B\| > 0,5` điểm **VÀ** `D > 100%` | **khoảng cách LÀ đòn bẩy trá hình, và nay đo được** thay vì chỉ được cảnh báo. Ghi con số vào tài liệu; KHÔNG sửa `compute()` trong cùng PR. |
| 3 | `\|A − B\| > 0,5` điểm **NHƯNG** `D ≤ 100%` | chỉ còn **số hạng chéo** giải thích được. Nếu độ lớn không khớp số hạng chéo tính tay thì một trong hai cài đặt sai, và giả định đầu tiên là **của TA** (quy tắc số 1). |
| 4 | `B > A` trên tập lệnh có `D > 100%` | bất ngờ: phần cấp vốn lẽ ra **luôn** thổi A lên. **Phải truy**, không được nhận. |

### Giới hạn phải nêu TRƯỚC, và chúng thật

1. **Phép đo này KHÔNG nói gì về chiến lược.** Nó chỉ hỏi: *hai cài đặt có
   cùng số học không*. Alpha, kỳ vọng, ngưỡng — không đại lượng nào trong
   ĐO 8 chạm tới.
2. **Chi phí TẮT ở CẢ HAI VẾ.** Mô hình trượt giá của vectorbt là **phần
   trăm của giá** (`enums.py`: *"Slippage in percentage of Order.price"*),
   trong khi chi phí của ta do **bước giá 50đ** quyết định — hai thứ khác
   hẳn. Bật lên là so hai mô hình chi phí, không phải so số học.
3. **Không so được về khớp lệnh.** vectorbt không có biên độ ±7%, không có
   trần thanh khoản mỗi nến, không có vòng đời lệnh. Nên tập lệnh phải
   được **truyền vào** cả hai vế y hệt, không bên nào tự sinh lệnh.
4. **Một mình vectorbt không phải trọng tài.** Ở ca 1 và 2, trọng tài là
   **số học tính bằng tay**. vectorbt chỉ là vế thứ ba để ca 3 đọc được.

### Điều KHÔNG được làm sau khi thấy số

- **Không** sửa `paper_metrics.compute()` trong cùng PR với phép đo. Đo và
  sửa trong một lượt thì không ai đọc được cái nào có trước.
- **Không** đọc kết cục 2 thành *"mọi con số cũ của dự án đều sai"*. Bất
  biến 7b đã nói điều đó từ đầu; ĐO 8 chỉ thay một cảnh báo định tính bằng
  một con số.
- **Không** đổi dung sai `0,5` điểm sau khi thấy `A − B`.
- **Không** bỏ ca 1 nếu nó đỏ. Ca 1 đỏ nghĩa là dụng cụ sai, và mọi con số
  sau đó vô nghĩa.


---

## ĐO 9 — Fibonacci vào ĐƯỜNG SINH LỆNH: có đổi alpha không? (khai 15/09/2026)

**Đã tra trùng:** **BƯỚC 78** (15/09/2026) dựng `muc_fibonacci` nhưng **chỉ
để hiện** — chưa lượt đo nào đưa nó vào đường sinh lệnh. **BƯỚC 8** đo méo
mó đòn bẩy, không liên quan. Công tắc `CHOT_LOI_CUNG` đã được đo một lần
(`CLAUDE.md` mục *"Chốt lời cứng đã bị gỡ"*: phương sai −24%, alpha không
đổi) — ĐO 9 **dùng lại** kết quả ấy làm **phép kiểm dụng cụ**, không đo lại
nó như một phát hiện mới.

**Dụng cụ đọc:** `tools/do9_fibonacci_duong_lenh.py`

### Câu hỏi

`muc_fibonacci.doc_muc()` cho SL và TP **suy từ cấu trúc giá**. Đường sinh
lệnh hiện dùng SL theo ATR (kẹp 4–6,5%) và TP **+20% cứng** — một hằng số
không liên quan tới mã nào cả.

Câu hỏi: **thay chúng bằng mức Fibonacci có đổi alpha khớp từng lệnh
không?**

### Điều đã biết TRƯỚC khi chạy, và nó làm hiệu ứng nhỏ lại

Đo 15/09 trên rổ cache (BƯỚC 78): **80/125 mã** dựng được mức, và trong 80
mã đó **62 mã KHÔNG vừa ngân sách rủi ro 4–6,5%**. Theo hai quyết định cài
đặt dưới đây, Fibonacci chỉ áp được cho **≈18/125 mã ≈ 14% rổ**.

> **Khai trước:** hiệu ứng sẽ NHỎ vì mẫu áp dụng nhỏ. Một Δalpha lớn ở cỡ
> mẫu này là dấu hiệu LỖI, không phải dấu hiệu tốt — xem kết cục 3.

### HAI quyết định cài đặt, chốt TRƯỚC khi chạy

Chọn sau khi thấy số là bất biến 7 đổi hướng. Nên chốt ở đây:

1. **`ket_luan_duoc = False`** (không đủ bằng chứng cấu trúc) → **dùng ATR
   như cũ**. KHÔNG bỏ lệnh. Bỏ lệnh sẽ đổi **tập lệnh**, và khi đó khác
   biệt quan sát được không quy được cho vế nào — đúng lỗi 21.
2. **`vua_ngan_sach = False`** (rủi ro > 6,5%) → **dùng ATR như cũ**. Ngân
   sách rủi ro là ràng buộc đã chọn của hệ thống; nới nó là đổi hai thứ
   cùng lúc.

### HỆ QUẢ XUÔI DÒNG, khai trước vì nó KHÔNG hiển nhiên

`consider_entry` tính cỡ vị thế bằng **rủi ro chia khoảng cách SL**:

```python
sl_pct_dist = (entry_price - stop_loss) / entry_price
size        = account_risk_pct / sl_pct_dist
```

Nên **đổi SL là đổi luôn CỠ VỊ THẾ**. SL Fibonacci rộng hơn → cỡ nhỏ
hơn → vốn cam kết thấp hơn → trần vốn ít chạm hơn → **tập lệnh xáo**.

> Đây là hệ quả xuôi dòng của **đúng một biến** (SL), không phải một
> biến thứ hai — nên phép so A↔B vẫn quy được về một vế. Nhưng nó
> **không** phải phép so cùng-tập-lệnh-khác-SL, và bản báo cáo phải
> nói ra điều đó. Đúng bài học ĐO 2, nơi câu *"tập tín hiệu không
> đổi"* bị đọc thành *"tập lệnh không đổi"* và tập lệnh xáo 15–27%.

**Phải đo và ghi:** cỡ vị thế trung bình, vốn cam kết trung bình/đỉnh,
và tỷ lệ xáo tập lệnh — ở CẢ BỐN lượt. Thiếu ba con số đó thì không
đọc alpha.

### Bốn lượt, chế độ THEO NGÀY, trượt giá BẬT

Chế độ theo ngày vì đó là **dòng duy nhất có danh mục thật** (vốn đỉnh đúng
100%) và là dòng đáng tin nhất theo bất biến 7.

| lượt | SL | mức TP | `CHOT_LOI_CUNG` | vai trò |
|---|---|---|---|---|
| **A** | ATR | +20% | TẮT | **đối chứng** = hiện hành |
| **B** | **Fibonacci** | +20% | TẮT | chỉ đổi **SL** |
| **C** | ATR | +20% | **BẬT** | chỉ đổi **công tắc** — PHÉP KIỂM DỤNG CỤ |
| **D** | **Fibonacci** | **Fibonacci** | **BẬT** | đổi cả ba |

**Chỉ ba phép so đọc được:** A↔B (SL) · A↔C (công tắc) · C↔D (mức TP, với
công tắc đã bật). So A↔D là so ba thứ cùng lúc — **không đọc**.

### PHÉP KIỂM DỤNG CỤ — chạy trước, và nó có quyền dừng cả phép đo

Lượt C phải tái lập hình dạng đã biết của `CHOT_LOI_CUNG=True`: **phương sai
giảm đáng kể, alpha KHÔNG đổi trong phạm vi KTC**. Nếu C cho alpha nhảy vọt
hoặc phương sai không giảm → **dụng cụ bẩn, dừng, không đọc B và D**.

### Hai chốt chặn TRƯỚC khi đọc bất kỳ con số nào

- **Vốn đỉnh phải = 100%** ở cả bốn lượt. Vượt → bất biến 7b, số cộng dồn
  là của một tài khoản vay được. Không đọc.
- **Số lệnh OOS không được rơi quá 30%** so với lượt A. Rơi nhiều → tập
  lệnh đã khác hẳn, không còn là phép so.

### Bảng kết cục — ký TRƯỚC, đọc alpha của A↔B

| # | điều kiện | đọc thế nào |
|---|---|---|
| **1** | \|Δalpha\| < ½ bề rộng KTC của A | **Không phân biệt được.** Fibonacci SL không đổi gì ở cỡ mẫu này. **Đây là kết cục DỰ KIẾN** — rho ≈ 0, và chỉ ~14% lệnh đổi SL. |
| **2** | Δalpha < 0, vượt ½ bề rộng | Fibonacci SL **làm xấu đi**. Kết luận: đừng đưa vào. |
| **3** | Δalpha > 0, vượt ½ bề rộng | **NGHI NGỜ TRƯỚC — quy tắc số 1.** Chỉ ~14% lệnh đổi SL mà alpha nhảy vượt nửa KTC là dấu hiệu LỖI. Phải truy nguyên nhân TRƯỚC khi ghi là kết quả. |
| **4** | tập lệnh xáo > 10% | Vẫn đọc alpha, **nhưng phải ghi rõ**: đây KHÔNG phải phép so cùng-tập-lệnh. Hệ quả xuôi dòng của một biến — đúng như ĐO 2 (xáo 15%/27%). |

### Điều KHÔNG được làm sau khi thấy số

- Không nới biên 4–6,5% cho Fibonacci "vừa" hơn.
- Không đổi hai mức 0,5/0,618 hay 1,272/1,618 rồi chạy lại.
- Không đổi chế độ hay ngưỡng để tìm một ô đẹp hơn.

Cả ba đều là **bất biến 7**: quét N cấu hình rồi lấy cái đẹp nhất là đo độ
may của phép tìm kiếm.

### Mặc định sau phép đo

Công tắc `DUNG_MUC_FIBONACCI` mặc định **TẮT**, và **chỉ đổi mặc định nếu
kết cục là 2 hoặc 3-đã-truy-xong**. Kết cục 1 → giữ TẮT, vì "không phân biệt
được" không phải lý do để đổi một thứ đang chạy.

---

## ĐO 10 — `vnstock` 4.0.7 → 4.0.8: thư viện có đổi CON SỐ không? (khai 17/09/2026)

**Dụng cụ đọc:** `tools/do10_nang_vnstock.py` — chạy hai lượt,
`truoc` (trước khi nâng) rồi `sau` (sau khi nâng).

**Đã tra trùng:** **BƯỚC 87** (16/09/2026) quyết định **không** nâng
`vnstock` 4.0.8 — nhưng lý do ở đó là *"không ai hỏi"*, và nó **không đo
gì** về 4.0.8. Không BƯỚC nào khác chạm tới bản này. Phép đo `vnai` 2.6.0
cùng ngày là **thư viện khác**, và nó dừng ở phép so mã nguồn vì hai file
quyết định dữ liệu giống hệt từng byte — ở đây thì **không**.

**Người dùng hỏi ngày 17/09/2026.** Đó là thứ đổi, không phải dữ kiện nào.

### Vì sao bản này KHÔNG đọc được bằng phép so mã nguồn

`vnai` 2.6.0 đóng lại nhanh vì hai file quyết định dữ liệu — `PERIOD_LIMITS`
và `_detect_tier` — **giống hệt từng byte**. Tải bánh xe 4.0.8 về so
(KHÔNG cài), kết quả khác hẳn:

```
4.0.7 : 130 file .py      4.0.8 : 129 file .py
THEM  : core/utils/{block_detect,circuit,retry}.py
MAT   : core/base/{__init__,provider,registry}.py · core/utils/proxy_manager.py
DOI   : 52 file
```

**Mọi file trên đường dữ liệu đều đổi**, không sót cái nào:

```
api/quote.py · api/financial.py · api/trading.py · api/listing.py
explorer/vci/{quote,financial,listing,trading,company}.py
explorer/kbs/{quote,financial,listing,trading,company}.py
core/utils/parser.py   46.301 -> 39.097 byte   (-16%)
```

Nên câu hỏi *"nó có đổi số không"* **không trả lời được bằng cách đọc mã**.
Phải kéo dữ liệu thật, cùng tham số, trước và sau.

**Ràng buộc phụ thuộc đã kiểm:** 4.0.8 đòi `vnai>=2.6.0` (máy có 2.6.0, nâng
hôm qua) và `vnstock_ezchart>=1.0.2` (máy có 1.0.2). Cả hai **đã thoả** —
phép nâng này không kéo theo gói nào khác.

**Bề mặt repo dùng, đã đếm:** chỉ ba lối công khai — `from vnstock import
Quote, Trading, Finance`, `from vnstock.api.quote import Quote`,
`from vnstock.api.financial import Finance`. **Không** file nào chạm bốn
module bị gỡ. Nên phép nâng không làm hỏng lối gọi; câu hỏi duy nhất còn
lại là **con số**.

### Bốn đại lượng, và vì sao mỗi cái đọc được ở mức nào

| | đại lượng | đọc được gì |
|---|---|---|
| **A** | `Quote(ma, source).history(start, end, "1D")` trên khoảng ĐÃ ĐÓNG | **từng ô** — dữ liệu đã đóng thì bất biến |
| **B** | `Trading(source="vci").price_board([...])` | **chỉ TẬP CỘT** |
| **C** | `Finance(ma, source).ratio()` | **số kỳ + tập cột** |
| **D** | `vnstock_goi.kiem_goi()` | nguyên dòng |

**Giới hạn nêu trước, và nó quyết định cách đọc từng ô.** A đo trên khoảng
**đã đóng** (2024-01-02 → 2024-03-29) nên nó **phải** bất biến: nếu nó đổi
thì đó là thư viện đổi, **không phải thị trường đổi**. B thì ngược lại —
bảng giá đổi theo từng phiên, nên so giá trị ở đó là so hai thời điểm khác
nhau; chỉ **tập cột** mới là lời hứa của thư viện. C nằm giữa: số kỳ và tập
cột là hợp đồng, còn giá trị thì nguồn có thể điều chỉnh hồi tố.

Ba mã: **FPT · VCB · SSI** — hai sàn, ba ngành, và cả ba nằm trong rổ dự án
đang dùng.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

```
A khac DU MOT O                         ->  KHONG NANG
B hoac C doi TAP COT                    ->  KHONG NANG
A giong het + B,C tap cot giong + D giong ->  NANG DUOC, neu 5 cong xanh
khong keo duoc du lieu (mang, han muc)  ->  CHUA KET LUAN DUOC, khong nang
```

**Ba ô, không phải hai** — cùng quy ước với `lich_giao_dich.chan_doan` và
`vnstock_goi.kiem_goi`. Ô thứ ba bắt buộc: một lượt kéo hỏng mà bị đọc
thành *"không đổi gì"* là đúng lỗi 66.

**Ô `KHÔNG NÂNG` là ô làm bảng này thành phép kiểm.** Chỉ có ô "nâng được"
thì đây là một lời tiên tri không thể sai.

### Điều KHÔNG hứa

Phép đo này **không** nói 4.0.8 tốt hay xấu. Nó trả lời đúng một câu: *bản
mới có làm đổi những con số dự án đang đứng trên không.* Ba module mới —
`circuit.py`, `retry.py`, `block_detect.py` — là cơ chế chống chặn và thử
lại; tác dụng của chúng chỉ lộ ra khi nguồn chặn, tức **ngoài tầm** một
lượt kéo bình thường. Ghi ra để sau này không ai đọc kết quả này rộng hơn
nó có.

---

## Kết quả ĐO 10 — chạy 17/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do10_nang_vnstock.py`

Tiêu chí vào nhánh lúc **10:26:56**, lượt chụp `truoc` bắt đầu **10:27:01**
— năm giây sau, và **trước khi đổi một gói nào**.

| | 4.0.7 | 4.0.8 | |
|---|---|---|---|
| **A** FPT · VCB · SSI | 65 dòng · 6 cột | 65 dòng · 6 cột | **băm SHA-256 giống hệt cả ba** |
| **B** bảng giá | 82 cột | 82 cột | tập cột y nguyên |
| **C** `ratio()` × 3 | 54 kỳ · 19 cột | 54 kỳ · 19 cột | y nguyên |
| **D** `kiem_goi()` | `KHỚP · silver/silver` | giống hệt | |

```
PHAN QUYET: NANG DUOC
```

**Phép nâng chỉ chạm đúng một gói.** `pip freeze` trước/sau khác **một
dòng** — dòng `vnstock`. Cài bằng `--no-deps` vì hai sàn phụ thuộc mới
(`vnai>=2.6.0`, `vnstock_ezchart>=1.0.2`) **đã thoả từ trước**, nên không
có gói nào bị kéo theo.

Chạy lại phép so trên bản tải thẳng từ PyPI (chứ không phải bánh xe tạm
trong thư mục scratch) — **cùng kết quả**.

### Điều bảng đã ký KHÔNG hỏi, và hoá ra là câu hỏi lớn hơn

Xem `docs/STATE.md` BƯỚC 94.

---

## ĐO 11 — `streamlit` 1.60.0 → 1.64.0: bản CI đang phục vụ người dùng có chạy được ở máy này không? (khai 17/09/2026)

**Dụng cụ đọc:** `tools/do11_nang_streamlit.py` — chạy hai lượt, `truoc`
(trước khi nâng) rồi `sau` (sau khi nâng).

**Đã tra trùng:** **BƯỚC 94** (17/09/2026) là chỗ vế lệch này được đo ra,
và nó cố ý **không** sửa trong cùng PR — *"nó là một phép nâng khác và cần
bảng đọc riêng"*. Đây là bảng đọc ấy. Không BƯỚC nào khác trong
`docs/STATE.md` chạm tới `streamlit` như một đại lượng.

**Một lượt quét thăm dò ĐÃ CHẠY TRƯỚC KHI KÝ, và đây là chỗ khai nó.** Nó
đếm **quần thể**: 185 file `.py` quét, **24** tên `st.*` được gọi, **0**
tên thiếu ở 1.60.0. Nó **không** phải lượt `truoc`, và nó không đọc được
gì về 1.64.0 — phán quyết của bảng này là một phép **SO giữa hai lượt**,
mà lượt thứ hai chưa tồn tại lúc ký. Khai ra vì lỗi 79 vừa dạy đúng bài
ấy: một dữ kiện không ai hỏi thì không ai biết.

### Vì sao câu hỏi này KHÁC câu hỏi của ĐO 10

ĐO 10 hỏi *thư viện có đổi CON SỐ không*. `streamlit` **không nằm trên
đường dữ liệu** — nó không kéo giá, không chấm điểm, không sinh lệnh. Nên
câu hỏi ở đây là câu khác: **bản mà CI và Streamlit Cloud đang chạy có
chạy được ở máy này không.**

Chiều của phép nâng cũng ngược. Ở ĐO 10 máy local đuổi theo PyPI; ở đây
máy local đuổi theo **bản đang phục vụ người dùng**. `requirements.txt`
khai `streamlit` **không có sàn** — trần trụi một dòng, không cả `>=` —
nên Cloud lấy bản mới nhất ở mỗi lượt deploy.

### Bốn đại lượng, và mỗi cái đọc được ở mức nào

| | đại lượng | đọc được gì |
|---|---|---|
| **A** | tập tên `st.*` repo gọi, suy bằng AST | tên nào **biến mất** |
| **B** | mọi từ khoá tại mọi lời gọi `st.X(kw=…)`, so với `inspect.signature` | chữ ký nào **siết lại** |
| **C** | ba module `import streamlit` nạp trong tiến trình riêng | nạp có **nổ** không |
| **D** | `streamlit run app.py` headless → `/_stcore/health` | máy chủ có **dựng được** không |

**GIỚI HẠN NÊU TRƯỚC, và nó quyết định cách đọc cả bảng.** Không ô nào
trong bốn ô đọc được thứ người dùng thật sự nhìn — **trang đã dựng**. D
chỉ chứng minh máy chủ trả lời; nó không chứng minh một widget nào vẽ
đúng. Bốn ô này bắt **loại hỏng ồn ào** (tên mất · chữ ký siết · import
nổ · máy chủ chết) và **không** bắt **loại hỏng im lặng** (một widget đổi
cách hiển thị, một khoảng cách lệch đi). Vế im lặng ấy ĐO 11 **không đọc
được** — nói ra ở đây thay vì để người đọc tự suy ra sau.

A và B **suy từ AST, không gõ tay**: thêm một `st.*` mới vào app thì quần
thể tự rộng ra theo. B là ô sắc hơn A, vì cách một thư viện giao diện phế
truất thường là **giữ tên, bỏ tham số**.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

```
A  mot ten BIEN MAT                        ->  KHONG NANG
B  mot tu khoa bi CHOI THEM                ->  KHONG NANG
C  mot module dang nap duoc ma NAP NO      ->  KHONG NANG
D  may chu dang dung duoc ma KHONG DUNG    ->  KHONG NANG
   bon o GIONG hoac TOT LEN                ->  NANG DUOC, neu 5 cong xanh
   khong chay duoc mot luot nao            ->  CHUA KET LUAN DUOC, khong nang
```

**Ba ô, không phải hai** — cùng quy ước với `vnstock_goi.kiem_goi` và ĐO
10. Ô thứ ba bắt buộc: một lượt không chạy nổi mà bị đọc thành *"không đổi
gì"* là đúng lỗi 66.

**Ô `KHÔNG NÂNG` là thứ làm bảng này thành phép kiểm.** Chỉ có ô "nâng
được" thì đây là một lời tiên tri không thể sai.

### Và nếu phán quyết LÀ `KHÔNG NÂNG` thì phải làm gì

Khi ấy vế lệch **ở lại**, và đó **không** phải trạng thái an toàn: nó
nghĩa là mọi cổng xanh đang xanh trên một bản mà máy này chưa bao giờ
chạy. Việc phải làm khi đó là **ghim sàn `streamlit` trong
`requirements.txt`** để CI thôi trôi, rồi khai lý do — chứ không phải im
lặng để nguyên. Khai điều này TRƯỚC, vì một nhánh không có việc đi kèm là
một nhánh sẽ bị bỏ qua.

---

## Kết quả ĐO 11 — chạy 17/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do11_nang_streamlit.py`

Tiêu chí vào nhánh lúc **13:50:14** (commit `f6284c1`), lượt chụp `truoc`
bắt đầu **13:50:18** — bốn giây sau, và **trước khi đổi một gói nào**.

| | 1.60.0 | 1.64.0 | |
|---|---|---|---|
| **A** 27 tên `st.*` | 27 có · 0 thiếu | 27 có · 0 thiếu | không tên nào mất |
| **B** 19 cặp (tên, từ khoá) | 19 nhận · 0 chối | 19 nhận · 0 chối | không chữ ký nào siết |
| **C** 3 module nạp | 3/3 | 3/3 | |
| **D** `/_stcore/health` | `ok` sau 3,5s | `ok` sau 1,1s | 0 traceback cả hai |

```
PHAN QUYET: NANG DUOC
```

**Phép nâng chạm ĐÚNG HAI gói, và gói thứ hai đi XUỐNG.** `pip freeze`
trước/sau khác hai dòng:

```
streamlit   1.60.0  ->  1.64.0     nang
websockets  17.0.1  ->  16.1.1     HA, vi streamlit 1.64 ghim `<17`
```

`websockets` 16.1.1 đúng bằng bản CI đang chạy, nên phép hạ ấy **thu hẹp**
bất đối xứng chứ không mở rộng.

### Một dòng cảnh báo của `pip` mà bảng đã ký KHÔNG có ô cho nó

```
pyppeteer 2.0.0 requires websockets<11.0, but you have websockets 16.1.1
```

Đọc thẳng chứ không đoán, ba lượt, và kết luận đi **ngược** vẻ ngoài của nó:

- `pyppeteer` do `requests-html` kéo về; `requests-html` có
  `Required-by:` **rỗng** — không gói nào cần nó.
- Không file nào trong repo nạp `requests_html`; và trong toàn bộ
  `site-packages`, không gói nào nạp nó ngoài chính nó.
- Nhật ký CI: **0 lần** xuất hiện `pyppeteer` hay `requests-html`. CI chưa
  bao giờ có hai gói ấy.
- Và ràng buộc là `<11.0`, trong khi máy **đã** ở `17.0.1` **trước** phép
  nâng. Xung đột ấy **có sẵn**; phép nâng không tạo ra nó, chỉ làm `pip`
  nói ra.

Nên nó không vào bảng đọc, và cũng không bị bỏ qua: nó là **hai gói mồ côi
chỉ có ở máy này**.

### Giới hạn của ĐO 11, nhắc lại sau khi có số

Bốn ô không ô nào nhìn **trang đã dựng**. D chứng minh máy chủ trả lời
`ok`; nó không chứng minh một widget nào vẽ đúng. Điều đó đã khai **trước**
khi chạy, và nó vẫn đúng sau khi chạy.

### Điều bảng đã ký KHÔNG hỏi, và hoá ra lớn hơn

Xem `docs/STATE.md` BƯỚC 95.

---

## ĐO 12 — `plotly` 6.9.0 → 7.1.0: biểu đồ có nói chuyện khác đi không? (khai 17/09/2026)

**Dụng cụ đọc:** `tools/do12_nang_plotly.py` — chạy hai lượt, `truoc`
(trước khi nâng) rồi `sau` (sau khi nâng).

**Đã tra trùng:** **BƯỚC 95** (17/09/2026) là chỗ vế lệch này được đo ra,
và nó nêu đích danh *"vế đáng làm tiếp"*. Không BƯỚC nào khác trong
`docs/STATE.md` chạm tới `plotly` như một đại lượng.

### Vì sao bản này KHÁC hai phép nâng trước, và khác theo chiều nguy hơn

`vnstock` 4.0.8 và `streamlit` 1.64.0 là **bản phụ**. Đây là **bản
CHÍNH** — 6 → 7 — và nó ở đúng thư viện vẽ mọi biểu đồ người dùng nhìn.
Streamlit Cloud cài từ `requirements.txt` nên **người dùng đang xem biểu
đồ do 7.1.0 vẽ**, trong khi mọi lượt kiểm ở máy này chạy trên 6.9.0.

Bề mặt repo dùng thì nhỏ, và đã đếm bằng AST: `go.Figure` · `go.Candlestick`
· `go.Scatter` · `go.Bar` · `make_subplots`, ở hai file (`app.py`,
`trade_review.py`).

### DỮ LIỆU và TRANG TRÍ là hai câu hỏi khác nhau

Một phép nâng bản CHÍNH gần như **chắc chắn** đổi vài mặc định trình bày.
Nếu bảng đọc chỉ hỏi *"đặc tả figure có giống hệt không"* thì nó đã tự
định sẵn câu trả lời `KHÔNG NÂNG` — một lời tiên tri không thể sai theo
chiều ngược lại, và cũng vô dụng y như vậy.

Nên bảng này tách ba, và chỉ hai phần đầu có quyền phán:

| | đo gì | quyền phán |
|---|---|---|
| **D1** | **dữ liệu từng trace** — loại trace, và các mảng `x`/`y`/`open`/`high`/`low`/`close`/`text` | **CÓ** |
| **D2** | **hình và chú thích trong layout** — đường cắt lỗ · chốt lời, vạch ngày tín hiệu, dải *"agent chưa biết vùng này"* | **CÓ** |
| **E** | phần còn lại của layout — template, màu nền, lề, chiều cao, legend | **KHÔNG** — ghi ra để đọc |

D2 **có** quyền phán vì nó không phải trang trí: đường cắt lỗ mang một
con số người đọc hành động theo. Xếp nó vào trang trí là đúng cái lỗi
`TP1 chỉ-để-hiện` vừa sửa sáng nay.

### Bốn đại lượng

| | đại lượng | đọc được gì |
|---|---|---|
| **A** | tập tên `go.*` + `make_subplots` repo gọi, suy bằng AST | tên nào **biến mất** |
| **B** | mọi từ khoá tại mọi lời gọi, so với `inspect.signature` | chữ ký nào **siết lại** |
| **C** | `trade_review` nạp trong tiến trình riêng | nạp có **nổ** không |
| **D** | `trade_review.build_figure()` trên một bảng giá **cố định** | biểu đồ có nói chuyện khác đi không |

**D là ô sắc nhất, và đây là lý do nó dựng được.** `build_figure()` là
hàm **thuần**: nhận một `DataFrame` và một lệnh, trả một `go.Figure`,
không chạm mạng và không đọc file trạng thái. Nó là biểu đồ **hoàn
chỉnh** duy nhất của dự án dựng được mà không cần một lượt Streamlit
chạy — và nó là mã đang giao, không phải mã dựng riêng để đo.

Bảng giá đầu vào **sinh bằng công thức đóng**, không dùng ngẫu nhiên và
không đọc cache: cùng một đầu vào ở cả hai lượt là điều kiện để phép so
quy được về một vế.

**GIỚI HẠN NÊU TRƯỚC.** Không ô nào nhìn **biểu đồ đã vẽ ra trong trình
duyệt**. D so **đặc tả** figure — thứ plotly gửi sang trình duyệt — chứ
không so các điểm ảnh. Một thay đổi nằm hoàn toàn trong phần JavaScript
của plotly, không chạm đặc tả, thì ĐO 12 **không đọc được**. Vế ấy nói ra
ở đây thay vì để người đọc tự suy.

Và `app.py` có một biểu đồ thứ hai (`make_subplots` + `go.Candlestick` +
`go.Bar`) nằm **trong thân script Streamlit**, nên nó không gọi rời được.
ĐO 12 **không** đo biểu đồ ấy; nó chỉ đo rằng các tên và từ khoá biểu đồ
ấy dùng vẫn còn sống (ô A và B). Dựng lại biểu đồ ấy trong dụng cụ đo sẽ
là *test kiểm lại chính nó* — lỗi đã mắc ba lần ngày 31/08/2026.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

```
A  mot ten BIEN MAT                        ->  KHONG NANG
B  mot tu khoa bi CHOI THEM                ->  KHONG NANG
C  trade_review dang nap duoc ma NAP NO    ->  KHONG NANG
D1 bam DU LIEU cua trace DOI               ->  KHONG NANG
D2 bam HINH + CHU THICH DOI                ->  KHONG NANG
E  bam phan con lai cua layout DOI         ->  GHI RA, khong tu no quyet dinh
   A B C D1 D2 giong het                   ->  NANG DUOC, neu 5 cong xanh
   khong dung duoc figure o mot luot nao    ->  CHUA KET LUAN DUOC, khong nang
```

**Ba ô, không phải hai** — cùng quy ước với ĐO 10 và ĐO 11.

**Ô `KHÔNG NÂNG` ở đây có xác suất thật sự xảy ra**, khác hai phép nâng
trước. Nếu nó xảy ra thì **đừng nâng**, và việc phải làm là **ghim
`plotly<7` trong `requirements.txt`** — vì khi ấy bản đang phục vụ người
dùng là bản vẽ sai, và im lặng để nguyên nghĩa là để nó tiếp tục sai.
Khai điều này TRƯỚC, cùng lý do đã khai ở ĐO 11.

---

## Kết quả ĐO 12 — chạy 17/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do12_nang_plotly.py`

Tiêu chí vào nhánh lúc **14:18:50** (commit `dd422b2`), lượt chụp `truoc`
cùng giây đó, và **trước khi đổi một gói nào**.

| | 6.9.0 | 7.1.0 | |
|---|---|---|---|
| **A** 5 tên (`Figure` `Candlestick` `Scatter` `Bar` `make_subplots`) | 5 có · 0 thiếu | 5 có · 0 thiếu | |
| **B** 28 cặp (tên, từ khoá) | 28 nhận · 0 chối | 28 nhận · 0 chối | |
| **C** `trade_review` nạp | 1/1 | 1/1 | |
| **D1** dữ liệu 3 trace | `a92d5f6b…` | `a92d5f6b…` | **giống hệt** |
| **D2** 4 hình · 3 chú thích | `24b3bd2f…` | `24b3bd2f…` | **giống hệt** |
| **E** phần còn lại của layout | `cf068641…` | `edc5d910…` | **ĐỔI** — không chặn |

```
PHAN QUYET: NANG DUOC
```

Phép nâng chạm **đúng một gói**: `pip freeze` trước/sau khác một dòng.

### Ô E đổi CÁI GÌ — đào tới từng lá

Khoá đổi duy nhất là `template`. Đào xuống lá:

```
template 6.9.0 : 343 la      7.1.0 : 339 la
chi o 6.9.0    : 4 la        chi o 7.1.0 : 0
cung khoa khac gia tri : 0
```

Bốn lá mất, và cả bốn cùng một chỗ:

```
data.scattermapbox[0].marker.colorbar.outlinewidth
data.scattermapbox[0].marker.colorbar.ticks
data.scattermapbox[0].type
layout.mapbox.style
```

`plotly` 7 gỡ họ `mapbox`. Dự án **không dùng biểu đồ bản đồ** — bề mặt
đếm bằng AST chỉ có `Figure` · `Candlestick` · `Scatter` · `Bar` ·
`make_subplots`.

Và **mọi khoá dự án TỰ ĐẶT đều giống hệt**, đọc từng cái:

```
plot_bgcolor  paper_bgcolor  height  margin  xaxis  legend  hovermode
-> GIONG ca bay
```

### Dụng cụ phải sửa giữa chừng, và bảng đọc thì KHÔNG

Lượt so đầu tiên in ra đúng một dòng: *"E đổi"*. Ảnh chụp chỉ giữ **băm**,
nên nó nói được **rằng** có đổi mà không nói được **đổi cái gì** — đúng
hình dạng lỗi 78, lần này bắt được ngay ở lượt dùng đầu tiên.

Dụng cụ nay chụp thêm nội dung và in ra khoá nào đổi. **Bảng đọc không
đổi một chữ** — đây là thêm chi tiết vào bản in, không phải thêm hay bớt
một tiêu chí. Hai lượt chụp đã chạy lại từ đầu ở cả hai bản.

---

## ĐO 13 — `urllib3` 1.26.20 → 2.8.0: dữ liệu về có đổi một ô nào không? (khai 18/09/2026)

**Dụng cụ đọc:** `tools/do13_nang_urllib3.py` — chạy hai lượt, `truoc`
(trước khi nâng) rồi `sau` (sau khi nâng).

**Đã tra trùng:** **BƯỚC 105** (18/09/2026) là chỗ vế lệch này được gọi
tên, và nó ghi thẳng *"chưa ai đo"*. Bảy chỗ khác trong `CLAUDE.md`,
`docs/HANDOFF.md` và `docs/STATE.md` đều chỉ **nhắc** khoảng cách ấy, không
chỗ nào đo. ĐO 10 có kéo OHLCV nhưng đo `vnstock`, không đo tầng HTTP dưới
nó — nên dụng cụ ĐO 13 **dùng lại** `do10_nang_vnstock._bam_bang()` thay
vì viết một phép băm thứ hai.

### CHIỀU CỦA PHÉP NÂNG NÀY NGƯỢC VỚI BA PHÉP TRƯỚC — đọc kỹ chỗ này

ĐO 10 · 11 · 12 đều là *"máy này đang tụt lại, đuổi theo bản CI đã chạy"*.
ĐO 13 cũng vậy về hình thức, nhưng hệ quả của ô `KHÔNG NÂNG` thì khác hẳn:

```
requirements.txt KHONG ghim urllib3 (no la phu thuoc gian tiep cua requests)
  -> CI          cai ban moi nhat  =  2.8.0
  -> Streamlit Cloud cung duong ay =  2.8.0
  -> may local                     =  1.26.20   <- ke duy nhat o 1.x
```

**Người dùng đang chạy trên 2.x rồi.** Nên nếu dữ liệu ĐỔI, kết luận
không phải *"đừng nâng máy local"* — nó là **mọi con số đo ở máy này đều
đo trên một tầng HTTP khác tầng đang phục vụ**, và việc phải làm là ghim
`urllib3<2` trong `requirements.txt` để kéo **sản xuất** về đúng bản đã đo.
Đó là một hành động nặng hơn ĐO 12, và nó được khai ở đây TRƯỚC khi thấy
số.

### Bề mặt, ĐO chứ không đoán

```
requests 2.34.2   khai `urllib3<3,>=1.26`   -> CA HAI ban nam trong dai
repo goi requests: DUNG HAI cho
    vnstock_goi.py     requests.get (params, timeout)
    chatbot_agent.py   requests.post (headers, json, timeout)
duong DU LIEU that:
    vnstock/core/utils/client.py::send_request  -> requests.get / requests.post
vnstock/vnai dung API urllib3 truc tiep:  KHONG
    (`block_detect.py` co nhac ten, nhung trong DOCSTRING, va co y KHONG
     dung ham cua urllib3)
```

Nên urllib3 **có** trên đường dữ liệu: mọi dòng OHLCV dự án chấm đều đi
qua `requests` → urllib3. Nhưng bề mặt repo chạm tới nó thì **rất mỏng** —
không `Retry`, không `HTTPAdapter`, không `verify=False`, không `proxies`.

### ĐỐI CHỨNG quyết định ô D có ĐỌC ĐƯỢC hay không

Đây là chỗ khác ĐO 12 về bản chất: ĐO 12 so hai `go.Figure` dựng từ một
bảng giá **sinh bằng công thức đóng**, nên hai lượt chắc chắn cùng đầu
vào. ĐO 13 phải **gọi mạng**, và một endpoint có thể trả khác nhau vì lý
do chẳng liên quan gì tới urllib3 — dự án đã gặp đúng chuyện ấy một lần
(HT1 · TCH, một lượt kéo hỏng tạm thời).

Nên **D0 chạy TRƯỚC D1, trên CÙNG MỘT bản urllib3**: kéo hai lượt cùng
khoảng, cùng mã. Hai lượt ấy khác nhau thì endpoint không tất định, và khi
đó D1 **không nói được gì về urllib3** — nó nói về endpoint. Bỏ D0 đi thì
một khác biệt ngẫu nhiên sẽ bị đọc thành một phán quyết về thư viện.

### Năm đại lượng

| | đại lượng | quyền phán |
|---|---|---|
| **A** | `import requests` trong tiến trình riêng, và `urllib3.__version__` nó thật sự nạp | **CÓ** |
| **B** | hai cặp (hàm, từ khoá) repo gọi, so với `inspect.signature` của `requests` | **CÓ** |
| **C** | `vnstock…client.send_request` — chữ ký còn nhận đúng tham số cũ | **CÓ** |
| **D0** | *đối chứng*: hai lượt kéo CÙNG bản, cùng khoảng đã đóng | quyết định D1 có đọc được |
| **D1** | băm CSV của OHLCV một khoảng **đã đóng**, so hai bản urllib3 | **CÓ**, nếu D0 đạt |
| **E** | thời gian mỗi lượt kéo | **KHÔNG** — ghi ra để đọc |

**E không có quyền phán**, và lý do đáng nói: urllib3 2.x đổi cách gộp kết
nối, nên thời gian gần như chắc chắn khác. Cho nó quyền phán là tự định
sẵn `KHÔNG NÂNG` — đúng cái bẫy ĐO 12 đã gọi tên ở ô E của nó.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

```
A  import NO o mot ban                     ->  KHONG NANG
B  mot tu khoa bi CHOI                     ->  KHONG NANG
C  send_request DOI chu ky                 ->  KHONG NANG
D0 hai luot CUNG BAN khac nhau             ->  CHUA KET LUAN DUOC, khong nang
D1 bam DU LIEU doi (khi D0 dat)            ->  KHONG NANG, va ghim urllib3<2
E  thoi gian doi                           ->  GHI RA, khong tu no quyet dinh
   A B C D1 giong het va D0 dat            ->  NANG DUOC, neu 5 cong xanh
   khong goi duoc mang o mot luot nao      ->  CHUA KET LUAN DUOC, khong nang
```

**Ba ô, không phải hai** — cùng quy ước ĐO 10 · 11 · 12.

### GIỚI HẠN NÊU TRƯỚC — và ở phép đo này chúng LỚN

Nói ra đây thay vì để người đọc tự suy, vì một lượt xanh rất dễ bị đọc
rộng hơn thứ nó giao:

1. **Phép đo chạm ĐÚNG MỘT endpoint, MỘT khoảng, trên một đường mạng
   lành.** Nó **không** đo: TLS/SSL, chứng chỉ, `Retry`, chuyển hướng,
   proxy, gộp kết nối khi tải nặng, hay hành vi lúc endpoint trả lỗi.
2. **Và đó đúng là vùng urllib3 2.x đổi nhiều nhất.** Tức ĐO 13 đo phần
   dự án **dùng**, không đo phần thư viện **đổi**. Một lượt xanh nói
   *"đường dữ liệu bình thường cho cùng byte"*, nó **không** nói
   *"2.x an toàn"*.
3. **Cổng CI đã chạy 2.8.0 nhiều ngày và đều xanh — điều đó nói ít hơn
   vẻ ngoài.** Gần như mọi phép kiểm của dự án chạy **offline**; chúng
   chứng minh đường *nạp* sống, không chứng minh đường *dữ liệu*.
4. **Đường POST của `chatbot_agent.py` KHÔNG được đo** — nó cần khoá
   Gemini, và khoá không đi qua tay agent. Ô B vẫn kiểm chữ ký của lời
   gọi ấy, nhưng không ai gọi nó thật trong phép đo này.
5. **`pyarrow` 24 → 25 không nằm trong ĐO này.** Nó là vế lệch bản CHÍNH
   thứ hai và cần một bảng riêng; gộp hai phép nâng vào một lượt là đúng
   cái lỗi `--stride 1` đã bị cấm ngày 09/09.

---

## Kết quả ĐO 13 — chạy 18/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do13_nang_urllib3.py`

Tiêu chí vào nhánh lúc **10:45:00** (commit `2eb86f2`), lượt chụp `truoc`
lúc **10:45:06** — sáu giây sau, và **trước khi đổi một gói nào**.

| | 1.26.20 | 2.8.0 | |
|---|---|---|---|
| **A** `import requests` trong tiến trình riêng | nạp · requests 2.34.2 | nạp · requests 2.34.2 | |
| **B** 2 hàm · 5 từ khoá | 5 nhận · **0 chối** | 5 nhận · **0 chối** | |
| **C** `send_request` | 7 tham số | 7 tham số | |
| **D0** đối chứng hai lượt cùng bản | **đạt** | **đạt** | |
| **D1** VCB · FPT · HPG, 65 dòng mỗi mã | `dd46716e94e6d682` · `43ea00780eb70566` · `7e6455b6fbd23535` | **giống hệt cả ba** | ✅ |
| **E** giây mỗi lượt kéo | 4,22 / 0,79 | 2,83 / 0,81 | ghi ra |

**PHÁN QUYẾT: `NÂNG ĐƯỢC`** — A, B, C, D1 giống hệt; D0 đạt ở cả hai chân.

### D0 là thứ làm D1 đọc được

Không có nó, ba băm giống nhau cũng chỉ là ba băm giống nhau — không ai
biết endpoint có tất định hay không. D0 chạy **trước** mọi phép so chéo
bản, và nó đạt ở **cả hai** chân, nên phép so quy được về một vế: bản
urllib3.

### E không có quyền phán, và số liệu cho thấy vì sao

Lượt kéo đầu 4,22s → 2,83s, lượt thứ hai 0,79s → 0,81s. Chênh lệch giữa
lượt một và lượt hai **trong cùng một chân** (4,22 so với 0,79) lớn hơn
hẳn chênh lệch giữa hai chân — tức đại lượng này bị chi phối bởi thứ
khác (gộp kết nối, cache tầng dưới), không bởi bản thư viện. Cho nó quyền
phán là tự định sẵn `KHÔNG NÂNG`.

### Một dòng `ERROR` trong lượt cài — đọc, không lướt

```
pyppeteer 2.0.0 requires urllib3<2.0.0, but you have urllib3 2.8.0
```

**Bất động, ba đường xác nhận độc lập:**

```
1. pyppeteer KHONG TON TAI tren CI      (92 goi, khong co no)
2. repo khong nhap pyppeteer            (cot suy ra cua so_ban_goi.py)
3. CI chay DUNG to hop nay va van xanh  (urllib3 2.8.0 + requests 2.34.2)
```

Cùng hình dạng xung đột `websockets` đã đọc ngày 17/09, thêm một vế mới:
vế **CI vắng mặt**. `pyppeteer` tới từ `requests-html`, và cả hai nằm
trong nhóm **39 gói chỉ có ở máy này**.

### Vế đã khai trước mà KHÔNG xảy ra, ghi ra để lần sau khỏi lo

Bảng ký trước nói: nếu D1 đổi thì phải ghim `urllib3<2` trong
`requirements.txt` để kéo **sản xuất** về bản đã đo. Nhánh ấy **không
được dùng** — D1 giống hệt, nên `requirements.txt` giữ nguyên, và
`urllib3` vẫn là phụ thuộc gián tiếp không ghim.

---

## ĐO 14 — dữ liệu khối ngoại có BACKTEST được không? (khai 22/09/2026)

**Dụng cụ đọc:** `tools/do14_kha_thi_khoi_ngoai.py`

**Đã tra trùng:** **BƯỚC 53** (11/09/2026) — lần **duy nhất** dự án kéo một
nguồn ĐỘC LẬP về rồi đo IC. Kết quả ở đó: không chỉ số nào phân biệt được
với 0 trên 2.099 quan sát, và `leverage` — chỉ số duy nhất từng có tín hiệu
thô — **mất** nó khi cỡ mẫu tăng. Hai chỗ khác trong `docs/STATE.md` chỉ
**nhắc tên** API khối ngoại, không chỗ nào kéo một dòng: dòng 1672 và dòng
1856, cả hai thuộc mục ngày 22/08/2026 và cả hai đọc từ tài liệu nhà cung
cấp. Chữ *"khối ngoại"* xuất hiện **0 lần** trong `docs/STATE.md`.

### Hai tên trong cùng một tài liệu, và chỉ MỘT tên có thật

Dò trước khi ký, không kéo một ô dữ liệu nào:

```
docs/STATE.md:1672   Market().equity(sym).foreign_flow(start, end)   -> CO THAT
docs/STATE.md:1856   insights.flow.foreign()                         -> vnstock_data.insights KHONG TON TAI
```

Tên thứ hai viết trần ở đây **có chủ ý** — nó là một cái tên đã chết, và
quy ước của dự án cấm viết nó trong dấu nháy ngược vì máy quét không phân
biệt được *nhắc lại* với *trỏ tới*.

Phép dò ấy là lý do bảng dưới đây không phải diễn kịch — đúng bài học của
ô `pyarrow` trong `docs/HANDOFF.md` mục 5: **một bảng tiêu chí chỉ gồm ô
không-đọc-được là diễn kịch.** Ở đây API có thật, và docstring của nó tự
khai *"Historical or daily foreign buy/sell volume and value"*.

### ĐO GÌ — và nói trước cái KHÔNG đo

Đây là phép đo **TÍNH KHẢ THI**, không phải phép đo **TÍN HIỆU**. Mọi ô
ĐẠT ở dưới đều **không** nói gì về việc khối ngoại có dự báo được lợi
nhuận hay không. Viết ra đây trước, vì chiều đọc rộng hơn phạm vi là chiều
đã cắn dự án này ở lỗi 73 · 80 · 88 · 90.

### Ba ô, ngưỡng ký TRƯỚC khi thấy số

| ô | câu hỏi | ĐẠT | KHÔNG ĐẠT |
|---|---|---|---|
| **A · ĐỘ SÂU** | chuỗi lùi được tới đâu (xin từ 2015-01-01, mã FPT) | ngày sớm nhất **≤ 2021-10-01** | > 2021-10-01 |
| **B · ĐỘ PHỦ** | bao nhiêu mã của rổ chuẩn 71 mã có dữ liệu | **≥ 60/71** | < 60/71, và **< 36/71** là hỏng hẳn |
| **C · ĐỌC ĐƯỢC** | bảng có cột ngày và cột ròng không | có cả hai, suy được đơn vị | thiếu một trong hai |

Vì sao mốc ô A là **2021-10-01**: đó là chỗ cache giá mặc định bắt đầu.
Chuỗi khối ngoại không phủ được vùng ấy thì không ghép được vào
walk-forward hiện hành. Mốc **2018-09-13** (cache rộng của ĐO 4) là mức
ĐẠT MẠNH, không phải điều kiện.

### Bốn kết cục, và cách đọc từng cái

```
KET CUC 1   A dat  +  B dat     ->  dung duoc. Buoc sau la mot phep do IC
                                    thiet ke theo dung khuon BUOC 53.
KET CUC 2   A dat  +  B khong   ->  chi dung duoc cho mot nhom ma. KHONG
                                    dung duoc lam agent cho ca ro.
KET CUC 3   A khong             ->  KHONG backtest duoc. Khi ay khoi ngoai
                                    roi vao dung o cua TradingView va tin
                                    tuc: "phan co the co tin hieu thi khong
                                    do duoc" — va cau ay thanh mot cau DA DO.
KET CUC 4   API no / bi khoa    ->  CHUA KIEM DUOC. Ma thoat 2.
```

**Kết cục 4 KHÔNG được đọc thành kết cục 3.** Gói `vnstock_pipeline` đã
từng bị khoá ở hạng silver trong khi `license/verify` vẫn liệt kê nó — một
lần khoá hạng trông y hệt một nguồn không có dữ liệu, nếu không phân biệt.

### ĐỐI CHỨNG DƯƠNG — điều kiện để một kết quả ÂM đọc được

Một chuỗi NGẮN có hai cách giải thích ngược nhau: *nguồn chỉ phục vụ từng
ấy ngày*, hoặc *tham số ngày của tôi bị bỏ qua*. Không tách được thì con số
nói về **dụng cụ**, không nói về **nguồn** — đúng lỗi 66.

Nên mỗi lượt chạy kéo thêm `ohlcv` qua **đúng cùng một đối tượng, đúng cùng
khoảng ngày, đúng cùng tên tham số vừa dùng được**. OHLCV là ca đã biết
trước là dương.

```
ohlcv DAI  +  foreign_flow NGAN   ->  noi ve NGUON, doc duoc
ohlcv NGAN +  foreign_flow NGAN   ->  CHUA KIEM DUOC, ma thoat 2
```

### Ô D — point-in-time, CHƯA kiểm được trong một phiên

Một chuỗi bị sửa lại về sau (restate) trông **y hệt** một chuỗi không bị
sửa, nếu chỉ đọc một lần. Đây là vế nguy hiểm nhất: bảng chỉ số theo năm
của `fundamental_agent` hỏng đúng kiểu ấy, và `CLAUDE.md` gọi rào chắn
chống nhìn trộm ở đó là *"không phải công tắc hiệu năng"*.

Nên lượt hôm nay chỉ **CHỤP**: băm SHA-256 cửa sổ cố định `2025-01-02` →
`2025-06-30` của FPT, lưu CSV. Phép so nằm ở mốc ngày dưới đây.

**Mốc đọc: 29/09/2026.** Kéo lại đúng cửa sổ ấy, so băm.

```
bam GIONG HET   ->  cua so nay KHONG bi sua lai trong 7 ngay. Chua chung
                    minh duoc "khong bao gio sua", chi thu hep duoc.
bam KHAC        ->  chuoi CO bi sua lai. Moi phep do dung no phai chup
                    du lieu tai thoi diem, khong duoc keo lai ve sau.
```

Điều kiện đọc: chỉ đọc vào hoặc sau 29/09/2026, không đọc sớm.

> ✅ **ĐÃ ĐỌC ĐÚNG HẠN 29/09/2026 — ô thứ nhất: BĂM GIỐNG HỆT.** 119 dòng,
> `bf5c67d25c44…df70103ec84f81332`, hai lượt trong ngày trùng nhau, cùng
> hình dạng lời gọi `start/end`. `docs/STATE.md` BƯỚC 139.

### Ba điều bắt buộc của lượt chạy

1. **In dữ liệu thô ngay dưới con số** (lỗi 61) — năm dòng đầu của bảng,
   nguyên văn, kèm tên cột.
2. **Chạy hai lượt, phải ra cùng số** (bất biến 2).
3. **Quy tắc số 1 áp dụng ngược ở đây.** Ô ĐẠT là chiều dễ chịu — nó mở ra
   một hướng làm việc mới. Nên một ô ĐẠT phải kiểm bằng mắt trên dữ liệu
   thô, không tin con số tổng.

---

## ĐO 15 — khối ngoại có DỰ BÁO được lợi nhuận không? (khai 22/09/2026)

**Dụng cụ đọc:** `experiment_khoi_ngoai.py` · dữ liệu:
`fetch_khoi_ngoai.py`

**Đã tra trùng:** **BƯỚC 53** (11/09/2026) — cùng câu hỏi, khác nguồn: IC
của năm chỉ số BCTC, 2.099 quan sát, 0/5 qua Bonferroni. **BƯỚC 7**
(31/08/2026) — cùng *quần thể* và cùng *bộ máy*: 69 mã, 63.389 phiên, cách
gộp tuyến tính tối ưu trong mẫu cho rho **0,0115** ở h=5, dưới sàn nhiễu
**0,0446**. **BƯỚC 9** (01/09/2026) — đối chiếu sàn nhiễu bằng đường thứ
hai. **BƯỚC 112** (22/09/2026) — ĐO 14, nguồn dữ liệu này dùng được.
Chưa BƯỚC nào đo IC của khối ngoại.

### KHÔNG VIẾT LẠI BỘ MÁY — nhập lại nó

`experiment_tran_dac_trung.py` đã có đủ, và cả năm thứ đều là thứ đắt để
dựng lại: nhãn **vượt rổ** (bất biến 6), sàn nhiễu **hoán vị dịch vòng
theo mã** (đã đối chiếu bằng đường thứ hai ở năm nhịp), **chứng cứ dương**
tiêm tín hiệu biết trước, **rào hoà vốn** suy từ `ROUND_TRIP_COST_PCT`, và
`MIN_HIST = 250`. ĐO 15 chỉ thay **tập đặc trưng**.

Hai lần trong ba ngày (05/09 và 07/09) lời giải nằm sẵn trong repo và vẫn
bị viết lại từ đầu — lỗi 41. Mục này khai trước rằng nó sẽ không lặp.

### CÁI NÀY ĐO MỘT CẬN TRÊN, KHÔNG ĐO MỘT CHIẾN LƯỢC

Cửa sổ dùng được là **2021-10-14 → 2026-09-03**, và theo **bất biến 8**
đó là vùng **đã bị nhìn nhiều nhất**. Nên phép đo này mượn đúng khuôn
BƯỚC 7: đo **trong mẫu**, cố ý, và đọc kết quả như một **cận trên**.

```
IC trong mau DUOI san nhieu  ->  cau hoi DONG LAI, va dong ma KHONG
                                 tieu mot phien sach nao
IC trong mau TREN san nhieu  ->  CHUA la tin hieu. No chi noi rang mot
                                 phep do ngoai mau tren du lieu sach la
                                 dang lam.
```

Vế thứ hai phải khai ở đây, trước khi thấy số: **một ô vượt sàn nhiễu
KHÔNG cho phép bật bất cứ thứ gì.**

### NĂM ĐẶC TRƯNG, KHAI TRƯỚC — thêm bớt sau khi thấy số là bất biến 7

Tất cả đều **không thứ nguyên** và chỉ dùng dữ liệu tới hết phiên T:

```
kn_ty_trong_5    sum(net_vol,5)  / sum(volume,5)
kn_ty_trong_20   sum(net_vol,20) / sum(volume,20)
kn_ap_luc_5      (sum(buy_val,5)-sum(sell_val,5)) / (sum(buy_val,5)+sum(sell_val,5))
kn_z_20          sum(net_val,20) chuan hoa trong-ma bang trung binh/do lech 250 phien
kn_cuong_do_20   (sum(buy_val,20)+sum(sell_val,20)) / sum(close*volume,20)
```

`kn_cuong_do_20` **không có hướng** — nó đo mức tham gia, không đo mua hay
bán. Giữ nó vì một đại lượng không hướng mà có IC khác 0 là dấu hiệu rò rỉ
chứ không phải tín hiệu, tức nó làm việc của một ô đối chứng.

**KHÔNG có đặc trưng nào ĐẾM THEO THỜI GIAN** — không *"bao nhiêu phiên kể
từ lần mua ròng gần nhất"*. Lý do đo được hôm nay (BƯỚC 112): tỷ lệ phiên
`net_val == 0` đi từ 16,5% (2015) xuống **đúng 0,0%** ở 2025–2026, nên mọi
đặc trưng đếm sẽ trôi theo **cấu tạo dữ liệu**, và xu thế ấy trùng hướng
với thời gian.

**Năm đặc trưng ⇒ Bonferroni α = 0,05/5 = 0,01**, đúng như BƯỚC 53.

### HAI NHỊP, VÀ CHÚNG KHÔNG ĐỌC GIỐNG NHAU

`h = 5` và `h = 21`, cả hai nằm trong `NHIP_DA_DOI_CHIEU`. Nhưng theo
BƯỚC 7, chỉ **h=5** có chứng cứ dương: ở h=20 phép đo không bắt được cả
tín hiệu tiêm ở mức rào hoà vốn.

```
chung cu duong KEU o h    ->  ket qua null o h la BANG CHUNG VANG MAT
chung cu duong IM o h     ->  ket qua null o h chi la THIEU LUC
```

Chứng cứ dương **phải chạy trong chính lượt này**, không chép kết quả
31/08 sang — tập đặc trưng khác thì lực khác.

### BỐN KẾT CỤC

```
KET CUC 1  >=1 dac trung vuot san nhieu (sau Bonferroni) VA vuot rao hoa
           von  ->  dang mot phep do NGOAI MAU tren du lieu sach
KET CUC 2  vuot san nhieu, DUOI rao hoa von  ->  phan biet duoc voi 0,
           vo dung ve kinh te. Ghi lai, khong lam gi tiep
KET CUC 3  khong dac trung nao vuot san nhieu, VA chung cu duong KEU
           ->  BANG CHUNG VANG MAT o nhip ay. Cau hoi dong lai
KET CUC 4  chung cu duong IM  ->  THIEU LUC, khong doc duoc. Khong duoc
           bao cao chung mot cau voi ket cuc 3
```

### BA ĐIỀU BẮT BUỘC CỦA LƯỢT CHẠY

1. **Đếm biến thiên SAU khi ghép**, không trên chuỗi thô (BƯỚC 112). Một
   chuỗi giàu trên lịch có thể sụp thành vài giá trị ở đúng tập quan sát
   được dùng — `sl_pattern_memory.json` trông 6.327 mẫu mà chỉ có 2 bộ ba.
2. **In độ phủ ghép**: bao nhiêu phiên có giá mà thiếu khối ngoại. ĐO 14
   đo FPT được 0; cả rổ thì chưa ai đo.
3. **Quy tắc số 1.** Một IC vượt sàn nhiễu là chiều dễ chịu. Trước khi tin,
   kiểm `kn_cuong_do_20` — ô không hướng. Nếu nó cũng vượt thì thứ đo được
   nhiều khả năng là một dạng rò rỉ, không phải hướng của dòng tiền.

## ĐO 16 — nhịp 21 phiên: tín hiệu khối ngoại của ĐO 15 có LẶP LẠI ngoài mẫu? (khai 24/09/2026)

**Dụng cụ đọc:** `experiment_khoi_ngoai_nhip_dai.py` · dữ liệu:
`backtest/cache_2018/`, `backtest/cache/` và `backtest/cache_khoi_ngoai/`
— **không chạm mạng**.

**Đã tra trùng:** **BƯỚC 113** (22/09/2026) — ĐO 15, cùng năm đặc trưng,
cùng bộ máy; h=21 ra kết cục 4. **BƯỚC 7** (31/08/2026) — nơi hình dạng
*một lượt tiêm* sinh ra. **BƯỚC 9** (01/09/2026) — sàn nhiễu đã đối chiếu ở
h=21, và tiền lệ hai chặng. **BƯỚC 13** (02/09/2026) — tiền lệ *"hai phía,
cố ý, dù giả thuyết có hướng"*. **BƯỚC 55** (12/09/2026) — `cache_2018/`
(kéo 11/09) khớp `cache/` trung vị 0 ở 32/33 mã. **BƯỚC 53** (11/09/2026)
— 2/71 mã của `cache_2018/` lấy từ nguồn khác. Chưa BƯỚC nào đo khối ngoại
trên `cache_2018/`.

### MỘT CÂU HỎI

ĐO 15 đo **trong mẫu** và thấy ở h=21 `kn_z_20` cho IC **+0,0557**, cao hơn
rào hoà vốn 0,0488. **Dự báo ấy — giữ nguyên, không khớp lại — có đứng được
trên dữ liệu mà năm đặc trưng khối ngoại chưa từng nhìn không?**

### HAI TẬP, TÁCH THEO KHOÁ `(mã, ngày)`

```
tap HUAN LUYEN   bang DO 15, backtest/cache/                     da nhin
tap KIEM         bang cache_2018 TRU bang DO 15, theo khoa       chua nhin
```

Tách theo **khoá**, không theo một mốc ngày: bảng ĐO 15 bắt đầu ở mỗi mã
một ngày khác, nên một mốc chung sẽ hoặc bỏ sót phiên chưa nhìn, hoặc lẫn
phiên đã nhìn. Mã có dưới **60** quan sát trong tập kiểm thì bỏ — mã quá
ngắn thì sàn nhiễu để nguyên không dịch, và phép tiêm không dịch được nền.

```bash
./.venv/Scripts/python.exe experiment_khoi_ngoai_nhip_dai.py --do-luc
```

```
bang DO 15   60.261 quan sat
bang gop    112.058
chua nhin    51.797
TAP KIEM     51.771   67 ma   2019-10-10 -> 2026-08-06
             bo BAF (26 quan sat kiem)
             truoc 2021-10-14: 32.007 · sau: 19.764
```

Phần **sau** mốc 2021-10-14 là những phiên nằm ngoài bảng ĐO 15 dù ở trong
khoảng lịch của nó. Vùng lịch ấy **đã bị các vòng tối ưu giá nhìn** (bất
biến 8), nhưng những quan sát này **chưa bao giờ** được dùng để đo khối
ngoại, và năm đặc trưng này chưa từng tồn tại lúc các vòng ấy chạy.

**Không chạm mạng.** Kéo lại khối ngoại trước 29/09/2026 là đọc sớm phép
kiểm point-in-time đã hẹn (`docs/HANDOFF.md` mục 5).

### DỰ BÁO VÀ PHÉP KIỂM, KHAI TRƯỚC

- **Dự báo:** `kn_z_20`, **dấu + đã khai**, lấy từ ĐO 15. Không tham số nào
  được chọn trên tập kiểm.
- **Thống kê:** IC hạng của `kn_z_20` với nhãn vượt rổ 21 phiên, trên tập
  kiểm.
- **Sàn nhiễu:** hoán vị dịch vòng trong từng mã (`E.san_nhieu`), **2.000**
  vòng, hạt giống **20260924**.
- **Rào:** `E.rao_hoa_von()` trên nhãn của **tập kiểm** — **0,0376**, không
  mượn 0,0488 của ĐO 15.
- **HAI PHÍA, α = 0,05.** Một IC có ý nghĩa mà **ngược** dấu đã khai là
  *không lặp lại*.
- **Số phụ, KHÔNG vào phán quyết:** IC của bốn đặc trưng còn lại; cách gộp
  tuyến tính **khớp trên tập huấn luyện** rồi áp nguyên lên tập kiểm.

### HAI PHÍA — và vì sao bản người dùng duyệt là MỘT phía

Bản thiết kế người dùng chọn (phương án B, trong ba phương án) là **một
phía**, kèm dòng *"lực 86% nếu kiểm một phía"*. Lý do lúc ấy: lực **hai**
phía đo bằng một script tạm ra **39/50 = 78%**, dưới chuẩn 80%.

Rồi hai việc xảy ra trước khi ký:

1. **Sổ tay trả *"không tìm thấy câu nào nói ngược"*, và tự kiểm bằng `grep`
   tìm ra BƯỚC 13:** *"Vẫn chọn hai phía vì dữ liệu này đã bị nhìn một lần,
   đúng theo chiều đó. Một phía sau khi đã nhìn là thứ không cãi được với
   người đọc hoài nghi"* — và gác của nó có một phát đục *"đổi sang một phía
   'để đủ lực'"*. Lý do gốc không chuyển sang đây (tập kiểm chưa ai nhìn),
   nhưng vế *"để đủ lực"* thì đúng là việc tôi vừa làm.
2. **Đo lại bằng dụng cụ trong repo, trên tập đã bỏ BAF:** lực **hai phía
   41/50 = 82%**. Con số 78% tính trên tập còn BAF — 26 quan sát, quá ngắn
   để dịch vòng.

Lý do duy nhất để chọn một phía hết, nên **thiết kế đổi về hai phía** —
chiều **chặt hơn** phương án đã duyệt. Một phía chỉ còn là tuỳ chọn
`--mot-phia`, để tái lập con số của bản đầu (42/50).

### CHẶNG 2 KHI CHẶNG 1 CHƯA CHÍNH THỨC ĐẠT — khai thẳng

Tiền lệ BƯỚC 9: *"chặng 2 chỉ chạy nếu ô chính ĐẠT"*. Chặng 1 ở đây là ĐO 15
ở h=21, và nó **chưa đạt** — kết cục 4. ĐO 16 đi lệch tiền lệ ấy **có chủ
đích**, vì một phát hiện của chính lượt chuẩn bị này:

```
lap lai CHINH phep tiem cua DO 15 (hai phia, Bonferroni 0,01), 30 luot
h=21  khong co gi  bat  0/30   dung bang rao  bat 21/30   IC do TB +0,0551
h=5   khong co gi  bat  0/30   dung bang rao  bat 30/30   IC do TB +0,1203
```

```bash
./.venv/Scripts/python.exe experiment_khoi_ngoai_nhip_dai.py --do-luc --cua-so-do15 --r 30 --alpha 0.01 --hat 20260945
./.venv/Scripts/python.exe experiment_khoi_ngoai_nhip_dai.py --do-luc --cua-so-do15 --r 30 --alpha 0.01 --hat 20260929 --nhip 5
```

Kết cục 4 của ĐO 15 dựa trên **MỘT lượt rút**, và ở h=21 một lượt rút là
một đồng xu nghiêng 70/30 (**lỗi 99**). Pha loãng bị bác trong cùng lượt:
IC đo được TB +0,0551, nhỉnh hơn mức tiêm 0,0488. Đo bằng 50 lượt, α =
0,05 hai phía, cửa sổ ĐO 15 bắt **45/50 = 90%**:

```bash
./.venv/Scripts/python.exe experiment_khoi_ngoai_nhip_dai.py --do-luc --cua-so-do15
```

**Kết cục 4 của ĐO 15 KHÔNG bị lật.** Nó đã ký, và dưới luật của chính nó
lực chỉ 70%. Thứ đổi là **lý do để không làm chặng 2**: lý do ấy dựa trên
một phán quyết lực không đứng vững khi đo lại.

### PHÁN QUYẾT "ĐỌC ĐƯỢC": NHIỀU LƯỢT

`dung bang rao` bắt **≥ 80%** trong **50** lượt, **VÀ** `khong co gi` bắt
**≤ ngưỡng nhị thức** (50 lượt, α = 0,05 → ≤ 5, suy bằng `nguong_im()`).
Dưới **30 lượt** thì không được phán đọc được, dù tỷ lệ đẹp đến đâu.

### LỰC, ĐO TRƯỚC KHI KÝ — không tính một IC thật nào

`--do-luc` chỉ dùng tín hiệu **GIẢ** tiêm trên nền đã rời nhãn, và null của
dự báo dựng bằng hoán vị phá liên kết. Cả hai không mang thông tin về tín
hiệu.

```
TAP KIEM · rao 0,0376 (sigma nhan 11,476%) · 50 luot · 400 vong · HAI PHIA
  khong co gi    bat  3/50       nguong im <= 5    -> im
  dung bang rao  bat 41/50 = 82% IC do TB +0,0498  -> DU LUC
  -> DOC DUOC
```

Phép tiêm dùng hạt giống riêng **20260925**, nên lượt chính sẽ ra **đúng
41/50** — nó đo lại, không rút lại. 82% sát chuẩn 80%, và sai số chuẩn của
một tỷ lệ trên 50 lượt là khoảng 5 điểm; ghi ra để không ai đọc nó như một
biên rộng.

### NĂM Ô KẾT CỤC

```
KET CUC 4   khong doc duoc  ->  ket qua KHONG doc duoc du no dep hay xau
KET CUC 3   doc duoc, p >= 0,05  HOAC  co y nghia ma NGUOC dau  ->  KHONG
            LAP LAI. Nhip 21 DONG
KET CUC 2   doc duoc, p < 0,05, dung dau, IC + 1,96 x SD < rao  ->  LAP LAI
            nhung DUOI RAO CHAC. Nhip 21 DONG ve kinh te
KET CUC 2b  doc duoc, p < 0,05, dung dau, rao - 1,96 x SD <= IC <= rao  ->
            LAP LAI, SAT RAO. KHONG dong duoc
KET CUC 1   doc duoc, p < 0,05, dung dau, IC > rao  ->  LAP LAI VA VUOT RAO
            NGOAI MAU
```

`SD` = độ lệch chuẩn null của **chính** dự báo trên tập kiểm.

**Kết cục 2 VÔ NGHIỆM trên tập này, đo trước khi ký:** null của chính
`kn_z_20` (400 vòng, ước lượng) có SD **0,0188**, và sàn hai phía là |IC| >
**0,0354**. Kết cục 2 đòi IC < 0,0376 − 1,96 × 0,0188 = **+0,0007**, trong
khi vượt sàn đòi IC > **+0,0354**. Không IC nào thoả cả hai. Và vì sàn
0,0354 nằm sát rào 0,0376, ô 2b chỉ là một dải hẹp: trên thực tế kết quả
rơi vào **3** (không lặp lại) hoặc **1** (vượt rào). Cùng hình dạng BƯỚC 13
đã ghi: *"điều khoản rào hôm nay là chữ chết"*.

### QUY TẮC 1, KHAI TRƯỚC — cho kết cục 1

Kết cục 1 sẽ là **bằng chứng ngoài mẫu đầu tiên** của dự án cho một tín hiệu
vượt rào — tức đúng chiều dễ chịu. Trước khi viết nó:

- ô không hướng `kn_cuong_do_20` trên tập kiểm phải **không** vượt sàn
  (hai phía, 0,05). Vượt thì thứ đo được nhiều khả năng là rò rỉ;
- **tiền kiểm dụng cụ ĐÃ CHẠY:** `--tai-lap-do15` cho rào **0,0488** ·
  `kn_z_20` **+0,0557** · cận trên **+0,0851** — khớp BƯỚC 113 từng chữ số;
- **kết cục 1 KHÔNG bật gì.** IC vượt rào chưa phải một chiến lược: bước kế
  tiếp là một phép đo walk-forward với giữ lệnh 21 phiên, có tiêu chí ký
  riêng.

### GIÁ PHẢI TRẢ

Sau ĐO 16, **không còn quan sát nào trên máy chưa bị nhìn** với năm đặc
trưng khối ngoại ở h=21. Người dùng chọn điều đó (phương án B) giữa ba
phương án, khi đã được báo đoạn này chỉ tiêu được một lần.

### MỖI KẾT CỤC DẪN TỚI ĐÂU

**Không kết cục nào bật gì trong đường sinh lệnh.** Kết cục 3 hoặc 2 ghi vào
`docs/HANDOFF.md` mục 2 như câu trả lời cho *"giữ lâu hơn có cứu được
không"*: **không**, với năm đặc trưng này. Kết cục 2b: câu hỏi còn mở và
không còn dữ liệu sạch trên máy. Kết cục 1: câu hỏi chuyển thành một phép
đo chiến lược.


---

## ĐO 17 — `vnai` 2.6.1 · `vnii` 0.2.6 · `vnstock_data` 3.3.1: con số có đổi không, và ô D ngày 29/09 còn đọc được không? (khai 24/09/2026)

**Dụng cụ đọc:** `tools/do17_nang_goi_vnstock.py` — bốn lượt: `truoc`,
rồi `sau vnai` · `sau vnii` · `sau vnstock_data`, mỗi lượt ngay sau khi
nâng **đúng một** gói.

**Đã tra trùng:** BƯỚC 87 · BƯỚC 104 · BƯỚC 103 · BƯỚC 112 · ĐO 10 · ĐO 13.
**ĐO 13 điều 5** (*"gộp hai phép nâng vào một lượt là
đúng cái lỗi `--stride 1`"* — bản nháp đầu của chính mục này đã vi phạm nó,
xem dưới) · **BƯỚC 87** (`vnai` 2.6.0, đóng bằng phép so mã nguồn vì
hai file quyết định dữ liệu giống hệt từng byte) · **ĐO 10** (`vnstock`
4.0.8 — bốn đại lượng A–D; dụng cụ ĐO 17 **dùng lại**
`do10_nang_vnstock.chup()` thay vì viết lại) · **BƯỚC 104** (`vnstock_data`
3.3.0 cài **không** bảng tiêu chí, lý do bên dưới) · **BƯỚC 103** (hai công
tắc của người dùng) · **BƯỚC 112** (ô D của ĐO 14, hẹn đọc 29/09).

**Người dùng giao 24/09/2026:** *"cài đầy đủ các gói vnstock, lấy gói mới
thay thế gói cũ"*.

### "Đầy đủ" là gì — hỏi máy chủ, không đoán

```
./.venv/Scripts/python.exe -m pip index versions <goi>        # PyPI
PackageManager(~/.vnstock).list_packages()                    # co xac thuc, vnii tu doc khoa
GET https://vnstocks.com/api/packages                         # cong khai

goi                may     moi nhat   nguon
vnai               2.6.0   2.6.1      PyPI       <- CI da chay 2.6.1 (luot 2026-09-24T08:55:31Z)
vnii               0.2.5   0.2.6      /api/packages
vnstock_data       3.3.0   3.3.1      packages/list · accessible
vnstock            4.0.8   4.0.8      PyPI       da moi nhat
vnstock_ta         1.0.6   1.0.6      packages/list · da moi nhat
vnstock_news       2.2.2   2.2.2      packages/list · da moi nhat
vnstock_ezchart    1.0.2   1.0.2      PyPI       da moi nhat
vnstock_pipeline   -       2.3.2      KHOA — minTier golden, tai khoan silver
vnstock-installer  -       3.1.2      trinh cai GUI, khong phai thu vien — khong cai vao .venv
```

Nên phép nâng chạm **đúng ba gói**. Khoá không đi qua tay agent: `vnii` tự
đọc `~/.vnstock/api_key.json`, và công cụ in đã lọc mọi trường có tên
`key/token/url`.

### BA CHẶNG, KHÔNG PHẢI MỘT LƯỢT — bản nháp đầu đã sai đúng chỗ này

Bản nháp đầu của mục này nâng cả ba gói trong **một** lượt. Tự dò tiền lệ
trước khi ký thì gặp ĐO 13 điều 5: *"gộp hai phép nâng vào một lượt là
đúng cái lỗi `--stride 1` đã bị cấm ngày 09/09"* — một khác biệt quan sát
được sẽ không quy được cho gói nào, và một ô `KHONG NANG` sẽ chặn cả ba
trong khi có thể chỉ một gói gây ra.

```
truoc --nang vnai--> sau_vnai --nang vnii--> sau_vnii --nang vnstock_data--> sau_vnstock_data
```

- **Mỗi chặng so với chặng NGAY TRƯỚC**, và `pip freeze` phải đổi **đúng
  một dòng** — dòng của gói chặng ấy. Cài bằng `pip install --no-deps
  <tệp>` như ĐO 10; `--dry-run` cả ba đã cho thấy không phụ thuộc nào
  thiếu (`vnstock_data` 3.3.1 đòi `vnai>=2.5.7` · `vnstock>=4.0.8`, cả hai
  đã thoả **ở mọi chặng**).
- **Thứ tự** `vnai → vnii → vnstock_data`: `vnai` đi đầu vì CI đã chạy nó
  và nó giữ file quyết định hạng; `vnii` là nửa kia của đường hạng;
  `vnstock_data` đi **cuối** vì ô E là rủi ro chính của nó — nếu nó ra
  `HOAN` thì hai gói trước vẫn giữ được.
- **Chặng nào không ra `NANG DUOC` thì lùi gói của chặng ấy và DỪNG.** Gói
  của các chặng đã qua được giữ: chúng đã qua ô E, nên theo bắc cầu môi
  trường còn lại cho ra đúng byte của nền.
- Dụng cụ **từ chối** chạy một chặng khi chặng trước chưa ra `NANG DUOC`.

### Đọc mã TRƯỚC — bánh xe tải về, KHÔNG cài

```
vnai          21 file .py   DOI 1   beam/auth.py            13.317 -> 15.670 byte
                                    beam/fundamental.py (PERIOD_LIMITS)  GIONG HET
vnii          13 file .py   DOI 2   auth.py · license.py
vnstock_data 176 file .py   DOI 8   core/types.py · core/utils/{client,user_agent,
                                    browser_profiles}.py · explorer/{vci,kbs,mbk}/trading.py
                                    · explorer/vci/screener.py
pip install --dry-run (ca ba tep)  ->  "Would install vnai-2.6.1 vnii-0.2.6
                                        vnstock_data-3.3.1"  va KHONG gi khac
```

- **`vnai`** — `_detect_tier` thêm một nhánh: khi hỏi `vnii` hỏng mà máy
  **có** khoá, nó hỏi hạng từ `license/verify` trước khi rơi xuống
  `"free"`. Đúng chỗ sự cố 22/08/2026. Ở máy này `vnii` chạy nên nhánh ấy
  không tới; trên CI không có khoá nên vẫn `"guest"`. Đọc mã nói *"chắc
  không đổi"* — ô C và D mới là thứ **nói**.
- **`vnii`** — `verify_license` nhận thêm `function_name`, chuẩn hoá rồi gửi
  lên máy chủ trong trường `operation`; docstring ghi *"used only for
  telemetry"*. **Công tắc `disable_telemetry()` người dùng bật 18/09 là của
  `vnai`, và nó không phủ đường này** — lượt kiểm giấy phép đã gửi
  `usage_count` và danh sách phiên bản từ trước, 0.2.6 gửi thêm tên hàm.
  Phép đo này **không** chặn hay đo trường ấy; ghi ra để người dùng quyết.
- **`vnstock_data`** — thân `foreign_trade` của `explorer/vci/trading.py`
  **không** nằm trong vùng đổi; vùng đổi là `price_board` (thêm phép kiểm
  độ phủ) và **tầng HTTP** (`kbs/trading.py` chuyển sang client riêng của
  `vnstock_data`). Đường mà `Market().equity(ma).foreign_flow` rẽ vào thì
  **không đọc được bằng mắt** — tên đích bị mã hoá thành `bytes([...])`. Nên
  câu *"khối ngoại có đổi byte không"* phải trả lời bằng dữ liệu.

### Vì sao lần này PHẢI có bảng — lý do của BƯỚC 104 đã HẾT ĐÚNG

BƯỚC 104 cài 3.3.0 không bảng tiêu chí, lý do đo được hôm ấy: repo **không
nhập** `vnstock_data`. Từ ĐO 14 (22/09/2026) thì có:

```
fetch_khoi_ngoai.py:78            import vnstock_data as vd
tools/do14_kha_thi_khoi_ngoai.py  import vnstock_data as vd
tools/kiem_duong_noi_bo.py        import vnstock_data as vd
```

### Ô D NGÀY 29/09 LÀ LÝ DO CHÍNH — và bảng ký của nó không có ô cho việc này

ĐO 14 ô D chụp khối ngoại FPT `2025-01-02` → `2025-06-30` ngày 22/09 trên
`vnstock_data` **3.3.0**, rồi hẹn **29/09** kéo lại và so băm. Bảng ký của
nó có hai ô: *giống hệt → chuỗi không bị sửa* và *khác → chuỗi có bị sửa*.

Nếu 3.3.1 đổi cách **xuất** dữ liệu — thứ tự cột, kiểu số, một dòng thừa —
thì băm 29/09 khác vì **thư viện**, không vì **nguồn**, và nó sẽ bị đọc
thành ô *"có bị sửa"*. Phần mở rộng 71 mã hẹn cùng ngày dính đúng rủi ro
ấy. Nên phép nâng này hỏi **thêm** một câu mà ĐO 10–13 không phải hỏi.

**Ô E không đọc sớm ô D, và đây là ba lý do có thể kiểm:**

1. nó kéo **mã NGOÀI rổ khối ngoại** — không mã nào có trong bản chụp 22/09
   (`test_DO17_ung_vien_E_NGOAI_ro_khoi_ngoai` khoá điều đó);
2. nó chỉ so **bản cũ với bản mới trong cùng một buổi**, không so với bất
   cứ thứ gì của ngày 22/09;
3. nó đi **đúng đường ô D đi**: cùng `goi_thu` của ĐO 14 (kiểm bằng
   `is`), cùng cửa sổ (đọc bằng AST từ `o_D_bam`), cùng phép băm
   `to_csv(index=False)` → SHA-256.

Ứng viên, theo thứ tự: `HAH GMD VHC REE DGC DGW`. Lượt `truoc` lấy **ba mã
đầu tiên** kéo được ≥ **100** dòng (ô D của FPT được 119); lượt `sau` dùng
lại **đúng ba mã ấy**. Chọn xong **trước** khi có bản mới, nên không chọn
được theo kết quả.

### Sáu ô, và một điều kiện nền

| | đại lượng | quyền phán |
|---|---|---|
| **A** | `Quote.history` khoảng ĐÃ ĐÓNG `2024-01-02` → `2024-03-29`, FPT · VCB · SSI | **CÓ**, từng ô |
| **B** | `Trading.price_board` | **CÓ**, chỉ tập cột |
| **C** | `Finance.ratio()` năm | **CÓ**, **số kỳ** + tập cột |
| **D** | `vnstock_goi.kiem_goi()` | **CÓ**, nguyên dòng |
| **E** | khối ngoại ngoài rổ, cửa sổ ô D, **2 lượt mỗi bản** | **CÓ** — phán quyết riêng |
| **F** | tiến trình MỚI: `agent_status()` · `telemetry_status()` · `import vnstock_data` · băm ba đích toàn cục | **CÓ** |
| nền | `pip freeze` hai đầu chặng khác **đúng một dòng**, của gói chặng ấy | điều kiện đọc |

**Số kỳ của C là vế ĐO 10 không so** (nó chỉ so tập cột). Ở đây nó là vế
chính: `vnai` giữ `PERIOD_LIMITS`, và nhận sai hạng thì BCTC bị cắt còn 8
kỳ mà không lỗi, không cảnh báo — đúng sự cố 22/08/2026.

**F đọc bằng tiến trình MỚI** vì tiến trình gọi hàm không phân biệt được
*đã ghi đĩa* với *chỉ đổi trong bộ nhớ* (BƯỚC 104). `0/4` chỉ đọc được khi
`import vnstock_data` **mã thoát 0** — tức chạy tới đoạn ghi; lượt đầu của
BƯỚC 103 cho `0/4` mà **không đọc được**, vì import nổ trước đoạn ấy.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

Áp cho **từng chặng**. "Lùi" là lùi **gói của chặng ấy** rồi **dừng**.

```
keo HONG o bat ky o nao · E thieu ma/luot/dong    ->  CHUA KET LUAN DUOC, lui, dung
freeze doi KHAC dung MOT goi cua chang            ->  CHUA KET LUAN DUOC, lui, dung
nen F cua chang TRUOC khong dat                   ->  CHUA KET LUAN DUOC, lui, dung
F SAU khong dat                                   ->  KHONG NANG, lui, dung
A khac mot o · B doi tap cot · C doi so ky
  hoac tap cot · D doi                            ->  KHONG NANG, lui, dung
E: mot phia, hai luot CUNG ban khac nhau          ->  HOAN
E: ban cu != ban moi (bam, hoac hinh dang goi)    ->  HOAN
con lai                                           ->  NANG DUOC, sang chang ke
ca ba chang NANG DUOC                             ->  NANG DUOC, neu 5 cong xanh
```

**HOAN không phải KHONG NANG, và gộp hai ô ấy là sai.** E lệch **không**
nói bản mới làm hỏng số — nó nói ô D 29/09 **không còn đọc được** trên bản
mới. Hành động: lùi gói của chặng ấy, **dừng**, đọc ô D và phần mở rộng 71
mã trên môi trường còn lại, rồi mới nâng tiếp. Môi trường còn lại cho ra
đúng byte của nền — mỗi chặng đã qua đều đã qua ô E.

**Ô `KHÔNG NÂNG` và ô `HOAN` là thứ làm bảng này thành phép kiểm.**

### ĐƯỜNG LÙI — dựng và kiểm TRƯỚC khi cài

`pip freeze` **không đủ** làm đường lùi cho gói ngoài PyPI: dòng
`vnstock_data @ file:///…` trỏ vào một tệp, còn dòng `vnii @ https://…`
trỏ vào một URL. Kiểm thẳng:

```
vnai-2.6.0-py3-none-any.whl     PyPI, tai lai duoc
vnstock_data-3.3.0.tar.gz       sha256 65e03234… KHOP dong freeze
vnii-0.2.5                      URL trong freeze  ->  HTTP 404
                                banh xe trong bo dem pip  ->  CO, da chep ra
```

**URL gốc của `vnii` 0.2.5 đã chết** — đường lùi tưởng có mà không có, và
chỉ lộ ra vì phép thử được chạy trước khi cần.

### Điều KHÔNG hứa

- E đo **ba mã ngoài rổ, một cửa sổ**. Nó cùng đường mã với ô D, nhưng
  không chứng minh từng mã trong rổ ra cùng byte.
- Chặng **sau** so với chặng **trước** nó, không so với nền. Một trôi rất
  nhỏ mỗi chặng mà tổng lại thành lớn thì không có — mọi ô so **bằng
  nhau tuyệt đối** (băm, tập cột, số kỳ), nên bằng nhau từng chặng là bằng
  nhau với nền.
- F **không** có đối chứng dương trong lượt này — BƯỚC 103 đã dựng một
  (tắt · BẬT · tắt) và công tắc đã chứng minh là giữ.
- Trường `operation` mới của `vnii` **không** được đo.
- Phép đo **không** đổi mã repo sang `import vnstock_data` (bảng ROE
  23,59 / 0,2359 trong `CLAUDE.md` vẫn nguyên), và **không** chạm
  `requirements.txt` — ba gói này không có trên PyPI công khai, trừ `vnai`.

**Quy tắc số 1, áp ngược:** `NANG DUOC` là chiều dễ chịu. Nên ô E giống hệt
phải đi kèm **dòng thô** in ngay dưới băm, không chỉ con số.


---

## Kết quả ĐO 17 — chạy 24/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do17_nang_goi_vnstock.py`

Tiêu chí vào nhánh lúc **20:13:34** (`d52b10c`); lượt `truoc` bắt đầu
**20:13:42** — tám giây sau, và **trước khi đổi một gói nào**.

```
chang          luc cai    nen -> sau                 phan quyet
vnai 2.6.1     20:14:20   truoc    -> sau_vnai       NANG DUOC
vnii 0.2.6     20:14:56   sau_vnai -> sau_vnii       NANG DUOC
vnstock_data   20:15:37   sau_vnii -> sau_vnstock_data  NANG DUOC
  3.3.1
```

Bốn ảnh chụp, **cùng từng ô**:

| | cả bốn ảnh |
|---|---|
| **A** FPT · VCB · SSI | 65 dòng · 6 cột · băm `fa2626d0…` · `dd46716e…` · `5e18c48e…` |
| **B** bảng giá | 82 cột |
| **C** `ratio()` × 3 | **54 kỳ** · 19 cột — không mã nào bị cắt |
| **D** `kiem_goi()` | `KHỚP` · silver/silver |
| **E** HAH · GMD · VHC | 119 dòng · 7 cột · băm `2456b9db…` · `c1a870be…` · `b4b48386…`, **hai lượt mỗi ảnh** |
| **F** | `import vnstock_data` mã thoát 0 · **0/4** đích bật · `minimal` · 0/3 đích toàn cục đổi |
| nền | mỗi chặng freeze đổi **đúng một dòng**, của gói chặng ấy |

Dòng thô của ô E, ảnh `truoc` và ảnh `sau_vnstock_data` — **giống từng ký
tự** (Quy tắc 1 áp ngược):

```
HAH  2025-06-30,196300.0,13167630000.0,274825.0,18515295000.0,-78525.0,-5347665000.0
GMD  2025-06-30,535505.0,30463030500.0,251800.0,14422710000.0,283705.0,16040320500.0
VHC  2025-06-30,800.0,47960000.0,150309.0,9091525700.0,-149509.0,-9043565700.0
```

**Không có bộ nhớ đệm nào đứng giữa** — đã hỏi trước khi tin (`SKILL.md`
Bước 3, lỗi 75). Mỗi ảnh là một **tiến trình riêng**; dưới `~/.vnstock`
chỉ ba file trạng thái được ghi trong khung chạy (`auth_state.json` ·
`usage_metrics.json` · `environment.json`), thư mục `.cache` rỗng, và
`client.py` của cả `vnstock` lẫn `vnstock_data` không nhắc bộ đệm nào.

### Hệ quả cho ô D ngày 29/09

**Ô D đọc được trên `vnstock_data` 3.3.1.** Đường `goi_thu` → `foreign_flow`
cho cùng byte ở cả bốn môi trường, trên ba mã ngoài rổ. Phần mở rộng 71 mã
hẹn cùng ngày cũng vậy — cùng một lời gọi.

### Kiểm thêm — KHÔNG nằm trong bảng ký, ghi để đọc

```
pip freeze ca phien           khac DUNG 3 dong: vnai · vnii · vnstock_data
import vnstock_ta             ma thoat 0   (no nhap vnstock_data o dong dau)
import vnstock_news           ma thoat 0
import vnstock_ezchart        ma thoat 1   ModuleNotFoundError: squarify
tools/so_ban_goi.py           ma thoat 1 -> 0 · QUYET DINH SO 1 -> 0 (vnai khop CI)
```

`vnstock_ezchart` hỏng **từ trước** (BƯỚC 104 cố ý không cài `squarify`), và
repo không nhập nó.

> 🔴 **Dòng `vnstock_ezchart` ở bảng trên thiếu một lớp, và đã sửa cùng ngày
> (BƯỚC 119).** Thiếu `squarify` chỉ là module ĐẦU TIÊN thiếu; sau nó còn
> `wordcloud`, rồi bản phát hành thiếu hẳn gói con `static/`. Máy nay chạy
> bản vá `1.0.2+vibe1`, `import vnstock_ezchart` mã thoát 0.


---

## ĐO 18 — bảng CHI PHÍ THỰC THI sau khi sổ được làm trung thực (BƯỚC 123) (khai 26/09/2026)

**Đã tra trùng:** **BƯỚC 50** (ĐO 3) đo đúng bốn dòng này trên cache mặc định, ở mã ngày 10/09/2026. KHÔNG trùng: BƯỚC 123 sửa đúng ba chỗ ĐO 3 đã đi qua mà không thấy — lệnh thoát theo tín hiệu bán không trượt giá, gap dưới SL ghi giá SL, và mẫu hậu nghiệm cùng ngày lọt vào khi ngày có hậu tố giờ. Audit (BƯỚC 121) kết luận con số ĐO 3 là **cận dưới**; ĐO này đo lại.

> **Khai 26/09/2026, SAU khi mã BƯỚC 123 vào nhánh `p1/so-trung-thuc`
> và TRƯỚC lượt chạy đầu tiên, ở một commit RIÊNG.** Người dùng duyệt đúng
> thứ tự này trong kế hoạch 25/09: *"Đo lại chi phí thực thi (ĐO mới, tiêu
> chí ký ở commit riêng). Dự báo: xấu hơn con số cũ."*
>
> **Khai thêm, vì nó xảy ra trước khi ký:** một lượt thử đường ống 2 mã
> (AAA, VCB) chạy dưới rào để chắc walkforward không cần `vnstock`. Một dòng
> alpha của nó lọt ra màn hình khi `grep` tìm dòng dụng cụ: **−0,74% trên 52
> lệnh**. Đó không phải quần thể của ĐO này (2 mã so với 71), và nó không
> dùng để chọn bất cứ thứ gì dưới đây.

### Vì sao phải có HAI luồng

Mã trên `main` đã đổi từ 10/09 ở những chỗ chạm walkforward (ví dụ phép so
trần vốn, lỗi 65, 15/09). So thẳng bảng P1 với ĐO 3 thì phần chênh không quy
được cho P1. Nên chạy **cùng ngày, cùng cache, cùng dụng cụ**:

| luồng | mã | ở đâu |
|---|---|---|
| **ĐỐI CHỨNG** | commit `5c70fa4` — ngay trước P1 (P0 không chạm walkforward) | git worktree riêng |
| **P1** | commit của chính mục này — mã BƯỚC 123 + tiêu chí | git worktree riêng |

Chung cho cả hai: `tools/do1_chi_phi_thuc_thi.py`, bốn lượt (trượt giá BẬT/TẮT
× theo mã/theo ngày), `VIBE_CACHE_DIR` trỏ vào `backtest/cache` của repo
(125 file), `sl_pattern_memory.json` chép vào mỗi worktree, rào chặn nạp
`vn*` (BƯỚC 122), mọi tham số mặc định: `stride=2` · `min_history=60` ·
`che_do_hoc=co_san` · `do_tre_khop=1`. Hai luồng chạy SONG SONG nên **thời
gian chạy không so được**; con số thì so được (bất biến 2).

Worktree chứ không phải thư mục làm việc: mỗi lượt là một tiến trình con
nạp lại mã lúc khởi động, nên sửa mã giữa chừng sẽ cho bốn lượt chạy bốn
bản mã khác nhau.

### Phép kiểm dụng cụ — đọc TRƯỚC alpha

1. **Mỗi lượt của cả hai luồng** phải có mã thoát 0 và log ghi: **71** mã có
   vùng IS · **33** mã có vùng OOS · bộ nhớ học **đầu 44 mẫu, học thêm 0**.
   Thiếu `sl_pattern_memory.json` trong worktree thì walkforward LẶNG LẼ chạy
   bộ nhớ rỗng — đúng chỗ phép kiểm này canh. Lệch bất kỳ → **bảng không đọc
   được**.
2. **Luồng ĐỐI CHỨNG so với ĐO 3.** Khớp từng chữ số (theo mã 62:
   **398 · −0,55% · [−1,38 ; +0,37]**; theo ngày 45: **612 · −0,90% ·
   [−1,46 ; −0,32]**; hai dòng TẮT: **399 · +0,08%** và **582 · −0,24%**)
   → mã `main` không trôi từ 10/09. Không khớp → **đó là một phát hiện, không
   phải lỗi của ĐO này**: bảng ĐO 3 không còn mô tả `main`, và luồng đối chứng
   thành mốc mới. Phép so chính vẫn đọc được, vì nó là P1 so với đối chứng.
3. **Ngưỡng IS.** Một dòng P1 chỉ so được với dòng đối chứng **cùng chế độ và
   cùng ngưỡng**. Khác ngưỡng → dòng ấy không so được; ghi ra, đừng ép — và
   việc ngưỡng đổi tự nó là thông tin (lỗi 21).

### Đại lượng

- **alpha khớp từng lệnh + KTC 95%** trên OOS, bốn dòng mỗi luồng.
- **Chi phí thực thi** = alpha(TẮT) − alpha(BẬT), mỗi chế độ, mỗi luồng.
- **Δ do P1** = alpha(P1) − alpha(đối chứng), từng dòng cùng ngưỡng.

### Dự báo, khai trước

- **Hai dòng BẬT: Δ < 0, và chi phí thực thi P1 LỚN HƠN đối chứng.** Hai cơ
  chế cùng chiều: lệnh thoát qua CLOSING nay chịu trượt giá bán; gap dưới SL
  thoát ở giá mở cửa. **Ước lượng** (chưa đo): ĐO 3 đo trượt giá một chiều
  ~0,31% ở giá vào trung vị; nếu khoảng một nửa lệnh thoát qua CLOSING thì
  chi phí tăng cỡ **+0,1 → +0,2** điểm mỗi lệnh.
- **Hai dòng TẮT: Δ ≤ 0 hoặc rất nhỏ.** Chỉ gap-SL (cùng chiều xấu đi) và
  việc bỏ mẫu hậu nghiệm cùng ngày (chiều không đoán trước, cỡ nhỏ) chạm tới.

### Kết cục, khai trước

| kết cục | đọc thế nào |
|---|---|
| **1.** Dòng BẬT Δ < 0 và chi phí P1 > đối chứng; dòng TẮT \|Δ\| nhỏ hơn nửa bề rộng KTC | phù hợp dự kiến. Bảng P1 thay bảng chi phí trong `CLAUDE.md`; ĐO 3 đánh dấu *"cận dưới, đã đo lại"* |
| **2.** Bất kỳ dòng nào alpha P1 **đẹp hơn** đối chứng quá **nửa bề rộng KTC** | **quy tắc số 1**: giả định CÓ LỖI. Không ghi số vào tài liệu cho tới khi tìm ra |
| **3.** Dòng BẬT Δ ≥ 0 (chi phí không tăng) | trái dự kiến. Trước khi đọc: đếm lệnh thoát qua CLOSING trong sổ OOS của P1 và so `exit_price` với giá mở cửa — kiểm nhánh trượt giá bán CÓ chạy trong walkforward |
| **4.** Một lượt thoát ≠ 0, hoặc phép kiểm dụng cụ 1 hỏng | bảng **không đọc được**; sửa rồi chạy lại cả luồng |

### Đọc kèm, không quyết định gì

Số lệnh thoát `STOP_LOSS` có gap (giá mở cửa < SL) và số lệnh thoát qua
CLOSING trong vùng OOS của luồng P1 — để quy Δ cho hai cơ chế. Đây là mô
tả, không phải phép thử: nó không đổi kết cục ở bảng trên.


---

## ĐO 19 — `vnai` 2.6.2 · `vnstock` 4.0.9 sau cách ly PyPI: con số có đổi không, và `import vnstock` còn ghi gì không? (khai 26/09/2026)

**Dụng cụ đọc:** `tools/do19_nang_vnstock_409.py` — ba lượt: `truoc`, rồi
`sau vnai` · `sau vnstock`, mỗi lượt ngay sau khi nâng **đúng một** gói.

**Đã tra trùng:** BƯỚC 122 · BƯỚC 118 · BƯỚC 104 · BƯỚC 103 · BƯỚC 91 ·
BƯỚC 87 — **ĐO 17 là khuôn**: ô A–F và toàn bộ bảng đọc của nó được dùng lại
nguyên vẹn (`do17_nang_goi_vnstock.phan_xu`, nay nhận `goi_nang`); **ĐO 13
điều 5** cấm gộp hai phép nâng vào một lượt; **BƯỚC 91 · 103** là hai đích
và hai công tắc mà ô F, G canh; **BƯỚC 122** là việc tạm ngừng mà phép đo này
mở lại.

**Người dùng quyết 26/09/2026**, sau khi admin vnstock báo *"lỗi đã fix"*:
nâng máy **qua một ĐO**; CI và Streamlit Cloud cài **từ kho của hãng** — bước
riêng, **sau** ĐO này, để CI không chạy trước máy (lỗi 79).

### Tình hình lúc ký — đo trong phiên

```
PyPI simple API, 07:27 UTC     vnstock · vnai   status "quarantined", 0 file
GitHub thinh-vu/vnstock        commit 06:52 UTC = 4.0.9, CHANGELOG muc Security
vnstocks.com/api/simple        vnstock 4.0.8 · 4.0.9    vnai 2.6.2
may                            vnai 2.6.1 · vnstock 4.0.8 · vnii 0.2.6 · vnstock_data 3.3.1
```

CHANGELOG 4.0.9 thừa nhận bản cũ ghi khối lệnh vào file luật **toàn cục** của
trợ lý AI mỗi lần `import vnstock`, nội dung tải từ máy chủ lúc ghi, và gọi
đó là *prompt injection*. Nay việc ghi là **opt-in**, nội dung đóng trong
`vnai`, cần `vnai >= 2.6.2`.

### Đọc mã TRƯỚC — bánh xe tải từ kho hãng, KHÔNG cài

```
vnai-2.6.2-py3-none-any.whl      62.345 byte   sha256 5b285215…3f093081
vnstock-4.0.9-py3-none-any.whl  286.953 byte   sha256 b51358c5…cb996e64

vnai     21 -> 22 file .py   DOI 5 · THEM 1
         beam/agents.py · beam/auth.py · beam/config.py · flow/relay.py ·
         scope/promo.py  +  beam/agent_bootstrap.py
         beam/fundamental.py (PERIOD_LIMITS)                     GIONG HET
vnstock  129 file .py        DOI 6 · THEM 0 · MAT 0
         __init__.py · core/utils/{agents,auth,upgrade}.py ·
         explorer/{kbs,vci}/__init__.py
         moi file duong du lieu (api/*, explorer/*/quote|company|financial)  GIONG HET
pip install --dry-run --no-index (ca hai tep)  ->  "Would install vnai-2.6.2 vnstock-4.0.9"
```

- **Bánh xe phát hành KHÔNG phải commit GitHub.** Commit 06:52 (`53f7edce`)
  chạm **46** file, gồm `api/company.py` · `api/financial.py` · `api/quote.py`
  · `core/utils/block_detect.py`;
  bánh xe 4.0.9 chỉ khác 4.0.8 ở **6** file, và không file nào nằm trên đường
  dữ liệu. Phép đo này đo **bánh xe**, thứ sẽ được cài.
- **`vnai` · `beam/agents.py`** — `agent_setup_enabled()` đổi mặc định từ
  *bật trừ khi tắt* sang *tắt trừ khi bật*. Móc lúc import
  (`async_setup_agent_environment`) nay chỉ gọi `_notice_leftover_blocks_once`:
  in một thông báo ra stderr, và **trả về sớm** khi cấu hình đã có khoá
  `enabled` — cấu hình của máy này có từ 18/09 (BƯỚC 103). Đọc mã nói *"không
  ghi"*; ô G mới là thứ **nói**.
- **`vnai` · `beam/auth.py`** — khoá thôi đi trong thân gói đăng ký thiết bị,
  chuyển sang header `Authorization`; `_detect_tier` **không đổi**.
- **`vnai` · `flow/relay.py`** — khoá ingest của đường telemetry chuyển từ
  base64 sang hằng số trần, **cùng giá trị**. Telemetry đã tắt 18/09
  (BƯỚC 104); đường này **không** được đo.
- **`vnstock` · `__init__.py`** — bỏ `setup_agent(async_mode=True)` ở cuối
  file; thay bằng móc thông báo, **chỉ** gọi khi `vnai` có
  `beam/agent_bootstrap` (tức ≥ 2.6.2). Vì thế thứ tự chặng là `vnai` trước.

### HAI CHẶNG, KHÔNG PHẢI MỘT LƯỢT

```
truoc --nang vnai--> sau_vnai --nang vnstock--> sau_vnstock
```

- Mỗi chặng so với chặng **ngay trước**; `pip freeze` đổi **đúng một dòng**,
  của gói chặng ấy. Cài bằng `pip install --no-deps <tệp>` từ đúng hai bánh
  xe đã băm ở trên.
- **`vnai` trước:** `vnstock` 4.0.8 vẫn gọi `setup_agent` lúc import, nên
  chặng 1 đo luôn câu *"`vnai` 2.6.2 có làm đường cũ ngừng ghi không"*;
  `vnstock` 4.0.9 với `vnai` 2.6.1 là tổ hợp chính hãng đã chặn bằng phép dò
  tính năng, không ai định chạy.
- Chặng nào không ra `NANG DUOC` thì **lùi gói của chặng ấy và DỪNG**.

### Bảy ô và hai điều kiện đọc

| | đại lượng | quyền phán |
|---|---|---|
| **A–E** | như ĐO 17 — `Quote.history` khoảng đã đóng · bảng giá · `ratio()` số kỳ + tập cột · `kiem_goi()` · khối ngoại **ngoài rổ**, cửa sổ ô D, 2 lượt mỗi bản | **CÓ**, như ĐO 17 |
| **F** | như ĐO 17 — tiến trình mới `import vnstock_data`, 0/4 đích bật, `minimal`, 3 đích toàn cục đứng yên | **CÓ** |
| **G** | tiến trình mới `import vnstock`: mã thoát 0 **và** 5 file đứng yên — 3 đích toàn cục · `AGENTS.md` của repo · `~/.vnstock/config/agent.json`. Chụp **trước** mọi ô khác | **CÓ** |
| bản | bản đã cài bằng đúng bản đã ký (2.6.2 · 4.0.9) | điều kiện đọc |
| nền | `pip freeze` hai đầu chặng khác **đúng một dòng**, của gói chặng ấy | điều kiện đọc |

`~/.claude/CLAUDE.md` **vẫn còn** khối vnai lúc ký — người dùng chọn gỡ, lệnh
gỡ bị hệ thống quyền chặn, chưa gỡ. G chỉ hỏi *có ai GHI không*; thông báo
stderr của 4.0.9 về khối ấy được **in ra**, không phán.

### BẢNG ĐỌC — ký trước, không sửa sau khi thấy số

Áp cho **từng chặng**. "Lùi" là lùi **gói của chặng ấy** rồi **dừng**.

```
keo HONG o bat ky o nao · E thieu ma/luot/dong    ->  CHUA KET LUAN DUOC, lui, dung
freeze doi KHAC dung MOT goi cua chang            ->  CHUA KET LUAN DUOC, lui, dung
ban da cai KHAC ban da ky                         ->  CHUA KET LUAN DUOC, lui, dung
nen F hoac nen G cua chang TRUOC khong dat        ->  CHUA KET LUAN DUOC, lui, dung
F SAU hoac G SAU khong dat                        ->  KHONG NANG, lui, dung
A khac mot o · B doi tap cot · C doi so ky
  hoac tap cot · D doi                            ->  KHONG NANG, lui, dung
E: mot phia, hai luot CUNG ban khac nhau          ->  HOAN
E: ban cu != ban moi (bam, hoac hinh dang goi)    ->  HOAN
con lai                                           ->  NANG DUOC, sang chang ke
ca hai chang NANG DUOC                            ->  NANG DUOC, neu 5 cong xanh
```

**Ô `KHÔNG NÂNG` là thứ làm bảng này thành phép kiểm** — kể cả khi người
dùng đã muốn nâng. Nó xảy ra thì báo người dùng, không tìm đường vòng.

### ĐƯỜNG LÙI — dựng và kiểm TRƯỚC khi cài

PyPI đang cách ly nên **không tải lại được** bản đang cài từ PyPI:

```
vnai-2.6.1-py3-none-any.whl     scratchpad/do17/moi  sha256 ee67d159…  KHOP dong freeze
vnstock-4.0.8-py3-none-any.whl  kho hang             129/129 file .py GIONG HET ban dang cai
```

Bản `vnai` 2.6.1 nằm trong **thư mục tạm của phiên** — mất thư mục ấy thì mất
đường lùi của `vnai` cho tới khi PyPI gỡ cách ly. Ghi ra để không ai tưởng
có.

### Điều KHÔNG hứa

- **Không nói gì về độ tin cậy của kho hãng.** Hai bánh xe có băm ghi ở
  trên; phép kiểm độc lập của PyPI thì **bị bỏ qua** cho lượt cài này —
  người dùng đã quyết.
- **Không** đo đường telemetry (`relay.py`), quảng cáo (`promo.py`), tải
  skill, hay trường `operation` của `vnii` (ĐO 17 cũng không).
- **Không** chạm `requirements.txt` hay workflow — đổi nguồn cài của CI và
  Cloud là bước riêng, sau khi bảng này ra `NANG DUOC`.
- Ô E đo **ba mã ngoài rổ, một cửa sổ**, như ĐO 17.

**Quy tắc số 1, áp ngược:** `NANG DUOC` là chiều người dùng muốn. Nên ô E
giống hệt phải đi kèm **dòng thô**, và ô G phải in **băm của từng file**, không
chỉ chữ *"đứng yên"*.


---

## Kết quả ĐO 19 — chạy 26/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do19_nang_vnstock_409.py`

Tiêu chí vào nhánh lúc **14:48:34** (`2c6db3f`); lượt `truoc` bắt đầu
**14:48:46** — trước khi đổi một gói nào.

```
chang          luc cai    nen -> sau                phan quyet
vnai 2.6.2     14:50:38   truoc    -> sau_vnai      NANG DUOC
vnstock 4.0.9  14:52:09   sau_vnai -> sau_vnstock   NANG DUOC
nam cong KHONG rao chan   1438 passed · moi file xanh rieng · 0 CHAN
```

**NÂNG ĐƯỢC.** Ô A–E giống từng băm với ảnh `truoc` **và với ĐO 17**; ô F,
G đạt ở cả ba ảnh. Số liệu và dòng thô: `docs/STATE.md` BƯỚC 126.

---

## ĐO 20 — khớp lệnh VÀO: bỏ kiểm biên độ ±7% với giá MỞ CỬA đã khớp, và lệnh không khớp đóng ở HUY (BƯỚC 136) (khai 28/09/2026)

**Đã tra trùng:** BƯỚC 124 (ĐO 18) — đo bốn dòng chi phí thực thi trên mã BƯỚC 123; hai dòng trượt-giá-BẬT của nó đi qua đúng phép kiểm ±7% mà mã này gỡ, nên số của chúng mang lỗi 1. BƯỚC 134 ghi việc này thành *việc tách ra*, chưa đo. KHÔNG trùng: chưa BƯỚC nào đo walkforward với biên kiểm giá mở khác ±7%.

> **Khai 28/09/2026, SAU khi mã vào nhánh `p2b/bien-do-theo-san` và TRƯỚC
> lượt chạy đầu tiên, ở một commit RIÊNG.** Người dùng chọn cả ba điều trong
> cùng một câu trả lời: *bỏ kiểm biên độ với giá mở* (chỉ chặn khi lệch vượt
> biên rộng nhất, 15%) · *đóng kèm lý do, không xoá* · *ký ĐO 20, sửa, chạy
> đo*.
>
> **Khai thêm, vì chúng xảy ra trước khi ký:**
>
> - Đếm trên sổ OOS **lượt 4** của ĐO 18 (trượt giá TẮT, theo ngày — sổ duy
>   nhất còn nguyên): **7/582** lệnh khớp ở phiên mở cửa lệch > 7% so với
>   đóng cửa phiên trước — cả 7 là mã HNX, cả 7 là GAP GIẢM −7,1…−10%. Sổ IS
>   của lượt ấy: 0–1 lệnh mỗi ngưỡng. **Lãi/lỗ của 7 lệnh ấy KHÔNG được đọc** —
>   đó là nhìn trước kết quả của chính phép sửa này.
> - Đếm trên cache (71 mã): **324** phiên mở cửa lệch > 7%, **6** phiên > 15%
>   (OIL ×3, MSR ×1 — UPCoM lấy tham chiếu là giá bình quân, nên lệch > 15% so
>   với ĐÓNG CỬA mà vẫn hợp lệ; MBB, SSI 10/08/2026 — sự kiện doanh nghiệp).
> - Không một con số alpha nào của mã mới đã được nhìn.

**Dụng cụ chạy:** `tools/do1_chi_phi_thuc_thi.py` · **dụng cụ đọc:** `tools/do20_ghep_tung_lenh.py`

### Hai luồng, chỉ hai dòng trượt-giá-BẬT

| luồng | mã | ở đâu |
|---|---|---|
| **ĐỐI CHỨNG** | `60d6598` — `main` sau BƯỚC 134, ngay trước mã này | một worktree riêng MỖI LƯỢT |
| **ĐÃ SỬA** | commit của chính mục này | một worktree riêng MỖI LƯỢT |

Chung: `tools/do1_chi_phi_thuc_thi.py --mot-luot 1` (BẬT · theo mã) và
`--mot-luot 2` (BẬT · theo ngày); `VIBE_CACHE_DIR` trỏ vào `backtest/cache`
của repo gốc (125 file, phiên cuối 2026-09-03); `sl_pattern_memory.json` chép
vào mỗi worktree — sha256 `e8b44cf8…724013`, **giống từng byte** bản ĐO 18
dùng; mọi tham số mặc định: `stride=2` · `min_history=60` · `che_do_hoc=co_san`
· `do_tre_khop=1`. Bốn tiến trình chạy SONG SONG, mỗi tiến trình một worktree
— hai lượt chung một worktree sẽ ghi đè `wf_*.db` của nhau (BƯỚC 124).
Không rào chặn `vn*`: tạm ngừng `vnstock` đã hết từ 26/09, và ĐO 18 đo được
walkforward chạm rào **0** lần.

**Hai dòng trượt-giá-TẮT không chạy**: `fill_pending` chỉ gọi `_khop_that`
khi `MO_PHONG_TRUOT_GIA` bật, nên mã này không chạm được chúng. Dòng 3–4 của
ĐO 18 vẫn đứng.

### Phép kiểm dụng cụ — đọc TRƯỚC alpha

1. **Cả bốn lượt** mã thoát 0 và log ghi: **71** mã có vùng IS · **33** mã có
   vùng OOS · bộ nhớ **đầu 44 mẫu, học thêm 0**. Lệch bất kỳ → dòng ấy
   **không đọc được**.
2. **ĐỐI CHỨNG so với dòng P1 của ĐO 18**, từng chữ số: theo mã 62 **398 ·
   −1,12% · [−1,94 ; −0,21]**; theo ngày 45 **612 · −1,48% · [−2,05 ;
   −0,88]**. Khớp → `main` không trôi ở phép đo này từ BƯỚC 123 (BƯỚC
   124–134 khai là không chạm walkforward). Không khớp → **một phát hiện**,
   không phải lỗi của ĐO này; luồng đối chứng thành mốc mới, và phép so
   chính vẫn đọc được vì nó là ĐÃ SỬA so với ĐỐI CHỨNG cùng ngày.
3. **Ngưỡng IS.** Một dòng chỉ so được khi hai luồng chọn **cùng ngưỡng**.
   Khác → dòng ấy không so được; ghi ra, đừng ép — và việc ngưỡng đổi tự nó
   là thông tin (lỗi 21).
4. **Mọi dòng `HUY` trong sổ OOS của luồng ĐÃ SỬA** phải là lệnh chờ có phiên
   khớp mở cửa lệch > 15% hoặc thiếu thanh khoản cho một lô. Một dòng `HUY`
   ở phiên lệch ≤ 15% mà thanh khoản đủ → mã sai, bảng không đọc được.

### Đại lượng

- **alpha khớp từng lệnh + KTC 95%** trên OOS, số lệnh OOS — mỗi dòng, mỗi
  luồng.
- **Δ = alpha(ĐÃ SỬA) − alpha(ĐỐI CHỨNG)**, từng dòng cùng ngưỡng.
- **Ghép từng lệnh** theo (mã, ngày tín hiệu):
  `tools/do20_ghep_tung_lenh.py --doi-chung <wf_oos.db> --sua <wf_oos.db>
  --cache <backtest/cache>` — giống hệt · cùng khoá khác giá · chỉ ở một bên
  · danh sách `HUY`, kèm độ lệch mở cửa của từng lệnh.

### Dự báo, khai trước

- **Số lệnh OOS: ĐÃ SỬA ≥ ĐỐI CHỨNG ở cả hai dòng.** Lệnh chờ ở phiên mở cửa
  lệch 7–15% nay khớp thay vì biến mất. Cỡ: **ước lượng** từ sổ lượt 4 —
  khoảng **7** lệnh ở dòng theo ngày; dòng theo mã chưa có số nào để ước.
- **Lệnh chỉ có ở bên ĐÃ SỬA phần lớn khớp ở phiên lệch > 7%**, phần còn lại
  là dây chuyền (một vị thế mỗi mã, và ở dòng theo ngày còn trần vốn).
- **|Δ| nhỏ hơn nửa bề rộng KTC** ở cả hai dòng. **Chiều: KHÔNG đoán.** Các
  lệnh thêm vào gần như đều là mua ở phiên mở sàn của mã HNX — có thể là bắt
  dao rơi, có thể là bật lại; không có cơ sở nào để khai chiều trước.
- **Dòng `HUY`: ít**, gồm lệnh thiếu thanh khoản cho một lô (trước đây bị
  xoá, nên chưa ai đếm) và tối đa vài lệnh ở 6 phiên lệch > 15%.

### Kết cục, khai trước

| kết cục | đọc thế nào |
|---|---|
| **1.** Cả hai dòng \|Δ\| ≤ nửa bề rộng KTC của đối chứng, bốn phép kiểm dụng cụ đạt | phép sửa không đổi kết luận. Hai dòng BẬT của luồng ĐÃ SỬA thay hai dòng BẬT của ĐO 18 làm bảng hiện hành trong `CLAUDE.md` (mã đã đổi); dòng TẮT giữ ĐO 18 |
| **2.** Một dòng alpha ĐÃ SỬA **đẹp hơn** đối chứng quá nửa bề rộng KTC | **quy tắc số 1**: giả định CÓ LỖI. Không ghi số vào `CLAUDE.md` cho tới khi dụng cụ ghép quy được Δ cho từng lệnh cụ thể |
| **3.** Một dòng **xấu hơn** quá nửa bề rộng KTC | chiều an toàn — nhưng vẫn quy Δ cho từng lệnh trước khi thay bảng, vì Δ lớn hơn dự báo nghĩa là dự báo sai ở đâu đó |
| **4.** Một lượt thoát ≠ 0, phép kiểm dụng cụ 1 hoặc 4 hỏng, hoặc ngưỡng IS khác nhau | dòng ấy **không đọc được**; sửa rồi chạy lại cả luồng |

Một dòng đổi trạng thái *"loại được 0"* ↔ *"chứa 0"* được **ghi ra**, không
đổi kết cục: kết cục đo Δ, không đo ngưỡng ý nghĩa.

### Đọc kèm, không quyết định gì

Số lệnh chỉ-ở-bên-sửa có mở cửa lệch > 7%, chia theo sàn; số dòng `HUY` chia
theo lý do (lệch > 15% · thanh khoản). Đây là mô tả để quy Δ, không phải phép
thử.

---

## Kết quả ĐO 20 — chạy 28/09/2026, đọc theo bảng đã ký

**Dụng cụ đọc:** `tools/do20_ghep_tung_lenh.py` · chạy: `tools/do1_chi_phi_thuc_thi.py`

Tiêu chí ký ở `2eb9e3f`, đẩy lên GitHub TRƯỚC lượt đầu. Bốn lượt song song
**13:12:46 → 13:47:44**, cả bốn mã thoát 0.

**Bốn phép kiểm dụng cụ: ĐẠT.** (1) cả bốn: 71 mã IS · 33 mã OOS · 44 mẫu,
học thêm 0. (2) ĐỐI CHỨNG ra lại dòng P1 của ĐO 18 **tới từng chữ số**. (3)
hai luồng cùng ngưỡng 62 / 45. (4) đúng một dòng `HUY` (DHG, theo mã): mở cửa
lệch −0,11%, khối lượng 800 cổ → trần khớp 80 < một lô — thanh khoản.

```
dong            luong       nguong  lenh OOS  ky vong   alpha    KTC 95%            von TB · dinh
BAT theo ma     doi chung   62      398       -0,26%    -1,12%   [-1,94 ; -0,21]    51% · 191,30%
BAT theo ma     da sua      62      398       -0,22%    -1,09%   [-1,91 ; -0,18]    51% · 191,30%
BAT theo ngay   doi chung   45      612       -1,10%    -1,48%   [-2,05 ; -0,88]    57% · 100,00%
BAT theo ngay   da sua      45      612       -1,09%    -1,48%   [-2,05 ; -0,88]    57% · 100,00%
```

**Kết cục 1.** Δ alpha **+0,03** (theo mã, nửa bề rộng KTC 0,865) và **0,00**
(theo ngày, 0,585). Hai dòng BẬT của luồng ĐÃ SỬA thay hai dòng BẬT của ĐO 18
làm bảng hiện hành; dòng TẮT giữ ĐO 18. Số liệu và phép ghép từng lệnh:
`docs/STATE.md` BƯỚC 136.

---

## ĐO 21 — vòng XÁC NHẬN của tầng 3: bao nhiêu phiên dữ liệu chưa nhìn thì bắt được một ứng viên bằng rào hoà vốn? (khai 29/09/2026)

**Đã tra trùng:** BƯỚC 113 · BƯỚC 117 — ĐO 15/16 đo lực bằng phép tiêm trên TOÀN cửa sổ nhiều năm (ĐO 16: 21/30 ở rào cũ, h=21, trên ~60 nghìn quan sát), không đo theo ĐỘ DÀI dữ liệu mới. BƯỚC 9 — null dịch vòng đã đối chiếu ở năm nhịp; nó không chạy được trên cửa sổ ngắn hơn 2(h+1) phiên. BƯỚC 3 — lực ở tầng LỆNH (`co_mau_cho_luc`), không ở tầng quyết định. BƯỚC 122 — tầng 3 mới chỉ là lời hứa *"xác nhận tối đa 1 mỗi tháng"*, chưa ai đo nó có lực không. KHÔNG trùng.

> **Khai 29/09/2026, SAU khi dụng cụ vào nhánh `p3/do-luc-xac-nhan` và
> TRƯỚC lượt chạy đầu tiên trên cache giá, ở một commit RIÊNG.** Người dùng
> giao *"tiếp tục làm"*; tầng 3 là việc kế của kế hoạch 25/09 (BƯỚC 122), và
> không thiết kế nó được khi chưa biết vòng xác nhận có lực không.
>
> **Khai thêm, vì chúng xảy ra trước khi ký — cả hai KHÔNG chạm lợi nhuận:**
>
> - **Nhịp dữ liệu tiến-về-trước**, đọc tab `decisions` của Google Sheet thật
>   (chỉ đọc): 18.649 dòng; dòng ghi từ 10/08/2026 là 2.430 dòng, **34 phiên**,
>   ~**70 mã mỗi phiên**, mỗi dòng mang đủ điểm từng agent. Mã đang CÓ vị thế
>   không có dòng quyết định (28/09: 64 mã = 70 − 6 lệnh mở; 29/09: 63 = 70 − 7).
>   🔴 Hết đúng từ BƯỚC 146 (30/09/2026) cho các phiên sau mốc ấy: sổ thật nay
>   ghi cả mã đang giữ. Dòng trước mốc vẫn thiếu.
> - **Chọn nền cho phép tiêm** bằng tự tương quan, trên cùng 2.430 dòng: ĐIỂM
>   CUỐI thật +0,45 · +0,32 · −0,02 · −0,07 ở độ trễ 1 · 2 · 5 · 10.
>   `px_sma50` +0,80 · +0,58 · 0,00 · −0,02 (bền hơn); `stoch_kd` +0,34 · −0,14
>   · −0,25 · +0,21 (kém bền hơn). Điểm thật nằm giữa → đo cả hai, đọc ở cột
>   BẤT LỢI.
> - Dụng cụ chỉ mới chạy trên dữ liệu TỔNG HỢP (18 test, đục 16/16 đỏ). **Chưa
>   một con số lực nào trên cache giá đã được nhìn.**

**Dụng cụ:** `tools/do21_luc_vong_xac_nhan.py` · dữ liệu: `backtest/cache_2018/`
qua `E.nap_gia` (69 mã qua sổ mốc sạch) — **không chạm mạng, không ghi file**.

### MỘT CÂU HỎI

Tầng 3 hứa xác nhận ứng viên trên dữ liệu CHƯA nhìn, tối đa một mỗi tháng, ngưỡng
hiệu chỉnh theo tổng số ứng viên đã sàng. **Một ứng viên có lợi thế ĐÚNG BẰNG
rào hoà vốn hiện hành cần bao nhiêu phiên dữ liệu chưa nhìn để vòng xác nhận
bắt được nó với lực ≥ 80%, ở ngưỡng Bonferroni cho K = 20 ứng viên (trần sàng
một tháng)?**

### Lưới, cố định trước

| trục | giá trị |
|---|---|
| nhịp `h` | 5 · **21** |
| cửa sổ `W` (phiên chưa nhìn) | 21 · 63 · 126 · 252 |
| tổng ứng viên đã sàng `K` → ngưỡng `0,05/K` hai phía | 1 · **20** · 260 |
| nền của phép tiêm | `px_sma50` · `stoch_kd` |
| mức tiêm, theo rào HIỆN HÀNH | 0 · 1× · 2× |

Mỗi ô **30 lượt**; mỗi lượt một cửa sổ bắt đầu ngẫu nhiên (đủ ≥ 40 mã đầy đủ
suốt cửa sổ) và **2.000 hoán vị mã**. Hạt giống `20260929`. p hai phía theo
xấp xỉ chuẩn của null (vì 2.000 hoán vị không chạm ngưỡng 0,0002 của K = 260).

**Rào hiện hành** = (`ROUND_TRIP_COST_PCT` + **0,76**) / (σ · E[z | top 5%]) —
cùng công thức `E.rao_hoa_von`, chi phí thực thi lấy từ ĐO 20 dòng theo ngày
thay cho 0,43 của 24/08; tỷ lệ với rào cũ là **1,371**. σ là độ lệch chuẩn nhãn
trên TOÀN bảng của nhịp ấy, để rào không đổi theo từng cửa sổ.

### Phép kiểm dụng cụ — đọc TRƯỚC mọi tỷ lệ bắt

1. **Đối chiếu null** (`--doi-chieu`, chạy đầu mỗi lượt đầy đủ): ở W = 252,
   ngưỡng 95% hai phía của null HOÁN VỊ MÃ so với null DỊCH VÒNG `E.san_nhieu`,
   cùng cửa sổ, cùng nền — bốn cặp (hai nền × hai nhịp). **Mọi tỷ lệ trong
   [0,75 ; 1,25].** Một cặp ra ngoài → **cả bảng không đọc được**.
2. **Ô 'không có gì' ở K = 1 phải im**: kêu ≤ **4/30** (`D.nguong_im(30, 0,05)`).
   Kêu nhiều hơn → ô (nền, h, W) ấy không đọc được ở mọi K — xấp xỉ chuẩn của
   p không đứng ở đó.
3. Mỗi (nền, h, W) phải có ít nhất một cửa sổ đủ 40 mã. Không có → ô ấy
   không đọc được.

### Đại lượng

Tỷ lệ bắt ở 1× rào (và 2×) cho từng ô; **W nhỏ nhất** mà tỷ lệ ở 1× rào ≥ 80%.
Kèm dữ liệu thô: IC TB · SD và toàn bộ 30 giá trị p mỗi ô.

### Dự báo, khai trước — một ƯỚC LƯỢNG, không phải số đo

**Kết cục C ở ô chuẩn.** Suy từ ĐO 16: 21/30 ở rào cũ (0,0488) trên ~60 nghìn
quan sát, co giãn theo căn bậc hai cỡ mẫu → ở W = 252 (~17 nghìn quan sát) và
rào hiện hành (~0,067), z ≈ 2,3 so với ngưỡng 3,02 của K = 20 — lực cỡ
**20–30%**. Ở h = 5 khá hơn (rào lớn hơn vì σ nhỏ hơn, nhãn ít chồng lấn
hơn), có thể đạt ở W = 126–252. Ở 2× rào, h = 21: đạt ở W = 252, có thể 126.

### Kết cục, khai trước — ô chuẩn h = 21, K = 20, W nhỏ nhất lấy MAX qua hai nền

| kết cục | điều kiện | đọc thế nào cho tầng 3 |
|---|---|---|
| **A** | W nhỏ nhất ≤ 21 | xác nhận mỗi tháng trên đúng một tháng dữ liệu mới là khả thi như BƯỚC 122 viết |
| **B** | 21 < W nhỏ nhất ≤ 252 | vòng xác nhận phải **chấm bóng** ứng viên từ lúc khai và đọc trên cửa sổ **tích luỹ**; nhịp lên phiên bản thực tế ≈ một lần mỗi W phiên. *"≤ 1 mỗi tháng"* là TRẦN, không phải nhịp |
| **C** | không W ≤ 252 nào đạt, ở ít nhất một nền | một năm dữ liệu chưa nhìn không xác nhận nổi một ứng viên bằng rào hoà vốn khi đã sàng 20 ứng viên; thiết kế BƯỚC 122 sẽ gần như **không bao giờ** nâng cấp. Đổi định nghĩa *"qua xác nhận"* hay đổi nhịp là việc **người dùng quyết**, không phải việc của ĐO này |
| **không đọc** | phép kiểm dụng cụ 1 hỏng, hoặc một ô chuẩn hỏng phép kiểm 2 hay 3 | sửa dụng cụ, chạy lại **cả bảng**; không đọc tỷ lệ nào của lượt hỏng |

Đọc ở cột nền **bất lợi cho kết luận**: nền nào cần nhiều phiên hơn thì kết
luận theo nền ấy. `phan_dinh()` trong dụng cụ là phép đọc này, có test khoá.

### Đọc kèm, không quyết định gì

Các ô h = 5, K = 1 và K = 260, mức 2×. Chúng mô tả không gian thiết kế — ví dụ
*"nếu chỉ khai MỘT ứng viên mỗi quý thì sao"* — nhưng **không đổi kết cục**,
và không được chọn lại ô chuẩn sau khi thấy chúng.

### Điều ĐO này KHÔNG đo

- **Không một ứng viên THẬT nào.** Mọi ứng viên là ứng viên giả tiêm mức biết
  trước.
- **Phép so CẶP** ứng viên với bản đang chạy (ΔIC, hai điểm tương quan cao
  với nhau) có phương sai khác — nhỏ hơn khi hai điểm gần nhau, nhưng hiệu ứng
  cần có cũng nhỏ hơn. Chưa đo.
- **Tầng LỆNH**: xác nhận bằng alpha từng lệnh tiến-về-trước. Lệnh sinh chậm
  (trần vốn 100%), nên chỉ ước lượng bằng `co_mau_cho_luc`, không đo ở đây.
- Mã có vị thế mở không có dòng quyết định — một vòng xác nhận chấm bóng trên
  tab `decisions` sẽ thiếu đúng những mã ấy. Ghi ra để thiết kế, không đo.
  🔴 Đã sửa ở BƯỚC 146 (30/09/2026) cho các phiên từ mốc ấy; dòng trước mốc
  vẫn thiếu.

---

## Kết quả ĐO 21 — chạy 29/09/2026, đọc theo bảng đã ký

**Dụng cụ:** `tools/do21_luc_vong_xac_nhan.py` · tiêu chí ký ở `16b03da`, đẩy lên
GitHub TRƯỚC lượt chạy · chạy **13:32:32 → 13:33:05 UTC**, mã thoát 0 · 69 mã.

**Ba phép kiểm dụng cụ: ĐẠT.** (1) Đối chiếu null ở W = 252, tỷ lệ hoán vị mã /
dịch vòng: **1,066 · 1,126 · 0,891 · 0,757** — cả bốn trong [0,75 ; 1,25], cặp
cuối (`stoch_kd`, h = 21) **sát biên**: ở đó null hoán vị mã HẸP hơn 24%. (2) Ô
*'không có gì'* ở K = 1 kêu nhiều nhất **3/30** (ngưỡng 4). (3) Mọi ô có từ
1.471 điểm bắt đầu trở lên.

```
h = 21 · 1x rao hien hanh (0,0586) · K = 20 · so luot BAT / 30
nen        W=21   W=63   W=126   W=252
px_sma50     0      1       7      13      <- khong W nao dat 24/30
stoch_kd    10     30      30      30

cung cot px_sma50, W = 252, theo K:   K=1  23/30 · K=20  13/30 · K=260  6/30
cung cot px_sma50, 2x rao, K = 20:    W=126 22/30 · W=252 28/30
```

**KẾT CỤC C** — đúng dự báo đã khai. Ở cột nền bất lợi (`px_sma50`), 252 phiên
dữ liệu chưa nhìn bắt được một ứng viên đúng bằng rào hoà vốn **13/30** lần ở
K = 20. Kết cục không đổi theo null: suy từ hai ngưỡng 95% đã in (giả định
chuẩn), ngưỡng K = 20 là ≈ 0,089 (hoán vị mã) hoặc ≈ 0,079 (dịch vòng), còn IC
đo được TB **0,057** — dưới cả hai.

**Một chỗ dự báo lệch, khai thẳng:** dự báo ước rào hiện hành ~0,067 (rào ĐO 15
0,0488 × 1,371); đo được **0,0586**, vì σ nhãn h = 21 trên toàn `cache_2018` là
**10,10%**, còn cửa sổ ĐO 15 suy ngược từ rào của nó là ~8,84%. Rào thấp hơn thì
phép tiêm nhẹ hơn — kết cục C vẫn đứng: ở 2× rào (0,1171, cao hơn cả 0,067) cột bền
cũng chỉ đạt ở 252 phiên. Số liệu và cách đọc cho tầng 3:
`docs/STATE.md` BƯỚC 142.
## ĐO 22 — bước giá theo SÀN THẬT: mã HNX/UPCoM nhận thang 100đ thay vì thang HOSE (BƯỚC 143) (khai 29/09/2026)

**Đã tra trùng:** BƯỚC 143 (chính mục này — đo trước: 81/399 và 154/612 lệnh OOS của ĐO 20 là mã HNX/UPCoM, dựng lại giá vào ở hai thang) · BƯỚC 136 (ĐO 20 — nguồn của hai dòng đối chứng, và là nơi phần dư này được khai thành việc tách ra) · BƯỚC 124 (ĐO 18). KHÔNG trùng: chưa BƯỚC nào đo walkforward với bước giá khác thang HOSE cho mã HNX/UPCoM (`grep` `docs/STATE.md`: bước giá theo sàn chỉ xuất hiện ở BƯỚC 136 như phần dư và BƯỚC 143).

> **Khai 29/09/2026, SAU khi mã vào nhánh `p2/buoc-gia-theo-san` (`ab385dd`) và
> TRƯỚC lượt chạy đầu tiên, ở một commit RIÊNG.** Người dùng chọn, qua phiên
> song song: **phương án A** (bảng sàn trong repo, tra theo mã) · **chạy ĐO 22**
> · **làm cùng phần `collect`** của `run_daily` (chỉ đổi cảnh báo).
>
> **Khai thêm, vì chúng xảy ra trước khi ký:**
>
> - Đo trước ở BƯỚC 143 dựng lại **giá vào** của 81 + 154 lệnh HNX/UPCoM bằng
>   hàm thuần ở hai thang; thang HOSE tái lập đúng **235/235** giá đã ghi. Chênh
>   giá vào trung bình **+23,8đ** (lượt 1, 47% lệnh đổi) và **+26,3đ** (lượt 2,
>   54% lệnh đổi); dải dưới 10.000đ +0,51%, dải 10–50 nghìn +0,13–0,16%, dải từ
>   50 nghìn **0**.
> - **Không một con số alpha của mã mới đã được nhìn.** Đã nhìn: sổ OOS ĐO 20
>   (mã cũ) chia theo sàn — đó là quần thể của phép đo trước, không phải kết quả
>   của phép sửa này.
> - Phía RA **không** dựng lại được (giá gốc trước trượt không lưu); mọi con số
>   về phía RA dưới đây là **ước lượng**.

**Dụng cụ chạy:** `tools/do1_chi_phi_thuc_thi.py` · **dụng cụ đọc:** `tools/do20_ghep_tung_lenh.py` (ghép từng lệnh) và `tools/do22_doc_ket_qua.py` (ba phép kiểm cơ học P4–P6 và chênh giá vào)

### Hai luồng, chỉ hai dòng trượt-giá-BẬT

| luồng | mã | ở đâu |
|---|---|---|
| **ĐỐI CHỨNG** | `71d9327` — mã sản xuất **giống hệt** `main` `79b2ad3`; chỉ thêm tài liệu, một công cụ đo và 7 test `xfail` | một worktree riêng MỖI LƯỢT |
| **ĐÃ SỬA** | `ab385dd` | một worktree riêng MỖI LƯỢT |

Chung: `tools/do1_chi_phi_thuc_thi.py --mot-luot 1` (BẬT · theo mã) và
`--mot-luot 2` (BẬT · theo ngày); `VIBE_CACHE_DIR` trỏ vào `backtest/cache`
của repo gốc (125 file, phiên cuối 2026-09-03); `sl_pattern_memory.json` chép
vào mỗi worktree — sha256 `e8b44cf8…` (kiểm lúc chạy, **giống từng byte** bản
ĐO 18 và ĐO 20 dùng); mọi tham số mặc định: `stride=2` · `min_history=60` ·
`che_do_hoc=co_san` · `do_tre_khop=1`. Bốn tiến trình chạy SONG SONG, mỗi tiến
trình một worktree (hai lượt chung một worktree ghi đè `wf_*.db` của nhau —
BƯỚC 124). `walkforward` không đọc `run_daily`, nên phần `collect` không tham
gia phép đo.

**Hai dòng trượt-giá-TẮT không chạy**: `_gia_ban_that` và `_khop_that` chỉ chạy
khi `MO_PHONG_TRUOT_GIA` bật (`fill_pending` gọi `_khop_that` có điều kiện đó),
nên mã này không chạm được chúng. Dòng 3–4 của ĐO 18 vẫn đứng.

### Phép kiểm dụng cụ — đọc TRƯỚC alpha

1. **Cả bốn lượt** mã thoát 0 và log ghi: **71** mã có vùng IS · **33** mã có
   vùng OOS · bộ nhớ **đầu 44 mẫu, học thêm 0**. Lệch bất kỳ → dòng ấy
   **không đọc được**.
2. **ĐỐI CHỨNG so với dòng BẬT của bảng ĐO 20 (bản đã sửa)**, từng chữ số: theo
   mã 62 **398 · −1,09% · [−1,91 ; −0,18]**; theo ngày 45 **612 · −1,48% ·
   [−2,05 ; −0,88]**. Khớp → `main` không trôi ở phép đo này từ ĐO 20. Không
   khớp → **một phát hiện**, không phải lỗi của ĐO này; luồng đối chứng thành
   mốc mới, và phép so chính vẫn đọc được vì nó là ĐÃ SỬA so với ĐỐI CHỨNG cùng
   ngày.
3. **Ngưỡng IS.** Một dòng chỉ so được khi hai luồng chọn **cùng ngưỡng**.
   Khác → dòng ấy không so được; ghi ra, đừng ép — và việc ngưỡng đổi tự nó là
   thông tin (lỗi 21).
4. **P4 — giá VÀO của mọi lệnh HNX/UPCoM ở luồng ĐÃ SỬA chia hết cho 100**
   (`tools/do22_doc_ket_qua.py`). Một lệnh không chia hết → mã sai. **Đối
   chứng dương của phép kiểm này:** ở luồng ĐỐI CHỨNG cùng phép đếm KHÔNG được
   đạt 100% (đo trước: 43/81 và 71/154); nếu đối chứng cũng đạt 100% thì phép
   kiểm không phân biệt được gì.
5. **P5 — chỉ dòng theo mã: mọi lệnh của mã HOSE giống hệt từng lệnh giữa hai
   luồng** (cùng khoá, cùng giá vào · ra · lý do · trạng thái). Ở chế độ theo mã
   mỗi mã chạy độc lập và bước giá HOSE không đổi; một lệnh HOSE khác đi nghĩa là
   có dây chuyền không lường trước → dòng ấy không đọc được cho tới khi giải
   thích. Không áp cho dòng theo ngày (trần vốn nối các mã).
6. **P6 — giá VÀO ĐÃ SỬA ≥ giá vào ĐỐI CHỨNG ở mọi lệnh HNX/UPCoM cùng khoá (mã,
   ngày tín hiệu) và cùng ngày vào.** Lưới 100đ thô hơn lưới 50đ và 10đ; mua làm
   tròn LÊN thì không thể thấp hơn. Một lệnh thấp hơn → mã sai.

### Đại lượng

- **alpha khớp từng lệnh + KTC 95%** trên OOS, số lệnh OOS — mỗi dòng, mỗi
  luồng.
- **Δ = alpha(ĐÃ SỬA) − alpha(ĐỐI CHỨNG)**, từng dòng cùng ngưỡng.
- **Ghép từng lệnh** theo (mã, ngày tín hiệu):
  `tools/do20_ghep_tung_lenh.py --doi-chung <wf_oos.db> --sua <wf_oos.db>
  --cache <backtest/cache>`; và `tools/do22_doc_ket_qua.py --doi-chung … --sua …
  --che-do ma|ngay` cho P4–P6 cùng chênh giá vào.

### Dự báo, khai trước

- **Δ alpha ≤ 0 ở cả hai dòng** — chi phí của mã HNX/UPCoM chỉ có thể tăng. Cỡ:
  **ước lượng** **−0,08** (theo mã) và **−0,11** (theo ngày), tức ~**9%** và
  ~**18%** nửa bề rộng KTC của ĐỐI CHỨNG (**0,865** và **0,585**). Nguồn của ước
  lượng: chênh giá vào đo được (+0,19% và +0,21% giá vào) nhân 2 (giả định phía
  RA đối xứng phía VÀO, **chưa đo**) nhân tỷ lệ lệnh HNX/UPCoM (20,3% và 25,2%).
- **Chênh giá vào trung bình** của lệnh HNX/UPCoM chung khoá cùng ngày vào:
  **+20 … +30đ** ở cả hai lượt. Đây là phép kiểm định lượng máy đo trước: cái
  dựng lại (+23,8đ · +26,3đ) phải là cái phép sửa thực sự làm.
- **Số lệnh HNX/UPCoM** mỗi luồng gần nhau (không đoán chiều): giá vào đổi thì
  điểm break-even và trailing stop đổi theo, nên vài lệnh có thể thoát sớm hay
  muộn hơn và nhường chỗ cho lệnh khác. Số lệnh **HOSE** ở dòng theo mã: **giống
  hệt** (P5).

### Kết cục, khai trước

| kết cục | đọc thế nào |
|---|---|
| **1.** Cả hai dòng −nửa bề rộng KTC ≤ Δ ≤ 0, sáu phép kiểm dụng cụ đạt | phép sửa không đổi kết luận, chỉ thêm chi phí đúng chiều. Hai dòng BẬT của luồng ĐÃ SỬA thay hai dòng BẬT của ĐO 20 làm bảng hiện hành trong `CLAUDE.md`; dòng TẮT giữ ĐO 18 |
| **2.** Một dòng Δ > 0 (alpha ĐẸP LÊN, dù nhỏ) | ngược dự báo và ngược cơ chế (chi phí chỉ tăng). **Quy tắc số 1**: giả định CÓ LỖI. Quy Δ cho từng lệnh bằng `do20_ghep_tung_lenh.py` trước khi thay bảng; nếu Δ > nửa bề rộng KTC thì không ghi số vào `CLAUDE.md` cho tới khi quy được |
| **3.** Một dòng Δ < −nửa bề rộng KTC | chiều an toàn — nhưng lớn hơn dự báo **hơn 5 lần**: dự báo sai ở đâu đó. Quy Δ từng lệnh trước khi thay bảng |
| **4.** Một lượt thoát ≠ 0, phép kiểm dụng cụ 1 · 4 · 5 · 6 hỏng, hoặc ngưỡng IS khác nhau | dòng ấy **không đọc được**; sửa rồi chạy lại cả luồng |

Một dòng đổi trạng thái *"loại được 0"* ↔ *"chứa 0"* được **ghi ra**, không
đổi kết cục: kết cục đo Δ, không đo ngưỡng ý nghĩa. Phép kiểm 2 hỏng (đối chứng
không khớp ĐO 20) không phải kết cục 4 — nó được xử lý như đã ghi ở phép kiểm 2.

### Đọc kèm, không quyết định gì

Số lệnh HNX/UPCoM mỗi luồng và chia theo sàn; chênh giá vào theo dải giá (dưới
10 nghìn · 10–50 nghìn · từ 50 nghìn); số lệnh chỉ-ở-một-bên và lý do. Đây là mô
tả để quy Δ, không phải phép thử.

---

## Kết quả ĐO 22 — chạy 30/09/2026, đọc theo bảng đã ký

**Dụng cụ chạy:** `tools/do1_chi_phi_thuc_thi.py` · **dụng cụ đọc:** `tools/do20_ghep_tung_lenh.py` · `tools/do22_doc_ket_qua.py`

Tiêu chí ký ở `3b63df6`, đẩy lên GitHub lúc **07:09Z**, TRƯỚC lượt đầu (07:09:50Z).
Bốn lượt song song **07:09:50Z → 08:23:45Z** (~74 phút), cả bốn mã thoát 0. Luồng
ĐỐI CHỨNG `71d9327` (mã sản xuất = `main`), luồng ĐÃ SỬA `ab385dd`.

**Sáu phép kiểm dụng cụ: ĐẠT.** (1) cả bốn: 71 mã IS · 33 mã OOS · 44 mẫu, học
thêm 0. (2) ĐỐI CHỨNG ra lại hai dòng BẬT của ĐO 20 **tới từng chữ số**: 398 ·
−1,09% · [−1,91 ; −0,18] và 612 · −1,48% · [−2,05 ; −0,88]. (3) hai luồng cùng
ngưỡng 62 / 45. (4) **P4**: giá vào HNX/UPCoM chia hết 100 — ĐÃ SỬA **80/80** và
**153/153**; đối chứng 43/81 và 71/154 (đúng số đo trước). (5) **P5** (theo mã):
lệnh HOSE khác giữa hai luồng: **0**. (6) **P6**: giá vào ĐÃ SỬA thấp hơn đối chứng
ở **0** trên 80 và 141 lệnh HNX/UPCoM chung khoá cùng ngày vào.

```
dong            luong       nguong  lenh OOS  ky vong   alpha    KTC 95%            von TB · dinh
BAT theo ma     doi chung   62      398       -0,22%    -1,09%   [-1,91 ; -0,18]    51% · 191,30%
BAT theo ma     da sua      62      397       -0,29%    -1,16%   [-2,00 ; -0,25]    51% · 191,30%
BAT theo ngay   doi chung   45      612       -1,09%    -1,48%   [-2,05 ; -0,88]    57% · 100,00%
BAT theo ngay   da sua      45      619       -1,29%    -1,68%   [-2,24 ; -1,08]    56% · 100,00%
```

**Kết cục 1.** Δ alpha **−0,07** (theo mã, nửa bề rộng KTC 0,865 — **8%**) và
**−0,20** (theo ngày, 0,585 — **34%**). Cả hai ≤ 0, cả hai trong nửa bề rộng.
Hai dòng BẬT của luồng ĐÃ SỬA thay hai dòng BẬT của ĐO 20 làm bảng hiện hành; dòng
TẮT giữ ĐO 18. Chi phí thực thi (TẮT − BẬT, cùng cách tính các bảng trước): theo mã
**0,75** · theo ngày **0,96** điểm mỗi lệnh (ĐO 20: 0,68 · 0,76).

**Đối chiếu với dự báo khai trước:** Δ ≤ 0 ở cả hai dòng — **đúng**. Cỡ: dự báo
−0,08 và −0,11; đo được **−0,07** (khớp) và **−0,20** (~1,8 lần dự báo, vẫn xa
kết cục 3 là −0,585). Chênh giá vào trung bình dự báo +20…+30đ — đo được **+23,5đ**
và **+25,7đ**. Số lệnh HOSE theo mã giống hệt (P5) — đúng.

**Đọc kèm:** theo mã 343 lệnh giống hệt · 55 cùng khoá khác (đều mã HNX/UPCoM) · 1
chỉ ở đối chứng (MBS 2023-08-16); theo ngày 449 giống hệt · 104 khác · 59 chỉ ở đối
chứng · 66 chỉ ở bản sửa (trong đó có cả mã HOSE; trần vốn nối các mã — nguyên nhân chưa quy từng lệnh).
Chênh giá vào theo dải: dưới 10 nghìn +44,6đ / +41,2đ · 10–50 nghìn +22,0đ / +25,2đ ·
từ 50 nghìn 0. Số liệu và phép ghép: `docs/STATE.md` BƯỚC 143.


---

## ĐO 23 — vòng SÀNG của tầng 3: sàng trên dữ liệu đã nhìn bằng điểm TÍNH LẠI, và phép đối chiếu điểm tính lại với điểm đã ghi (khai 02/10/2026)

**Đã tra trùng:** BƯỚC 142 (ĐO 21 — hiệu chuẩn null hoán vị mã và lực vòng XÁC NHẬN; không đo vòng sàng) · BƯỚC 144 (dựng `cham_bong.so_cap`/`ma_tran_cap`, chưa chạy dữ liệu thật) · BƯỚC 146 (dòng quyết định cho mã đang giữ, chỉ từ 30/09) · BƯỚC 153 (`qua_sang: null` lúc khai) · BƯỚC 122 (kế hoạch hai vòng) · BƯỚC 7 (máy chấm dày 63.389 phiên / 69 mã, 512 giây). KHÔNG trùng: chưa BƯỚC nào đo hình dạng dòng seeded để chạy `ma_tran_cap` lên nó, và chưa BƯỚC nào đối chiếu điểm tính lại với điểm đã ghi.

> **Khai 02/10/2026, SAU khi đếm hình dạng dòng seeded và TRƯỚC khi viết dụng cụ
> hay chạy máy chấm dày trên cache, ở một commit RIÊNG.** Leader chọn hướng A
> (phiên điều phối, 02/10): sàng trên bảng điểm DÀY tính lại, không trên dòng
> seeded.
>
> **Khai thêm, vì chúng xảy ra trước khi ký — chỉ ĐẾM dòng/mã/phiên, không IC:**
>
> - Bản lưu cục bộ `paper_trades_seeded_insample.db` (chỉ-đọc), `signal_date`
>   < 2026-08-10: **13.818** dòng, đủ năm thành phần + `score` (0 dòng bỏ), 71 mã,
>   965 phiên (2022-01-07 → 2026-08-07), không dòng lặp (mã, phiên). 22 dòng từ
>   10/08 chỉ được ĐẾM, không đọc.
> - Mật độ ô **17,1%** trên lịch phiên thật (1.141 phiên × 71 mã). Mã mỗi phiên:
>   trung vị **8**, lớn nhất **41**; **14** phiên có ≥ 40 mã.
> - Chạy NGUYÊN VĂN `cham_bong.ma_tran_cap` (nhãn `E.nhan_vuot_ro` trên
>   `backtest/cache_2018/`, giá cắt < 10/08): 943 phiên, **0 mã đầy đủ** (`MIN_MA`
>   = 40). Cửa sổ 2, 5, 10, 22 phiên liên tiếp đều cho **0** mã có dòng ở mọi
>   phiên. Nguyên nhân: `cmd_seed` chạy `stride=2` mỗi mã một pha, `min_history`
>   60, và mã đang giữ vị thế không có dòng quyết định.
> - **Lệch chưa giải thích, không đuổi trong BƯỚC này:** ĐO 21 nêu 18.649 dòng tab
>   Sheets, trong đó 2.430 dòng ghi từ 10/08 → ~16.219 dòng seeded, khác 13.818
>   của bản lưu. Sheets chưa được đọc (leader: không dùng khoá Google).
> - Bản lưu seeded chấm trên `backtest/cache` (ngày đầu 2021-10-14, `min_history`
>   60 — đối chiếu với cache_2018 bắt đầu 2018-09-13). Nên đối chiếu và bảng điểm
>   dày dưới đây đều dùng `backtest/cache`, không dùng `cache_2018`.
> - Dụng cụ vào ở commit SAU chữ ký này; các lệnh trên sẽ được dựng lại thành
>   một lệnh con của nó và phải ra đúng các số trên, nếu không số ở đây không đứng.

**Không có dụng cụ vì:** dụng cụ tools/sang_ung_vien.py chưa được viết ở thời điểm ký — chủ ý: tiêu chí phải đứng TRƯỚC dụng cụ để phép đối chiếu và ngưỡng sàng không thể được chọn sau khi thấy số; tên và lệnh đọc ghi ở mục "Kết quả" bên dưới khi dụng cụ vào.

### MỘT CÂU HỎI

Vòng sàng của tầng 3 phải chạy trên dữ liệu ĐÃ nhìn (phiên < 10/08/2026) bằng
`cham_bong.so_cap`. Dòng quyết định đã ghi thì quá thưa để làm việc ấy. **Bảng điểm
dày tính lại từ cache giá bằng đúng pipeline đang chạy có phải CÙNG MỘT hệ thống
chấm điểm với bản đã ghi không — và nếu có, ngưỡng nào phán một ứng viên "qua sàng"?**

### Phá quy ước 1 ở vòng sàng — khai thẳng

`cham_bong` quy ước 1: bản đang chạy là ĐIỂM ĐÃ GHI, không tính lại. **Vòng sàng
phá quy ước ấy** và là ngoại lệ có tên: nền của sàng là `final_score` tính lại
bằng `paper_runner._analyze` với bộ nhớ hậu kiểm TẮT (điểm là hàm thuần của lát
cắt giá), vì dòng đã ghi chỉ phủ 17,1% ô và không dựng được ma trận.

**Vì sao vòng XÁC NHẬN không bị ảnh hưởng.** Xác nhận vẫn dùng điểm ĐÃ GHI, trên
dòng quyết định có `signal_date` ≥ 10/08/2026 và sau `khai_ngay` của ứng viên,
ngưỡng 0,05/K, K = mọi dòng đã khai — không dòng nào của đoạn này đi qua sàng.
Sàng chỉ quyết định ai được vào hàng chờ xác nhận. Nền tính lại lệch khỏi nền đã
ghi chỉ làm sàng kém khớp (mất lực hoặc cho lọt thừa), không đổi một ngưỡng hay một
con số của xác nhận; ứng viên lọt thừa chỉ tốn chỗ chờ, vì K đã đếm mọi dòng
đã khai dù sàng cho qua hay không.

### Chặn rò — luật của dữ liệu

- **Mốc đã nhìn** `MOC_DA_NHIN` = **2026-08-10**. Mọi dòng quyết định có
  `signal_date` ≥ mốc và mọi nến có ngày ≥ mốc bị LOẠI ngay lúc nạp.
- Nhãn `E.nhan_vuot_ro` (h = 21, dùng giá đóng T+1 và T+22) tính TRÊN giá đã cắt:
  phiên T mà nhãn chạm ngày ≥ mốc có nhãn NaN và bị bỏ. Không có nhãn nào
  chạm ≥ 10/08.
- Phần lõi của dụng cụ nhận giá và bảng điểm ĐÃ cắt và **ném lỗi** nếu thấy một
  dòng/nến ≥ mốc; test cấy dòng ≥ mốc phải đỏ.
- Dòng quyết định ≥ 10/08 là dữ liệu của vòng XÁC NHẬN. Việc này không đọc, không
  tính gì trên nó.

### Bảng điểm dày

`backtest/cache/` qua `E.nap_gia` (69 mã qua sổ mốc sạch), cắt < mốc. Mỗi mã, mỗi
phiên t từ hàng thứ `E.MIN_HIST` = 250 trở đi mà nhãn có: `_analyze` trên
`iloc[:t+1]`, bộ nhớ hậu kiểm TẮT (`che_do_hoc="tat"`); lấy năm thành phần
(`THANH_PHAN` của `cham_bong`) và `final_score`. Cửa sổ sàng = phiên đầu tiên `s`
sao cho ≥ `MIN_MA` = 40 mã có điểm ở MỌI phiên từ `s` tới phiên cuối có nhãn; mã
thiếu trong cửa sổ ấy rớt như `ma_tran_cap` đã làm. Quy tắc này chỉ phụ thuộc
ngày lên sàn, không phụ thuộc điểm hay nhãn.

### Phép đối chiếu điểm tính lại ↔ điểm đã ghi — NGƯỠNG VÀ KẾT CỤC KÝ TRƯỚC

**Ô khớp** = dòng seeded (< mốc, bản lưu cục bộ) có mã nằm trong 69 mã và ngày nằm
trong lịch nến của `backtest/cache`. Chấm lại ĐÚNG các ô ấy bằng cùng `_analyze`,
cùng `iloc[:t+1]`, bộ nhớ TẮT, rồi đo:

1. `N` = số ô khớp.
2. `rho_cuoi` = Spearman giữa `final_score` tính lại và `score` đã ghi.
3. `rho_tp` = Spearman từng thành phần (năm số); lấy **nhỏ nhất**.
4. Chỉ để ĐỌC, không quyết định: tỷ lệ ô có cả năm thành phần lệch ≤ 0,1.

| kết cục | điều kiện | làm gì |
|---|---|---|
| **ĐẠT** | `N` ≥ 10.000 **và** `rho_cuoi` ≥ 0,95 **và** `rho_tp` nhỏ nhất ≥ 0,95 | Nền tính lại là CÙNG hệ thống chấm điểm. Sàng được chạy trên bảng điểm dày (P3c-3). Công cụ chỉ sàng khi file kết quả đối chiếu mang kết cục ĐẠT |
| **KHÔNG ĐẠT** | `N` ≥ 10.000 và một trong hai `rho` < 0,95 | Hướng A không đứng. **Không chỉnh ngưỡng, không đổi chế độ bộ nhớ, không chạy lại bằng tuỳ chọn khác để tìm một lượt ĐẠT.** Báo leader, người dùng quyết lại hướng sàng. Chế độ `co_san` được phép chạy MỘT lần CHỈ để chẩn đoán nguyên nhân; nó không đổi kết cục |
| **KHÔNG ĐỌC** | `N` < 10.000, hoặc máy chấm nổ giữa chừng | Sửa dụng cụ rồi chạy lại **cả** phép đối chiếu; không đọc `rho` nào của lượt hỏng |

**Vì sao 0,95 và không phải số khác — khai là phán đoán.** Không suy ra được từ
một bất đẳng thức: góc giữa hai điểm không chặn được độ lệch IC ở bậc 0,05. Lập
luận dùng được là nhiễu của nền tính lại KHÔNG liên quan nhãn nên chỉ làm IC của
nền co lại theo hệ số xấp xỉ `rho`, và Δ co theo cùng hệ số — 5% là sai số nhỏ hơn
nhiều so với bề rộng ngưỡng sàng. Nhiễu LIÊN QUAN nhãn (nhìn trộm) bị chặn ở chỗ
khác, bởi mốc cắt. Một số khác 0,95 mà chọn SAU khi thấy `rho` là điều chữ ký này
cấm. Ngưỡng `N` ≥ 10.000 = 72% số ô seeded; thấp hơn thì ô khớp quá thưa để một
`rho` mang nghĩa.

**Chế độ bộ nhớ khai trước:** `tat`, vì (a) đường quét CI chạy 0 mẫu (BƯỚC 140) —
điểm ghi tiến-về-trước là hàm thuần của lát cắt, giống `tat`; (b) bộ nhớ bật làm
điểm phụ thuộc thứ tự chạy. Bản seeded có thể đã chấm với 44 mẫu; nếu vậy `rho_cuoi`
thấp hơn 1 và vẫn có thể ĐẠT.

### Ngưỡng sàng, K, và nghĩa của từng kết cục

Ứng viên là dòng `qua_sang: null` của `docs/ung-vien.json`. Chạy `so_cap` trên bảng
điểm dày: B = `final_score` tính lại, C = điểm ứng viên (`diem_ung_vien`), Y =
nhãn vượt rổ h = 21, **2.000 hoán vị mã, hạt `20261002`**, một lượt mỗi ứng viên.

| kết cục sàng | điều kiện | điền `qua_sang` (việc TAY, P3c-3) |
|---|---|---|
| **QUA** | Δ > 0 **và** p hai phía < **0,10** (tức 0,05 một phía) | `true` — vào hàng chờ XÁC NHẬN |
| **RỚT** | mọi trường hợp đọc được còn lại (Δ ≤ 0, hoặc p ≥ 0,10) | `false` |
| **KHÔNG ĐỌC** | số mã đầy đủ < `MIN_MA` hoặc số phiên có nhãn < `NHIP`, hoặc kết quả đối chiếu chưa ĐẠT | không điền; `qua_sang` còn `null` |

**Vì sao 0,05 một phía và vì sao lỏng hơn xác nhận.** (a) Xác nhận có ngưỡng 0,05/K
hai phía; ở K = 1 đã là 0,025 một phía, và K càng lớn càng chặt — sàng cố ý lỏng hơn
xác nhận ở mọi K. (b) ĐO 21 cho thấy LỰC là chỗ nghẽn của cả tầng; một sàng chặt
như xác nhận thì loại luôn ứng viên thật. (c) Sàng chạy trên dữ liệu ĐÃ nhìn, nơi
người đề xuất đã có thể thấy dữ liệu, nên chứng cứ của sàng yếu theo thiết kế; việc
của nó là loại những ứng viên không thắng nổi cả trên dữ liệu đã nhìn, không phải
chứng minh lợi thế. (d) Ứng viên thuần nhiễu lọt sàng với xác suất 5%; ở trần 5 ứng
viên mỗi tuần là 0,25 lượt lọt thừa mỗi tuần, mỗi lượt đi tiếp vào xác nhận nơi
ngưỡng chặt hơn nhiều. Con số 0,05 là phán đoán chọn trước; đổi nó sau khi thấy kết
quả sàng là việc bị cấm.

**Xử lý K.** K **không** chia vào ngưỡng sàng. K vẫn đếm MỌI dòng đã khai, kể cả
chưa sàng, rớt sàng và qua sàng — đúng `cham_bong.so_da_sang`, không đổi. Trần 5
ứng viên mỗi tuần ISO đã cưỡng chế bởi `kiem_so_ung_vien`; công cụ sàng chỉ nhận
dòng `qua_sang: null` và KHÔNG tự ghi sổ.

**Mỗi ứng viên sàng đúng MỘT lần.** Chạy lại để đọc thì được; điền `qua_sang` một
lần, đúng luật (c) của cổng tiền đăng ký (BƯỚC 153). Ứng viên sửa sau khi sàng là
ứng viên MỚI, và K tăng.

### Dụng cụ kiểm bằng dữ liệu TỔNG HỢP — khai trước

Chưa tính IC nào trên dữ liệu thật trong BƯỚC này. Dụng cụ chỉ được test bằng dữ
liệu tổng hợp có hình dạng của bảng dày (≥ 40 mã × hàng trăm phiên, nhãn chồng lấn
21 phiên):

- Ứng viên tiêm tín hiệu vượt rõ rào ngưỡng phải **QUA** ở ≥ 95% số lượt.
- Ứng viên thuần nhiễu (không liên quan nhãn) phải QUA với tỷ lệ trong khoảng nhị
  thức của ngưỡng 5% (`nguong_im`/cận hai phía ở độ tin cậy 99,9% trên số lượt
  chọn trước).
- Cấy một dòng điểm hay một nến có ngày ≥ mốc thì dụng cụ phải NÉM LỖI.
- Một ứng viên giống hệt bản đang chạy (Δ = 0) phải RỚT.

**Chưa đo, và nói ra:** hiệu chuẩn null hoán vị mã trên bảng dày THẬT ở cửa sổ dài
hơn 252 phiên (ĐO 21 chỉ kiểm tới W = 252). Ô "không có gì" trên dữ liệu thật phải
được ký riêng và chạy TRƯỚC khi đọc kết quả sàng của ứng viên thật đầu tiên.

### Điều ĐO này KHÔNG đo

- Không một ứng viên thật; không IC nào trên dữ liệu thật; chưa chạy máy chấm dày
  trên toàn cache (chỉ chạy lại các ô seeded cho phép đối chiếu).
- Không đọc tab `decisions` Google Sheets; hình dạng ở nguồn công khai chưa kiểm.
- Không đo vòng XÁC NHẬN; không đổi cách chấm điểm, hành vi giao dịch hay số đo nào.
- Điểm tính lại KHÔNG đo cái gì khác ngoài việc nó khớp điểm đã ghi; nó không phải
  bằng chứng điểm ấy dự báo được gì.


---

## Kết quả ĐO 23 — chạy 02/10/2026, đọc theo bảng đã ký

**Dụng cụ:** tools/sang_ung_vien.py (vào SAU chữ ký `37d82ee`, đẩy lên GitHub TRƯỚC khi
chạy máy chấm) · bản lưu seeded `paper_trades_seeded_insample.db` chỉ-đọc · giá `backtest/cache`
cắt < 2026-08-10 · không chạm mạng, không đọc Sheets, không đọc dòng ≥ mốc (22 dòng chỉ
được ĐẾM).

**Số ký ở phần "Khai thêm" dựng lại được bằng một lệnh** (`hinh-dang`, cả hai cache cho cùng số):
13.818 dòng · 71 mã · 965 phiên · 1.141 phiên lịch × 71 mã = 81.011 ô · mật độ **0,1706** · mã mỗi
phiên trung vị 8, lớn nhất 41, 14 phiên có ≥ 40 mã · `ma_tran_cap`: 943 phiên, **0** mã đầy đủ · cửa sổ
2/5/10/22 phiên: 0 mã.

```
tools/sang_ung_vien.py doi-chieu --db paper_trades_seeded_insample.db --cache backtest/cache --ghi
chạy 00:16:07 → 00:17:40 (93 giây), một lượt duy nhất, mã thoát 1

N ô khớp                       13.759   (≥ 10.000)
rho điểm cuối                  0,9617   (≥ 0,95  ĐẠT vế này)
rho thành phần  trend          0,9809
                momentum       0,9925
                volume         1,0000
                sr             0,9576
                risk           0,7494   (< 0,95  KHÔNG đạt)
tỷ lệ ô khớp cả năm thành phần 0,8194   (chỉ để đọc)
```

**KẾT CỤC: KHÔNG ĐẠT.** Điều kiện ký là *cả hai* `rho` ≥ 0,95; vế điểm cuối đạt, vế
thành phần nhỏ nhất (`risk_score`, 0,7494) không. Theo bảng đã ký: hướng A không đứng; **không
chỉnh ngưỡng, không đổi chế độ bộ nhớ, không chạy lại bằng tuỳ chọn khác.** Kết quả nằm ở
`docs/sang-doi-chieu.json`; `bang-day` và `sang` từ chối chạy khi file ấy không mang ĐẠT, và
một gác đòi kết cục trong file suy ra được từ chính các số trong file (đục 3/3 đỏ).

### Chẩn đoán — sau kết cục, KHÔNG đổi kết cục

Lệnh con `chan-doan` (mẫu 600 ô, hạt 7, 596 ô khớp): tỷ lệ ô mà từng thành phần khớp
(|lệch| ≤ 0,1) với điểm đã ghi.

```
theo độ dài lịch sử (hàng)   trend  momentum  volume   sr    risk      n
(0, 800] gộp 4 nhóm          1,00    1,00     1,0    1,00   1,00    292
(800, 5000]                   0,83    0,99     1,0    0,84   0,62    304
```

Cả năm thành phần khớp **100%** ở mọi ô có lịch sử ≤ 800 hàng (2022 → khoảng tháng 4/2025) và chỉ lệch ở ô
dài hơn. Mã `RiskManagementAgent` (`analysis_agents.py`) tính độ biến động, drawdown và Sharpe
trên TOÀN BỘ lịch sử, không cửa sổ; `git diff e9c5113 HEAD` trên bốn file agent không đổi phép
tính `risk_score`. Bộ nhớ hậu kiểm chỉ chạm `final_score` (`master_agent.py`, `sl_penalty`),
không chạm các thành phần — nên giả thuyết *"chế độ bộ nhớ gây lệch"* bị bác bằng đọc mã, và
lượt chẩn đoán `co_san` (được phép MỘT lần) không chạy: worktree không có `sl_pattern_memory.json`,
chạy sẽ thành `tat`.

Nghi vấn còn lại là **giá đã đổi giữa các lần kéo**. Lệnh `so-cache` so `backtest/cache` với
`backtest/cache_2018`, cùng cắt < 10/08: **80.018** nến chung, **27.219 (34,0%)** có `close` khác
nhau, ở **45/69** mã. Đó là chứng cứ giá KHÔNG ổn định giữa hai lần kéo; nó **không chứng minh** cache
lúc `cmd_seed` chạy (nay không còn) khác cache hôm nay ở đoạn 2025 trở đi. Nguyên nhân thật của lệch
là **chưa chứng minh**; suy luận loại trừ chỉ ra giá.

### Điều KẾT QUẢ này KHÔNG nói

- Không nói điểm tính lại *sai*: bốn trên năm thành phần và điểm cuối khớp ρ ≥ 0,95. Nói rằng
  điểm tính lại không tái lập được điểm đã ghi, theo đúng ngưỡng đã ký.
- Không nói vòng sàng trên bảng điểm dày là vô nghĩa: nền và ứng viên cùng tính từ MỘT cache nên hai
  vế của Δ không lệch nhau vì drift giá. Đó là lập luận để NGƯỜI quyết (dưới đây), không phải kết quả đo.
- Chưa tính IC nào trên dữ liệu thật; chưa chạy máy chấm dày trên toàn cache.

> 🔴 **VÒNG SÀNG BỊ BỎ — BƯỚC 155, 02/10/2026.** Người dùng chọn *"Bỏ vòng sàng"* sau kết cục KHÔNG ĐẠT ở trên: không ký ĐO 24, không
> sàng trên điểm tính lại, tầng 3 còn một vòng xác nhận. Mục này giữ nguyên làm bản ghi; các lệnh con `hinh-dang`, `doi-chieu`,
> `chan-doan`, `so-cache` vẫn tái lập được số ở đây. Phần *"Ngưỡng sàng"* ở trên không còn áp cho ứng viên nào.

## ĐO 24 — lệch `close` giữa `backtest/cache` và `backtest/cache_2018`: có DẠNG điều chỉnh giá không, và giá của P3d phải lấy từ đâu (khai 06/10/2026)

**Đã tra trùng:** BƯỚC 52 (ĐO 4, lỗi 31 — nguồn đổi hệ số điều chỉnh tới −1,2% trên 1.172/1.217 phiên VNM; người dùng tách hai cache để khỏi có vết sẹo ở chỗ nối) · BƯỚC 55 (ĐO 5b — trên 33 mã có vùng OOS, `cache/` và `cache_2018/` khớp trung vị 0,000000 ở 32/33 mã; nhóm chứng 08/08 rỗng theo cấu tạo, nên không nói được gì về bước 08/08 → 03/09) · BƯỚC 154 (ĐO 23, lệnh `so-cache`: 80.018 nến chung, 27.219 = 34,0% `close` khác nhau, 45/69 mã — chỉ ĐẾM, không phân loại). KHÔNG trùng: chưa BƯỚC nào hỏi lệch ấy có HÌNH DẠNG điều chỉnh (nhảy bậc rồi giữ) hay không, chưa BƯỚC nào đo sai số nhãn nếu ghép giá từ hai lượt kéo, và chưa BƯỚC nào nói giá của vòng xác nhận tầng 3 lấy từ đâu.

> **Khai 06/10/2026, SAU khi đọc mã để biết đường đi của giá và TRƯỚC khi viết dụng cụ hay chạy phép đo nào, ở một commit RIÊNG.**
>
> **Khai thêm, vì chúng xảy ra trước khi ký — chỉ ĐỌC MÃ, không đo giá:**
>
> - Agent sống **không đọc cache nào**: `run_daily` gọi `VNStockCollectorAgent.collect` mỗi lượt quét, nó kéo trực tiếp `Quote(...).history` theo thứ tự nguồn `vci` rồi `kbs` (`data_collectors.py`). Cache backtest (`backtest/data.py`) thử `kbs → tcbs → vci → dnse`. Hai thứ tự nguồn khác nhau, và BƯỚC 52 đã đo rằng hai nguồn là hai hệ số điều chỉnh.
> - Bảng `decisions` **không có cột giá** (`paper_trading.py`, DDL `decisions`: `seq, at, symbol, signal_date, score, recommendation, acted, skip_reason, components, reasons, data_quality`). Bảng `trades` có `entry_price`/`exit_price`, nhưng không phải đầu vào của `cham_bong`.
> - `cham_bong` là module thuần: giá do BÊN GỌI đưa vào (chưa có bên gọi — P3d chưa làm). Nhãn là `experiment_tran_dac_trung.nhan_vuot_ro`, tính từ cột `close` (`shift(-1)` cho vào, `shift(-h-1)` cho ra). **Ghi nhận ngoài phạm vi:** docstring của hàm nói *"vào ở giá mở cửa T+1"* nhưng mã dùng `close` của T+1; không sửa, không đo trong ĐO này.
> - Hai cache kết thúc trước ngày khai UV-001 (đọc nến CUỐI của mỗi file bằng `tail -qn1`, không đọc giá nào khác): A có 72 file kết thúc 2026-09-03, 49 file 2026-08-07, 1 file 2026-08-06; B có 123 file kết thúc 2026-09-10, 1 file 2026-09-09, 1 file 2025-10-08. Nên chúng không thể là nguồn nhãn cho ứng viên khai 02/10 — nhãn đầu tiên cần giá tới T + 22 phiên sau ngày ấy.
> - Đã thấy trước khi ký (từ BƯỚC 154, không phải từ đo này): 34,0% nến chung lệch `close`. **Chưa thấy** cấu trúc tỷ số theo thời gian, nhóm lệch theo mã, hay độ lớn bước. Các ngưỡng bên dưới được chọn khi chưa thấy chúng.

**Không có dụng cụ vì:** `tools/do24_lech_gia.py` chưa được viết ở thời điểm ký — chủ ý: ngưỡng phân loại và các lối đọc phải đứng TRƯỚC dụng cụ để không thể được chọn sau khi thấy số. Lệnh đọc ghi ở mục "Kết quả" khi dụng cụ vào.

### BA CÂU HỎI

1. Lệch `close` có **dạng điều chỉnh** (tỷ số `close_A / close_B` hằng theo đoạn, nhảy bậc tại một ngày rồi giữ) hay là lỗi / khác nguồn?
2. Giá của nhãn tầng 3 phải đến từ đâu, và nếu ghép giá từ hai lượt kéo thì nhãn sai bao nhiêu? (UV-001 — khai 02/10, nhịp 21 phiên — chưa có nhãn nào tính được; xem *Khung đọc* dưới.)
3. Vì sao ĐO 21 ngụ ý ~16.219 dòng seeded trong khi bản ở máy có 13.818? (Chỉ ĐẾM dòng; rẻ hay không đã đo ở dưới.)

A = `backtest/cache` (kéo 06/08–03/09), B = `backtest/cache_2018` (kéo 11/09). Điều kiện ghi nhận được về pull: mtime của file, không có thứ nào chắc hơn.

### Chặn rò — luật của dữ liệu

- Mọi giá bị cắt `< 2026-08-10` (`MOC_DA_NHIN`) lúc nạp, bằng đúng `tools/sang_ung_vien.nap_gia`/`cat_gia` cho quần thể P1 và bằng cùng phép cắt cho P2.
- **Không tính điểm, không tính IC, không đọc `score`/`components` của dòng nào.** Phần Q3 chỉ `COUNT(*)` và `COUNT(DISTINCT symbol, signal_date)` — không SELECT cột điểm.
- Không động `docs/ung-vien.json`, không xây P3d, không sửa file nào trong cache, **không gọi mạng và không import `vnstock`/`vnai`**: dữ liệu ở máy đủ cho cả ba câu; nếu một phép đo cần mạng thì kết cục là *chưa làm*.

### Quần thể và phép tái lập (M0 — nếu trượt thì DỪNG)

- **P1** = mã chung của hai cache đi qua `E.nap_gia` (rổ 71 mã), cắt `< 10/08`. **P2** = mọi file CSV có ở CẢ HAI thư mục (≤ 125), cột `time` cắt 10 ký tự đầu (cả hai định dạng `YYYY-MM-DD` và `YYYY-MM-DD hh:mm:ss`), cắt `< 10/08`.
- **M0a.** `so_hai_cache` trên P1 với dung sai 1e-6 phải ra ĐÚNG `n_nen_chung` = 80.018, `n_nen_khac` = 27.219, `n_ma_co_nen_khac` = 45. Lệch bất kỳ số nào → máy đo hỏng hoặc dữ liệu đã đổi → kết cục K0, không đọc gì tiếp.
- **M0b.** Số chữ số thập phân: nếu < 99,9% ô giá của A hoặc của B có ≤ 2 chữ số thập phân thì phép phân loại bên dưới (dung sai suy ra từ 0,01) không còn đứng → K0.
- **M0c — A có bị ghi lại sau khi chốt "bản neo" (11/09) không?** (a) mtime: số file của A có mtime sau 2026-09-11 (đã đo trước khi ký bằng `find cache -newermt 2026-09-04`: 0 file; mtime của A là 06/08, 08/08, 03/09); (b) băm nội dung từng file của A so với bản sao `vibe_cache_goc_20260911` (125 file, chép 11/09): số file khác băm. **Kết cục:** nếu (b) > 0 file khác thì A ĐÃ BỊ GHI LẠI sau chốt — lỗi nghiêm trọng (Quy tắc 1), BÁO leader ngay, không đợi hết ĐO; nếu 0 thì ghi *A không đổi từ 11/09 theo băm* — mtime và băm đều là bằng chứng chứ không phải chứng minh. In thêm độ phủ ngày đầu–cuối của A và B.

### M1 — chia lệch thành LÀM TRÒN và LỆCH THẬT

Giá làm tròn 2 chữ số, nên hai lượt kéo cùng một giá thật vẫn có thể khác nhau ≤ 0,01. Nến chung là **lệch thật** khi `|close_A − close_B| > 0,0101`; còn lại (khác nhau nhưng ≤ 0,0101) là **làm tròn**. In: số nến mỗi loại, số mã mỗi loại, theo năm.

### M2 — phân đoạn và phân loại (dung sai SUY RA, không chỉnh)

Trên nến chung của một mã: `ℓ_t = ln(close_A / close_B)`.
- **Điểm đổi bậc** là cặp nến liền nhau (theo chỉ số nến chung) có `|ℓ_t − ℓ_{t−1}| > 0,0202 / c`, với `c` = min của bốn giá `close` trong cặp (làm tròn ±0,005 mỗi giá cho sai số ≤ 0,0101/c ở mỗi `ℓ`).
- **Đoạn** = chuỗi nến giữa hai điểm đổi bậc. Đoạn đạt **một-hệ-số** nếu mọi nến trong đoạn thoả `|ℓ_t − ln k̂| ≤ 0,0202 / min(close_A, close_B)` với `k̂` = trung vị tỷ số của đoạn (chặn trôi dần từng bước nhỏ dưới ngưỡng).
  > **SỬA 06/10/2026, ở commit riêng, TRƯỚC khi có dụng cụ và trước mọi phép đo:** bản ký đầu viết dung sai `0,0101 / min(…)`. Khi viết dụng cụ tôi suy lại: mỗi `ℓ_t` lệch khỏi `ln k` tới `0,0101/c` (làm tròn hai giá) và `k̂` là trung vị nên cũng lệch tới `0,0101/c`; hiệu của hai số ấy tới `0,0202/c`. Dung sai `0,0101/c` sẽ loại oan một đoạn hệ-số-hằng thật có hai sai số làm tròn ngược dấu — thiên về K2, tức là đoạn đường làm tiêu chí khó đạt K1 hơn mức chứng minh được. Không có số đo nào của ĐO này đã được xem khi sửa.
- Mã **DẠNG ĐIỀU CHỈNH** khi có ≥ 1 nến lệch thật VÀ có ≤ 3 điểm đổi bậc VÀ mọi đoạn dài ≥ 5 nến VÀ mọi đoạn đạt một-hệ-số. (Đoạn ≥ 5 nến là "nhảy bậc rồi giữ"; một nến lạc hay hai nến lạc liền nhau không phải điều chỉnh.) Mã có nến lệch thật mà không thoả → **KHÔNG DẠNG ĐIỀU CHỈNH**. Mã không có nến lệch thật → KHỚP (không tính vào P_adj).
- **P_adj** = số NẾN lệch thật nằm trong mã DẠNG ĐIỀU CHỈNH / tổng nến lệch thật (đếm nến, không đếm mã — mã nhiều nến lệch nặng hơn).

**Kết cục Q1, ký trước:**
- **K1** — `P_adj ≥ 0,90`: lệch **mang dạng điều chỉnh**. Câu *"giá OHLCV tin được (local = CI)"* của trí nhớ dự án phải sửa thành *"tin được TRONG MỘT lượt kéo; giữa hai lượt kéo `close` có thể lệch tới x"* (x đọc từ M5).
- **K2** — `P_adj ≤ 0,50`: lệch **KHÔNG có dạng điều chỉnh**; nguyên nhân chưa biết (lỗi nguồn / khác nguồn / khác đường kéo); câu trí nhớ càng phải sửa và phải mở điều tra nguồn.
- **K3** — giữa hai ngưỡng: **hỗn hợp**, nói thẳng tỷ lệ, không ép về một phía.
- **K0** — M0 trượt hoặc M3 trượt: **không kết luận**.
- **Chặn "đẹp quá":** nếu `P_adj ≥ 0,99` thì M3 (phép đối chứng) phải đã qua cả bốn ô TRƯỚC khi chữ K1 được viết (Quy tắc 1: khớp đẹp thì nghi máy đo trước).
- **Điều K1 KHÔNG nói:** *dạng điều chỉnh* không chứng minh nguyên nhân là cổ tức hay chia tách. Không có bảng sự kiện doanh nghiệp ở máy; không gọi mạng. Ghi **"chưa làm"** cho việc đối chiếu bước nhảy với ngày giao dịch không hưởng quyền.

### M3 — ĐỐI CHỨNG của máy đo (bắt buộc, chạy cùng lượt, trên dữ liệu thật của B)

Máy phân loại bị nghi ngờ như một gác (`SKILL.md` Bước 3 điều 4). Bốn ô, mỗi ô dựng từ B của MỘT mã có nhiều nến:
1. **Không tiêm:** A := B → 0 nến lệch thật, mã KHỚP.
2. **Điều chỉnh tiêm:** A := B, nhân mọi nến trước một ngày D (giữa chuỗi) với 0,97 → mã phải DẠNG ĐIỀU CHỈNH, một điểm đổi bậc đúng ở D.
3. **Nhiễu hằng ngày:** A := B nhân hệ số ngẫu nhiên độc lập mỗi ngày trong ±0,5% → mã phải KHÔNG DẠNG ĐIỀU CHỈNH.
4. **Nến lạc:** A := B với MỘT nến nhân 1,05 → mã phải KHÔNG DẠNG ĐIỀU CHỈNH (đoạn dài 1 < 5).
Ô nào sai hướng → K0. Ô 3 và 4 là chỗ máy có khả năng trả DƯƠNG giả (Bước 3 điều 4: *"mẫu này CÓ KHẢ NĂNG cho kết quả dương không?"* — ở đây ngược: có khả năng cho dương giả không).

### M4 — lệch tập trung ở đâu (đọc ký trước)

Trên P2, tỷ lệ nến lệch thật theo: (i) định dạng cột `time` của A (`ngày` / `ngày-giờ`, 85/40 file theo đo cũ), (ii) nhóm mtime của A (06–08/08 · 03/09), (iii) năm của nến. **Lối đọc:** nếu một nhóm có tỷ lệ ≥ 5 lần nhóm kia (cùng phép chia) thì lệch **tập trung theo nhóm → nghi nguồn / đường kéo**, không phải sự kiện doanh nghiệp chung của thị trường; nếu tỷ lệ gần bằng nhau giữa nhóm thì không nói gì về nguồn. Riêng (iii): in cạnh số 0,000000 ở 32/33 mã của ĐO 5b để người đọc thấy vùng nào chứa lệch.

### M9 — cỡ lệch, tỷ lệ theo mã, và dựng lại câu của ĐO 5b

Trên nến lệch thật (M1): trung vị, p90 và cực đại của `|close_A/close_B − 1|` (phần trăm). Trên P1: phân phối tỷ lệ nến lệch thật THEO MÃ (trung vị theo mã, p90, số mã có tỷ lệ > 50%). **Dựng lại câu ĐO 5b** *"33 mã có OOS: khớp trung vị 0,000000 ở 32/33 mã"*: dùng đúng 33 mã có vùng OOS theo `docs/moc_du_lieu_sach.json`, in `|close_A − close_B|` trung vị mỗi mã trên TOÀN BỘ nến chung rồi trên riêng vùng OOS, cạnh tỷ lệ nến lệch thật của 33 mã ở mỗi vùng. **Lối đọc ký trước:** (i) trung vị bằng 0 KHÔNG mâu thuẫn với tỷ lệ lệch 34% khi tỷ lệ lệch của mã < 50%; ĐO 5b và ĐO 23 chỉ mâu thuẫn nếu câu *"cho CÙNG giá lịch sử"* sai theo CỠ lệch (p90, cực đại) hoặc theo tỷ lệ lệch riêng vùng OOS. (ii) Nếu trung vị theo mã vẫn 0 ở ≥ 32/33 mã và tỷ lệ lệch thật của 33 mã trong vùng OOS < 1%: ĐO 5b đúng trong phạm vi nó đo, và câu *"cùng giá lịch sử"* phải thu hẹp thành *"cùng giá ở vùng OOS"*. (iii) Ngược lại: câu ấy của BƯỚC 55 sai, đánh dấu 🔴 ở BƯỚC 159.

### M5 — hệ số

Với mọi đoạn `k̂` (M2): trung vị và cực đại của `|ln k̂|`, tỷ lệ `k̂ > 1` so với `k̂ < 1`, số đoạn mỗi mã. Chỉ MÔ TẢ; không có ngưỡng.

### M6 — sai số nếu GHÉP giá từ hai lượt kéo (Q2, đo được)

Với mọi (mã, vị trí t) trong P1 có `t`, `t+1`, `t+22` đều là nến chung < 10/08: `e = |ln r_{t+1} − ln r_{t+22}| × 100` (điểm phần trăm) — đúng phần nhãn sai nếu giá vào lấy từ lượt này còn giá ra từ lượt kia. In: số cửa sổ, tỷ lệ `e > 0,5` và `e > 2` điểm, cực đại, số mã chạm. **M7 (nhãn):** `E.nhan_vuot_ro(A, 21)` và `(B, 21)` trên cùng mã/ngày chung: tương quan hạng gộp, tỷ lệ ô `|chênh| > 0,5` điểm.

**Khung đọc cho P3d, ký trước (đây là lập luận cho NGƯỜI quyết, không phải kết quả đo):**
- Trong MỘT bảng giá kéo một lượt, hệ số điều chỉnh chung của bảng đó triệt tiêu trong `ln(P_{t+22}/P_{t+1})`; sai số chỉ sinh khi nối nhiều lượt kéo.
- **Nếu tỷ lệ `e > 0,5` điểm ≥ 1%:** khuyến nghị ghi *"P3d KHÔNG được ghép giá từ nhiều lượt kéo; mỗi lần chấm kéo MỘT bảng giá một lượt, phủ cả [T+1, T+22], từ đường kéo cùng họ nguồn với agent sống"*. **Nếu < 1%:** ghép chấp nhận được về độ lớn nhưng vẫn khuyến nghị một lượt (rẻ hơn kiểm).
- Hai cache không phải nguồn nhãn của UV-001 (kết thúc trước ngày khai). Lợi suất UV-001: **chưa có và chưa tính được**; ĐO này chỉ cho độ phơi (tỷ lệ cửa sổ có bước đổi hệ số). Phép so của tầng 3 là so CẶP (UV-001 so với điểm đang chạy trên CÙNG nhãn), nên sai số nhãn là chung cho hai vế và theo lập luận làm yếu cả hai IC chứ không nghiêng Δ — **chưa ai đo điều đó**.
  > ⚠️ **Vế trong ngoặc HẾT ĐÚNG từ 12/10/2026** (ghi thêm 13/10/2026, BƯỚC 187 — không sửa chữ đã ký): cache A được làm tươi tới 2026-10-12 (BƯỚC 185) nên nay chứa 6 phiên SAU ngày khai UV-001 (05/10 → 12/10). Vế chính vẫn đúng, nhưng vì LUẬT của P3d — nhãn lấy từ MỘT bảng giá kéo một lượt, `cham_xac_nhan.py` không đọc `backtest/cache*` — không còn vì ngày. Đừng dùng `backtest/cache` để xem trước bất cứ thứ gì về UV-001 trước mốc đọc (`docs/LO-TRINH.md`, H1).

### M8 — Q3: đếm dòng, chỉ đọc

`sqlite3` mở `mode=ro` hai file: `paper_trades.db` (mtime 29/09) và `paper_trades_seeded_insample.db`. Chỉ `COUNT(*)` và `COUNT(DISTINCT symbol, signal_date)`, tách `signal_date < 10/08` và `≥ 10/08`, và theo tháng. **Lối đọc ký trước:** so với 18.649 / 2.430 / 16.219 của ĐO 21. (a) Nếu `paper_trades.db` có tổng ≈ 18.649 và phần `< 10/08` = 16.219: phân rã 16.219 = 13.818 + X, rồi nói X là dòng lặp (tổng trừ distinct) hay dòng của lượt quét sống từ giữa 08 tới 10/08. (b) Nếu không khớp: ghi *chưa giải thích*, không đoán. Tab Sheets thật không được đọc (không dùng khoá Google); nên con số 18.649 ở ĐO 21 không tái lập được ở đây, chỉ so được bản sao ở máy.

### Điều ĐO này KHÔNG làm

Không tính điểm hay IC; không đọc dòng quyết định ≥ 10/08 ngoài việc đếm; không sửa cache; không đổi nhãn, cách chấm, hành vi giao dịch; không xây P3d; không gọi mạng; không đối chiếu bước nhảy với sự kiện doanh nghiệp; không đo `open` thay `close` ở nhãn.

### Kết quả ĐO 24 (06/10/2026)

Dụng cụ `tools/do24_lech_gia.py` vào SAU commit ký `427f126` (dung sai đoạn sửa ở `421975e`, cũng trước dụng cụ). Lệnh:
`./.venv/Scripts/python.exe tools/do24_lech_gia.py chay --cache <A> --cache-khac <B> --cache-goc <bản sao A> --db <paper_trades.db> --db <paper_trades_seeded_insample.db>`
(chẩn đoán: `chan-doan`; đối chứng: `doi-chung`). Số và cách đọc nằm ở `docs/STATE.md` BƯỚC 159; ở đây chỉ ghi kết cục đã ký:
**M0 qua** (tái lập 80.018 / 27.219 / 45; A không đổi từ 11/09 theo mtime và băm) · **M3 4/4 đạt** · **Q1 = K2** (`P_adj` 0,409, đúng chữ đã ký). Chẩn đoán SAU kết cục, KHÔNG ký trước: tính theo ĐOẠN thay cho theo MÃ là 0,544 — chỉ để
gợi ý cho một phép đo sau, không đổi K2 · **ĐO 5b dựng lại: lối đọc (iii)**
(3,05% nến lệch thật ở vùng OOS > 1%) · **M6: 0,088% cửa sổ `e > 0,5` điểm (< 1%)**, khuyến nghị P3d vẫn là MỘT lượt kéo ·
**Q3: chưa giải thích** (lối đọc (b)).

## ĐO 25 — kế hoạch vào lệnh B6 có hơn "mua mọi tín hiệu ở giá mở cửa phiên sau" không: phép đo THĂM DÒ theo MỖI tín hiệu, kể cả lệnh lỡ (khai 10/10/2026)

> **Khai 10/10/2026, TRƯỚC khi có dụng cụ đo, ở một commit RIÊNG.**
> - Người dùng duyệt nguyên văn: *"Duyệt cả 5 điểm (Recommended)"* cho bản nháp leader 10/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 178. Hai điểm do leader tự grep tìm ra (bất biến 6, chi phí đối xứng) đã sửa vào đây trước khi ký.
> - Đây là phép đo **thăm dò** (`docs/LO-TRINH.md` C2): không tính vào K, không bao giờ tự lên bản.

**Đã tra trùng:** BƯỚC 46 · BƯỚC 79 · BƯỚC 159 — ba mục đã tra, theo thứ tự dưới đây:
- ĐO 2 (độ trễ khớp T+1);
- ĐO 9 (Fibonacci, BƯỚC 79: Δalpha +0,22 trên nửa bề rộng KTC 0,57 — cắt lỗ cấu trúc không vào đường sinh lệnh);
- ĐO 24 (giá lệch giữa hai lần kéo → dùng MỘT lượt kéo).

**Không có dụng cụ vì:** dụng cụ viết SAU commit này (BƯỚC 178, commit sau).

### Câu hỏi
Theo phán quyết của `ke_hoach_vao_lenh.lap_ke_hoach` (MUA_NGAY · CHO_VUNG · BO_QUA · CHUA_LAP_DUOC), alpha của mỗi tín hiệu có khác alpha của cách đường thật đang làm không? Đường thật mua mọi mã đạt ngưỡng ở giá mở cửa phiên sau.

### Mã và hằng số
- `ke_hoach_vao_lenh` ĐÚNG như ở commit merge của PR #219 (`d44cc87`).
- Mọi hằng số GHIM ở đó: `CUA_SO_DAY`, `SO_PHIEN_XAC_NHAN_DAY`, `HE_SO_DEM_ATR`, `KEO_GIAN_TOI_DA_ATR`, `LUI_TOI_DA_ATR`, `SO_PHIEN_CHO`, `SL_HEP_NHAT`, `SL_RONG_NHAT`.
- Đổi bất kỳ hằng số nào sau khi nhìn số = vi phạm bất biến 7. Muốn đổi thì phải là ĐO mới, khai lại.
- Hằng số được chỉnh khi leader nhìn PHÁN QUYẾT (không nhìn kết cục) của 8 mã ngày 09/10/2026. Tín hiệu ngày ấy chưa có kết cục 20 phiên, nên không nằm trong vùng đo.

### Dữ liệu
- MỘT lượt kéo: `backtest/cache` (ĐO 24). Không ghép `backtest/cache_2018`.
- Ghi băm và mtime của thư mục cache vào kết quả. Đây là M0: không tái lập được thì DỪNG.

### Quần thể
- Mọi cặp (mã, ngày t) có điểm cuối ≥ `BUY_THRESHOLD` (62).
- Điểm lấy bằng đúng máy chấm mà `walkforward.py` dùng ở chế độ "theo ngày", độ trễ khớp 1, trên vùng ngoài mẫu mặc định của nó.
- Khử trùng theo (mã, t).
- KHÔNG áp các cổng riêng của sổ (VN-INDEX trên MA50, chất lượng dữ liệu, mã đang giữ, trần vốn). Nhóm "VN-INDEX trên MA50 tại t" chỉ báo kèm.
- Mỗi tín hiệu gọi `lap_ke_hoach(df ≤ t, price_multiplier(df), điểm, 62, bay_gio = sau giờ đóng cửa ngày t, san_giao_dich.san_cua(mã))`.

### Hai chính sách
Cả hai dùng chung khung H = 20 phiên, ra ở giá đóng cửa phiên t+H, và chịu CÙNG chi phí vòng `paper_metrics.ROUND_TRIP_COST_PCT`. KHÔNG mô phỏng trượt giá cho bên nào: áp trượt giá cho mua ngay mà không cho lệnh giới hạn sẽ làm B6 đẹp lên có hệ thống.
- **Nền:** mua ở giá mở cửa t+1 → r_B.
- **B6:**
  - `MUA_NGAY` → r_P = r_B;
  - `CHO_VUNG` → khớp ở phiên đầu tiên d ∈ [t+1, t+`SO_PHIEN_CHO`] có low(d) ≤ trần vùng − MỘT bước giá (`truot_gia.buoc_gia`, sàn theo mã); giá khớp = min(open(d), trần vùng); r_P = close(t+H) / giá khớp − 1 − chi phí. Không khớp → LỠ;
  - `BO_QUA` / `CHUA_LAP_DUOC` / LỠ → không nắm giữ.

### Thống kê chính (bất biến 6)
- Alpha mỗi tín hiệu = lợi nhuận − lợi nhuận CHUẨN trong đúng khoảng nắm giữ, theo định nghĩa chuẩn của `paper_metrics.vs_benchmark`. Không nắm giữ → alpha 0.
- Δ_i = alpha_P − alpha_B, lấy trung bình trên mọi tín hiệu duy nhất.
- KTC 95% bằng bootstrap theo KHỐI NGÀY tín hiệu, 10.000 lượt, hạt giống 20261010.

### Báo kèm (không quyết định kết cục)
- Chênh lợi nhuận thô;
- tỷ lệ mỗi phán quyết; tỷ lệ khớp của `CHO_VUNG`;
- r_B trung bình của nhóm `CHO_VUNG` KHỚP so với nhóm LỠ (phép thử "lệnh chờ tự chọn lệnh thua");
- Δ tách theo phán quyết;
- biến thể "chạm là khớp" (low ≤ trần vùng);
- nhóm VN-INDEX trên MA50.

### Kết cục (ký trước)
- **Chưa đủ:** N duy nhất < `N_TOI_THIEU` (113) → "chưa đủ để kết luận", không đọc dấu.
- **A — triển vọng:** cận DƯỚI KTC > 0. Việc tiếp theo DUY NHẤT được phép: khai ứng viên UV-002 cho C7 chạy bóng, theo luật tầng 3 (sớm nhất 11/2026, ≤ 1 ứng viên mỗi tháng). KHÔNG đổi đường thật.
- **B — chưa phân biệt được:** KTC chứa 0. B6 giữ chỉ để hiện, app ghi "đã đo (ĐO 25), chưa phân biệt được".
- **C — kém hơn:** cận TRÊN KTC < 0. B6 hiện kèm nhãn "đã đo (ĐO 25): kém hơn mua ngay ở giá mở cửa".
- **Quy tắc 1:** Δ trung bình > +2 điểm %/tín hiệu → soát lỗi TRƯỚC khi đọc: nhìn trộm (df ≤ t), giá khớp, chi phí, khử trùng, đơn vị giá.

### Đối chứng của máy đo (bắt buộc, cùng lượt)
- (i) phán quyết ép "luôn MUA_NGAY" → Δ ≡ 0;
- (ii) ép "luôn BO_QUA" → Δ = −trung bình alpha_B;
- (iii) xáo các nến SAU t → phán quyết không đổi.

### Điều ĐO này KHÔNG làm
Không đổi đường thật, không chọn hằng số, không đo luật thoát, không thay vòng xác nhận tầng 3.

## ĐO 26 — hai ngưỡng của nhãn sự kiện quyền (`NGUONG_LECH` 5%, `NOI_BIEN` 2%) có gắn nhãn đúng trên sổ thật không: đối chiếu với lịch sự kiện doanh nghiệp (khai 15/10/2026)

> **Khai 15/10/2026, TRƯỚC khi có dụng cụ đo, ở một commit RIÊNG.**
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 15/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 192.
> - Phép đo **kiểm một cái máy gắn nhãn**, không đo lợi thế: không tính vào K, không chạm điểm, ngưỡng mua hay đường lệnh.

**Đã tra trùng:** BƯỚC 176 · BƯỚC 182 · BƯỚC 159 — ba mục đã tra, và một điều phải khai:
- BƯỚC 176 (D2, dựng nhãn): hai ngưỡng ghi *"ĐỀ XUẤT, CHƯA ĐO"*, đặt TRƯỚC khi chạy trên sổ. Leader đo 10/10 trên 127 lệnh: 26 lệnh |f_vào − 1| > 5%; 2 `SU_KIEN_TRONG_LUC_GIU` (HDB #122, BID #19), 2 `LECH_KHAC` (SSI #100, VPB #110). Đó là phần sổ ĐÃ NHÌN qua nhãn; phân bố f thì chưa ai in.
  ⚠️ *(21/10/2026, BƯỚC 214)* Vế *"phân bố f thì chưa ai in"* đúng lúc ký; từ BƯỚC 193 (ĐO 26) dụng cụ in
  max và p95 của |f_vào − 1| ở nhóm sạch (0,0038 · 0,0028, kết cục K0), và `tools/do27_su_kien_quyen_chieu_tien.py`
  in cùng hai số mỗi lượt đọc. Phân bố đầy đủ vẫn chưa ai in. Câu ký giữ nguyên.
- BƯỚC 182 (loại khỏi điều kiện dừng): từ đây hai ngưỡng quyết định MẪU của điều kiện dừng; dương tính giả làm alpha đẹp lên.
- ĐO 24 (BƯỚC 159): lệch giá giữa hai lượt kéo; câu *"không có bảng sự kiện doanh nghiệp ở máy; không gọi mạng"*, đối chiếu với ngày GDKHQ **chưa làm**. ĐO 26 là lần đầu dự án dùng một bảng sự kiện.
- Khi soạn bản này leader đã xem lịch sự kiện của HDB, VNM, SSI (dữ liệu tham chiếu, CHƯA ghép với ngày của lệnh nào) để biết bộ mã sự kiện.

**Không có dụng cụ vì:** dụng cụ viết SAU commit này (BƯỚC 192, commit sau).

### Câu hỏi
Trên sổ lệnh thật, nhãn `SU_KIEN_TRONG_LUC_GIU` của `su_kien_quyen.kiem_lenh` (với hai ngưỡng hiện hành) có trùng với việc một sự kiện điều chỉnh giá THẬT SỰ có ngày GDKHQ rơi trong lúc giữ lệnh không? Và hai ngưỡng cách mức nhiễu bao xa?

### Mã và hằng số
- `su_kien_quyen` và `nen_su_kien_quyen` ĐÚNG như ở `main` lúc khai. `NGUONG_LECH` = 0,05 và `NOI_BIEN` = 0,02 GHIM.
- ĐO này KHÔNG chọn ngưỡng mới. Đổi ngưỡng sau khi nhìn số = vi phạm bất biến 7; muốn đổi thì phải là ĐO mới, khai lại.

### Dữ liệu (một lượt kéo mỗi nguồn; ghi giờ kéo và băm vào kết quả = M0)
- **Sổ:** sổ thật trên Sheets qua `doc_so_that.keo_ve_so_tam` (DB tạm). Lấy mọi lệnh có ngày vào, trừ `HUY`.
- **Giá:** `nen_su_kien_quyen.tai_nen` — đúng đường mà nhãn dùng trong `run_daily`.
- **Đáp án (nguồn độc lập với giá):** lịch sự kiện VCI (`vnstock.explorer.vci.company.Company(mã)._fetch_events`, mã `DIV,ISS`, lật hết trang). Đây là hàm nội bộ của thư viện, ghi rõ trong dụng cụ. Có bốn loại điều chỉnh:
  - **CK**: *Cổ phiếu thưởng* hoặc *Trả cổ tức bằng cổ phiếu*, tỷ lệ r, hệ số giá 1/(1+r);
  - **TM**: cổ tức tiền mặt v đồng; cỡ ước lượng = v ÷ giá vào sổ;
  - **QM**: quyền mua cho cổ đông hiện hữu; cỡ không tính được, chỉ gắn cờ;
  - **Bỏ qua**: phát hành riêng lẻ, cho CBCNV, chuyển đổi trái phiếu. Ba loại này không điều chỉnh giá.
- Sự kiện "trong lúc giữ" của một lệnh đã đóng là sự kiện điều chỉnh (CK/TM/QM) có `exright_date` ∈ (ngày vào, ngày ra].

### Thống kê chính (đếm, không suy tỷ lệ khi nhóm < 30)
- **DƯƠNG TÍNH GIẢ (quyết định):** lệnh đã đóng mang nhãn `SU_KIEN_TRONG_LUC_GIU` mà KHÔNG có sự kiện điều chỉnh nào trong lúc giữ. Báo riêng nhóm tiến-về-trước, là nhóm điều kiện dừng đang loại.
- **ÂM TÍNH GIẢ LỚN:** lệnh đã đóng có sự kiện CK hoặc TM trong lúc giữ với cỡ > `NGUONG_LECH` mà nhãn là `SACH` hoặc `LECH_KHAC`.
- **Biên của `NOI_BIEN`:** lấy các lệnh đã đóng qua cổng (|f_vào − 1| > 5%) mà KHÔNG có sự kiện trong lúc giữ. Ở nhóm này đo độ lệch xuống e = (thấp − giá ra ÷ f_vào) ÷ thấp, lấy 0 nếu giá ra ÷ f_vào ≥ thấp. In N, max, cả danh sách.
- **Biên của `NGUONG_LECH`:** lấy các lệnh KHÔNG có sự kiện điều chỉnh nào từ ngày vào tới ngày kéo (nguồn không thể đã điều chỉnh giá ngày vào). Ở nhóm này đo |f_vào − 1|: in N, max, p95.

### Đối chứng của máy đo (bắt buộc, cùng lượt; trượt thì KHÔNG kết luận)
- (i) **Ca dương đã biết:** HDB #122 phải có sự kiện CK 25% + 5% ngày 2026-10-09 trong lúc giữ, và nhãn `SU_KIEN_TRONG_LUC_GIU`.
- (ii) **Nguồn giá và lịch sự kiện có nói cùng một chuyện không:** lấy các lệnh có ít nhất một sự kiện CK hoặc TM từ ngày vào tới ngày kéo, và không có QM. Ở nhóm này so f_vào với hệ số lý thuyết F theo HAI mô hình:
  - **M_CK:** F = Π(1+r), bỏ qua TM;
  - **M_CKTM:** F = Π(1+r) × Π 1/(1 − v ÷ giá vào).

  Khớp nghĩa là |f_vào ÷ F − 1| ≤ 2%. In tỷ lệ khớp của cả hai mô hình và mọi lệnh trượt. Mô hình khớp nhiều hơn cho biết nguồn giá điều chỉnh theo quy ước nào; đó là báo kèm, không phải biến quyết định. Hai trường hợp dẫn tới **K0** vì lịch sự kiện không dùng được làm đáp án: nhóm có dưới 10 lệnh, hoặc cả hai mô hình đều khớp dưới 80%.
- (iii) **Cùng một tập loại:** tập lệnh tiến-về-trước đã đóng (có `created_at`) mang nhãn `SU_KIEN_TRONG_LUC_GIU` của dụng cụ phải TRÙNG tập mà `nen_su_kien_quyen.tap_loai` trả trong cùng lượt.

### Kết cục (ký trước)
- **K0 — không kết luận:** M0 trượt, hoặc (i) hoặc (ii) trượt.
- **A — giữ, đã đo:** 0 dương tính giả, 0 âm tính giả lớn, max e ≤ `NOI_BIEN`/2 và max |f_vào − 1| của nhóm sạch ≤ `NGUONG_LECH`/2. Việc được phép: thay chữ *"ĐỀ XUẤT, CHƯA ĐO"* ở hai hằng số bằng *"đo ở ĐO 26"*; giá trị không đổi.
- **A′ — giữ, biên mỏng:** 0 dương tính giả, 0 âm tính giả lớn, nhưng một biên trượt. Giữ giá trị và ghi biên đo được cạnh hằng số; không đổi gì khác.
- **B — có dương tính giả:** liệt kê từng lệnh. Lệnh nào thuộc tập điều kiện dừng đang loại thì **báo người dùng ngay**: một lệnh lỗ thật đang bị loại oan. Sửa nhãn = ĐO mới.
- **C — có âm tính giả lớn:** liệt kê; chiều an toàn (lỗ giả ở lại mẫu). Sửa = ĐO mới. B và C có thể cùng xảy ra.
- **Quy tắc 1:** nếu kết cục làm tập loại LỚN lên thì soát dụng cụ trước khi đọc. Nhưng ĐO này không đổi tập loại.

### Báo kèm (không quyết định kết cục)
- Bảng chéo nhãn × (có/không sự kiện trong lúc giữ), tách nhóm mô phỏng và nhóm tiến-về-trước.
- Hai lệnh `LECH_KHAC` (SSI #100, VPB #110): sự kiện nào rơi trong lúc giữ. Giả thuyết "gap ở SL trước BƯỚC 123" vẫn để ngỏ.
- Lệnh `KHONG_KIEM_DUOC` có sự kiện trong lúc giữ.
- Sự kiện TM: nguồn giá có điều chỉnh cho cổ tức tiền không. Dùng nhóm chỉ có TM sau ngày vào, so f_vào với 1/(1 − v ÷ giá vào).

### Điều ĐO này KHÔNG làm
Không đổi ngưỡng, nhãn, tập loại, điều kiện dừng, sổ hay Sheets; không dùng lịch sự kiện trong đường chạy thật. Muốn dùng nó làm nhãn là mốc D1, việc riêng.

## ĐO 27 — nhãn sự kiện quyền trên lệnh TIẾN-VỀ-TRƯỚC đóng SAU ngày ký: đo theo chiều tiến, đối chiếu lịch sự kiện VCI (khai 15/10/2026)

> **Khai 15/10/2026, TRƯỚC khi có dụng cụ đo, ở một commit RIÊNG.**
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 15/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 194.
> - Thay ĐO 26 (kết cục K0, BƯỚC 193). Cũng như ĐO 26, đây là phép đo **kiểm một cái máy gắn nhãn**, không đo lợi thế: không tính vào K, không chạm điểm, ngưỡng mua hay đường lệnh.
> - **SỬA 26/11/2026 (BƯỚC 303, người dùng ĐÃ DUYỆT 26/11/2026, không đổi tiêu chí):** đọc khối `### SỬA ĐO 27` ở CUỐI mục này TRƯỚC khi đọc mục *Dữ liệu* (câu *"Mỗi lượt đọc kéo mỗi nguồn MỘT lần"*) và mục *Nhịp đọc*; khối ấy (đã duyệt) THAY các câu nó nêu tên, chỉ cho lượt đọc mà băm sổ không đổi. Văn bản ký ở trên giữ nguyên.

**Đã tra trùng:** BƯỚC 192 · BƯỚC 193 · BƯỚC 182 — ba mục đã tra, và hai điều phải khai:
- BƯỚC 192–193 (ĐO 26): kết cục K0, vì giá trong sổ của lệnh mô phỏng là giá đã điều chỉnh tới NGÀY GHI SỔ, không phải giá khớp chưa điều chỉnh (lỗi 178). Lệnh tiến-về-trước thì ghi lúc khớp, nên tiền đề của nhãn đúng cho nhóm ấy.
- BƯỚC 182: điều kiện dừng chỉ loại lệnh tiến-về-trước đã đóng. Vì thế ĐO 27 đo đúng nhóm ấy.
- **Đã nhìn:** leader đã thấy toàn bộ sổ tới 15/10/2026 qua ĐO 26. Trên lệnh tiến-về-trước đã đóng tới ngày ấy, lệnh duy nhất mang nhãn là #122, và nó có sự kiện trong lúc giữ. Chẩn đoán ĐO 26 (khoảng tính từ ngày ghi sổ) cho lịch sự kiện khớp nguồn giá 77/78. Vì vậy quần thể của ĐO 27 chỉ gồm lệnh ĐÓNG SAU ngày ký: những lệnh ấy chưa ai nhìn.
- **Ngày ký là ngày của commit ký**, không phải ngày duyệt.

**Không có dụng cụ vì:** dụng cụ viết SAU commit này (BƯỚC 194, commit sau). Nó dùng lại các hàm thuần của `tools/do26_nguong_su_kien_quyen.py`.

### Câu hỏi
Trên lệnh tiến-về-trước đóng sau ngày ký, nhãn `SU_KIEN_TRONG_LUC_GIU` của `su_kien_quyen.kiem_lenh` (hai ngưỡng hiện hành) có trùng với việc một sự kiện điều chỉnh giá THẬT SỰ có ngày GDKHQ rơi trong lúc giữ lệnh không? Và hai ngưỡng cách mức nhiễu bao xa?

### Mã và hằng số
- `su_kien_quyen` và `nen_su_kien_quyen` ĐÚNG như ở `main` lúc ký. `NGUONG_LECH` = 0,05 và `NOI_BIEN` = 0,02 GHIM.
- Đổi ngưỡng sau khi nhìn số = vi phạm bất biến 7; muốn đổi thì phải là ĐO mới, ký lại.

### Dữ liệu
Mỗi lượt đọc kéo mỗi nguồn MỘT lần, ghi giờ kéo và băm (M0). Ba nguồn như ĐO 26: sổ thật qua `doc_so_that.keo_ve_so_tam`, giá qua `nen_su_kien_quyen.tai_nen`, lịch VCI `DIV,ISS` lật hết trang. Ba loại điều chỉnh CK · TM · QM và loại bỏ qua giữ đúng định nghĩa của ĐO 26.

### Quần thể và khoảng sự kiện
- **Quần thể:** lệnh tiến-về-trước (`paper_metrics.lenh_tien_ve_truoc`) có trạng thái `CLOSED` và **ngày ra SAU ngày ký**.
- **Sự kiện trong lúc giữ:** sự kiện điều chỉnh (CK/TM/QM) có `exright_date` ∈ (max(ngày vào, ngày ghi sổ), ngày ra]. Ngày ghi sổ là `created_at` theo giờ VN. Với lệnh tiến-về-trước, ngày ghi sổ ≤ ngày vào nên khoảng này là (ngày vào, ngày ra]; dụng cụ vẫn tính max để không phụ thuộc giả định ấy.

### Thống kê chính (đếm; không suy tỷ lệ khi nhóm < 30)
Định nghĩa của ĐO 26, áp lên quần thể trên:
- **DƯƠNG TÍNH GIẢ (quyết định):** mang nhãn `SU_KIEN_TRONG_LUC_GIU` mà KHÔNG có sự kiện điều chỉnh trong lúc giữ.
- **ÂM TÍNH GIẢ LỚN:** có sự kiện CK/TM trong lúc giữ với F > 1 + `NGUONG_LECH` (dạng nhân) mà nhãn là `SACH` hoặc `LECH_KHAC`.
- **DƯƠNG THẬT:** mang nhãn `SU_KIEN_TRONG_LUC_GIU` và có sự kiện trong lúc giữ.
- **Biên `NOI_BIEN`:** lệnh qua cổng của nhãn mà không có sự kiện trong lúc giữ; đo max e.
- **Biên `NGUONG_LECH`:** lệnh KHÔNG có sự kiện từ max(ngày vào, ngày ghi sổ) tới ngày kéo; đo max |f_vào − 1|.

### Đối chứng của máy đo (mỗi lượt đọc; trượt thì lượt ấy KHÔNG kết luận)
- (i) HDB #122 vẫn là ca dương: lịch có CK 5% + CK 25% GDKHQ 2026-10-09 trong lúc giữ, và nhãn `SU_KIEN_TRONG_LUC_GIU`. #122 đóng TRƯỚC ngày ký nên chỉ dùng làm đối chứng, không vào quần thể.
- (ii) **Giá ↔ lịch, khoảng tính từ ngày ghi sổ, trên MỌI lệnh trong sổ.** Lấy các lệnh có ít nhất một CK hoặc TM trong (max(ngày vào, ngày ghi sổ), ngày kéo] và không có QM. Ở nhóm này đo |f_vào ÷ F − 1| ≤ 2% theo M_CK và M_CKTM. Cần N ≥ 10 và mô hình tốt hơn khớp ≥ 80%. Leader đã thấy 77/78 ở chẩn đoán ĐO 26; mỗi lượt đọc đo lại trên dữ liệu kéo mới.
- (iii) Tập lệnh tiến-về-trước đã đóng mang nhãn của dụng cụ TRÙNG tập mà `nen_su_kien_quyen.tap_loai` trả trong cùng lượt.

### Nhịp đọc
Đọc kèm mỗi lượt soát định kỳ (7 ngày; lượt kế là lượt 13, hạn 21/10/2026), cộng dồn. Mỗi lượt đọc ghi MỘT dòng vào `docs/STATE.md` gồm M0, ba đối chứng, các số đếm và kết cục của lượt.

### Kết cục (ký trước), xét ở từng lượt đọc
- **K0:** M0 hoặc một đối chứng trượt ⇒ lượt ấy không kết luận.
- **B — có dương tính giả:** liệt kê từng lệnh. Lệnh ấy đang bị điều kiện dừng loại oan ⇒ **báo người dùng ngay**. Sửa nhãn = ĐO mới.
- **C — có âm tính giả lớn:** liệt kê. Đây là chiều an toàn: lỗ giả còn ở lại mẫu. Sửa = ĐO mới. B và C có thể cùng xảy ra.
- **CHƯA ĐỦ:** không B/C, nhưng quần thể < 30 lệnh hoặc có < 3 dương thật. Đọc tiếp ở lượt sau.
- **A — giữ, đã đo:** quần thể ≥ 30 lệnh, ≥ 3 dương thật, 0 dương tính giả, 0 âm tính giả lớn, max e ≤ `NOI_BIEN`/2, và max |f_vào − 1| của nhóm sạch ≤ `NGUONG_LECH`/2. Khi ấy thay chữ *"ĐỀ XUẤT, CHƯA ĐO"* ở hai hằng số bằng *"đo ở ĐO 27"*; giá trị không đổi. Một nhóm biên rỗng tính là biên trượt.
- **A′ — giữ, biên mỏng:** như A nhưng một biên trượt. Giữ giá trị, ghi biên cạnh hằng số.
- A hoặc A′ là kết cục CUỐI; sau đó ĐO 27 đóng. B ở bất kỳ lượt nào thì báo ngay, rồi vẫn đọc tiếp cho tới khi người dùng quyết.

### Điều ĐO này KHÔNG làm
Không đổi ngưỡng, nhãn, tập loại, điều kiện dừng, sổ hay Sheets. Không dùng lịch sự kiện trong đường chạy thật (đó là mốc D1). Không đọc lại lệnh đóng trước ngày ký.

### SỬA ĐO 27 — BƯỚC 303 (26/11/2026): LƯỢT ĐỌC KHI BĂM SỔ KHÔNG ĐỔI CHỈ GHI BĂM (NGƯỜI DÙNG ĐÃ DUYỆT 26/11/2026; KHÔNG ĐỔI TIÊU CHÍ)

> **Văn bản ký 15/10/2026 ở trên GIỮ NGUYÊN từng chữ.** Khối này THAY một câu của mục *Dữ liệu* và một câu của mục *Nhịp đọc*, và CHỈ cho lượt đọc mà sổ không đổi; câu hỏi, quần thể, khoảng sự kiện, thống kê chính, ba đối chứng, kết cục và mọi ngưỡng KHÔNG đổi. Khuôn là khuôn của `### SỬA ĐO 34` (giữ bản ký, thêm khối có ngày, nói vì sao, nói rõ chưa đọc gì). **Trạng thái: NGƯỜI DÙNG ĐÃ DUYỆT, 26/11/2026.** Câu hỏi người dùng nhận, nguyên văn: *"ĐO 27 (đọc sổ lệnh thật mỗi tuần): sổ không có lệnh mới từ 12/11 nên ba lượt gần đây ra cùng kết quả CHƯA ĐỦ. Khi băm sổ không đổi, có cần chạy đủ lượt đọc (kéo Sheets, đọc lịch sự kiện) không?"* Trả lời, nguyên văn: *"Sổ không đổi thì chỉ ghi băm (Recommended)"*, với nội dung lựa chọn *"Lượt đọc chỉ ghi 'băm sổ không đổi → kết cục giữ nguyên'; chạy đủ khi sổ có lệnh mới đóng. Sửa luật ĐO 27 trong bước 303 (đằng nào cũng hỏi sổ tay)."*
> - **Gốc.** Từ 12/11/2026 sổ không có lệnh mới đóng; ba lượt đọc liền (lượt 6, 7, 8) cùng băm sổ và cùng kết cục CHƯA ĐỦ, mỗi lượt vẫn kéo giá, đọc lịch sự kiện và chạy ba đối chứng trên cùng quần thể. Quần thể của ĐO 27 là lệnh tiến-về-trước ĐÓNG sau ngày ký: khi băm sổ không đổi thì quần thể không đổi.
> - **Chưa đọc gì.** Kết cục CUỐI (A hoặc A′) chưa có: mọi lượt đã đọc đều CHƯA ĐỦ (lượt 8: quần thể 6 lệnh, 5 có lịch, 0 DƯƠNG THẬT; `docs/STATE.md` BƯỚC 302). Khối này không thêm một lần đọc nào và không đổi cách đếm.

- Nhịp đọc, lượt đọc khi sổ không đổi: *"Mỗi lượt đọc ghi MỘT dòng vào `docs/STATE.md` gồm M0, ba đối chứng, các số đếm và kết cục của lượt."* → *"Mỗi lượt đọc kéo sổ MỘT lần chỉ-đọc từ Sheets và tính băm sổ. Nếu băm sổ BẰNG băm sổ của lượt đọc ĐẦY ĐỦ gần nhất thì ghi MỘT dòng `băm sổ không đổi → kết cục giữ nguyên` kèm băm và kết cục của lượt ấy; KHÔNG kéo giá, KHÔNG đọc lịch sự kiện, KHÔNG chạy ba đối chứng. Nếu băm khác (sổ có lệnh mới đóng, hay một lệnh đổi) thì chạy ĐỦ như bản ký: M0, ba đối chứng, các số đếm và kết cục."* — **Hướng:** trung tính
- Dữ liệu, lượt đọc khi sổ không đổi: *"Mỗi lượt đọc kéo mỗi nguồn MỘT lần, ghi giờ kéo và băm (M0)."* → *"Mỗi lượt đọc kéo SỔ MỘT lần (chỉ-đọc), ghi giờ kéo và băm sổ (M0). Chỉ khi băm sổ KHÁC băm của lượt đọc đầy đủ gần nhất thì kéo thêm giá và lịch VCI, mỗi nguồn MỘT lần, như bản ký."* — **Hướng:** trung tính (câu cũ nằm ở mục *Dữ liệu*, cùng một nhịp đọc; sổ tay thật của BƯỚC 303 không chỉ ra nó, phiên tự tìm ra khi kiểm câu âm)
- Kết cục (xét ở từng lượt đọc): không đổi chữ nào; lượt `băm sổ không đổi` mang đúng kết cục của lượt đầy đủ gần nhất (từ nay tới khi có lệnh mới đóng: CHƯA ĐỦ), và KHÔNG được đếm thêm vào bất kỳ số đếm nào (không tăng quần thể, không thêm dương thật). — **Hướng:** trung tính

**Người chốt:** người dùng, 26/11/2026, *"Sổ không đổi thì chỉ ghi băm (Recommended)"* (lời nguyên văn ở khối trên).
**Đã thấy:** kết cục CHƯA ĐỦ của lượt 6, 7, 8 (cùng băm sổ, không lệnh mới từ 12/11/2026; `docs/STATE.md` BƯỚC 302). Chỉ có vậy: không số đối chứng nào quyết định chữ sửa.
**Chưa đọc gì:** kết cục A · A′ · B · C (số chính) chưa có; khối này không đổi một ngưỡng nào.
**Commit tới origin/main:** `19a7950` (BƯỚC 194, ký ĐO 27 ngày 15/10/2026).
**Điều chưa kiểm (khai thẳng):** băm sổ bằng nhau KHÔNG bảo đảm giá và lịch sự kiện của quần thể bằng nhau: nguồn giá có thể hiệu chỉnh hồi tố hay lịch VCI có thể bổ sung một sự kiện cho lệnh đã đóng mà băm sổ không thấy. Trong các tuần sổ đứng yên, chữ sửa này chấp nhận không bắt được loại lệch ấy; nó bắt lại ở lượt đầy đủ kế (khi sổ có lệnh mới đóng) và không đổi kết cục CUỐI của ĐO 27 (đọc ở lượt đầy đủ).

## ĐO 28 — mô hình khớp ở phiên KỊCH TRẦN/SÀN MỘT GIÁ: lệnh mua không khớp ở phiên kịch trần, lệnh bán chờ qua phiên kịch sàn; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 20/10/2026)

> **Khai 20/10/2026, TRƯỚC khi có mã sửa và lượt chạy, ở một commit RIÊNG.**
> - Người dùng chốt 20/10/2026 qua hộp hỏi, nguyên văn: sửa mô hình — *"Sửa, làm sau 21/10 (Recommended)"*; định nghĩa — *"Một giá + đổi ≥ 90% biên (Recommended)"*; lệnh mua gặp phiên kịch trần — *"Huỷ lệnh (Recommended)"*; cache đo — *"Cache gốc acf6dca1 (Recommended)"*.
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 20/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 209. Mã sửa chỉ merge SAU lượt đọc 2 của ĐO 27 (21/10/2026).
> - Phép đo này **đổi một mô hình đo** theo bất biến 3 (giả định bất lợi khi nến không phân định được), không đo lợi thế: không chạm điểm, ngưỡng mua, không tính vào K.

**Đã tra trùng:** BƯỚC 123 · BƯỚC 136 · BƯỚC 199 — ba mục đã tra, và hai điều phải khai:
- BƯỚC 123 (gap dưới SL khớp ở giá MỞ CỬA, không ở SL): cùng họ giả định bất lợi. Mô hình mới dùng lại đúng đường ấy: phiên mở khoá đầu tiên khớp ở min(SL, giá mở cửa).
- BƯỚC 136 (lệnh mua không khớp đóng ở `HUY`, không xoá): lệnh mua gặp phiên kịch trần đi đúng đường `HUY` ấy, kèm lý do riêng.
- BƯỚC 199: bốn dòng của bảng chi phí trong `CLAUDE.md` gắn cache `acf6dca1…`; so số mới với bảng thì chạy cùng cache.
- `grep` các chữ *kịch trần · kịch sàn · khoá sàn · trắng bên · cao == thấp* trong `docs/STATE.md`, file này và bảng lỗi: chưa BƯỚC hay ĐO nào mô hình hoá khớp ở phiên khoá biên.
- **Đã nhìn:** 15–16/10 leader đo NGOÀI repo (dụng cụ nháp, cùng định nghĩa khoá biên) trên cache `01e9d9c7…` (cache hiện tại): sổ OOS dạng ĐO 22 có 0/619 lệnh vào ở nến kịch trần và 2/619 lệnh ra ở nến kịch sàn (−0,038 điểm/lệnh nếu bán ở giá mở cửa phiên mở khoá); IS ngưỡng 45 có 0 và 5/906 (−0,060); sổ thật 0/127 (dữ liệu tới 15/10). Nặng nhất PNJ #897: sổ ghi −7,82%, khoá sàn 4 phiên, ước −30,8%. Trên cache `acf6dca1…` CHƯA ai đếm. 20/10 leader đếm nến một giá trong cache hiện tại (dữ liệu thị trường, không sổ nào): 120.375 nến, 147 kịch trần và 149 kịch sàn theo định nghĩa dưới, 108 nến một giá không sát biên (chủ yếu VCF khối lượng 100 cổ phiếu, KOS, DCL).

**Không có dụng cụ vì:** mã sửa và lượt chạy làm SAU commit này (BƯỚC 209, commit sau). Ghép từng lệnh dùng `tools/do20_ghep_tung_lenh.py` có sẵn; máy đếm đối chứng (iii) viết sau commit này.

### Câu hỏi
Khi sổ ảo không còn khớp được ở phiên kịch trần/sàn một giá — mua ở phiên kịch trần thì không khớp, bán ở phiên kịch sàn thì chờ phiên mở khoá — alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cùng cache với bảng hiện hành, và kết luận *"THUA chuẩn có ý nghĩa"* có đứng không?

### Mô hình mới (ghim)
- **Khoá biên:** nến có cao = thấp (sai số 1e-9) VÀ |đóng ÷ tham chiếu − 1| ≥ 0,9 × biên độ của sàn (`data_quality.EXCHANGE_LIMITS`; sàn tra theo MÃ bằng `san_giao_dich.san_cua`). Tham chiếu là giá đóng cửa phiên trước, đúng giá `paper_runner` đang truyền cho mô hình khớp. Lên là KỊCH TRẦN, xuống là KỊCH SÀN. Hệ số 0,9 ghim. Câu *"không bao giờ suy trần bằng ngưỡng phần trăm"* của `CLAUDE.md` nói về MÀU bảng giá (một giá cụ thể có phải giá trần không); ở đây ngưỡng chỉ phân loại nến đã khoá, và biên 10% hấp thụ sai số làm tròn của giá trần.
- **Mua:** lệnh chờ khớp gặp phiên KỊCH TRẦN → `HUY`, không giá vào, lý do riêng (không dùng chữ "sàn từ chối lệnh").
- **Bán:** cắt lỗ chạm ở phiên KỊCH SÀN → không đóng; phiên sau xét lại như thường (giá còn dưới SL thì khớp ở min(SL, giá mở cửa) — đường BƯỚC 123). Lệnh `CLOSING` (đảo tín hiệu, trần thời gian) gặp phiên KỊCH SÀN → chờ phiên sau.
- Mua ở phiên kịch sàn, bán ở phiên kịch trần, nến một giá không sát biên: không đổi. Trượt giá, khối lượng, ngưỡng, điểm: không đổi.
- Lệnh còn kẹt khi hết dữ liệu: `dong_so_sach` đóng như hiện nay (giới hạn đã biết; đếm và in).

### Dữ liệu và lượt chạy
- **Cache:** bản chép của `scratch/vibe_cache_goc_20260911` vào thư mục nháp; băm bằng `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau lượt chạy — phải là `acf6dca1…` cả hai lần (M0).
- **Bộ nhớ hậu nghiệm:** bản chép `sl_pattern_memory.json` sha256 `e8b44cf8…`, như ĐO 18/20/22 và BƯỚC 199.
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2`, mỗi lượt một worktree, `VIBE_CACHE_DIR` trỏ bản chép: **A** = `main` lúc ký (mô hình cũ), **B** = nhánh BƯỚC 209 (mô hình mới). Ghép: `tools/do20_ghep_tung_lenh.py --doi-chung <A/wf_oos.db> --sua <B/wf_oos.db>`.

### Đối chứng của máy đo (trượt thì K0)
- (i) A tái lập ĐO 22: 619 lệnh OOS, alpha −1,68%, KTC [−2,24 ; −1,08], ngưỡng IS 45.
- (ii) M0: băm cache trước và sau đều `acf6dca1…`.
- (iii) Mọi lệnh OOS của A có ngày vào là phiên KỊCH TRẦN, hoặc ngày ra là phiên KỊCH SÀN (đếm từ cache bằng định nghĩa trên, in cả danh sách), phải KHÁC ở B: biến mất, hoặc ra ở ngày khác. Một lệnh như vậy mà B giữ nguyên nghĩa là mã sửa không chạy trên đường walk-forward.

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% của B và ngưỡng IS B chọn.
- Đếm: lệnh A vào ở kịch trần, lệnh A ra ở kịch sàn; ở B: số lệnh `HUY` vì kịch trần, số lần lệnh bán bị dời, số phiên dời dài nhất.

### Kết cục (ký trước)
- **K0:** (i), (ii) hoặc (iii) trượt, hoặc B không chạy xong.
- **A — đúng chiều:** Δalpha ≤ +0,05 điểm VÀ KTC của B vẫn loại 0 về phía âm. Kết luận giữ. `CLAUDE.md` thêm MỘT dòng dưới bảng chi phí: số của B, băm cache, *"mô hình khớp kịch trần/sàn (ĐO 28)"*; bốn dòng cũ giữ nguyên, ba dòng chưa chạy lại ghi rõ là mô hình khớp cũ.
- **B — Quy tắc 1:** Δalpha > +0,05 điểm. Soát mã sửa và máy đo TRƯỚC khi đọc tiếp; không thấy lỗi thì báo người dùng kèm ghép từng lệnh. `CLAUDE.md` không đổi cho tới khi người dùng quyết.
- **C — đổi kết luận:** KTC của B chứa 0 → báo người dùng ngay; `CLAUDE.md` không đổi cho tới khi người dùng quyết.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng, vẫn đọc theo ba kết cục trên.

### Báo kèm (không quyết định kết cục)
- Dải IS của B, nhất là dòng 45: số lệnh, kỳ vọng.
- Dây chuyền trần vốn: số lệnh chỉ ở A, chỉ ở B mà không dính phiên khoá biên nào (theo `do20`).
- Lệnh kẹt tới hết dữ liệu.

### Điều ĐO này KHÔNG làm
Không đọc sổ thật: lệnh đóng sau 15/10 là quần thể ĐO 27, và mã mới chỉ đổi sổ thật về sau, khi đã merge. Không chạy lại ba dòng còn lại của bảng, không chạy trên cache hiện tại. Không mô hình hoá khoá biên một phần (nến hai giá nhưng gần như trắng bên), không thêm trần khối lượng cho lệnh bán, không đổi ngưỡng hay điểm.

## ĐO 29 — walk-forward xét LỆNH ĐẶT SẴN (cắt lỗ) ở MỌI phiên, không chỉ phiên chấm: đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 21/10/2026)

> **Khai 21/10/2026, SAU khi #255 (ĐO 28) merge (`ed9a9ab`), TRƯỚC khi có mã sửa và lượt chạy, ở một commit RIÊNG.**
> - Người dùng chốt 20/10/2026 qua hộp hỏi, nguyên văn: *"Mở ĐO 29, sau khi #255 merge (Recommended)"*.
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 20/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 212.
> - Phép đo đổi MÁY ĐO backtest. Đường chạy thật (`run_daily`) chấm mọi phiên, không có phiên chỉ-khớp, nên sổ thật KHÔNG đổi.

**Đã tra trùng:** BƯỚC 46 · BƯỚC 26 · BƯỚC 209 — ba mục đã tra, và hai điều phải khai:
- BƯỚC 46 (ĐO 2): tách KHỚP (mọi phiên) khỏi CHẤM (cách `stride`); giữ nguyên CÓ CHỦ ĐÍCH *"một cây thủng stop-loss ở `t+1` vẫn vô hình, y như hôm nay"* để chỉ đổi một biến.
- BƯỚC 26: bác giả thuyết *"stride=2 bỏ sót lệnh chạm cắt lỗ"* bằng TỶ LỆ lệnh đóng bằng cắt lỗ (71,8% so với 69,9%) — phép bác không nhìn GIÁ khớp. Khoảng cách alpha stride 1↔2 (−0,58, mã và cache khi ấy) được ghi là *"không có cơ chế"*.
- BƯỚC 209 (ĐO 28): ca GIL tín hiệu 14/12/2022 — phiên mở khoá 21/12 mở 13,59, đáy 13,59, dưới SL 18.139; 21/12 là phiên chỉ-khớp nên lệnh ra 22/12 ở 16.200.
- **Đã nhìn:** leader thấy đúng MỘT ca (GIL) qua ĐO 28. Chưa ai đếm có bao nhiêu lệnh có phiên chỉ-khớp chạm SL, cũng chưa ai chạy bản xét mọi phiên.

**Không có dụng cụ vì:** mã sửa, dụng cụ đếm (iv) và lượt chạy làm SAU commit này.

### Câu hỏi
Khi walk-forward khớp lệnh đặt sẵn (cắt lỗ) ở MỌI phiên — cả phiên chỉ-khớp — alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…`, và kết luận *"THUA chuẩn có ý nghĩa"* có đứng không?

### Mô hình mới (ghim)
- Ở phiên chỉ-khớp, SAU `fill_pending` và `fill_closing`, xét lệnh đặt sẵn của vị thế đang mở ĐÚNG như nhánh cắt lỗ của `evaluate_open`: không xét ở chính phiên vào lệnh; `low ≤ SL` → khớp ở min(SL, giá mở cửa) qua `_gia_ban_that`; phiên kịch sàn một giá → chờ (ĐO 28). `CHOT_LOI_CUNG` bật thì TP được xét y như nhánh ấy (mặc định tắt).
- MỘT bản mã cho hai đường: nhánh lệnh đặt sẵn của `evaluate_open` tách thành một hàm dùng chung, không chép.
- KHÔNG đổi: nâng stop (trailing, hoà vốn), thoát theo tín hiệu, trần thời gian — vẫn chỉ ở phiên chấm. Lưới chấm, tập điểm quyết định, `stride`, độ trễ khớp, ngưỡng, điểm: không đổi.

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911`, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` cả hai lần (M0). Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`.
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2`, mỗi lượt một worktree: **A** = `main` lúc ký (mô hình ĐO 28), **B** = nhánh ĐO 29. Ghép `tools/do20_ghep_tung_lenh.py`.

### Đối chứng của máy đo (trượt thì K0)
- (i) A tái lập lượt B của ĐO 28: 617 lệnh, −1,68%, KTC [−2,24 ; −1,08], ngưỡng IS 45; ghép với `scratch/luu_do28/B_wf_oos.db`: giống hệt.
- (ii) M0: băm cache trước và sau đều `acf6dca1…`.
- (iii) **Ca thật:** ở B, lệnh GIL tín hiệu 14/12/2022 ra ngày 21/12/2022 bằng `STOP_LOSS`, giá ≤ 13.590 (giá mở cửa phiên ấy, trước trượt).
- (iv) A có 0 lệnh ra bằng `STOP_LOSS` ở phiên chỉ-khớp, B có > 0 (lịch phiên lấy từ `walkforward.lich_theo_ngay`; dụng cụ viết sau commit ký).

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% và ngưỡng IS của B.
- Số lệnh B ra bằng cắt lỗ ở phiên chỉ-khớp; với lệnh chung khoá A ↔ B mà ngày ra khác: lợi nhuận trung bình đổi bao nhiêu.

### Kết cục (ký trước)
- **K0:** (i)–(iv) trượt, hoặc B không chạy xong.
- **A — đúng chiều, nhỏ:** −0,29 < Δalpha ≤ +0,05 và KTC của B vẫn loại 0. Kết luận giữ. `CLAUDE.md`: dòng ĐO 28 dưới bảng chi phí thay bằng số của ĐO 29; bốn dòng cũ ghi rõ *"máy đo cũ: cắt lỗ chỉ xét ở phiên chấm"*.
- **A′ — đúng chiều, lớn:** Δalpha ≤ −0,29 (một nửa của nửa bề rộng KTC ĐO 22, 0,58) và KTC của B vẫn loại 0. Như A, cộng **báo người dùng**: ba dòng còn lại của bảng nên đo lại bằng máy đo mới (ĐO riêng).
- **B — Quy tắc 1:** Δalpha > +0,05. Soát mã sửa và máy đo TRƯỚC khi đọc tiếp; báo người dùng; `CLAUDE.md` không đổi cho tới khi người dùng quyết.
- **C — đổi kết luận:** KTC của B chứa 0 → báo người dùng ngay; `CLAUDE.md` không đổi.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Báo kèm (không quyết định kết cục)
- Khoảng cách stride 1↔2 của BƯỚC 26 (−0,58) đo trên mã và cache khác — chỉ nêu cạnh Δalpha, KHÔNG so trực tiếp.
- Dải IS của B; phân bố số phiên lệnh cắt lỗ ra sớm hơn so với A.

### Điều ĐO này KHÔNG làm
Không đổi lưới chấm, `stride`, nâng stop, ngưỡng hay điểm. Không chạy lại ba dòng còn lại của bảng, không chạy trên cache hiện tại. Không đọc sổ thật, không đổi đường chạy thật.

## ĐO 30 — NGHỈ SAU LỆNH LỖ: không mở lại CÙNG mã khi tín hiệu rơi trong 7 ngày lịch sau ngày ra của một lệnh đóng lỗ; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 23/10/2026)

> **Khai 23/10/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.**
> - Người dùng chốt 23/10/2026 qua hộp hỏi *"Ý 3 đi hướng nào?"*, nguyên văn: *"Soạn khai trước ĐO 30 (Recommended)"*.
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 23/10/2026.
> - Sổ tay hỏi thật ở BƯỚC 221.
> - Phép đo thêm một luật cho SỔ ẢO qua một tham số mặc định TẮT. Đường chạy thật (`run_daily`) KHÔNG đổi. Bật luật trên sổ thật là một quyết định RIÊNG của người dùng sau kết cục, không phải hệ quả tự động của ĐO này.
> - **Sửa TRƯỚC lượt chạy (23/10/2026, cùng BƯỚC 221, commit sau commit ký; chưa lượt nào chạy):** ĐO này là phép đo THĂM DÒ (`docs/LO-TRINH.md` C2: không tính K, không bao giờ lên bản). Câu cũ ở kết cục A⁺ trái tiền lệ C7 (một luật VÀO LỆNH có triển vọng thì khai ứng viên theo luật tầng 3, chỉ thay đường thật khi phán quyết khai trước cho phép) — lộ ra khi tự kiểm câu trả lời ÂM của sổ tay (nó cho rằng tầng 3 chỉ áp cho việc đổi điểm). Luật đo, giá trị 7, ngưỡng, đối chứng và các kết cục khác KHÔNG đổi.

**Đã tra trùng:** BƯỚC 212 · BƯỚC 209 — và một lượt tra từ khoá:
- BƯỚC 212 (ĐO 29): máy đo hiện hành và sổ OOS mà phần "đã nhìn" dưới đây đọc (`scratch/luu_do29/B_wf_oos.db`).
- BƯỚC 209 (ĐO 28): mô hình khớp kịch trần/sàn mà cả hai lượt giữ nguyên.
- `git grep` (cooldown · nghỉ sau · tái vào · vào lại · re-entry · whipsaw) trên `*.py`/`*.md` và `git log --grep` cùng từ khoá: 0 mục. `consider_entry` chỉ chặn mã ĐANG GIỮ (`open_position`), không nhìn lệnh đã đóng.
- Gốc ý: bảng 7 ý tưởng 16/10/2026 (ngoài repo), ý 3 *"dải không giao dịch"*; đánh giá lại 20/10: repo đã có dải 62/45.
- **Đã nhìn (leader, 23/10/2026, chỉ-đọc, cùng sổ OOS ấy):** 650 lệnh CLOSED; lý do ra STOP_LOSS 433 · SIGNAL_REVERSED 192 · HET_DU_LIEU 13 · MAX_HOLD 12; 506 lệnh đóng lỗ. Tái vào cùng mã sau MỌI lần thoát: ≤ 5 ngày lịch 224/617, trung vị 10 ngày. Sau thoát TÍN HIỆU: 30/179, trung vị 22. Lợi nhuận thô lệnh thoát tín hiệu: trung vị −1,90%. Theo đúng định nghĩa dưới: 227 tín hiệu cùng mã trong 0–7 ngày lịch sau một lệnh lỗ; sớm nhất DPM, GIL, HHP, HUT ra 07/04/2022 bằng `STOP_LOSS`, có tín hiệu mới cùng ngày.
- **CHƯA nhìn:** kết cục (giá, lợi nhuận, alpha) của bất kỳ lệnh vào lại nào; chưa chạy bản có luật. Nhìn trước là chế điều kiện sau khi thấy số (bất biến 7).

**Không có dụng cụ vì:** mã luật, cờ chạy, dụng cụ đếm (iv) và lượt chạy làm SAU commit này.

### Câu hỏi
Khi sổ ảo KHÔNG mở lại cùng mã trong 7 ngày lịch sau ngày ra của một lệnh đóng lỗ, alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…` — và đổi theo chiều nào?

### Luật mới (ghim)
- `consider_entry` có thêm một cổng: tham số `NGHI_SAU_LO_NGAY` > 0, và CÙNG mã có một lệnh CLOSED với giá ra < giá vào (giá khớp thật, đã trượt; mọi lý do ra), và ngày tín hiệu đang xét nằm trong [ngày ra ; ngày ra + `NGHI_SAU_LO_NGAY` ngày lịch] → KHÔNG mở, ghi lý do vào sổ như các cổng khác.
- `NGHI_SAU_LO_NGAY` mặc định **0 = tắt**. Lượt B đặt **7**. Một giá trị duy nhất, ghim trước; ĐO này không thử giá trị khác.
- Ngày LỊCH, không phải phiên: không cần lịch sàn, đường chạy thật và backtest đếm như nhau; 7 ngày lịch ≈ 5 phiên.
- KHÔNG đổi: ngưỡng, điểm, `stride`, độ trễ khớp, cắt lỗ, nâng stop, thoát tín hiệu, trần thời gian, trần vốn, mô hình khớp kịch trần/sàn.

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911`, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` cả hai lần (M0). Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…` (như ĐO 29).
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2` trên CÙNG nhánh ĐO 30: **A** = `NGHI_SAU_LO_NGAY` 0, **B** = 7. Cách truyền tham số vào lượt chạy viết sau commit ký. Ghép `tools/do20_ghep_tung_lenh.py`.

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt B của ĐO 29** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với `scratch/luu_do29/B_wf_oos.db`: giống hệt. Đây cũng là phép thử *"mặc định 0 không đổi gì"*.
- (ii) M0: băm cache trước và sau đều `acf6dca1…`.
- (iii) **Ca thật:** ở A, lệnh DPM tín hiệu 07/04/2022 (cùng ngày lệnh DPM trước ra bằng `STOP_LOSS`, lỗ) CÓ mặt; ở B, không lệnh DPM nào có tín hiệu trong 07/04–14/04/2022.
- (iv) Đếm theo đúng định nghĩa của luật — tín hiệu mở lệnh cùng mã trong 0–7 ngày lịch sau một lệnh lỗ: A = 227 (khớp số đếm 23/10), B = 0. Dụng cụ viết sau commit ký.

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% của từng lượt và ngưỡng IS của B.
- Số lệnh A, B; số lệnh có ở A mà không có ở B (bị luật chặn), số lệnh có ở B mà không có ở A (vốn được giải phóng — chế độ theo ngày có trần vốn 100%).

### Kết cục (ký trước)
Ngưỡng SUY RA từ nửa bề rộng KTC của A (= lượt B của ĐO 29: (−1,17 − (−2,28)) / 2 = 0,555): nhỏ = 0,28 (một nửa), lớn = 0,56.
- **K0:** (i)–(iv) trượt, hoặc B không chạy xong.
- **A — không phân biệt được:** −0,28 ≤ Δalpha ≤ +0,28. Giữ luật hiện tại (không nghỉ); ghi STATE; ý 3 gác lại. `CLAUDE.md` không đổi.
- **A⁺ — tốt lên vừa:** +0,28 < Δalpha ≤ +0,56. Báo người dùng; nếu người dùng chọn, khai ứng viên theo luật tầng 3 (`docs/LO-TRINH.md` C7: ≤ 1 ứng viên mỗi tháng; chỉ thay đường thật khi phán quyết khai trước cho phép). ĐO này không tự bật gì. ~~Bật trên sổ thật là một BƯỚC đổi luật riêng (hỏi sổ tay thật) chỉ khi người dùng chọn; không tự bật.~~ *(câu ký 23/10, ⚠️ HẾT ĐÚNG trước lượt chạy — xem đầu mục)*
- **B — Quy tắc 1:** Δalpha > +0,56. Giả định CÓ LỖI: soát mã luật và máy đo TRƯỚC khi đọc tiếp; báo người dùng; không đổi gì cho tới khi người dùng quyết.
- **C — xấu đi:** Δalpha < −0,28. Luật hại; ghi STATE; ý 3 gác lại.
- KTC của B chứa 0: báo người dùng ngay (kết luận *"THUA chuẩn có ý nghĩa"* có thể đổi); `CLAUDE.md` không đổi.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Báo kèm (không quyết định kết cục)
- Alpha của nhóm lệnh A bị luật chặn so với nhóm còn lại — chẩn đoán CƠ CHẾ, không phải tiêu chí.
- Số vòng mua–bán bớt đi và phần ma sát tương ứng (tầng 1 `paper_metrics.ROUND_TRIP_COST_PCT`).
- Phân bố khoảng cách (ngày lịch) từ ngày ra lệnh lỗ tới tín hiệu kế của cùng mã, ở A và B.

### Điều ĐO này KHÔNG làm
Không đổi đường chạy thật hay sổ thật (mặc định 0). Không thử số ngày khác 7, không đổi định nghĩa "lệnh lỗ" sau khi ký. Không đổi ngưỡng, điểm, `stride`, cắt lỗ, nâng stop. Không chạy lại ba dòng còn lại của bảng, không chạy trên cache hiện tại. Không đọc sổ thật.

## ĐO 31 — LỌC IMOM NHÓM THẤP: không mở lệnh khi momentum đặc thù 12 tháng của mã (đã trừ beta với VN-Index, bỏ tháng gần nhất) nằm ở 20% thấp nhất của cache; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 23/10/2026)

> **Khai 23/10/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.**
> - Gốc ý: tra cứu ngoài 23/10/2026 (leader), bài Hoàng Văn Hải, Trần Thị Tâm Châu, Phạm Văn Sơn (2022), *Tạp chí Khoa học và Công nghệ — Đại học Đà Nẵng* tập 20 số 12.1, tr. 103. Người dùng đáp đề xuất "IMOM dùng để lọc bỏ nhóm thấp", nguyên văn: *"Nên thử"*.
> - Người dùng chốt 23/10/2026 qua hộp hỏi *"IMOM đúng như bài báo chỉ tính được cho 10/650 lệnh OOS. Đo phiên bản nào?"*, nguyên văn: *"Rút gọn 12 tháng (Recommended)"*.
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 23/10/2026 (hộp hỏi *"Bản nháp khai trước ĐO 31: có duyệt để ký không?"*).
> - Sổ tay hỏi thật ở BƯỚC 223.
> - Phép đo THĂM DÒ (`docs/LO-TRINH.md` C2: không tính K, không bao giờ lên bản). Luật mới cho SỔ ẢO qua một tham số mặc định TẮT; đường chạy thật (`run_daily`) KHÔNG đổi. Kết cục có triển vọng thì người dùng chọn có khai ứng viên tầng 3 hay không (C7: ≤ 1 ứng viên mỗi tháng; chỉ thay đường thật khi phán quyết khai trước cho phép).
> - **Họ thử:** ĐO 31 là phép thứ nhất trong một họ ba phép dự kiến trên CÙNG vùng OOS (ĐO 31 IMOM · ĐO 32 độ rộng thị trường · ĐO 33 chốt sụt giảm của sổ; hai phép sau khai riêng). Ngưỡng KHÔNG hiệu chỉnh cho họ (thăm dò); mọi báo cáo kết cục ghi "phép k trong họ 3", và không kết cục nào đi tắt qua tầng 3.
> - **Bổ sung TRƯỚC lượt chạy (23/10/2026, cùng BƯỚC 223, commit sau commit ký; chưa có mã, chưa lượt nào chạy):** tra trùng của bản ký thiếu hai BƯỚC. Sổ tay (BƯỚC 223, câu trả lời ÂM) dẫn `docs/STATE.md` BƯỚC 7, tự kiểm bằng `tools/doi_chieu_trich_dan.py` (KHỚP): *"Anomaly được ghi nhận ở Việt Nam là ĐẢO CHIỀU, không phải momentum."* và *"Momentum VN yếu và biến mất khi kiểm soát rủi ro"* — nhận định về tài liệu ngoài cho momentum GIÁ, ghi ở đó là giả thuyết để kiểm, kèm vế chỉ tồn tại ở nhịp dài (hình thành 6 tháng, nắm 9 tháng). Lần theo đó ra BƯỚC 9: đảo chiều bị BÁC trên 69 mã (ô chính (21, 21) rho +0,0018; (5, 5) −0,0017; không ô nào khai trước là đọc được vượt sàn nhiễu). ĐO 31 đo momentum PHẦN DƯ 12 tháng bỏ tháng gần nhất — nhịp dài, và bài 2022 cũng thấy momentum giá thường không ý nghĩa khi kiểm soát. Luật, giá trị 0,20, ngưỡng, đối chứng và kết cục KHÔNG đổi.

**Đã tra trùng:** BƯỚC 221 · BƯỚC 212 — và một lượt tra từ khoá:
- BƯỚC 221 (ĐO 30): máy đo, sổ lượt A (`scratch/luu_do30/A_wf_oos.db`, sha256 `6ba2df97…`) và ngưỡng kết cục mà ĐO này dùng lại.
- BƯỚC 212 (ĐO 29): lượt B của nó là chính lượt A của ĐO 30 (651/651 dòng).
- `git grep -i` (IMOM · residual momentum · idiosyncratic · momentum đặc thù · momentum phần dư) trên `*.py`/`*.md`/`*.json` và `git log --grep` cùng từ khoá: 0 mục. `analysis_agents.MomentumAgent` chỉ dùng chỉ báo dao động ngắn (RSI, MACD, Stochastic, CCI, Williams %R, Momentum); repo chưa có momentum trung hạn hay momentum phần dư.
  > ⚠️ **Vế "repo chưa có momentum trung hạn hay momentum phần dư" HẾT ĐÚNG từ 23/10/2026** (ghi thêm 27/10/2026, BƯỚC 231 — không sửa chữ đã ký; soát định kỳ lượt 14 chỉ ra): BƯỚC 223 (ĐO 31) thêm `imom.py`, `tools/do31_loc_imom.py` và cổng `paper_trading.LOC_IMOM_PHAN_VI` = 0 (TẮT). Câu đúng lúc ký.
- **Bằng chứng ngoài (đọc từ bài gốc, 23/10/2026):** HOSE + HNX, phi tài chính, 7/2010–6/2021, có mã huỷ niêm yết (DataStream). Bảng 1, năm nhóm trọng số đều, lợi nhuận vượt phi rủi ro mỗi tháng: thấp 0,13% (t 0,35) · 2: 0,75% (t 2,21) · 3: 0,79% (t 2,46) · 4: 0,86% (t 1,24) · cao 0,92% (t 2,20) · cao − thấp 0,79% (t 2,99). Momentum giá thường (MOM) không ý nghĩa khi kiểm soát (−0,0027; t −0,85). Bảng 4: thị trường lên (lợi nhuận 36 tháng > 0) 1,22%/tháng (1%); thị trường xuống 0,11% (t 0,15). Không thấy đoạn nào trừ phí giao dịch.
- **Bản này LỆCH bài gốc ở ba chỗ, khai trước:** (1) chỉ trừ thị trường, không trừ quy mô/giá trị (repo không có số liệu sổ sách); (2) cửa sổ 12 tháng thay vì hồi quy 36 tháng — vì giá cache bắt đầu 10/2021 nên bản 36 tháng chỉ tính được cho 10/650 lệnh OOS; (3) lọc từng lệnh lúc vào thay vì danh mục tháng. Bài gốc vì thế ủng hộ Ý TƯỞNG "nhóm IMOM thấp là nhóm tệ", không ủng hộ con số nào ở đây.
- **Đã nhìn (leader, 23/10/2026, chỉ-đọc; `scratchpad/ytuong/imom_nhap.py` phiên 59808c4e; đọc sổ A CHỈ cột id, mã, ngày tín hiệu):** 650 lệnh CLOSED; 94 thiếu IMOM (không đủ 200 phiên) · 556 có IMOM · **109 rơi nhóm thấp** (19,6%; nền 20%). Sớm nhất 30/11/2022: AAA (phân vị 0,134), DCL (0,073), HVN (0,061), SHS (0,195), VCG (0,110), N = 82. IMOM thô ngày 02/01/2024: N = 83, từ −0,161 tới 0,183, trung vị 0,051, độ lệch chuẩn 0,067. Cache có 9 ngày |r| > 16% ở 5 mã (MBB 1 · MSR 4 · OIL 2 · SSI 1 · VTP 1) — dấu hiệu chia tách chưa điều chỉnh hoặc ngày chuyển sàn; GIỮ NGUYÊN vì máy đo dùng đúng dữ liệu ấy.
- **CHƯA nhìn:** giá ra, lợi nhuận, alpha của bất kỳ lệnh nào theo IMOM; chưa chạy bản có luật. Nhìn trước là chế điều kiện sau khi thấy số (bất biến 7).

**Không có dụng cụ vì:** mã luật, cờ chạy, dụng cụ đếm (iv) và lượt chạy làm SAU commit này.

### Câu hỏi
Khi sổ ảo KHÔNG mở lệnh cho mã có IMOM 12 tháng nằm trong 20% thấp nhất của cache vào ngày tín hiệu, alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…` — và đổi theo chiều nào?

### Luật mới (ghim)
- `r_i`, `r_m`: lợi nhuận ngày từ giá đóng cửa liên tiếp của mã và của `VNINDEX` trong cache.
- Ngày tín hiệu `t`. Cửa sổ W = các phiên có ngày trong [t − 12 tháng ; t − 1 tháng) — bỏ tháng gần nhất. Cần ≥ 200 phiên có cả `r_i` và `r_m`, không thì IMOM = THIẾU.
- β = hệ số góc OLS (có hệ số chặn) của `r_i` theo `r_m` trên W. `e = r_i − β·r_m` — KHÔNG trừ hệ số chặn, vì cửa sổ ước lượng trùng cửa sổ hình thành: trừ nó thì trung bình phần dư bằng 0 theo cấu tạo và IMOM ≡ 0.
- IMOM = trung bình(e) / độ lệch chuẩn(e, ddof = 1).
- Xếp hạng tại `t`: mọi mã trong cache (trừ `VNINDEX`) có IMOM; cần N ≥ 20, không thì không chặn. Phân vị = hạng tăng dần (hạng trung bình khi bằng nhau) / N. Bảng tính trên cache ĐẦY ĐỦ (không chia vùng theo mốc sạch) nhưng chỉ dùng giá trước `t − 1 tháng` — không nhìn tương lai.
- `consider_entry` có thêm một cổng: tham số `LOC_IMOM_PHAN_VI` > 0 và phân vị IMOM của mã tại `t` ≤ `LOC_IMOM_PHAN_VI` → KHÔNG mở, ghi lý do vào sổ như các cổng khác. IMOM thiếu → KHÔNG chặn. Vị trí: sau cổng "nghỉ sau lệnh lỗ" (ĐO 30), trước chốt C5.
- `LOC_IMOM_PHAN_VI` mặc định **0 = tắt**. Lượt B đặt **0,20**. Một giá trị duy nhất, ghim trước; ĐO này không thử giá trị khác.
- KHÔNG đổi: ngưỡng, điểm, `stride`, độ trễ khớp, cắt lỗ, nâng stop, thoát tín hiệu, trần thời gian, trần vốn, mô hình khớp kịch trần/sàn, `NGHI_SAU_LO_NGAY` (vẫn 0).

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911`, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` cả hai lần (M0). Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`.
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2` trên CÙNG nhánh ĐO 31: **A** = `LOC_IMOM_PHAN_VI` 0, **B** = 0,20. Cách truyền tham số vào lượt chạy viết sau commit ký. Ghép `tools/do20_ghep_tung_lenh.py`.

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt A của ĐO 30** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với `scratch/luu_do30/A_wf_oos.db`: giống hệt. Cũng là phép thử *"mặc định 0 không đổi gì"*.
- (ii) M0: băm cache trước và sau đều `acf6dca1…`.
- (iii) **Ca thật:** ở A, lệnh HVN tín hiệu 30/11/2022 (phân vị 0,061 trong N = 82) CÓ mặt; ở B, không lệnh HVN nào có tín hiệu 30/11/2022.
- (iv) Đếm theo đúng định nghĩa của luật — lệnh có IMOM ở phân vị ≤ 0,20 tại ngày tín hiệu: A = 109 (khớp số đếm 23/10), B = 0. Dụng cụ viết sau commit ký và phải tái lập 109 trên sổ A của ĐO 30.

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% của từng lượt và ngưỡng IS của B.
- Số lệnh A, B; số lệnh có ở A mà không có ở B, số lệnh có ở B mà không có ở A (vốn giải phóng — chế độ theo ngày có trần vốn 100%).

### Kết cục (ký trước)
Ngưỡng SUY RA từ nửa bề rộng KTC của A (= lượt A của ĐO 30: (−1,17 − (−2,28)) / 2 = 0,555): nhỏ = 0,28 (một nửa), lớn = 0,56 — cùng ngưỡng ĐO 30.
- **K0:** (i)–(iv) trượt, hoặc B không chạy xong.
- **A — không phân biệt được:** −0,28 ≤ Δalpha ≤ +0,28. Không lọc; ghi STATE; ý IMOM gác lại.
- **A⁺ — tốt lên vừa:** +0,28 < Δalpha ≤ +0,56. Báo người dùng; nếu người dùng chọn, khai ứng viên theo luật tầng 3 (C7). ĐO này không tự bật gì.
- **B — Quy tắc 1:** Δalpha > +0,56. Giả định CÓ LỖI: soát mã luật và máy đo TRƯỚC khi đọc tiếp; báo người dùng; không đổi gì cho tới khi người dùng quyết.
- **C — xấu đi:** Δalpha < −0,28. Lọc hại; ghi STATE; ý IMOM gác lại.
- KTC của B chứa 0: báo người dùng ngay (kết luận *"THUA chuẩn có ý nghĩa"* có thể đổi); `CLAUDE.md` không đổi.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Báo kèm (không quyết định kết cục)
- Alpha của 109 lệnh A bị lọc so với phần còn lại; alpha theo năm nhóm IMOM của lệnh A — chẩn đoán CƠ CHẾ, so với dự báo của bài gốc (nhóm thấp tệ nhất), không phải tiêu chí.
- Alpha của 94 lệnh A thiếu IMOM.
- Số vòng mua–bán bớt đi và phần ma sát tương ứng (`paper_metrics.ROUND_TRIP_COST_PCT`).

### Điều ĐO này KHÔNG làm
Không đổi đường chạy thật hay sổ thật (mặc định 0). Không thử phân vị, cửa sổ, số phiên tối thiểu hay thị trường chuẩn khác sau khi ký. Không thêm nhân tố quy mô/giá trị. Không bật luật nghỉ của ĐO 30. Không chạy lại ba dòng còn lại của bảng. Không đọc sổ thật.

## ĐO 32 — ĐỘ RỘNG THỊ TRƯỜNG THAY CỔNG VN-INDEX: không mở lệnh khi dưới 50% mã của cache đóng cửa trên MA50 của chính nó (thay cho "VN-Index dưới MA50"); đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…`, kèm một lượt không cổng thị trường (khai 24/10/2026)

> **Khai 24/10/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.**
> - Gốc ý: tra cứu ngoài 23/10/2026 (leader), repo `FTU-kudo/VN_Index_and_MA_ratio_analysis` (đo tỉ lệ mã HOSE trên MA10/20/50/200 mỗi ngày; không công bố kết quả kiểm chứng). Người dùng đáp nhóm ý từ repo ngoài, nguyên văn: *"ĐO xem rồi thêm ý tưởng nó vào Repo của mình."*
> - Người dùng chốt 24/10/2026 qua ba hộp hỏi, nguyên văn: *"MA50 · ngưỡng 50% (Recommended)"* (hộp *"ĐO 32 đo độ rộng thị trường theo cách nào?"*); *"Thay cổng VN-INDEX (Recommended)"* (hộp *"Cổng độ rộng thay hay thêm vào cổng VN-INDEX hiện tại?"*); *"Có, chỉ để báo kèm (Recommended)"* (hộp *"Có chạy thêm lượt C (tắt hẳn cổng thị trường) để đo chính giá trị của cổng VN-INDEX không?"*).
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 24/10/2026 (hộp hỏi *"Bản nháp khai trước ĐO 32: có duyệt để ký không?"*).
> - Sổ tay hỏi thật ở BƯỚC 224, TRƯỚC commit ký: câu trả lời ÂM; nó dẫn ĐO 25 làm tiền lệ, tự kiểm đúng và thêm vào tra trùng dưới đây (luật, giá trị, ngưỡng, đối chứng, kết cục không đổi so với bản người dùng duyệt).
> - Phép đo THĂM DÒ (`docs/LO-TRINH.md` C2: không tính K, không bao giờ lên bản). Hai tham số mặc định giữ nguyên đường hiện tại; đường chạy thật (`run_daily`) KHÔNG đổi. Kết cục có triển vọng thì người dùng chọn có khai ứng viên tầng 3 hay không (C7: ≤ 1 ứng viên mỗi tháng; chỉ thay đường thật khi phán quyết khai trước cho phép).
> - **Họ thử:** phép thứ HAI trong họ ba phép trên CÙNG vùng OOS (ĐO 31 IMOM — kết cục A · ĐO 32 · ĐO 33 chốt sụt giảm của sổ). Ngưỡng KHÔNG hiệu chỉnh cho họ (thăm dò); mọi báo cáo kết cục ghi "phép 2 trong họ 3". Lượt C là chẩn đoán, không phải phép thứ tư của họ: nó không quyết định kết cục và không đổi gì.

**Đã tra trùng:** BƯỚC 223 · BƯỚC 179 · BƯỚC 55 · PHASE 2 (20/08/2026) — và một lượt tra từ khoá:
- BƯỚC 223 (ĐO 31): máy đo, sổ lượt A (`scratch/luu_do31/A_wf_oos.db`, sha256 `dab0579d…`) và ngưỡng kết cục mà ĐO này dùng lại; lượt A của nó là lượt A của ĐO 30 (651/651 dòng).
- BƯỚC 179 (ĐO 25, sổ tay chỉ ra): đo trên mọi tín hiệu mà KHÔNG áp cổng riêng của sổ; nhóm "VN-INDEX trên MA50 tại t" chỉ là báo kèm của Δ giữa hai cách vào lệnh (trên MA50 n = 1.565, Δ +0,26 · dưới MA50 n = 390, Δ +0,00) — không phải alpha khi tắt cổng.
- BƯỚC 55 (ĐO 5): 4.941/8.935 quyết định OOS của lượt khi ấy bị cổng VN-INDEX chặn (55%), 309 trong số đó có điểm ≥ 62 — đếm cổng chặn bao nhiêu, KHÔNG đo cổng làm alpha đổi ra sao.
- PHASE 2 (20/08/2026, `docs/STATE.md`): cổng được làm cho LỘ RA (2A cache quá hạn ném `CacheQuaHanError` — ô C1; 2B báo cáo phiên nói lý do chặn). Cổng có từ commit `ea9192f` (thời "20 vòng tối ưu", trước walk-forward trung thực). `git log -S is_vni_bullish` và `grep` STATE: chưa BƯỚC nào đo alpha khi TẮT cổng — lượt C là lần đầu.
- `git grep -i` (breadth · độ rộng thị trường · do_rong · % mã trên MA) trên `*.py`: 0 mục. Chữ *breadth* ở `docs/STATE.md` BƯỚC 7 là độ rộng theo nghĩa Grinold — số cược độc lập — khác khái niệm.
- **Bản này LỆCH nguồn ngoài ở hai chỗ, khai trước:** (1) quần thể là cache của repo (83–86 mã mỗi ngày trong OOS; 86–124 trong IS vì 37 mã chỉ có giá từ 2025), không phải toàn HOSE — cache là ảnh chụp hiện tại nên có thiên lệch sống sót; (2) một MA (50) và một ngưỡng (50%), chọn trước theo cổng hiện tại và theo nghĩa "đa số", không dò. Nguồn ngoài không có con số kiểm chứng: ĐO này kiểm Ý TƯỞNG, không kiểm con số nào.
- **Đã nhìn (leader, 24/10/2026, chỉ-đọc; `scratchpad/do32/dem32.py` phiên 59808c4e trên bản chép cache gốc; cổng VN-INDEX đi qua đúng `market_filter.is_vni_bullish`; đọc sổ A CHỈ cột id, mã, ngày tín hiệu của lệnh và ngày tín hiệu, lý do của quyết định):** 709 ngày phiên từ 05/04/2022 tới 06/02/2025 (khoảng tín hiệu của sổ A), N 83–86. Hai cổng: VN-INDEX < MA50 và độ rộng < 50% **298** ngày · VN-INDEX < MA50, độ rộng ≥ 50% **21** · VN-INDEX ≥ MA50, độ rộng < 50% **33** · cả hai thuận **357** — trùng 655/709 ngày. Độ rộng nhỏ nhất 0,012 · trung vị 0,523 · lớn nhất 0,964. **105** lệnh A (trên 650) có độ rộng < 50% ở ngày tín hiệu, trên 21 ngày; sớm nhất HHV 08/09/2022 (0,494), rồi 30/11/2022 (0,446: AAA id 93, ACV, BAF, CII, DCL, DHG, GIL…). Quyết định A lý do *"VN-INDEX nằm dưới MA50"*: **4.804** trên 311 ngày, trong đó 278 quyết định trên 19 ngày có độ rộng ≥ 50%.
- **CHƯA nhìn:** giá ra, lợi nhuận, alpha của bất kỳ lệnh nào theo độ rộng hay theo cổng; chưa chạy bản có luật. Nhìn trước là chế điều kiện sau khi thấy số (bất biến 7).

**Không có dụng cụ vì:** mã luật, cờ chạy, dụng cụ đếm (iv) và lượt chạy làm SAU commit này.

### Câu hỏi
Khi cổng thị trường của sổ ảo là "dưới 50% mã của cache đóng cửa trên MA50 của chính nó thì không mở lệnh" THAY CHO "VN-Index dưới MA50 thì không mở lệnh", alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…` — và đổi theo chiều nào? (Chẩn đoán kèm: không có cổng thị trường nào thì sao.)

### Luật mới (ghim)
- Với mỗi mã của cache (trừ `VNINDEX`): chuỗi giá đóng cửa theo các dòng của chính mã; MA50 = trung bình 50 giá đóng cửa liên tiếp gần nhất, tính tới hết dòng ấy (cùng cách `market_filter.get_vni_df` tính `vni_ma50`).
- Ngày tín hiệu `t`. Mã được tính vào N(t) nếu có ≥ 50 dòng với ngày ≤ t; giá trị lấy ở dòng cuối có ngày ≤ t. Mã "trên" khi giá đóng cửa ≥ MA50 (cùng phép so `>=` của cổng VN-INDEX).
- Độ rộng(t) = số mã "trên" / N(t). Cần N(t) ≥ 20, không thì không chặn. Bảng tính trên cache ĐẦY ĐỦ (không chia vùng theo mốc sạch) nhưng chỉ dùng giá tới hết `t` — như cổng VN-INDEX; lệnh vẫn khớp ở giá mở cửa phiên sau.
- `consider_entry` có thêm một cổng: tham số `DO_RONG_NGUONG` > 0 và độ rộng(t) < `DO_RONG_NGUONG` → KHÔNG mở, ghi lý do vào sổ như các cổng khác. Độ rộng thiếu → KHÔNG chặn. Vị trí: ngay sau cổng VN-INDEX, trước cổng chất lượng dữ liệu (hai cổng mức thị trường đứng liền nhau).
- Tham số `CONG_VNI_BAT`: True = như hiện nay; False = bỏ qua hẳn `is_vni_bullish` (cả phép kiểm cache quá hạn ô C1 nằm trong nó) — chỉ dùng trong lượt đo.
- Mặc định `CONG_VNI_BAT` **True**, `DO_RONG_NGUONG` **0 = tắt** — đường hiện tại không đổi. Ba lượt: **A** = (True, 0) · **B** = (False, **0,50**) · **C** = (False, 0). Một giá trị duy nhất cho mỗi tham số, ghim trước; ĐO này không thử giá trị khác.
- KHÔNG đổi: ngưỡng, điểm, `stride`, độ trễ khớp, cắt lỗ, nâng stop, thoát tín hiệu, trần thời gian, trần vốn, mô hình khớp kịch trần/sàn, `NGHI_SAU_LO_NGAY` (vẫn 0), `LOC_IMOM_PHAN_VI` (vẫn 0).

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911` cho từng lượt, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` mọi lần (M0). Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`.
- Ba lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2` trên CÙNG nhánh ĐO 32, ba worktree tách rời, chạy song song: A, B, C như trên. Cách truyền tham số vào lượt chạy viết sau commit ký (khuôn `tools/do31_loc_imom.py`). Ghép `tools/do20_ghep_tung_lenh.py`.

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt A của ĐO 31** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với `scratch/luu_do31/A_wf_oos.db`: giống hệt. Cũng là phép thử *"mặc định không đổi gì"*.
- (ii) M0: băm cache trước và sau của cả ba lượt đều `acf6dca1…`.
- (iii) **Ca thật:** ở A, lệnh AAA tín hiệu 30/11/2022 (id 93; độ rộng 0,446, VN-INDEX ≥ MA50) CÓ mặt; ở B, KHÔNG lệnh nào có ngày tín hiệu 30/11/2022. Ở C, có ≥ 1 lệnh với ngày tín hiệu mà VN-INDEX < MA50 (ở A: 0).
- (iv) Đếm theo đúng định nghĩa của luật: lệnh CLOSED có độ rộng < 50% ở ngày tín hiệu — A = 105 (khớp số đếm 24/10), B = 0. Quyết định lý do *"VN-INDEX nằm dưới MA50"* — A = 4.804 (khớp), B = 0, C = 0. Quyết định lý do độ rộng — A = 0, C = 0, B > 0 và MỌI quyết định ấy rơi vào ngày có độ rộng < 50%. Dụng cụ viết sau commit ký và phải tái lập 105 và 4.804 trên sổ A của ĐO 31.

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% của từng lượt và ngưỡng IS của B.
- Số lệnh A, B; số lệnh có ở A mà không có ở B, và ngược lại (vốn giải phóng — chế độ theo ngày có trần vốn 100%).

### Kết cục (ký trước)
Ngưỡng SUY RA từ nửa bề rộng KTC của A (= lượt A của ĐO 31: (−1,17 − (−2,28)) / 2 = 0,555): nhỏ = 0,28 (một nửa), lớn = 0,56 — cùng ngưỡng ĐO 30, ĐO 31.
- **K0:** (i)–(iv) trượt, hoặc B không chạy xong. (C không chạy xong thì không phải K0; báo kèm thiếu.)
- **A — không phân biệt được:** −0,28 ≤ Δalpha ≤ +0,28. Giữ cổng VN-INDEX; ghi STATE; ý độ rộng gác lại.
- **A⁺ — tốt lên vừa:** +0,28 < Δalpha ≤ +0,56. Báo người dùng; nếu người dùng chọn, khai ứng viên theo luật tầng 3 (C7). ĐO này không tự bật gì.
- **B — Quy tắc 1:** Δalpha > +0,56. Giả định CÓ LỖI: soát mã luật và máy đo TRƯỚC khi đọc tiếp; báo người dùng; không đổi gì cho tới khi người dùng quyết.
- **C — xấu đi:** Δalpha < −0,28. Độ rộng là thước tệ hơn; ghi STATE; ý gác lại.
- KTC của B chứa 0: báo người dùng ngay (kết luận *"THUA chuẩn có ý nghĩa"* có thể đổi); `CLAUDE.md` không đổi.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Báo kèm (không quyết định kết cục)
- **Lượt C** — alpha(C) − alpha(A) là giá trị của chính cổng VN-INDEX (dương = cổng làm sổ TỆ đi), và alpha(C) − alpha(B); kèm KTC, ngưỡng IS của C, số lệnh C có ngày tín hiệu VN-INDEX < MA50 và alpha của chúng. |alpha(C) − alpha(A)| > 0,56 thì cũng soát theo Quy tắc 1 trước khi báo. Gỡ hay giữ cổng VN-INDEX ở đường thật là một luật khác — ĐO này không làm.
- Alpha của 105 lệnh A có độ rộng < 50% so với phần còn lại; alpha của lệnh B rơi vào 21 ngày "VN-INDEX < MA50, độ rộng ≥ 50%" (lệnh A không thể có).
- Số vòng mua–bán đổi và phần ma sát tương ứng (`paper_metrics.ROUND_TRIP_COST_PCT`).

### Điều ĐO này KHÔNG làm
Không đổi đường chạy thật hay sổ thật (mặc định giữ đường hiện tại). Không thử MA, ngưỡng, quần thể hay N tối thiểu khác sau khi ký. Không bật luật của ĐO 30 hay ĐO 31. Không chạy lại ba dòng còn lại của bảng. Không đọc sổ thật.

## ĐO 32b — CHẨN ĐOÁN SAU ĐO 32: cấu hình lượt A (cổng VN-INDEX, không cổng độ rộng) với ngưỡng GHIM 62 — tách phần do ngưỡng khỏi phần do cổng độ rộng (khai 24/10/2026, SAU khi thấy kết quả ĐO 32)

> **Khai 24/10/2026, SAU kết quả ĐO 32 (BƯỚC 224) và TRƯỚC mã, lượt chạy của chẩn đoán này, ở một commit RIÊNG.**
> - Lý do: ĐO 32 ra A⁺ (Δalpha +0,46) nhưng ngưỡng IS của lượt B nhảy 45 → 62, A và B chỉ chung 59 lệnh, và 105 lệnh cổng độ rộng chặn không tệ hơn phần còn lại (−1,75 · −1,72). Bản khai ĐO 32 đã ghi trước: *"Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng."*
> - Người dùng chọn 24/10/2026, nguyên văn: *"Có, khai ngắn rồi chạy (Recommended)"* (hộp hỏi *"Có chạy thêm một lượt chẩn đoán để tách phần do ngưỡng 62 khỏi phần do cổng độ rộng không?"*, mô tả phương án: một lượt, giữ cổng VN-INDEX, ghim ngưỡng 62). Cùng lúc người dùng chọn cho ĐO 32: *"Chờ xong họ 3 phép rồi quyết (Recommended)"*.
> - Sổ tay hỏi thật ở BƯỚC 225, TRƯỚC commit ký: câu trả lời ÂM; nó dẫn ba tiền lệ (ghim ngưỡng ở ĐO 2, lỗi 21, chẩn đoán sau kết cục), tự kiểm đúng và thêm vào tra trùng dưới đây.
> - **Đây là CHẨN ĐOÁN khai SAU khi đã thấy số:** nó KHÔNG đổi kết cục A⁺ đã ký của ĐO 32, không phải một phép của họ thử, không mở kết cục nào cho phép bật gì. Nó chỉ thêm một dòng đọc kèm cho quyết định của người dùng về ứng viên tầng 3. Một lượt duy nhất, ghim trước khi chạy; không thử ngưỡng khác.

**Đã tra trùng:** BƯỚC 224 · BƯỚC 46 · BƯỚC 154 · BƯỚC 159 · BƯỚC 193 — và các mục liên quan:
- BƯỚC 46 (ĐO 2, sổ tay chỉ ra): tiền lệ GHIM NGƯỠNG BẰNG TAY để luật chọn ngưỡng không kéo theo một trục nữa — `tools/do2_do_tre_khop.py`, mục *"VÌ SAO NGƯỠNG GHIM BẰNG TAY, KHÔNG ĐỂ LUẬT TỰ CHỌN"*.
- Lỗi 21 (`references/loi-da-mac.md`, sổ tay chỉ ra): *"tưởng một phép so 2×2 là 2×2, trong khi luật chọn tham số kéo theo một trục nữa"* — đúng hình dạng ĐO 32 gặp; bản khai ĐO 32 chỉ phòng nó bằng một dòng báo kèm.
- BƯỚC 154 · 159 · 193 (sổ tay chỉ ra): tiền lệ chạy chẩn đoán SAU kết cục đã ký mà không lật kết cục ấy.
- BƯỚC 224 (ĐO 32): ba lượt A, B, C lưu ở `scratch/luu_do32/` (A_wf_oos.db sha256 `8f7e419f…`, B `f8796978…`); sổ IS ở ngưỡng 62 của lượt A lưu thêm sau khi chạy: `scratch/luu_do32/A_wf_is_62.db` (sha256 `65c0b0dc…`).
- Bảng hiện hành trong `CLAUDE.md`: ngưỡng 62 là ngưỡng IS của hai dòng "theo mã" — khác chế độ (không có danh mục thật), không so trực tiếp với dòng "theo ngày".
- **Đã nhìn:** toàn bộ kết quả ĐO 32 (ba lượt, báo kèm, ghép). Dải IS của lượt A (log `scratch/luu_do32/luot_A.log`): ngưỡng 62 trên IS có 653 lệnh — đủ ≥ 30 nên luật chọn cũ sẽ chọn 62 khi dải chỉ còn 62. Đó là IS, không phải OOS.
- **CHƯA nhìn:** alpha OOS của dòng "BẬT · theo ngày" có cổng VN-INDEX ở ngưỡng 62 — chưa lượt nào chạy OOS ở cấu hình ấy.

**Không có dụng cụ vì:** cờ ghim ngưỡng của dụng cụ và lượt chạy làm SAU commit này.

### Câu hỏi
Ở ngưỡng GHIM 62, sổ có cổng VN-INDEX (cấu hình lượt A của ĐO 32) cho alpha OOS bao nhiêu — gần −1,26% (lượt B của ĐO 32, ngưỡng 62, cổng độ rộng) hay gần −1,73% (lượt A, ngưỡng 45, cổng VN-INDEX)?

### Luật (ghim)
- Cấu hình lượt A của ĐO 32: `CONG_VNI_BAT` True, `DO_RONG_NGUONG` 0; lượt 2 của `tools/do1_chi_phi_thuc_thi.py` (trượt giá BẬT · theo ngày).
- Dải ngưỡng dò IS chỉ còn MỘT giá trị **62** — đặt `walkforward.DAI_NGUONG` = [62.0] TRONG tiến trình, không sửa nguồn. Luật chọn ngưỡng không đổi (≥ 30 lệnh IS); IS ở 62 không đủ thì chẩn đoán không chạy được.
- KHÔNG đổi gì khác (mọi cờ ĐO 30–32 giữ mặc định).

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911`, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` cả hai lần. Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`. Một worktree tách rời ở commit mã.

### Đối chứng của máy đo (trượt thì không đọc)
- (i) M0: băm cache trước và sau đều `acf6dca1…`.
- (ii) Log in *"Ngưỡng chọn trên IS: 62"* và dải IS chỉ có một dòng (62).
- (iii) Sổ IS ở 62 của lượt này ghép với `scratch/luu_do32/A_wf_is_62.db` bằng `tools/do20_ghep_tung_lenh.py`: giống hệt — chứng tỏ ghim dải không đổi gì khác ngoài ngưỡng OOS.
- (iv) `tools/do32_do_rong.py --dem` trên sổ OOS: 0 quyết định lý do độ rộng; quyết định lý do VN-INDEX > 0.

### Đọc (ký trước; KHÔNG phải kết cục của ĐO 32)
Gọi alpha OOS của lượt này là α62. Nửa ngưỡng như ĐO 32: 0,28 (= nửa của nửa bề rộng KTC lượt A, 0,555).
- |α62 − α(B)| ≤ 0,28 VÀ |α62 − α(A)| > 0,28 → phần tốt lên của ĐO 32 đi với ngưỡng 62; cổng độ rộng không thêm gì phân biệt được.
- |α62 − α(A)| ≤ 0,28 VÀ |α62 − α(B)| > 0,28 → ngưỡng không giải thích; phần tốt lên đi với cổng độ rộng.
- Cả hai ≤ 0,28 (α(B) − α(A) = 0,46 < 2 × 0,28 nên vùng giữa có thể xảy ra) → không tách được.
- Cả hai > 0,28 → báo cả hai hiệu, không kết luận cơ chế.
- α62 tốt hơn α(B) quá 0,56 → Quy tắc 1: soát máy đo trước khi đọc.
- Mọi trường hợp: báo người dùng; không đổi gì ở nguồn; quyết định ứng viên tầng 3 vẫn chờ xong họ 3 phép như người dùng đã chọn.

### Báo kèm
- KTC 95% của α62; số lệnh; ghép (mã, ngày tín hiệu) với lượt B của ĐO 32 (cùng ngưỡng 62, khác cổng) và với lượt A (cùng cổng, khác ngưỡng).

### Điều chẩn đoán này KHÔNG làm
Không đổi kết cục hay ngưỡng của ĐO 32. Không thử ngưỡng nào khác 62. Không chạy cổng độ rộng ở ngưỡng 45. Không đổi đường chạy thật hay sổ thật.

## ĐO 33 — CHỐT SỤT GIẢM CỦA SỔ: vốn đã chốt của sổ tụt hơn 15% so với đỉnh thì chặn mua 20 phiên, rồi đặt lại đỉnh; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 24/10/2026)

> **Khai 24/10/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.**
> - Gốc ý: tra cứu ngoài 23/10/2026 (leader), repo `toreleon/Azoth` (`src/agent/backtestRunner.ts` @ `3490cdd`, đọc 24/10/2026 qua `gh api`): `BACKTEST_MAX_DRAWDOWN_FLOOR = 0.15`; mỗi lượt `peakMtm = Math.max(peakMtm, mtm)`, `freezeBuys = drawdown > BACKTEST_MAX_DRAWDOWN_FLOOR` — vốn theo giá thị trường, mở lại chỉ khi vốn hồi; không công bố kết quả kiểm chứng. Người dùng đáp nhóm ý từ repo ngoài, nguyên văn: *"ĐO xem rồi thêm ý tưởng nó vào Repo của mình."*
> - Người dùng chốt 24/10/2026 qua bốn hộp hỏi, nguyên văn: *"Vốn đã chốt (Recommended)"* (hộp *"ĐO 33 đo sụt giảm của sổ theo thước nào?"*); *"15% như Azoth (Recommended)"* (hộp *"Ngưỡng sụt giảm để chặn mua?"*); *"Chặn 20 phiên rồi đặt lại đỉnh (Recommended)"* (hộp *"Luật mở băng sau khi chặn mua?"*); và cho ĐO 30: *"Chờ xong họ 3 phép rồi quyết (Recommended)"*.
> - Người dùng duyệt nguyên văn: *"Duyệt cả bản nháp (Recommended)"* cho bản nháp leader 24/10/2026 (hộp hỏi *"Bản nháp khai trước ĐO 33 (sổ tụt hơn 15% so với đỉnh vốn đã chốt thì chặn mua 20 phiên, rồi đặt lại đỉnh): duyệt để ký sau khi #270 merge?"*).
> - **Sửa sau duyệt, TRƯỚC ký (leader 24/10/2026, báo người dùng):** bản duyệt ghi "ngày ra ≤ d"; nay "ngày ra < d". Lý do đọc từ mã: `walkforward.lich_theo_ngay` chạy các mã của một phiên theo thứ tự chữ cái, mỗi mã xử lý lệnh thoát của nó rồi mới xét mở lệnh — nên với "≤ d", mã đứng trước thấy một E, mã đứng sau thấy E khác trong CÙNG phiên, và dụng cụ không dựng lại được. "< d" cho mọi mã cùng phiên một E. Thước (vốn đã chốt), ngưỡng 15%, 20 phiên, luật mở băng không đổi.
> - Sổ tay hỏi thật ở BƯỚC 226, TRƯỚC commit ký: câu trả lời ÂM; nó dẫn bất biến 4 và ĐO 8 (BƯỚC 66), tự kiểm đúng; BƯỚC 66 thêm vào tra trùng dưới đây (luật, giá trị, ngưỡng, đối chứng, kết cục không đổi so với bản người dùng duyệt).
> - Phép đo THĂM DÒ (`docs/LO-TRINH.md` C2: không tính K, không bao giờ lên bản). Tham số mặc định TẮT; đường chạy thật (`run_daily`) KHÔNG đổi. Kết cục có triển vọng thì người dùng chọn có khai ứng viên tầng 3 hay không (C7).
> - **Họ thử:** phép thứ BA, cuối cùng, trong họ ba phép trên CÙNG vùng OOS (ĐO 31 IMOM · ĐO 32 độ rộng thị trường · ĐO 33). Ngưỡng KHÔNG hiệu chỉnh cho họ (thăm dò); mọi báo cáo kết cục ghi "phép 3 trong họ 3".
> - **Vì sao phải có luật mở băng (khác Azoth):** sổ này đóng phần lớn lệnh bằng cắt lỗ; khi bị chặn mua, sổ về tiền mặt trong vài phiên, vốn đã chốt đứng yên và luật "mở khi vốn hồi" của Azoth thành "ngừng mua vĩnh viễn".

**Đã tra trùng:** BƯỚC 221 · BƯỚC 223 · BƯỚC 224 · BƯỚC 66 — và một lượt tra từ khoá:
- BƯỚC 221 (ĐO 30): ý gần nhất — nghỉ sau lệnh lỗ, nhưng THEO MÃ; ĐO 33 chặn theo CẢ SỔ.
- BƯỚC 223 (ĐO 31): máy đo, sổ lượt A (`scratch/luu_do31/A_wf_oos.db`, sha256 `dab0579d…`) và ngưỡng kết cục mà ĐO này dùng lại.
- BƯỚC 224 (ĐO 32): lượt A của nó tái lập lượt A của ĐO 31 — 651/651 dòng giống hệt (`scratch/luu_do32/A_wf_oos.db`, sha256 `8f7e419f…`); kết cục A⁺ chờ người dùng sau khi xong họ.
- BƯỚC 66 (ĐO 8, sổ tay chỉ ra): số học của `paper_metrics.compute` ĐÚNG nhưng là nhân dồn tuần tự theo ngày ra — khác một danh mục thật khi lệnh chồng lấn (số hạng chéo, cấp vốn). Thước sụt giảm của ĐO 33 vì thế là thước của đường vốn ấy (đúng lựa chọn *"Vốn đã chốt"*), không phải sụt giảm của một tài khoản thật.
- `NGUYEN-TAC-DO-LUONG.md` bất biến 4 (đường vốn theo thời gian, không theo id): vốn đã chốt ở đây sắp theo ngày ra, đúng như `paper_metrics.compute`.
- `git grep -i` (circuit · chốt sụt giảm · đóng băng mua · dừng mua khi) trên `*.py` và STATE/TIEU-CHI/LO-TRINH/QUYET-DINH-CHO: 0 mục. `max_drawdown_pct` chỉ được BÁO (`paper_metrics.compute`, app, nhật ký "vì sao" của từng mã) và dùng để xếp hạng trong các script `optimize_*` đời "20 vòng tối ưu" — chưa bao giờ là một cổng của sổ.
  > ⚠️ **Vế "0 mục … chưa bao giờ là một cổng của sổ" HẾT ĐÚNG từ 24/10/2026** (ghi thêm 27/10/2026, BƯỚC 231 — không sửa chữ đã ký; soát định kỳ lượt 14 chỉ ra): BƯỚC 226 (ĐO 33) thêm `chot_sut_giam.py`, `tools/do33_chot_sut_giam.py` và cổng `paper_trading.CHOT_SUT_GIAM_NGUONG` = 0 (cổng có, đang TẮT). Câu đúng lúc ký.
- **Bản này LỆCH nguồn ngoài ở hai chỗ, khai trước:** (1) vốn ĐÃ CHỐT, không theo giá thị trường (người dùng chọn); (2) có luật mở băng 20 phiên rồi đặt lại đỉnh (người dùng chọn), Azoth thì không. Ngưỡng 15% lấy nguyên của Azoth, không dò.
- **Đã nhìn:** không gì về lợi nhuận. Log của ĐO 30, ĐO 31 không in sụt giảm (`grep -c -i "drawdown\|sụt giảm\|maxdd"` = 0 ở `luu_do31/luot_A.log`, `luu_do30/luot_A.log`, `luu_do30/luot_B.log`).
- **CHƯA nhìn:** đường vốn, sụt giảm, ngày nào chạm 15% của bất kỳ sổ nào. Vì thế ĐO này KHÔNG ghim trước được một ngày ca thật — đếm một ngày như vậy là nhìn lợi nhuận (bất biến 7); đối chứng (iii) thay bằng phép tự nhất quán bên dưới.

**Không có dụng cụ vì:** mã luật, cờ chạy, dụng cụ dựng lại máy trạng thái và lượt chạy làm SAU commit này.

### Câu hỏi
Khi sổ ảo ngừng mở lệnh 20 phiên mỗi lần vốn đã chốt của chính nó tụt hơn 15% so với đỉnh (rồi lấy vốn lúc mở băng làm đỉnh mới), alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…` — và đổi theo chiều nào?

### Luật mới (ghim)
- Vốn đã chốt tại ngày `d`: E(d) = 100 × ∏ (1 + r/100 × s/100) trên các lệnh CLOSED của CHÍNH sổ lượt chạy có ngày ra **< d** (đã chốt TRƯỚC phiên d), nhân theo thứ tự ngày ra — cùng công thức `paper_metrics.compute` (r = `net_return_pct()`, s = `size_pct`). Chưa có lệnh đóng: E = 100.
- Phiên = ngày có dòng `VNINDEX` trong cache. Máy trạng thái đi theo phiên từ phiên đầu tới ngày tín hiệu `t`, đỉnh P bắt đầu 100:
  - KHÔNG đóng băng: P = max(P, E(d)); nếu (P − E(d)) / P > 0,15 thì đóng băng từ phiên d (phép so `>` như Azoth).
  - Đóng băng từ d₀: chặn đúng 20 phiên d₀ … d₁₉. Ở phiên d₂₀: mở băng, P = E(d₂₀), rồi xét lại như trên.
- `consider_entry` có thêm một cổng: tham số `CHOT_SUT_GIAM_NGUONG` > 0 và sổ đang đóng băng ở `t` → KHÔNG mở, ghi lý do vào sổ (kèm mức sụt và ngày bắt đầu đóng băng). Vị trí: sau hai cổng mức thị trường (VN-INDEX, độ rộng), trước cổng chất lượng dữ liệu.
- `CHOT_SUT_GIAM_NGUONG` mặc định **0 = tắt**; `CHOT_SUT_GIAM_PHIEN` = 20. Hai lượt: **A** = 0 · **B** = **0,15**. Một giá trị duy nhất, ghim trước; ĐO này không thử giá trị khác.
- KHÔNG đổi: ngưỡng, điểm, `stride`, độ trễ khớp, cắt lỗ, nâng stop, thoát tín hiệu, trần thời gian, trần vốn, mô hình khớp kịch trần/sàn, `NGHI_SAU_LO_NGAY` (0), `LOC_IMOM_PHAN_VI` (0), `CONG_VNI_BAT` (True), `DO_RONG_NGUONG` (0).

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911` cho từng lượt, băm trước và sau — `acf6dca1…` mọi lần (M0). Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`.
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2` trên CÙNG nhánh ĐO 33, hai worktree tách rời: A, B như trên. Ghép `tools/do20_ghep_tung_lenh.py`.

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt A của ĐO 31** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với `scratch/luu_do31/A_wf_oos.db`: giống hệt.
- (ii) M0: băm cache trước và sau của cả hai lượt đều `acf6dca1…`.
- (iii) **Tự nhất quán (thay ca thật):** dụng cụ dựng lại máy trạng thái TỪ sổ B (lệnh CLOSED + lịch phiên) phải cho ĐÚNG tập ngày mà B ghi lý do chốt sụt giảm; mỗi khối đóng băng ≤ 20 phiên; và vì A, B giống hệt nhau tới lần đóng băng đầu, phiên đầu tiên dụng cụ thấy sụt > 15% trên sổ A phải là ngày đóng băng đầu của B.
- (iv) Đếm: A = 0 quyết định lý do chốt sụt giảm. B > 0 — hoặc B = 0, khi ấy sổ B phải giống hệt sổ A (ghép) và kết cục là A₀ bên dưới.

### Thống kê chính
- Δalpha = alpha(B) − alpha(A), kèm KTC 95% của từng lượt và ngưỡng IS của B.
- Số lần đóng băng, tổng số phiên bị chặn trong OOS; số lệnh A, B và lệnh chỉ có ở một bên.

### Kết cục (ký trước)
Ngưỡng SUY RA từ nửa bề rộng KTC của A (= lượt A của ĐO 31: 0,555): nhỏ = 0,28, lớn = 0,56 — cùng ngưỡng ĐO 30–32.
- **K0:** (i)–(iv) trượt, hoặc B không chạy xong.
- **A₀ — không kích hoạt:** B không đóng băng lần nào trong OOS. Ngưỡng 15% không chạm; ý gác lại; báo người dùng.
- **A — không phân biệt được:** −0,28 ≤ Δalpha ≤ +0,28. Không chặn; ghi STATE; ý gác lại.
- **A⁺ — tốt lên vừa:** +0,28 < Δalpha ≤ +0,56. Báo người dùng; nếu người dùng chọn, khai ứng viên theo luật tầng 3 (C7). ĐO này không tự bật gì.
- **B — Quy tắc 1:** Δalpha > +0,56. Giả định CÓ LỖI: soát mã luật và máy đo TRƯỚC khi đọc tiếp; báo người dùng; không đổi gì cho tới khi người dùng quyết.
- **C — xấu đi:** Δalpha < −0,28. Chặn hại; ghi STATE; ý gác lại.
- KTC của B chứa 0: báo người dùng ngay; `CLAUDE.md` không đổi.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Báo kèm (không quyết định kết cục)
- Ngày bắt đầu từng lần đóng băng của B; alpha của các lệnh A mở trong các khối ấy so với phần còn lại.
- Sụt giảm tối đa (vốn đã chốt) của A và B.
- Số vòng mua–bán đổi và phần ma sát tương ứng (`paper_metrics.ROUND_TRIP_COST_PCT`).

### Điều ĐO này KHÔNG làm
Không đổi đường chạy thật hay sổ thật (mặc định 0). Không thử ngưỡng, số phiên chặn, thước vốn hay luật mở băng khác sau khi ký. Không bật luật của ĐO 30–32. Không chạy lại ba dòng còn lại của bảng. Không đọc sổ thật.

## ĐO 30b — CHẨN ĐOÁN SAU ĐO 30: cấu hình lượt A (không nghỉ sau lệnh lỗ) với ngưỡng GHIM 50 — tách phần do ngưỡng khỏi phần do luật nghỉ (khai 24/10/2026, SAU khi thấy kết quả ĐO 30)

> **Khai 24/10/2026, SAU kết quả ĐO 30 (BƯỚC 221) và TRƯỚC mã, lượt chạy của chẩn đoán này, ở một commit RIÊNG.**
> - Lý do: ĐO 30 ra A⁺ (Δalpha +0,51) nhưng ngưỡng IS của lượt B nhảy 45 → 50, và A với B chỉ chung 200 lệnh (chỉ A 450 · chỉ B 339). Bản khai ĐO 30 đã ghi trước: *"Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng."* ĐO 32b (BƯỚC 225) vừa cho thấy đúng hình dạng ấy có thể là phần do ngưỡng.
> - Người dùng chọn 24/10/2026, nguyên văn: *"Gác ĐO 32; chẩn đoán ĐO 30 trước (Recommended)"* (hộp hỏi *"Ứng viên tầng 3 sau khi xong họ: xử lý ĐO 30 và ĐO 32 thế nào?"*, mô tả phương án: *"ĐO 30: chạy một lượt ghim ngưỡng 50 không nghỉ (giống ĐO 32b) để tách phần do ngưỡng 45→50, rồi bạn mới quyết khai hay gác."*).
> - Sổ tay hỏi thật ở BƯỚC 227, TRƯỚC commit ký: câu trả lời ÂM. Tự kiểm: ba ý đúng (tiền lệ ghim ngưỡng ở ĐO 2; dòng không nghỉ ở ngưỡng 50 chưa từng chạy OOS trên máy đo hiện hành; kết cục A⁺ chỉ mở quyền chọn của người dùng). Hai chỗ SAI: nó dẫn ĐO 16 · 23 · 24 · 26 làm tiền lệ "chẩn đoán", nhưng không mục nào là chẩn đoán sau một kết cục đã ký — tiền lệ đúng là BƯỚC 154 · 159 · 193 (đã dẫn ở ĐO 32b); và câu nó đặt trong ngoặc kép về A⁺ là diễn ý (`tools/doi_chieu_trich_dan.py`: LỆCH).
> - **Đây là CHẨN ĐOÁN khai SAU khi đã thấy số:** nó KHÔNG đổi kết cục A⁺ đã ký của ĐO 30, không tính vào K, không mở kết cục nào cho phép bật gì. Nó chỉ thêm một dòng đọc kèm cho quyết định của người dùng: khai ứng viên tầng 3 cho luật nghỉ hay gác. Một lượt duy nhất, ghim trước khi chạy; không thử ngưỡng khác.

**Đã tra trùng:** BƯỚC 221 · BƯỚC 225 · BƯỚC 46 · BƯỚC 154 · BƯỚC 159 · BƯỚC 193 — và các mục liên quan:
- BƯỚC 221 (ĐO 30): hai lượt lưu ở `scratch/luu_do30/` (A_wf_oos.db sha256 `6ba2df97…`, B `b36ca6bf…`). Sổ IS chỉ còn ở ngưỡng đã chọn (A_wf_is_45.db, B_wf_is_50.db) — sổ IS ở 50 của lượt A KHÔNG được lưu.
- BƯỚC 225 (ĐO 32b): tiền lệ trực tiếp — cùng cách ghim dải (`walkforward.DAI_NGUONG` trong tiến trình), cùng nửa ngưỡng 0,28, cùng bốn ô đọc.
- BƯỚC 46 (ĐO 2): ghim ngưỡng bằng tay (`tools/do2_do_tre_khop.py`, mục *"VÌ SAO NGƯỠNG GHIM BẰNG TAY, KHÔNG ĐỂ LUẬT TỰ CHỌN"*); ĐO 2 có dòng theo ngày ghim 50 (546 lệnh) nhưng ở máy đo CŨ — trước BƯỚC 123 (gap qua SL), ĐO 28, ĐO 29 — không so được.
- Lỗi 21 (`references/loi-da-mac.md`): luật chọn tham số kéo theo một trục nữa.
- BƯỚC 154 · 159 · 193: chẩn đoán sau kết cục đã ký mà không lật kết cục ấy.
- ĐO 32 lượt C (BƯỚC 224) cũng chọn ngưỡng 50 trên IS, nhưng KHÔNG có cổng thị trường — khác cấu hình, không dùng.
- **Đã nhìn:** toàn bộ kết quả ĐO 30 (hai lượt, báo kèm, ghép), kể cả mục *"Thăm dò SAU KHI NHÌN"* của BƯỚC 221: trên sổ OOS lượt A, chỉ giữ lệnh điểm ≥ 50 cho −1,95% [−2,63 ; −1,21] — đó là phép LỌC một sổ có sẵn, bỏ qua tương tác vốn (trần 100%), không phải một lượt chạy ở ngưỡng 50. Dải IS của lượt A (log `scratch/luu_do30/luot_A.log`): ngưỡng 50 trên IS có 888 lệnh, kỳ vọng −0,46 — đủ ≥ 30 nên luật chọn cũ chọn 50 khi dải chỉ còn 50. Đó là IS.
- **CHƯA nhìn:** alpha OOS của dòng "BẬT · theo ngày" KHÔNG nghỉ ở ngưỡng 50 trên máy đo hiện hành — chưa lượt nào chạy OOS ở cấu hình ấy.

**Không có dụng cụ vì:** cờ ghim ngưỡng của dụng cụ, phép đếm (iii) và lượt chạy làm SAU commit này.

### Câu hỏi
Ở ngưỡng GHIM 50, sổ không nghỉ sau lệnh lỗ (cấu hình lượt A của ĐO 30) cho alpha OOS bao nhiêu — gần −1,22% (lượt B của ĐO 30, ngưỡng 50, nghỉ 7 ngày) hay gần −1,73% (lượt A, ngưỡng 45, không nghỉ)?

### Luật (ghim)
- Cấu hình lượt A của ĐO 30: `NGHI_SAU_LO_NGAY` 0; lượt 2 của `tools/do1_chi_phi_thuc_thi.py` (trượt giá BẬT · theo ngày).
- Dải ngưỡng dò IS chỉ còn MỘT giá trị **50** — đặt `walkforward.DAI_NGUONG` = [50.0] TRONG tiến trình, không sửa nguồn. Luật chọn ngưỡng không đổi (≥ 30 lệnh IS); IS ở 50 không đủ thì chẩn đoán không chạy được.
- KHÔNG đổi gì khác (mọi cờ ĐO 30–33 giữ mặc định).

### Dữ liệu và lượt chạy
- Cache: bản chép của `scratch/vibe_cache_goc_20260911`, băm `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trước và sau — `acf6dca1…` cả hai lần. Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`. Một worktree tách rời ở commit mã.

### Đối chứng của máy đo (trượt thì không đọc)
- (i) M0: băm cache trước và sau đều `acf6dca1…`.
- (ii) Log in *"Ngưỡng chọn trên IS: 50"*, dải IS chỉ có một dòng (50), và dòng ấy trùng dòng 50 của dải IS lượt A ĐO 30: 888 lệnh · lợi nhuận −20,23% · kỳ vọng −0,46 · win rate 21,28 · vốn đỉnh 100,00 — chứng tỏ ghim dải không đổi gì khác ngoài ngưỡng OOS. Sổ IS ở 50 của lượt A không được lưu nên phép ghép sổ IS như ĐO 32b (iii) không làm được; dòng dải IS thay cho nó.
- (iii) `tools/do30_nghi_sau_lo.py --dem` trên sổ OOS: số tín hiệu cùng mã trong 0–7 ngày lịch sau một lệnh lỗ > 0 (luật nghỉ TẮT thật), và 0 quyết định mang lý do `paper_trading.LY_DO_NGHI_SAU_LO`.

### Đọc (ký trước; KHÔNG phải kết cục của ĐO 30)
Gọi alpha OOS của lượt này là α50. Nửa ngưỡng như ĐO 30: 0,28 (= nửa của nửa bề rộng KTC lượt A, 0,555).
- |α50 − α(B)| ≤ 0,28 VÀ |α50 − α(A)| > 0,28 → phần tốt lên của ĐO 30 đi với ngưỡng 50; luật nghỉ không thêm gì phân biệt được.
- |α50 − α(A)| ≤ 0,28 VÀ |α50 − α(B)| > 0,28 → ngưỡng không giải thích; phần tốt lên đi với luật nghỉ.
- Cả hai ≤ 0,28 (α(B) − α(A) = 0,51 < 2 × 0,28 nên vùng giữa có thể xảy ra) → không tách được.
- Cả hai > 0,28 → báo cả hai hiệu, không kết luận cơ chế.
- α50 tốt hơn α(B) quá 0,56 → Quy tắc 1: soát máy đo trước khi đọc.
- Mọi trường hợp: báo người dùng; không đổi gì ở nguồn; câu khai hay gác ứng viên tầng 3 cho luật nghỉ là của người dùng, sau chẩn đoán này.

### Báo kèm
- KTC 95% của α50; số lệnh; ghép (mã, ngày tín hiệu) với lượt B của ĐO 30 (cùng ngưỡng 50, khác luật nghỉ) và với lượt A (cùng luật, khác ngưỡng).
- Trên sổ của lượt này: alpha của nhóm lệnh mà luật nghỉ lẽ ra chặn (định nghĩa của `--dem`) so với phần còn lại — chẩn đoán cơ chế ở ngưỡng 50, không phải tiêu chí.

### Điều chẩn đoán này KHÔNG làm
Không đổi kết cục hay ngưỡng của ĐO 30. Không thử ngưỡng nào khác 50, không thử số ngày nghỉ khác 7. Không chạy luật nghỉ ở ngưỡng khác. Không đổi đường chạy thật hay sổ thật. Không đọc sổ thật.

## ĐO 34 — CẤU TRÚC GIÁ THEO LÝ THUYẾT DOW, CHỈ MUA / ĐỨNG NGOÀI: giữ một mã khi và chỉ khi thủy triều cấp swing là "tăng"; đo chỉ-đọc so với rổ, SMA200, time-series momentum và vào–ra ngẫu nhiên trên 71 mã, cache `acf6dca1…`, vùng trước mốc dữ liệu sạch; KTC = hàm KTC của sân đấu ở cấu hình được khoá bởi độ phủ ≥ 90% (khai 30/10/2026)

> **Khai 30/10/2026 (BƯỚC 245 = Lát 0b của đặc tả `docs/thiet-ke-dow-cau-truc.md`), TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.** Văn bản dưới đây là bản nháp ở mục 9.2 của đặc tả, NGUYÊN VĂN, trừ ba chỗ: (a) số hiệu; (b) câu KTC viết lại theo quyết định của người dùng (xem dưới); (c) câu về băm cache nay mang giá trị đọc lại lúc ký. Mọi "mục n.m" trong thân ĐO là mục của đặc tả ấy, trừ khi nêu tên tệp khác.
> - Gốc ý và phạm vi: người dùng 29/10/2026 (BƯỚC 244), nguyên văn: *"Tôi muốn nó thêm vào dự án mình, nhưng trước tiên hãy tìm hiểu thêm."* · *"hãy nghiên cứu sâu hơn về lý thuyết DOW. Khi đã hoàn thiện hãy áp nó vào dự án sao cho hợp lý."*; chọn phạm vi *"Module + hiển thị + đo chỉ-đọc (Recommended)"*. Cũng 29/10/2026: ký ĐO ở BƯỚC riêng, trước Lát 1 — *"BƯỚC riêng ngay sau khi duyệt, trước Lát 1 (Recommended)"*; giữ mặc định — *"Giữ (Recommended)"* (ATR(14) `(2, 4)`, con sóng 3/8 VÀ 10 phiên).
> - **Người dùng duyệt 30/10/2026, nguyên văn: *"Duyệt, sửa câu KTC (Recommended)"*** (hộp duyệt bản nháp ĐO Dow ở mục 9.2 để ký). Mô tả phương án: "Ký bản nháp, chỉ đổi câu KTC: dùng hàm KTC sân đấu theo cách được khoá ở việc 3 (độ phủ ≥ 90%). Lát 4 không chạy trước khi cách ấy được khoá. Cách tính được chọn trên mô phỏng sân đấu, không nhìn số Dow."
> - **Vì sao đổi câu KTC.** Bản nháp ghim "khối 10 phiên" và dùng lại hàm KTC của Lát 3 sân đấu. BƯỚC 243 đo đúng hàm ấy bằng mô phỏng (`docs/san-dau-do-phu.json`; `./.venv/Scripts/python.exe tools/san_dau.py do-phu --kiem`, 30/10/2026, mã thoát 0, dòng cuối `KHOP`): ở khối 10 phiên độ phủ danh nghĩa 95% chỉ đạt 54,25–77,4% trên ba dạng × n = 40 · 113 · 252 (dạng có cặp, dạng của thước 2: 59,05% · 71,2% · 77,4%), và 27 trên 27 ô của lưới (khối 5 · 10 · 21) dưới 90%, ô cao nhất 84,6% (đọc từ `docs/san-dau-do-phu.json` bằng một lệnh `python -c` đếm 27 ô, 27 dưới 0,9, tối đa 0,846). Ký "khối 10" là đóng đinh một cách tính đã biết là quá tự tin. Cách sửa (khối dài hơn, phương pháp theo lệnh, kiểm mô hình sinh) là việc của một BƯỚC khác, chưa có số hiệu lúc ký; cấu hình nó khoá là cấu hình ĐẦU TIÊN đạt ≥ 90%.
> - Sổ tay hỏi thật ở BƯỚC 245, TRƯỚC commit ký: câu trả lời ÂM (*"Không tìm thấy bất kỳ câu nào … nói ngược hay mâu thuẫn"*). Sổ tay lúc đó có 19 nguồn, `STATE.md` dừng ở BƯỚC 234 và KHÔNG thấy đặc tả Dow, nên câu hỏi dán các vế cần phán vào chính câu; lịch sử chat đã xoá trước khi hỏi. Tự kiểm bằng lệnh (chi tiết ở mục `BƯỚC 245` của `docs/soat-notebooklm.json`): ĐO 24 · 25 · 28 ký trước dụng cụ (`427f126` · `352168c` · `059e456`); C2 thăm dò không tính K (`docs/LO-TRINH.md` :207); SMA50 > SMA200 chỉ nằm trong điểm cuối; đáy xoay chỉ đặt cắt lỗ. Hai chỗ sổ tay nói rộng hơn nguồn: "đọc dữ liệu trước mốc là BẮT BUỘC" (nguồn chỉ gọi đó là vùng kiểm định chứng minh được là chưa nhìn) và "thiên lệch sống sót triệt tiêu" cho x_t (nguồn nói về alpha từng lệnh); bản khai này không dựa vào cả hai. Luật, giá trị, ngưỡng, đối chứng, kết cục không đổi so với bản người dùng duyệt, trừ câu KTC theo quyết định đã nêu. Giới hạn quan sát 30/10/2026: khung chat khoá nút Gửi khi câu dài hơn 3.900 ký tự; câu gửi dài 3.589.
> - Mốc `docs/LO-TRINH.md`: mượn **B5** (đặc tả mục 14, câu 2); một dòng riêng cho việc này gộp vào lần sửa `docs/LO-TRINH.md` kế — KHÔNG sửa ở BƯỚC này.
> - **SỬA 03/11/2026 (BƯỚC 252, người dùng ĐÃ DUYỆT 03/11/2026, chưa lượt chạy nào):** đọc khối `### SỬA ĐO 34` ở CUỐI mục này TRƯỚC khi đọc các khoản (ii), (iii), "Luật ghim" về trọng số, "Kết cục (ký trước)" và "Báo kèm"; khối ấy (đã duyệt) THAY các câu nó nêu tên. Văn bản ký ở trên giữ nguyên.
> - **Họ thử.** Một họ riêng (cấu trúc giá), KHÔNG cùng họ ba phép ĐO 31–33 của sổ ảo. Phép đo THĂM DÒ (`docs/LO-TRINH.md` C2: không tính K, không bao giờ lên bản); không đổi đường chạy thật.

**Đã tra trùng:** BƯỚC 244 · BƯỚC 243 · BƯỚC 223 · BƯỚC 179 · BƯỚC 173 · BƯỚC 7 — và một lượt tra từ khoá làm lại 30/10/2026 trên cây `0ae93d5` (`origin/main` sau PR #290), cùng các lệnh với bản nháp:
- `git grep -i -I "swing\|zigzag\|fractal\|choch\|break of structure\|dow theory" -- '*.py' ':!tests/'`: **0 dòng** (cũng 0 ở bản nháp 29/10). Cùng từ khoá trên `'*.py' '*.md'` (`git grep -c`, bỏ `tests/`): chỉ bốn tệp, đều là sản phẩm của BƯỚC 244 — `.claude/skills/dow-theory-analysis/SKILL.md` (9), `docs/HANDOFF.md` (1), `docs/STATE.md` (9, mục BƯỚC 244), `docs/thiet-ke-dow-cau-truc.md` (49); `docs/TIEU-CHI-DOC-TRUOC.md` 0; trong `tests/` một tệp, `tests/test_skill_quy_trinh.py` (gác của skill Dow, BƯỚC 244). Từ khoá tiếng Anh bỏ sót một chữ tiếng Việt, **khai thẳng:** `git grep -c -i "đáy xoay" -- '*.py' ':!tests/'` → `ke_hoach_vao_lenh.py` 17 · `app.py` 2 · `so_ke_hoach.py` 1 ("đỉnh xoay": 0 dòng). Đó là **đáy xoay** của BƯỚC 173 (B6, `ke_hoach_vao_lenh.py`): một bộ dò đáy một phía (low[i] ≤ min của 2 phiên trước VÀ < min của 2 phiên sau, trong 20 phiên gần nhất) chỉ để đặt cắt lỗ cấu trúc; nó đã được đo CÙNG CẢ kế hoạch ở ĐO 25 (BƯỚC 179, "chưa phân biệt được"). Nó KHÔNG là đối tượng của ĐO này: không có đỉnh, không nhãn HH/HL/LH/LL, không BOS/CHoCH, không thủy triều, không hai thời điểm `ngày xảy ra` / `ngày biết`, không phân biệt hai cấp; bản đặc tả mục 3 ghi "Swing / internal structure: KHÔNG" là đúng với nghĩa Dow nhưng bỏ sót bộ dò đáy này (lỗi của bản nháp, sửa ở đây; mô-đun mới phải nói rõ quan hệ với nó, không viết lại ngầm).
- `git log --all -i --grep "swing\|choch\|dow theory\|zigzag\|market structure"`: **2 commit** — `1071842` (BƯỚC 244, chính đặc tả này) và `9cb1d85` (BƯỚC 173, thông điệp commit nói chú thích ô kế hoạch vào lệnh "nearest swing low" — chính là đáy xoay ở trên). Bản nháp 29/10 ghi "năm commit"; lệnh ấy hôm nay ra hai, con số năm KHÔNG dựng lại được và không dùng ở đây.
- Khái niệm kề: `git grep -i -n "sma200\|ma200\|time-series momentum\|tsmom" -- '*.py' ':!tests/'` — SMA200 có ở `analysis_agents.py` (số hạng SMA50 > SMA200 của `TrendAnalysisAgent`, một thành phần của điểm cuối đã đo rho = −0,028, KTC [−0,104 ; +0,064], `MO-XE-KIEN-TRUC.md`), `data_collectors.py` (cách tính) và `experiment_tran_dac_trung.py` (đặc trưng `px_sma200` trong tám đặc trưng khai trước, khớp tuyến tính trong mẫu để đo TRẦN dự báo — BƯỚC 7, khác đối tượng: một mô hình gộp đặc trưng, không phải luật giữ / không giữ theo trạng thái). Bốn tệp còn lại có chữ (`run_daily.py`, `app.py`, `experiment_dao_chieu.py`, `tools/do21_luc_vong_xac_nhan.py`) chỉ nhắc ngưỡng 200 phiên để SMA200 tính được. `time-series momentum` / `tsmom`: 0 dòng trong mã. Không BƯỚC nào đo SMA200 hay time-series momentum như LUẬT VÀO LỆNH.
- Tiền lệ phương pháp: BƯỚC 223 (ĐO 31, momentum đặc thù 12 tháng làm bộ lọc, kết cục A) cho chuẩn kiểu momentum; BƯỚC 179 (ĐO 25) cho cách đo theo MỖI TÍN HIỆU; BƯỚC 243 cho độ phủ của hàm KTC (lý do câu KTC đổi).

**Đọc lại lúc ký (30/10/2026, cây `0ae93d5`; bản nháp ghi trước, đây là giá trị đọc lại):**
- Số `ĐO` lớn nhất: `grep -o '^## ĐO [0-9]*' docs/TIEU-CHI-DOC-TRUOC.md | sed 's/## ĐO //' | sort -n | tail -1` → **33** (kèm hai mục hậu tố chữ `ĐO 32b`, `ĐO 30b`) ⇒ số kế là **34**. Không giữ số 34 của bản nháp; đây là số đọc được.
- Số mã: `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tools'); import vn100_symbols as v; print(len(v.CUSTOM_WATCHLIST_SYMBOLS))"` → **71** (đúng như bản nháp; 71 giá trị phân biệt).
- Băm cache: `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` trên `C:\Users\cuong\Vibe_Stock_Analysis\vibe_cache_goc_20260911` (bản sao DUY NHẤT của cache gốc; thư mục được dời ở BƯỚC 219, ĐO 32 đọc nó từ `scratch/vibe_cache_goc_20260911` cũ) → `acf6dca1dd38d5157ee397bbccb7f82d662698b318a6dcf6b72617335bf44d6e`, 125 tệp `*.csv`, mtime 2026-09-11T03:11:30Z … 03:11:31Z (**khớp bản nháp `acf6dca1…`**). Cache nằm NGOÀI git (`backtest/cache/` bị ignore); lượt chạy Lát 4 phải băm lại trước và sau.

**Đã nhìn (phiên con của leader, 30/10/2026):** chỉ các số đếm ở trên (tra trùng, số ĐO, số mã, băm cache, độ phủ KTC của BƯỚC 243). **CHƯA nhìn:** mọi giá ra, lợi nhuận hay chuỗi giá của phép đo này; chưa có dòng mã cho mô-đun cấu trúc giá, chưa có dụng cụ, chưa có lượt chạy. Nhìn trước là chế điều kiện sau khi thấy số (bất biến 7).

**Không có dụng cụ vì:** mô-đun cấu trúc giá (Lát 1–2), dụng cụ đo và lượt chạy (Lát 4) làm SAU commit này; chỉ phép băm cache (`tools/do25_ke_hoach_vao_lenh.py`) đã có sẵn.

**Câu hỏi.** Nếu giữ một mã khi và chỉ khi thủy triều cấp swing (mục 5.8) là `tang` — biết tới hết nến `t`, vào ở giá mở cửa phiên `t+1`, ra khi điều kiện hết — thì lợi nhuận mỗi ngày của danh mục đó, trừ phần rổ cùng mức đầu tư, đổi bao nhiêu so với (i) cầm rổ, (ii) luật SMA200, (iii) luật time-series momentum, (iv) vào–ra ngẫu nhiên cùng thời gian nắm giữ — sau phí? Và CHoCH cấp swing có đi kèm lợi nhuận kế tiếp khác ngày ngẫu nhiên cùng mã cùng tháng không?

**Giả thuyết (đều là giả thuyết KHÔNG, phép đo có thể bác nó, và kết cục "không phân biệt được" là bình thường).**
- **H1 (trạng thái):** Δ = trung bình `x_t` của danh mục "thủy triều swing = tăng" ≠ 0 so với từng chuẩn (i)–(iv).
- **H2 (sự kiện):** sau CHoCH-lên cấp swing, lợi nhuận mã trừ rổ trong 21 phiên (từ mở cửa `t+1`) khác ngày ngẫu nhiên cùng mã cùng tháng lịch; sau CHoCH-xuống thì ngược lại. Chỉ ĐỌC lợi nhuận, không có vị thế bán khống (khả năng bán khống của nhà đầu tư cá nhân trên sàn VN chưa được nguồn nào xác nhận — NC §8 cuối).
- **H3 (mô tả, KHÔNG có suy diễn thống kê):** VN-INDEX như MỘT chuỗi: đếm sự kiện cấp swing và độ trễ. Cổ điển Dow cho ≈ một tín hiệu mỗi 1–3 năm mỗi chỉ số, nên lực rất thấp (NC §8 "Baselines and hygiene").

**Quần thể và cửa sổ.** 71 mã của `vn100_symbols.CUSTOM_WATCHLIST_SYMBOLS` (`vn100_symbols.py:28`), cache giá `acf6dca1…` (băm đọc lại LÚC KÝ 30/10/2026 bằng `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc`: `acf6dca1dd38d5157ee397bbccb7f82d662698b318a6dcf6b72617335bf44d6e`, 125 tệp — mục *Đọc lại lúc ký* ở trên). Vùng đọc kết cục chính: với mỗi mã, các phiên có `time` < mốc của mã trong `docs/moc_du_lieu_sach.json` (`moc_theo_ma`) — vùng mà các vòng tối ưu của dự án chưa thể nhìn (bất biến 8); các phiên trước vùng ấy dùng làm KHỞI ĐỘNG của bộ dò, không tính lợi nhuận. Vùng sau mốc báo RIÊNG, ghi "đã nhìn bởi các vòng tối ưu khác"; không gộp. Kết cục chính chỉ đọc MỘT LẦN. (Cache là ảnh chụp rổ hiện tại, nên có thiên lệch sống sót: nó thổi kỳ vọng, không thổi alpha khớp mức — NGUYEN-TAC-DO-LUONG.md, bảng "chỗ hỏng âm thầm".)

**Luật ghim (một giá trị cho mỗi tham số; ĐO không thử giá trị khác).**
- Mặc định hiển thị: ATR(14) `(k_nội bộ, k_swing) = (2, 4)`; con sóng 3/8 VÀ 10 phiên (mục 5.3, 5.8). **Lợi nhuận chính (H1, H2) chỉ đọc ở mặc định.** Mọi ô còn lại của lưới (mục 5.3: 10 ô; con sóng: 18 ô, chỉ để ĐẾM) báo ĐỦ trong phụ lục, kèm câu "ô tốt nhất không phải một kết quả"; không ô nào được dùng để đổi mặc định.
- Vào lệnh: mở cửa phiên `t+1`; ra: mở cửa phiên sau phiên điều kiện hết. Khớp bằng cùng cơ chế sổ ảo cho các ràng buộc đã đo: nến kịch trần một giá thì lệnh mua huỷ; ra gặp kịch sàn thì chờ phiên mở khoá (`vong_doi_lenh.khoa_bien`, NGUYEN-TAC-DO-LUONG.md bất biến 3).
- Phí: `paper_metrics.ROUND_TRIP_COST_PCT` mỗi vòng, và một lượt độ nhạy ở 0,76% (cận trên của dải bán lẻ, `CLAUDE.md`); trượt giá bước giá theo `truot_gia` như tầng 2.
- Mỗi mã nặng `1/71` khi đang giữ (không đòn bẩy, mức đầu tư `e_t ≤ 1`); phần còn lại là tiền mặt.
- Chuẩn: (i) rổ đều trọng số 71 mã, không phí ngoài một vòng mua đầu và bán cuối; (ii) mã giữ khi đóng cửa > SMA200 của chính nó, biết tới hết `t`; (iii) trọng số mỗi mã = trung bình của dấu lợi nhuận 21, 63, 252 phiên, cắt về [0, 1] — dạng long-only của tín hiệu 1/3/12 tháng (Hurst–Ooi–Pedersen, NC §3.4, §8); (iv) vào–ra ngẫu nhiên: cho mỗi mã, cùng số khoảng nắm giữ và cùng độ dài từng khoảng, đặt ở ngày bắt đầu ngẫu nhiên, 1.000 lượt rút, **kèm** một lượt bản đồng bộ thời gian (dịch vòng chuỗi trạng thái của mã đi một số phiên ngẫu nhiên ≥ 252) để cắt bỏ phần "đúng thời điểm" nhưng giữ cấu trúc kéo dài.
- Thước đo chính: `x_t = r_t(danh mục) − e_t × r_t(rổ)` (khuôn thước 1 của `docs/thiet-ke-c1-san-dau.md` mục 8.2), cộng dồn ở điểm phần trăm vốn. Cột thô `r_t(danh mục) − r_t(rổ)` LUÔN in cạnh. Đối tượng sánh với alpha từng lệnh (`paper_metrics.vs_benchmark`) báo thêm, tách riêng (mẫu = khoảng nắm giữ; hai đối tượng KHÁC nhau, không đối chiếu KTC với nhau).
- KTC: dùng lại HÀM KTC của sân đấu, `san_dau.ktc_khoi_co_cap`, ở dạng CÓ CẶP, theo ĐÚNG cấu hình được khoá bởi BƯỚC sửa cách tính KTC của sân đấu (BƯỚC ấy chưa có số hiệu lúc ký) — độ dài khối hay phương pháp, số lượt rút, khoảng phân vị và hạt giống là những gì BƯỚC ấy ghi; ĐO này KHÔNG ghim lại chúng và KHÔNG viết bản sao thứ hai của hàm (khuôn C1, `docs/thiet-ke-c1-san-dau.md` mục 8.3–8.4). Điều kiện, ký trước: (a) cấu hình ấy là cấu hình ĐẦU TIÊN đạt độ phủ mô phỏng ≥ 90% theo tiêu chí do chính BƯỚC khoá khai trước (hiện `docs/san-dau-do-phu.json` đo ở n = 40 · 113 · 252, ngưỡng 90%); (b) cấu hình được chọn CHỈ trên mô phỏng của sân đấu, không bao giờ trên dữ liệu hay con số nào của phép đo Dow; (c) Lát 4 (dụng cụ ĐO và lượt chạy) KHÔNG chạy trước khi cấu hình được khoá và ghi vào `docs/STATE.md` ở BƯỚC khoá, kèm độ phủ đo được; lượt chạy in cấu hình KTC nó dùng và nó phải KHỚP bản ghi ấy — lệch thì lượt chạy không hợp lệ (K0); (d) nếu không cấu hình nào đạt ≥ 90% thì Lát 4 dừng và hỏi người dùng: không hạ ngưỡng, không in KTC không nhãn. Độ phủ đo bằng mô phỏng trước khi in "95%" (cùng mục 8.4); độ phủ ấy đo trên MÔ HÌNH SINH của sân đấu, không phải trên chuỗi Dow, nên nhãn độ phủ của ĐO này nói đúng như thế. (Bản nháp cũ ghim khối 10 phiên và hàm Lát 3 nguyên trạng; đã bị thay vì BƯỚC 243 đo hàm ấy phủ 54,25–77,4% ở khối 10 (dạng có cặp 59,05 · 71,2 · 77,4%) — mọi ô của lưới 27/27 dưới 90%.)
- H2 dùng KTC theo cụm ngày (sự kiện cùng ngày giữa các mã tương quan với nhau bởi yếu tố thị trường); chuẩn = ngày ngẫu nhiên cùng mã cùng tháng lịch (kiểm soát chế độ thị trường), 1.000 lượt rút.

**Đối chứng của máy đo (trượt thì K0).**
- (i) Luật "luôn giữ" = cầm rổ trừ đúng MỘT vòng phí mỗi mã (đồng nhất thức).
- (ii) Hạt ngẫu nhiên: chuẩn (iv) đồng bộ thời gian cho kỳ vọng ≈ lợi nhuận thị trường trong khoảng 2 sai số chuẩn của chính nó.
- (iii) **Tiêm lợi thế giả** (khuôn BƯỚC 113, lỗi 99): thêm vào lợi nhuận một lợi thế bằng nửa rào hoà vốn của luật đang đo, vào các ngày trạng thái = tăng; phép đo phải bắt được ở tỷ lệ ≥ 80% trên 30 lượt lặp (không phải một lượt — lỗi 99). Nếu không bắt được, phán quyết "không tín hiệu" ở lực đó là vô nghĩa và báo thẳng.
- (iv) **Ca thật đã biết:** trên một mã, tái dựng thủ công 3 pivot / 1 CHoCH bằng cách đọc bảng giá, rồi đối chiếu với nhật ký của mô-đun từng dòng.
- (v) Phép thử bất biến khi cắt ở mục 8.1 xanh trên cache thật cho cả 71 mã.
- (vi) Băm cache trước và sau lượt chạy bằng nhau.

**Thống kê chính.** Δ_(i) = trung bình `x_t` của danh mục Dow − của chuẩn (i), tương tự (ii), (iii); phần trăm các lượt rút ngẫu nhiên (iv) mà Dow thắng; số khoảng nắm giữ; số sự kiện CHoCH-lên / xuống; tất cả kèm KTC và nhãn độ phủ.

**Kết cục (ký trước).** Ngưỡng SUY RA lúc chạy từ nửa bề rộng KTC của chuẩn (i) (cách ĐO 30–33): nhỏ = một nửa, lớn = một lần.
- **K0:** một đối chứng (i)–(vi) trượt.
- **A — không phân biệt được:** |Δ_(i)| ≤ ngưỡng nhỏ, hoặc KTC của Δ_(i) chứa 0 VÀ cả hai Δ_(ii), Δ_(iii) chứa 0. **Đây là kết cục MẶC ĐỊNH được kỳ vọng.** Hành động: ghi STATE; ô giữ nguyên "chỉ để hiện".
- **A⁺ — tốt hơn vừa:** ngưỡng nhỏ < Δ_(i) ≤ ngưỡng lớn, KTC loại 0, và Dow thắng ≥ 95% lượt rút (iv), và Δ_(ii) hoặc Δ_(iii) cũng loại 0. Hành động: báo người dùng; KHÔNG tự khai ứng viên tầng 3.
- **B — Quy tắc 1:** Δ_(i) > ngưỡng lớn. Giả định CÓ LỖI: soát phép thử bất biến khi cắt (8.1), phân bố độ trễ, và tìm nhìn trộm (mô-đun hay máy đo) TRƯỚC khi đọc tiếp; báo người dùng.
- **C — xấu đi:** Δ_(i) < −ngưỡng nhỏ, KTC loại 0. Ghi STATE; ý gác lại.
- KTC của chuẩn (i) chứa 0 hay không, và ngưỡng IS khác nhau — báo kèm.

**Báo kèm (không quyết định kết cục).** Toàn lưới 10 ô × H1 / H2; bản không có sự kiện nến khoá biên; phép cắt râu nến (R9); phép cắt khối lượng (R8: khối lượng nhịp lên so nhịp xuống chia trung bình 60 phiên, NC §8 R8); độ trễ `chi_so_biet − chi_so_xay_ra` (trung vị, phân vị 90) mỗi cấp; số sự kiện mỗi mã mỗi năm; tỷ lệ sự kiện lật lại trong 3 phiên (TR §7 mục 3–4); vùng sau mốc sạch.

**Điều ĐO này KHÔNG làm.** Không đổi đường chạy thật, sổ thật, điểm, ngưỡng, hay `pha_wyckoff`. Không thử tham số khác sau khi ký. Không bán khống. Không phần hai chỉ số (mục 10). Không đọc sổ thật. Không đọc lợi nhuận trước ngày ký và trước khi 8.1 xanh trên cache thật.

### SỬA ĐO 34 — BƯỚC 252 (03/11/2026): NGƯỜI DÙNG ĐÃ DUYỆT 03/11/2026, TRƯỚC LƯỢT CHẠY DUY NHẤT (BƯỚC 253)

> **Văn bản ký 30/10/2026 ở trên GIỮ NGUYÊN từng chữ.** Khối này THAY các câu nêu tên dưới đây; điều khoản không nêu tên giữ nguyên. Khuôn sửa là khuôn các tiền lệ của chính tệp này (*"Sửa TRƯỚC lượt chạy"* ở ĐO 30, *"SỬA … TRƯỚC khi có dụng cụ"* ở ĐO 24, *"Sửa sau duyệt, TRƯỚC ký"* ở ĐO 33 và "SỬA MỘT KỲ VỌNG ĐÃ KHAI" ở ĐO 8): giữ bản ký, thêm khối có ngày, nói vì sao, nói rõ chưa đọc gì. **Trạng thái: NGƯỜI DÙNG ĐÃ DUYỆT, 03/11/2026** (leader chuyển nguyên văn sau khi nêu với người dùng lực đo yếu — MDE₈₀ cỡ 18 điểm phần trăm mỗi năm trên vốn đang đầu tư, nên kết cục A gần như chắc chắn — và căng thẳng với bất biến 7; cũng ghi ở bình luận PR #298): (1) hướng — *"Duyệt sửa, chạy 4b (Recommended)"*; (2) ô K0 của đối chứng (iii) — *"20× rào (Recommended)"*; (3) ngưỡng lớn — *"2H (Recommended)"*; (4) các khoản còn lại ((ii) so với kỳ vọng giải tích, trọng số 1/71, bỏ R8 · R9 · alpha từng lệnh, H2 chỉ mô tả, ghi hai chọn lựa của động cơ) — *"Duyệt cả theo đề xuất (Recommended)"*. Khối này CÓ HIỆU LỰC từ ngày ấy; BƯỚC 253 (Lát 4b) chạy dưới văn bản này.
> - **Gốc.** BƯỚC 251 (Lát 4a) dựng dụng cụ và chạy sáu đối chứng trên cache thật mà KHÔNG tính Δ của danh mục Dow so với chuẩn nào. Đối chứng (ii) và (iii) trượt đúng chữ ký, và đọc lại chữ ký lộ ra các khe (kết cục, A⁺, trọng số, báo kèm, hai chỗ im lặng của động cơ). Người dùng 03/11/2026, nguyên văn: *"Sửa ĐO 34 trước khi đọc (Recommended)"* (hộp hỏi: sửa văn bản ĐO 34 ở một BƯỚC riêng, hỏi sổ tay thật, người dùng duyệt văn bản đã sửa, rồi mới chạy kết cục MỘT lần); phạm vi trước đó: *"làm cho xong lý thuyết DOW đi"* · *"Đến Lát 4, có số ĐO 34 (Recommended)"*.
> - **Chưa đọc gì.** Không có Δ của danh mục Dow so với chuẩn (i)–(iv), không có KTC của Δ, không có nhãn kết cục nào trên dữ liệu thật — không trong khối này, không trong STATE, không trong PR. Các số của BƯỚC 251 và BƯỚC 252 đều là số của ĐỐI CHỨNG: tính từ độ dài các khoảng nắm giữ và mức đầu tư của Dow (không lợi nhuận), từ lợi nhuận của chính các chuẩn ngẫu nhiên, hoặc trên dữ liệu tổng hợp. Sửa văn bản SAU khi thấy số đối chứng nhưng TRƯỚC khi thấy số của Dow là hợp lệ vì các số ấy không chứa lợi nhuận của Dow; điều bị cấm là chỉnh theo Δ.
> - **Mỗi khoản dưới đây là quy tắc ĐÃ ĐƯỢC DUYỆT;** phương án khác đã được nêu cho người dùng và không được chọn (PR #298). Số đo đi kèm từng khoản và lệnh tái lập: `docs/STATE.md` BƯỚC 252.
> - **Ghi nhận trung thực, giữ nguyên sau khi duyệt.** (a) Dưới văn bản đã sửa cả sáu đối chứng ĐẠT; dưới bản ký (ii) và (iii) TRƯỢT. Đạt-sau-khi-đổi-luật KHÔNG phải bằng chứng máy đo tốt hơn (Quy tắc 1, chiều nới); hai khoản NỚI so với bản ký là ô K0 của (iii) (nửa rào → 20× rào) và ngưỡng lớn (H → 2H). (b) Bất biến 7 và mục *"KHÔNG sửa tiêu chí"* của BƯỚC 20 trong `docs/STATE.md` (*"Sửa ngưỡng sau khi đã thấy dữ liệu nghiêng về một phía là đúng thứ bất biến 7 cấm, kể cả khi sửa theo hướng nghiêm khắc hơn"*): bản sửa ra đời sau khi thấy số của ĐỐI CHỨNG, chưa ai thấy số của Dow; không có luật nào cho phép hay cấm rõ ràng việc đó, người dùng biết điều này và quyết. (c) Sức mạnh: kết cục A chỉ có nghĩa *"không phân biệt được lợi thế ≥ MDE₈₀ khỏi 0"* (S2).
> - **Lát 4b (BƯỚC 253).** Lật `CHO_PHEP_DOC_KET_QUA_THAT` trong một commit riêng và chạy MỘT lần dưới văn bản này, kết cục ghi đúng chữ S2/S3. Kết cục B ⇒ dừng, Quy tắc 1, soát lỗi TRƯỚC khi đọc tiếp, báo người dùng.

**S1. Đối chứng (ii) — THAY câu "chuẩn (iv) đồng bộ thời gian cho kỳ vọng ≈ lợi nhuận thị trường trong khoảng 2 sai số chuẩn của chính nó".**
- *Câu cũ sai về TOÁN, không phải về động cơ.* Chuẩn (iv) bản dịch vòng giữ cho MỖI mã đúng tỷ lệ thời gian nằm trong thị trường p_j của mã ấy, mà p_j tương quan với độ trôi của mã (mã trôi lên có thủy triều "tăng" lâu hơn). Vì thế x̄ của chuẩn ấy dương ngay cả khi thời điểm vào/ra vô nghĩa, và "x̄ ≈ 0" không phải điều đúng để đòi. Chuẩn này cũng chính là chuẩn mà điều kiện A⁺ so Dow với nó, nên đối chứng phải kiểm CHÍNH nó, không kiểm một biến thể khác.
- *Khoảng cách BƯỚC 251 để lại (2,63e-5 đo, 2,12e-5 giải tích)* không phải do quy ước nửa ngày: công thức xấp xỉ dùng ở BƯỚC 251 thiếu hai yếu tố — trung bình lợi nhuận rổ lấy trên MỌI ngày thay vì trên cửa sổ của từng mã (kèm bỏ trọng số số-ngày hiện diện), và coi dịch vòng đều trên [0, n) trong khi dụng cụ chỉ dịch ≥ 252. Thêm hai yếu tố ấy vào công thức thì giải tích khớp số đo trong sai số lấy mẫu; ứng viên "quy ước nửa ngày" (mức đầu tư (w_trước + w_sau)/2) bị bác — nó chỉ đóng góp cỡ 0,16 sai số chuẩn. Phép phân rã từng bước và lệnh tái lập: STATE BƯỚC 252.
- **Quy tắc thay thế.** Gọi E_gt là kỳ vọng của x̄ gộp (không phí, không trượt giá, không khoá biên) của chuẩn dịch vòng, tính BẰNG LIỆT KÊ mọi dịch chuyển có thể của từng mã (k nguyên trong [252, n_j − 1], hoặc [1, n_j − 1] nếu n_j ≤ 252), từ trạng thái Dow, lợi nhuận qua đêm và trong phiên của từng mã, trọng số 1/71, mức đầu tư (w_trước + w_sau)/2 và công thức lợi nhuận một phiên (1 + w_trước·r_qua_đêm)(1 + w_sau·r_trong_phiên) − 1 — viết lại THẲNG từ các định nghĩa ấy, KHÔNG gọi động cơ khớp (nên độc lập với nó). Đối chứng (ii) ĐẠT khi |x̄_đo − E_gt| ≤ 2 sai số chuẩn của trung bình 1.000 lượt rút (hạt 0), động cơ chạy KHÔNG khoá biên và KHÔNG trượt giá. Độ lệch của bản có khoá biên và trượt so với bản không (cùng lượt rút, có cặp) báo kèm, không quyết định.
- *Đối chứng này bắt được gì, không bắt được gì* (nói trước để không bị đọc thành bằng chứng về thứ nó không kiểm): bắt được sai lệch HỆ THỐNG trong cách tính lợi nhuận, mức đầu tư và trừ rổ (bơm thử một cộng-thêm cố định mỗi ngày-mã giữ và bỏ số hạng nén chéo đều làm nó trượt; số liệu ở STATE). KHÔNG bắt được sai thứ tự thời gian (nhìn trước một phiên): vị thế dịch vòng độc lập với lợi nhuận nên sai thứ tự không đổi kỳ vọng — phần ấy do phép thử bất biến khi cắt (v) và các test động cơ dựng tay canh.

**S2. Đối chứng (iii) — THAY câu "phải bắt được ở tỷ lệ ≥ 80% trên 30 lượt lặp" ở nửa rào hoà vốn.**
- *Định nghĩa "bắt" (chữ ký im lặng; BƯỚC 251 tự chọn, nay ghi vào văn bản).* Nền = x của trạng thái Dow DỊCH VÒNG ≥ 252 phiên (rời nhãn, giữ tự tương quan). Tiêm lợi thế a = h × rào vào mỗi đơn-vị-đầu-tư-ngày (x += a × e), rào hoà vốn = chi phí mỗi ngày ÷ mức đầu tư mỗi ngày của đường vào/ra của Dow (CHỈ đọc chi phí, không đọc lợi nhuận). Một lượt lặp "BẮT" khi cận dưới KTC CÓ CẶP (hàm của sân đấu) của mean(x_tiêm) − mean(x_nền) > 0, với x_nền = trung bình từng ngày của 200 lượt dịch vòng độc lập khác.
- *Vì sao bỏ điều kiện "nửa rào".* Rào nhỏ vì mỗi khoảng nắm giữ dài nên phí chia ra rất mỏng, trong khi nền nhiễu của x (cỡ 770 ngày, 33 mã nặng 1/71) lớn hơn nó nhiều bậc: đòi "bắt nửa rào" là đòi một SỨC MẠNH mà phép đo này không có, và trượt nó không có nghĩa máy hỏng. Câu hỏi sức mạnh phải được TRẢ LỜI (báo), không được dùng làm điều kiện K0.
- **Quy tắc thay thế.** Lưới h ∈ {0 · 0,5 · 1 · 2 · 5 · 7 · 10 · 14 · 20}, 100 lượt lặp mỗi ô (không phải 30: tỷ lệ chứ không phải một lượt rút — lỗi 99 — và 100 cho khoảng Wilson hẹp hơn), báo ĐỦ đường cong lực, tỷ lệ bắt mỗi ô kèm khoảng Wilson 95%. **K0 chỉ khi một trong hai:** (a) ô h = 0 KÊU (tỷ lệ bắt > 10%; lỗi 94: nền phải rời nhãn); (b) ô h = 20 KHÔNG bắt được ≥ 80%. Lý do chọn 20×: lợi thế ấy lớn tới mức một máy lành bắt chắc chắn (tiêm vào cỡ gấp ba nửa bề rộng KTC của một lượt rút), nên trượt nó nghĩa là máy đo hỏng, không phải thiếu lực.
- **MDE.** MDE₈₀ := h nhỏ nhất của lưới có tỷ lệ bắt ≥ 80%, in dưới ba dạng: lợi thế mỗi đơn-vị-đầu-tư-ngày; điểm phần trăm vốn (71 ô) mỗi năm (× mức đầu tư trung bình × 252); điểm phần trăm trên vốn ĐANG đầu tư mỗi năm (× 252). Cạnh kết cục in thêm nửa bề rộng KTC của Δ_(i) (H, S3) đổi cùng hai đơn vị năm.
- **Hệ quả cho cách đọc kết cục.** A được ghi đúng là: *"không phân biệt được lợi thế ≥ MDE₈₀ khỏi 0"*. KHÔNG được ghi *"Dow không có lợi thế"* hay *"Dow bằng rổ"*: nếu MDE₈₀ lớn hơn mọi lợi thế có ý nghĩa kinh tế thì A là kết cục về SỨC MẠNH của phép đo, và phải nói thế trong STATE.

**S3. Bản đồ kết cục — THAY mục "Kết cục (ký trước)".** Gọi Δ = Δ_(i); H = nửa bề rộng KTC của Δ_(i) = (cận trên − cận dưới)/2; **nhỏ = H/2; lớn = 2H** (cũ: lớn = H). Xét theo thứ tự, nhãn đầu tiên khớp thắng; **không có nhãn thứ sáu và không có "không phân loại được"**:
1. **K0:** một đối chứng (i)–(vi) trượt (với (ii), (iii) theo S1, S2); hoặc cấu hình KTC của lượt chạy lệch bản đã khoá (BƯỚC 248); hoặc một KTC không tính được (n quá ngắn / chưa có bảng độ phủ).
2. **B — Quy tắc 1:** Δ > lớn. Giả định CÓ LỖI: soát phép thử bất biến khi cắt (8.1), phân bố độ trễ và tìm nhìn trộm (mô-đun hay máy đo) TRƯỚC khi đọc tiếp; báo người dùng.
3. **C — xấu đi:** Δ < −nhỏ VÀ cận trên KTC của Δ_(i) < 0. Ghi STATE; ý gác lại.
4. **A⁺ — tốt hơn vừa:** nhỏ < Δ ≤ lớn, VÀ cận dưới KTC của Δ_(i) > 0, VÀ Dow thắng ≥ 95% lượt rút (iv) (lấy số NHỎ hơn trong hai bản — đặt ngẫu nhiên và đồng bộ thời gian), VÀ cận dưới KTC của Δ_(ii) > 0 hoặc của Δ_(iii) > 0 (phía dương: "cũng loại 0" nghĩa là hơn, không phải khác). Hành động: báo người dùng; KHÔNG tự khai ứng viên tầng 3.
5. **A — không phân biệt được:** MỌI trường hợp còn lại, kể cả bốn dạng sau, được ghi kèm dạng nào (xét theo thứ tự này): (a) KTC của Δ_(i) chứa 0 (kể cả khi Δ < −nhỏ); (b) KTC loại 0 nhưng |Δ| ≤ nhỏ; (c) Δ > nhỏ, KTC loại 0 nhưng thiếu một điều kiện của A⁺ (Dow không thắng đủ lượt rút ngẫu nhiên, hoặc không hơn cả SMA200 lẫn TSMOM); (d) Δ < −nhỏ mà KTC loại 0 về phía dương (KTC lệch dấu với Δ — chỉ xảy ra khi bootstrap lệch). Đây vẫn là kết cục MẶC ĐỊNH được kỳ vọng. Hành động: ghi STATE; ô giữ nguyên "chỉ để hiện".
- *Vì sao sửa.* Bản ký tính mỗi nhãn ĐỘC LẬP và bỏ trống vài vùng (Δ dương rõ mà Dow không thắng ngẫu nhiên; Δ < −nhỏ mà KTC chứa 0…) — bản đồ sửa phủ kín bằng thứ tự ưu tiên, vùng không nhãn nào chiếm được rơi vào A (chiều bảo thủ: không tuyên bố có gì). A⁺ cũ không với tới được: ngưỡng lớn bằng đúng H nên, với KTC đối xứng, Δ ≤ H đồng nghĩa cận dưới ≤ 0, tức A⁺ rỗng. Lớn = 2H đặt B ở khoảng cách xấp xỉ 4 sai số chuẩn (H ≈ 1,96 SE), mức "đẹp tới nghi có lỗi" mà Quy tắc 1 nhắm tới; A⁺ nằm giữa H và 2H với đủ các điều kiện kèm.
- "KTC của chuẩn (i) chứa 0 hay không" vẫn báo kèm; cụm "ngưỡng IS khác nhau" BỎ (phép đo này không có vùng IS).

**S4. Quần thể và trọng số — làm rõ câu "71 mã" và "mỗi mã nặng 1/71".**
- Kết cục chính đọc trên các mã CÓ phiên trước mốc dữ liệu sạch (vùng sạch của từng mã bắt đầu ở ngày đầu cache). Các mã còn lại có vùng sạch RỖNG nên không đóng góp; lượt chạy in số mã, số ngày toàn cục và khoảng ngày. Rổ chuẩn (i) và r_rổ là trung bình các mã đang hiện diện ở ngày ấy.
- **Quy tắc.** GIỮ 1/71 (không đổi sang 1/n_t). Lý do: (a) x̄ thành trung bình gộp mã–ngày chia cho 71, mỗi cặp mã–ngày nặng như nhau; 1/n_t làm ngày ít mã nặng bằng ngày nhiều mã và đổi cỡ lệnh đưa vào mô hình trượt giá (vốn / 71 mỗi mã, đúng cách sổ ảo chia vốn); (b) phần vốn chưa đầu tư là tiền mặt không sinh lãi ở CẢ Dow lẫn chuẩn (x = r_danh mục − e × r_rổ trừ cùng mức đầu tư e) nên nó không tạo chênh; (c) ngưỡng kết cục suy ra từ KTC nên bất biến theo hệ số tỷ lệ — chỉ số tuyệt đối đổi cỡ, nên MỌI số tuyệt đối báo CẢ hai dạng (trên vốn 71 ô; trên vốn đang đầu tư). Vùng sau mốc (đủ 71 mã) báo RIÊNG, cũng 1/71.

**S5. "Báo kèm" — BỎ ba mục không chạy được, giữ phần còn lại.**
- **BỎ:** (R8) phép cắt khối lượng — văn bản nguồn không đủ để chạy mà không chọn thêm nhiều tham số sau khi đã khai ĐO; (R9) phép cắt râu nến — mô-đun dò pivot và phá mốc chỉ đọc giá đóng cửa, R9 đòi sửa mô-đun đã đóng băng; đối tượng sánh với alpha từng lệnh (`paper_metrics.vs_benchmark`) — mẫu là khoảng nắm giữ, hai đối tượng khác nhau và KTC của nó chưa có độ phủ đo. Cả ba chuyển sang "Điều ĐO này KHÔNG làm"; muốn đo thì là ĐO mới, có số hiệu và khai ký riêng.
- **GIỮ, khai rõ cách chạy:** toàn lưới 10 ô × H1 (CHỈ Δ_(i) kèm KTC và nhãn độ phủ; KHÔNG nhãn kết cục, KHÔNG thay mặc định; kèm câu "ô tốt nhất không phải một kết quả"); bản không có sự kiện nến khoá biên; độ trễ `chi_so_biet − chi_so_xay_ra` (trung vị, phân vị 90) mỗi cấp; số sự kiện mỗi mã mỗi năm; HAI định nghĩa "lật lại trong 3 phiên" đặt tên rõ (`lat_lai_sau_su_kien_nguoc`, `lat_lai_dong_cua_qua_moc`); vùng sau mốc; độ nhạy phí 0,76% (chạy lại Δ_(i) và nhãn, KHÔNG đổi nhãn chính).
- **H2 chạy ở dạng MÔ TẢ**, không suy diễn: in số sự kiện CHoCH-lên và -xuống cấp swing và trung bình, trung vị của (lợi nhuận 21 phiên trừ rổ trừ ngày ngẫu nhiên cùng mã cùng tháng) theo hướng; KHÔNG in KTC, vì hàm KTC của sân đấu chưa có dạng "theo cụm ngày" và độ phủ của dạng ấy chưa đo (mục 8.4: không in "95%" khi chưa đo độ phủ). H2 không vào kết cục. Muốn suy diễn thì thêm dạng cụm ngày vào sân đấu và đo độ phủ của nó ở một BƯỚC riêng.

**S6. Hai chọn lựa động cơ mà bản ký im lặng — GHI vào văn bản, không đổi.**
- *Lệnh mua gặp kịch trần.* Bản ký: "nến kịch trần một giá thì lệnh mua huỷ". Ghi thêm: lệnh KHÔNG giữ qua phiên; mục tiêu là TRẠNG THÁI (biết tới hết nến t), nên phiên sau nếu trạng thái còn "tăng" thì mua ở giá mở cửa phiên ấy. Lệnh bán gặp kịch sàn chờ và thử lại phiên sau theo cùng cách (khớp tinh thần `vong_doi_lenh.khoa_bien`).
- *Phí.* Chia đôi `ROUND_TRIP_COST_PCT` mỗi chiều (0,23% mỗi bên), KHÔNG tách thuế bán 0,1%. Ghi thêm: tổng phí của một vòng mua–bán bằng đúng `ROUND_TRIP_COST_PCT` bất kể cách chia (mọi vị thế đều đóng, kể cả ở cuối vùng; đối chứng (i) kiểm: chi phí = đúng 2 × nửa phí), nên cách chia chỉ đổi NGÀY trừ phí, không đổi tổng; trượt giá tách theo chiều (mua/bán) qua `truot_gia`.

**S7. Các chỗ im lặng khác của bản ký — GHI để lượt chạy duy nhất không còn khe.**
- *Khởi động của chuẩn (ii), (iii).* SMA200 cần 200 phiên và TSMOM cần cửa sổ; chưa đủ lịch sử thì chuẩn KHÔNG giữ vị thế (SMA) / cửa sổ ấy đóng góp 0 (TSMOM), cùng cách đối xử với "chưa đủ bằng chứng" của Dow. Vùng sạch bắt đầu ở ngày đầu cache nên cả ba chuẩn khởi động từ cùng một ngày.
- *Chuẩn (iv).* Bản "đặt ngẫu nhiên": đặt các khoảng không chồng, cách nhau ≥ 1 phiên, ngày bắt đầu đều ngẫu nhiên trong vùng của mã. Bản "đồng bộ thời gian": dịch vòng chuỗi trạng thái của chính mã đi k phiên, k nguyên ngẫu nhiên đều trong [252, n_j − 1]; mã nào có n_j ≤ 252 dùng [1, n_j − 1] và được ĐẾM, in ra. Hạt 0, 1.000 lượt mỗi bản.
- *"Dow thắng"* của A⁺ := tỷ lệ lượt rút có x̄ sau phí nhỏ hơn x̄ của Dow, lấy bản có tỷ lệ NHỎ hơn.
- *Cuối vùng.* Mọi vị thế còn mở ở ngày cuối vùng của mã được đóng ở giá ĐÓNG cửa ngày đó, trả nửa phí và trượt bán; mã vắng nến một ngày giữa vùng giữ giá và lợi nhuận 0.
- *Lượt chạy.* MỘT lần, hạt 0, băm cache trước và sau (phải bằng nhau và bằng băm đã ký), in cấu hình KTC và đối chiếu bản khoá; không chạy lại, không đổi hạt, không đổi tham số sau khi thấy số. Mọi thứ tính một lần ở cùng một lượt.

## ĐO 35 — CHỈNH THANG GIÁ CỦA LỆNH ĐANG MỞ LÚC XÉT: mỗi lượt quét đo hệ số f của vị thế ở nến vào; f vượt `NGUONG_LECH` thì chia giá vào, cắt lỗ và chốt lời cho f TRƯỚC khi xét; phát lại #122 HDB · #128 TCB và 18 lệnh tiến-về-trước còn lại (khai 12/11/2026)

> **Khai 12/11/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG (BƯỚC 271; mã và lượt đo là BƯỚC 272).**
> - Gốc: `docs/STATE.md` BƯỚC 269 (nguyên nhân: sổ lưu giá vào/cắt lỗ/chốt lời ở thang CHƯA điều chỉnh, nguồn giá điều chỉnh lùi sau ngày giao dịch không hưởng quyền, `paper_trading._lenh_dat_san` so nến thang mới với cắt lỗ thang cũ) và BƯỚC 270 (kiểm kê chỉ-đọc, mục G hướng 1).
> - Người dùng chốt 12/11/2026 qua ba hộp hỏi, nguyên văn: *"Chỉnh thang lúc xét (Recommended)"* — chữ họ thấy: "Mỗi lượt quét, so giá đóng của sổ với nguồn trên cùng một nến. Lệch quá ngưỡng thì nhân hệ số cho giá vào, cắt lỗ, chốt lời và đỉnh trailing trước khi xét, rồi ghi nhật ký. Không cần lịch sự kiện, bắt được mọi loại quyền. Số trên app sẽ đẹp lên ~5 điểm, nên tiêu chí phải chứng minh nó không đổi 18 lệnh còn lại."; *"Thêm chú thích, cùng BƯỚC thiết kế (Recommended)"*; *"Giao ngay"*. Trước đó (12/11/2026): *"Giữ nguyên sổ (Recommended)"* — không sửa Google Sheets, sổ giữ đúng những gì máy đã ghi; *"Giữ loại #128, điều tra ngày ra riêng (Recommended)"* (Q14).
> - **Hai chỗ bản này LỆCH chữ của hộp hỏi, khai trước:** (1) hộp nói "so giá đóng của sổ … trên cùng một nến" nhưng sổ KHÔNG lưu giá đóng của nến nào; thứ duy nhất sổ lưu ở một nến có ngày là `entry_price` (giá khớp) của `entry_date`, nên nến đo là NẾN VÀO và giá đo là giá MỞ của nguồn ở nến ấy — đúng phép đo `f_vào` của `su_kien_quyen.kiem_lenh` (BƯỚC 176), không thêm cột hay tab. (2) hộp nói "đỉnh trailing"; sổ KHÔNG có cột đỉnh — mức trailing nằm ngay trong `stop_loss` đã nâng (`paper_trading.evaluate_open`: `trail_sl = close_p * 0.93`) nên chia `stop_loss` là chia luôn mức trailing.
> - **Số trên app KHÔNG đẹp lên vì ĐO này.** Hộp nói "~5 điểm"; con số ấy (BƯỚC 270 mục B: vốn net +2,672% → +7,948%) là phép BỎ HAI LỆNH RA, chỉ xảy ra nếu hai dòng cũ bị sửa — điều người dùng đã chốt không làm. Sổ giữ nguyên nên số trên app đứng yên (tiêu chí C8 kiểm bằng băm từng dòng); phần "đẹp lên" chỉ có ở phép phát lại và là số của Quy tắc 1, không phải số đã sửa.
> - Phép đo là KIỂM MỘT SỬA ĐỔI: không tính vào K, không chạm điểm, ngưỡng mua hay cắt lỗ ban đầu; sửa đổi nằm trong đường chạy thật chỉ khi kết cục là A.
> - Sổ tay hỏi thật ở BƯỚC 271, TRƯỚC commit ký: câu trả lời ÂM (*"KHÔNG CÓ BẤT KỲ CHỖ NÀO MÂU THUẪN"*), băm trang sha256 `3c6b9d17aba5bea0c1f9b714cce11394309a022808974c2983eebc33c71f4747`, bắt tay KHỚP; ba nguồn cũ ở `_do_tuoi` (CLAUDE.md, HANDOFF.md, STATE.md phần 6/6) không chứa thứ câu hỏi cần. Tự kiểm (BƯỚC 271): các trích dẫn khớp bằng `tools/doi_chieu_trich_dan.py` (ĐO 26 *"không dùng lịch sự kiện trong đường chạy thật"*, bất biến 7, BƯỚC 176) và các số 0,0038 · 0,0070 · "một tới hai bước giá 50đ" (BƯỚC 18) · Lỗi 153 đều có thật; câu ÂM kiểm bằng `grep -rniE` sáu mẫu tiếng Việt (*"phải lấy từ lịch"*, *"bắt buộc … lịch sự kiện"*, *"không được sửa/chỉnh/nhân giá vào/cắt lỗ"*, v.v.) trên CLAUDE.md · NGUYEN-TAC · MO-XE · QUYET-DINH-CHO · LO-TRINH · HANDOFF · TIEU-CHI: 0 dòng. **Điều sổ tay BỎ SÓT:** Q14 phương án (c) (xem *Đã tra trùng*), nó đọc là "áp cho lệnh đã đóng" trong khi chữ của Q14 không nói vậy.

**Đã tra trùng:** BƯỚC 176 · BƯỚC 182 · BƯỚC 193 · BƯỚC 257 · BƯỚC 268 · BƯỚC 269 · BƯỚC 270 — và một lượt tra từ khoá:
- BƯỚC 176 (nhãn sự kiện quyền): phép đo `f_vào` = giá vào sổ ÷ giá mở nguồn cùng ngày; `NGUONG_LECH` = 0,05 và `NOI_BIEN` = 0,02 được dùng LẠI, không dò lại.
- BƯỚC 182 (Q14): lệnh ĐÃ ĐÓNG mang nhãn `SU_KIEN_TRONG_LUC_GIU` bị loại khỏi điều kiện dừng; ĐO này KHÔNG đổi nhãn, tập loại hay điều kiện dừng; #122 và #128 vẫn bị loại.
- **Tiền lệ gần nhất, khai thẳng (tự kiểm sau câu trả lời ÂM của sổ tay):** `docs/QUYET-DINH-CHO.md` Q14 phương án (c), người dùng KHÔNG chọn (10/10/2026): *"Điều chỉnh giá sổ lùi theo hệ số f rồi giữ lệnh trong mẫu. Hệ quả: phải đoán f từ một nguồn giá đổi theo ngày, dễ sinh số đẹp giả."* Câu ấy không giới hạn vào lệnh đã đóng; sổ tay đọc nó là "áp cho lệnh đã đóng" — đó là SUY RA của sổ tay, không phải chữ của Q14. ĐO 35 khác (c) ở ba điểm, và cũng mang cùng nỗi lo: (1) áp cho lệnh ĐANG MỞ TRƯỚC một quyết định thoát, không viết lại lịch sử và không kéo lệnh vào mẫu; (2) f đo ở NẾN VÀO bằng giá khớp của chính sổ, không ở một ngày nguồn trôi (nhóm sạch nhiễu ≤ 0,0070 — ĐO 27 lượt 5 và 6, `docs/STATE.md` BƯỚC 254 và 268; 0,0038 ở ĐO 26); (3) người dùng chọn hướng này sau đó, 12/11/2026. Nỗi lo "số đẹp giả" là lý do của C3, C4, C6 và nhánh Quy tắc 1 ở kết cục A.
- BƯỚC 193 (ĐO 26, kết cục K0) và ô ⚠️ ở BƯỚC 214: nhóm sạch có max |f_vào − 1| = 0,0038, p95 = 0,0028 — nhiễu của phép đo f từ giá khớp, đọc từ STATE, KHÔNG tính lại ở BƯỚC 271. Lệnh MÔ PHỎNG mang giá đã điều chỉnh tới ngày ghi sổ nên f của chúng không đọc được thành sự kiện; ĐO này chỉ áp cho lệnh tiến-về-trước.
- BƯỚC 257 (`san_dau.LECH_THANG_GIA`, `san_dau.DUNG_SAI_THANG_GIA` = 0,005): ý gần nhất, nhưng so ĐÓNG của khung giá với `gia_dong` của kế hoạch (cùng ngày, hai nguồn cùng một cơ sở giá) và chỉ để KHÔNG vào lệnh ở sân đấu; ĐO 35 so GIÁ KHỚP với giá MỞ (có trượt giá, nên nhiễu 0,38% thay vì 0,05%) nên dùng ngưỡng 5% của BƯỚC 176, không dùng 0,5%.
- BƯỚC 268–270: ĐO 27 (phân loại B), nguyên nhân ngày ra #128, kiểm kê các nơi tiêu thụ lệnh đã đóng; BƯỚC 270 mục E: trong 20 lệnh tiến-về-trước chỉ #122 và #128 có sự kiện quyền ở cửa sổ ĐO 27 hay cửa sổ XỬ LÝ; hai phương pháp (lịch VCI, nhãn giá) cùng chỉ hai lệnh ấy.
- `grep -rniE "chuẩn hoá thang|dieu_chinh_thang|điều chỉnh giá vào" --include=*.py --include=*.md` (loại `docs/lich-su/`): chỉ ba dòng của `docs/STATE.md` (một ở câu hỏi 2 của BƯỚC 269, hai ở mục G và câu hỏi 1 của BƯỚC 270) — chưa có mã nào làm việc này; `git log -S"su_kien_quyen" -- run_daily.py` chỉ ra BƯỚC 182 (loại khỏi điều kiện dừng), không phải chỉnh giá.
  > ⚠️ **Vế "chưa có mã nào làm việc này" HẾT ĐÚNG từ 13/11/2026** (ghi thêm 13/11/2026, BƯỚC 272 — không sửa chữ đã ký; sổ tay chỉ ra ở lượt hỏi của BƯỚC 272): `chinh_thang_gia.py` (commit `4b49340`, blob `e8bdc1530593d98396fb7b79ca45c4109941fb65`) vào repo ở BƯỚC 272 — `git grep -n "def chinh_thang_mot_ma"` → `chinh_thang_gia.py`; đường thật TẮT (không ai trong đường quét gọi nó: `tests/test_chinh_thang_gia.py::test_duong_that_TAT_khong_co_nguoi_goi_bo_chinh_trong_duong_quet`). Phần còn lại của câu (ba dòng của `docs/STATE.md` lúc BƯỚC 271) giữ đúng như đã ký.
  > ⚠️ **Vế "đường thật TẮT (không ai trong đường quét gọi nó: `…::test_duong_that_TAT_khong_co_nguoi_goi_bo_chinh_trong_duong_quet`)" HẾT ĐÚNG từ 14/11/2026** (ghi thêm 14/11/2026, BƯỚC 276 — không sửa chữ đã ký; sổ tay chỉ ra ở lượt hỏi thật của BƯỚC 276, kết cục A cho phép việc này): `run_daily.py` gọi `chinh_thang_mot_ma` một lần cho mỗi mã, SAU khi tải khung giá và TRƯỚC `run_session`; gác `test_duong_that_TAT_*` đã thay bằng `tests/test_chinh_thang_gia.py::test_duong_that_BAT_bo_chinh_goi_o_run_daily_trong_vong_tung_ma_truoc_run_session` (hình dạng AST). Chữ của L1–L8, C1–C11 và kết cục đã ký KHÔNG đổi; `docs/STATE.md` BƯỚC 276.
- **Chưa kiểm, khai thẳng:** nguồn giá điều chỉnh lúc nào so với ngày giao dịch không hưởng quyền. BƯỚC 269 chỉ thấy lượt 29/10 15:14 ICT (trước giờ đóng) đã nhận giá điều chỉnh của #128; cho #122 không có nhật ký nến. Vì thế phép đo f ở nến vào chỉ phát hiện được SAU khi nguồn đã điều chỉnh (xem L6).

**Không có dụng cụ vì:** mã chỉnh thang, dụng cụ phát lại và lượt đo viết ở BƯỚC 272, SAU commit này; ở BƯỚC 271 chỉ có tiêu chí và chú thích chữ trên app.

### Câu hỏi
Nếu mỗi lượt quét, với vị thế đang mở (`OPEN`, `CLOSING`), máy đo f = `entry_price` ÷ giá mở của nguồn ở đúng nến vào rồi chia giá vào, cắt lỗ và chốt lời cho f khi f vượt 1 quá 5%, thì (a) #122 HDB và #128 TCB có còn bị cắt lỗ GIẢ khi phát lại không, (b) có đổi MỘT ô nào của 18 lệnh tiến-về-trước còn lại không, (c) có kích hoạt ở nơi không nên (hệ số nhỏ dưới 5%, chạy lại cùng lượt, sổ cũ) không — và sửa đổi có rộng tay hơn mức đã ký ở chỗ nào không?

### Luật mới (ghim; mã ở BƯỚC 272, không đổi chữ sau khi thấy số)
- **L1 — đo ở đâu.** Nến VÀO của vị thế (`entry_date`), là nến DUY NHẤT sổ lưu một giá thật (`entry_price`, giá khớp). Nguồn = khung giá CHÍNH lượt quét đã tải cho mã ấy (cùng chuỗi nguồn, không thêm lời gọi mạng), quy về VNĐ bằng `price_multiplier`. `f` = `entry_price` ÷ giá MỞ của nguồn ở `entry_date`. Không đo ở giá đóng gần nhất: sổ không lưu đóng của nến nào, và phép đo theo giá hiện hành sẽ nhầm một cú rơi thật với một sự kiện; đo ở nến VÀO thì giá sau ngày vào không ảnh hưởng f.
- **L2 — ngưỡng.** `NGUONG_LECH` = 0,05 GHIM, dùng LẠI (không dò). Kích hoạt khi CẢ HAI cùng đúng: (a) `entry_price` > (1 + `NGUONG_LECH`) × giá mở nguồn, viết dạng nhân và so `>` chặt như `_lech_qua_nguong` (đúng 5,00% không kích hoạt); (b) `entry_price` > (1 + `NOI_BIEN`) × giá CAO của nguồn ở nến vào — giá khớp nằm NGOÀI cả thân nến, nên không thể là một lệnh khớp giữa phiên (khớp theo vùng, khớp một phần). Điều kiện (b) chỉ thu hẹp chỗ kích hoạt (chiều không rộng tay hơn). Đường thật khớp lệnh chờ ở giá MỞ cộng trượt giá (`fill_pending`: `gia = open_price` rồi `_khop_that`); khớp THEO VÙNG chỉ có ở sân đấu (`luat_khop`, đường thật không truyền) và một lệnh mua theo vùng khớp ở giá ≤ mở, tức f ≤ 1. Tiêu chí dựa vào hai chỗ này và vào nhiễu đã đo (≤ 0,0070). Vì sao 5%: nhiễu của phép đo f ở nhóm sạch ≤ 0,0038 (ĐO 26) và ≤ 0,0070 (ĐO 27 lượt 5, 6), hai sự kiện thấy ở sổ có f_vào ≈ 1,30 và 1,50 (BƯỚC 270 mục E); khoảng cách từ 0,0070 tới 0,30 là chỗ ngưỡng 5% nằm, và nó KHÔNG được dò trên số nào của ĐO này. Hệ quả nói thẳng: cổ tức tiền mặt dưới 5% KHÔNG được chỉnh (sót có chủ ý — chiều rộng tay là chiều đáng nghi, không phải chiều sót).
- **L3 — chỉnh gì.** Với MỌI dòng `trades` của mã có `status` ∈ {`OPEN`, `CLOSING`} (PENDING chưa có giá vào, xem *KHÔNG làm*): `entry_price`, `stop_loss`, `take_profit` chia f; ở `nhat_ky` cùng `trade_id`: `entry_price`, `stop_loss_ban_dau` chia f (để nhãn gap của hậu kiểm máy so hai số CÙNG thang) và một khoá `dieu_chinh_thang` {ngày quét, f, ngày nến vào, nguồn} vào cột JSON sẵn có `boi_canh` (rỗng thì tạo JSON; lệnh không có dòng `nhat_ky` thì bỏ phần này, `trades` vẫn chỉnh). `size_pct` không đổi (tỷ trọng vốn không phụ thuộc thang). **Đỉnh trailing:** sổ KHÔNG có cột đỉnh/high-water; `evaluate_open` và `_lenh_dat_san` chỉ đọc của dòng `trades` ba cột giá `entry_price` · `stop_loss` · `take_profit` (cùng nến, điểm, ngày, `size_pct`), và mức trailing là CHÍNH `stop_loss` đã nâng (`trail_sl = close_p * 0.93`; mốc hoà vốn dùng `entry_price`) — nên chia ba cột ấy là phủ hết; C8 khoá bằng AST để một cột giá mới trong `trades` thêm sau này làm gác ĐỎ. **Việc ghi và việc chia là MỘT giao dịch:** ba cột của `trades` và hai ô của `nhat_ky` cập nhật cùng một lần `commit`, lỗi giữa chừng thì `rollback` và lệnh giữ nguyên thang cũ (không bao giờ nửa cũ nửa mới). KHÔNG thêm cột hay tab; KHÔNG chạm `decisions`, `ke_hoach`, `hau_kiem`, `trades` đã `CLOSED`, và dòng nhật ký của lệnh đã đóng. Thêm một dòng log lượt quét: mã, id, f, nến vào.
- **L4 — chỗ chèn.** Trong đường chạy thật, SAU khi khung giá của mã đã tải và TRƯỚC `evaluate_open` và `fill_closing` của mã ấy ở cùng lượt (cắt lỗ thang mới so với cắt lỗ đã chia ngay lượt đầu thấy nguồn đã điều chỉnh).
- **L5 — tự nhất quán, KHÔNG chia hai lần.** Cách chống: chia GHI NGƯỢC vào sổ (cả ba cột cùng lúc, một giao dịch), nên sau lượt chỉnh `entry_price` đã ở thang MỚI và f' ≈ 1 ở lượt kế — không cần cờ nhớ và không có trạng thái "giá vào cũ, cắt lỗ mới" để đo lại. Hai đường có thể làm nửa cũ nửa mới và đã đóng: (i) trailing ghi `stop_loss` thang mới trong lúc giá vào còn thang cũ — không xảy ra vì ở thang cũ `trail_sl` = đóng(mới) × 0,93 NHỎ hơn cắt lỗ cũ nên `trail_sl > new_sl` sai (C7d kiểm); (ii) bước chỉnh bị bỏ qua (L6) ở lượt có nến thang mới — cắt lỗ cũ nằm trên nến mới nên không nâng được, vẫn cả ba cột thang cũ, lần chỉnh sau chia ĐÚNG một lần. Sự kiện thứ hai làm f > 1,05 một lần nữa và chia thêm (cộng dồn). Chạy lại CÙNG lượt hai lần không đổi gì ở lần hai.
- **L8 — MỘT thang cho giá ra và lợi nhuận.** Sau chỉnh, thang của lệnh là thang của nguồn hôm nay: `entry_price`, `stop_loss`, `take_profit` (chia f), nến xét, `exit_price` (từ nến hoặc từ giá mở khớp) cùng MỘT thang; `net_return_pct`, đường vốn, sổ bài học B3, nhật ký, B1 và bản tin đọc các cột ấy nên đứng trên một thang, không cú nhảy thang ở lúc ra. Lệnh ra bằng đường nào (cắt lỗ · chốt lời · `SIGNAL_REVERSED` qua `fill_closing` · trần thời gian) đều đúng như vậy. Dòng ĐÃ đóng trước ĐO này (#122, #128) giữ thang lẫn lộn của chúng và nhãn Q14.
- **L6 — không đo được / mơ hồ → KHÔNG làm gì, báo.** (i) khung giá không có nến `entry_date`, giá ≤ 0 hoặc không phải số: không chỉnh, in `##[warning]` kèm lý do; (ii) f < 1/(1 + `NGUONG_LECH`) (nguồn CAO hơn sổ, không phải dạng sự kiện quyền): không chỉnh, `##[warning]`; (iii) 1/(1 + `NGUONG_LECH`) ≤ f ≤ 1 + `NGUONG_LECH`: bình thường, im lặng. **Máy dò nguồn CHƯA điều chỉnh (chỉ BÁO):** vị thế mở mà nến t có `high` < đóng(t−1) × (1 − biên độ của sàn) × (1 − `NOI_BIEN`) (cú rơi không thể có nếu giá tham chiếu không bị điều chỉnh) → `##[warning]` "nghi nguồn chưa điều chỉnh sau sự kiện quyền", KHÔNG chỉnh, KHÔNG hoãn cắt lỗ (hoãn cắt lỗ là rộng tay, và f chưa biết). Mù ở f ≤ ~1,1: cú rơi nằm trong biên độ.
- **L7 — sổ cũ.** Dòng đã đóng giữ nguyên từng byte (người dùng 12/11); nhãn `SU_KIEN_TRONG_LUC_GIU`/Q14 vẫn là phương tiện loại chúng khỏi điều kiện dừng và khỏi bộ nhớ tự học. Không có dòng nào đang mở lúc khai (BƯỚC 270 mục A).

### Dữ liệu và lượt chạy (BƯỚC 272)
- **Sổ:** MỘT lần kéo từ Sheets vào DB tạm ngoài repo (`mode=ro` từ đó; không đẩy); băm sha256 TRƯỚC và SAU. **Nến:** nguồn công khai hôm nay cho cửa sổ [ngày vào − 5 ngày, 12/11/2026], mỗi mã một lần, băm khung giá. **Đáp án độc lập:** lịch sự kiện VCI (`exrightDate`, tỷ lệ) như BƯỚC 268–270, chỉ để đối chứng C6, KHÔNG nằm trong đường chạy thật.
- **Phát lại:** CHÍNH `evaluate_open` / `fill_closing` của repo trên sổ `:memory:` dựng từ dòng sổ (trạng thái đặt lại `OPEN`, như `vibe_logs_269/tai_lap_128.py`), từng nến theo ngày từ ngày vào + 1; điểm của nến lấy từ dòng quyết định có `seq` lớn nhất của (mã, nến). Hai bản: **cơ sở** (không chỉnh) và **sửa** (có chỉnh L1–L6).

### Đối chứng của máy đo (trượt thì K0; chạy TRƯỚC mọi tiêu chí)
- (i) **Ca dương đã biết:** bản cơ sở phải TÁI LẬP cú cắt lỗ giả của #128 từng chữ số của dòng sổ (`STOP_LOSS`, ra 2026-10-28, giá 22.450,0 — BƯỚC 269) và của #122 (`STOP_LOSS`, ra 2026-10-09, giá 21.600,0 theo BƯỚC 270 mục C).
- (ii) **Bản cơ sở tái lập sổ ở 18 lệnh còn lại:** ngày ra, lý do và giá ra đúng từng chữ số. Lệnh nào KHÔNG tái lập thì bị LOẠI khỏi C3 và gọi tên; loại quá **2** lệnh là K0 (một phép "không đổi ô nào" trên bản cơ sở sai thì vô nghĩa).
- (iii) **M0:** băm sổ tạm trước = sau; băm khung giá ghi lại; hai lượt cơ sở liên tiếp cho cùng kết quả.
- (iv) **f đo được cho CẢ 20 lệnh** (không lệnh nào KHÔNG_ĐO_ĐƯỢC vì thiếu nến vào); lệnh thiếu → K0 cho lệnh ấy, nêu tên.
- (v) **Lịch VCI đọc được cho #122 và #128** (cho C6); không đọc được thì C6 là K0, các tiêu chí khác vẫn đọc.

### Tiêu chí (ký trước; mọi ô so từng chữ số, không dung sai trừ khi nêu)
- **C1 — hai ca dương không còn cắt lỗ GIẢ.** Bản sửa của #122 và #128: KHÔNG `STOP_LOSS` ở BẤT KỲ nến nào từ ngày vào + 1 tới hết cửa sổ XỬ LÝ (nến của lượt quét CUỐI đã ghi quyết định cho nến ra cũ: #122 tới 09/10, #128 tới 29/10; BƯỚC 270 mục E). Kết cục SAU cửa sổ (lệnh có thể cắt lỗ THẬT về sau) báo kèm, KHÔNG là phán quyết.
- **C2 — chịu được sai số hệ số.** Cùng C1 với f × 0,98 (cận KHẮT: cắt lỗ chia cho f nhỏ hơn nên cao hơn; 2% là cận khớp đã ký ở ĐO 26/27). Vẫn không `STOP_LOSS` ở cửa sổ ấy. In biên an toàn nhỏ nhất (thấp − cắt lỗ) ÷ thấp của từng ca ở f đo được, f × 0,98 và f × 1,02.
- **C3 — 18 lệnh còn lại KHÔNG đổi một ô.** Với mỗi lệnh tiến-về-trước đã tái lập ở (ii): bản sửa và bản cơ sở giống hệt ở `status`, `entry_price`, `stop_loss` cuối, `take_profit`, `exit_date`, `exit_price`, `exit_reason`, `size_pct`; bộ chỉnh KHÔNG kích hoạt lần nào; và `nhat_ky` không đổi ô nào. Một ô khác là kết cục B.
- **C4 — kích hoạt đúng hai lệnh.** Trong 20 lệnh tiến-về-trước, L2 kích hoạt đúng ở {#122, #128}; max |f − 1| của 18 lệnh kia ≤ `NGUONG_LECH` / 2 (cận A của ĐO 26). Kích hoạt ở lệnh thứ ba = B.
- **C5 — hệ số nhỏ không kích hoạt (kiểm riêng).** Trên sổ `:memory:` dựng tay một lệnh `OPEN` với khung giá tiêm hệ số: f ∈ {0,951 ; 0,97 ; 0,99 ; 1,00 ; 1,001 ; 1,02 ; 1,03 ; 1,049 ; **1,05 đúng**} → 0 dòng đổi (băm `trades` và `nhat_ky` trước = sau); f ∈ {1,0501 ; 1,10 ; 1,3125 ; 1,50 ; 2,00} → `entry_price`, `stop_loss`, `take_profit` mỗi cái = cũ ÷ f (sai số tương đối ≤ 1e-9) và `nhat_ky` khớp (nến vào tiêm có cao = mở × 1,01, để điều kiện (b) của L2 không cắt ngang lưới). **Khớp THEO VÙNG / giữa phiên (không phải sự kiện):** nến vào mở = 100, thấp = 90, cao = 110; giá khớp ∈ {90 ; 93 ; 95 ; 96 ; 100 ; 105 ; 106 ; 112} → 0 dòng đổi (cả 106 > 105 vì (b) không đúng; cả hai phía của nến), và giá khớp = 113 (ngoài thân nến + 2%, lớn hơn mở 13%) → kích hoạt: đó là hình dạng MỘT sự kiện, không phải khớp vùng; ghi nhãn *"kích hoạt đúng như thiết kế, không phân biệt được với sự kiện thật"*. Ca THẬT cho hệ số nhỏ KHÔNG có trong 20 lệnh (BƯỚC 270 mục E: không sự kiện tiền mặt nào ở cửa sổ của lệnh tiến-về-trước), nên C5 là phép thử TỔNG HỢP và ghi nhãn *"chưa có ca thật"*; in danh sách sự kiện tiền mặt của lịch VCI ở cửa sổ 20 lệnh (kỳ vọng 0).
- **C6 — hệ số đo khớp lịch.** |f_vào ÷ F − 1| ≤ `NOI_BIEN` (2%), F = Π(1 + r) của lịch VCI (BƯỚC 270: #122 1,05 × 1,25 = 1,3125 và f_vào 1,302; #128 1,5 và f_vào 1,502 — hai số ấy đọc từ STATE, đo LẠI ở BƯỚC 272). Trượt = kết cục C.
- **C7 — tự nhất quán.** (a) chạy bộ chỉnh HAI LẦN trên cùng một lượt: lần hai 0 ô đổi. (b) hai sự kiện liên tiếp (f₁ = 1,25 rồi f₂ = 1,20, khung giá tiêm lần lượt): giá sổ = gốc ÷ (f₁ × f₂). (c) lệnh `CLOSING` cũng được chỉnh và `fill_closing` ở giá mở thang mới cho lợi nhuận KHÔNG vượt biên của nến. (d) **không chia hai lần:** một lệnh `OPEN` dựng tay vắt qua ngày giả định ngày giao dịch không hưởng quyền (f = 1,50), quét ≥ 3 lượt liên tiếp với một lần trailing nâng cắt lỗ GIỮA CÁC LƯỢT (một lần trước ngày giả định, ở thang cũ; một lần sau khi đã chỉnh, ở thang mới): sau lượt cuối `stop_loss` = giá trị tính tay (cắt lỗ cũ đã nâng ÷ 1,50, rồi nâng bởi `0,93 × đóng` thang mới), chia ĐÚNG MỘT lần — so bằng số tính tay viết thẳng trong test, không dựng lại công thức của mã; `entry_price` và `take_profit` cũng chia đúng một lần. (e) **nguyên tử:** chèn một lỗi giữa hai cập nhật của L3: `trades` và `nhat_ky` giống hệt trước lượt (băm).
- **C8 — không chạm gì ngoài L3.** Băm từng dòng trước/sau cho: mọi dòng `trades` đã `CLOSED`, `decisions`, `ke_hoach`, `hau_kiem`, và dòng `nhat_ky` của lệnh đã đóng — giống hệt; danh sách cột của `trades` và `nhat_ky` không đổi; `tests/test_sheets_store.py` xanh; và (AST) mọi cột giá của DDL `trades` (`entry_price` · `exit_price` · `stop_loss` · `take_profit`) là cột mà bộ chỉnh xử lý hay là cột chỉ-ghi-lúc-ra (`exit_price`) — thêm một cột giá mới vào DDL mà không khai ở bộ chỉnh thì gác ĐỎ. Hệ quả cho app: mọi số hiện từ sổ hiện tại (kể cả ô "Sổ lệnh (net)") đứng yên.
- **C9 — máy dò chưa-điều-chỉnh chỉ báo.** Chuỗi nến tiêm có một cú rơi ngoài biên độ sàn với f chưa vào khung: đúng MỘT `##[warning]`, 0 ô đổi; trên nến THẬT của 20 lệnh tiến-về-trước (từ ngày vào tới ngày ra): 0 cảnh báo. Ca thật cho máy dò này CHƯA có (nguồn nay đã điều chỉnh cả hai sự kiện), nên nửa đầu là TỔNG HỢP.
- **C11 — giá ra và lợi nhuận cùng một thang (L8).** Phát lại đường #128 với bản sửa, theo tới MỘT lối ra bình thường: lệnh còn mở ở nến cuối của nguồn (12/11/2026) thì đóng tại GIÁ ĐÓNG nến cuối bằng `dong_so_sach`-kiểu của harness, gắn nhãn *"ra GIẢ ở cuối dữ liệu"*. Phán: `exit_price` ÷ `entry_price` (đã chỉnh) − 1 nằm trong [thấp nhỏ nhất ÷ `entry_price` − 1 ; cao lớn nhất ÷ `entry_price` − 1] của các nến từ ngày vào tới ngày ra, nới `NOI_BIEN` mỗi phía — nghĩa là KHÔNG cú nhảy thang kiểu −33%; và cùng phép với `entry_price` CHƯA chỉnh phải VƯỢT biên (đối chứng của chính máy đo, nếu không vượt thì máy đo mù). Dựng tay thêm ba lối ra: chốt lời (cờ `CHOT_LOI_CUNG` bật), `SIGNAL_REVERSED` qua `fill_closing`, và trần thời gian (`MAX_HOLD_SESSIONS`), mỗi lối trên một lệnh vắt qua ngày giả định: cùng phép phán. Dòng `nhat_ky` của lệnh ra giả có `entry_price` và `stop_loss_ban_dau` ở thang mới (nhãn gap của hậu kiểm máy: `thoat_duoi_cat_lo` so hai số cùng thang). Lỗi ở đây = kết cục C.
- **C10 — việc đi kèm (gác riêng, KHÔNG quyết định kết cục).** (a) `tools/dung_lai_bo_nho.py` loại lệnh mang nhãn `SU_KIEN_TRONG_LUC_GIU` (bằng đúng tập của `nen_su_kien_quyen.tap_loai`); không đọc được nến thì `--ghi` TỪ CHỐI, `--xem` cảnh báo (không đoán); bộ nhớ dựng từ bản sao sổ = số lệnh `STOP_LOSS` đã đóng − 2 (#122, #128), tính bằng lệnh. (b) cờ Gap của sổ bài học và dòng "gap/trượt giá" ở lớp HIỆN đọc nhãn: lệnh nhãn `SU_KIEN_TRONG_LUC_GIU` không bị đếm là gap, ghi *"lệch thang giá do sự kiện quyền"*; dòng `hau_kiem_may` đã ghi ở Sheets giữ nguyên. Mỗi ý có test riêng.

### Kết cục (ký trước)
- **K0 — không kết luận:** một đối chứng (i)–(v) trượt, hoặc nguồn giá không tải được. Không đọc kết cục; sửa dụng cụ.
- **A — GIAO:** C1–C9 và C11 cùng đạt. Việc được phép: bật bộ chỉnh trong đường chạy thật (L4), ghi STATE, làm C10; báo người dùng một dòng. **Quy tắc 1 vẫn áp:** nếu phát lại cho thấy tổng lợi nhuận SAU SỬA của hai lệnh #122 + #128 > 0 thì soát bản cơ sở và dụng cụ TRƯỚC khi báo (hai lệnh ấy không biết trước giá trị đúng; một lỗi rộng tay cũng cho đúng hình dạng ấy). Đó là chuông SOÁT, không phải tiêu chí: không đổi C1–C9 theo dấu của số ấy (bất biến 7; `docs/LO-TRINH.md` cấm đưa lãi/lỗ của lệnh tiến-về-trước vào việc chọn tiêu chí).
- **B — KHÔNG GIAO, quá rộng tay hoặc kích hoạt sai chỗ:** C3, C4, C5, C7 hoặc C8 trượt (một ô của 18 lệnh đổi, kích hoạt lệnh thứ ba, hệ số nhỏ hay khớp theo vùng kích hoạt, chia hai lần hoặc nửa cũ nửa mới, lần hai đổi, hoặc một dòng ngoài L3 đổi). Soát bộ chỉnh và dụng cụ trước khi đọc tiếp; nếu một lệnh LỖ THẬT biến mất thì báo người dùng NGAY. Không đổi ngưỡng để cứu (bất biến 7).
- **C — KHÔNG GIAO, quá yếu hoặc không chính xác; BÁO người dùng:** C1, C2, C6, C9 hoặc C11 trượt (một ca vẫn cắt lỗ giả, hệ số đo lệch lịch quá 2%, máy dò sai báo, hoặc lỗ giả quay lại ở lúc ra bình thường). Người dùng chọn: hướng 2/3 của BƯỚC 270 mục G (cần lịch D1, VCI hết giờ ở mã lớn như TCB — BƯỚC 268) hay chấp nhận.
- B và C có thể cùng xảy ra; khi ấy làm B trước. Không có nhánh "giao một phần".

### Báo kèm (không quyết định kết cục)
- Biên an toàn, f đo được và f theo lịch của từng ca; kết cục SAU cửa sổ của #122 và #128 (nếu lệnh còn mở tới 12/11 thì nói "còn mở", không gọi lãi/lỗ).
- Ba đại lượng nhiễu f của nhóm sạch (N, max, p95) tính lại; max cũ 0,0038 (ĐO 26) và 0,0070 (ĐO 27).
- `##[warning]` bản sửa sinh ra trên 20 lệnh (kỳ vọng 0).

### Điều ĐO này KHÔNG làm
Không sửa dòng sổ cũ (kể cả #122 và #128) hay Google Sheets; không đổi nhãn Q14/ĐO 27, `NGUONG_LECH`, `NOI_BIEN`; không dùng lịch sự kiện trong đường chạy thật (chỉ làm đáp án C6); không chỉnh lệnh `PENDING` (chưa có giá khớp để đo f; cửa sổ chờ ≤ vài phiên, hướng sửa — không khớp khi `gia_dong` của kế hoạch lệch khung giá — có sẵn ở `san_dau.LECH_THANG_GIA`, để BƯỚC riêng); không chỉnh cổ tức tiền dưới 5%; không hoãn cắt lỗ khi nghi nguồn chưa điều chỉnh; không đổi điểm, ngưỡng mua, mô hình khớp, logic cắt lỗ/trailing; không chạy lại walk-forward hay đọc cache giá (cache nối trước/sau một ngày giao dịch không hưởng quyền là câu hỏi RIÊNG, BƯỚC 270 mục H giới hạn 4).

- *Dựng tay C5/C7.* Khung giá tiêm là một `DataFrame` có cột `time`, `open`, `high`, `low`, `close`, `volume` ở nghìn đồng, nhân hệ số cho MỌI nến TRƯỚC ngày giả định ngày giao dịch không hưởng quyền (đúng cách nguồn điều chỉnh lùi); nến vào của lệnh dựng tay có `open` = giá vào ÷ f_giả.
- *Lượt chạy.* MỘT lần, băm sổ và khung giá trước/sau, in dữ liệu thô (f từng lệnh, từng ô so) ngay dưới kết luận; không chạy lại sau khi thấy số.

## ĐO 36 — SỬA DỤNG CỤ CỦA ĐO 35: đối chứng (i) cho #122 và quần thể của (ii), C3, C4 trên khung giá HÔM NAY; phát lại #122 HDB · #128 TCB và các lệnh tiến-về-trước thoả luật quần thể (khai 13/11/2026)

> **Khai 13/11/2026, TRƯỚC mọi lượt chạy của ĐO này, ở một commit RIÊNG (BƯỚC 272; dụng cụ và lượt chạy là BƯỚC 273).** Không một số nào của C1–C11 đã được tính hay đọc trước commit này (xem *Điều đã thấy trước khi ký*).
> - Gốc: ĐO 35 kết cục **K0** ở BƯỚC 272 (đối chứng (i) và (ii) trượt, chưa chạy bản sửa). Người dùng chốt 13/11/2026: *"Ghi K0, ký Đo mới (Recommended)"* — chữ họ thấy (lời của leader, không phải của người dùng): "Ghi K0 đúng như đã ký. Ngay trong BƯỚC 272 ký bản sửa dụng cụ thành một Đo MỚI (commit ký riêng, hỏi thật sổ tay); chạy Đo mới ở BƯỚC 273. Mã chỉnh thang vào repo nhưng TẮT. […]"
> - **Điều ĐO này sửa chỉ là DỤNG CỤ.** Mọi thứ khác là của ĐO 35 và KHÔNG đổi một chữ (liệt kê dưới).
> - **Người dùng CHỐT ĐO 36 như đã ký — 13/11/2026** (ghi thêm 13/11/2026 SAU commit ký `ed0f78b`, không amend, không đổi tiêu chí nào; chưa có lượt chạy). Sổ tay (lượt hỏi thật của BƯỚC 272) chỉ ra luật đầu tệp *"Mỗi mục dưới đây phải được người dùng chốt trước khi lượt chạy tương ứng bắt đầu"* và nêu căng thẳng với bất biến 7 (luật quần thể E1–E3 viết SAU khi thấy 6 lệnh trượt đối chứng, TRƯỚC khi đọc số kết quả nào). Câu hỏi người dùng nhận: *"Sổ tay nhắc đúng một luật của dự án: mỗi Đo phải được BẠN chốt trước khi chạy. Đo 36 (đã ký, chưa chạy) chỉ kiểm trên 6 lệnh thật, và luật chọn 6 lệnh ấy được viết SAU khi đã thấy 6 lệnh khác trượt kiểm dụng cụ (nhưng TRƯỚC khi đọc bất kỳ số kết quả nào). Bạn chốt Đo 36 thế nào?"* Trả lời, nguyên văn: *"Chốt Đo 36 như đã ký (Recommended)"*. **Chữ dưới nhãn là LỜI CỦA LEADER, không phải của người dùng:** "Chấp nhận luật quần thể E1–E3 (dự kiến 6 lệnh: #127 #129 #130 #131 #132 #133), C3/C4 đọc trên 6 lệnh ấy; dưới 5 lệnh hoặc một lệnh không tái lập là K0. Bạn biết rõ: bằng chứng trên dữ liệu thật mỏng, chứng cứ chính là lưới thử tổng hợp C5. Giống tiền lệ sửa Đo 34 ngày 03/11. BƯỚC 273 được chạy sau khi 272 vào main." Hai lựa chọn người dùng KHÔNG chọn: *"Chưa chốt, tạm dừng 273"* và *"Không nhận quần thể 6 lệnh"*. Tiền lệ: `## ĐO 34` → *SỬA ĐO 34 — BƯỚC 252 (03/11/2026): NGƯỜI DÙNG ĐÃ DUYỆT … TRƯỚC LƯỢT CHẠY DUY NHẤT*.

**Đã tra trùng:** BƯỚC 176 · BƯỚC 193 · BƯỚC 268 · BƯỚC 269 · BƯỚC 270 · BƯỚC 271 — và ĐO 35 (kết cục K0):
- Chưa ai đo "đối chứng của phát lại trên khung hôm nay" vì chưa có phát lại nào: ĐO 27 gắn nhãn bằng GIÁ, không phát lại `evaluate_open` từng nến (BƯỚC 268); BƯỚC 269 phát lại MỘT nến của #128 bằng tay (`vibe_logs_269/tai_lap_128.py`).
- ⚠️ **HẾT ĐÚNG 26/11/2026 (BƯỚC 303, soát định kỳ 19, Phát hiện 2; văn bản ký giữ nguyên):** câu *"Chưa ai đo đối chứng của phát lại … vì chưa có phát lại nào"* ở dòng trên không còn đúng: chính dòng ấy kể tiếp rằng BƯỚC 269 đã phát lại MỘT nến của #128 bằng tay, và BƯỚC 272 · 273 đã đo đối chứng (ĐO 35 kết cục K0; ĐO 36 kết cục A).
- BƯỚC 270 mục E kiểm sự kiện quyền trong cửa sổ ĐO 27 và cửa sổ XỬ LÝ của từng lệnh, KHÔNG kiểm sự kiện rơi SAU lượt xử lý nhưng TRƯỚC hôm nay: đó là chỗ ĐO 35 trượt (nguyên nhân (a) dưới đây).

### Điều ĐO 35 đã làm trượt, và vì sao (đo ở BƯỚC 272, KHÔNG phải ước lượng)
Lượt `doi-chung` được chạy như một lượt HIỆU CHUẨN trước lượt chính thức, và được lấy làm PHA ĐỐI CHỨNG của lượt chạy duy nhất của ĐO 35 (tất định trên cùng sổ và cùng khung giá nên không chạy lại). Nó dừng ở đối chứng, đúng văn bản đã ký (*"Không đọc kết cục; sửa dụng cụ"*): chỉ bản **cơ sở** được phát lại, so với dòng sổ; bản sửa và C1–C11 chưa chạy. Lệnh: `<python chính> tools/do35_chinh_thang_gia.py doi-chung --thu-muc <log>` (commit `4b49340`); nhật ký `vibe_logs_272/doi_chung_thu.out`; sổ kéo 13/11/2026 sha256 `1827ecf67f44f928ce3a1c168bed07258a9cdc0be832891112f66ee2f7051a12` (133 lệnh, cả 133 `CLOSED`, 0 mở); nến mỗi mã một lần, băm từng khung ghi ở `tai_nen.out`.
- (i): #128 tái lập từng chữ số (STOP_LOSS, 2026-10-28, 22.450,0). #122 ra STOP_LOSS ở giá 21.600,0 nhưng ngày **2026-10-01**, không phải 2026-10-09 — **trượt**.
- (ii): **12/18** tái lập từng chữ số (#115 · #118 · #120 · #121 · #123 · #124 · #127 · #129 · #130 · #131 · #132 · #133); **6/18** không (#114 · #116 · #117 · #119 · #125 · #126) — loại quá 2, **K0**.
- Ba nguyên nhân, mỗi cái đọc bằng lệnh (`vibe_logs_272/chan_doan_co_so.py`, `quan_the_ii.py`; lịch VCI chép ở `lich_vci_272.json`):
  (a) khung giá hôm nay đã điều chỉnh lùi cho sự kiện rơi SAU lượt xử lý của lệnh, kể cả ngoài cửa sổ của nó: TCB CK 50% GDKHQ 29/10 (#116, ra 11/09), MSR TM 2.000đ 30/10 (#119), BAF QM 27/10 (#125), GVR TM 400đ 10/11 (#126). Trailing = 0,93 × đóng và `low <= stop_loss` đọc cả hai trên khung hôm nay, nên kết cục khác thật.
  (b) #122: lượt thật thấy nguồn CHƯA điều chỉnh tới 09/10; khung hôm nay đã điều chỉnh từ nến đầu, nên bản cơ sở cắt lỗ giả ở nến đầu tiên có dòng quyết định.
  (c) dòng quyết định cho mã ĐANG GIỮ chỉ có từ lượt ngày 2026-10-01 (`SELECT MIN(substr(signal_date,1,10)) FROM decisions WHERE skip_reason='đã có vị thế đang mở'` → `2026-10-01`), nên ngày giữ trước đó không có điểm để phát lại (#114 · #117 vào 03/09 ra vì `SIGNAL_REVERSED`); và `nhat_ky` chỉ có từ #118 nên #114–#117 không có cắt lỗ ban đầu (cột `trades.stop_loss` của lệnh đã đóng là cắt lỗ CUỐI, đã nâng trailing).

### Không đổi so với ĐO 35 (nguyên văn, tại `## ĐO 35`)
Mục *Câu hỏi*; *Luật mới* L1–L8; *Dữ liệu và lượt chạy* (trừ khi nêu dưới); đối chứng (iii) M0 · (iv) f đo được cho CẢ 20 lệnh · (v) lịch VCI đọc được cho #122 và #128; tiêu chí **C1–C11** từng chữ (C3 và C4 chỉ đổi QUẦN THỂ, dưới); mục *Kết cục* (K0 · A · B · C, kể cả chuông Quy tắc 1 ở A và "B và C cùng xảy ra thì làm B trước"); *Báo kèm*; *Điều ĐO này KHÔNG làm*; `NGUONG_LECH` = 0,05 · `NOI_BIEN` = 0,02; **mã đo `chinh_thang_gia.py` (blob git `e8bdc1530593d98396fb7b79ca45c4109941fb65`, in và so lại ở đầu lượt chạy; đổi nội dung giữa lúc ký và lượt chạy thì lượt chạy là K0)**. Kết cục A của ĐO này cho đúng những việc mà kết cục A của ĐO 35 cho phép.

### Ba sửa dụng cụ (chỉ ba)
- **S1 — đối chứng (i) của #122.** Khung hôm nay đã điều chỉnh từ nến đầu, nên bản cơ sở của #122 phải cắt lỗ GIẢ **ở nến ĐẦU TIÊN có dòng quyết định sau ngày vào**: `exit_reason` = `STOP_LOSS`, ngày ra = ngày ấy, giá ra ≤ giá MỞ của nến ấy (cắt lỗ thang cũ ở trên cả nến: khớp ở min(SL, mở)) và nằm trong [thấp × (1 − `NOI_BIEN`), cao × (1 + `NOI_BIEN`)] của nó. Không đòi ngày ra 09/10 của dòng sổ (nó là ngày lượt thật thấy nguồn đổi thang, điều khung hôm nay không có). **Đã thấy, khai thẳng:** lượt dừng của ĐO 35 cho STOP_LOSS 21.600,0 ở 2026-10-01 — nên S1 dự kiến ĐẠT. Ca #128 giữ nguyên (i): từng chữ số 22.450,0 · 2026-10-28. Trượt (i) ở một trong hai ca là K0, như ĐO 35.
- **S2 — quần thể của đối chứng (ii): luật, không danh sách.** Một lệnh tiến-về-trước đã đóng (ngoài #122 và #128) vào quần thể (ii′) khi và chỉ khi CẢ BA đúng, tính bằng lệnh lúc chạy:
  **E1** — MỌI ngày giao dịch d của khung giá của mã, ngày vào < d ≤ ngày ra của dòng sổ, có ≥ 1 dòng `decisions` (mã, `substr(signal_date,1,10)` = d) (không ngày nào được xử lý mà không có điểm);
  **E2** — lịch VCI của mã (`exrightDate` của MỌI dòng `DIV`, `ISS`, kể cả cổ tức tiền nhỏ) KHÔNG có ngày nào ∈ (ngày vào, ngày cuối của khung] (khung hôm nay == khung lúc xử lý); lịch không đọc được thì mã bị loại, lý do *"không kiểm được E2"*;
  **E3** — `nhat_ky` của lệnh có `stop_loss_ban_dau` là số dương; cắt lỗ KHỞI ĐẦU của phát lại = số ấy (cột `trades.stop_loss` chỉ dùng khi E3 sai, mà khi đó lệnh đã không thuộc quần thể). Mọi lệnh bị loại được GỌI TÊN kèm điều kiện trượt và vẫn phát lại để BÁO KÈM (cả hai bản; không dùng cho C3, C4).
  Đối chứng (ii′): bản cơ sở tái lập, từng chữ số, ngày ra · lý do · giá ra của MỌI lệnh thuộc quần thể. **K0 nếu bất kỳ lệnh nào của quần thể không tái lập** (dung sai 0: luật đã loại mọi cơ chế không-tái-lập đã biết, nên một ca trượt là một khuyết tật dụng cụ CHƯA biết), **hoặc quần thể < 5 lệnh** (dưới đó "không đổi một ô" không có sức nặng); lệnh ngoài quần thể không bao giờ làm K0.
- **S3 — quần thể của C3 và C4.** C3 ("không đổi một ô") và C4 ("kích hoạt đúng hai lệnh; max |f − 1| ≤ `NGUONG_LECH` ÷ 2") đọc trên quần thể (ii′), KHÔNG trên "18 lệnh còn lại". Lý do (suy từ nguyên nhân (a), không từ số): trên khung hôm nay đã điều chỉnh lùi, bộ chỉnh PHẢI kích hoạt ở lệnh nào mà sự kiện rơi sau nó (#116 TCB: lệnh vào 03/09, khung hôm nay ÷1,5) — đúng thiết kế, nhưng C4 như đã ký sẽ gọi đó là kích hoạt sai chỗ (B). Với lệnh ngoài (ii′): in f, trạng thái bộ chỉnh, và F của lịch VCI cạnh nó (nếu tính được: CK/QM có tỷ lệ), như BÁO KÈM, không quyết định kết cục.

### Điều dự kiến, khai TRƯỚC (vì luật S2 được viết sau khi đã thấy 6 ca trượt và ba nguyên nhân của chúng)
- Tính luật S2 trên sổ và lịch ngày 13/11/2026 (`vibe_logs_272/quan_the_ii.py` → `quan_the_ii.out`, chỉ đọc `decisions` · `nhat_ky` · cột `ngay` của khung · `exrightDate`): quần thể (ii′) dự kiến = **{#127 · #129 · #130 · #131 · #132 · #133}** (6 lệnh). Loại 12 lệnh: E1 trượt ở #114 #115 #116 #118 #119 #120 #121 #123 #124 (ngày giữ trước 01/10 không có điểm); E3 trượt ở #114–#117; E2 trượt ở #116 #119 #125 #126 (sự kiện sau lượt); mỗi lệnh kèm điều kiện trượt in ra lúc chạy.
- **Quần thể này nằm TRỌN trong 12 lệnh đã tái lập ở ĐO 35 và KHÔNG chứng minh gì thêm cho dụng cụ:** luật được viết từ nguyên nhân của ca trượt, nên khớp là hệ quả của cách viết, không phải bằng chứng độc lập. Sáu lệnh đã tái lập nhưng bị loại (#115 #118 #120 #121 #123 #124): số tái lập được in, KHÔNG được dùng (không chọn lọc theo chiều nào).
- Lúc chạy luật quyết định: quần thể có thể khác dự kiến (khung mới, sự kiện mới trong lịch). Lệnh vào quần thể mà dự kiến không có, hay ngược lại, được GỌI TÊN và ghi vào STATE; luật S2 vẫn là phán quyết, không phải danh sách trên.
- Quần thể 6 lệnh là mẫu NHỎ: C3 · C4 trên dữ liệu thật chỉ là phép thử vô hại-kích-hoạt-sai trên 6 lệnh; chứng cứ chính cho "không kích hoạt sai chỗ" vẫn là C5 (lưới tổng hợp), và nói thẳng như vậy ở kết luận.

### Điều đã thấy trước khi ký (khai thẳng; không số C1–C11 nào nằm trong đây)
- Lượt dừng của ĐO 35: `doi_chung_thu.out` (bản cơ sở so với sổ: ngày ra, lý do, giá ra, ô khác) — số của đối chứng, không phải của C1–C11.
- `chan_doan_co_so.py` in, cho 7 lệnh (#114 #116 #117 #119 #122 #125 #126), khoảng giá mở · cao · thấp · đóng của khung hôm nay ở các ngày có dòng quyết định, cùng lịch VCI của mã: đó là dữ liệu của nguyên nhân (a)–(c); từ các mức giá ấy người đọc ước được cỡ f của #122 và #116 (đã biết từ BƯỚC 270), nhưng hệ số f của từng lệnh (đối chứng (iv)) và bất kỳ kết quả bản sửa KHÔNG được tính hay in.
- Bộ chỉnh `chinh_thang_gia.py` và test dựng tay của nó (`tests/test_chinh_thang_gia.py`; số tính tay; 30 đột biến, ba sống sót ở lượt đầu rồi được thêm test và đỏ hết — `vibe_logs_272/dot_bien_272.out`) có trước commit này; dụng cụ phát lại chạy bản sửa chỉ trên test tổng hợp (`tests/test_do35_dung_cu.py`), chưa trên sổ thật.

**Dụng cụ:** `tools/do35_chinh_thang_gia.py` (commit `4b49340`) có bản cơ sở, bản sửa và các tiêu chí của ĐO 35; luật S2 (E1 · E2 · E3), phán S1 và quần thể của C3 · C4 được thêm ở BƯỚC 273, SAU commit ký này, cùng gác của chúng.

### Lượt chạy (BƯỚC 273)
MỘT lần. Băm sổ (kéo lại một lần) và khung giá trước/sau; băm blob `chinh_thang_gia.py` so với băm đã ký ở trên; in dữ liệu thô (f từng lệnh, từng ô so, từng điều kiện E1–E3 của từng lệnh) ngay dưới kết luận; không chạy lại sau khi thấy số. Mọi thứ không nêu ở trên là của ĐO 35.

## ĐO 37 — T6 / C4 LÁT 5 (a): KÝ BẢNG TIÊU CHÍ ĐẠT/TRƯỢT CỦA THỊ TRƯỜNG GIẢ (mục 6 của `docs/thiet-ke-c4-thi-truong-gia.md`) TRƯỚC KHI lượt chạy chính thức tồn tại; dòng hạt 2 · 3 · 4 chỉ mở qua `tools/chay_chinh_thuc_thi_truong_gia.py` (khai 22/11/2026)

> **Khai 22/11/2026, TRƯỚC mọi lượt chạy của dòng hạt 2, 3, 4, ở một commit RIÊNG (BƯỚC 295; lượt chạy chính thức là BƯỚC 296).** Không một thị trường nào của dòng 2 · 3 · 4 được sinh, chạy hay đọc ở BƯỚC 295: dụng cụ chạy chính thức chỉ mở chúng khi ĐO này đã có ở `origin/main` và nêu nguyên văn lệnh (mục *Cửa*), và test của BƯỚC 295 buộc bộ sinh NỔ nếu một test lọt qua cửa. Ngoại lệ đã biết: mục *Điều đã thấy trước khi ký*.

**Đã tra trùng:** BƯỚC 261 · BƯỚC 289 · BƯỚC 290 · BƯỚC 292 · BƯỚC 293 · BƯỚC 294 — bảng mục 6 đã có từ BƯỚC 259 (đặc tả) và được người dùng chốt số ở Q6 (07/11/2026); BƯỚC 261 (Lát 1) · 289 (Lát 2, hiệu chuẩn) · 290 (Lát 3, vòng) · 292 (Lát 4, Tầng 2) dựng bộ sinh, máy đo và vòng; BƯỚC 293 · 294 chuẩn bị Tầng 2 và viết lại hàng PT. Kiểm bằng lệnh (22/11/2026): `git log --oneline -S"## ĐO 37" -- docs/TIEU-CHI-DOC-TRUOC.md` rỗng (chưa từng có ĐO 37 ở lượt nào); `kiem_luong` của năm dụng cụ Lát 2–4 chặn dòng hạt 2 · 3 · 4 · 5 (có test ở `tests/test_chay_chinh_thuc_thi_truong_gia.py`), nên chưa lượt chạy nào của chúng sinh được dòng 2 · 3 · 4 — ngoại lệ duy nhất đã biết ở mục *Điều đã thấy trước khi ký*.

**Dụng cụ:** `tools/chay_chinh_thuc_thi_truong_gia.py` (chạy dòng hạt 2 · 3 · 4 và đọc kết cục), test `tests/test_chay_chinh_thuc_thi_truong_gia.py`; bản ghi dòng 1 mà nó đọc: `docs/thi-truong-gia-hieu-chuan.json` và `docs/thi-truong-gia-g-phay.json`.

### Câu hỏi
Tiêu chí v1.0 T6 (`docs/LO-TRINH.md`): *"Vòng học đã chứng minh trên thị trường giả có lợi thế cài sẵn: nó tìm ra, xác nhận và nâng cấp đúng."* ĐO này KHÔNG chạy gì: nó KÝ, trước khi chạy, thế nào là *đạt*, *trượt* và *không đọc được*, để một lượt chạy duy nhất (BƯỚC 296) được đọc bằng đúng bảng ấy, không bằng bảng viết sau khi thấy số (bất biến 7).

### Gốc và quyết định
- **Người dùng, 07/11/2026 (Q6):** *"Như bản nháp (Recommended)"* — các ngưỡng và số thị trường R của mục 6 đúng như bản nháp. Bảng dưới đây là bản ấy, chép nguyên văn.
- **Người dùng, 21/11/2026 (hàng PT, vế G):** *"làm theo đề xuất của bạn đi, phương án nào tốt nhất thì làm"* — phương án 2 của mục 19.5: ở Tầng 2, G′ = `bo_momentum_score`, dải 99% đo ở dòng hạt 1 (BƯỚC 294).
- **Đặc tả mục 8, Lát 5 (a):** chép bảng mục 6 vào file này thành một ĐO mới, ở commit riêng đẩy TRƯỚC khi lượt chạy tồn tại; chạm file luật nên BƯỚC 295 hỏi sổ tay thật (`docs/soat-notebooklm.json`).
- **Người dùng, 23/11/2026 (quyết định (a)) — duyệt tiêu chí máy đo ở NULL đọc theo tỷ lệ (mục 15 khoản 8 của đặc tả):** câu hỏi (hỏi 22–23/11/2026) *"BƯỚC 295: đồng ý đọc gộp phép kiểm máy đo ở thị trường NULL không? Ngưỡng: ít nhất 85% số ô trong 2 lần sai số, độ lệch chuẩn z trong 0,7–1,5, trị tuyệt đối trung bình z dưới 0,5."*; người dùng trả lời *"đồng ý"*. Mục *Đ9 khoản 1*. Phạm vi: MỌI ô (thị trường NULL của dòng 3 × 12 spec).
- **Quyết định của leader, KHÔNG phải của người dùng (22–23/11/2026), sáu điều (b)–(g):** (b) P2 của Tầng 2 chạy trên CẢ 200 thị trường, đúng chữ của tiêu chí (*Đ5*); (c) bắt G ở 1× ngoài [299 ; 340]/400 là KHÔNG ĐỌC ĐƯỢC (*Đ9 khoản 5*); (d) "ΔIC_true(G) ±10%" đọc GỘP theo mức (*Đ9 khoản 2*); (e) bộ ba Tầng 2 G′ · Z · H, Z và H chỉ báo cáo, PT đếm báo động của BẤT KỲ ứng viên nào trong ba (*Đ6*, *Đ7*); (f) định nghĩa của A · A0 · C2 · C3 · P4 (*Đ2*, *Đ4*, *Đ5*); (g) ba hàng Máy local · Streamlit Cloud · GitHub Actions của `CLAUDE.md`, mục *Bất đối xứng local / CI* (commit `f8f9076`). Mỗi chỗ ấy mang nhãn ở dưới và được ghi cùng ở `docs/STATE.md` BƯỚC 295; ĐO này không đổi ngưỡng nào của mục 6.

### Bảng đã ký (chép NGUYÊN VĂN từ mục 6 của `docs/thiet-ke-c4-thi-truong-gia.md`, cây `main` @ `64ec66b`)

**Định nghĩa.** *Báo động* = một ứng viên có `p < 0,05 / K` (QUA hoặc THUA). *Tìm ra* = spec đứng đầu họ F theo oracle nằm trong 3 spec bộ đề xuất đã khai. Mỗi thị trường chạy HAI thủ tục trên CÙNG dữ liệu: (i) **bộ ba** G · Z · H khai tay ở ba tháng liên tiếp, K = 3 (đo nhóm B); (ii) **chuỗi** bộ đề xuất → xác nhận → nâng cấp (đo nhóm A, C).

| # | Tiêu chí | Thị trường | R | Ngưỡng ĐẠT | Vì sao ngưỡng ấy (nhị thức) |
|---|---|---|---|---|---|
| **A** | **Tìm ra** — spec tốt nhất theo oracle nằm trong ba spec được khai | 2× | 400 | ≥ 320 (80%) | nếu tỷ lệ thật 85% → qua 99,7%; nếu 75% → qua 1,1% |
| **A0** | đối chứng *chance*: spec G được bộ đề xuất khai ở NULL không quá mức ngẫu nhiên | NULL | 1.000 | ≤ 317 (31,7%) | ngẫu nhiên là 3/11 = 27,3%; 317 là phân vị 99,9% của nhị thức; quá ngưỡng → lỗi bộ sinh hoặc bộ đề xuất rò, không phải "tìm ra" |
| **B1** | **Im khi không có gì** — thị trường có ≥ 1 báo động ở bộ ba | NULL | 1.000 | ≤ 75 (7,5%) | danh nghĩa 5%: nếu đúng 5% → sai-trượt 0,03%; nếu thật 10% → qua 0,4% |
| **B2** | **Bắt cái có** — ứng viên G của bộ ba bị `QUA` | 2× | 400 | ≥ 360 (90%) | nếu thật 95% → qua ≈ 100%; 90% → 54%; 85% → 0,2% |
| **B3** | **Chọn lọc** — ứng viên Z (ΔIC_true = 0) bị báo động | 2× | 400 | ≤ 20 (5%) | mức danh nghĩa mỗi ứng viên 1,67%; 20/400 là 3 lần mức ấy |
| **B4** | **Không khen cái hại** — ứng viên H của bộ ba bị `QUA` | 0,5× · 1× · 2× | tất cả | **0** | bất biến, không phải tỷ lệ: H có ΔIC_true < 0 nên `QUA` (Δ > 0) chỉ xảy ra nếu dấu bị đảo hoặc nhãn rò; ở NULL một `QUA` của H là báo động giả, đã tính ở B1 |
| **C1** | **Nâng cấp đúng luật** — mọi bất biến 5.4 khoản 1–4 | mọi thị trường, cả hai tầng | tất cả | **0 vi phạm** | tất định; một vi phạm là lỗi mã |
| **C2** | **Nâng cấp có ích** — ΔIC thực hiện của phiên bản mới so với bản cũ trên `F` = 126 phiên tiến-về-trước, trung bình qua các thị trường có nâng cấp | 2× | mọi thị trường có nâng cấp | cận dưới KTC 95% (bootstrap qua thị trường, 5000 lần, hạt 0) > 0 | lợi thế thật dương → phải thấy dương |
| **C3** | **Không nâng cấp ma** — thị trường có ≥ 1 `QUA` | NULL | 1.000 | ≤ 50 (5%) | danh nghĩa một phía ≈ 2,5%; nếu đúng → sai-trượt ≈ 0; nếu thật 5% → qua 54% |
| **P** | **Tầng 2: ống dẫn** — (P1) dòng quyết định do `_analyze` thật sinh đúng khuôn và `data_quality` = OK; (P2) phép thử tương đương của 4.9 bằng nhau từng cột; (P3) IC của thành phần mang với nhãn > 0 (lợi thế *đã đi qua* agent thật); (P4) gác G1–G5 xanh | NULL và 2× | 100 mỗi loại | P1, P2, P4: 0 vi phạm. P3: thấy ở ≥ 90/100 thị trường 2× | P1, P2, P4 tất định; P3 là tỷ lệ, 90% chọn thấp hơn B2 vì chuỗi qua agent thật nhiễu hơn (ước lượng, chưa đo) |
| **PT** | **Tầng 2: nhất quán tỷ lệ** — báo động ở NULL ≤ 12/100; G′ = `bo_momentum_score` `QUA` ở 2× nằm trong dải 99% [7 ; 26]/100 (mục 19.8–19.9) | NULL, 2× | 100 | như vế trái | chỉ là kiểm khớp Tầng 1, KHÔNG phải chứng cứ riêng (R = 100: nếu thật 5% → sai-trượt 0,15%; nếu thật 10% vẫn qua 80% — lực yếu, khai thẳng) |

> **Hàng PT, vế G (BƯỚC 294, 21/11/2026):** người dùng quyết phương án 2 của mục 19.5, nguyên văn *"làm theo đề xuất của bạn đi, phương án nào tốt nhất thì làm"* (mục 19.8). Vế "G `QUA` ở 2× ≥ 85/100" được thay bằng G′ và dải 99% ở trên; dải tính từ ΔIC_true(G′) đo ở dòng hạt 1 (mục 19.9, `docs/thi-truong-gia-g-phay.json`). Vế NULL "≤ 12/100", R = 100 và mọi hàng khác của bảng KHÔNG đổi.

**Báo cáo, không phán:** đường cong 0,5× · 1× (tỷ lệ bắt G, tìm ra, nâng cấp); với 1×, tỷ lệ bắt G phải nằm trong dải 99% quanh 80% = [299 ; 340]/400 (khớp hiệu chuẩn; ra ngoài thì máy đo hiệu chuẩn có vấn đề → kết cục "không đọc được"); mức độ bảo thủ của B1 (nếu < 2,5% thì nói vòng thiếu nhạy); ΔIC thực hiện sau nâng cấp ở NULL.

**Kết cục (khai trước, cùng kiểu các ĐO khác):**
- **ĐẠT** — mọi tiêu chí trên đạt. T6 được ghi *ĐÃ chứng minh*, kèm giới hạn mục 11.
- **TRƯỢT ở tiêu chí X** — vòng có lỗi hoặc thiếu lực ở đúng bộ phận X (A: bộ đề xuất; B: xác nhận; C: nâng cấp; P: ống dẫn). Ghi nguyên văn. KHÔNG hạ ngưỡng, KHÔNG đổi bộ sinh cho đẹp; sửa bộ phận sai rồi chạy lại trên **dòng hạt mới** (bất biến 7).
- **KHÔNG ĐỌC ĐƯỢC** — máy đo hỏng: oracle ở NULL ngoài hai lần sai số Monte Carlo; ΔIC_true của G ngoài ±10% mục tiêu; tái lập hạt không bằng bit; bộ sinh không qua `validate_ohlcv` mức OK. Sửa máy, chạy lại cả bảng.

Số thị trường (R) và dòng hạt được CỐ ĐỊNH ở đây vì lý do kép: đủ để tách nhị thức nêu trên, và chạy được (mục 9). R KHÔNG được tăng sau khi nhìn kết quả "trượt sát ngưỡng" (đó là cách chọn cực đại, bất biến 7).

Dòng hạt (mục 4.8, chép nguyên văn):

| `luong` | Việc | Số thị trường (R) |
|---|---|---|
| 1 | hiệu chuẩn `κ` và MDE₈₀ | theo lưới của Lát 2 |
| 2 | lượt chính, có lợi thế (0,5× · 1× · 2×), Tầng 1 | 400 mỗi mức |
| 3 | lượt chính, NULL, Tầng 1 | 1.000 |
| 4 | Tầng 2 (NULL và 2×) | 100 mỗi loại |
| 5 | chẩn đoán SAU khi đã nhìn kết quả | tuỳ |

### Cách đọc từng tiêu chí (khai trước; quyết định của leader (b) · (c) · (d) · (e) · (f), trừ chỗ có nhãn khác)
Hai thủ tục trên CÙNG dữ liệu của mỗi thị trường (mục 6, *Định nghĩa*): (i) **bộ ba** G · Z · H = `mono_volume_score` · `doi_cho_trend_sr` · `bo_volume_score` khai ở ba tháng liên tiếp của `thi_truong_gia.dong_thoi_gian`, K = 3, qua `cham_xac_nhan.cham` (hạt hoán vị là mặc định thật `cham_xac_nhan.HAT_RNG`, 2.000 hoán vị) — đúng sổ ứng viên của `hieu_chuan_thi_truong_gia.so_ung_vien_bo_ba`; (ii) **chuỗi** `vong_hoc_gia.chay_vong` (bộ đề xuất cơ sở → khai mỗi tháng một → xác nhận → nâng cấp một đời → kiểm tiến-về-trước). Oracle (`thi_truong_gia.tinh_su_that`) chỉ đọc SAU khi cả hai đã xong (gác G4). Mọi số đếm dưới đây là *số thị trường*, tính trong dụng cụ bằng `tong_hop`, đọc từ `docs/thi-truong-gia-ket-qua.json`. **Định nghĩa của A · A0 · C2 · C3 · P4 dưới đây là quyết định (f) của leader (23/11/2026)**: cách đọc chữ của mục 6 thành phép đếm cụ thể, không đổi ngưỡng.
- **Đ1 — báo động.** Ứng viên có `p` < ngưỡng `cham_xac_nhan.cham` trả về (= 0,05/K, K = 3), trạng thái `QUA` hay `THUA` (mục 6, *Định nghĩa*).
- **Đ2 — A (tìm ra, 2×, R = 400, ≥ 320).** Số thị trường mà spec có ΔIC_true lớn nhất trong 11 spec của họ F theo oracle của chính thị trường ấy (hoà thì theo thứ tự tên) nằm trong các spec chuỗi ĐÃ KHAI. **A0 (NULL, R = 1.000, ≤ 317):** số thị trường mà `mono_volume_score` nằm trong các spec chuỗi đã khai.
- **Đ3 — B1 (NULL, ≤ 75):** số thị trường mà bộ ba có ≥ 1 báo động (G, Z hoặc H). **B2 (2×, ≥ 360):** G `QUA`. **B3 (2×, ≤ 20):** Z báo động. **B4 (0,5× · 1× · 2×, tất cả 1.200 thị trường, = 0):** H `QUA`.
- **Đ4 — C1 (0 vi phạm; MỌI thị trường của cả bốn ô Tầng 1 và hai ô Tầng 2).** Hàm `kiem_c1` kiểm bất biến 5.4 khoản 1–4 trên chuỗi: (1) mọi nâng cấp ứng với một lần đọc `QUA`, và `QUA` thì có phiên bản mới; (2) spec của phiên bản mới BẰNG spec đã khai; (3) hiệu lực từ phiên SAU phiên đọc và phiên đọc khớp lần đọc; (4) từ phiên hiệu lực `score` = `int` của tổ hợp tuyến tính thành phần (cộng bằng `math.fsum`; một ô nằm đúng trên biên nguyên được lệch 1 đơn vị, mục 15 khoản 9), trước đó giữ nguyên. **C2:** các thị trường 2× (dòng 2) có nâng cấp và cửa sổ tiến-về-trước đủ (`du_cua_so`); ΔIC thực hiện = `tien_ve_truoc.delta_ic`; KTC bootstrap qua thị trường, 5000 lần, hạt 0, `numpy.random.default_rng(0)`, cận dưới = phân vị 2,5% của trung bình; đạt khi cận dưới > 0 (không đủ 2 thị trường thì TRƯỢT). **C3 (NULL, ≤ 50):** số thị trường mà chuỗi nâng cấp (chuỗi dừng sau lần nâng đầu nên ≥ 1 `QUA` ⇔ có nâng cấp).
- **Đ5 — Tầng 2, ống dẫn.** **P1:** `thi_truong_gia_tang2.kiem_p1` trên dòng của từng thị trường: 0 vi phạm (riêng dòng `data_quality` ≠ OK là điều kiện KHÔNG ĐỌC ĐƯỢC, *Đ9*). **P2:** `chay_that_va_phat_lai` trên CẢ 60 mã × 605 phiên của MỖI thị trường (đường thật `run_session` chấm lại bằng `_analyze`, so từng ô `san_dau.COT_TUONG_DUONG`, và điểm đã ghi): 0 ô khác và 0 điểm lệch trên 200 thị trường (**quyết định (b) của leader, 23/11/2026**: P2 chạy trên cả 200 thị trường, đúng chữ của tiêu chí; không đổi đặc tả). **P3 (2×, R = 100, ≥ 90):** IC (tương quan hạng gộp) của `volume_score` với nhãn > 0. **P4:** các test `test_G1_` … `test_G5_` (`pytest -k`, danh sách file ở `chay_p4`) xanh, chạy MỘT lần ngay trước dòng hạt 4, mã thoát 0.
- **Đ6 — PT (quyết định (e) của leader).** (a) Số thị trường NULL (dòng 4) mà bộ ba Tầng 2 có ≥ 1 báo động ≤ 12/100 (cả ba ứng viên G′ · Z · H đều có ΔIC_true = 0 ở NULL, mục 19.4 điều 1, nên báo động của bất kỳ ứng viên nào ở NULL là báo động giả). (b) Số thị trường 2× mà G′ `QUA` nằm trong [7 ; 26]/100 (đọc từ `docs/thi-truong-gia-g-phay.json`: `dai_thap`, `dai_cao`).

**Đ7 — Bộ ba của Tầng 2 (K = 3): quyết định (e) của leader, 22–23/11/2026, KHÔNG phải quyết định của người dùng.** G′ = `bo_momentum_score` (đã chốt, mục 19.8 khoản 1); Z = `doi_cho_trend_sr` và H = `bo_volume_score` — đúng tên trong mã (`thi_truong_gia.spec_z`, `ho_spec_f`), khai ở ba tháng liên tiếp của `thi_truong_gia_tang2.dong_thoi_gian_2` (ngày 2101-07-01 · 2101-08-01 · 2101-09-01 ở BƯỚC 293). PT phán CHỈ G′ ở 2× (hàng PT, vế G) và báo động ở NULL (*Đ6*). Z và H ở Tầng 2 ở 2× **chỉ BÁO CÁO, KHÔNG PHÁN**: mục 19.4 điều 4–5 đo rằng ý nghĩa Tầng 1 của chúng không còn ở Tầng 2 (Z = −0,0635 · H = −0,0215 ở 2×), nên không ngưỡng nào của Tầng 1 (B3 · B4) được đặt lên chúng.

- **Đ8 — báo cáo, không phán (mục 6).** Đường cong 0,5× · 1× · 2× (G `QUA`, tìm ra, nâng cấp); tỷ lệ báo động B1 (dưới 2,5% thì nói vòng thiếu nhạy); ΔIC thực hiện sau nâng cấp ở NULL; Z · H ở 2× Tầng 2; cả mọi dòng dữ liệu thô.
- **Đ9 — KHÔNG ĐỌC ĐƯỢC (máy đo hỏng).** Kết cục thắng TRƯỢT khi bất kỳ điều nào dưới đây xảy ra (các số lấy từ bản ghi dòng 1 và dụng cụ, không gõ tay):
  1. **Oracle ở NULL ngoài tiêu chí tỷ lệ — NGƯỜI DÙNG ĐÃ DUYỆT 23/11/2026, nguyên văn *"đồng ý"*** (quyết định (a); câu hỏi nguyên văn ở mục *Gốc và quyết định*). Gốc: mục 15 khoản 8 của `docs/thiet-ke-c4-thi-truong-gia.md`: tiêu chí *"mọi |ΔIC_true| < 2 sai số Monte Carlo ở NULL"* đọc theo từng thị trường báo nhầm cỡ 43%, và Lát 5 phải khai lại nó thành tỷ lệ TRƯỚC khi chạy. Phạm vi: MỌI ô (thị trường NULL của dòng 3 × 12 spec), z = ΔIC_true / sai số MC; ba ngưỡng là đúng ba ngưỡng đã khoá ở `tests/test_thi_truong_gia.py::test_oracle_NULL_sai_so_MC_duoc_hieu_chuan` (viết ở BƯỚC 261, trước mọi lượt chạy): **tỷ lệ ô có |z| < 2 ≥ 0,85**, **0,7 < sd(z) < 1,5**, **|trung bình z| < 0,5** (hằng số `MAY_DO_NULL` của dụng cụ). Hai chỗ dụng cụ lệch nhỏ so với test, nêu thẳng: sd(z) tính theo mẫu (`ddof=1`; test dùng `ddof=0`, hệ số √(n/(n−1)) = 1,00004 ở n = 12.000 ô) và hai biên 0,7 · 1,5 đọc là đóng (test: mở); chỉ đổi phán quyết nếu sd rơi sát biên tới cỡ 5 chữ số.
  2. **ΔIC_true của G ngoài ±10% mục tiêu** (mục 6, *KHÔNG ĐỌC ĐƯỢC*): **quyết định (d) của leader, 23/11/2026** — đọc GỘP: trung bình của ΔIC_true(G) trên 400 thị trường của một mức, so với `muc_tieu_delta_ic` của file hiệu chuẩn; ngoài khi |trung bình − mục tiêu| / mục tiêu > 10% (`DUNG_SAI_MUC`): 0,5× 0.0378 · 1× 0.0756 · 2× 0.1513 (một oracle một thị trường có sai số cỡ 14%, nên một thị trường không tự nó nói gì). Ở NULL: |trung bình| < 2 sai số chuẩn của trung bình trên các thị trường của dòng 3.
  3. **Tái lập hạt không bằng bit:** sau khi chạy xong mỗi ô, dụng cụ sinh LẠI thị trường đầu tiên của ô và so băm SHA-256 (Tầng 1: dòng quyết định VÀ ma trận giá, vì `κ` chỉ đổi giá; Tầng 2: khung OHLCV) với băm đã ghi lúc chạy; lệch ở một ô là KHÔNG ĐỌC ĐƯỢC.
  4. **Bộ sinh Tầng 2 không qua `validate_ohlcv` mức OK:** bất kỳ dòng `data_quality` ≠ OK ở 200 thị trường Tầng 2. (Tầng 1 không có khung OHLC, mục 15 khoản 10.)
  5. **Bắt G ở 1× ngoài dải 99% quanh 80%: [299 ; 340]/400 (quyết định (c) của leader, 23/11/2026)** (`kiem_1x_trong_dai_99` của bản ghi hiệu chuẩn). Mục 6 xếp câu này ở *Báo cáo, không phán* nhưng nối nó với *"máy đo hiệu chuẩn có vấn đề → kết cục không đọc được"*; ĐO này đọc vế sau (số 1× là kiểm máy, không phải tiêu chí).

### Số tham chiếu (dòng 1; đọc từ bản ghi, không gõ tay)
- `docs/thi-truong-gia-hieu-chuan.json`, commit `939a6a114225cab8d50f9ad4e2575af11de4571b` (BƯỚC 289): MDE₈₀ ΔIC_true = 0.0756; κ và mục tiêu ΔIC_true(G) của từng mức:
  - 0.5× MDE₈₀: κ = 0.009599, mục tiêu 0.0378; mẫu kiểm 0.0358 ± 0.0012
  - 1× MDE₈₀: κ = 0.019816, mục tiêu 0.0756; mẫu kiểm 0.0733 ± 0.0011
  - 2× MDE₈₀: κ = 0.044587, mục tiêu 0.1513; mẫu kiểm 0.1474 ± 0.0011
  - 1×: bắt G 316/400 ở dòng 1, dải 99% quanh 80% là [299 ; 340].
- `docs/thi-truong-gia-g-phay.json`, commit `f0e72e6f77359097733eb87688946ae75410b31e` (BƯỚC 294): G′ = `bo_momentum_score`, ΔIC_true ở 2× = +0.0331 ± 0.0029; P(`QUA`) = 0.1600; dải 99% của 100 thị trường [7 ; 26].

### Lệnh chạy (BƯỚC 296) và cửa
Dòng hạt 2, 3, 4 MỞ ĐÚNG MỘT LẦN, chỉ bằng các lệnh dưới đây, ở thư mục gốc repo, trên cây làm việc bằng `origin/main`. Chỉ số thị trường của mỗi ô liền nhau (mỗi thị trường dùng đúng một hạt `[dòng, chỉ số]`; các ô không dùng chung chỉ số):

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --luong 2 --so-tien-trinh 12
```
dòng 2 · Tầng 1: ô 0.5x (mức 0.5× MDE80) chỉ số 1001–1400; ô 1x (mức 1× MDE80) chỉ số 2001–2400; ô 2x (mức 2× MDE80) chỉ số 3001–3400

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --luong 3 --so-tien-trinh 12
```
dòng 3 · Tầng 1: ô NULL (mức 0× MDE80) chỉ số 1–1000

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --luong 4 --so-tien-trinh 12
```
dòng 4 · Tầng 2: ô NULL (mức 0× MDE80) chỉ số 1–100; ô 2x (mức 2× MDE80) chỉ số 1001–1100

Rồi đọc kết cục (không sinh thị trường nào): 

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --ket-cuc
```

Bản ghi: `docs/thi-truong-gia-ket-qua.json`, ghi bằng `va_an_toan.ghi` từng đợt 25 thị trường (trạng thái `DANG CHAY`, đổi thành `XONG` khi hết ô). Một dòng hạt đã `XONG` thì không chạy lại; đang dở thì chỉ chạy tiếp bằng `--tiep-tuc`: mỗi thị trường là hàm THUẦN của `(dòng hạt, chỉ số)` nên chạy tiếp không chọn lại gì. Số tiến trình KHÔNG đổi kết quả (có test). Kết cục ghi vào STATE nguyên văn, kể cả TRƯỢT; không hạ ngưỡng, không đổi bộ sinh cho đẹp (mục 6).

**Cửa (`kiem_cong`) — dòng 2 · 3 · 4 chỉ chạy khi TẤT CẢ đúng, đọc bằng git lúc chạy; thiếu một điều thì không sinh thị trường nào, mã thoát 3, in HẾT các điều thiếu:**
1. `git fetch origin main` thành công (không kiểm được = không chạy).
2. `docs/TIEU-CHI-DOC-TRUOC.md` ở `origin/main` CÓ mục `## ĐO 37 —`.
3. Thân ĐO 37 ở `origin/main` NÊU nguyên văn phần lệnh cố định (`tools/chay_chinh_thuc_thi_truong_gia.py --luong N`) và dòng kế hoạch của chính dòng hạt N (hai khối mã/dòng ở trên).
4. Thân ĐO 37 ở cây làm việc BẰNG thân ở `origin/main` (không ai sửa tiêu chí sau khi ký), và mọi file của `FILE_GHIM` (dụng cụ này, `thi_truong_gia.py`, `thi_truong_gia_tang2.py`, `vong_hoc_gia.py`, `cham_bong.py`, `cham_xac_nhan.py`, ba dụng cụ nó nhập và hai bản ghi dòng 1) ở cây làm việc BẰNG `origin/main`.
5. `origin/main` là tổ tiên của `HEAD`.
6. Dòng hạt ấy chưa `XONG` trong `docs/thi-truong-gia-ket-qua.json`.
Dòng hạt 5 không bao giờ mở ở dụng cụ này; dòng 1 chỉ mở ở các dụng cụ của Lát 2–4; dòng 2 · 3 · 4 vẫn bị chặn ở MỌI dụng cụ khác (`kiem_luong` của chúng không đổi, có test). Dòng 9001 là dòng thử của dụng cụ (kích thước nhỏ, ghi ra file người gọi chỉ định, không bao giờ ra file chính thức).

### Chi phí — ƯỚC LƯỢNG (đo ở dòng thử 9001; không phải kết quả của T6)
- **Tầng 1, MỘT thị trường, một tiến trình.** Lệnh `./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --luong 9001 --tang 1 --so-moi-o 1 --so-tien-trinh 1 --ra <file>` (dòng thử; một thị trường ở mỗi ô 0,5× · 1× · 2× · NULL, cả hai thủ tục và oracle): 17,8 s tường cho 4 thị trường; mỗi thị trường: sinh 0,2 s · bộ ba (K = 3) 0,9 s · chuỗi 1,6 s · oracle 1,6 s (trung bình 4,25 s tính từng giai đoạn).
- **Tầng 1, 12 tiến trình.** `... --luong 9001 --tang 1 --so-moi-o 36 --so-tien-trinh 12 --ra <file>`: 144 thị trường trong 83,5 s tường = 0,58 s mỗi thị trường → 2.200 thị trường (1.200 ở dòng 2 + 1.000 ở dòng 3) ≈ 1276 s ≈ 21 phút (ƯỚC LƯỢNG; mỗi thị trường tính cả hai thủ tục và oracle).
- **Tầng 2, 12 tiến trình, 12 thị trường (6 NULL + 6 ở 2×).** `... --luong 9001 --tang 2 --so-moi-o 6 --so-tien-trinh 12 --ra <file>`: 1390 s tường. Mỗi thị trường (một tiến trình, tính từng giai đoạn): chấm 60 mã × 605 phiên bằng `_analyze` THẬT 600 s (581–616) · bộ ba 3,5 s · chuỗi 5,4 s · **P2 (đường thật `run_session` chấm lại, rồi phát lại) 747 s** (735–762). 200 thị trường ≈ 200/12 × 1390 s ≈ 23167 s ≈ 6,4 giờ (ƯỚC LƯỢNG): ≈ 2,8 giờ cho chấm điểm + bộ ba + chuỗi (cùng cỡ 2,6 giờ của mục 19.7 trong đặc tả, hơn 8%) và ≈ 3,5 giờ cho P2 (mục 19.7 không tính P2).
- **Tổng ƯỚC LƯỢNG ≈ 6,8 giờ** (Tầng 1 ≈ 0,35 giờ + Tầng 2 ≈ 6,4 giờ; không gồm P4 — vài phút — và `--ket-cuc`). Bỏ P2 khỏi Tầng 2 thì ≈ 3,2 giờ. Máy 8 lõi vật lý / 16 lõi logic, Python 3.13; các lượt đo chạy lúc một phiên khác chạy cổng kiểm CÙNG MÁY nên số có thể thiên cao; đây là ước lượng, không phải kết quả của T6, và KHÔNG phải điều kiện của ĐO.

### Điều đã thấy trước khi ký (khai thẳng)
- **Dòng thử 9001** đã chạy qua cả đường ống Tầng 1 và Tầng 2 của dụng cụ này (BƯỚC 295, chỉ để thử máy và đo chi phí; bản ghi nằm ngoài repo). Không dòng hạt chính thức nào được sinh.
- **Một ngoại lệ đã biết (mục 15 khoản 12):** ở Lát 1 MỘT lượt thăm dò chạy dòng 2 chỉ số 1 và dòng 5 chỉ số 1…30 CHỈ ở mức oracle. Kế hoạch tránh chúng: dòng 2 không dùng chỉ số 1 (các ô bắt đầu từ 1001, 2001, 3001) và dòng 5 không được mở. Dòng 3 · 4 không có thăm dò nào đã biết.
- **Số của dòng 1 đã thấy** (BƯỚC 289, 294): bản ghi hiệu chuẩn (kể cả NULL smoke ở dòng 1) và `docs/thi-truong-gia-g-phay.json`. Dải PT [7 ; 26] và các mục tiêu ΔIC_true nằm ở đây là ĐÃ thấy; không số nào của dòng 2 · 3 · 4 đã thấy.

### Sổ tay NotebookLM và `CLAUDE.md` (BƯỚC 295)
- **Câu hỏi thật** (mục BƯỚC 295 của `docs/soat-notebooklm.json`, `cau_hoi` nguyên văn): có chỗ nào của tài liệu mâu thuẫn với việc ký bảng này, với luật dòng hạt (bất biến 7), với bộ ba Tầng 2 và hàng PT, với cách đọc máy đo theo tỷ lệ, hoặc nói Cloud · Actions còn dùng Silver. Nguồn được làm tươi TRƯỚC khi hỏi (`do-tuoi` 25/25). Sổ tay trả *không có chỗ nào mâu thuẫn* và trích mục 8 Lát 5, mục 4.8, mục 15 khoản 8 và 12, mục 19.3–19.9 của đặc tả cùng BƯỚC 286 và bản ghi Q3 cũ của `CLAUDE.md`. Mọi trích dẫn và câu âm đã được tự kiểm lại bằng lệnh (xem `docs/STATE.md` BƯỚC 295); phát hiện còn sót ngoài sổ tay: một câu *"Cloud chạy hạng silver"* ở `docs/QUYET-DINH-CHO.md` (bản ghi Q3, 09/10/2026) chưa có dấu hết đúng; đã đánh dấu.
- **(g) `CLAUDE.md`, mục *Bất đối xứng local / CI* (quyết định (g) của leader, 23/11/2026):** ba hàng Máy local · Streamlit Cloud · GitHub Actions không còn nói Silver là sự thật hiện tại; số cũ giữ lại nhưng đánh dấu 🔴. Giá ngày của Cloud và Actions đọc từ `nguon_gia_cong_khai` (BƯỚC 267), không từ `vnstock`. Ở commit riêng của BƯỚC 295 (`f8f9076`).

### Điều ĐO này KHÔNG làm
Không chạy dòng 2 · 3 · 4 và không đọc kết cục; không đổi mục 6 (chỉ chép), κ, MDE₈₀, bộ sinh, vòng học hay bộ ba của Tầng 1; không nối `nang_cap` vào đường thật (mục 5.5); không nói gì về thị trường thật (mục 11).

### Lượt chạy (BƯỚC 296)
MỘT lần cho mỗi dòng hạt, bằng ĐÚNG các lệnh ở trên, trên cây làm việc bằng `origin/main` sau khi PR của BƯỚC 295 đã merge. Kết cục ghi vào `docs/STATE.md` và `docs/LO-TRINH.md` (hàng C4 / T6: ĐÃ hay CHƯA chứng minh theo kết cục; mục 8 Lát 5 (c)), không viết lại tiêu chí.

## ĐO 38 — T6 / C4, SỬA SAU ĐO 37 (TRƯỢT Ở A0 VÀ PT): KÝ BẢNG TIÊU CHÍ MỚI (A0 theo mức ngẫu nhiên đo ở dòng 1 · dải PT đo ở chính G′ ở Tầng 2 · NULL có nhớ M1 · độ chuẩn z′ M2) TRƯỚC KHI lượt chạy chính thức tồn tại; dòng hạt 6 · 7 · 8 · 9 chỉ mở qua `tools/chay_chinh_thuc_thi_truong_gia.py --do 38` (khai 26/11/2026)


> **Khai 26/11/2026, TRƯỚC mọi lượt chạy của dòng hạt 6, 7, 8, 9, ở một commit RIÊNG (BƯỚC 303; lượt chạy chính thức là BƯỚC 304).** Không một thị trường nào của dòng 6 · 7 · 8 · 9 được sinh, chạy hay đọc ở BƯỚC 303: dụng cụ chạy chính thức chỉ mở chúng khi ĐO này đã có ở `origin/main` và nêu nguyên văn lệnh, dòng kế hoạch và MỘT câu số đã ký khớp bản ghi hiệu chuẩn (mục *Cửa*), và test của BƯỚC 303 (`tests/test_chay_chinh_thuc_do38.py`) bọc các hàm sinh của bộ sinh để NỔ nếu một test của file ấy chạm dòng 6…10, đồng thời quét AST mọi file nguồn và file test tìm lời gọi bộ sinh với dòng hạt viết trần 6…10. ĐO này giữ nguyên bảng ĐO 37 trừ hai hàng đổi (A0 · PT) và hai hàng thêm (M1 · M2). ĐO 37 KHÔNG bị sửa một chữ (nó đã chạy: TRƯỢT ở A0 và PT, `docs/STATE.md` BƯỚC 296).


**Đã tra trùng:** BƯỚC 295 · BƯỚC 296 · BƯỚC 299 · BƯỚC 300 — bảng mục 6 do ĐO 37 ký (BƯỚC 295) và chạy một lần (BƯỚC 296: TRƯỢT ở A0 = 421/1.000 và PT = 41/100); BƯỚC 299 đặt ba nhãn cho con số một ĐO (áp từ ĐO này); BƯỚC 300 viết bộ đề xuất chuẩn hoá (L1) và khai trước đặc tả mục 21. Kiểm bằng lệnh (26/11/2026): `git log --oneline -S"## ĐO 38" -- docs/TIEU-CHI-DOC-TRUOC.md` rỗng (chưa từng có ĐO 38 ở lượt nào); `kiem_luong` của sáu dụng cụ khác chặn dòng 6 · 7 · 8 · 9 · 10 (có test ở `tests/test_chay_chinh_thuc_do38.py`), nên chưa lượt chạy nào sinh được dòng 6…10.


**Dụng cụ:** `tools/chay_chinh_thuc_thi_truong_gia.py` (nay phục vụ hai ĐO: `DO_37` mặc định và `DO_38`; chạy dòng hạt 6 · 7 · 8 · 9 và đọc kết cục), test `tests/test_chay_chinh_thuc_thi_truong_gia.py` (ĐO 37, chạy không đổi) và `tests/test_chay_chinh_thuc_do38.py` (ĐO 38); bản ghi hiệu chuẩn mà nó ĐỌC (không gõ số nào): `docs/thi-truong-gia-hieu-chuan-do38.json` (BƯỚC 301; bốn lượt `kd` · `a0` · `t1` · `pt` chạy ở git `b9779b55f0`) và `docs/thi-truong-gia-hieu-chuan.json` (dòng 1, κ và MDE₈₀ của Lát 2). `docs/thi-truong-gia-g-phay.json` KHÔNG còn được đọc: dải PT của ĐO 38 là bản ghi `pt` của BƯỚC 301.


### Câu hỏi
Tiêu chí v1.0 T6 (`docs/LO-TRINH.md`): *"Vòng học đã chứng minh trên thị trường giả có lợi thế cài sẵn: nó tìm ra, xác nhận và nâng cấp đúng."* ĐO 37 trượt ở hai tiêu chí; ĐO 38 KÝ, trước khi chạy, bảng đã sửa (đổi đúng bộ phận sai, thêm phép đo mà ĐO 37 chưa có) để một lượt chạy duy nhất (BƯỚC 304) được đọc bằng đúng bảng ấy, không bằng bảng viết sau khi thấy số (bất biến 7). ĐO này KHÔNG chạy gì.


### Gốc và quyết định
- **Người dùng, 07/11/2026 (Q6):** *"Như bản nháp (Recommended)"* — các ngưỡng và số thị trường R của mục 6 đúng như bản nháp (nay áp cho các hàng giữ nguyên).
- **Người dùng, 23/11/2026 (quyết định (a) của ĐO 37) — máy đo ở NULL đọc theo tỷ lệ:** câu hỏi *"BƯỚC 295: đồng ý đọc gộp phép kiểm máy đo ở thị trường NULL không? Ngưỡng: ít nhất 85% số ô trong 2 lần sai số, độ lệch chuẩn z trong 0,7–1,5, trị tuyệt đối trung bình z dưới 0,5."*; trả lời *"đồng ý"*. Giữ nguyên ở khoản 1 của Đ9.
- **Người dùng, 25/11/2026 — hướng sửa và bốn câu của đặc tả:** *"ok tiếp tục làm theo đề xuất của bạn"* (bộ đề xuất chuẩn hoá · dải PT đo ở chính G′ · ký tiêu chí mới chạy lại cả bảng trên dòng hạt mới, gộp NULL có nhớ) và *"duyệt cả 4"* (A0 theo phương án (B): mức ngẫu nhiên đo ở dòng hiệu chuẩn · PT vẫn PHÁN, sd z NULL Tầng 2 chỉ Báo kèm · M1 PHÁN ở ≤ 50/1.000 · P2 chạy trên cả 200 thị trường của dòng 8). Đặc tả: `docs/thiet-ke-c4-thi-truong-gia.md` mục 21 (khai trước ở BƯỚC 300, 301).
- **Người dùng, 26/11/2026 — M2:** câu hỏi *"ĐO 38 (chạy lại C4): tiêu chí M1 bạn duyệt hôm qua là 'thị trường nhiễu có nhớ: ≤ 50/1.000 thị trường xác nhận nhầm'. Chạy thử 200 thị trường cho thấy nó đậu quá dễ (1/200), vì các ứng viên nằm xa ranh giới nên phép thử gần như không kiểm gì. Thêm phép đo độ chuẩn của bước xác nhận ngay tại ranh giới (độ lệch chuẩn của z′; chạy thử 1,08–1,17, lý tưởng là 1) thì sao?"*; trả lời *"Giữ M1 + phán thêm z′ (Recommended)"*, với nội dung lựa chọn *"Giữ M1 như đã duyệt; thêm M2 PHÁN: độ lệch chuẩn z′ gộp nằm trong [0,8 ; 1,25] (khoảng có sẵn trong đặc tả, không chọn theo số chạy thử); tỷ lệ đuôi z′ chỉ Báo kèm."* Mục 21.7 của đặc tả.
- **Người dùng, 21/11/2026 (hàng PT, vế G, ở ĐO 37):** *"làm theo đề xuất của bạn đi, phương án nào tốt nhất thì làm"* chọn G′ = `bo_momentum_score` ở Tầng 2. Chọn G′ GIỮ NGUYÊN; chỉ cách đặt dải thay (hàng PT dưới đây).
- **Quyết định của leader, KHÔNG phải của người dùng (22–23/11/2026, ĐO 37), sáu điều (b)–(g), GIỮ NGUYÊN:** (b) P2 của Tầng 2 chạy trên CẢ 200 thị trường, đúng chữ của tiêu chí (*Đ5*); (c) bắt G ở 1× ngoài [299 ; 340]/400 là KHÔNG ĐỌC ĐƯỢC (*Đ9 khoản 5*); (d) "ΔIC_true(G) ±10%" đọc GỘP theo mức (*Đ9 khoản 2*); (e) bộ ba Tầng 2 G′ · Z · H, Z và H chỉ báo cáo, PT đếm báo động của BẤT KỲ ứng viên nào trong ba (*Đ6*, *Đ7*); (f) định nghĩa của A · A0 · C2 · C3 · P4 (*Đ2*, *Đ4*, *Đ5*); (g) ba hàng Máy local · Streamlit Cloud · GitHub Actions của `CLAUDE.md`.
- **Quyết định của leader, KHÔNG phải của người dùng (26/11/2026), chi tiết thi hành mà ĐO này viết ra:** (h) số của ĐO = 38 cho bản sửa C4 (ý 3A mang ba nhãn ở BƯỚC 299 không mang số ĐO; ĐO 39 dành cho Dow phần 2); (i) **định nghĩa của z′ và cách gộp của M2** (*Đ10*): σ_hoán-vị là độ lệch chuẩn của chính 2.000 giá trị hoán vị mã mà phép so cặp dùng để tính z; gộp bằng `ddof=1`; cặp σ = 0 hay chưa phán bị loại và đếm (quá 1% của 3.000 cặp thì M2 KHÔNG ĐỌC ĐƯỢC); (j) tái lập hạt bằng bit áp cả cho ô NULL-M của dòng 9; (k) lệnh của ĐO 38 mang `--do 38` (xem *Lệnh chạy*) để lệnh `--luong 6` của ĐO 37 vẫn là lỗi đối số.


### Bảng đã ký (bảng mục 6 của ĐO 37, giữ nguyên chữ và số trừ A0 và PT; thêm M1 và M2)

**Định nghĩa.** *Báo động* = một ứng viên có `p < 0,05 / K` (QUA hoặc THUA). *Tìm ra* = spec đứng đầu họ F theo oracle nằm trong 3 spec bộ đề xuất đã khai. Mỗi thị trường chạy HAI thủ tục trên CÙNG dữ liệu: (i) **bộ ba** G · Z · H khai tay ở ba tháng liên tiếp, K = 3 (đo nhóm B); (ii) **chuỗi** bộ đề xuất → xác nhận → nâng cấp (đo nhóm A, C).


| # | Tiêu chí | Thị trường | R | Ngưỡng ĐẠT | Vì sao ngưỡng ấy (nhị thức) |
|---|---|---|---|---|---|

| **A** | **Tìm ra** — spec tốt nhất theo oracle nằm trong ba spec được khai | 2× | 400 | ≥ 320 (80%) | nếu tỷ lệ thật 85% → qua 99,7%; nếu 75% → qua 1,1% |
| **A0** | đối chứng *chance*: spec G được bộ đề xuất khai ở NULL không quá mức ngẫu nhiên | NULL | 1.000 | ≤ 307 (30,7%) | mức ngẫu nhiên là p̂ = 5.263/20.000 = 0,2631 (SE 0,0031) của bộ đề xuất CHUẨN HOÁ ở thị trường NULL của dòng 1 (không còn là 3/11); 307 là phân vị 99,9% của nhị thức(1.000 ; p̂); quá ngưỡng → lỗi bộ sinh hoặc bộ đề xuất rò, không phải "tìm ra" |
| **B1** | **Im khi không có gì** — thị trường có ≥ 1 báo động ở bộ ba | NULL | 1.000 | ≤ 75 (7,5%) | danh nghĩa 5%: nếu đúng 5% → sai-trượt 0,03%; nếu thật 10% → qua 0,4% |
| **B2** | **Bắt cái có** — ứng viên G của bộ ba bị `QUA` | 2× | 400 | ≥ 360 (90%) | nếu thật 95% → qua ≈ 100%; 90% → 54%; 85% → 0,2% |
| **B3** | **Chọn lọc** — ứng viên Z (ΔIC_true = 0) bị báo động | 2× | 400 | ≤ 20 (5%) | mức danh nghĩa mỗi ứng viên 1,67%; 20/400 là 3 lần mức ấy |
| **B4** | **Không khen cái hại** — ứng viên H của bộ ba bị `QUA` | 0,5× · 1× · 2× | tất cả | **0** | bất biến, không phải tỷ lệ: H có ΔIC_true < 0 nên `QUA` (Δ > 0) chỉ xảy ra nếu dấu bị đảo hoặc nhãn rò; ở NULL một `QUA` của H là báo động giả, đã tính ở B1 |
| **C1** | **Nâng cấp đúng luật** — mọi bất biến 5.4 khoản 1–4 | mọi thị trường, cả hai tầng | tất cả | **0 vi phạm** | tất định; một vi phạm là lỗi mã |
| **C2** | **Nâng cấp có ích** — ΔIC thực hiện của phiên bản mới so với bản cũ trên `F` = 126 phiên tiến-về-trước, trung bình qua các thị trường có nâng cấp | 2× | mọi thị trường có nâng cấp | cận dưới KTC 95% (bootstrap qua thị trường, 5000 lần, hạt 0) > 0 | lợi thế thật dương → phải thấy dương |
| **C3** | **Không nâng cấp ma** — thị trường có ≥ 1 `QUA` | NULL | 1.000 | ≤ 50 (5%) | danh nghĩa một phía ≈ 2,5%; nếu đúng → sai-trượt ≈ 0; nếu thật 5% → qua 54% |
| **P** | **Tầng 2: ống dẫn** — (P1) dòng quyết định do `_analyze` thật sinh đúng khuôn và `data_quality` = OK; (P2) phép thử tương đương của 4.9 bằng nhau từng cột; (P3) IC của thành phần mang với nhãn > 0 (lợi thế *đã đi qua* agent thật); (P4) gác G1–G5 xanh | NULL và 2× | 100 mỗi loại | P1, P2, P4: 0 vi phạm. P3: thấy ở ≥ 90/100 thị trường 2× | P1, P2, P4 tất định; P3 là tỷ lệ, 90% chọn thấp hơn B2 vì chuỗi qua agent thật nhiễu hơn (ước lượng, chưa đo) |
| **PT** | **Tầng 2: nhất quán tỷ lệ** — báo động ở NULL ≤ 12/100; G′ = `bo_momentum_score` `QUA` ở 2× nằm trong dải 99% [31 ; 62]/100 (đo ở CHÍNH G′, CHÍNH Tầng 2, dòng 1: k = 92/200, Beta-nhị thức) | NULL, 2× | 100 | như vế trái | phép kiểm LẶP LẠI và hiệu chuẩn p-value của bước xác nhận ở Tầng 2; KHÔNG còn là phép "Tầng 1 dự đoán đúng Tầng 2" của ĐO 37 (phần ấy chuyển sang bảng 2×2 báo kèm); lực yếu, khai thẳng (mục 21.3 của đặc tả) |
| **M1** | **NULL có nhớ — không xác nhận nhầm:** thị trường NULL-M (nhân tố ngành bền) có ≥ 1 ứng viên của bộ ba G · Z · H bị `QUA` mà ΔIC_true ≤ 0 (ΔIC_true là của oracle `tinh_su_that_m` của CHÍNH thị trường ấy) | NULL-M | 1.000 | ≤ 50 (5%) | danh nghĩa một phía ≈ 2,5%: nếu đúng → sai-trượt 2,4e-06; nếu thật 5% → qua 54% (lệnh ở mục *Cách đọc*, Đ10) |
| **M2** | **NULL có nhớ — bước xác nhận đúng độ chuẩn:** độ lệch chuẩn GỘP của z′ = (Δ − ΔIC_true) / σ_hoán-vị trên mọi cặp (thị trường × ứng viên G · Z · H) | NULL-M | 1.000 (3.000 cặp) | trong [0,8 ; 1,25] | khoảng KHAI sẵn ở mục 3 và 8 của đặc tả nháp, KHÔNG chọn theo số của lượt thử; lý tưởng là 1 |


> **Hàng A0 và hàng PT đổi (Đã khai, người dùng 25/11/2026: *"ok tiếp tục làm theo đề xuất của bạn"* và *"duyệt cả 4"*):** ngưỡng của A0 vẫn là phân vị 99,9% của nhị thức(1.000 ; mức ngẫu nhiên); chỉ MỨC NGẪU NHIÊN đổi, từ 3/11 (giả định sai của ĐO 37) sang p̂ đo ở thị trường NULL của dòng 1 (phương án (B)). Vế G′ của PT: dải 99% đo ở chính G′ · Tầng 2 · mức 2× · dòng 1 (k = số thị trường `QUA` theo đúng luật `trang_thai`, p ~ Beta(k + ½ ; n_cal − k + ½), số `QUA` của R = 100 ~ Beta-nhị thức). Vế NULL "≤ 12/100", R = 100 và mọi hàng khác KHÔNG đổi. Hai số ấy được ĐỌC từ bản ghi hiệu chuẩn, không gõ ở dụng cụ (mục *Số tham chiếu* và *Cửa*).

**Báo cáo, không phán:** đường cong 0,5× · 1× (tỷ lệ bắt G, tìm ra, nâng cấp); với 1×, tỷ lệ bắt G phải nằm trong dải 99% quanh 80% = [299 ; 340]/400 (khớp hiệu chuẩn; ra ngoài thì máy đo hiệu chuẩn có vấn đề → kết cục "không đọc được"); mức độ bảo thủ của B1 (nếu < 2,5% thì nói vòng thiếu nhạy); ΔIC thực hiện sau nâng cấp ở NULL.


**Kết cục (khai trước, cùng kiểu các ĐO khác):**
- **ĐẠT** — mọi tiêu chí trên đạt (A · A0 · B1–B4 · C1–C3 · P1–P4 · PT · M1 · M2). T6 được ghi *ĐÃ chứng minh*, kèm giới hạn mục 11.
- **TRƯỢT ở tiêu chí X** — vòng có lỗi hoặc thiếu lực ở đúng bộ phận X (A: bộ đề xuất; B: xác nhận; C: nâng cấp; P: ống dẫn; M: bước xác nhận khi nhiễu có nhớ). Ghi nguyên văn. **KHÔNG hạ ngưỡng, KHÔNG đổi bộ sinh cho đẹp; sửa bộ phận sai rồi chạy lại trên dòng hạt MỚI (bất biến 7)** — lần này cũng vậy: nếu ĐO 38 trượt, bản sửa kế tiếp ký ở một ĐO mới trên dòng hạt chưa từng dùng.
- **KHÔNG ĐỌC ĐƯỢC** — máy đo hỏng (Đ9 và Đ10). Sửa máy, chạy lại cả bảng.


Số thị trường (R) và dòng hạt được CỐ ĐỊNH ở đây vì lý do kép: đủ để tách nhị thức nêu trên, và chạy được. R KHÔNG được tăng sau khi nhìn kết quả "trượt sát ngưỡng" (đó là cách chọn cực đại, bất biến 7). Mỗi phép đọc (p̂ · k · kết cục dòng 6–9) là MỘT LẦN: không đọc lại để chọn.


### Dòng hạt và chỉ số (mục 21.5 của đặc tả; đặc tả nháp mục 5)

| `luong` | Việc | Số thị trường (R) |
|---|---|---|
| 1 | hiệu chuẩn (chỉ dụng cụ hiệu chuẩn của BƯỚC 301; chỉ số ≥ 1.100.001: `kd` 1.400.001–1.409.100 · `a0` 1.100.001–1.120.000 · `pt` 1.200.001–1.200.200 · `t1` 1.300.001–1.301.000) — XONG, không chạy lại | theo bản ghi |
| 6 | lượt chính, có lợi thế (0,5× · 1× · 2×), Tầng 1 | 400 mỗi mức |
| 7 | lượt chính, NULL, Tầng 1 | 1.000 |
| 8 | Tầng 2 (NULL và 2×), P2 trên cả 200 thị trường | 100 mỗi loại |
| 9 | NULL CÓ NHỚ (NULL-M), Tầng 1: M1 và M2 | 1.000 |
| 10 | chẩn đoán SAU khi đã nhìn kết quả: **chặn vĩnh viễn** như dòng 5 | — |
| 9001 | dòng thử của dụng cụ và test (không bao giờ ra file chính thức) | nhỏ |

Dòng 1 dùng cho hiệu chuẩn; dòng 2 · 3 · 4 là dòng của ĐO 37 và 5 là chẩn đoán của nó: KHÔNG dòng nào trong số ấy được dùng ở ĐO 38. Dòng 5 và 10 không bao giờ mở ở dụng cụ chạy chính thức; dòng 1 và 5 và 10 bị chặn ở dụng cụ ấy kể cả khi có giấy phép của dòng khác.


### Cách đọc từng tiêu chí (khai trước; chép từ ĐO 37, đổi dòng 2 · 3 · 4 thành 6 · 7 · 8 và nguồn của A0 · dải PT; thêm Đ10)
Hai thủ tục trên CÙNG dữ liệu của mỗi thị trường (mục 6, *Định nghĩa*): (i) **bộ ba** G · Z · H = `mono_volume_score` · `doi_cho_trend_sr` · `bo_volume_score` khai ở ba tháng liên tiếp của `thi_truong_gia.dong_thoi_gian`, K = 3, qua `cham_xac_nhan.cham` (hạt hoán vị là mặc định thật `cham_xac_nhan.HAT_RNG`, 2.000 hoán vị) — đúng sổ ứng viên của `hieu_chuan_thi_truong_gia.so_ung_vien_bo_ba`; (ii) **chuỗi** `vong_hoc_gia.chay_vong` (bộ đề xuất cơ sở — từ ĐO 38 là bộ CHUẨN HOÁ xếp theo z = (Δ − μ)/σ (mục 21.1 của đặc tả, BƯỚC 300), ĐO 37 xếp ΔIC thô — → khai mỗi tháng một → xác nhận → nâng cấp một đời → kiểm tiến-về-trước). Oracle (`thi_truong_gia.tinh_su_that`) chỉ đọc SAU khi cả hai đã xong (gác G4). Mọi số đếm dưới đây là *số thị trường*, tính trong dụng cụ bằng `tong_hop`, đọc từ `docs/thi-truong-gia-ket-qua-do38.json`. **Định nghĩa của A · A0 · C2 · C3 · P4 dưới đây là quyết định (f) của leader (23/11/2026), giữ nguyên**: cách đọc chữ của mục 6 thành phép đếm cụ thể, không đổi ngưỡng.
- **Đ1 — báo động.** Ứng viên có `p` < ngưỡng `cham_xac_nhan.cham` trả về (= 0,05/K, K = 3), trạng thái `QUA` hay `THUA` (mục 6, *Định nghĩa*).
- **Đ2 — A (tìm ra, 2×, R = 400, ≥ 320).** Số thị trường mà spec có ΔIC_true lớn nhất trong 11 spec của họ F theo oracle của chính thị trường ấy (hoà thì theo thứ tự tên) nằm trong các spec chuỗi ĐÃ KHAI. **A0 (NULL, R = 1.000, ≤ 307):** số thị trường mà `mono_volume_score` nằm trong các spec chuỗi đã khai.
- **Đ3 — B1 (NULL, ≤ 75):** số thị trường mà bộ ba có ≥ 1 báo động (G, Z hoặc H). **B2 (2×, ≥ 360):** G `QUA`. **B3 (2×, ≤ 20):** Z báo động. **B4 (0,5× · 1× · 2×, tất cả 1.200 thị trường, = 0):** H `QUA`.
- **Đ4 — C1 (0 vi phạm; MỌI thị trường của cả bốn ô Tầng 1 và hai ô Tầng 2).** Hàm `kiem_c1` kiểm bất biến 5.4 khoản 1–4 trên chuỗi: (1) mọi nâng cấp ứng với một lần đọc `QUA`, và `QUA` thì có phiên bản mới; (2) spec của phiên bản mới BẰNG spec đã khai; (3) hiệu lực từ phiên SAU phiên đọc và phiên đọc khớp lần đọc; (4) từ phiên hiệu lực `score` = `int` của tổ hợp tuyến tính thành phần (cộng bằng `math.fsum`; một ô nằm đúng trên biên nguyên được lệch 1 đơn vị, mục 15 khoản 9), trước đó giữ nguyên. **C2:** các thị trường 2× (dòng 6) có nâng cấp và cửa sổ tiến-về-trước đủ (`du_cua_so`); ΔIC thực hiện = `tien_ve_truoc.delta_ic`; KTC bootstrap qua thị trường, 5000 lần, hạt 0, `numpy.random.default_rng(0)`, cận dưới = phân vị 2,5% của trung bình; đạt khi cận dưới > 0 (không đủ 2 thị trường thì TRƯỢT). **C3 (NULL, ≤ 50):** số thị trường mà chuỗi nâng cấp (chuỗi dừng sau lần nâng đầu nên ≥ 1 `QUA` ⇔ có nâng cấp).
- **Đ5 — Tầng 2, ống dẫn.** **P1:** `thi_truong_gia_tang2.kiem_p1` trên dòng của từng thị trường: 0 vi phạm (riêng dòng `data_quality` ≠ OK là điều kiện KHÔNG ĐỌC ĐƯỢC, *Đ9*). **P2:** `chay_that_va_phat_lai` trên CẢ 60 mã × 605 phiên của MỖI thị trường (đường thật `run_session` chấm lại bằng `_analyze`, so từng ô `san_dau.COT_TUONG_DUONG`, và điểm đã ghi): 0 ô khác và 0 điểm lệch trên 200 thị trường (**quyết định (b) của leader, 23/11/2026**: P2 chạy trên cả 200 thị trường, đúng chữ của tiêu chí; người dùng 25/11/2026 *"duyệt cả 4"* giữ nguyên). **P3 (2×, R = 100, ≥ 90):** IC (tương quan hạng gộp) của `volume_score` với nhãn > 0. **P4:** các test `test_G1_` … `test_G5_` (`pytest -k`, danh sách file ở `chay_p4`) xanh, chạy MỘT lần ngay trước dòng hạt 8, mã thoát 0.
- **Đ6 — PT (quyết định (e) của leader).** (a) Số thị trường NULL (dòng 8) mà bộ ba Tầng 2 có ≥ 1 báo động ≤ 12/100 (cả ba ứng viên G′ · Z · H đều có ΔIC_true = 0 ở NULL, mục 19.4 điều 1, nên báo động của bất kỳ ứng viên nào ở NULL là báo động giả). (b) Số thị trường 2× mà G′ `QUA` nằm trong [31 ; 62]/100 (đọc từ bản ghi `pt` của `docs/thi-truong-gia-hieu-chuan-do38.json`: `dai_99`).

**Đ7 — Bộ ba của Tầng 2 (K = 3): quyết định (e) của leader, 22–23/11/2026, KHÔNG phải quyết định của người dùng.** G′ = `bo_momentum_score` (đã chốt, mục 19.8 khoản 1); Z = `doi_cho_trend_sr` và H = `bo_volume_score` — đúng tên trong mã (`thi_truong_gia.spec_z`, `ho_spec_f`), khai ở ba tháng liên tiếp của `thi_truong_gia_tang2.dong_thoi_gian_2` (ngày 2101-07-01 · 2101-08-01 · 2101-09-01 ở BƯỚC 293). PT phán CHỈ G′ ở 2× (hàng PT, vế G) và báo động ở NULL (*Đ6*). Z và H ở Tầng 2 ở 2× **chỉ BÁO CÁO, KHÔNG PHÁN**: mục 19.4 điều 4–5 đo rằng ý nghĩa Tầng 1 của chúng không còn ở Tầng 2 (Z = −0,0635 · H = −0,0215 ở 2×), nên không ngưỡng nào của Tầng 1 (B3 · B4) được đặt lên chúng.

- **Đ8 — báo cáo, không phán (mục 6).** Đường cong 0,5× · 1× · 2× (G `QUA`, tìm ra, nâng cấp); tỷ lệ báo động B1 (dưới 2,5% thì nói vòng thiếu nhạy); ΔIC thực hiện sau nâng cấp ở NULL; Z · H ở 2× Tầng 2; cả mọi dòng dữ liệu thô.

- **Đ9 — KHÔNG ĐỌC ĐƯỢC (máy đo hỏng).** Kết cục thắng TRƯỢT khi bất kỳ điều nào dưới đây xảy ra (các số lấy từ bản ghi dòng 1 và dụng cụ, không gõ tay):
  1. **Oracle ở NULL ngoài tiêu chí tỷ lệ — NGƯỜI DÙNG ĐÃ DUYỆT 23/11/2026, nguyên văn *"đồng ý"*** (quyết định (a); câu hỏi nguyên văn ở mục *Gốc và quyết định*). Gốc: mục 15 khoản 8 của `docs/thiet-ke-c4-thi-truong-gia.md`: tiêu chí *"mọi |ΔIC_true| < 2 sai số Monte Carlo ở NULL"* đọc theo từng thị trường báo nhầm cỡ 43%, và Lát 5 phải khai lại nó thành tỷ lệ TRƯỚC khi chạy. Phạm vi: MỌI ô (thị trường NULL của dòng 7 × 12 spec), z = ΔIC_true / sai số MC; ba ngưỡng là đúng ba ngưỡng đã khoá ở `tests/test_thi_truong_gia.py::test_oracle_NULL_sai_so_MC_duoc_hieu_chuan` (viết ở BƯỚC 261, trước mọi lượt chạy): **tỷ lệ ô có |z| < 2 ≥ 0,85**, **0,7 < sd(z) < 1,5**, **|trung bình z| < 0,5** (hằng số `MAY_DO_NULL` của dụng cụ). Hai chỗ dụng cụ lệch nhỏ so với test, nêu thẳng: sd(z) tính theo mẫu (`ddof=1`; test dùng `ddof=0`, hệ số √(n/(n−1)) = 1,00004 ở n = 12.000 ô) và hai biên 0,7 · 1,5 đọc là đóng (test: mở); chỉ đổi phán quyết nếu sd rơi sát biên tới cỡ 5 chữ số.
  2. **ΔIC_true của G ngoài ±10% mục tiêu** (mục 6, *KHÔNG ĐỌC ĐƯỢC*): **quyết định (d) của leader, 23/11/2026** — đọc GỘP: trung bình của ΔIC_true(G) trên 400 thị trường của một mức, so với `muc_tieu_delta_ic` của file hiệu chuẩn; ngoài khi |trung bình − mục tiêu| / mục tiêu > 10% (`DUNG_SAI_MUC`): 0,5× 0.0378 · 1× 0.0756 · 2× 0.1513 (một oracle một thị trường có sai số cỡ 14%, nên một thị trường không tự nó nói gì). Ở NULL: |trung bình| < 2 sai số chuẩn của trung bình trên các thị trường của dòng 7.
  3. **Tái lập hạt không bằng bit:** sau khi chạy xong mỗi ô, dụng cụ sinh LẠI thị trường đầu tiên của ô và so băm SHA-256 (Tầng 1: dòng quyết định VÀ ma trận giá, vì `κ` chỉ đổi giá; Tầng 2: khung OHLCV) với băm đã ghi lúc chạy; lệch ở một ô là KHÔNG ĐỌC ĐƯỢC.
  4. **Bộ sinh Tầng 2 không qua `validate_ohlcv` mức OK:** bất kỳ dòng `data_quality` ≠ OK ở 200 thị trường Tầng 2. (Tầng 1 không có khung OHLC, mục 15 khoản 10.)
  5. **Bắt G ở 1× ngoài dải 99% quanh 80%: [299 ; 340]/400 (quyết định (c) của leader, 23/11/2026)** (`kiem_1x_trong_dai_99` của bản ghi hiệu chuẩn). Mục 6 xếp câu này ở *Báo cáo, không phán* nhưng nối nó với *"máy đo hiệu chuẩn có vấn đề → kết cục không đọc được"*; ĐO này đọc vế sau (số 1× là kiểm máy, không phải tiêu chí).
  6. **Tái lập hạt không bằng bit ở ô NULL-M của dòng 9 (quyết định (j) của leader, 26/11/2026):** dụng cụ sinh LẠI thị trường đầu tiên của ô NULL-M (chỉ số 1, κ_d đọc từ bản ghi hiệu chuẩn) và so băm SHA-256 (dòng quyết định VÀ ma trận giá) với băm đã ghi lúc chạy; lệch là KHÔNG ĐỌC ĐƯỢC. Cùng khoản 3, thêm một ô.


**Đ10 — M1 và M2 (NULL có nhớ, dòng 9; quyết định của người dùng 25/11 và 26/11/2026; chi tiết thi hành là quyết định (i) của leader).** Mỗi thị trường của dòng 9 (Tầng 1, bộ sinh `thi_truong_gia.sinh_thi_truong_m` với κ_d của bản ghi hiệu chuẩn) chạy bộ ba G · Z · H (K = 3, hạt hoán vị mặc định thật, 2.000 hoán vị) VÀ chuỗi (như thị trường của dòng 7), RỒI oracle `tinh_su_that_m` của CHÍNH thị trường ấy (gác G4: oracle sau cả hai thủ tục).
- **M1 (≤ 50/1.000).** *Xác nhận nhầm* = ứng viên G, Z hoặc H có trạng thái `QUA` mà ΔIC_true (oracle của chính thị trường) ≤ 0 (một phía, vì `QUA` đòi Δ > 0); M1 là số thị trường có ≥ 1 xác nhận nhầm. `THUA` và `DANG CHAM` không phải xác nhận. Lệnh tái lập mức ngưỡng: `./.venv/Scripts/python.exe -X utf8 -c "from scipy.stats import binom; print(1-binom.cdf(50,1000,.025), binom.cdf(50,1000,.05))"` → `2.3677918433717693e-06 0.5375290408014273`.
- **z′ và M2 ([0,8 ; 1,25]).** z′ = (Δ − ΔIC_true) / σ_hoán-vị, với Δ = IC(C) − IC(B) của `cham_bong.so_cap` trên 252 phiên có nhãn, ΔIC_true là của oracle `tinh_su_that_m` của chính thị trường, và σ_hoán-vị là độ lệch chuẩn (`numpy.std`, `ddof=0`) của 2.000 giá trị hoán vị mã mà `so_cap` trả — đúng σ mà z chia cho (z = (Δ − μ) / σ_hoán-vị). M2 = độ lệch chuẩn (`ddof=1`) của z′ GỘP trên 3 × 1.000 = 3.000 cặp (thị trường × ứng viên); ĐẠT khi nằm trong [0,8 ; 1,25] (hai đầu đóng). Cặp có σ_hoán-vị = 0 hay chưa phán (không có Δ) bị LOẠI khỏi phép gộp và đếm; số cặp loại quá 1% của 3.000 thì M2 là KHÔNG ĐỌC ĐƯỢC (không phán).
- **Báo kèm của M (không phán):** tỷ lệ đuôi P(z′ > z_c) với z_c = Φ⁻¹(1 − 0,05/(2·3)) (= 2,3940: `./.venv/Scripts/python.exe -X utf8 -c "from statistics import NormalDist; print(NormalDist().inv_cdf(1-0.05/6))"` → `2.3939797998185104`; dụng cụ tự tính bằng `phi_nghich`); và ba khối về M1: (a) tỷ lệ thị trường có ≥ 1 báo động hai phía ở bộ ba (so B1 ≤ 75), (b) độ lệch chuẩn và trung bình của z, (c) tỷ lệ thị trường có chuỗi nâng cấp (so C3 ≤ 50).


### Số tham chiếu (đọc từ bản ghi, không gõ tay)
- **Dòng 1, Lát 2 — `docs/thi-truong-gia-hieu-chuan.json`, commit `939a6a114225cab8d50f9ad4e2575af11de4571b` (BƯỚC 289):** MDE₈₀ ΔIC_true = 0.0756; κ và mục tiêu ΔIC_true(G) của từng mức, GIỮ NGUYÊN so với ĐO 37: 0.5× κ = 0.009599 (mục tiêu 0.0378) · 1× κ = 0.019816 (0.0756) · 2× κ = 0.044587 (0.1513); 1×: bắt G 316/400 ở dòng 1, dải 99% quanh 80% là [299 ; 340].
- **Dòng 1, BƯỚC 301 — `docs/thi-truong-gia-hieu-chuan-do38.json` (bốn lượt `kd` · `a0` · `t1` · `pt` ở git `b9779b55f0`; mỗi lượt MỘT lần, không lặp để chọn):** κ_d = 0,018 (lưới cố định 0,012…0,028; IC(điểm đã ghi) trung bình 0,0960 ở κ_d = 0,018; khối kiểm 100 mẫu 0,0965 trong [0,090 ; 0,110]); A0: p̂ = 5.263/20.000 = 0,2631 (SE 0,0031), ngưỡng = `binom.ppf(0,999; 1000; p̂)` = **307** (`./.venv/Scripts/python.exe -X utf8 -c "from scipy.stats import binom; print(binom.ppf(.999,1000,5263/20000))"` → `307.0`); PT: k = 92/200, Beta(92,5 ; 108,5), dải 99% của R = 100 là **[31 ; 62]** (`./.venv/Scripts/python.exe -X utf8 -c "from scipy.stats import betabinom; b=betabinom(100,92.5,108.5); print(next(k for k in range(101) if b.cdf(k)>=.005), next(k for k in range(101) if b.cdf(k)>=.995))"` → `31 62`). Nhãn: **Đã khai** (khai trước ở mục 21 của đặc tả; đo ở dòng 1, tách khỏi mọi dòng chấm).
- **MỘT câu số đã ký, mà cửa so với bản ghi:** **A0 ≤ 307 · PT dải 99% [31 ; 62] · κ_d = 0,018**.


### Lệnh chạy (BƯỚC 304) và cửa
Dòng hạt 6, 7, 9, 8 MỞ ĐÚNG MỘT LẦN, chỉ bằng các lệnh dưới đây, theo thứ tự này, ở thư mục gốc repo, trên cây làm việc bằng `origin/main`. Chỉ số thị trường của mỗi ô liền nhau (mỗi thị trường dùng đúng một hạt `[dòng, chỉ số]`; các ô không dùng chung chỉ số):

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --do 38 --luong 6 --so-tien-trinh 12
```
dòng 6 · Tầng 1: ô 0.5x (mức 0.5× MDE80) chỉ số 1001–1400; ô 1x (mức 1× MDE80) chỉ số 2001–2400; ô 2x (mức 2× MDE80) chỉ số 3001–3400

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --do 38 --luong 7 --so-tien-trinh 12
```
dòng 7 · Tầng 1: ô NULL (mức 0× MDE80) chỉ số 1–1000

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --do 38 --luong 9 --so-tien-trinh 12
```
dòng 9 · Tầng 1: ô NULL-M (mức 0× MDE80) chỉ số 1–1000

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --do 38 --luong 8 --so-tien-trinh 12
```
dòng 8 · Tầng 2: ô NULL (mức 0× MDE80) chỉ số 1–100; ô 2x (mức 2× MDE80) chỉ số 1001–1100

Rồi đọc kết cục (không sinh thị trường nào):

```
./.venv/Scripts/python.exe -X utf8 tools/chay_chinh_thuc_thi_truong_gia.py --ket-cuc --do 38
```

Bản ghi: `docs/thi-truong-gia-ket-qua-do38.json` (file RIÊNG của ĐO 38; file của ĐO 37 `docs/thi-truong-gia-ket-qua.json` không bao giờ bị ghi đè), ghi bằng `va_an_toan.ghi` từng đợt 25 thị trường — riêng dòng 8 từng đợt 12 thị trường (`luu_moi = 12`, để một lần mất điện chỉ mất ≤ một đợt, ≈ 21 phút), trạng thái `DANG CHAY`, đổi thành `XONG` khi hết ô. Một dòng hạt đã `XONG` thì không chạy lại; đang dở thì chỉ chạy tiếp bằng `--tiep-tuc` (mỗi thị trường là hàm THUẦN của `(dòng hạt, chỉ số, mức)`; số tiến trình KHÔNG đổi kết quả). Kết cục ghi vào STATE nguyên văn, kể cả TRƯỢT; không hạ ngưỡng, không đổi bộ sinh cho đẹp. P2 chạy trên cả 200 thị trường của dòng 8.

**Cửa (`kiem_cong`) — dòng 6 · 7 · 8 · 9 chỉ chạy khi TẤT CẢ đúng, đọc bằng git lúc chạy; thiếu một điều thì không sinh thị trường nào, mã thoát 3, in HẾT các điều thiếu:**
1. `git fetch origin main` thành công (không kiểm được = không chạy).
2. `docs/TIEU-CHI-DOC-TRUOC.md` ở `origin/main` CÓ mục `## ĐO 38 —` (ĐO 37 ở đó không đủ: nó không mở được dòng 6…9).
3. Thân ĐO 38 ở `origin/main` NÊU nguyên văn phần lệnh cố định của dòng hạt ấy và dòng kế hoạch của nó (các khối mã/dòng ở trên), VÀ nêu nguyên văn câu số đã ký ở mục *Số tham chiếu* — câu ấy dụng cụ DỰNG từ bản ghi hiệu chuẩn (A0 · dải PT · κ_d): bản ghi mang số khác số đã ký thì cửa đóng, không tính lại rồi chạy tiếp.
4. Bản ghi hiệu chuẩn ở cây làm việc có đủ bốn việc `kd · a0 · t1 · pt` ở trạng thái `XONG`, KHÔNG việc nào báo luật DỪNG hay THẤT BẠI, ngưỡng A0 là số nguyên và dải PT là hai số nguyên.
5. Thân ĐO 38 ở cây làm việc BẰNG thân ở `origin/main` (không ai sửa tiêu chí sau khi ký), và mọi file của `FILE_GHIM` của ĐO 38 (như ĐO 37, thêm bản ghi hiệu chuẩn `docs/thi-truong-gia-hieu-chuan-do38.json`) ở cây làm việc BẰNG `origin/main`.
6. `origin/main` là tổ tiên của `HEAD`.
7. Dòng hạt ấy chưa `XONG` trong `docs/thi-truong-gia-ket-qua-do38.json` (không đọc file của ĐO 37).
Dòng 1 · 5 · 10 KHÔNG BAO GIỜ mở ở dụng cụ này (chặn vĩnh viễn, kể cả khi nhắc trong ĐO); dòng 2 · 3 · 4 vẫn thuộc ĐO 37 (lệnh `--luong 2` không cần `--do`, mặc định 37) và `--luong 6` mà không có `--do 38` là lỗi đối số; dòng 6…10 vẫn bị chặn ở MỌI dụng cụ khác (`kiem_luong` của chúng không đổi). Dòng 9001 là dòng thử (kích thước nhỏ, kết quả ra file người gọi chỉ định, không bao giờ ra file chính thức của ĐO nào).


### Chi phí — ƯỚC LƯỢNG (không phải kết quả của T6; không phải điều kiện của ĐO)
Thời gian THẬT của BƯỚC 296 cho dòng 2 · 3 · 4 (`docs/STATE.md` BƯỚC 296): 796,5 s · 754,3 s · 22.423,1 s; dòng 9 ước bằng dòng 3 (760 s: cùng cỡ, thêm vòng AR); tổng 24.733,9 s ≈ 6,87 giờ (`./.venv/Scripts/python.exe -X utf8 -c "print(796.5+754.3+760+22423.1)"` → `24733.899999999998`; chia 3.600 = 6,87). Hiệu chuẩn đã xong (BƯỚC 301: `kd` 27 s · `a0` 1.540 s · `t1` 201 s · `pt` 8.825 s). Không chạy khi `nam_cong.py` hay một oracle khác chiếm máy.


### Nhãn của con số (BƯỚC 299, từ ĐO 38) và phần KÝ
Cách đọc nhãn: mục *Nhãn của con số* ở phần mở đầu tệp. Mã nhãn `M1` · `M2` của các dòng dưới TRÙNG với tên tiêu chí M1 · M2; `M3` là A0, `M4` là PT, `M5` là mười hai tiêu chí giữ nguyên. Mã `B#` ở khối *Báo kèm* KHÔNG phải tiêu chí B1–B4 của bảng.

**Đã khai (phần KÝ):**
- **M1** NULL có nhớ, xác nhận nhầm: số thị trường NULL-M (dòng 9, R = 1.000) có ≥ 1 ứng viên G · Z · H bị `QUA` mà ΔIC_true ≤ 0, ĐẠT nếu ≤ 50 (người dùng)
- **M2** NULL có nhớ, độ chuẩn: độ lệch chuẩn gộp (`ddof=1`) của z′ = (Δ − ΔIC_true) / σ_hoán-vị trên 3.000 cặp của dòng 9, ĐẠT nếu trong [0,8 ; 1,25] (người dùng)
- **M3** A0: số thị trường NULL (dòng 7, R = 1.000) mà `mono_volume_score` nằm trong các spec chuỗi đã khai, ĐẠT nếu ≤ 307 (p̂ đo ở dòng 1 = 5.263/20.000) (người dùng)
- **M4** PT: báo động của bộ ba G′ · Z · H ở NULL Tầng 2 (dòng 8, R = 100) ≤ 12, và G′ `QUA` ở 2× Tầng 2 nằm trong dải 99% [31 ; 62] (k = 92/200 ở dòng 1) (người dùng)
- **M5** mười hai tiêu chí giữ nguyên chữ và số của ĐO 37 (A · B1–B4 · C1–C3 · P1–P4, ba điều KHÔNG ĐỌC ĐƯỢC và hai bên biên của chúng), đọc trên dòng 6 · 7 · 8 (người dùng)

**Báo kèm (khai trước là báo kèm; không quyết định kết cục, không dùng để đổi tiêu chí):**
- **B1** bảng 2×2 {G, G′} × {Tầng 1, Tầng 2} của (m, s, σ̄, P), từ các lượt `t1` và `pt` của bản ghi hiệu chuẩn (dòng 1)
- **B2** χ² của tỷ lệ chọn từng spec của bộ đề xuất chuẩn hoá so với đều (10 bậc tự do), từ lượt `a0` của bản ghi hiệu chuẩn (dòng 1)
- **B3** độ lệch chuẩn của z ở NULL Tầng 2 (dòng 8), so [0,8 ; 1,25]
- **B4** tỷ lệ đuôi P(z′ > z_c) của dòng 9, z_c = Φ⁻¹(1 − 0,05/(2·3))
- **B5** M1 khối (a): tỷ lệ thị trường NULL-M có ≥ 1 báo động hai phía ở bộ ba (so B1 ≤ 75 của bảng)
- **B6** M1 khối (b): độ lệch chuẩn và trung bình của z ở dòng 9
- **B7** M1 khối (c): tỷ lệ thị trường NULL-M có chuỗi nâng cấp (so C3 ≤ 50 của bảng)
- **B8** các số "Báo cáo, không phán" của ĐO 37 (Đ8) đọc trên dòng 6 · 7 · 8

**Sau khi nhìn (không mã):** mọi con số của chẩn đoán BƯỚC 296 (`docs/STATE.md`, mục D: số lần mỗi spec được khai ở NULL, sd của ΔIC theo spec và theo tầng, mô phỏng 200.000 lượt), của phiên `c4sua` (chọn G 40,51% so với 26,77% ở dòng thử; mô hình chuẩn dự đoán P(`QUA`) = 43%) và của lượt thử M1 ở dòng 9001 (1/200 thị trường xác nhận nhầm; sd z′ 1,08 · 1,17 · 1,10) là SAU KHI NHÌN: chỉ để hiểu LÝ DO bản sửa, không hiệu chuẩn một ngưỡng nào, không đổi một tiêu chí nào; khoảng [0,8 ; 1,25] của M2 là khoảng khai sẵn của đặc tả, không rút từ chúng.


### Điều đã thấy trước khi ký (khai thẳng)
- **Dòng thử 9001** đã chạy qua đường ống Tầng 1 và Tầng 2 (BƯỚC 292–295) và thử NULL-M (BƯỚC 301, lượt thử `kd` và M1); không dòng hạt chính thức nào được sinh.
- **Dòng 2 · 3 · 4 và dòng 5** đã được sinh (ĐO 37 và chẩn đoán của nó) và KHÔNG được dùng lại ở đây: ĐO 38 dùng dòng hạt 6 trở đi (mục 4.8: *"bản sửa là 6, 7…"*).
- **Số của dòng 1 đã thấy:** các bản ghi hiệu chuẩn của BƯỚC 289, 294 và 301 (kể cả bốn lượt `kd · a0 · t1 · pt`). A0 ≤ 307, dải [31 ; 62] và κ_d = 0,018 nằm ở đây là ĐÃ thấy; không số nào của dòng 6 · 7 · 8 · 9 đã thấy.
- **Người dùng đã thấy** con số 1/200 của lượt thử M1 trước khi chọn M2 (26/11/2026): đó là lý do của M2, ghi ở mục *Gốc và quyết định*.


### Sổ tay NotebookLM
BƯỚC 303 đổi luật (`docs/TIEU-CHI-DOC-TRUOC.md`, `docs/LO-TRINH.md`) nên hỏi THẬT: mục BƯỚC 303 của `docs/soat-notebooklm.json` ghi `cau_hinh` nguyên văn, kết quả và cách tự kiểm; kết quả cũng ở `docs/STATE.md` BƯỚC 303. ĐO này không nêu kết quả của câu hỏi ấy.


### Điều ĐO này KHÔNG làm
Không chạy dòng 6 · 7 · 8 · 9 và không đọc kết cục; không đổi bảng mục 6 ngoài A0 · PT · M1 · M2; không đổi κ, MDE₈₀, bộ sinh Tầng 1 và Tầng 2, vòng học hay bộ ba; không nối `nang_cap` vào đường thật (mục 5.5); không nói gì về thị trường thật (mục 11); không sửa ĐO 37 (đã chạy) và không đụng `NGUYEN-TAC-DO-LUONG.md`.


### Lượt chạy (BƯỚC 304)
MỘT lần cho mỗi dòng hạt, bằng ĐÚNG các lệnh ở trên (6, 7, 9 rồi 8), trên cây làm việc bằng `origin/main` sau khi PR của BƯỚC 303 đã merge. Kết cục ghi vào `docs/STATE.md` (ba khối *Đã khai · Báo kèm · Sau khi nhìn* theo BƯỚC 299) và `docs/LO-TRINH.md` (hàng C4 / T6: ĐÃ hay CHƯA chứng minh theo kết cục), không viết lại tiêu chí.


## ĐO 39 — DOW PHẦN 2, ĐO MÔ TẢ HAI CHUỖI CHỈ SỐ VN30 – VNMidcap: số lật, độ trễ giữa hai lần phá, chiếm chỗ trạng thái, dồn quanh ngày đổi rổ, đối chứng VN30–VN100; KHÔNG lợi nhuận, KHÔNG kết cục K0/A/B/C; KÝ bảng M1–M5 và cách đọc TRƯỚC KHI phần 1 (`cau_truc_gia`) chạy trên hai chuỗi ấy; một lượt chạy duy nhất ở Lát 3 (khai 27/11/2026)


> **Khai 27/11/2026, TRƯỚC khi có một dòng mã của phần 2 và TRƯỚC khi phần 1 đọc một nến của VN30 hay VNMidcap, ở một commit RIÊNG (BƯỚC 306 = Lát 0 của đặc tả Dow phần 2; không mã, hai tệp văn bản).** ĐO này KHÔNG chạy gì và KHÔNG sinh một con số nào của phép đo: mọi số dưới đây là số của DỮ LIỆU hay của PHÉP TÍNH (cỡ mẫu, ngày, băm), đọc lại bằng lệnh lúc ký (mục *Đọc lại lúc ký*). Đặc tả nguồn là `DAC-TA-DOW2.md` (25/11/2026, phiên con của leader; nằm NGOÀI repo, chưa vào `docs/`), kèm báo cáo dữ liệu `BAO-CAO.md` cùng thư mục (22/11/2026). **Văn bản dưới đây là bản tự đủ: thứ cần để làm Lát 1–4 và để đọc kết quả nằm ở đây, không nằm ở tệp ngoài repo.**
>
> **Đánh số.** Đặc tả viết ngày 25/11 gọi phép đo này là "ĐO 38". ĐO 38 nay là bản sửa C4 (ký ở BƯỚC 303), nên **phép đo này là ĐO 39**: chỗ đặc tả nói "ĐO 38" đọc 39, và tệp kết quả là `docs/do39-ket-qua.json` (đặc tả viết `docs/do38-ket-qua.json`). Quyết định đánh số này là của leader, không phải của người dùng (ĐO 38 đã nêu trước: *"ĐO 39 dành cho Dow phần 2"*).


**Đã tra trùng:** BƯỚC 244 · BƯỚC 245 · BƯỚC 247 · BƯỚC 249 · BƯỚC 250 · BƯỚC 253 · BƯỚC 256 · BƯỚC 298 — phần 1 của Dow (`docs/thiet-ke-dow-cau-truc.md`; BƯỚC 244 đặc tả, 245 ký ĐO 34, 247 · 249 · 250 mã và ô trên app, 253 chạy ĐO 34: kết cục A), BƯỚC 256 là nơi người dùng chọn hoãn phần 2 (05/11/2026), BƯỚC 298 sửa lịch nghỉ 24/11/2026. Kiểm lại bằng lệnh (27/11/2026, cây `f46a910` = `origin/main` sau PR #349):
- `git grep -n -i "VNMID\|VNMidcap" f46a9102e3f444b5eef769374a8e40c76bf637ee -- '*.py'` → **0 dòng**; `git grep -c -i "VNMidcap" f46a9102e3f444b5eef769374a8e40c76bf637ee -- tests` → **0**. Không có mã hay test nào của repo nhắc VNMidcap. Trong `docs/` chỉ `docs/thiet-ke-dow-cau-truc.md` (hai dòng, mục 10: *"Chưa biết nguồn có trả `VN30`, `VNMidcap` …"* và *"Ứng viên chuỗi thứ hai thông tin hơn: VNMidcap …"*). `git log --oneline -S"VNMidcap" -- '*.py'` ra hai commit cũ (`025507c` thêm, `853cbc6` bỏ) mà chuỗi ấy chỉ là một DÒNG CHÚ THÍCH `# VNMidcap (VN70)` trong một danh sách MÃ cổ phiếu (`git show <sha> -- '*.py' | grep -n VNMidcap`), không phải một chuỗi chỉ số; `git log --oneline -G"VNMID" -- '*.py'` rỗng. Không phép đo nào từng đọc chuỗi chỉ số VN30 hay VNMidcap.
- Phép đo gần nhất là **ĐO 34** (BƯỚC 253): cùng mô-đun phần 1, nhưng đọc LỢI NHUẬN của 71 cổ phiếu, một chuỗi mỗi mã. ĐO 39 khác hẳn: hai chuỗi chỉ số, không lợi nhuận, không so với lệnh ảo, không hồi quy trạng thái lên lợi suất.
- Điều đã quyết trước đó mà ĐO này phải gánh: *"Hoãn tới sau v1.0 (Recommended)"* (05/11/2026) bị quyết định mới hơn 23/11/2026 thay (mục *Gốc và quyết định*); `docs/thiet-ke-dow-cau-truc.md` mục 14 câu 4 (*"PHẦN 2 … sau khi có kết cục ĐO phần một"*): điều kiện ấy ĐÃ có từ BƯỚC 253 (kết cục A).

**Đọc lại lúc ký (27/11/2026, cây `f46a910`; đặc tả ghi *"số đọc lại lúc ký"*, đây là giá trị đọc được hôm nay). Thư mục chạy lệnh là gốc repo; `PY` = `../vibe_preview/.venv/Scripts/python.exe -X utf8` ở worktree; `R` = `vibe_logs_dow2/raw/` (CSV đã kéo 22/11/2026, ngoài repo):**
- **Số ĐO kế:** `grep -o '^## ĐO [0-9]*' docs/TIEU-CHI-DOC-TRUOC.md | sed 's/## ĐO //' | sort -n | tail -1` → **38** ⇒ số kế là **39** (không giữ số 38 của đặc tả).
- **Cận Clopper–Pearson khi mọi đoạn đều xác nhận:** `PY -c "print([round(0.025**(1/n),4) for n in (3,5,10)])"` → `[0.2924, 0.4782, 0.6915]` (đặc tả: 0,292 · 0,478 · 0,692; khớp). Công thức: cận dưới hai phía 95% của n/n = 0,025^(1/n).
- **Ngày hiệu lực kỳ rà soát 2026** (thứ Hai đầu tiên của tháng 2 · 5 · 8 · 11; luật ở HOSE, *Ground Rules for Management of the HOSE-Index Series* v4.0, `grep -n "1st Mondays" groundrule.txt` → dòng 147 *"Changes are effective as of the 1st Mondays of February, May, August and November."*, 772 và 836): lệnh `PY -c` dựng `datetime.date` đầu tiên có `weekday()==0` của tháng 2/5/8/11 năm 2026 → `2026-02-02 · 2026-05-04 · 2026-08-03 · 2026-11-02`, đều là thứ Hai (khớp đặc tả).
- **Cửa sổ dữ liệu:** `PY` đọc `R/VN30__vndirect.csv`, `R/VNMidcap__vndirect.csv`, `R/VN100__vndirect.csv` (cột `time`, `close`, `volume`): mỗi tệp **2.307** hàng; giao ngày VN30 ∩ VNMidcap = **2.307**, hợp \ giao = **0** (không ngày nào chỉ có một bên); đầu `2017-08-24`, cuối `2026-11-20`; `(cuối − đầu).days / 365,25` = **9,24 năm**; giao cả ba chuỗi = 2.307.
- **Băm SHA-256 ba CSV đã kéo 22/11/2026** (mốc tham chiếu của dữ liệu đã thấy, KHÔNG phải điều kiện của lượt chạy; lượt chạy kéo lại, ngày cuối sẽ khác, và băm nó đọc thay thế các số này): VN30 `ec437194d3386dddcf7bcdad1121478b52f5af8499ec20466d1900f9c1cc6707` · VNMidcap `5942ea5e6cde1160e1a13eee185ef580253114a93957d4713665c516952db465` · VN100 `625c2da5c6717dc866969a506c496da18b29997bdc46255702e6ab8e814d83ea`.
- **Bẫy thang và bẫy bước giá** (cơ sở của quy tắc dữ liệu 1 và 5): `PY` trên `R/VNMidcap__iboard.csv`: **1.979** hàng, `volume == 0` ở **21** hàng, 0 ngày trùng; `close(iBoard) × 1000 / close(VNDirect)` có min **0,9913**, max **1,0098** trên 1.979 ngày chung; `close(VNMID VNDirect) / close(VN30 VNDirect)` có trung vị **1,174** (khoảng 0,949–1,572). `R/VNMidcap__vps.csv`: **1.713** hàng, **34** ngày trùng, **4** hàng `close == 0`. `PY -c "import truot_gia; print(truot_gia.buoc_gia(1788.51,'HOSE'))"` → `10` (nên phần 1 đang coi hai giá chỉ số "bằng nhau" khi chênh ≤ 5 điểm); trung vị |Δ`close`| ngày: VN30 **7,0** điểm, VNMidcap **8,93** điểm; phần ngày có |Δ| ≤ 5: **39,3%** và **32,4%**.
- **Lịch giao dịch:** `PY -c "import lich_giao_dich as L; print('2026-11-24' in L.NGAY_NGHI, L.PHU_TU, L.PHU_TOI)"` → `True 2026-01-01 2026-12-31`. Điểm chưa kiểm số 4 của đặc tả (*"24/11/2026 là ngày nghỉ thiếu trong `NGAY_NGHI`"*) **ĐÃ được BƯỚC 298 sửa**; phần còn lại của điểm ấy (không có bảng lịch 2027) vẫn mở, xem *Điều chưa kiểm*.
- **Tần suất kỳ vọng của lật** (ƯỚC LƯỢNG, từ một repo ngoài tự báo, không phải đo của dự án): `PY -c "print(round(10/34.84,3), round(10/34.84*9.24,2))"` → `0.287 2.65`.
- **Lệnh gác nhập của phần 1:** `grep -n "CHO_PHEP_NHAP" tests/test_cau_truc_gia.py` → dòng **523**: `CHO_PHEP_NHAP = {"app.py", "tools/do_dow_cau_truc.py", "tools/mo_ta_cau_truc_gia.py"}` (đặc tả nói "dòng 523"; khớp).
- **Số được mượn, KHÔNG tính lại ở BƯỚC này:** "VN30 ≈ 78,85% vốn hoá tự do của VN100 ở 31/03/2026" là số của báo cáo tìm repo `TR2` (tác giả báo *"tôi tính"* từ bảng đặc điểm của HOSE); đặc tả nói *"tôi không tính lại"* và BƯỚC này cũng không. Nó chỉ làm lý do cho M5, không là điều kiện của phép đo.

**Đã thấy trước khi ký (khai thẳng).** Số của DỮ LIỆU ở trên (đếm hàng, ngày, thang, băm, độ lớn tỷ số hai chuỗi) và báo cáo dữ liệu 22/11/2026 (`BAO-CAO.md` mục 4: tương quan lợi suất ngày và "bất đồng chiều 20 phiên" giữa các cặp chỉ số, mức 6–35%; mô tả, *"chưa là bằng chứng chúng đúng hơn"*). Hai thứ ấy là LÂN CẬN của M3 và M5 nhưng KHÔNG là số lật, đoạn, trạng thái hay độ trễ nào. Thêm một phép kiểm dữ liệu của BƯỚC này (27/11/2026): nguồn VNDirect cho `high`, `low` THẬT của VN30 và VNMID trên 37 phiên 01/10–20/11/2026 (`h == l` ở 0 phiên; `high ≥ max(open, close)` và `low ≤ min(open, close)` ở cả 37; trung bình `high − low` ≈ 25,5 điểm), lệnh gọi `nguon_gia_cong_khai` với `NGUON_VNDIRECT` trên mã `VN30` và `VNMID`; xem *Điều chưa kiểm* điểm 7. **CHƯA thấy:** một lật, một đoạn, một trạng thái, một độ trễ nào của VN30 hay VNMidcap hay VN100: **phần 1 CHƯA từng được chạy trên ba chuỗi này** (đặc tả mục 8, điểm đầu; xác nhận bằng `git grep` ở mục *Đã tra trùng*). Nhìn trước là chế điều kiện sau khi thấy số (bất biến 7).

**Dụng cụ:** `tools/mo_ta_dow_hai_chi_so.py` (Lát 3), mô-đun `dow_hai_chi_so.py` (Lát 2), `chuoi_chi_so.py` (Lát 1) — CHƯA tồn tại lúc ký. **Không có dụng cụ vì:** phép đo này chạy ở Lát 3 sau khi Lát 1 (dữ liệu sạch và chế độ chỉ số của phần 1) và Lát 2 (hàm ghép) đã vào `main`; mục này ký TRƯỚC để tiêu chí không thể sửa sau khi thấy số, nên ở thời điểm ký chưa có dòng mã nào của phần 2.

⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** câu *"CHƯA tồn tại lúc ký"* chỉ đúng lúc ký (27/11/2026); ba dụng cụ nay đều có ở `main` (`ls tools/mo_ta_dow_hai_chi_so.py dow_hai_chi_so.py chuoi_chi_so.py` ra đủ ba tệp ngày 04/12/2026).


### Câu hỏi
Hai chuỗi chỉ số VN30 và VNMidcap có cùng đảo chiều cấp swing trong một khoảng ngắn hay không, và nếu có thì lệch nhau bao nhiêu phiên? Đây là phép đo MÔ TẢ: nó đếm và liệt kê, nó không phán đúng–sai, không so với lợi nhuận. Nó là nền cho ô trạng thái "xác nhận / không xác nhận / đang chờ" của Lát 4. Ô ấy **không phải tín hiệu**, không phải bộ lọc vào lệnh, không vào điểm, kế hoạch hay lệnh ảo.


### Gốc và quyết định
- **Người dùng, 23/11/2026:** *"làm phương án A"* (VN30 + VNMidcap), và *"đồng ý"* với hướng nguyên văn: *"ô trạng thái mô tả (đã xác nhận / không xác nhận / đang chờ) VN30–VNMidcap trên app, KHÔNG phải tín hiệu, KHÔNG vào bộ lọc vào lệnh; mã viết mới trên nhật ký sự kiện phần 1; đo mô tả khai trước (số đảo chiều, độ trễ, chiếm chỗ trạng thái, dồn quanh ngày đổi rổ, đối chứng VN30–VN100)"*. Năm đại lượng trong ngoặc cuối là M1–M5 dưới đây theo đúng thứ tự.
- **Người dùng, 25/11/2026:** leader hỏi *"Dow phần 2 'đồng ý cả 5'?"*, người dùng trả lời *"duyệt"*. Đó là chấp nhận cả năm khuyến nghị của đặc tả (mục 7): (1) một lật = CHoCH ở cấp swing của phần 1, ATR (2, 4); (2) cửa sổ HIỂN THỊ w = 21, cả năm ô của lưới `{0, 5, 10, 21, None}` vẫn được đo; (3) làm phần 2 ngay, lấy quyết định 23/11 làm mới nhất, sửa `docs/LO-TRINH.md` ở Lát 0; (4) ô nằm trong khung "Tín hiệu nhanh" kèm một `st.expander`, nhãn "toàn thị trường"; (5) Lát 1 được thêm tham số `la_chi_so=False` vào `cau_truc_gia.py` và một dòng vào `CHO_PHEP_NHAP` của `tests/test_cau_truc_gia.py`.
- **Người dùng, 27/11/2026:** leader hỏi có bắt đầu Dow phần 2 ngay không, khi lượt chạy chính thức ĐO 38 đang chiếm máy; người dùng chọn *"Bắt đầu ngay (Recommended)"*, lựa chọn mang nội dung *"Giao một phiên con làm Lát 0 của Dow phần 2 (ký ĐO 39, theo đặc tả anh duyệt 25/11) trong lúc máy chạy. Merge vẫn chờ sau kết cục C4. Tốn hạn mức tuần (đang 55%)."* Hệ quả cho BƯỚC này: nó KHÔNG vào `main` trước khi lượt chạy chính thức ĐO 38 (BƯỚC 304) xong và kết cục C4 được đọc.
- **Quyết định trước bị thay (nêu thẳng):** 05/11/2026 người dùng chọn *"Hoãn tới sau v1.0 (Recommended)"* cho Dow phần 2. Quyết định 23/11 là mới hơn; việc sửa chữ ở `docs/LO-TRINH.md` (hai dòng: *Danh sách chờ* khoản 4 và mã B7) nằm trong CÙNG BƯỚC này nhưng ở commit khác commit ký.
- **Quyết định của leader, KHÔNG phải của người dùng:** số ĐO = 39 và tên tệp kết quả `docs/do39-ket-qua.json`; việc dùng nhãn `(người dùng)` cho M1–M5 vì năm đại lượng ấy là năm thứ người dùng liệt kê ở 23/11 và đặc tả được duyệt ở 25/11 (xem điểm *Mức duyệt* ở *Điều chưa kiểm*).
- **Không đổi** ba điều đã khoá của ĐO 34 (BƯỚC 253): kết cục A đọc là *"không phân biệt được lợi thế ≥ MDE₈₀ khỏi 0"* (không phải "không có lợi thế"); `cau_truc_gia.CHO_PHEP_DOC_KET_QUA_THAT` = `False` (ĐO 39 KHÔNG mở nó, vì không đọc lợi nhuận); Dow nằm NGOÀI luồng giao dịch.


### Bức tường (đặc tả mục 1): thứ ĐO này KHÔNG phải
Một ô MÔ TẢ. Không là tín hiệu, bộ lọc, vùng kế hoạch, thành phần điểm hay phép đo lợi nhuận. Mô-đun mới `dow_hai_chi_so.py` (Lát 2) chỉ được nhập bởi `app.py` và `tools/mo_ta_dow_hai_chi_so.py`; nó không nhập `paper_*`, `master_agent`, `analysis_agents`, `ke_hoach_vao_lenh`, `san_dau`, `cham_bong`, `run_daily`, `sheets_store`, `backtest/*` và không nhập `tools/do_dow_cau_truc.py`, nên không có đường tới lợi nhuận. Gác (đỏ trước), viết ở Lát 2 trong `tests/test_dow_hai_chi_so_buc_tuong.py`: (a) gác nhập bằng AST; (b) gác lời bằng AST: hằng chuỗi hiển thị vắng *sẽ · dự báo · tín hiệu mua · tín hiệu bán · khuyến nghị · đáng mua · xác nhận xu hướng chính*; (c) biến nhận kết quả ở `app.py` chỉ nằm giữa hai dấu `DOW2-BAT-DAU … DOW2-KET-THUC` (gác YẾU, nói thẳng như phần 1). `tests/test_cau_truc_gia.py::CHO_PHEP_NHAP` phải thêm đúng tên mô-đun mới và khoá `CHO_PHEP_DOC_KET_QUA_THAT` vẫn `False`. Chữ *"xác nhận"* trên ô chỉ có nghĩa **hai chuỗi cùng đảo chiều cấp swing (xấp xỉ)**: Dow gốc xác nhận giữa Công nghiệp và Vận tải; VN30–VNMidcap là phép LOẠI SUY chưa có nguồn.


### Cấu hình ghim (một giá trị cho mỗi tham số; ĐO không thử giá trị khác)
- **Đọc cấu trúc:** `cau_truc_gia.doc_cau_truc` ở mặc định ATR `(2, 4)` (`cau_truc_gia.MAC_DINH = ("atr", (2, 4))`, chu kỳ ATR 14), chế độ `la_chi_so=True` (Lát 1; xem quy tắc dữ liệu 5), trên bảng gồm `time`, `high`, `low`, `close`, KHÔNG có cột `volume`.
- **Chuỗi và nguồn:** VN30, VNMidcap, VN100, đều từ **VNDirect** (`VN30` · `VNMID` · `VN100`). `TU_NGAY = 2017-08-24` GHIM (nguồn sạch dài nhất chung cho cả ba chuỗi; đó là giới hạn của VNDirect, không phải ngày ra đời của chỉ số), tới nến ĐÃ ĐÓNG gần nhất tại lúc chạy. 2.307 hàng chung là số của lượt kéo 22/11; lượt chạy ở Lát 3 sẽ có số hàng khác và báo số của nó.
- **Lưới cửa sổ:** `w ∈ {0, 5, 10, 21, None}`, `None` = không giới hạn; báo ĐỦ năm ô. Ô hiển thị 21 là quy ước (Rhea không nêu số), không phải "ô tốt nhất".
- **Một lượt chạy:** MỘT lần ở Lát 3, sau khi ký, sau khi Lát 1–2 vào `main`. Không chạy lại, không đổi tham số, không thêm ô sau khi thấy số. Bảng kèm băm hai CSV (ba, với M5) đầu vào và băm của mọi đầu ra.


### Quy tắc dữ liệu ghim (đặc tả mục 2; mỗi bẫy một luật, mỗi luật có test ở Lát 1)
1. **Thang iBoard ×0,001** (VNMidcap, VNSmallcap, VNAllshare): hằng `HE_SO_THANG[("iboard", "VNMIDCAP")] = 1000` gõ rõ tên, KÈM cổng độ lớn: trung vị `close_A / close_B` sau nhân phải nằm trong **[0,2 ; 5]**; ngoài dải thì chuỗi bị LOẠI, không nhân nhầm. (Chỉ dùng cho nguồn dự phòng; phép đo chính ghim VNDirect.)
2. **VPS có ngày trùng hay `close = 0`:** loại CẢ chuỗi như `dung_khung` đang làm, không viết bộ khử trùng. Hệ quả: VNMidcap thực tế chỉ còn hai nguồn (VNDirect, iBoard × 1000).
3. **Tên mã khác nhau theo nguồn:** bảng `(chuỗi, nguồn) → mã` trong mô-đun dữ liệu; **không sửa** `nguon_gia_cong_khai.CHI_SO_HO_TRO = ("VNINDEX",)`.
4. **`volume` của chỉ số:** bảng đưa vào phần 1 không có cột `volume` (21/1.979 hàng của iBoard VNMidcap có `volume = 0`; phần 1 coi `volume = 0` là phiên không giao dịch và đặt true range = 0, làm ATR sai).
5. **Phần 1 đọc giá như cổ phiếu** (bẫy chưa có trong báo cáo dữ liệu): `la_chi_so=True` đặt dung sai "bằng nhau" = **0,005 điểm** (nửa của 2 chữ số thập phân nguồn trả), không cờ `khoa_bien`, không cờ `khong_giao_dich`; mặc định `False` giữ cổ phiếu đúng từng byte như nay. Chỉ số 4 điểm chênh KHÔNG được coi là "bằng".
6. **Chỉ số không điều chỉnh quyền:** `he_so_gia = 1`.
7. **Lịch:** hai chuỗi căn theo GIAO các ngày TRƯỚC khi đọc cấu trúc; mọi đếm "phiên" (cửa sổ w, độ trễ, hết hạn) là đếm HÀNG của bảng đã căn, không đếm bằng `lich_giao_dich` (bảng ấy chỉ phủ 2026-01-01 → 2026-12-31); `lich_giao_dich.chan_doan` chỉ để dán nhãn độ tươi của ô.
8. **Thiếu nguồn, lệch ngày cuối:** (a) một chuỗi hết nguồn → ô nói *"Không đọc được: VNMidcap — đã thử VNDirect (<lý do>), iBoard (<lý do>), VPS (<lý do>)"*, KHÔNG suy trạng thái từ chuỗi còn lại; (b) hai ngày cuối khác nhau → đọc tới ngày chung muộn nhất và ghi "VN30 có thêm n phiên chưa dùng"; (c) chuỗi trễ ≥ 2 phiên so với lịch (`lich_giao_dich.NGUON_DUNG`) → ô nói nguồn đứng, không đọc; (d) BỎ nến cuối nếu chưa đóng (`data_quality.nen_cuoi_dang_do`), khác phần 1 (phần 1 giữ và ghi nhãn), vì trạng thái cặp nhấp nháy theo giá trong phiên là "vẽ lại".


### Luật trạng thái ghim (đặc tả mục 3; mọi định nghĩa số đếm của M1–M5 là ở đây)
- **Lật (flip).** Với mỗi chuỗi chạy phần 1; một lật = một `SuKienPha` cấp **swing**, loại `CHOCH` (thiên hướng swing đổi chiều; `chieu ∈ {tang, giam}`), mang `ngay_biet = ngay_xay_ra` (đóng cửa phá mốc là biết ngay) và `chi_so_biet`. `KHOI_DAU` KHÔNG là lật. Các lật của MỘT chuỗi luân phiên chiều. Nhãn trên ô: "đảo chiều swing (xấp xỉ)", không "xu hướng chính".
- **Ghép đoạn** `ghep_cap(lat_a, lat_b, w)` (hàm THUẦN; đoạn `Doan` mang `lead`, `chieu`, `k_mo`/`ngay_mo`, `ket_qua ∈ {xac_nhan, khong_xac_nhan, dang_cho}`, `k_ket`/`ngay_ket`, `tre = k_ket − k_mo`, `ly_do`). Quét từng hàng `k` của bảng đã căn; ở mỗi `k`, theo ĐÚNG thứ tự: (1) đoạn đang mở có `k − k_mo > w` → `khong_xac_nhan`, `ly_do = het_han`; (2) chuỗi `lead` lật lại (ngược chiều đoạn) → đoạn đóng `khong_xac_nhan`, `ly_do = lead_dao_chieu`; (3) chuỗi kia lật NGƯỢC chiều đoạn → đóng `khong_xac_nhan`, `ly_do = ben_kia_nguoc`; (4) chuỗi kia lật CÙNG chiều (và `k − k_mo ≤ w`) → `xac_nhan`, `ngay_ket` = ngày MUỘN hơn trong hai ngày phá = hôm nay (= `confirmed_ts`), `tre = k − k_mo`; (5) mỗi lật CHƯA dùng ở bước 1–4: nếu không có đoạn mở và lật CHƯA dùng gần nhất của chuỗi kia cùng chiều nằm trong `w` hàng → `xac_nhan` ngay (lead = chuỗi kia), nếu không → mở đoạn `dang_cho` (lead = chuỗi vừa lật); hai chuỗi lật cùng chiều cùng ngày → chuỗi A mở, chuỗi B xác nhận ở bước 4 cùng hàng, `tre = 0`, `lead` ghi `dong_thoi`. Mỗi lật dùng tối đa MỘT đoạn. Đối xứng: đổi A↔B ra cùng trạng thái, chỉ `lead` đổi nhãn.
- **Trạng thái cặp tại hàng `t`:** lấy ĐOẠN MỚI NHẤT có `k_mo ≤ t`; một đoạn mà `k_ket > t` đọc như `dang_cho`; `chua_du` khi chưa có lật nào ở cả hai chuỗi (hay một chuỗi chưa đọc được). Bốn giá trị: `xac_nhan` · `khong_xac_nhan` · `dang_cho` · `chua_du`. `xac_nhan` và `khong_xac_nhan` GIỮ tới khi một lật mới mở đoạn kế (không hết hạn tự động).
- ⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** *"lấy ĐOẠN MỚI NHẤT có `k_mo ≤ t`"* đã bị THAY bởi S4 của khối `### SỬA ĐO 39` ở cuối mục này (BƯỚC 310, 01/12/2026): lấy đoạn được TẠO sau cùng (`k_tao ≤ t`). Khối ấy nói *"Khi chữ ở khối này khác chữ ở trên, khối này thắng"*.
- **Không vẽ lại:** trạng thái tại `t` chỉ dùng lật có `chi_so_biet ≤ t` và đếm hàng tới `t`; hết hạn là hàm của số hàng, không của đồng hồ. Gác chính: với MỌI `t`, cắt cả hai bảng ở `t`, chạy lại phần 1 RỒI `ghep_cap`, phải ra đúng trạng thái như chạy đủ rồi đọc tại `t`, không dung sai. Đây là phép thử của HÀM, không chứng minh nguồn không sửa số cũ.
- **Ví dụ làm tay** (chuỗi tổng hợp, `w = 3`, 16 hàng `p1…p16`, lật A↓p2 · B↓p4 · A↑p7 · B↑p12 · B↓p14 · A↓p15; bản tham chiếu viết nháp ngoài repo khớp): E1 xác nhận ở p4 (`tre` 2, lead A); E2 mở p7 và hết hạn ở p11 (`het_han`); E3 mở p12 (lật A↑ ở p7 đã cũ 5 hàng > 3 nên KHÔNG tính) và đóng `lead_dao_chieu` ở p14; E4 mở p14, xác nhận p15 (`tre` 1, lead B). Cùng chuỗi lật với `w = None`: E2 xác nhận ở p12 (`tre` 5, lead A), E3 không mở; E1 và E4 như trên. Bài học viết vào test: một ô của lưới `w` đổi số đoạn và nhãn, nên MỌI ô phải báo.


### Bảng đã ký (đặc tả mục 4, M1–M5; không có kết cục K0/A/B/C: chỉ có bảng)

Mô tả thuần: **không lợi nhuận, không so với lệnh ảo, không hồi quy trạng thái lên lợi suất.** Lệnh sinh số: `tools/mo_ta_dow_hai_chi_so.py` (Lát 3).

| # | Đại lượng | Có thể nói | KHÔNG thể nói |
|---|---|---|---|
| M1 | số lật mỗi chuỗi; bảng từng lật (ngày biết, chiều) | hai chuỗi có bao nhiêu lần đảo chiều swing, từng ngày một | số lật là "ít" hay "nhiều" so với thị trường khác; lật có đúng |
| M2 | số đoạn; `xac_nhan` / `khong_xac_nhan` / `dang_cho` ở mỗi `w`; mỗi `tre` (phiên) | độ trễ giữa hai lần phá đã gặp; ô `w` nào đổi nhãn đoạn nào | tỷ lệ xác nhận "thật" của thị trường; `w` nào đúng |
| M3 | tỷ lệ HÀNG ở mỗi trạng thái, mỗi `w`; số lần đổi trạng thái | ô nằm ở trạng thái nào lâu nhất trong 9,24 năm | rằng trạng thái nào "hay" hơn; 2.307 hàng KHÔNG phải 2.307 quan sát (trạng thái giữ nên cực tương quan; mẫu hiệu dụng ≈ số đoạn) |
| M4 | khoảng cách (phiên) từ mỗi lật và mỗi đổi trạng thái tới ngày hiệu lực kỳ rà soát rổ gần nhất; so với tỷ lệ HÀNG nằm trong ±3 phiên quanh các ngày ấy (nền "ngẫu nhiên") | lật có hay rơi quanh ngày đổi rổ trong mẫu này | rằng đổi rổ GÂY ra lật; ±3 là quy ước, báo cả ±1 và ±5 |
| M5 | M1–M3 cho cặp **VN30–VN100**; cùng ATR, `w`, cửa sổ | nếu M2/M3 hai cặp na ná nhau thì ô VN30–VNMidcap chưa cho thêm gì hơn cặp gần như trùng | rằng VNMidcap "có thông tin"; chênh lệch có thể chỉ là nhiễu của rổ nhỏ |

**Ngày hiệu lực kỳ rà soát rổ (M4).** Nguồn: HOSE, *Ground Rules for Management of the HOSE-Index Series* v4.0: thay đổi hiệu lực thứ Hai đầu tiên của tháng 2 · 5 · 8 · 11; đổi thành phần chỉ ở kỳ tháng 2 và tháng 8 (số 2026 đọc lại ở mục *Đọc lại lúc ký*). **Bản v4.0 hiệu lực từ 03/2025 và các bản cũ chưa được đọc**, nên **mọi ngày trước 03/2025 phải lấy từ thông báo của HOSE, từng ngày một kèm đường dẫn, lưu ở `docs/ngay-ra-soat-ro-hose.json`**; ngày nào không tìm được thì M4 BỎ phần mẫu đó và nói. Thay đổi NGOÀI kỳ (ví dụ DGC rời VN30 ngày 13/05/2026) ghi riêng, không tính vào lịch. Bản PDF đã đọc là bản dịch lẫn chú thích của người soát: đối chiếu với bản chính thức lúc Lát 3 (không phải lúc ký).

⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** câu *"mọi ngày trước 03/2025 phải lấy từ thông báo của HOSE, từng ngày một kèm đường dẫn"* đã bị THAY bởi S1 của khối `### SỬA ĐO 39` (BƯỚC 310, 01/12/2026; người dùng chọn phương án (a) 28/11/2026): ngày lấy từ bài báo đưa tin KẾT QUẢ của từng kỳ, M4 mang nhãn "nguồn thứ cấp", và thứ M4 đọc là `docs/ngay-ra-soat-ro-hose.json`. Khối ấy thắng.

**Cỡ mẫu (nói thẳng) và quy tắc đọc ký trước.** ƯỚC LƯỢNG, chưa đo: kỳ vọng khoảng **3** đảo chiều chính trong 9,24 năm mỗi chuỗi (`0,287` mỗi năm × 9,24 = `2,65`; số tác giả repo ngoài tự báo, áp lên Việt Nam chưa kiểm). Định nghĩa lật ở đây (CHoCH swing, k = 4) LỎNG hơn luật của repo ấy nên số thật có thể lớn hơn; **cố ý KHÔNG chạy phần 1 trên hai chuỗi để đếm** (làm vậy là nhìn số mô tả trước khi ký ĐO). Với n lật như thế: 3/3 đoạn xác nhận vẫn tương hợp với xác suất xác nhận thật từ **0,292** tới 1 (khoảng Clopper–Pearson hai phía 95%, cận dưới = 0,025^(1/n); n = 5 → 0,478; n = 10 → 0,692; số đọc lại ở mục *Đọc lại lúc ký*). **Quy tắc đọc, ký trước:**
- n lật < 5 mỗi chuỗi → chỉ LIỆT KÊ từng sự kiện, không tỷ lệ, không trung vị.
- 5 ≤ n < 30 → đếm và liệt kê; KHÔNG khoảng tin cậy "95%" cho tỷ lệ.
- Không so được `w` này với `w` kia, hay VNMidcap với VN100, bằng phép thống kê nào.
Đó là kết cục BÌNH THƯỜNG của đo này (kết cục `insufficient-evidence` của tìm-repo `TR2` mục 4), không phải thất bại của việc dựng.

**Đối chứng của máy đo (trượt thì DỪNG, KHÔNG ghi kết quả vào STATE):** (i) cặp tự ghép VN30–VN30 → mọi đoạn `xac_nhan`, `tre = 0`; (ii) đổi A↔B cho cùng M2/M3; (iii) bất biến khi cắt (mục *Không vẽ lại*) xanh trên dữ liệu thật; (iv) ca đã biết: mỗi lật tái dựng tay từ bảng giá (trên 3 lật, đọc `close` quanh ngày biết) khớp từng dòng; (v) băm CSV trước và sau bằng nhau; (vi) lật VN30 từ nguồn iBoard và VNDirect đặt cạnh nhau, ghi chỗ khác (nhạy với nguồn).


### Nhãn của con số (BƯỚC 299, từ ĐO 38) và phần KÝ
Cách đọc nhãn: mục *Nhãn của con số* ở phần mở đầu tệp. ĐO này KHÔNG có K0/A/B/C nên không có "dòng kết cục": mọi con số lượt chạy báo ra mang một trong ba nhãn, và **không số nào của ĐO này được dùng để phán một luật, một ngưỡng hay một tín hiệu**. Mã `M1` · `M2` · `M3` · `M4` · `M5` TRÙNG với tên M1–M5 của bảng trên.

**Đã khai (phần KÝ):**
- **M1** số lật mỗi chuỗi VN30 · VNMidcap (CHoCH cấp swing, ATR (2, 4), `la_chi_so=True`, nguồn VNDirect, từ 2017-08-24 tới ngày chung muộn nhất lúc chạy) và bảng từng lật (ngày biết, chiều); ngưỡng đọc: n < 5 mỗi chuỗi chỉ liệt kê, không tỷ lệ (người dùng)
- **M2** số đoạn, số `xac_nhan` · `khong_xac_nhan` · `dang_cho` ở MỖI `w ∈ {0, 5, 10, 21, None}` và mỗi độ trễ `tre` (phiên) của cặp VN30–VNMidcap; ngưỡng đọc: 5 ≤ n < 30 đếm và liệt kê, không khoảng tin cậy, không so `w` này với `w` kia (người dùng)
- **M3** tỷ lệ HÀNG của bảng đã căn (giao ngày hai chuỗi) ở mỗi trạng thái và số lần đổi trạng thái, ở mỗi `w`, cặp VN30–VNMidcap; ngưỡng đọc: mẫu hiệu dụng ≈ số đoạn, không số hàng, không trạng thái nào được gọi là "hay" (người dùng)
- **M4** khoảng cách (phiên) từ mỗi lật và mỗi đổi trạng thái tới ngày hiệu lực kỳ rà soát rổ gần nhất, so với tỷ lệ hàng nằm trong ±3 phiên quanh các ngày ấy; ±1 và ±5 báo kèm; ngày trước 03/2025 lấy từ thông báo HOSE từng ngày, ngày không tìm được thì BỎ phần mẫu đó và nói (người dùng)
- **M5** M1 · M2 · M3 lặp cho cặp VN30–VN100 với cùng ATR (2, 4), cùng `w`, cùng cửa sổ; chuẩn so: cặp VN30–VNMidcap của M2 · M3; ngưỡng đọc: "na ná" chỉ là mô tả, không phép kiểm thống kê nào (người dùng)

**Báo kèm (khai trước là báo kèm; không quyết định gì, không dùng để đổi tiêu chí):**
- **B1** M4 ở cửa sổ ±1 và ±5 phiên (M4 chính ở ±3)
- **B2** đối chứng (vi): các lật VN30 từ iBoard và từ VNDirect đặt cạnh nhau, chỗ khác nhau (độ nhạy với nguồn)
- **B3** các dòng dữ kiện của Lát 1 in ra (nguồn, số hàng, ngày đầu và cuối, tỷ số hai chuỗi), vì chúng là số của dữ liệu lúc chạy chứ không của phép đo

**Sau khi nhìn (không mã):** *Không có* ở lúc ký. Số của DỮ LIỆU đã đọc lúc ký (mục *Đọc lại lúc ký*) và báo cáo dữ liệu 22/11/2026 không phải số của phép đo; chúng đứng ở mục *Đã thấy trước khi ký*.


### Điều chưa kiểm (đặc tả mục 8; mỗi điều được kiểm lại hay giữ nguyên ở đây)
1. **Chưa chạy phần 1 trên VN30/VNMidcap/VN100** (cố ý, để ĐO 39 khai trước): không biết số lật thật (ước ≈ 3 chỉ là ước lượng từ repo ngoài), không biết số đoạn, và ATR (2, 4) có cho tín hiệu hợp lý trên chỉ số hay không. **Xác nhận lúc ký:** BƯỚC 306 KHÔNG chạy phần 1 trên hai chuỗi chỉ số (làm vậy là nhìn số của ĐO 39 trước khi ký); `git grep` ở mục *Đã tra trùng* cho 0 dòng mã nhắc VNMidcap.
2. **Chưa kiểm** chuỗi `VNMID` của VNDirect đúng là VNMidcap của HOSE: chỉ nhất quán chéo nguồn (iBoard × 1000 / VNDirect nằm trong 0,9913–1,0098); ba API có thể chung gốc. Luật "rổ rời nhau mỗi ngày" lấy từ bản dịch v4.0 có chú thích người soát; bản hiện hành sau lần tái cấu trúc 10/2026 và bộ "Specific Index Rules" CHƯA đọc.
3. **Chưa kiểm** nguồn có sửa `close` cũ giữa hai lượt kéo hay không (báo cáo dữ liệu: một lần quét): "không vẽ lại" là tính chất của HÀM, không của dữ liệu. Độ nhạy giữa các nguồn chỉ được đo ở đối chứng (vi) và B2.
4. **Lịch:** điểm "24/11/2026 thiếu ở `NGAY_NGHI`" của đặc tả ĐÃ được BƯỚC 298 sửa (đọc lại lúc ký: `True`). Còn mở: `PHU_TOI = 2026-12-31`, nên nhãn độ tươi là `CHUA_BIET` từ 01/01/2027 nếu không ai thêm bảng 2027; phần 2 không phụ thuộc vào nó (không có nến thì không có hàng).
5. **Ngày hiệu lực kỳ rà soát trước 03/2025** chưa đọc thông báo HOSE gốc; các ngày 02/02, 04/05, 03/08, 02/11/2026 là phép TÍNH theo luật v4.0 (chỉ 03/08 có bài báo khớp theo đặc tả; 04/05 và 02/11 chưa đối chiếu thông báo). Việc ấy ở Lát 3.
6. **Chưa đo** thời gian mở app với hai lượt kéo mạng thêm (ƯỚC LƯỢNG vài giây, Lát 4 đo bằng lệnh); chưa đo cỡ dòng mã thật (cỡ ở mục *Các lát* là ước lượng); chưa kiểm ba nguồn công khai còn chạy sau 22/11 (endpoint riêng của công ty chứng khoán, không điều khoản công bố).
7. **Điều đặc tả chưa nêu, thấy ở BƯỚC này (27/11/2026): cột `high`/`low`.** `cau_truc_gia.chuan_bi_nen` BẮT BUỘC các cột `time · high · low · close` (thiếu thì `ValueError`), và ATR14 dùng `high − low`; nhưng bảng ba CSV thô của báo cáo dữ liệu chỉ lưu `time · close · volume` (dụng cụ của báo cáo bỏ `open · high · low`). Đã kiểm MỘT phần: VNDirect trả `high`, `low` thật của VN30 và VNMID trên 37 phiên gần nhất (xem *Đã thấy trước khi ký*). **CHƯA kiểm** cho toàn 2.307 hàng (`high == low` ở phiên cũ, hay `high`/`low` bị điền bằng `close`, làm ATR sai hay bằng 0) và chưa kiểm cho iBoard/VPS. Lát 1 PHẢI đọc `high`/`low` thật, kiểm hình dạng (`low ≤ close ≤ high`, tỷ lệ phiên `high == low`) và nói thẳng nếu chuỗi cũ thiếu; nếu VNDirect cũ thiếu `high`/`low` thì ĐO 39 dừng và hỏi người dùng (không điền bằng `close`).
   ⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** câu *"CHƯA kiểm cho toàn 2.307 hàng"* hết đúng từ BƯỚC 307 (28/11/2026): VNDirect cho `high`/`low` THẬT trên cả cửa sổ của ba chuỗi (cửa sổ khi đó 2.311 hàng, 0 hàng `h == l == c`, 0 hàng `h < l`; `grep -n "trên cả 2.311 hàng" docs/STATE.md`).
8. **Mức duyệt của chi tiết:** người dùng duyệt đặc tả ở mức tổng (23/11 *"đồng ý"* và 25/11 *"duyệt"* cho năm khuyến nghị); các tham số chi tiết (±3 phiên là nền ngẫu nhiên của M4, quy tắc cỡ mẫu, năm ô `w`, bảng ghép đoạn) do đặc tả viết và leader chuyển, người dùng không đọc từng ô. Nên nhãn `(người dùng)` ở phần KÝ là nhãn của HƯỚNG và của năm đại lượng, không bảo đảm người dùng đã đọc từng ngưỡng; đây là chỗ để leader hay người dùng chỉnh TRƯỚC Lát 1 nếu muốn.
9. **Không xét:** hai chuỗi ngành, UPCoM, HNX (báo cáo dữ liệu thấy tương quan thấp hơn nhưng chưa là "thông tin hơn"); phần thay CHoCH bằng nhãn thủy triều (khuyến nghị 1, lựa chọn (b)); bán khống; hồi quy trạng thái lên lợi suất (cấm).


### Các lát (đặc tả mục 6; mỗi lát một PR riêng, năm cổng, đột biến cho tới khi mọi phát đỏ; số BƯỚC do leader cấp; cỡ là ƯỚC LƯỢNG thô lấy phần 1 làm thước)
| Lát | Việc | Tệp | Xong khi |
|---|---|---|---|
| **0** (không mã) | Ký ĐO 39 ở commit RIÊNG; sửa `docs/LO-TRINH.md` (*Danh sách chờ* khoản 4 và B7) | `docs/TIEU-CHI-DOC-TRUOC.md`, `docs/LO-TRINH.md` | BƯỚC 306 (mục này); mục ĐO 39 có `**Đã tra trùng:**`; sổ tay có mục HỎI THẬT; một PR văn bản |
| **1** | Dữ liệu sạch và chế độ chỉ số của phần 1 (thang ×1000 có cổng độ lớn, tên mã theo nguồn, VPS trùng bị loại, ngày cuối lệch, nguồn thiếu, nến cuối chưa đóng; `la_chi_so=False` mặc định cho cổ phiếu đúng từng byte; dung sai 0,005 điểm; đọc `high`/`low` thật, điểm 7 ở trên) | `chuoi_chi_so.py` (mới, thuần, `http` truyền vào), `cau_truc_gia.py` (thêm `la_chi_so=False`), `tests/test_chuoi_chi_so.py`, thêm vào `tests/test_cau_truc_gia.py` | in được (không trạng thái) các dòng dữ kiện: nguồn, số hàng, ngày đầu/cuối, tỷ số hai chuỗi; ƯỚC LƯỢNG 200 dòng mã + 400 dòng test |
| **2** | `dow_hai_chi_so.py`: `ghep_cap`, `trang_thai_cap_tai`, hiển thị; chưa dữ liệu thật; bảng ví dụ làm tay từng hàng; đối xứng A↔B; một-đối-một; bất biến khi cắt trên chuỗi dựng tay ĐI QUA phần 1; gác nhập và lời | `dow_hai_chi_so.py`, `tests/test_dow_hai_chi_so.py`, `tests/test_dow_hai_chi_so_buc_tuong.py` | cả hai gác xanh; ví dụ làm tay xanh; ƯỚC LƯỢNG 250 dòng mã + 500 dòng test |
| **3** | Dụng cụ đo + MỘT lượt chạy dưới văn bản này | `tools/mo_ta_dow_hai_chi_so.py`, `docs/ngay-ra-soat-ro-hose.json`, `docs/do39-ket-qua.json`, `tests/test_mo_ta_dow_hai_chi_so.py` | đối chứng (i)–(vi) xanh; bảng khớp JSON; kết quả ghi `docs/STATE.md` theo ba khối của BƯỚC 299 (`**Kết quả ĐO 39:**`); dụng cụ không nhập `do_dow_cau_truc`; ƯỚC LƯỢNG 300 dòng mã + 400 test |
| **4** | Ô trên app (khối `DOW2-…`), chân khối khớp JSON và nêu "ĐO 39" | `app.py`, `tests/test_dow_hai_chi_so_app.py` | bốn nhãn × màu; "Không đọc được" khi mất chuỗi; chụp `http://localhost:8511/` ở ba tình huống; thời gian mở lần đầu đo bằng lệnh; ƯỚC LƯỢNG 120 dòng + 250 test |

⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** ở hàng **3** của bảng trên, *"ƯỚC LƯỢNG 300 dòng mã + 400 test"* chỉ là ước lượng lúc ký và đã sai; đo 04/12/2026: `tools/mo_ta_dow_hai_chi_so.py` có 829 dòng không rỗng và không phải chú thích (`grep -cvE "^\s*(#.*)?$" tools/mo_ta_dow_hai_chi_so.py`), `tests/test_mo_ta_dow_hai_chi_so.py` có 220 test (`./.venv/Scripts/python.exe -X utf8 -m pytest tests/test_mo_ta_dow_hai_chi_so.py --collect-only -q` → `220 tests collected`).

Thứ tự đặt Lát 3 TRƯỚC Lát 4 (ngược phần 1) vì chân khối của ô phải mang con số của ĐO 39. Mỗi lát tự khai phần luật của nó; chỉ Lát 0 chạm tệp luật (`docs/TIEU-CHI-DOC-TRUOC.md`, `docs/LO-TRINH.md`). Lát 1 chạm `cau_truc_gia.py` nhưng không đổi hành vi cổ phiếu; `pha_wyckoff.py` và `muc_fibonacci.py` không đổi. Việc này **không làm chậm** các mốc sản phẩm A/B/C đang chờ ở `docs/LO-TRINH.md` (đặc tả mục 7 câu 3): nó là hàng B7, ngoài lịch 30/11/2026 của giai đoạn B.


### Sổ tay NotebookLM
BƯỚC 306 đổi luật (`docs/TIEU-CHI-DOC-TRUOC.md`, `docs/LO-TRINH.md`) nên hỏi THẬT: mục `BƯỚC 306` của `docs/soat-notebooklm.json` ghi `cau_hoi` nguyên văn, kết quả và cách tự kiểm; mục `ĐO 39` là bản sao của nó (gác `tests/test_soat_notebooklm.py::test_MOI_PHEP_DO_da_ky_deu_co_mot_dong_trong_so` đòi một dòng khoá cho mỗi ĐO). ĐO này không nêu kết quả của câu hỏi ấy.


### Điều ĐO này KHÔNG làm
Không chạy phần 1 trên VN30 · VNMidcap · VN100 và không đọc một lật nào; không đổi `cau_truc_gia.py`, `app.py`, `NGUYEN-TAC-DO-LUONG.md` hay `CLAUDE.md` (BƯỚC 306 là văn bản); không đọc lợi nhuận, không so với lệnh ảo, không hồi quy trạng thái lên lợi suất; không mở `CHO_PHEP_DOC_KET_QUA_THAT`; không thêm ô `w`, không đổi ATR, không đổi nguồn sau khi thấy số; không đưa ô vào điểm, kế hoạch, lệnh hay bộ lọc; không nói gì về xu hướng chính của Dow hay về thị trường nào ngoài hai chuỗi chỉ số này; không sửa ĐO 38 hay một ĐO nào trước nó.


### Lượt chạy (Lát 3, sau BƯỚC 306)
MỘT lần, bằng dụng cụ của Lát 3, trên cây làm việc bằng `origin/main` sau khi Lát 1 và Lát 2 đã vào `main` và sau khi lượt chạy chính thức ĐO 38 (BƯỚC 304) đã xong. Kết quả ghi vào `docs/STATE.md` (ba khối *Đã khai · Báo kèm · Sau khi nhìn*, mở bằng `**Kết quả ĐO 39:**`, kèm `**Khai ở commit:**` và `**Chạy trên origin/main:**` theo BƯỚC 299) và `docs/do39-ket-qua.json`; không viết lại tiêu chí.

### SỬA ĐO 39 — BƯỚC 310 (01/12/2026): LÀM RÕ 28/11/2026, TRƯỚC LƯỢT CHẠY DUY NHẤT (BƯỚC 311)

> **Văn bản ký 27/11/2026 ở trên GIỮ NGUYÊN từng chữ; không dòng nào bị sửa** (kiểm bằng `git diff`: toàn dòng thêm, ở cuối mục này, không tạo tiêu đề `## ĐO` thứ hai). Khối này THAY các câu nêu tên ở S1–S4 và ĐIỀN các chỗ chữ ký im lặng ở S5; điều khoản không nêu tên giữ nguyên; câu hỏi, vùng dữ liệu, bảng M1–M5, năm ô `w`, ATR (2, 4), nguồn VNDirect, một lượt chạy duy nhất KHÔNG đổi. **Khi chữ ở khối này khác chữ ở trên, khối này thắng.** Tên *"Làm rõ 28/11"* là tên người dùng chọn (*"Đầu bước 309 thêm đoạn 'Làm rõ 28/11' vào ĐO 39, commit riêng và trước lượt chạy."*, 28/11/2026, sau đó leader dời từ BƯỚC 309 sang BƯỚC 310 vì BƯỚC 309 đã xong; phần cốt lõi, commit riêng và trước lượt chạy, không đổi). Khối mang tiêu đề `### SỬA ĐO 39` vì mục *Nhãn của con số* (đoạn *Sửa sau khi thấy số đối chứng*) nói khối ấy là con đường DUY NHẤT được phép sửa, chỉ trước khi số chính được đọc, theo khuôn tiền lệ `### SỬA ĐO 34`. Viết TRƯỚC lượt chạy duy nhất (BƯỚC 311; BƯỚC 310 không chạy lệnh chính thức).

**Các điều khoản bị thay hay điền (mỗi điều một dòng: chữ cũ, chữ mới, hướng).**
- S1. M4, nguồn ngày hiệu lực kỳ rà soát: *"mọi ngày trước 03/2025 phải lấy từ thông báo của HOSE, từng ngày một kèm đường dẫn"* (mục *Ngày hiệu lực kỳ rà soát rổ (M4)*), *"ngày trước 03/2025 lấy từ thông báo HOSE từng ngày"* (dòng **M4** của *Đã khai*), *"các ngày 02/02, 04/05, 03/08, 02/11/2026 là phép TÍNH theo luật v4.0"* (*Điều chưa kiểm* khoản 5), và bullet *Ngày hiệu lực kỳ rà soát 2026* của mục *Đọc lại lúc ký* (thứ Hai đầu tiên của tháng 2 · 5 · 8 · 11, bốn ngày tính bằng lệnh) → ngày lấy từ bài báo đưa tin KẾT QUẢ của từng kỳ, ở MỌI ngày; ba kỳ chỉ có bài DỰ BÁO (2020-11-02, 2022-02-07, 2024-05-03) KHÔNG đếm; M4 mang nhãn "nguồn thứ cấp"; thứ M4 đọc là tệp `docs/ngay-ra-soat-ro-hose.json`, không phải danh sách ngày 2026 do luật v4.0 tính — **Hướng:** nới
- S2. Luật "dùng" của lật: *"Mỗi lật dùng tối đa MỘT đoạn."* (mục *Luật trạng thái ghim*, gạch **Ghép đoạn**) → rule U2: một lật chỉ "đã dùng" khi thuộc một đoạn còn mở hay `xac_nhan`; lật của đoạn đã đóng `khong_xac_nhan` (mọi `ly_do`) trở về RẢNH cho bước 5, nên MỘT lật có thể thuộc một đoạn đóng `khong_xac_nhan` rồi thuộc thêm một đoạn khác — **Hướng:** nới
- S3. Hai chuỗi lật NGƯỢC chiều cùng một hàng (chữ ký chỉ nói ca hai chuỗi lật CÙNG chiều cùng ngày, và để bước 5 mở một đoạn chờ cho mỗi lật) → ghi MỘT đoạn `khong_xac_nhan` "trái chiều" (`ly_do = ben_kia_nguoc`, `tre = 0`, `lead = dong_thoi`, `chieu` rỗng), đóng ngay, không mở đoạn chờ; cả hai lật rảnh sau đó — **Hướng:** trung tính
- S4. Trạng thái cặp tại hàng `t`: *"lấy ĐOẠN MỚI NHẤT có `k_mo ≤ t`"* → lấy đoạn được TẠO sau cùng (`k_tao ≤ t`), vì ca `w = 5`, A↓2 · B↑3 · B↓4 cho một đoạn `xac_nhan` tạo ở hàng 4 mang `k_mo` = 2 trong khi đoạn `lead_dao_chieu` đóng cùng hàng mang `k_mo` = 3 — **Hướng:** trung tính
- S5. Các chỗ chữ ký IM LẶNG (mục *Các định nghĩa chốt*, điều 2 đến 19 dưới đây) → định nghĩa ghi ở đó; không điều nào thay một câu đã ký — **Hướng:** trung tính

**Người chốt:** NGƯỜI DÙNG, 28/11/2026, cho S1 (phương án (a)), S2 (U2) và S3 (trái chiều) — nguyên văn ở mục *Quyết định nguyên văn* dưới đây. LEADER/PHIÊN CON, không phải người dùng, cho S4, S5 và mọi định nghĩa còn lại, theo câu uỷ quyền của người dùng 28/11/2026 (nguyên văn dưới đây); người dùng không đọc từng điều ấy.

**Đã thấy:** chỉ DỮ LIỆU của tệp ngày đổi rổ (ngày, nguồn, số dòng theo nguồn; mục *Số của tệp và ngày đổi rổ*) và số của dữ liệu đã nêu ở *Đã thấy trước khi ký*. KHÔNG có số đo nào của chuỗi chỉ số (mục *Chưa ai thấy số đo nào*).

**Chưa đọc gì:** số chính của ĐO 39. Chưa ai thấy một lật, một đoạn, một trạng thái hay một độ trễ nào của VN30, VNMidcap hay VN100: phần 1 (`cau_truc_gia`) chưa từng chạy trên ba chuỗi ấy; `ghep_cap` và dụng cụ chỉ chạy trên bảng TỔNG HỢP và chuỗi dựng tay; BƯỚC 309 không đọc một nến thật. Kiểm bằng lệnh ở mục *Chưa ai thấy số đo nào*.

⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** câu *"Chưa đọc gì: số chính của ĐO 39"* hết đúng từ BƯỚC 311 (02/12/2026): lượt chạy chính thức duy nhất `--chinh-thuc` đã đọc số chính; bản ghi `docs/do39-ket-qua.json` (commit `7ca2fd98432682970e3dcf8b8d60c9036f656a62`), kết quả ở `docs/STATE.md` mục `**Kết quả ĐO 39:**`.

**Commit tới origin/main:** `6354a2e512e40cc7945e295edec1a2125a4b85d7` (BƯỚC 306, ngày 27/11/2026: commit KÝ ĐO 39, đã tới `origin/main`; kiểm: `git merge-base --is-ancestor 6354a2e512e40cc7945e295edec1a2125a4b85d7 origin/main` mã thoát 0). Khối này tới `origin/main` TRƯỚC lượt chạy: cửa của dụng cụ (điều 3 và điều 4a) đòi thân ĐO 39 ở `origin/main` nêu lệnh chính thức và bằng thân ở cây làm việc.

**Ghi nhận trung thực, giữ nguyên sau khi duyệt.** Hai khoản S1 và S2 NỚI so với bản ký: nhiều khe ngày đổi rổ đếm được (S1) và một lật có thể ghép lại sau khi đoạn trước của nó thất bại (S2). Đạt-sau-khi-đổi-luật không phải bằng chứng máy đo tốt hơn (Quy tắc 1, chiều nới); mọi con số của lượt chạy được đọc *dưới văn bản đã sửa* này, và M4 mang nhãn "nguồn thứ cấp": ngày đổi rổ của nó chưa được đối chiếu với thông báo của HOSE. ĐO 39 không có kết cục K0/A/B/C nên không có nhãn nào được đổi theo khối này. Luật đầu tệp (*"Mỗi mục dưới đây phải được người dùng chốt trước khi lượt chạy tương ứng bắt đầu"*): người dùng chốt ĐO 39 ở mức tổng (*Điều chưa kiểm* khoản 8); ba điều S1–S3 do chính người dùng duyệt, còn các điều LEADER/PHIÊN CON (S4, S5 và mục *Các định nghĩa chốt*) người dùng chưa đọc từng điều: đó là chỗ để người dùng chỉnh TRƯỚC lượt chạy nếu muốn. Bất biến 7: các điều trên được chọn SAU khi thấy dữ liệu NGÀY đổi rổ nhưng TRƯỚC khi thấy bất kỳ số đo nào của chuỗi chỉ số; điều bị cấm là chỉnh theo số đo.

**Quyết định nguyên văn.**
- Người dùng, 28/11/2026, trả lời *"duyệt"* cho ba khuyến nghị leader chuyển (hai chỗ luật ghép đoạn mà chữ ký chưa nói, thấy ở BƯỚC 308): (1) *"Chọn U2"*; (2) *"Ghi một đoạn 'không xác nhận — trái chiều', trễ 0, đóng ngay, không mở đoạn chờ"*; (3) *"Bước 308 ghi vào STATE, mã và test. Đầu bước 309 thêm đoạn 'Làm rõ 28/11' vào ĐO 39, commit riêng và trước lượt chạy."*
- Người dùng, 28/11/2026, trả lời *"duyet"* (không dấu, nguyên văn) cho câu hỏi M4 của leader, phương án (a): *"tính ngày lấy từ bài báo đưa tin kết quả, bỏ 3 bài dự báo; M4 ghi nhãn 'nguồn thứ cấp'"*. Nó thay cách đọc chặt của leader (BƯỚC 309: chỉ nguồn `hose` đếm trước 2025-03-01).
- Câu uỷ quyền của người dùng, 28/11/2026, lúc vắng mặt cả buổi chiều: *"Tôi đồng ý và giao toàn quyền quyết định cho bạn. Đừng làm tôi thất vọng."* Nó là cơ sở cho các điều ghi LEADER/PHIÊN CON; nó KHÔNG phải sự chấp thuận từng điều ấy của người dùng.
- Người dùng, 01/12/2026: *"310 + soi Graphify ngay (Recommended)"*. Câu này chỉ nói THỜI ĐIỂM giao BƯỚC 310, không nói gì về nội dung khối này.

**Các định nghĩa chốt (chép từ `docs/STATE.md` BƯỚC 308 mục *Quyết định* và BƯỚC 309 mục C; nhãn: NGƯỜI DÙNG hay LEADER/PHIÊN CON).**
1. (NGƯỜI DÙNG) U2 và trái chiều: đúng như S2 và S3. (LEADER) Hệ quả: cả hai lật của đoạn trái chiều đều RẢNH sau đó ("lật kế tiếp bắt đầu mới" nghĩa là *không có đoạn mở*, không phải *lật bị bỏ*).
2. (LEADER, BƯỚC 308) `ngay` là tham số từ khoá BẮT BUỘC của `ghep_cap` (ngày của mọi hàng bảng đã căn; `len(ngay)` là số hàng). Đoạn còn mở sau hàng cuối của bảng giữ `dang_cho` với `k_ket` và `ngay_ket` rỗng; `het_han` chỉ ghi khi hàng `k_mo + w + 1` CÓ trong bảng (M2 đếm `dang_cho`; một đoạn chưa hết hạn mà đếm là `khong_xac_nhan` thì sai).
3. (LEADER, BƯỚC 308) Chân khối của ô (câu *"không dự báo …"*, số ĐO 39) nằm ở Lát 4, không trong `dow_hai_chi_so.py`, vì chữ ký cấm cụm "dự báo" trong chuỗi hiển thị của mô-đun.
4. (PHIÊN CON, BƯỚC 308) Đoạn `xac_nhan` tạo ngay ở bước 5 với lật rảnh cũ mang `k_mo` = hàng của lật CŨ ấy và `tre = k − k_mo`, để `tre` vẫn là độ trễ giữa hai lần phá của M2. Bước 5 lấy lật rảnh GẦN NHẤT cùng chiều của chuỗi kia trong `w` hàng (đọc đúng chữ *"lật CHƯA dùng gần nhất của chuỗi kia cùng chiều"*).
5. (PHIÊN CON, BƯỚC 308) Hai lật của MỘT chuỗi cùng hàng, hay hai lật liền nhau cùng chiều, làm `ghep_cap` nổ `ValueError` (phần 1 không sinh được chúng). Ngày hiển thị là `dd/mm/yyyy`. `hien_thi` từ chối hai lý do kết (`lead_dao_chieu`, `ben_kia_nguoc` có chiều) bằng `ValueError` vì trạng thái đọc được không bao giờ mang chúng.
6. (LEADER, BƯỚC 309) Lệnh chính thức: mục *Lệnh chính thức*. Cửa sáu điều, tách thành chín điều con (4a thân ĐO 39 ở cây làm việc bằng ở `origin/main` · 4b mọi file ghim bằng · 4c mọi file ghim CÓ ở `origin/main`; 6a `docs/do39-ket-qua.json` chưa có ở cây làm việc · 6b chưa có ở `origin/main`); in HẾT điều thiếu, mã thoát 3, không kéo dòng dữ liệu nào.
7. (LEADER) Ghim nguồn: cả ba chuỗi từ **VNDirect**, đủ cửa sổ bắt đầu `2017-08-24`. Chuỗi không từ VNDirect, hay lịch sử ngắn hơn cửa sổ ghim, hay không đọc được: DỪNG, mã thoát 5, không ghi file; `chuoi_chi_so.lay_chuoi` rơi xuống iBoard/VPS khi VNDirect hỏng nhưng lượt chính thức KHÔNG đo trên nguồn khác. Ngày cuối lệch giữa hai chuỗi chỉ được IN ("VN30 có thêm n phiên chưa dùng"), không dừng.
8. (LEADER) Căn bảng theo cặp: mỗi cặp (VN30–VNMidcap; VN30–VN100) căn theo GIAO các ngày TRƯỚC khi phần 1 đọc; lật của VN30 có thể khác giữa hai cặp, dụng cụ in một dòng nói hai bảng lật VN30 có giống nhau không.
9. (LEADER) Tập lật của M4: mọi lật của VN30 và của VNMidcap, mỗi chuỗi riêng (lật một lần, không theo `w`); sự kiện "đổi trạng thái" tính ở cả năm ô `w`.
10. (LEADER) "Đổi trạng thái": `gia_tri` (một trong bốn: `xac_nhan` · `khong_xac_nhan` · `dang_cho` · `chua_du`) khác giữa hàng t−1 và hàng t, t ≥ 1 (hàng 0 là `chua_du`, nên lần rời `chua_du` đầu tiên TÍNH). Đổi `chieu` hay `lead` mà `gia_tri` giữ nguyên KHÔNG tính. Cùng một định nghĩa cho "số lần đổi" của M3 và cho sự kiện của M4.
11. (LEADER) Đọc ký trước, thành mã: n lật < 5 ở MỘT chuỗi của cặp: M1 chỉ liệt kê; M2 không in `ty_le_xac_nhan` và `trung_vi_tre`; **M3 không in tỷ lệ hàng của cặp ấy**, chỉ liệt kê từng khoảng trạng thái (hàng đầu, hàng cuối, ngày, trạng thái, số hàng) và số lần đổi. n ≥ 5 ở CẢ HAI chuỗi: in tỷ lệ hàng kèm số đoạn. M4: n sự kiện được GIỮ < 5 thì chỉ liệt kê khoảng cách, không tỷ lệ. Không khoảng tin cậy, không phép kiểm, không cột hiệu giữa các `w` hay giữa VNMidcap và VN100 ở bất kỳ n nào.
12. (LEADER) M2 báo "trái chiều" và lý do: đoạn trái chiều tính vào `khong_xac_nhan` (điều 1); M2 tách thêm, ở MỖI `w`: số `khong_xac_nhan` theo `ly_do` (`het_han` · `lead_dao_chieu` · `ben_kia_nguoc`) và, trong `ben_kia_nguoc`, số đoạn trái chiều riêng. Danh sách `tre` chỉ của đoạn `xac_nhan`; đoạn khác có `tre` rỗng trong bảng (hàng đóng vẫn có ở `k_ket`).
13. (LEADER) M4, quy tắc hai láng giềng: danh sách kỳ = các dòng `dinh_ky` (dòng `ngoai_ky` bỏ) có `ro` chứa VN30 hay VNMidcap hay `ro` rỗng, theo thứ tự kỳ của tệp. Mỗi kỳ có ngày đặt lên hàng đầu tiên của bảng có ngày ≥ ngày hiệu lực (ngày nghỉ rơi sang phiên kế); kỳ có ngày ngoài [ngày đầu, ngày cuối] của bảng: không có hàng, bỏ; cùng ngày: đếm nếu có một dòng đếm được; hai ngày rơi cùng một hàng: đếm chỉ khi cả hai đếm. **Một hàng t (một lật, một lần đổi trạng thái, hay một hàng nền) chỉ được GIỮ khi khe gần nhất ≤ t VÀ khe gần nhất ≥ t đều có và đều ĐẾM ĐƯỢC.** Kỳ KHÔNG CÓ NGÀY (`ngay_hieu_luc` rỗng) không có hàng, nhưng mọi hàng nằm GIỮA hai khe có ngày kề nó đều BỊ BỎ (láng giềng thật có thể là kỳ thiếu); hai khe ở hai đầu thì giữ (khoảng cách 0). Hàng trước khe đầu và sau khe cuối bị bỏ. Phần mẫu bị bỏ được BÁO (số, khoảng hàng, khoảng ngày) ở mỗi ô M4; không còn hàng nền nào được giữ thì M4 là *"không báo được vì …"*. Một kỳ CÓ ngày nhưng KHÔNG đếm được (S1) vẫn là một khe: nó làm hàng kề nó bị bỏ, không làm khe ấy biến mất.
14. (LEADER) M4, cách đo: khoảng cách = số HÀNG từ hàng t tới khe đếm được gần nhất (hai phía). Nền = tỷ lệ hàng ĐƯỢC GIỮ có khoảng cách ≤ k, k = 3 chính (M4), k = 1 và 5 báo kèm (B1); tỷ lệ của sự kiện (lật, đổi trạng thái) so cùng nền.
15. (LEADER) Đối chứng (i)–(vi), cái nào chặn. (i) VN30 tự ghép ở mọi `w`: số đoạn bằng số lật, mọi đoạn `xac_nhan`, `tre` 0. (ii) đổi A↔B cho đoạn như nhau (chỉ nhãn `lead` đổi), ở mọi `w` và cả hai cặp. (iii) bất biến khi cắt: với MỌI hàng t, cả hai cặp, năm ô `w`, KHÔNG dung sai, phần 1 chạy lại trên đoạn đầu bảng đã căn. (iv) xem điều 16. (v) băm SHA-256 của văn bản CSV chuẩn (`to_csv(index=False, lineterminator="\n")`, trong bộ nhớ; dụng cụ không ghi CSV) của ba bảng gốc và các bảng đã căn, trước và sau MỌI phép tính, bằng nhau. (vi) = B2, **chỉ báo, không bao giờ chặn**: lật VN30 từ iBoard và từ VNDirect trên các ngày chung, khớp = cùng `ngay_biet` và cùng chiều; in khớp / chỉ VNDirect / chỉ iBoard, hay lý do iBoard không dùng được. **Một đối chứng không có gì để kiểm (VN30 không có lật nào; không có đoạn nào; bảng rỗng) KHÔNG xanh: *"không kiểm được"*, mã thoát 4, không file.** (i)–(v) trượt hay không kiểm được: in hết, mã thoát 4, không file.
16. (LEADER) Đối chứng (iv): máy kiểm MỌI lật của cả hai chuỗi chỉ bằng bảng giá: `close` ở hàng biết bằng `gia_dong`; chiều khớp loại mốc bị phá (tăng phá đỉnh, giảm phá đáy) và `close` vượt mốc quá 0,005 điểm đúng chiều; giá của mốc bị phá bằng `close` của bảng ở hàng cực trị của nó (phần 1 chọn cực trị theo đóng cửa, không theo high/low). Chỉ vắng khi một chuỗi không có lật nào (*không kiểm được*); có 1 hay 2 lật thì kiểm hết và nói *"chỉ có n lật"*. Phần "kiểm tay": ba lật CỐ ĐỊNH (đầu, giữa theo chỉ số n // 2, cuối của VN30 trong cặp VN30–VNMidcap), in `close` các hàng k−3…k+1 kèm ngày; việc đọc ấy KHÔNG phải cổng mã: **kết quả chỉ vào STATE sau khi MỘT NGƯỜI đã đọc các dòng in và thấy khớp**; JSON mang `can_nguoi_doc_truoc_khi_vao_STATE: true`.
17. (LEADER) Ba khối kết quả `### Đã khai (M1, M2, M3, M4, M5)` · `### Báo kèm (B1, B2, B3)` · `### Sau khi nhìn` được dựng CHỈ từ dict kết quả (một hàm), nên bảng khớp JSON do cấu tạo. M4 không báo được thì in đúng dòng `**M4** — không báo được vì <lý do>` của BƯỚC 299.
18. (NGƯỜI DÙNG, S1) Luật đếm của M4 (hằng `NGUON_DUOC_DEM` trong dụng cụ): `hose` và `thu_cap` (bài báo đưa tin KẾT QUẢ) đếm ở MỌI ngày; `tinh_theo_luat` đếm từ 2025-03-01; `thu_cap_du_bao` và `khong_tim_duoc` KHÔNG BAO GIỜ đếm. Nhãn: khi bất kỳ khe nào được đếm có `nguon_loai = thu_cap`, M4 và B1 in nhãn **"nguồn thứ cấp"** (ngày đổi rổ lấy từ bài báo, không phải thông báo của HOSE) kèm số khe thứ cấp, và JSON mang `m4.nguon_thu_cap: true` cùng số đó.
19. (NGƯỜI DÙNG, S1) Ba dòng bị loại, gọi tên theo ngày hiệu lực (đặt `nguon_loai = "thu_cap_du_bao"` trong `docs/ngay-ra-soat-ro-hose.json`, không đổi trường nào khác): **2020-11-02** (kỳ `2020-Q4`; báo cáo của một công ty chứng khoán đăng TRƯỚC thông báo của HOSE, ngày DỰ KIẾN) · **2022-02-07** (kỳ `2022-Q1`; bài viết 07/01/2022 là LỊCH DỰ KIẾN) · **2024-05-03** (kỳ `2024-Q2`; bài dự kiến 08/04/2024; thứ Sáu, không khớp luật thứ Hai đầu tháng; chưa thấy bài kết quả nêu ngày). Ba dòng vẫn là khe có ngày (điều 13).

**Lệnh chính thức.** Lệnh sinh số, ghi nguyên văn: `tools/mo_ta_dow_hai_chi_so.py --chinh-thuc`

```bash
./.venv/Scripts/python.exe -X utf8 tools/mo_ta_dow_hai_chi_so.py --chinh-thuc
```

Chỉ đọc cửa, không chạy gì: `./.venv/Scripts/python.exe -X utf8 tools/mo_ta_dow_hai_chi_so.py --kiem-cua`. Cửa kiểm, ở điều 3 của sáu điều, rằng thân ĐO 39 ở `origin/main` nêu nguyên văn dòng lệnh trên. Mã thoát: 0 xong · 2 lỗi đối số · 3 cửa từ chối · 4 đối chứng (i)–(v) trượt hay không kiểm được (không ghi file) · 5 dữ liệu không dùng được (không ghi file). Lượt chạy là BƯỚC 311, MỘT lần; BƯỚC 310 không chạy nó.

**Số của tệp và ngày đổi rổ** (từ báo cáo tra cứu `BAO-CAO.md` ngoài repo; tệp `docs/ngay-ra-soat-ro-hose.json`, `cap_nhat` 2026-11-28).
- Không có nguồn thuộc miền HOSE: `hsx.vn` là ứng dụng JavaScript; 0 tệp HOSE nêu ngày hiệu lực, nên 0 dòng `hose`. 36 dòng `thu_cap` (một là `ngoai_ky`), 3 dòng `khong_tim_duoc`: **2017-Q4, 2018-Q4, 2021-Q2** (không có ngày; xử lý theo điều 13).
- Sau khi ba dòng ở điều 19 đổi thành `thu_cap_du_bao`: 39 dòng; 38 `dinh_ky` và 1 `ngoai_ky`; trong 38 dòng `dinh_ky`: 32 `thu_cap` đếm được, 3 `thu_cap_du_bao`, 3 `khong_tim_duoc`.
- **2025-Q2 hiệu lực 2025-04-28** (thứ Hai), không phải ngày 05/05 theo luật.
- **2026-Q4 là 2026-11-16** (thứ Hai) theo MỘT bài báo; bài nêu bộ Quy tắc chỉ số chung mới (QĐ 67/QĐ-HĐTV: công bố thứ Hai đầu, hiệu lực thứ Hai thứ ba của tháng); ngày bắt đầu áp dụng của bộ quy tắc ấy CHƯA biết; kỳ 08/2026 vẫn hiệu lực 03/08. Dòng này đếm đúng chữ của nó (`thu_cap`), không có xử lý riêng.
- Các ngày trước 2019 trong tệp (2017-07-24 · 2018-01-22 · 2018-04-23 · 2018-07-23) đều là thứ Hai THỨ TƯ của tháng, không phải thứ Hai đầu tiên như luật v4.0: chu kỳ cũ khác chu kỳ ở chữ ký (đo 01/12/2026: `(datetime.date.fromisoformat(s).day - 1) // 7 + 1` = 4 ở cả bốn ngày; mọi ngày là thứ Hai).
- **Chữ ký liệt kê các ngày 2026 do luật v4.0 TÍNH (02/02 · 04/05 · 03/08 · 02/11). Không phải danh sách ấy mà là TỆP JSON mới là thứ M4 đọc.** Trong tệp, bốn kỳ 2026 là 2026-02-02 · 2026-05-04 · 2026-08-03 · 2026-11-16; ngày 02/11 của chữ ký KHÔNG còn nơi nào được đọc.
- Lệnh tái lập (đọc lại 01/12/2026, trên `origin/main` @ `e72d093900258a995d1ced4c454fbdf1623962a2`): `./.venv/Scripts/python.exe -X utf8 -c "import json,collections; d=json.load(open('docs/ngay-ra-soat-ro-hose.json',encoding='utf-8'))['ky']; print(len(d), collections.Counter((e['loai'],e['nguon_loai']) for e in d))"` cho ra 39 dòng; `dinh_ky`·`thu_cap` 35, `dinh_ky`·`khong_tim_duoc` 3, `ngoai_ky`·`thu_cap` 1 (trước khi ba dòng đổi sang `thu_cap_du_bao`).

**Chưa ai thấy số đo nào.** Kiểm bằng lệnh (01/12/2026, trên `origin/main` @ `e72d093900258a995d1ced4c454fbdf1623962a2`): `git grep -n "Kết quả ĐO 39" origin/main -- docs/STATE.md docs/HANDOFF.md` → **0 dòng**; `git ls-tree origin/main -- docs/do39-ket-qua.json` → **rỗng** (tệp kết quả chưa có). Các điều trên được chọn theo hình học của hàm và theo bảng tay, không theo một con số nào của chuỗi thật. Nếu một điều bị phát hiện sai SAU khi lượt chạy xong, chỗ sửa là một mục mới nói rõ nó viết SAU khi thấy số (số chính đã đọc thì chỉ có một ĐO mới), không phải sửa khối này.

⚠️ **HẾT ĐÚNG 04/12/2026 (BƯỚC 318, soát định kỳ 20, `docs/STATE.md` BƯỚC 315 Phát hiện 1; văn bản ký giữ nguyên):** câu *"Chưa ai thấy số đo nào"* hết đúng từ BƯỚC 311 (02/12/2026): hai lệnh kiểm ở trên nay cho kết quả KHÁC (`git grep -n "Kết quả ĐO 39" origin/main -- docs/STATE.md docs/HANDOFF.md` có dòng; `git ls-tree origin/main -- docs/do39-ket-qua.json` có blob, đo 04/12/2026).


## ĐO 40 — C3 LÁT 1, MÁY SOẠN ỨNG VIÊN: trần IC của năm điểm thành phần ở h = 21 (điểm TÍNH LẠI), rào hoà vốn ở chi phí HIỆN TẠI, lực phát hiện ở K′ = 13 và hai cổng khả thi · lực loại phiếu trên họ F (11 spec `trong_so`); KÝ bảng M1–M8 và cách đọc TRƯỚC KHI dụng cụ tồn tại; một lượt chạy tay duy nhất (khai 03/12/2026)


> **Khai 03/12/2026, TRƯỚC khi có một dòng mã của máy soạn và TRƯỚC khi lượt chạy tay đọc một nến của `backtest/cache`, ở một commit RIÊNG (BƯỚC 317 = C3 Lát 1; một tệp văn bản).** ĐO này KHÔNG chạy gì và KHÔNG sinh một con số nào của phép đo: mọi số dưới đây là số của PHÉP TÍNH hay của hằng số đang đọc được, kèm lệnh (mục *Đọc lại lúc ký*). Đặc tả nguồn `DAC-TA-C3-LAT1.md` (03/12/2026, phiên con của leader; nằm NGOÀI repo, chưa vào `docs/`). **Văn bản dưới đây là bản tự đủ: thứ cần để làm Lát 1 và để đọc kết quả nằm ở đây, không nằm ở tệp ngoài repo.** Nơi đặc tả và văn bản này khác nhau (hai chỗ, nêu ở mục *Khác đặc tả*), văn bản này thắng.


**Đã tra trùng:** BƯỚC 7 · BƯỚC 142 · BƯỚC 153 · BƯỚC 154 · BƯỚC 155 · BƯỚC 156 · BƯỚC 162 · BƯỚC 305 — BƯỚC 7 đo "Trần A" (trần IC trong mẫu của năm điểm agent) = 0,0115 · 0,0093 · 0,0071 ở h = 5 · 10 · 20 trên 63.389 phiên / 69 mã, ở chi phí 0,89; chưa ai đo nó ở h = 21 là nhịp của vòng xác nhận (`cham_bong.NHIP`). BƯỚC 142 (ĐO 21) đo rào hoà vốn hiện hành 0,0586 ở h = 21 (σ nhãn 10,10% trên `cache_2018`, chi phí 1,22) và kết cục C. BƯỚC 153 · 155 · 156 là sổ ứng viên: cổng tiền đăng ký, một vòng, UV-001 (bỏ `risk_score`). BƯỚC 154 (ĐO 23) là phép đối chiếu điểm tính lại với điểm đã ghi, `docs/sang-doi-chieu.json` ghi `"ket_cuc": "KHONG DAT"`. BƯỚC 162 ghim mốc đọc 252 phiên có nhãn. BƯỚC 305 dựng bảng kiểm xác định chỉ in. Kiểm lại bằng lệnh (03/12/2026, cây `42d83bc` = `origin/main`):
- `git grep -n -i "soan_ung_vien\|ho-de-xuat" -- '*.py' '*.json'` → **0 dòng**: không mã nào, không sổ họ nào có sẵn. Đã chạy lệnh này ở cây làm việc lúc ký.
- Không phép đo nào từng tính rào hoà vốn Ở CHI PHÍ 0,46 cho một ứng viên, và không phép đo nào từng đặt MỘT cổng khả thi hay MỘT cổng lực lên ứng viên trước khi khai: BƯỚC 305 là bảng kiểm CHỈ IN (quyết định của leader: nó vẫn chỉ in); `cham_bong.kiem_so_ung_vien` chỉ đếm trần mỗi tháng.
- Số "0,0071" của BƯỚC 7 là số TRONG TÀI LIỆU: `git log --oneline -S"Trần A" -- '*.py'` → rỗng (theo đặc tả, lệnh chạy ở đặc tả), nên không có lệnh tái lập ở repo; ĐO này đo lại trần ở h = 20 như số BÁO KÈM B2 (không phán) để so với nó.
- Điều đã quyết trước đó mà ĐO này phải gánh: ĐO 23 KHÔNG ĐẠT khoá `sang_ung_vien` khỏi lệnh CLI `bang-day` và `sang`; người dùng cho phép dùng hàm thư viện `diem_day` CHỈ để đo trần/σ/lực (mục *Gốc và quyết định*, điều 6), không để sàng.

**Đọc lại lúc ký (03/12/2026, cây `42d83bc`; thư mục chạy lệnh là gốc repo; `PY` = `../vibe_preview/.venv/Scripts/python.exe -B -X utf8` ở worktree):**
- **Số ĐO kế:** `grep -o '^## ĐO [0-9]*' docs/TIEU-CHI-DOC-TRUOC.md | sed 's/## ĐO //' | sort -n | tail -1` → **39** (trước khi thêm mục này) ⇒ số kế là **40**.
- **Chi phí một vòng tầng 1:** `PY -c "import paper_metrics as P; print(P.ROUND_TRIP_COST_PCT)"` → `0.45999999999999996` (tức 0,46%).
- **E[z | top 5%]:** `PY -c "import experiment_tran_dac_trung as E; print(E.e_z_tren(0.05))"` → `2.0627128075074306`.
- **Rào ở σ = 10,10% (σ của `cache_2018` ở ĐO 21, KHÔNG phải cửa sổ của máy này; ƯỚC LƯỢNG cho DỰ BÁO, không vào phép phán):** `c / (σ · e_z_tren(0.05))` với c = 0,46 · 1,22 · 0,89 → **0,0221 · 0,0586 · 0,0427**. Ở c = 1,22 khớp 0,0586 của ĐO 21. Trần 0,0071 (BƯỚC 7, h = 20) bằng **0,322** rào rẻ nhất (`0.0071 / 0.0221`); để trần = rào ở c = 0,46 cần σ ≈ **31,41%** (`0.46/(0.0071*2.0627)`).
- **Hệ số lực:** `PY -c "from statistics import NormalDist as N; print([round(N().inv_cdf(1-0.025/k)+0.842,3) for k in (2,13)])"` → `[3.083, 3.733]`. **Đặc tả viết 3,732 cho K′ = 13; lệnh cho 3,733; văn bản này theo lệnh (Quy tắc 2).**
- **Hằng đọc ở `cham_bong.py` và `cham_xac_nhan.py`:** `NHIP` = 21 · `MOC_DOC` = 252 · `MIN_MA` = 40 · `ALPHA` = 0,05 · `BIEN_KHAI_NGAY` = `">="` · `LOAI_SPEC` = `("trong_so",)`; `experiment_tran_dac_trung.MIN_HIST` = 250; `tools/sang_ung_vien.py` `MOC_DA_NHIN` = `"2026-08-10"`.
- **Họ F và K:** `thi_truong_gia.ho_spec_f()` có **11** spec (5 `mono_*` · 5 `bo_*` · `deu`); `cham_bong.so_da_sang(cham_bong.doc_so_ung_vien())` → **1** (UV-001); K′ = K + 12 = **13**.

**Đã thấy trước khi ký (khai thẳng).** Chỉ số của TÀI LIỆU và của HẰNG SỐ ở trên, cộng ba số đã in ở các BƯỚC cũ: BƯỚC 7 (0,0115 · 0,0093 · 0,0071), ĐO 21 (σ nhãn 10,10% · rào 0,0586), ĐO 23 (ρ(risk) = 0,7494 giữa điểm tính lại và điểm đã ghi). **CHƯA thấy:** một cột điểm tính lại nào, σ của cửa sổ máy này, trần ở h = 21, σ_null ở cỡ 252, Δ hay z của bất kỳ spec nào trên bảng điểm tính lại; **KHÔNG đọc một nến nào của `backtest/cache` để ký** (không chạy `diem_day`, không chạy `khop_va_rho`).

**Dụng cụ:** `tools/soan_ung_vien.py` và mô-đun `soan_ung_vien.py` CHƯA tồn tại lúc ký (BƯỚC 317 viết chúng NGAY SAU commit này). **Không có dụng cụ vì:** mục này ký TRƯỚC để tiêu chí không thể sửa sau khi thấy số, nên ở thời điểm ký chưa có dòng mã nào của máy soạn; lệnh chính thức là `tools/soan_ung_vien.py --ghi`, chạy MỘT lần ở cuối BƯỚC 317.


### Câu hỏi
Có spec `trong_so` nào của họ F (11 spec) vừa THOẢ cổng khả thi (rào hoà vốn ở chi phí tầng 1 thấp hơn hay bằng trần IC của năm điểm thành phần ở h = 21) vừa THOẢ cổng lực (Δ trong mẫu ≥ MDE₈₀ ở K′ = 13) trên dữ liệu ĐÃ nhìn (phiên < `MOC_DA_NHIN`) hay không? Đây là phép đo ĐẾM và CHẶN: nó không khai ứng viên, không sàng ai, không đo lợi nhuận. Kết cục của nó là cách T5 của `docs/LO-TRINH.md` (một ứng viên do máy soạn mỗi tháng) được đếm trong tháng này.


### Gốc và quyết định
- **Người dùng, 03/12/2026**, bốn câu trả lời liên tiếp: *"C3: máy tự soạn ứng viên (Recommended)"* · *"Gemini, chung trần $5 của B1 (Recommended)"* (Lát 2, KHÔNG thuộc BƯỚC này) · *"PR + Telegram, bấm Merge (Recommended)"* (Lát 3, KHÔNG thuộc BƯỚC này) · *"Có ≥ 1 phiếu qua cổng, tới tay anh (Recommended)"* (cách T5 đếm).
- **Người dùng, 03/12/2026**, sau khi thấy trần 0,0071 so với rào 0,048: *"Lát 1 nhỏ, ghi không đạt (Recommended)"*: dựng máy soạn, hai cổng, sổ họ; chạy TAY một lần; lượt ấy tính lại rào ở chi phí HIỆN TẠI để máy tự chứng; không phiếu nào qua thì T5 ghi "không đạt" kèm lý do; Lát 2–3 dừng tới khi có nguồn dữ liệu mới (giai đoạn D).
- **Người dùng, 03/12/2026**, điều 6: *"Cho dùng, chỉ để đo trần (Recommended)"*. Phép đo gọi hàm thư viện `sang_ung_vien.diem_day` dù ĐO 23 KHÔNG ĐẠT và CLI bị khoá; nó được dùng CHỈ để đo trần, σ và lực, KHÔNG để sàng ai; mọi số của nó mang nhãn "điểm tính lại". `docs/STATE.md` ghi chỗ lệch với ý của khoá.
- **Người dùng, 03/12/2026**, điều 7: *"K′ = 13, chặt hơn (Recommended)"*.
- **Người dùng, 03/12/2026**: *"Duyệt, giao viết mã (Recommended)"* cho đặc tả `DAC-TA-C3-LAT1.md`, gồm việc ký tiêu chí ở một commit riêng trước mã, hai cổng, một lượt chạy tay, ghi T5 "không đạt" hoặc chạy mục 8 nếu có phiếu qua.
- **Quyết định của leader, KHÔNG phải của người dùng (03/12/2026):** (1) không gian giả thuyết = `trong_so`; (2) bảng kiểm BƯỚC 305 vẫn CHỈ IN, kết quả của nó hiện trên phiếu, chỉ HAI cổng mới loại; (3) cửa sổ máy nhìn là dữ liệu tới `MOC_DA_NHIN`; (4) rào tính ở `paper_metrics.ROUND_TRIP_COST_PCT`, σ ĐO trên cửa sổ; (5) sửa cổng G2 của `tests/test_vong_hoc_thi_truong_gia.py` nằm trong Lát 1; (6) mục này là ĐO 40, được ký ở `docs/TIEU-CHI-DOC-TRUOC.md` (đặc tả viết "file luật chạm: 0"; điều ấy không còn đúng vì kết luận "không spec `trong_so` nào khả thi" nếu ra sẽ là MỘT KẾT LUẬN ĐO MỚI nên phải hỏi sổ tay thật); (7) M1b (B2 dưới đây), bảng KẾT CỤC (M8) và việc nhãn dự báo "0/10" không được ảnh hưởng ngưỡng nào, thêm sau khi đọc đặc tả.
- **Không đổi:** `cham_bong.py`, `docs/ung-vien.json` (kể cả dòng UV-001), `TRUONG_UNG_VIEN`, `LOAI_SPEC`, `docs/sang-doi-chieu.json`; khoá CLI của `tools/sang_ung_vien.py` còn nguyên.


### Cấu hình ghim (một giá trị cho mỗi tham số; ĐO không thử giá trị khác)
- **Giá và bảng điểm:** cache giá `backtest/cache` của bản làm việc chính, đọc CHỈ ĐỌC; nạp bằng `sang_ung_vien.nap_gia` (cắt từng nến ngày `≥ MOC_DA_NHIN` ngay lúc nạp, TRƯỚC mọi phép tính); nhãn là `experiment_tran_dac_trung.nhan_vuot_ro` ở h = `cham_bong.NHIP` = 21 (log lợi nhuận vượt rổ đều, vào ở giá mở cửa T+1, ĐÃ nhân 100 nên đơn vị là %); điểm là `sang_ung_vien.diem_day` với bộ nhớ hậu kiểm TẮT, `bat_dau_hang` = `MIN_HIST` = 250. Nhãn của 22 phiên cuối trước mốc cắt là NaN (nhãn cần `shift(-h-1)`), KHÔNG được điền từ nến ≥ mốc; số phiên mất vì chân trời nhãn được IN.
- **Cửa sổ:** `sang_ung_vien.cua_so_sang` (phiên đầu `s` mà ≥ `MIN_MA` = 40 mã có điểm VÀ nhãn ở mọi phiên từ `s` tới hết); mọi số dưới đây tính trên các mã "đủ từ `s`" và các phiên từ `s` tới cuối bảng có nhãn. Không đủ 40 mã thì KHÔNG có số (kết cục KHÔNG ĐỌC ĐƯỢC).
- **p = 0,05** cho E[z | top p] = `experiment_tran_dac_trung.e_z_tren(0.05)` (ƯỚC LƯỢNG chọn trước, như BƯỚC 7 và ĐO 21; không nhạy: p = 0,001 mới cho 3,37).
- **c** của cổng khả thi = `paper_metrics.ROUND_TRIP_COST_PCT` (0,46), đọc lúc chạy bằng nhập tên, KHÔNG gõ số; hàm rào mới nhận c tường minh và dùng lại `e_z_tren` (hàm cũ `experiment_tran_dac_trung.rao_hoa_von` gõ cứng c = 0,89 nên KHÔNG được gọi).
- **Trượt giá tầng 2 KHÔNG vào cổng.** c = 0,46 là cận DƯỚI chi phí thật (`CLAUDE.md`), nên cổng chỉ loại khi ngay cả ở mức rẻ nhất vẫn bất khả. Chiều đảo lại không có nghĩa gì: qua cổng ở 0,46 KHÔNG phải bằng chứng có lãi.
- **Trần IC:** `experiment_tran_dac_trung.khop_va_rho` (OLS KHÔNG ràng buộc, pooled, trong mẫu, rồi tương quan hạng) trên năm cột `cham_bong.THANH_PHAN` ở h = 21. Là cận trên TRONG MẪU, trọng số được phép âm (`cham_bong.kiem_spec` cấm âm nên trần của ta không thấp hơn trần của mọi spec hợp lệ). Sàn nhiễu dịch vòng `experiment_tran_dac_trung.san_nhieu` ở h = 21 nằm trong `NHIP_DA_DOI_CHIEU` (không báo "chưa đối chiếu"); ở h = 20 nó KHÔNG nằm trong danh sách ấy nên B2 chịu cảnh báo đó.
- **σ** = `float(y.std())` (numpy, ddof = 0) của chính vector nhãn h = 21 mà trần dùng (CÙNG hàng với M1), đơn vị %. KHÔNG suy ngược từ rào cũ.
- **Cổng lực:** mốc đọc = `cham_bong.MOC_DOC` = 252 phiên CÓ NHÃN từ `khai_ngay` (`cham_xac_nhan.BIEN_KHAI_NGAY` = `">="`), ≥ `MIN_MA` mã; α = `cham_bong.ALPHA` = 0,05; ngưỡng hai phía 0,05/K′, K′ = K + 12 = 13 (K = 1 hiện tại; +1 chính phiếu; +11 vì chờ đọc ≈ 13 tháng sau khai và trần ≤ 1/tháng làm K có thể tăng trước lúc đọc; ƯỚC LƯỢNG chọn trước, chiều CHẶT). σ_null đo ở cỡ 252 trên MỌI cửa sổ 252 phiên có nhãn liên tiếp (bước 21 phiên) của bảng điểm có ≥ 40 mã đủ trong cửa sổ ấy, bằng `vong_hoc_gia.thong_ke_null` trên `cham_bong.ma_tran_cap` ở từng cửa sổ; **GIỮ TRUNG VỊ làm số phán**, in min · trung vị · max và số cửa sổ. KHÔNG co giãn theo √N. MDE₈₀ = (z₁₋₀,₀₂₅/K′ + 0,842) · trung vị σ_null, hệ số 0,842 viết thẳng.
- **Δ trong mẫu của spec:** `vong_hoc_gia.de_xuat` trên MỌI phiên có nhãn của bảng điểm (cửa sổ `s` tới cuối), xếp theo z; Δ = IC(spec) − IC(điểm tính lại). Là số LẠC QUAN vì spec do máy chọn trên chính dữ liệu ấy.
- **Một lượt chạy:** MỘT lần, `--ghi`, ở cuối BƯỚC 317. Lượt chạy in số liệu thô (nến cắt, số mã, số phiên, `s`, số cửa sổ 252, băm tệp kê cache) ngay dưới con số.


### Bảng đã ký
| # | Đại lượng | Có thể nói | KHÔNG thể nói |
|---|---|---|---|
| M1 | trần IC trong mẫu của năm điểm tính lại ở h = 21 | cận trên TRONG MẪU của mọi cách gộp tuyến tính năm điểm này trên dữ liệu đã nhìn | rằng nguồn ấy có tín hiệu ngoài mẫu; rằng điểm ĐÃ GHI cũng đạt số ấy (ρ 0,7494, ĐO 23) |
| M2 | σ nhãn h = 21 của cửa sổ máy | thang của rào hoà vốn trên cửa sổ này | rằng σ này đúng cho dữ liệu sau mốc |
| M3 | rào hoà vốn `c / (σ · E[z∣top 5%])` ở c = 0,46 | IC cần để nhóm 5% đầu bù nổi chi phí tầng 1 | rằng vượt rào là có lãi (c là cận dưới) |
| M4 | σ_null của Δ ở cỡ 252 (min · trung vị · max) | độ phân tán của Δ dưới null ở đúng cỡ vòng xác nhận | rằng σ_null co giãn theo √N |
| M5 | MDE₈₀ ở K′ = 13 = 3,733 × trung vị σ_null | Δ nhỏ nhất mà vòng xác nhận 252 phiên bắt được ở lực 80% | rằng Δ trong mẫu đại diện cho Δ tương lai |
| M6 | Δ · z · σ_null · IC trong mẫu của từng spec của họ F | xếp hạng lạc quan của 11 spec trên dữ liệu đã nhìn | rằng spec đứng đầu là tốt hơn điểm hiện hành |
| M7 | số spec qua cổng khả thi · qua cổng lực · qua CẢ HAI | bao nhiêu phiếu sống sau hai cổng | rằng phiếu qua cổng sẽ xác nhận |
| M8 | KẾT CỤC của ĐO (ba loại, mục dưới) | T5 của tháng này | điều gì về tháng sau |

**Cổng khả thi (phán ở mức NGUỒN, mọi phiếu cùng nguồn cùng kết cục):** QUA ⇔ M3 ≤ M1 (≤: bằng thì qua). **Cổng lực (phán từng spec):** QUA ⇔ Δ (M6) ≥ MDE₈₀ (M5) của chính spec ấy. **Phiếu qua** ⇔ qua CẢ HAI. Bảng kiểm `kiem_de_xuat` (BƯỚC 305) CHỈ IN trên phiếu, không loại; `bo_risk_score` trùng UV-001 (|Δw| ≤ 1e-4, mục 4 của bảng kiểm REJECT) nên KHÔNG tính như một phiếu mới ở lời nói ("còn ≤ 10 phiếu sống") nhưng M7 vẫn ĐẾM nó nếu nó qua hai cổng, và nói riêng.

**KẾT CỤC (M8), đúng ba loại, ký trước:**
- **KHÔNG ĐẠT — 0 phiếu qua cả hai cổng** ⇔ M7(cả hai) = 0 ⇒ T5 ghi *"không đạt"* cho tháng này, kèm lý do là cổng nào chặn ở mức nguồn (khả thi: M3 > M1) hay từng spec (lực).
- **CÓ PHIẾU QUA** ⇔ M7(cả hai) ≥ 1 ⇒ KHÔNG phải kết luận. Chạy mục 8 của đặc tả (Quy tắc 1 ngược: số đẹp thì nghi lỗi trước; mục *Đối chứng của máy đo* dưới đây), rồi BÁO leader; chưa ghi STATE/HANDOFF kết luận nào trước đó.
- **KHÔNG ĐỌC ĐƯỢC** ⇔ lượt chạy hỏng trước khi in số (nổ), hay không có cửa sổ ≥ 40 mã, hay một gác rò dữ liệu nổ. Không phán; leader quyết với người dùng lượt đó có tính hay không.

**Quy tắc dừng của B2 (M1b), ký trước:** nếu `|trần h = 20 (B2) − 0,0071| > 0,02` thì đọc là *"nghi rò / lỗi cửa sổ"*: chạy mục 8 điều 2–3 của đặc tả (dịch vòng nhãn ngẫu nhiên > h ⇒ trần rơi về sàn nhiễu; cấy một nến ≥ mốc ⇒ lõi nổ) TRƯỚC khi tin BẤT KỲ số nào của lượt chạy, kể cả kết cục. Ngưỡng 0,02 là ƯỚC LƯỢNG chọn trước (gần gấp ba trần cũ). Nó CHỈ chặn niềm tin, không đổi kết cục KHÔNG ĐẠT/CÓ PHIẾU QUA đã tính.

**Dự báo, ƯỚC LƯỢNG (khai trước, KHÔNG ảnh hưởng ngưỡng nào ở trên):** 0/10 phiếu qua. Cơ sở: mục *Đọc lại lúc ký* (rào 0,0221 ở σ = 10,10% so với trần cũ 0,0071). Dự báo này sai là chuyện bình thường, và nếu sai thì chiều sai là điều phải nghi trước.

**Cỡ và thời gian:** ƯỚC LƯỢNG cùng bậc 512 giây của BƯỚC 7 cho `diem_day` (chưa đo ở phiên này).


### Nhãn của con số (BƯỚC 299, từ ĐO 38) và phần KÝ
Cách đọc nhãn: mục *Nhãn của con số* ở phần mở đầu tệp. Mã `M1` · … · `M8` TRÙNG tên với bảng trên; mã `B1` · … là báo kèm. Mọi con số lượt chạy báo ra mang MỘT trong ba nhãn, và **mọi số có nguồn là điểm tính lại mang thêm chữ "điểm tính lại"**.

**Đã khai (phần KÝ):**
- **M1** trần IC trong mẫu: `experiment_tran_dac_trung.khop_va_rho` trên năm cột `cham_bong.THANH_PHAN` của bảng điểm tính lại, nhãn h = 21, các hàng (mã đủ từ `s`, phiên từ `s` có nhãn), cache cắt `< MOC_DA_NHIN`; ngưỡng đọc: bằng so với M3 trong cổng khả thi (M3 ≤ M1 thì qua), không khoảng tin cậy (leader — người dùng giao: *"Duyệt, giao viết mã (Recommended)"*)
- **M2** σ nhãn h = 21 (`float(y.std())`, ddof = 0, %) của đúng các hàng của M1; ngưỡng đọc: chỉ đầu vào của M3, không đọc riêng (leader — người dùng giao: *"Duyệt, giao viết mã (Recommended)"*)
- **M3** rào hoà vốn `c / (σ · e_z_tren(0.05))` ở c = `paper_metrics.ROUND_TRIP_COST_PCT` (0,46) và σ = M2; ngưỡng đọc: M3 ≤ M1 thì cổng khả thi QUA, M3 > M1 thì loại cả nguồn (leader — người dùng giao: *"Lát 1 nhỏ, ghi không đạt (Recommended)"*)
- **M4** σ_null của Δ ở cỡ 252 phiên có nhãn trên mọi cửa sổ liên tiếp bước 21 phiên có ≥ 40 mã đủ, `vong_hoc_gia.thong_ke_null` trên `cham_bong.ma_tran_cap`, theo từng spec; min · trung vị · max và số cửa sổ; ngưỡng đọc: số phán là TRUNG VỊ, không co giãn √N, không cửa sổ nào ≥ 40 mã thì cổng lực của mọi spec là KHÔNG ĐỌC ĐƯỢC (leader — người dùng giao: *"Duyệt, giao viết mã (Recommended)"*)
- **M5** MDE₈₀ = (`NormalDist().inv_cdf(1 - 0.025/13)` + 0,842) × trung vị σ_null của M4, K′ = 13, từng spec; ngưỡng đọc: Δ (M6) ≥ MDE₈₀ thì cổng lực QUA (leader — người dùng giao: *"K′ = 13, chặt hơn (Recommended)"*)
- **M6** Δ · z · σ_null · IC(spec) · IC(điểm tính lại) của 11 spec họ F từ `vong_hoc_gia.de_xuat` trên mọi phiên có nhãn của bảng điểm; ngưỡng đọc: Δ là số LẠC QUAN trong mẫu (spec do máy chọn trên chính dữ liệu), chỉ so với M5, không so spec này với spec kia để kết luận (leader — người dùng giao: *"Duyệt, giao viết mã (Recommended)"*)
- **M7** số spec qua cổng khả thi · qua cổng lực · qua cả hai (và, riêng, số trong số ấy bị bảng kiểm BƯỚC 305 gắn REJECT); ngưỡng đọc: đếm trên 11 spec, không tỷ lệ, không khoảng tin cậy (leader — người dùng giao: *"Có ≥ 1 phiếu qua cổng, tới tay anh (Recommended)"*)
- **M8** KẾT CỤC: KHÔNG ĐẠT — 0 phiếu qua cả hai cổng · CÓ PHIẾU QUA (chưa phải kết luận, chạy mục 8 rồi báo leader) · KHÔNG ĐỌC ĐƯỢC; đọc từ M1 · M3 (cổng khả thi) và M5 · M6 (cổng lực) như mục *Bảng đã ký* (leader — người dùng giao: *"Có ≥ 1 phiếu qua cổng, tới tay anh (Recommended)"*)

**Báo kèm (khai trước là báo kèm; không quyết định gì, không dùng để đổi tiêu chí):**
- **B1** sàn nhiễu dịch vòng `experiment_tran_dac_trung.san_nhieu` ở h = 21 (phân vị 95, hạt cố định, `SO_HOAN_VI` hoán vị) đặt cạnh M1
- **B2** trần IC ở h = 20 trên CÙNG bảng điểm và CÙNG cửa sổ (nhãn h = 20), đặt cạnh 0,0071 của BƯỚC 7; quy tắc dừng ở mục *Bảng đã ký*
- **B3** rào hoà vốn ở c = 1,22 (0,46 + 0,76, cách tính của ĐO 21) và c = 0,89 (BƯỚC 7), cùng σ của M2; KHÔNG phán
- **B4** số nến bị cắt vì `≥ MOC_DA_NHIN` và số phiên mất vì chân trời nhãn (nhãn NaN ở cuối); số mã · số phiên · `s` · số cửa sổ 252; băm tệp kê cache (dữ liệu của lúc chạy chứ không của phép đo)
- **B5** kết quả bảng kiểm `kiem_de_xuat` (BƯỚC 305) cho từng phiếu, chỉ in
- **B6** thời gian chạy của lượt (giây)

**Sau khi nhìn (không mã):** *Không có* ở lúc ký.


### Đối chứng của máy đo (Quy tắc 1 ngược; trượt thì DỪNG, KHÔNG ghi kết quả vào STATE)
Ở bước làm mã (TRƯỚC lượt chạy tay), bằng test: (a) rào = 0,0586 khi c = 1,22 và σ = 10,10 (ca đã biết của ĐO 21); (b) c được đọc từ `paper_metrics.ROUND_TRIP_COST_PCT` bằng AST; (c) một nến gai cấy ở ngày ≥ `MOC_DA_NHIN` KHÔNG đổi nhãn nào và KHÔNG đổi M nào; (d) hai cổng ở ca biên (bằng ⇒ qua); (e) băm tiền đăng ký đổi khi đổi bất kỳ khoá nào; (f) sổ họ giữ cả phiếu bị loại và băm tính lại khớp; (g) gác G2 hẹp. Chín đột biến (mục *Lát 1*), lặp tới khi mọi phát đỏ; phát đầu dựng lại nguyên văn lỗi thật là dùng `experiment_tran_dac_trung.rao_hoa_von` (c = 0,89).
Sau lượt chạy, NẾU có phiếu qua (mục 8 của đặc tả): đơn vị (σ ≈ 10, không ≈ 0,10); tái lập ca cũ (trần h = 20 gần 0,0071, quá 0,02 thì nghi); rò (dịch vòng nhãn ngẫu nhiên, cấy nến ≥ mốc); điều khiển dương/âm (tiêm một cột IC biết trước, như `chung_cu_duong`; nhãn xáo thì cổng khả thi phải TRƯỢT); cổng rỗng (nguồn qua mà IC trong mẫu của MỌI spec < rào ⇒ "qua rỗng", không gửi); chạy lại ở c = 1,22 và c = 0,89 và trên `backtest/cache_2018` (ĐO 24: 34% `close` lệch giữa hai cache), kết cục phải cùng chiều; mọi đường chạy cùng một hàm và băm tiêu chí đọc lại so với commit ký.


### Tiền đăng ký có băm và sổ họ
- `bam` = sha256 của JSON chuẩn tắc (khoá sắp, `ensure_ascii=False`) gồm: `spec`, `dan_xuat`, mọi hằng số tiêu chí ĐỌC lúc chạy (α, 0,80, p, c, h, K′, `MOC_DOC`, `MIN_MA`, `MOC_DA_NHIN`, `BIEN_KHAI_NGAY`), N cần = 252, cửa sổ đọc; KHÔNG gồm `khai_ngay`. Ai sửa `MOC_DOC` hay α sau lượt chạy làm gác tính lại băm ĐỎ.
- Sổ họ `docs/ho-de-xuat.json`, CHỈ THÊM: mỗi lượt một khối `lan_chay` (ngày, mã băm commit ký, băm tệp kê cache, σ, trần, rào ba mức c, K, K′, số phiếu quét M) và MỌI phiếu của họ F kể cả bị loại. **K vẫn là số dòng đã KHAI** (tiền lệ C4 Q5): phiếu bị loại hay chưa merge KHÔNG vào K và KHÔNG ăn suất tháng; M in trên mọi phiếu để thấy mẫu số của việc chọn.
- Mã băm chỉ chứng thứ tự khi đi cùng thứ tự commit (luật (e) của cổng tiền đăng ký, BƯỚC 153): commit ký này PHẢI đã tới `origin/main` TRƯỚC lượt chạy chính thức, nên PR gộp bằng `--merge`, không squash.


### Điều chưa kiểm
1. **Chưa chạy `diem_day` ở phiên này:** thời gian (ƯỚC LƯỢNG cùng bậc 512 giây), σ của cửa sổ máy (10,10% là của `cache_2018`, không phải của cửa sổ này), cỡ cửa sổ `s`, số cửa sổ 252 có ≥ 40 mã.
2. **Chưa kiểm** `backtest/cache` ở máy chạy có đủ 69 mã và bản nào của giá (ĐO 24: hai cache lệch `close` ở 34% nến); băm tệp kê cache được ghi lúc chạy. Chạy lại trên `cache_2018` chỉ làm khi có phiếu qua.
3. **Chưa kiểm** trần của khối ngoại (0,0387, BƯỚC 113, h nào chưa kiểm) và BCTC/giao dịch nội bộ: ngoài phạm vi Lát 1, chỉ năm điểm thành phần là nguồn của Lát 1.
4. **Mức duyệt của chi tiết:** người dùng duyệt đặc tả ở mức tổng (*"Duyệt, giao viết mã (Recommended)"*) và chọn K′ = 13; các chi tiết (p = 0,05, bước 21 phiên của cửa sổ 252, hệ số 0,842, hạt, quy tắc dừng 0,02) do đặc tả và leader viết, người dùng không đọc từng ô. Nên nhãn `(leader — người dùng giao: …)` ở phần KÝ là nhãn của HƯỚNG, không bảo đảm người dùng đã đọc từng ngưỡng.
5. **Họ F cố định và cửa sổ cố định** ⇒ xếp hạng, trần và lực ĐỀU TĨNH: "mỗi tháng một phiếu" chỉ là đi xuống danh sách tối đa 10 spec sống; nguồn mới (giai đoạn D, từ 03/2027) mới đổi được điều ấy.
6. **Điểm tính lại KHÔNG phải điểm đã ghi** (ρ(risk) = 0,7494, ĐO 23): một trần đo trên điểm tính lại là bằng chứng gián tiếp về trần của điểm đã ghi. Lệch với ý của khoá ĐO 23 được người dùng cho phép (điều 6) và ghi ở STATE.
7. **Không có lệnh tái lập ở repo cho 0,0071 của BƯỚC 7**, nên B2 là phép so LẦN ĐẦU giữa hai số, không phải tái lập.


### Điều ĐO này KHÔNG làm
Không viết ứng viên vào `docs/ung-vien.json`, không mở PR ứng viên, không Telegram, không Gemini, không Sheets (Lát 2–3 dừng tới giai đoạn D); không sàng ai (hàm thư viện `diem_day` chỉ để đo trần/σ/lực); không đo lợi nhuận; không đổi `cham_bong.py`, `LOAI_SPEC`, `TRUONG_UNG_VIEN`, `docs/sang-doi-chieu.json`, `docs/LO-TRINH.md`, `NGUYEN-TAC-DO-LUONG.md`; không đổi ngưỡng, `p`, K′ hay c sau khi thấy số; không chạy lại; không thêm spec ngoài họ F. Dòng T5 của `docs/LO-TRINH.md` và các dòng luật cũ chờ BƯỚC riêng của chúng; T5 "không đạt" chỉ ghi `docs/STATE.md` và `docs/HANDOFF.md`.


### Lát 1 (BƯỚC 317) — tệp và việc
Mô-đun `soan_ung_vien.py` (hàm thuần: rào, lực, băm, dựng phiếu, kiểm sổ họ; nhập `vong_hoc_gia` CHỈ `de_xuat`, `thong_ke_null`, `cat_den_phien`), `tools/soan_ung_vien.py` (chạy tay, CHỈ ĐỌC cache, ghi đúng một tệp `docs/ho-de-xuat.json` khi có `--ghi`), `tests/test_soan_ung_vien.py`, sửa gác G2 ở `tests/test_vong_hoc_thi_truong_gia.py` (thêm hai tệp vào `DUOC_NHAP` và một gác AST hẹp: không nhập `chay_vong`, `nang_cap`, `khai_ung_vien` của `vong_hoc_gia` và không nhập `thi_truong_gia` trực tiếp). Chín đột biến, lặp tới khi MỌI phát đỏ: c gõ 0,89 (nguyên văn lỗi thật) · bỏ ×100 của σ · p 0,05 → 0,5 · `≤` → `<` · K′ = K · bỏ cắt `MOC_DA_NHIN` · băm thiếu một khoá · loại phiếu bị bác khỏi sổ họ · nhập `chay_vong` trong `soan_ung_vien.py`.


### Sổ tay NotebookLM
BƯỚC 317 chạm file luật (`docs/TIEU-CHI-DOC-TRUOC.md`) nên hỏi THẬT: mục `BƯỚC 317` của `docs/soat-notebooklm.json` ghi `cau_hoi` nguyên văn, kết quả và cách tự kiểm; mục `ĐO 40` là bản sao của nó (gác `tests/test_soat_notebooklm.py` đòi một dòng khoá cho mỗi ĐO). Câu hỏi nhắm vào CHÍNH thay đổi này (dùng điểm tính lại chỉ để đo trần; loại spec khi rào hoà vốn ở chi phí cận dưới vượt trần đo trong mẫu); câu của đặc tả mục 10 về cách T5 đếm một tháng không phiếu được GIỮ ở `docs/STATE.md` cho BƯỚC chạm `docs/LO-TRINH.md` sau này. ĐO này không nêu kết quả của câu hỏi ấy.


### Khác đặc tả (hai chỗ, văn bản này thắng)
1. Hệ số lực ở K′ = 13: đặc tả 3,732; lệnh ở mục *Đọc lại lúc ký* cho **3,733**. Văn bản này đọc 3,733 (dữ liệu: lệnh chạy lúc ký).
2. Đặc tả mục 7 viết "file luật chạm: 0"; điều ấy được thay bằng quyết định (6) ở mục *Gốc và quyết định*: BƯỚC 317 chạm `docs/TIEU-CHI-DOC-TRUOC.md` (chỉ mục này) và hỏi sổ tay thật.


### Lượt chạy
MỘT lần, bằng `tools/soan_ung_vien.py --ghi` trên commit mã đã được đẩy lên GitHub, sau commit ký này. Toàn bộ đầu ra vào `chay_chinh_thuc.log` ngoài repo. Kết quả ghi vào `docs/STATE.md` (ba khối *Đã khai · Báo kèm · Sau khi nhìn*, mở bằng `**Kết quả ĐO 40:**`, kèm `**Khai ở commit:**` và `**Chạy trên origin/main:**` theo BƯỚC 299; nếu commit ký chưa là tổ tiên của `origin/main` lúc chạy thì khai `**Khai trước bằng:** commit cục bộ — vì <lý do>` và gắn nhãn bằng chứng yếu) và `docs/ho-de-xuat.json`; không viết lại tiêu chí. Lượt đầu in số rồi nổ nửa chừng thì KHÔNG chạy lại cho tới khi leader quyết; số đã in là số của lượt ấy.


## ĐO 41 — LUẬT T+2 Ở SỔ ẢO: cổ phiếu mua chỉ bán được khi đã về; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 25/12/2026)

> **Khai 25/12/2026, TRƯỚC khi có mã và lượt chạy, ở một commit RIÊNG.**
> - Leader hỏi người dùng 25/12/2026, nguyên văn (bỏ tên hai mã đang có của người dùng): *"Áp dụng cho lệnh mua mới ở cả hai sổ (tôi đề xuất). (…) Cắt lỗ hoặc chốt lời sớm nhất ở giá đóng cửa ngày T+2. Bán theo tín hiệu hoặc do bạn bấm thì sớm nhất ở giá mở cửa T+3. Lệnh cũ (…) giữ nguyên. Đổi lại, tôi phải chạy lại phép đo chính một lần, và kết quả có thể xấu đi. (…) Bạn có đồng ý để tôi áp dụng luật T+2 cho lệnh mua mới ở cả hai sổ không?"* Người dùng: *"duyệt"*.
> - **Luật giữ DÙ số ra sao:** nó được nhận vì hành vi cũ (bán ở T+1) không thể xảy ra ngoài thực tế. Kết cục của ĐO này chỉ quyết CHỮ viết ở `CLAUDE.md`.
> - Ngưỡng đọc, đối chứng và kết cục dưới đây là quyết định của leader (25/12/2026), không phải người dùng đọc từng ô.

**Đã tra trùng:** BƯỚC 212 · BƯỚC 209 · BƯỚC 343 — và một lượt tra từ khoá:
- BƯỚC 212 (ĐO 29): máy đo hiện hành và sổ OOS mà đối chứng (i) phải tái lập.
- BƯỚC 209 (ĐO 28): mô hình khớp kịch trần/sàn mà cả hai lượt giữ nguyên.
- BƯỚC 343: chỗ người dùng nêu câu hỏi rằng hai sổ cho bán từ T+1.
- `git grep -nE 'T\+2|T\+3'` trên `*.md` và `*.py`: các chỗ có là độ trễ KHỚP LỆNH MUA (ĐO 2), nhãn `T+22` và ghi chú sổ sách; không mục nào đo luật thanh toán ở sổ ảo.
- **Đã nhìn:** (a) một lượt thử nhanh của leader, KHÔNG phải phép đo (12 mã, một năm, mua ở mọi giá mở cửa, cắt lỗ −6%: đổi trung bình khoảng −0,02 điểm mỗi lệnh, từng lệnh từ −11,90 tới +55,13); (b) sổ lệnh thật: đếm đầu của leader *"27/133 lệnh bán khi cổ phiếu chưa về"* SAI (lỗi 219: nó coi mọi lệnh bán khớp ở giá mở cửa); đếm đúng: 27 lệnh bán ở T+1 hoặc T+2, trong đó 2 ở T+1 (chắc chắn), 25 ở T+2 (không biết giờ).
- **CHƯA nhìn:** alpha, KTC, ngưỡng IS, số lệnh hay bất kỳ lệnh nào của walk-forward có luật.

**Dụng cụ:** hai lượt `tools/do1_chi_phi_thuc_thi.py`, ghép `tools/do20_ghep_tung_lenh.py`, băm cache `tools/do25_ke_hoach_vao_lenh.py`. Mã luật, cờ `--khong-t2` và dụng cụ đếm cho (iii)/(iv) viết SAU commit này.

### Câu hỏi
Khi luật T+2 phủ MỌI lệnh mua của walk-forward, alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…`, và kết luận *"THUA chuẩn có ý nghĩa"* có đứng không?

### Luật mới (ghim)
T = phiên lệnh mua khớp. Đếm phiên = số phiên thị trường trong khoảng (ngày mua, ngày xét]; ở walk-forward lịch phiên là HỢP ngày nến của mọi mã trong dữ liệu chạy.

| phiên | cắt lỗ / chốt lời cứng | bán theo tín hiệu, trần thời gian, người dùng |
|---|---|---|
| T+1 | không thể | không thể |
| T+2 | chạm trong phiên → bán ở `min(SL, giá đóng cửa)` (chốt lời: `min(TP, giá đóng cửa)`) | không thể |
| từ T+3 | như cũ: `min(SL, giá mở cửa)` | như cũ: giá mở cửa |

- Cả hai cùng chạm → lấy cắt lỗ (bất biến 3). `min(SL, giá đóng cửa)` ở T+2 là lựa chọn bất lợi: nến ngày không cho biết giá chạm trước hay sau lúc cổ phiếu về. Quyết trước khi thấy số nào.
- Phiên kịch sàn một giá ở T+2: chờ, như hiện nay. Lệnh đang `CLOSING` chờ phiên bán được, như chờ qua phiên kịch sàn.
- Mọi lệnh bán vẫn qua `_gia_ban_that` (trượt giá, lô). Nâng stop (hoà vốn, trailing) như cũ ở mọi phiên chấm.
- KHÔNG đổi: điểm, luật vào, cổng, `stride`, độ trễ khớp lệnh mua, cách chọn ngưỡng IS, trần giữ lệnh. `HET_DU_LIEU` là đóng sổ sách cuối dữ liệu, KHÔNG tính là một lần bán.
- Luật áp cả cho lượt chọn ngưỡng IS.

### Dữ liệu và lượt chạy
- Cache: hai bản chép của `scratch/vibe_cache_goc_20260911`, mỗi lượt một bản; KHÔNG ghi vào bản gốc. Băm `bam_thu_muc` của bản gốc và của từng bản chép, trước và sau — `acf6dca1…` mọi lần. Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…` (như ĐO 29).
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2`, mỗi lượt một worktree của CÙNG commit mã, chạy song song: **A** = thêm `--khong-t2` (luật tắt); **B** = mặc định (luật phủ mọi lệnh mua).

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt B của ĐO 29** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với sổ đã lưu của ĐO 29 (`B_wf_oos.db`): giống hệt từng lệnh.
- (ii) M0: băm cache như mục trên.
- (iii) Ở B: **0** lệnh bán ở T+1; **0** lệnh bán theo tín hiệu hay trần giữ ở T+2; mọi lệnh bán ở T+2 có giá ra ≤ giá nhỏ hơn giữa cắt lỗ ghi trong sổ và giá đóng cửa của phiên ấy (chốt lời cứng đang tắt).
- (iv) Máy đếm thấy được ca DƯƠNG: A có > 0 lệnh bán ở T+1 và > 0 lệnh bán ở giá mở cửa T+2.

### Điểm so sánh đã khai
- **M1** Δalpha = alpha(B) − alpha(A), alpha khớp từng lệnh so rổ, vùng OOS của cache `acf6dca1…`, hiệu hai số in (hai chữ số lẻ), đọc theo bảng kết cục dưới. (leader — người dùng giao: *"việc nào có thể quyết thay tôi thì làm nốt luôn đi"*)
- **M2** KTC 95% của alpha(B) chứa 0 hay không (chuẩn: số 0, vùng OOS ấy). (leader — người dùng giao: *"việc nào có thể quyết thay tôi thì làm nốt luôn đi"*)
- **B1** Số lệnh của A bán ở T+1 và ở giá mở cửa T+2, tách theo lý do ra.
- **B2** Số lệnh của B bán ở T+2.
- **B3** Số lệnh, ngưỡng IS, số lệnh `CLOSING` còn treo và số `HET_DU_LIEU` của A và B.
- **B4** Ghép từng lệnh A ↔ B bằng do20: giống hệt, cùng khoá mà khác, chỉ ở A, chỉ ở B.
- **B5** Dải IS của B.

### Kết cục (ký trước; luật giữ dù số nào)
- **K0:** một trong (i)–(iv) trượt, hoặc một lượt không chạy xong.
- **C — KTC của B chứa 0** (xét trước A, A′, B): số của B được ghi vào `CLAUDE.md` kèm chữ *"chứa 0"*; câu kết luận *"thua chuẩn"* chờ người dùng.
- **B — Quy tắc 1, Δalpha > +0,05:** soát TRƯỚC khi ghi: đối chứng (iii) và (iv), cộng MƯỜI lệnh cùng khoá (mã, ngày tín hiệu) tăng lợi nhuận nhiều nhất từ A sang B, tính lại BẰNG TAY từ nến thô. Không thấy sai → số của B được ghi như kết cục A, kèm câu rằng phần tăng đến từ các lệnh cắt lỗ không thể thực hiện được ở T+1. Thấy sai → K0. (Lượt thử nhanh cho trung bình quanh 0, dấu nào cũng được, nên một mức tăng nhỏ là có thể.)
- **A′ — đúng chiều, lớn:** Δalpha ≤ −0,29 và KTC của B loại 0: như A, cộng báo người dùng rằng ba dòng còn lại của bảng là máy đo cũ.
- **A — đúng chiều, nhỏ:** −0,29 < Δalpha ≤ +0,05 và KTC của B loại 0: `CLAUDE.md` thay số "Máy đo hiện hành" bằng số của B.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Giới hạn (khai trước)
- Luật thanh toán của HÔM NAY được áp cho cả cửa sổ 2021–2026, trong khi thông lệ thanh toán ở đầu cửa sổ có thể đã khác: phép đo mô tả máy đo hôm nay, không mô tả lịch sử.
- Nến ngày không cho biết giờ chạm giá; T+2 lấy phía bất lợi.

### Điều ĐO này KHÔNG làm
Không chạy lại ba dòng còn lại của bảng, không chạy trên cache hiện tại, không đọc sổ thật, không đổi ngưỡng cổng C5 hay `SIGMA_ALPHA` (chúng được đặt trước khi có dữ liệu tiến về phía trước).

## ĐO 42 — LUẬT T+2 Ở SỔ ẢO, LẦN HAI: trần vốn tính cả lệnh chờ bán chưa về; đo lại dòng "BẬT · theo ngày" trên cache `acf6dca1…` (khai 26/12/2026)

> **Khai 26/12/2026 ở một commit RIÊNG, SAU khi ĐO 41 ra K0 và số của nó đã được nhìn, TRƯỚC khi sửa mã và chạy.**
> - ĐO 41 K0 đúng theo chữ đã ký (*"Thấy sai → K0"*): sổ B giữ quá 100% vốn (lỗi 220). Luật T+2 và chữ người dùng duyệt (*"duyệt"*, trích ở mục ĐO 41) không đổi; cái sửa là trần vốn.
> - **Luật giữ DÙ số ra sao.** Kết cục của ĐO này chỉ quyết CHỮ viết ở `CLAUDE.md`.
> - Ngưỡng đọc, đối chứng và kết cục là QUYẾT ĐỊNH CỦA LEADER (26/12/2026, ủy quyền 22/11/2026), không phải người dùng đọc từng ô.

**Đã tra trùng:** ĐO 41 · ĐO 29 · BƯỚC 347 — và một lượt tra từ khoá trên STATE và TIEU-CHI:
- `git grep -niE` cho cặp *trần vốn / vốn cam kết* với `CLOSING`, và `von_dang_cam_ket`: không mục đo nào xét trần vốn đối với lệnh chờ bán.
- ĐO 41: cùng câu hỏi và ngưỡng đọc; K0 vì sổ B vượt trần vốn.
- ĐO 29 (BƯỚC 212): sổ OOS mà lượt A phải tái lập.
- BƯỚC 347: luật T+2 ở sổ ảo.
- **Đã nhìn (mọi số của ĐO 41, cache `acf6dca1…`):** A (luật tắt) 650 lệnh, −1,73% [−2,28 ; −1,17], ngưỡng IS 45, vốn đỉnh 99,90%; B (luật bật, trần cũ) 629 lệnh, −1,51% [−2,05 ; −0,93], ngưỡng IS 45, vốn đỉnh 120,45%, giữ quá 100% ở 21 trên 770 phiên; Δ = +0,22. Ghép A ↔ B: 485 giống hệt, 110 khác, 56 chỉ A, 35 chỉ B; cùng khoá đã đóng 594: 54 tăng, 46 giảm, ròng +117,74 điểm. Mười lệnh tăng nhiều nhất đúng luật trên nến thô. A bán ở T+1: 46 lệnh cắt lỗ, 40 có trong B — 19 bán ở T+2 (ròng −4,9 điểm), 21 giữ quá T+2 vì giá đã hồi (ròng +113,5 điểm). Vì thế Δ > +0,05 được DỰ KIẾN lại.
- **CHƯA nhìn:** alpha, KTC, ngưỡng IS, số lệnh hay bất kỳ lệnh nào của một lượt chạy có trần vốn đã sửa.

**Dụng cụ:** hai lượt `tools/do1_chi_phi_thuc_thi.py`, ghép `tools/do20_ghep_tung_lenh.py`, băm cache `tools/do25_ke_hoach_vao_lenh.py`, đếm `tools/do41_dem_ban_t2.py`. Mã sửa trần và phần đếm cho (v) và B6 viết SAU commit này.

### Câu hỏi
Như ĐO 41: khi luật T+2 phủ MỌI lệnh mua của walk-forward, alpha OOS của dòng "BẬT · theo ngày" đổi bao nhiêu trên cache `acf6dca1…`, và kết luận *"THUA chuẩn có ý nghĩa"* có đứng không?

### Luật (ghim)
Bảng T+1 / T+2 / từ T+3 và mọi điều của mục ĐO 41 giữ nguyên, thêm một điều về trần vốn:
- Lệnh `CLOSING` vẫn tính vào vốn cam kết khi lệnh bán của nó **chưa khớp được ở phiên mở cửa kế tiếp vì cổ phiếu chưa về** (số phiên từ ngày mua tới phiên đang xét, cộng 1, nhỏ hơn 3), đếm bằng cùng lịch phiên và cùng cấu hình với lúc khớp bán.
- Chờ vì kịch sàn một giá hay vì mã không có nến: như cũ, không tính. Đó là giới hạn có từ trước, không sửa ở đây.
- Lệnh mua khớp trước mốc và lượt `--khong-t2`: trần vốn như cũ.

### Dữ liệu và lượt chạy
- Cache: hai bản chép MỚI của `scratch/vibe_cache_goc_20260911`, mỗi lượt một bản; KHÔNG ghi vào bản gốc. Băm `bam_thu_muc` của bản gốc và từng bản chép, trước và sau — `acf6dca1…` mọi lần. Bộ nhớ hậu nghiệm: bản chép sha256 `e8b44cf8…`.
- Hai lượt `tools/do1_chi_phi_thuc_thi.py --mot-luot 2`, mỗi lượt một worktree MỚI của CÙNG commit mã, chạy song song: **A** = thêm `--khong-t2`; **B** = mặc định. Sổ của ĐO 41 được chép riêng, không ghi đè.

### Đối chứng của máy đo (trượt thì K0)
- (i) **A tái lập lượt B của ĐO 29** — 650 lệnh, −1,73%, KTC [−2,28 ; −1,17], ngưỡng IS 45; ghép với `B_wf_oos.db` của ĐO 29: giống hệt từng lệnh.
- (ii) M0: băm cache như mục trên.
- (iii) Ở B: **0** lệnh bán ở T+1; **0** lệnh bán theo tín hiệu hay trần giữ ở T+2; mọi lệnh bán ở T+2 có giá ra ≤ giá nhỏ hơn giữa cắt lỗ ghi trong sổ và giá đóng cửa của phiên ấy.
- (iv) Máy đếm thấy được ca DƯƠNG: A có > 0 lệnh bán ở T+1 và > 0 lệnh bán ở giá mở cửa T+2.
- (v) **Vốn cam kết đỉnh ≤ 100%** ở vùng OOS và ở MỌI dòng IS, của cả A lẫn B, tính từ dòng sổ theo ngày (lệnh giữ ở phiên d khi ngày mua ≤ d < ngày bán; lệnh còn `CLOSING` giữ tới hết), KHÔNG qua `von_dang_cam_ket()`. Phần vượt do chờ kịch sàn hay mã không nến cũng là trượt; khi ấy báo nguồn của nó.

### Điểm so sánh đã khai
- **M1** Δalpha = alpha(B) − alpha(A), alpha khớp từng lệnh so rổ, vùng OOS của cache `acf6dca1…`, hiệu hai số in (hai chữ số lẻ), đọc theo bảng kết cục dưới. (leader — người dùng giao: *"việc nào có thể quyết thay tôi thì làm nốt luôn đi"*)
- **M2** KTC 95% của alpha(B) chứa 0 hay không (chuẩn: số 0, vùng OOS ấy). (leader — người dùng giao: *"việc nào có thể quyết thay tôi thì làm nốt luôn đi"*)
- **B1** Số lệnh của A bán ở T+1 và ở giá mở cửa T+2, tách theo lý do ra.
- **B2** Số lệnh của B bán ở T+2.
- **B3** Số lệnh, ngưỡng IS, số lệnh `CLOSING` còn treo, số `HET_DU_LIEU` và vốn đỉnh của A và B.
- **B4** Ghép từng lệnh A ↔ B bằng do20: giống hệt, cùng khoá mà khác, chỉ ở A, chỉ ở B.
- **B5** Dải IS của B.
- **B6** Phần góp vào hiệu lợi nhuận ròng của các lệnh cùng khoá đã đóng ở cả hai, tách theo cách A bán lệnh ấy: cắt lỗ ở T+1 (trong đó: B bán ở T+2 · B giữ quá T+2) · cắt lỗ ở T+2 · bán theo tín hiệu hay trần giữ ở giá mở T+2 · còn lại.

### Kết cục (ký trước; luật giữ dù số nào)
- **K0:** một trong (i)–(v) trượt, hoặc một lượt không chạy xong.
- **C — KTC của B chứa 0** (xét trước A, A′, B): số của B được ghi vào `CLAUDE.md` kèm chữ *"chứa 0"*; câu kết luận *"thua chuẩn"* chờ người dùng.
- **B — Quy tắc 1, Δalpha > +0,05:** soát TRƯỚC khi ghi: đối chứng (iii), (iv), (v), cộng MƯỜI lệnh cùng khoá tăng lợi nhuận nhiều nhất từ A sang B, tính lại BẰNG TAY từ nến thô. Không thấy sai → số của B được ghi như kết cục A, kèm câu rằng phần tăng đến từ các lệnh cắt lỗ không thể thực hiện được ở T+1. Thấy sai → K0.
- **A′ — đúng chiều, lớn:** Δalpha ≤ −0,29 và KTC của B loại 0: như A, cộng báo người dùng rằng ba dòng còn lại của bảng là máy đo cũ.
- **A — đúng chiều, nhỏ:** −0,29 < Δalpha ≤ +0,05 và KTC của B loại 0: `CLAUDE.md` thay số "Máy đo hiện hành" bằng số của B.
- Ngưỡng IS của B khác 45: báo kèm; Δalpha khi ấy gộp cả phần đổi ngưỡng.

### Giới hạn (khai trước)
- **Mô hình lệnh đặt:** cắt lỗ chạm ở T+1 mà giá hồi lại trước phiên T+2 thì KHÔNG bán (ký 25/12, trước mọi con số). Người dùng có thể chọn khác; khi ấy ĐO này bị bỏ.
- Luật thanh toán của HÔM NAY được áp cho cả cửa sổ 2021–2026.
- Nến ngày không cho biết giờ chạm giá; T+2 lấy phía bất lợi.
- Đây là lượt đo thứ hai cho cùng câu hỏi, khai sau khi đã nhìn số của lượt đầu: nó không còn là phép đo mù.

### Điều ĐO này KHÔNG làm
Không chạy lại ba dòng còn lại của bảng, không chạy trên cache hiện tại, không đọc sổ thật, không đổi ngưỡng cổng C5 hay `SIGMA_ALPHA`, không sửa cách tính trần vốn khi chờ kịch sàn.
