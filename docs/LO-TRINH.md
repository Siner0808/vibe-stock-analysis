# LỘ TRÌNH — hai đích, năm giai đoạn

**Người dùng duyệt khung ngày 08/10/2026** (câu trả lời nguyên văn ở mục
*Quyết định*). Bản này chép NỘI DUNG trang leader trình ngày ấy; giai đoạn A
bắt đầu từ BƯỚC 164. Mã mốc (`A1`, `B2`, `H1`…) là địa chỉ để mỗi BƯỚC trỏ tới:
từ BƯỚC 164, mục BƯỚC trong `docs/STATE.md` phải có một dòng `**Mốc:** <mã>`
(hoặc `**Mốc:** quy-trinh — <lý do>` cho việc quy trình thuần). Gác:
`tests/test_moc_lo_trinh.py`.

> **Luật của file này (cùng luật HANDOFF): KHÔNG ghim con số sẽ trôi.** Ngày
> và điều kiện ra của giai đoạn là QUYẾT ĐỊNH (ổn định). Số đo thì có NGÀY và
> LỆNH tái lập kèm theo, hoặc được gọi thẳng là ƯỚC LƯỢNG. Phần *Ý tưởng* là
> ĐỀ XUẤT CHƯA ĐO.

Sửa file này là sửa một LUẬT: nó nằm trong danh sách file luật của Quy tắc 3
(`tools/buoc_cham_luat.py`), nên BƯỚC nào chạm nó phải hỏi sổ tay thật.

---

## Quyết định (nguyên văn trả lời của người dùng, 08/10/2026)

Hộp hỏi ở phiên leader. Mỗi dòng: câu hỏi → câu trả lời **nguyên văn**.

| Câu hỏi | Trả lời |
|---|---|
| Khung lộ trình "hai đích + năm giai đoạn" | *"duyệt"* |
| Giảm phần việc quy trình: soát tự động mỗi tuần, chỉ hỏi NotebookLM cho những BƯỚC đổi kết luận đo hoặc đổi luật | *"Đồng ý"* |
| Khoá Claude API | *"Để tới giai đoạn B (Recommended)"* — chưa đặt; không BƯỚC nào của giai đoạn A làm gì về khoá |
| Bắt đầu giai đoạn A | *"Làm ngay"* |

## Quyết định (nguyên văn trả lời của người dùng, 09/10/2026)

Phiên quyết định A5, hộp hỏi ở phiên leader (BƯỚC 166). Mã Q trỏ vào `docs/QUYET-DINH-CHO.md`.

| Mã | Câu hỏi | Trả lời |
|---|---|---|
| Q1 | Đường quét thật có nạp 44 mẫu bộ nhớ không | *"Giữ 0 mẫu (Recommended)"* |
| Q2 | Vế 3 của điều kiện dừng | *"Giữ tạm, sửa ở GĐ C (Recommended)"* — giữ luật hiện tại; giai đoạn C thiết kế lại thành "lùi về phiên bản trước" thay vì ngừng đặt lệnh, chốt bằng văn bản trước khi sổ đủ mẫu (mốc **C6** dưới đây). **Cập nhật 22/12/2026 (BƯỚC 336):** *"Chốt luật bằng chữ trước (Recommended)"*: luật đã ghi ở mốc **C6**; mã (lượt 2) chờ bản thứ hai. |
| Q3 | Địa chỉ app Streamlit Cloud | người dùng đưa URL; **cố ý không lưu trong repo công khai** (app dùng khoá API trả phí của người dùng) |
| Q4 | Mã thiếu giá thì từ chối cả bảng | *"Chờ số đếm thật (Recommended)"* |
| Q5 | `luu_do18` / `luu_do20` | *"Xoá cả hai (Recommended)"* (02/10/2026), xác nhận lại *"Đưa lại vào Thùng rác"* (09/10/2026) |
| Q6 · Q8 | `vnii` gửi `operation` · báo lỗi `vnstock_ezchart` | *"Theo đề xuất cả hai (Recommended)"* |
| Q7 | Dữ liệu BCTC trong repo công khai | *"Tôi đọc điều khoản rồi báo (Recommended)"* — vẫn CHỜ |
| Q10 (A4) | Tách `docs/STATE.md` theo tháng | *"Không tách (Recommended)"* |

## Quyết định (nguyên văn trả lời của người dùng, 05/11/2026)

Phiên quyết định sau soát pipeline chỉ đọc (BƯỚC 255, hộp hỏi ở phiên leader).

| Câu hỏi | Trả lời |
|---|---|
| Sửa lỗi tài liệu do soát pipeline | *"Một BƯỚC 255 sửa hết (Recommended)"* |
| Dow trong lộ trình | *"Thêm hàng riêng (Recommended)"* — hàng **B7** dưới đây |
| `architecture_asbuilt.html` | *"Gắn nhãn HẾT ĐÚNG + trỏ sang SVG (Recommended)"* |
| Ba phát hiện về sản phẩm (quét chạy sau đóng cửa · bản tin không có đường giao · chấm bóng và sân đấu không có cron) | *"Ghi danh sách chờ, bàn sau (Recommended)"* — mục *Danh sách chờ* ở cuối |

Cùng ngày, phiên quyết định kế (BƯỚC 256; ba hàng đầu đã xử lý; hàng bản tin chốt ở BƯỚC 258 bằng Telegram):

| Câu hỏi | Trả lời |
|---|---|
| Giờ quét | *"Chấp nhận, dọn cho khớp (Recommended)"* — chọn hơn việc dựng bộ hẹn giờ ngoài để có cảnh báo trong phiên thật |
| Chấm bóng và sân đấu có cần cron | *"Kiểm trước, rồi quyết (Recommended)"* |
| Phạm vi BƯỚC 256 | *"Giao ngay, đủ (i)+(ii)+(iii) (Recommended)"*, rồi *"Tách (ii) ra, giao (i)+(iii) trước (Recommended)"* |
| Đường giao bản tin (T3) | *"GitHub Issue → email (Recommended)"* — leader nêu sau đó repo là CÔNG KHAI nên mục này tách ra; 06/11/2026 người dùng chọn lại *"Telegram (Recommended)"*, BƯỚC 258 dựng (xem *Danh sách chờ*) |
| Dow phần 2 | *"Hoãn tới sau v1.0 (Recommended)"* — 🔴 HẾT ĐÚNG 23/11/2026: quyết định mới hơn ở mục ngay dưới (BƯỚC 306) |

## Quyết định (nguyên văn trả lời của người dùng, 23–27/11/2026): Dow phần 2

Thay quyết định 05/11/2026 *"Hoãn tới sau v1.0 (Recommended)"* ở hàng trên. Ba lần, mỗi lần mới hơn lần trước; đặc tả `DAC-TA-DOW2.md` (25/11/2026, ngoài repo) và bản tự đủ của nó nằm ở `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 39.

| Ngày | Câu hỏi | Trả lời |
|---|---|---|
| 23/11/2026 | chuỗi thứ hai cho Dow phần 2 | *"làm phương án A"* (VN30 + VNMidcap) và *"đồng ý"* với hướng: ô trạng thái MÔ TẢ (đã xác nhận / không xác nhận / đang chờ) VN30–VNMidcap trên app, KHÔNG phải tín hiệu, KHÔNG vào bộ lọc vào lệnh; mã viết mới trên nhật ký sự kiện phần 1; đo mô tả khai trước |
| 25/11/2026 | Dow phần 2 *"đồng ý cả 5"* (năm khuyến nghị của đặc tả) | *"duyệt"* |
| 27/11/2026 | bắt đầu Dow phần 2 ngay, khi lượt chạy chính thức ĐO 38 đang chiếm máy | *"Bắt đầu ngay (Recommended)"*: giao một phiên con làm Lát 0 (ký ĐO 39); merge vẫn chờ sau kết cục C4 |

**Việc này KHÔNG làm chậm các mốc sản phẩm A/B/C** của lộ trình (đặc tả mục 7 câu 3): nó là hàng **B7**, ngoài lịch 30/11/2026 của giai đoạn B, chạy bằng các lát nhỏ ở các BƯỚC riêng, và không đổi ngày nào của v1.0 (28/02/2027). Ngoài Lát 0 (văn bản), mỗi lát còn lại phải qua năm cổng như mọi BƯỚC.

---

## Hai đích

Hai đích chạy theo hai nhịp khác nhau; gộp chúng vào một là lý do dự án trông
như không có đích. Đích 1 ta tự quyết được ngày về. Đích 2 do dữ liệu quyết nhịp.

### Đích 1 — "máy học được", v1.0 vào **28/02/2027**

Agent tự giao dịch ảo, tự rút bài học, minh bạch. Nghiệm thu bằng bảy tiêu chí
đo được:

- **T1** — Chạy tự động 20 phiên liền, không ai phải can thiệp. ⚠️ **Trạng thái 04/12/2026: CHƯA ĐẠT** (ghi 04/12/2026, BƯỚC 319). Cách đếm người dùng chọn 04/12/2026, nguyên văn: *"20 phiên gần nhất, chặt (Recommended)"*, rồi *"Tác vụ 15:40 là tự động (Recommended)"*: một phiên (ngày của `lich_giao_dich.cac_phien`) tính là "chạy" khi có một lượt `quet-so-lenh.yml` thành công do cron lịch hoặc do tác vụ Windows `VibeStock_BamQuet_1540` bấm; "can thiệp" là lượt `workflow_dispatch` không phải của tác vụ, `attempt` > 1, lượt chạy hỏng, hoặc phiên không có lượt thành công; PR mã không phải can thiệp. Kết quả: trong 20 phiên gần nhất (05/11–03/12/2026) **17/20 phiên sạch**, chuỗi sạch hiện tại 15 phiên (12/11–03/12); ba phiên dừng là 09/11 · 10/11 · 11/11 (quanh ngày hãng gỡ `vnstock`, BƯỚC 267: bốn lượt lịch hỏng, hai lượt bấm tay, và sổ thật không có dòng `decisions` nào cho phiên 10/11). Chuỗi sạch dài nhất từ 28/09/2026: 29 phiên (chỉ để biết). Còn thiếu (ƯỚC LƯỢNG): 5 phiên sạch; nếu 04 · 07 · 08 · 09 · 10/12/2026 đều sạch thì T1 đạt khi hết phiên 10/12/2026. T1 phụ thuộc máy của người dùng bật lúc 15:40: phiên 16/11 và 30/11 chỉ có lượt do tác vụ; phiên 03/12 tác vụ không bấm và chỉ lượt cron lịch cứu. Giới hạn: sửa tay sổ trên Sheets và tắt/bật workflow không thấy được bằng lệnh. Quy tắc và lệnh nguyên văn: `docs/STATE.md` BƯỚC 319. 🔴 **HẾT ĐÚNG 11/12/2026 (BƯỚC 324): các câu *CHƯA ĐẠT*, *17/20 phiên sạch* và *Còn thiếu (ƯỚC LƯỢNG): 5 phiên sạch* ở trên là số của 04/12/2026; giữ nguyên chữ làm lịch sử.** ✅ **Trạng thái 11/12/2026: ĐẠT** (ghi 11/12/2026, BƯỚC 324), cùng cách đếm của BƯỚC 319, không đổi một chữ: 20 phiên gần nhất (12/11–10/12/2026) **20/20 sạch**, chuỗi sạch hiện tại 20 phiên. Đọc kèm: (1) T1 vẫn phụ thuộc máy của người dùng bật lúc 15:40: ba phiên (16/11 · 30/11 · 07/12/2026) chỉ có lượt do tác vụ, không có lượt lịch cùng ngày. (2) Một lần đếm độc lập, gán lượt chạy theo nến đã đóng lúc 15:30 thay vì theo ngày lịch, cho **19/20**; chỗ lệch DUY NHẤT là lượt `workflow_dispatch` 18/11/2026 15:40:03 không có dòng nào trong log của tác vụ, mà luật người dùng chốt (tạo trong 15:40–15:45 một ngày làm việc) tính là tác vụ; coi nó là bấm tay thì T1 là 19/20. (3) Ngày 04/12/2026 leader sửa kịch bản `../vibe_bam_quet/bam_quet.ps1` của tác vụ (thêm thử lại và ghi log; người dùng: *"Thêm thử lại và ghi log (Recommended)"*) sau khi `gh` treo ngày 03/12: đó là sửa máy móc NẰM TRONG cửa sổ 20 phiên, không phải một lượt chạy nên không đổi số đếm; phiên 03/12 không có lượt `workflow_dispatch` nào (hai lượt lịch thành công), phân loại giữ như BƯỚC 319. (4) Chuông `Chuông báo quét` đỏ lúc 10/12/2026 00:10 UTC (hỏi ngày 10/12 trước khi phiên mở) không phải lượt của `quet-so-lenh.yml` nên luật không tính; lượt 15:40 ngày 10/12 thành công. Giới hạn cũ giữ nguyên. T1 đạt KHÔNG có nghĩa v1.0 xong: T2 · T5 chưa đạt, T7 chưa có dòng đo. Lệnh và đầu ra: `docs/STATE.md` BƯỚC 324.
  🔴 **HẾT ĐÚNG 29/12/2026 (BƯỚC 349): câu *"Trạng thái 11/12/2026: ĐẠT"* cùng các số *"20/20 sạch"* và *"chuỗi sạch hiện tại 20 phiên"* ở trên là số của 11/12/2026; giữ nguyên chữ làm lịch sử.** ⚠️ **Trạng thái 29/12/2026: CHƯA ĐẠT** (ghi 29/12/2026, BƯỚC 349), cùng cách đếm của BƯỚC 319, không đổi một chữ: 20 phiên gần nhất (01/12–28/12/2026) **19/20 sạch**, chuỗi sạch hiện tại **1** (dài nhất từ 28/09/2026: 30, kết thúc 24/12/2026). Phiên dừng duy nhất là 25/12/2026: một lượt cron bị huỷ ở trần 40 phút (lượt 51810406453; hai lượt khác cùng ngày thành công). Cửa sổ 20 phiên đầu tiên không còn 25/12 kết thúc **25/01/2027** — ƯỚC LƯỢNG, giả định mọi phiên tới đó đều sạch (`lich_giao_dich.cac_phien`: phiên thứ 20 sau 25/12). Đọc kèm: phiên 28/12 sạch chỉ nhờ tác vụ 15:40; hai lượt cron của ngày ấy chạy lúc 02:20 và 03:45 ICT ngày 29/12 nên luật tính chúng cho ngày 29/12. Lệnh và đầu ra: `docs/STATE.md` BƯỚC 349.
- **T2** — Mọi lệnh đóng có bài học bằng lời và nhãn nguyên nhân trong vòng 1 phiên. ⚠️ **Trạng thái 04/12/2026: CHƯA ĐẠT** (ghi 04/12/2026, BƯỚC 319). Cách đếm người dùng chọn 04/12/2026, nguyên văn: *"Như chuông, thêm giờ ghi (Recommended)"*: quần thể là lệnh tiến-về-trước đã đóng, mở từ 28/09/2026 (`so_bai_hoc.NGAY_NHAT_KY_BAT_DAU`); nửa "bài học bằng lời" chỉ tính cho lệnh đóng từ 26/10/2026 (`hau_kiem_loi.NGAY_HAU_KIEM_LOI_BAT_DAU`); một lệnh đạt khi có CẢ dòng `hau_kiem` trạng thái `DAT` (ngày ICT của `viet_luc` của dòng `DAT` sớm nhất ≤ hết phiên kế tiếp sau ngày đóng) VÀ nửa ĐÓNG của nhật ký có nguyên nhân (nửa này chỉ kiểm "có mặt bây giờ": nhật ký không có mốc giờ ghi). Kết quả: 6 lệnh đóng từ 26/10/2026, **5 đạt, 1 trượt**: #128 TCB đóng 28/10, hạn hết 29/10, dòng `DAT` duy nhất ghi 30/10/2026 00:28:56 (+07:00), trễ 28 phút; nguyên nhân là giờ chạy của lượt `hau-kiem-loi.yml` (lượt 40921578188 tạo 00:27:56 ICT ngày 30/10, cron `17 11` UTC trễ khoảng sáu giờ). Liệt kê riêng, không tính: 10 lệnh mở từ 28/09 đóng trước 26/10 (nguyên nhân đủ; dòng `DAT` ghi bù 26–29/10 nên không "trong 1 phiên") và 4 lệnh mở trước 28/09; không lệnh nào còn trong hạn (lệnh đóng gần nhất của quần thể: 04/11/2026). Mẫu nhỏ: 6 lệnh. Quy tắc và lệnh nguyên văn: `docs/STATE.md` BƯỚC 319. ⚠️ **Ghi 11/12/2026 (BƯỚC 325, lô sửa file luật):** người dùng 04/12/2026, nguyên văn: *"Giữ luật, T2 ghi trượt (Recommended)"* (`docs/STATE.md` BƯỚC 320, mục *Quyết định*). Phương án ấy nói ba điều: (1) KHÔNG đổi quy tắc đếm sau khi đã thấy số (bất biến 7 của `NGUYEN-TAC-DO-LUONG.md`); (2) #128 là một lần trượt vĩnh viễn — kết quả sau khi sửa giờ chạy (BƯỚC 320) chỉ báo kèm, không thay lần trượt; (3) v1.0 nói thẳng T2 chưa đạt, như T5. Câu tiêu chí và dòng trạng thái 04/12/2026 ở trên giữ nguyên.
- **T3** — Bản tin cuối ngày của agent tới tay người dùng. 🔴 HẾT ĐÚNG 06/11/2026 (BƯỚC 258): câu cũ
  *"chưa có đường giao … `grep -rn "ban_tin" .github` rỗng"* (05/11/2026). Nay có `gui-ban-tin-telegram.yml`
  (sau mỗi lượt quét thành công, một bản tin mỗi ngày phiên, qua Telegram). ⚠️ Tiêu chí CHƯA đạt: chưa có lượt
  chạy thật nào cho tới khi người dùng đặt hai secret (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`); đạt khi một lượt
  `gui-ban-tin-telegram.yml` xanh VÀ người dùng báo đã nhận bản tin; xem *Danh sách chờ*. 🔴 **HẾT ĐÚNG 11/11/2026 (BƯỚC 268) — T3 ĐÃ ĐẠT:** hai secret đặt 06–07/11 (`gh secret list`), lượt `gui-ban-tin-telegram.yml` đầu tiên có bản tin = 42776708495 (10/11/2026, `success`; sau đó 42992357278 · 43059326693 · 43072639046 ngày 11/11, `gh run list --workflow gui-ban-tin-telegram.yml`), và người dùng trả lời 11/11/2026: *"Đã nhận"*.
- **T4** — Sân đấu có ít nhất 3 phương án bóng so với rổ, kèm khoảng tin cậy. ⚠️ **Trạng thái 04/12/2026: CHƯA ĐẠT** (ghi 04/12/2026, BƯỚC 319). Cách đếm người dùng chọn 04/12/2026, nguyên văn: *"Tính 3 thăm dò, đòi KTC thật (Recommended)"*: ba phương án `PB-001` · `PB-002` · `PB-003` của `docs/phuong-an-bong.json` đều thuộc lớp `tham_do` (C2: không tính K, không bao giờ lên bản) và ĐƯỢC tính là "phương án bóng"; "kèm khoảng tin cậy" là `tools/san_dau.py bang --nguon-gia mang` in một KTC thật so với rổ (thước 1) cho ≥ 3 phương án, không phương án nào mang nhãn "mẫu quá ngắn" của chính công cụ. Kết quả (giá tới 03/12/2026, cửa sổ 28/09–03/12, 48 phiên): `PB-001` KTC thước 1 [−0,078 ; +0,062] và `PB-002` [−0,072 ; +0,030] (n = 48, độ phủ đo được 92,0%); `PB-003` *"mẫu quá ngắn (n=36 < 40): không in KTC"* (cửa sổ riêng từ 14/10/2026). Còn thiếu (ƯỚC LƯỢNG): 4 phiên cho `PB-003` (04 · 07 · 08 · 09/12/2026), tức đo lại sau phiên 09/12; chưa biết độ phủ lúc n = 40 có ≥ 90% không. Hai điều đọc kèm: cả ba là thăm dò; và `PB-001` trùng đường thật phát lại trong cửa sổ này ("lệnh KHÁC đường thật: 0", thước 2 = +0,000 [+0,000 ; +0,000]: luật nghỉ 7 ngày chưa lần nào kích hoạt), nên mới khác đường thật trên giấy. Cùng lượt đo, công cụ in đường thật phát lại khớp sổ thật 1/10 lệnh, khác 14 lệnh: đã biết, `docs/STATE.md` :24861 và BƯỚC 240–241. Quy tắc và lệnh nguyên văn: `docs/STATE.md` BƯỚC 319. 🔴 **HẾT ĐÚNG 11/12/2026 (BƯỚC 324): các câu *CHƯA ĐẠT*, *n=36* của `PB-003` và *Còn thiếu (ƯỚC LƯỢNG): 4 phiên* ở trên là số của 04/12/2026; giữ nguyên chữ làm lịch sử.** ✅ **Trạng thái 11/12/2026: ĐẠT** (ghi 11/12/2026, BƯỚC 324), cùng quy tắc của BƯỚC 319: giá tới 10/12/2026 (nến cuối và quyết định cuối đều 10/12 ở cả 71 mã), cửa sổ 28/09–10/12, 53 phiên; KTC thước 1 so với rổ: `PB-001` [−0,061 ; +0,067] và `PB-002` [−0,068 ; +0,026] (n = 53), `PB-003` [−0,035 ; +0,000] (n = 41, cửa sổ riêng từ 14/10/2026); độ phủ đo được in kèm 92,0% (lưới n = 40); không dòng nào mang nhãn *"mẫu quá ngắn"*. **KHÔNG có nghĩa là có lợi thế:** một KTC in ra không phải một lợi thế; KTC của `PB-001` và `PB-002` CHỨA 0, cận trên của `PB-003` in ra +0,000 (làm tròn ba chữ số: chạm 0, không đọc được dấu thật). Cả ba vẫn là thăm dò (`tham_do`); `PB-001` vẫn trùng đường thật phát lại (thước 2 = +0,000 [+0,000 ; +0,000]); `PB-003` mới có 2 lệnh đóng. Công cụ vẫn in đường thật phát lại khớp sổ thật 1/10 lệnh, khác 14 lệnh (đã biết, không điều tra ở đây). T4 đạt KHÔNG có nghĩa v1.0 xong: T2 · T5 chưa đạt, T7 chưa có dòng đo. Lệnh và đầu ra: `docs/STATE.md` BƯỚC 324.
- **T5** — Agent tự soạn ít nhất 1 đề xuất ứng viên mỗi tháng; người dùng duyệt một chạm. ⚠️ **Trạng thái tháng 12/2026: KHÔNG ĐẠT** (ghi 04/12/2026, BƯỚC 318, theo kết cục BƯỚC 317 · ĐO 40 ngày 03/12/2026): máy soạn ứng viên chạy MỘT lần chính thức, **0/11 phiếu qua cổng**; cổng khả thi loại ở mức nguồn (rào 0,0255 > trần 0,0183), cổng lực loại từng spec. Cách đếm đúng như người dùng chọn (03/12/2026, nguyên văn: *"Có ≥ 1 phiếu qua cổng, tới tay anh (Recommended)"*): một đề xuất chỉ tính khi qua cổng khả thi VÀ cổng lực; tháng mà mọi bản nháp bị loại thì ghi "không đạt" kèm lý do; không bao giờ hạ cổng để có phiếu. Người dùng 03/12/2026, nguyên văn: *"Lát 1 nhỏ, ghi không đạt (Recommended)"* — Lát 2–3 của C3 dừng tới khi có nguồn dữ liệu mới (giai đoạn D, từ 01/03/2027); v1.0 nói thẳng T5 chưa đạt. Câu tiêu chí ở trên giữ nguyên. `docs/STATE.md` BƯỚC 317.
- **T6** — Vòng học đã chứng minh trên thị trường giả có lợi thế cài sẵn: nó tìm ra, xác nhận và nâng cấp đúng. ⚠️ **CHƯA chứng minh** (25/11/2026, BƯỚC 296): lượt chạy chính thức của ĐO 37 cho *"KẾT CỤC: TRƯỢT ở A0, PT"* — A0 = 421/1000 (ngưỡng ≤ 317) và PT: G′ `QUA` 41/100 (dải [7 ; 26]); mười hai tiêu chí còn lại ĐẠT. Sửa bộ phận sai rồi chạy lại trên dòng hạt MỚI (người dùng, 25/11/2026: *"ok tiếp tục làm theo đề xuất của bạn"*); không hạ ngưỡng. `docs/STATE.md` BƯỚC 296. ⚠️ **ĐO 38 đã KÝ (26/11/2026, BƯỚC 303; lượt chạy ở BƯỚC 304)**: bảng sửa (A0 ≤ 307 theo mức ngẫu nhiên đo ở dòng 1, dải PT [31 ; 62] đo ở chính G′, thêm M1 · M2 cho thị trường NULL có nhớ) trên dòng hạt 6 · 7 · 8 · 9; T6 vẫn CHƯA chứng minh cho tới khi lượt chạy ấy có kết cục. 🔴 **HẾT ĐÚNG 27/11/2026 (BƯỚC 304): hai câu *"CHƯA chứng minh"* ở trên và câu *"T6 vẫn CHƯA chứng minh cho tới khi lượt chạy ấy có kết cục"* không còn đúng; giữ nguyên chữ làm lịch sử.** ✅ **T6 ĐÃ chứng minh — CHỈ trong thị trường giả** (27/11/2026, BƯỚC 304): lượt chạy chính thức của ĐO 38 (dòng hạt 6 · 7 · 9 · 8, mỗi dòng MỘT lần, đọc kết cục MỘT lần) cho *"KẾT CỤC: DAT"* — cả 16 tiêu chí ĐẠT (A 400 ≥ 320 · A0 281 ≤ 307 · PT: G′ `QUA` 41 trong [31 ; 62] và báo động NULL 7 ≤ 12 · M1 3 ≤ 50 · M2 sd z′ 1,0409 trong [0,8 ; 1,25] · mười một tiêu chí còn lại ĐẠT), không hạ ngưỡng, không đổi bộ sinh. **Giới hạn (mục 11 của `docs/thiet-ke-c4-thi-truong-gia.md`, nguyên văn ý):** không nói thị trường thật có lợi thế (đích 2 vẫn do UV-001 và C5 quyết); không nói vòng bắt được mọi loại lợi thế (khuôn ứng viên chỉ là tổ hợp tuyến tính năm thành phần giá); không đo lợi nhuận; không chứng minh đường thật nâng cấp được; mô hình sinh là một họ. **Giới hạn thêm của chính ĐO 38 (Sau khi nhìn):** A0 ĐẠT với biên 26/307; M1 = 3/1.000 qua gần như miễn phí vì spec `mono_*` có ΔIC_true âm ở NULL-M (M2 mới có lực); PT phán theo tỷ lệ trên 100 thị trường với dải rộng; B3 (sd z ở NULL Tầng 2) không tính được. `docs/STATE.md` BƯỚC 304.
- **T7** — Việc quy trình chiếm tối đa 1/3 số BƯỚC mỗi tuần.

### Đích 2 — "có lợi thế thật", phán quyết đầu tiên **≈ đầu tháng 11/2027** (ƯỚC LƯỢNG)

Trang đã duyệt ghi **03/11/2027**; cách đếm của mã cho **05/11/2027** (mục dưới; trước BƯỚC 298 là 04/11/2027).
🔴 **HẾT ĐÚNG 19/12/2026 (BƯỚC 327): *"cách đếm của mã cho **05/11/2027**"* và *"một ước lượng dựa vào lịch nghỉ chưa công bố"* là số của lúc lịch nghỉ 2027 chưa công bố; giữ chữ làm lịch sử.** ✅ Từ 19/12/2026 cách đếm của mã (lịch HOSE công bố 11/12/2026, mục dưới) cho **08/11/2027** (thứ Hai); vẫn là ƯỚC LƯỢNG theo nghĩa ở mục dưới.
Một phiên chênh nằm trong sai số của một ước lượng dựa vào lịch nghỉ chưa công
bố. Dữ liệu quyết nhịp; đẩy nhanh hơn thì phá kỷ luật đo. Hai đồng hồ dữ liệu:

- **H1** — UV-001 (`docs/ung-vien.json`) được đọc đúng MỘT lần, ở phiên có nhãn
  thứ `cham_bong.MOC_DOC`. Nhãn của phiên T cần giá tới T+22 (`cham_bong.NHIP` + 1),
  nên cần `MOC_DOC` + `NHIP` + 1 phiên giao dịch kể từ ngày khai 02/10/2026.
- **H2** — Điều kiện dừng C5 cần `paper_metrics.N_TOI_THIEU` lệnh đóng mới kết
  luận được. Nhịp vào lệnh chưa ổn định, nên mốc này là một **khoảng ƯỚC LƯỢNG
  rộng** (leader ước: từ quý 1/2027 tới quý 1/2028), không phải một ngày.
  🔴 **HẾT ĐÚNG 22/12/2026 (BƯỚC 336): khoảng *quý 1/2027 tới quý 1/2028* là ước
  ngày 08/10/2026.** Theo nhịp thật, **ƯỚC LƯỢNG** (tuyến tính, bỏ qua mùa vụ) sổ
  chạm `paper_metrics.N_TOI_THIEU` trong khoảng **01/2028 tới 06/2028**. Đầu vào:
  20 lệnh tiến-về-trước đã đóng, đọc 22/12/2026 bằng `tools/doc_so_that.py` (bộ
  đếm của điều kiện dừng còn loại lệnh ghi lô và lệnh sự kiện quyền, nên có thể
  muộn hơn). Sửa ước lượng này là QUYẾT ĐỊNH CỦA LEADER. Cách tính:

  ```bash
  ./.venv/Scripts/python.exe -c "import datetime as d, paper_metrics as p; n=20; t=d.date(2026,12,22); print(*[t+d.timedelta(days=round((p.N_TOI_THIEU-n)*(t-m).days/n)) for m in (d.date(2026,8,28), d.date(2026,9,28))])"
  ```

  In `2028-06-13 2028-01-21` (đếm từ 28/08 và từ 28/09/2026).

Kỳ vọng thật lòng: bản khai UV-001 ghi kết cục hợp lý là `DANG CHAM`, chưa phải
`QUA`. Đích 2 có thể kết thúc bằng "họ tín hiệu này không có lợi thế" — đó là một
kết quả hợp lệ, và là lý do Đích 1 phải đứng được độc lập.

**Ngày đầu tháng 11/2027 là ƯỚC LƯỢNG, và cách tính lại** (đo 08/10/2026):

```bash
./.venv/Scripts/python.exe -c "import lich_giao_dich as l, cham_bong as cb; print(len(l.cac_phien('2026-10-01','2026-12-31')), cb.MOC_DOC + cb.NHIP + 1)"
```

In **64 274**: 64 phiên từ 02/10 tới hết 2026 (`cac_phien` loại ngày đầu nên mốc
là `2026-10-01`), và 274 = 252 + 21 + 1 phiên cần. Còn 274 − 64 = **210 phiên của
năm 2027**. (Lúc đo 08/10/2026 lệnh in `65 274`; 24/11/2026 là ngày Sở nghỉ — BƯỚC 298
thêm nó vào `lich_giao_dich.NGAY_NGHI` — nên số phiên lịch còn 64 và số phiên 2027 thành 210.) Hàm của app, `cham_xac_nhan.tien_do_theo_lich("2026-10-02", "2026-12-31")`,
cho cùng 64 phiên lịch và 42 phiên có nhãn (= 64 − 22), khớp con số 274.

**Chỗ lệch với trang đã duyệt:** trang ghi 273 phiên ("252 phiên có nhãn + 21 phiên
nhãn") và 208 phiên của 2027, tức đếm NHIP mà quên cộng 1 (nhãn dùng giá T+1 tới
T+22, `nhan_vuot_ro`). Một phiên — nhưng đây là một **ước lượng đã sai** nhỏ, ghi
lại để không ai tính lại từ 273.

Lịch nghỉ 2027 CHƯA công bố (`lich_giao_dich.PHU_TOI` là `2026-12-31`). Giả định
của leader để ra ngày: **11 ngày nghỉ trong tuần** (1/1; năm ngày Tết Nguyên đán
04–05/02 và 08–10/02; Giỗ Tổ 16/04; 30/04; 03/05 bù 01/05; 02–03/09) — SUY ĐOÁN,
không phải lịch của Sở. Với giả định ấy, phiên thứ 210 của 2027 rơi vào
**05/11/2027** (phiên thứ 208, ngày trang đã duyệt: 03/11/2027). Không có ngày nghỉ
nào thì rơi vào 21/10/2027. Khi Sở công bố lịch 2027 (thường cuối 2026): thêm ngày
nghỉ vào `lich_giao_dich.NGAY_NGHI`, nới `PHU_TOI`, rồi đếm lại bằng chính hàm trên.
Tab *Kiểm định chiến lược* của app sẽ hiện "chưa tính được" từ 01/01/2027 nếu không
làm (`docs/STATE.md` BƯỚC 162).

🔴 **HẾT ĐÚNG 19/12/2026 (BƯỚC 327): câu *"Lịch nghỉ 2027 CHƯA công bố (`lich_giao_dich.PHU_TOI` là `2026-12-31`)"*, giả định *11 ngày nghỉ*, ngày **05/11/2027** và câu *"Tab Kiểm định chiến lược của app sẽ hiện chưa tính được từ 01/01/2027"* là số của trước ngày ấy; giữ nguyên làm lịch sử.** ✅ **Cập nhật 19/12/2026 (BƯỚC 327):** HOSE đăng 11/12/2026 16:39:48 thông báo lịch nghỉ 2027 (13 ngày trong tuần, https://www.hsx.vn/vi/lich-giao-dich) và bảng `lich_giao_dich` đã nhập, `PHU_TOI` là `2027-12-31`. Giả định cũ thiếu hai ngày: 27/07/2027 (trước mốc, đẩy ngày lùi một phiên) và 24/11/2027 (sau mốc, không đổi ngày). Lệnh tính lại:

```bash
./.venv/Scripts/python.exe -c "import lich_giao_dich as l, cham_bong as cb; n = cb.MOC_DOC + cb.NHIP + 1 - len(l.cac_phien('2026-10-01','2026-12-31')); p = l.cac_phien('2026-12-31','2027-12-31'); print(p[n-1])"
```

In `2027-11-08`: phiên thứ 210 của 2027 là thứ Hai **08/11/2027** (phiên thứ 209 là 05/11/2027). **Vẫn là ƯỚC LƯỢNG:** bảng 2027 là lịch CÔNG BỐ chưa có nến đối chiếu, mới đọc thông báo của HOSE (chưa đọc thông báo gốc của HNX và VSDC), và Sở có thể thêm ngày nghỉ sau khi bảng được viết (đã xảy ra 24/11/2026, BƯỚC 298); mỗi ngày nghỉ thêm TRƯỚC mốc đẩy ngày đọc lùi một phiên. Tab *Kiểm định chiến lược* chỉ còn hiện "chưa tính được" từ 01/01/2028 (`PHU_TOI` + 1).

---

## Chẩn đoán — vì sao làm mỗi ngày mà không thấy đích

Số đo ngày **08/10/2026**; mỗi dòng ghi lệnh. Số nào phiên viết file này không
chạy lại được thì nói thẳng.

1. **Thứ đo được đang trả lời KHÔNG.** Điểm cuối không dự báo được lợi nhuận;
   walk-forward theo ngày với trượt giá BẬT loại được số 0 và âm; ba nguồn dữ liệu
   độc lập đã đo xong, không nguồn nào vượt rào phí. Số cụ thể nằm ở bảng ĐO 22
   và mục *Trạng thái đo được* của `CLAUDE.md` (đó là bản ghi các ĐO đã hoàn
   thành, không phải số tính lại hôm nay).
2. **Agent chưa học gì trên đường chạy thật.** Bộ nhớ hậu nghiệm có 0 mẫu ở mọi
   lượt quét CI đã đếm (`docs/STATE.md` BƯỚC 140). Nhật ký "vì sao" đã ghi nhưng
   chưa có bước rút bài học: P2c chờ khoá API do người dùng tự đặt. Một vòng xác
   nhận của tầng 3 phán MỘT lần ở phiên có nhãn thứ 252, tức khoảng 13 tháng kể
   từ ngày khai (ƯỚC LƯỢNG: 274 phiên ÷ ~21 phiên/tháng).
3. **Quy trình đang lấy phần của sản phẩm.** Phần dòng thêm vào repo là mã sản
   phẩm, 30 ngày tới 08/10/2026:

   ```bash
   git log --since=2026-09-08 --until=2026-10-09 --no-merges --numstat --format= | awk -F'\t' '$1 ~ /^[0-9]+$/ { f=$3; if (f ~ /^\.claude\//) k="skill"; else if (f ~ /^docs\// || f ~ /\.md$/) k="tai_lieu"; else if (f ~ /^tests\//) k="test"; else if (f ~ /^tools\//) k="cong_cu"; else if (f ~ /^\.github\//) k="workflow"; else if (f !~ /\//) k="ma_goc"; else k="khac"; s[k]+=$1; t+=$1 } END { for (k in s) printf "%s %d %.1f%%\n", k, s[k], 100*s[k]/t; print "tong", t }'
   ```

   Ra (phiên viết file này, trên cây `0a991e1`): `ma_goc` 4086 dòng = **6,3%** của
   65.077; `tai_lieu` 41,3%; `test` 30,0%; `cong_cu` 18,2%; `skill` 4,1%. Cách gom
   (thư mục đầu; `ma_goc` = file ở gốc repo) là cách của phiên này; trang leader
   trình cho cùng 6,3% với tỷ lệ `tai_lieu` 38,8%, nên cách gom của hai bên
   khác nhau ở phần tài liệu, không ở phần mã sản phẩm.
4. **Sổ tay NotebookLM bắt được ít dần.** Mục BƯỚC có `cau_hoi` và ít nhất một
   phán quyết mở đầu `THẬT` (đo 08/10/2026, cây `0a991e1`):

   ```bash
   ./.venv/Scripts/python.exe tools/so_tay.py dem --tu 1 --den 129
   ./.venv/Scripts/python.exe tools/so_tay.py dem --tu 130 --den 162
   ```

   Ra **25/30** cho BƯỚC ≤ 129 và **6/33** cho BƯỚC 130–162. 22 trong 33 mục
   gần đây trả "không tìm thấy" (`khong_tim_thay_gi`), và câu "không tìm thấy" đã
   sai nhiều lần — `grep` mới bắt được (`docs/STATE.md` BƯỚC 127, 160, 162, 163).
   `docs/STATE.md` nặng khoảng 1,2 MB: `git show origin/main:docs/STATE.md | wc -c`
   ra 1.206.210 lúc đo.
5. **Phiên 08/10 KHÔNG tái lập được hai số của leader**, vì đề bài cấm đọc sổ
   lệnh/Sheets: *"9 lệnh ảo đã đóng trên 113 cần cho C5"* (leader đo bằng
   `tools/doc_so_that.py`) và *"UV-001: 5 phiên đã qua trên 273"*. Số sau đếm lại
   được từ lịch, không cần sổ: 5 phiên giao dịch THEO LỊCH từ 02/10 tới 08/10
   (gồm 08/10, chưa kiểm nến đã đóng; `cham_xac_nhan.tien_do_theo_lich("2026-10-02", "2026-10-08")`
   ra 5 phiên lịch và 0 phiên có nhãn) — và mẫu số đúng là 274, không phải 273 (mục
   Đích 2). Số trước vẫn là số của leader, chưa tái lập trong phiên này. Không chép
   lãi hay lỗ của lệnh tiến-về-trước vào đây (bất biến 7).

**Thứ đã làm đúng và phải giữ:** kỷ luật đo đã chặn năm con số đẹp giả (lớn nhất
+636,11%); sổ ảo trung thực chạy từ 28/09; tầng 3 đã ký trước đầy đủ (UV-001, mốc
đọc, máy chấm, bộ kéo giá). Đây là nền móng; phần nhà bên trên còn mỏng.

---

## Năm giai đoạn

Làn trên là việc của ta (A→E). Làn dưới là đồng hồ dữ liệu (H1, H2), chạy song
song và không đẩy nhanh được. **Mốc sản phẩm** = mọi mã trừ nhóm A và `quy-trinh`.

### A — Dọn đường (giảm thuế quy trình) · 09/10 → 25/10/2026

- **A1** — `docs/LO-TRINH.md` vào repo; mỗi BƯỚC khai mốc nó phục vụ, có gác kiểm. *(BƯỚC 164)*
- **A2** — Soát định kỳ: từ nhịp 2 ngày sang nhịp 7 ngày; phần máy làm được chạy
  tự động hằng tuần trên CI (`.github/workflows/soat-tuan.yml`), phần PHÁN lời khai
  vẫn là lượt soát của agent. *(BƯỚC 164)*
- **A3** — NotebookLM chỉ bắt buộc cho BƯỚC đổi một luật hoặc một kết luận đo
  (người dùng duyệt 08/10); BƯỚC khác khai vì sao không hỏi. *(BƯỚC 164)*
- **A4** — ~~Tách `docs/STATE.md` theo tháng, giữ một mục lục.~~ **ĐÃ BỎ 09/10/2026** (Q10, người dùng: *"Không tách (Recommended)"*). *(Nếu sau này làm lại: phải đổi `moc_lo_trinh.TEP_STATE` — gác `tests/test_moc_lo_trinh.py` đòi quần thể khác rỗng nên sẽ đỏ nếu quên.)*
- **A5** — Dọn hàng đợi quyết định đang chờ người dùng: 44 mẫu bộ nhớ trên đường
  thật · vế 3 điều kiện dừng · URL Streamlit Cloud · "mã thiếu giá thì từ chối cả
  bảng" · giữ hay xoá `scratch/luu_do18`. *(danh sách của leader 08/10; BƯỚC 165 dựng sổ `docs/QUYET-DINH-CHO.md`, BƯỚC 166 ghi quyết định 09/10/2026: đã quyết Q1–Q6 · Q8–Q10; còn CHỜ Q7, Q11, Q12; BƯỚC 172 ghi nốt Q7 · Q11 · Q12 · Q13 cùng ngày — hàng đợi RỖNG)*

**Ra khỏi giai đoạn khi:** ít nhất 2/3 số BƯỚC mỗi tuần phục vụ một **mốc sản
phẩm**. Đo bằng cách đọc dòng `**Mốc:**` của các BƯỚC trong tuần
(`grep -n '^\*\*Mốc:\*\*' docs/STATE.md`, ngày nằm ở tiêu đề BƯỚC). Đếm bằng
`./.venv/Scripts/python.exe tools/dem_moc_tuan.py` (BƯỚC 218; `--tho` in từng BƯỚC). ⚠️ HẾT ĐÚNG
22/10/2026: câu cũ *"chưa có công cụ đếm, và chưa có tuần nào đủ dữ liệu"*. Lượt đếm bằng
dụng cụ (22/10) không thấy mọi tuần đạt; người dùng chọn *"Vào B đúng lịch + dựng công cụ đếm
(Recommended)"* — giai đoạn B mở 26/10/2026 như lịch. Số đếm từng tuần trôi theo ngày: đọc bằng
lệnh trên; bản ghi đầu ở `docs/STATE.md` BƯỚC 218.

### B — Agent biết nói (hoàn tất tầng 2) · 26/10 → 30/11/2026

- **B1** — P2c: hậu kiểm bằng lời cho mọi lệnh đóng. *(cần khoá `ANTHROPIC_API_KEY` do người dùng tự đặt, có trần chi tiêu; người dùng đã hoãn tới đầu giai đoạn B)* ⚠️ HẾT ĐÚNG 26/10/2026: B1 BẬT bằng **Gemini 3.8 Flash** bậc miễn phí, khoá `GEMINI_API_KEY` người dùng tự đặt (API của Anthropic cần nạp tín dụng; người dùng *"Đổi sang Gemini 3.8 Flash (Recommended)"*) — `docs/STATE.md` BƯỚC 229. Model dự phòng `gemini-3.5-flash-lite` (BƯỚC 233, `hau_kiem_loi.MODEL_DU_PHONG`): lời gọi chính hỏng vì lỗi TẠM thì gọi dự phòng MỘT lần; hết hạn mức (429) và lỗi cấu hình (400 · 401 · 403 · 404) KHÔNG chuyển sang nó; hạn chờ mỗi request 90 s. Workflow `hau-kiem-loi.yml` chạy cron 11:17 UTC (18:17 giờ VN), thêm dòng vào tab `hau_kiem`; trần chi tiêu 5 USD/tháng (`hau_kiem_loi.TRAN_USD_THANG`, tính theo giá bậc trả phí; khoá ở bậc miễn phí thì không tốn tiền).
- **B2** — Bản tin cuối ngày: thị trường, agent đã làm gì, vì sao, học được gì. *(ĐÃ DỰNG 10/10/2026: BƯỚC 174 — `ban_tin.py` hàm thuần, `tools/ban_tin.py`, tab "📰 Bản tin" của app; CHỈ ĐỌC sổ thật trên Sheets.)*
- **B3** — Sổ bài học với nhãn nguyên nhân: thị trường chung, ngành, tín hiệu sai, cắt lỗ sát, gap. *(ĐÃ DỰNG 09/10/2026, sớm hơn lịch giai đoạn B: BƯỚC 167 `so_bai_hoc.py` — mỗi lệnh ảo đã đóng có một bài học CHỈ ĐỌC, phân rã bốn phần thị trường + ngành + riêng mã/tín hiệu + chi phí, kèm cờ gap và cắt lỗ sát; BƯỚC 168 sửa nút tải giá; BƯỚC 169 chuông đo tiêu chí ra khỏi B. Còn mở hai câu hiệu chuẩn ở `docs/STATE.md` BƯỚC 167: giữ bốn phần hay ba, `so_bai_hoc.N_PHIEN_SAU_THOAT` = 5 có hợp lý không.)*
- **B4** — Bảng sức khoẻ hệ thống thay cho phần lớn soát tay. *(ĐÃ DỰNG 10/10/2026: BƯỚC 177 — `suc_khoe.py`, `tools/suc_khoe.py`, tab "🩺 Sức khoẻ"; mười phép kiểm chạy tuần tự, bốn trạng thái, chỉ đọc.)*
- **B5** — Chart đa khung D-W-M (ngày · tuần · tháng) CHỈ ĐỂ HIỆN, cho mã đang xem và VN-INDEX: nến tuần/tháng gộp từ nến ngày đã qua cổng kiểm định, chỉ nến ĐÃ ĐÓNG, mỗi nến mang ngày phiên cuối có thật của nó; không vào chấm điểm, đường lệnh ảo hay backtest. Dùng xu hướng tuần/tháng làm bộ lọc lệnh ảo là một ứng viên tầng 3 riêng, phải khai trước — không thuộc B5. *(người dùng đề xuất và duyệt 09/10/2026: "đồng ý, làm phần 1 trước"; BƯỚC 171)* *(Hai ô cấu trúc giá Dow trên app KHÔNG thuộc B5: chúng là **B7**. BƯỚC 244–253 khai `**Mốc:** B5` khi B7 chưa tồn tại — mã mượn; BƯỚC 255 ghi lại điều này.)*
- **B6** — Kế hoạch vào lệnh CHỈ ĐỂ HIỆN: với mỗi mã đủ điểm, agent lập vùng vào, cắt lỗ theo cấu trúc, rủi ro mỗi lệnh, độ kéo giãn so với MA20 và một phán quyết (mua ngay · đặt chờ ở vùng trong K phiên · bỏ qua) kèm lý do; app hiện, nhật ký ghi; KHÔNG đổi cách khớp lệnh của sổ ảo. *(người dùng 09/10/2026, Q12: "Hãy giao việc phán quyết cho Agent, không phải cứ điểm cao là mua"; duyệt "Duyệt cả lộ trình (Recommended)"; BƯỚC 172)* *(PHẦN 1 ĐÃ DỰNG 10/10/2026: BƯỚC 173 — `ke_hoach_vao_lenh.py` và bảng kế hoạch trên app; vế "nhật ký ghi" CHƯA làm ⚠️ HẾT ĐÚNG 15/10/2026, xem PHẦN 2. ĐO 25 — khai ở BƯỚC 178, chạy ở BƯỚC 179 ngày 12/10/2026 — ra kết cục B: chưa phân biệt được với mua mọi tín hiệu ở giá mở cửa phiên sau; B6 giữ CHỈ ĐỂ HIỆN.)* *(PHẦN 2 ĐÃ DỰNG 15/10/2026: BƯỚC 195 — `run_daily` ghi kế hoạch của MỌI mã có điểm ≥ ngưỡng (kể cả mã bị cổng của sổ chặn) vào tab MỚI `ke_hoach` trên Google Sheets lúc quét, SAU `run_session`, mỗi tín hiệu MỘT lần; không đổi cách khớp lệnh. Bản ghi này là dữ liệu tiến về phía trước cho C7. App hiện kế hoạch đã ghi: để sau. ⚠️ HẾT ĐÚNG cùng ngày 15/10/2026: hỏi lại sau khi tab có dữ liệu thật, người dùng chọn làm — BƯỚC 198 hiện chúng ở tab "📜 Lịch sử giao dịch", chỉ đọc, không tính lại, kèm việc sổ ảo đã làm với từng tín hiệu. Người dùng duyệt thiết kế 15/10/2026.)*
- **B7** — Đọc cấu trúc giá theo Lý thuyết Dow CHỈ ĐỂ HIỆN: đỉnh/đáy xoay chiều theo hai cấp, BOS / CHoCH, thủy triều tăng/giảm, chu kỳ 4 giai đoạn ghép với pha Wyckoff; hai ô *Thủy triều* và *Chu kỳ 4 giai đoạn* cùng khối "Cấu trúc giá" trên app; KHÔNG vào chấm điểm, đường lệnh ảo hay backtest. Ngoài lịch 30/11/2026 của giai đoạn B. *(người dùng 29/10/2026: *"Module + hiển thị + đo chỉ-đọc (Recommended)"*; BƯỚC 244 đặc tả · 245 ký ĐO 34 · 247 Lát 1 · 249 Lát 2 · 250 Lát 3 (hai ô trên app) · 251 Lát 4a (dụng cụ ĐO 34) · 252 sửa văn bản ĐO 34 · 253 Lát 4b.)* *(**ĐO 34 chạy MỘT lần ngày 04/11/2026, BƯỚC 253: kết cục A** — "không phân biệt được lợi thế ≥ MDE₈₀ khỏi 0", KHÔNG phải "Dow không có lợi thế"; không ứng viên tầng 3; khoá `CHO_PHEP_DOC_KET_QUA_THAT` của `tools/do_dow_cau_truc.py` đã khoá lại (`False`).)* *(**Phần 2, hai chuỗi chỉ số, MỞ 23/11/2026 (BƯỚC 306):** người dùng *"làm phương án A"* (23/11), *"duyệt"* (25/11), *"Bắt đầu ngay (Recommended)"* (27/11), thay *"Hoãn tới sau v1.0"* (05/11). Ô trạng thái MÔ TẢ VN30–VNMidcap (đã xác nhận / không xác nhận / đang chờ), KHÔNG tín hiệu, KHÔNG bộ lọc, KHÔNG vào điểm hay lệnh; BƯỚC 306 ký **ĐO 39** (đo mô tả, không lợi nhuận) trước khi phần 1 đọc hai chuỗi ấy; Lát 1 dữ liệu và chế độ chỉ số · Lát 2 `dow_hai_chi_so.py` · Lát 3 dụng cụ và MỘT lượt chạy · Lát 4 ô trên app, mỗi lát một BƯỚC. **Không làm chậm mốc A/B/C.**)*

**Ra khi:** 100% lệnh đóng có bài học trong vòng 1 phiên. *(Đo hằng ngày từ BƯỚC 169: `tools/chuong_bai_hoc.py`, workflow `chuong-bai-hoc.yml`, đỏ = email. Quần thể là lệnh tiến-về-trước đã đóng, mở từ `so_bai_hoc.NGAY_NHAT_KY_BAT_DAU`; lệnh mở trước nhật ký không tính và không điền bù — Q13 ở `docs/QUYET-DINH-CHO.md`, ~~chờ người dùng~~ 🔴 HẾT ĐÚNG 09/10/2026 (ghi 11/12/2026, BƯỚC 325): người dùng đã quyết Q13 ngày 09/10/2026, nguyên văn *"đồng ý không tính"* (phương án (a); `docs/QUYET-DINH-CHO.md` Q13, BƯỚC 172). Hạn tính theo PHIÊN giao dịch. "Có bài học" của chuông hiện là nửa ĐÓNG của nhật ký + phân rã được, tức phần NHÃN; vế "bằng lời" mà T2 đòi cần B1 và chuông CHƯA đo.)* ⚠️ HẾT ĐÚNG 26/10/2026 (BƯỚC 229): B1 bật, chuông đo vế "có lời" cho lệnh đóng từ 2026-10-26 (`hau_kiem_loi.NGAY_HAU_KIEM_LOI_BAT_DAU`).

### C — Sân đấu phương án → v1.0 · 01/12/2026 → 28/02/2027

⚠️ **C1 MỞ SỚM từ 28/10/2026** (BƯỚC 238; người dùng, sau câu *"tôi muốn đẩy nhanh tiến độ"*: *"Bắt đầu C ngay, C1 trước (Recommended)"*). Mốc đích v1.0 28/02/2027 giữ nguyên. C7 cũng đã có một phép đo thăm dò từ 10/2026 (ĐO 25, BƯỚC 178–179); C4 mới có đặc tả (BƯỚC 259) — ⚠️ HẾT ĐÚNG 26/11/2026 (BƯỚC 303, soát định kỳ 19): Lát 1–5 đều có mã và Lát 5 đã chạy (BƯỚC 296: ĐO 37 TRƯỢT ở A0 và PT); bản sửa C4 ký ở ĐO 38 (BƯỚC 303), lượt chạy là BƯỚC 304 — 🔴 **HẾT ĐÚNG 27/11/2026 (BƯỚC 304): lượt chạy ĐÃ xong, ĐO 38 cho *"KẾT CỤC: DAT"* và T6 ĐÃ chứng minh trong thị trường giả (giới hạn: dòng T6 ở trên và `docs/STATE.md` BƯỚC 304)**; dòng C4 ở dưới nói đúng; các mã còn lại của giai đoạn C chưa mở. Đếm BƯỚC theo mã: `./.venv/Scripts/python.exe tools/dem_moc_tuan.py --tho`.

- **C1** — Nhiều phương án bóng chạy song song, mỗi phương án một tài khoản ảo riêng. *(ĐÃ DỰNG TỪNG LÁT, đều đã vào `main`, mốc C1: BƯỚC 238 đặc tả (28/10/2026) · 239 Lát 1 (`CauHinhVao`, bộ máy sổ lệnh tiêm được) · 240 Lát 2 (`san_dau.py`, phát lại thuần qua `buoc_phien`) · 241 sửa hai lỗi bộ máy sổ thật · 242 Lát 3a (sổ `docs/phuong-an-bong.json`) · 243 Lát 3b (KTC bootstrap khối có cặp) · 248 sửa cách tính KTC. Trong sổ có hai phương án THĂM DÒ, PB-001 (nghỉ 7 ngày sau lệnh lỗ) và PB-002 (độ rộng thị trường thay cổng VN-INDEX); tiêu chí T4 đòi ít nhất 3; ⚠️ HẾT ĐÚNG 06/11/2026: PB-003 (vào lệnh theo kế hoạch B6, mốc C7) đã vào sổ ở BƯỚC 257 (Lát 4), nên sổ có đủ ba phương án — PB-003 mới có 15 phiên tiến-về-trước ở lần đo gần nhất, mọi KTC của nó còn là "mẫu quá ngắn", xem `docs/STATE.md` BƯỚC 257. Chạy TAY bằng `tools/san_dau.py`; chưa có workflow nào gọi nó.)* ⚠️ **Trạng thái 04/12/2026 (BƯỚC 319):** `PB-003` có **36** phiên (cửa sổ riêng từ 14/10/2026), vẫn dưới 40, chưa có KTC (`PB-001` và `PB-002` có, n = 48); lệnh: `tools/san_dau.py bang --nguon-gia mang`, đầu ra và quy tắc ở `docs/STATE.md` BƯỚC 319. Câu *"15 phiên"* ở trên giữ nguyên làm lịch sử. ⚠️ **Trạng thái 11/12/2026 (BƯỚC 324):** câu *"`PB-003` có **36** phiên … chưa có KTC"* ở dòng ngay trên HẾT ĐÚNG: `PB-003` có **41** phiên (cửa sổ riêng từ 14/10/2026) và đã in KTC thật; đầu ra ở `docs/STATE.md` BƯỚC 324. Câu cũ giữ nguyên làm lịch sử.
- **C2** — Tách hai loại: "thăm dò" (không tính K, không bao giờ lên bản) và "xác nhận".
- **C3** — Agent tự soạn đề xuất ứng viên hằng tháng: lập luận, bản tiền đăng ký, ước lực; kèm cổng khả thi loại ứng viên mà IC hoà vốn cần có vượt trần IC đã đo của nguồn nó dùng. ⚠️ **Trạng thái (ghi 04/12/2026, BƯỚC 318):** Lát 1 ĐÃ làm (BƯỚC 317: `soan_ung_vien.py` + `tools/soan_ung_vien.py`, MỘT lượt chạy chính thức, ĐO 40 kết cục **KHÔNG ĐẠT**, 0/11 phiếu qua cổng, T5 tháng 12/2026 ghi "không đạt"); Lát 2–3 DỪNG tới khi có nguồn dữ liệu mới (giai đoạn D, từ 01/03/2027; người dùng 03/12/2026: *"Lát 1 nhỏ, ghi không đạt (Recommended)"*). Câu mô tả ở trên giữ nguyên. `docs/STATE.md` BƯỚC 317.
- **C4** — Thị trường giả có lợi thế cài sẵn, để chứng minh cả vòng học chạy đúng. *(ĐẶC TẢ 06/11/2026, BƯỚC 259: `docs/thiet-ke-c4-thi-truong-gia.md`; người dùng: *"C4 — thị trường giả (T6) (Recommended)"*; ~~chưa có dòng mã~~ 🔴 HẾT ĐÚNG 10/11/2026 (BƯỚC 261, PR #310): Lát 1 ĐÃ vào `main` — `thi_truong_gia.py` (bộ sinh Tầng 1 + NULL + oracle) cùng `tests/test_thi_truong_gia.py`; Lát 2–5 CHƯA có mã (chưa có bước xác nhận, bộ đề xuất, sổ ứng viên giả, nâng cấp). Bước 0 từ mã (06/11/2026): trong bốn vế của T6 mới CÓ hai (khai, xác nhận); "tìm ra" và "nâng cấp" CHƯA có mã nào — C4 dựng bản tối thiểu của chúng TRONG thị trường giả, không nối vào đường thật. Đã chốt Q1 "Bộ đề xuất cơ sở", Q2 "Hai tầng", Q3 "Chỉ trong thị trường giả", Q7 "Một đời"; ~~Q4 · Q5 · Q6 người dùng CHƯA chọn, chạy theo mặc định theo đề xuất~~ 🔴 HẾT ĐÚNG 07/11/2026: người dùng đã chọn — Q4 *"Huỷ, K vẫn tính (Recommended)"* · Q5 *"K = số đã khai (Recommended)"* · Q6 *"Như bản nháp (Recommended)"* (BƯỚC 261 gỡ nhãn "mặc định" khỏi đặc tả). Năm lát, mốc đích của T6 vẫn là 28/02/2027.)* ⚠️ **Lát 5 ĐÃ chạy (25/11/2026, BƯỚC 296): T6 CHƯA chứng minh** — *"KẾT CỤC: TRƯỢT ở A0, PT"* (A0 = 421/1000 so với ≤ 317; PT: G′ `QUA` 41/100 so với dải [7 ; 26]; mười hai tiêu chí còn lại ĐẠT). Bước kế: bộ đề xuất xếp hạng theo ΔIC chia cho sai số, dải PT tính từ sd của chính G′, ký tiêu chí mới rồi chạy lại cả bảng trên dòng hạt mới (người dùng *"ok tiếp tục làm theo đề xuất của bạn"*, 25/11/2026; một BƯỚC mới, một ĐO mới). ⚠️ **ĐO 38 đã KÝ (26/11/2026, BƯỚC 303)** — bộ đề xuất chuẩn hoá (BƯỚC 300), thị trường NULL có nhớ và bản ghi hiệu chuẩn (BƯỚC 301), dụng cụ chạy chính thức tổng quát hoá cho hai ĐO; lượt chạy dòng hạt 6 · 7 · 8 · 9 là BƯỚC 304. 🔴 **HẾT ĐÚNG 27/11/2026 (BƯỚC 304): các câu *"Lát 5 ĐÃ chạy … T6 CHƯA chứng minh"* và *"lượt chạy … là BƯỚC 304"* ở trên nói về lượt chạy của ĐO 37 và về lượt chạy CHƯA có; nay ĐO 38 đã chạy (dòng hạt 6 · 7 · 9 · 8, mỗi dòng một lần).** ✅ **C4 / T6 ĐÃ chứng minh — chỉ trong thị trường giả** (27/11/2026, BƯỚC 304): *"KẾT CỤC: DAT"*, cả 16 tiêu chí của ĐO 38 ĐẠT (A0 281 ≤ 307 · G′ `QUA` 41 trong [31 ; 62] · M1 3 ≤ 50 · M2 1,0409 trong [0,8 ; 1,25] · mười hai tiêu chí giữ nguyên ĐẠT). Giới hạn: mục 11 của `docs/thiet-ke-c4-thi-truong-gia.md` (không nói thị trường thật; không nói mọi loại lợi thế; không đo lợi nhuận; không chứng minh đường thật nâng cấp; mô hình sinh là một họ) và ba giới hạn của ĐO 38 (A0 biên 26/307; M1 qua gần như miễn phí; PT phán theo tỷ lệ, dải rộng), cộng B3 không tính được; `docs/STATE.md` BƯỚC 304.
- **C6** — Thiết kế lại vế 3 của điều kiện dừng thành "lùi về phiên bản trước" thay vì ngừng đặt lệnh (người dùng 09/10/2026, Q2). Phải chốt bằng văn bản TRƯỚC khi sổ thật chạm `paper_metrics.N_TOI_THIEU` lệnh tiến-về-trước đã đóng; sau mốc ấy mọi thay đổi bị nghi là chế điều kiện sau khi nhìn số (bất biến 7). Mã bỏ qua `C5` vì trùng tên cổng C5. ✅ **Lượt 1 XONG 22/12/2026 (BƯỚC 336): luật đã chốt bằng chữ, chưa có mã.** Người dùng: *"Chốt luật bằng chữ trước (Recommended)"*. ⏳ **Lượt 2 CÒN CHỜ bản thứ hai.**
  - **Ba vế, tên dùng ở đây** (đúng thứ tự `paper_metrics.dieu_kien_dong_lai` xét): vế 1: chưa đủ `N_TOI_THIEU` lệnh thì chưa kết luận; vế 2: cận TRÊN của KTC (`Z_BIEN_HAI`) dưới 0 thì đóng (xét trước vế 3, kể cả khi đã đủ `N_DAY_DU`); vế 3: từ `N_DAY_DU` lệnh, đóng trừ khi cận DƯỚI của KTC (`Z_LOI_THE`) trên 0.
  - **(1)** Vế 3 chạm mà chưa có bản trước: đóng cổng đúng như hôm nay, chuông báo, người quyết.
  - **(2)** Có bản trước: máy đóng cổng trong lượt đó và ĐỀ NGHỊ lùi; chỉ lùi khi người dùng duyệt một dòng trong một PR (chờ duyệt thì cổng vẫn đóng); sau khi lùi, mỗi bản đo trên lệnh sinh ra lúc nó chạy (theo lúc sinh lệnh, không theo lúc đóng), cùng ngưỡng.
  - **(3)** Chỉ áp cho vế 3. Vế 1 và vế 2 giữ nguyên.
  - **(4)** "Phiên bản" = bộ cờ vào/ra lệnh (không gồm công tắc cổng `cho_phep_mo_lenh_moi`: QUYẾT ĐỊNH CỦA LEADER), chưa gồm cách chấm điểm.
  - **Người dùng chốt thêm 22/12/2026** (câu hỏi và mô tả nguyên văn ở `docs/QUYET-DINH-CHO.md` Q2):
    - *"Tính cả lệnh cũ (Recommended)"*: bản được lùi về đo trên MỌI lệnh sinh ra trong các quãng nó chạy, kể cả quãng trước; không đếm lại từ 0.
    - *"Gộp tới lần lùi đầu (Recommended)"*: vế 1 và vế 2 luôn tính trên toàn bộ lệnh tiến-về-trước như hôm nay; vế 3 cũng vậy, chỉ tách riêng từng bản sau lần lùi đầu tiên. Lên bản mới không làm bộ đếm về 0, vì nếu về 0 thì mỗi lần nâng bản lại đẩy điều kiện dừng ra xa.
    - *"Không bao giờ (Recommended)"*: bản đã bị lùi khỏi vì thua kéo dài không bao giờ được chọn làm bản để lùi về nữa; không còn bản hợp lệ thì theo (1).
    - *"Nối tiếp bản nó thay (Recommended)"*: bản mới lên sau lần lùi đầu tiên đếm vế 3 trên mẫu của bản nó thay cộng lệnh của chính nó, nên bộ đếm không về 0 (ngoại lệ so với vế (2): bản mới lên sau lần lùi đầu).
  - Ngưỡng và phép đo (alpha khớp từng lệnh, bất biến 6) KHÔNG đổi; hành vi hôm nay không đổi.
  - **Lượt 2** (sổ phiên bản khai trước bằng git, `run_daily` chạy theo bản, một ĐO mô phỏng ký trước): làm khi có bản thứ hai, và phải vào `main` TRƯỚC hoặc CÙNG PR đổi bộ cờ đầu tiên của đường thật (thời điểm này: QUYẾT ĐỊNH CỦA LEADER). Hôm nay mã chưa có khái niệm phiên bản (bảng `trades` không có cột phiên bản; `run_daily` không truyền `cau_hinh`), và chưa có bản thứ hai nào được lên lịch.
- **C7** — Phương án vào lệnh theo kế hoạch B6 chạy BÓNG cạnh đường thật: chung tín hiệu, tài khoản ảo riêng. Trước đó một phép đo thăm dò khai tiêu chí trước, đo theo MỖI TÍN HIỆU kể cả lệnh lỡ (lệnh giới hạn tự chọn lệnh thua: chỉ khớp khi giá đang rơi). Có triển vọng thì khai ứng viên UV-002 theo luật tầng 3 (sớm nhất 11/2026, ≤ 1 ứng viên mỗi tháng); chỉ thay đường thật khi phán quyết khai trước cho phép. *(BƯỚC 172)* *(Phép đo thăm dò ấy là ĐO 25; kết cục B ngày 12/10/2026, BƯỚC 179 — theo kết cục ký trước, KHÔNG khai UV-002 dựa trên ĐO 25.)*

**Ra khi:** đủ bảy tiêu chí T1–T7 của Đích 1.

### D — Nguồn mới, vòng quay thấp · 01/03/2027 → 30/09/2027

⚠️ **D2 và D3 đã mở sớm từ 10/2026.** D2: mười BƯỚC mang mã này, BƯỚC 176 tới 200 (sự kiện quyền rơi trong lúc giữ lệnh ảo và việc đi kèm). D3: bảy BƯỚC mang mã này, BƯỚC 221 · 223–228 — nội dung của chúng là các phép đo ĐO 30 · 31 · 32 · 33 (nghỉ 7 ngày sau lệnh lỗ, lọc IMOM, độ rộng thị trường, chốt sụt giảm) cùng hai chẩn đoán 30b · 32b, KHÔNG phải "giữ tối thiểu N phiên, thoát theo thời gian" như câu D3 dưới đây: D3 được mượn làm mã. Đếm: `./.venv/Scripts/python.exe tools/dem_moc_tuan.py --tho`.

⚠️ **D1 và D4 cũng đã mở sớm từ 12/2026** (ghi 25/12/2026, BƯỚC 347). D1: BƯỚC 339 · 340 · 342 — ngày giao dịch không hưởng quyền và ngày cổ phiếu mới giao dịch thêm, CHỈ ĐỂ ĐỌC; chưa có kỳ review ETF hay ngày công bố kết quả kinh doanh. D4: BƯỚC 343–347 — tab "🆚 Bạn so với agent", khối lệnh ảo trong bản tin Telegram, luật T+2 ở hai sổ ảo. Đếm: `./.venv/Scripts/python.exe tools/dem_moc_tuan.py --tho`.

- **D1** — Lịch sự kiện: ngày giao dịch không hưởng quyền, kỳ review ETF, ngày công bố kết quả kinh doanh.
- **D2** — Điều chỉnh giá theo sự kiện quyền. ĐO 24 nghi SSI lệch hệ số 1,25 và MBB 1,20 (`docs/STATE.md` mục chẩn đoán sau kết cục ĐO 24); đó là SUY LUẬN, CHƯA KIỂM.
- **D3** — Ứng viên vòng quay thấp: giữ tối thiểu N phiên, thoát theo thời gian thay vì cắt lỗ sát.
- **D4** — Chế độ "bạn so với agent".

**Mốc giữa kỳ:** C5 có thể chạm `paper_metrics.N_TOI_THIEU` lệnh đóng; đọc lần đầu đúng luật. 🔴 **HẾT ĐÚNG 22/12/2026 (BƯỚC 336):** theo ước lượng ở H2, mốc ấy rơi vào năm 2028, sau giai đoạn D.

### E — Phán quyết · 01/10/2027 → 31/12/2027

- **E1** — Đọc UV-001 đúng MỘT lần (≈ đầu tháng 11/2027, ƯỚC LƯỢNG — mục Đích 2).
- **E2** — Kịch bản xanh: agent tự áp dụng và báo người dùng ngay; bàn thêm chế độ gợi ý lệnh thật (agent chuẩn bị, người dùng xác nhận và tự đặt — dự án KHÔNG đặt lệnh thật).
- **E3** — Kịch bản đỏ: ghi "họ tín hiệu này không có lợi thế", chuyển sang họ khác. Người dùng vẫn giữ một năm nhật ký học và điểm hiệu chuẩn của chính mình.

**Ra khi:** có quyết định v2 bằng văn bản.

---

## Tính năng sẽ phát minh (mười ba, đều giữ nguyên lõi)

Lõi: agent tự đặt lệnh ảo, tự học, sổ minh bạch để người dùng học theo.

- Giai đoạn B: bản tin cuối ngày (**B2**) · sổ bài học (**B3**) · bảng sức khoẻ (**B4**) · chart đa khung D-W-M chỉ để hiện (**B5**) · kế hoạch vào lệnh (**B6**) · cấu trúc giá Dow chỉ để hiện (**B7**).
- Giai đoạn C: sổ giả thuyết (ý tưởng → thăm dò → xác nhận → qua hoặc bị bác) ·
  sân đấu phương án (**C1**) · agent tự soạn ứng viên (**C3**) · phòng tập thị
  trường giả (**C4**) · vào lệnh theo kế hoạch chạy bóng (**C7**).
- Giai đoạn D: lịch sự kiện (**D1**) · "bạn so với agent" (**D4**).

---

## Ý tưởng — ĐỀ XUẤT CHƯA ĐO

Năm ý tưởng đánh vào chỗ tắc. **Mỗi ý là đề xuất, chưa đo. Ý nào đổi cách đo
phải qua một ĐO ký trước (`docs/TIEU-CHI-DOC-TRUOC.md`) và người dùng duyệt**
trước khi vào mã. Chúng không có mã mốc: một BƯỚC không được viện chúng làm mốc
cho tới khi đã thành một đầu việc có mã ở trên.

- Kiểm định đọc lúc nào cũng hợp lệ (e-value, dãy khoảng tin cậy): theo dõi hằng
  ngày, dừng sớm khi bằng chứng mạnh mà không phồng sai lầm loại I. Áp từ UV-002;
  UV-001 giữ mốc đã ký. Cái giá: ở cỡ mẫu cố định nó kém lực hơn một chút. Cần một
  ĐO mô phỏng so lực và sai lầm loại I với mốc cố định.
- Ngân sách alpha trực tuyến (alpha-investing, FDR trực tuyến như LORD, SAFFRON):
  cho dòng giả thuyết đến dần; phát hiện đúng thì được trả lại ngân sách, nên mười
  ứng viên không còn nghĩa là ngưỡng chia mười.
- Học sau mỗi lệnh ở tầng phân vốn: Thompson sampling phân vốn ảo giữa các phương
  án bóng sau từng lệnh đóng. Chỉ để thăm dò; luật lên phiên bản vẫn qua vòng xác nhận.
- Chi phí trước, thị trường sau: mỗi ứng viên khai vòng quay dự kiến và IC hoà
  vốn; cổng khả thi loại ngay ứng viên cần IC cao hơn trần đã đo của nguồn nó
  dùng (khối ngoại: cận trên 0,0387 so với rào 0,1031 — `docs/STATE.md` BƯỚC 113).
- Kiểm chứng cái máy, tách khỏi thị trường: đối chứng dương đầu-cuối trên thị
  trường giả có lợi thế cài sẵn (nhật ký → bài học → ứng viên → sân đấu → xác
  nhận). Nếu máy không tìm ra lợi thế ta biết chắc là có, đừng tin nó trên thị trường thật.

---

## Tài nguyên, kiến thức, rủi ro

- **Khoá `ANTHROPIC_API_KEY`**: người dùng tự đặt (GitHub và Streamlit secrets),
  có trần chi tiêu tháng; mở giai đoạn B. Chi phí CHƯA đo — đo ở tuần đầu giai
  đoạn B. **Chưa đặt; giai đoạn A không làm gì về khoá.** ⚠️ HẾT ĐÚNG 26/10/2026 (BƯỚC 229):
  B1 dùng khoá `GEMINI_API_KEY` (GitHub secret; app không gọi API), người dùng đặt 26/10;
  bậc miễn phí 20 request/ngày/model, không tốn tiền.
- **20 phút mỗi tuần của người dùng** cho một phiên quyết định (hàng đợi: **A5**).
- **Tín dụng đám mây**: ⚠️ HẾT ĐÚNG — người dùng báo ngày 28/10/2026 rằng tín dụng đã hết (lời của người
  dùng; repo không có số đo nào về nó). Câu cũ *"hết hạn 05/11/2026: dồn cho BƯỚC thuần mã của A–B
  (ước lượng của leader: 5–9 BƯỚC)"* giữ làm sử liệu.
- **Hạn mức Pro**: leader dùng Opus cho quyết định; việc thường giao phiên con Sonnet.
- Kiến thức cần thêm: sự kiện quyền (cổ tức, chia tách, phát hành); lịch review
  ETF và thành phần rổ theo lịch sử (thiên lệch sống sót hiện ghi là "không xử lý
  được bằng nguồn đang có"); thống kê tuần tự; danh mục có tính phí; vi cấu trúc
  HOSE (biên độ, lô chẵn, ATO/ATC, room ngoại); một đợt tra cứu ngoài (deep
  research) về các hiệu ứng có cơ sở kinh tế trên thị trường Việt Nam.
- **Danh sách chờ** (ghi 05/11/2026; người dùng: *"Ghi danh sách chờ, bàn sau (Recommended)"*; cập nhật cùng ngày ở BƯỚC 256):
  (1) ~~quét chạy sau đóng cửa~~ **ĐÃ XONG (BƯỚC 256)**: `quet-so-lenh.yml` nay khai hai nhịp sau đóng cửa và bỏ bước
  cảnh báo nội phiên (`CLAUDE.md`, mục *Quét tự động*); (2) ~~bản tin B2 chưa có đường giao tới người dùng (T3)~~ **ĐÃ DỰNG (BƯỚC 258, 06/11/2026), CHỜ NGƯỜI DÙNG ĐẶT
  SECRET**: người dùng chọn *"GitHub Issue → email (Recommended)"* nhưng repo là CÔNG KHAI nên Issue không riêng tư;
  hỏi lại, người dùng chọn *"Telegram (Recommended)"*. Workflow `gui-ban-tin-telegram.yml` chưa gửi gì cho tới khi
  người dùng tạo bot và đặt hai secret (thiếu secret thì `::warning::` rồi bỏ qua, không email); 🔴 HẾT ĐÚNG 11/11/2026 (BƯỚC 268): secret đã đặt, lượt đầu 10/11, người dùng *"Đã nhận"* — T3 ĐÃ ĐẠT;
  (3) ~~chấm bóng (`cham_xac_nhan`, `keo_bang_gia`) và sân đấu (`san_dau`) không có cron~~ **ĐÓNG, không cần cron** —
  kiểm 05/11/2026: các module là phát lại thuần, không giữ trạng thái giữa các lượt (`cham_bong.py` *"MODULE THUẦN:
  không gọi mạng, không đọc Sheets, không ghi file"*; `tools/san_dau.py` *"CHỈ ĐỌC"*). Đầu vào là các tab `decisions` ·
  `ke_hoach` · `trades` mà MỌI lượt quét đã ghi, cộng giá kéo lúc đọc (`keo_bang_gia` kéo MỘT bảng một lượt, cố ý
  không nối nhiều lượt: `close` lệch ở 21,6% nến chung giữa hai lượt kéo), nên dữ liệu tự tích luỹ; chỉ cần chạy khi có
  người đọc kết quả. UV-001 đọc MỘT lần, ở `cham_bong.MOC_DOC` = 252 phiên có nhãn. *Tuỳ chọn, CHƯA dựng:* một chuông
  nhắc người dùng đúng mốc đọc ấy; (4) **Dow phần 2** (mức thị trường, nguyên lý hai chỉ số;
  `docs/thiet-ke-dow-cau-truc.md` mục 10) — ~~người dùng: *"Hoãn tới sau v1.0 (Recommended)"*; không làm trước v1.0~~
  🔴 **HẾT ĐÚNG 23/11/2026 (BƯỚC 306):** người dùng *"làm phương án A"* (23/11), *"duyệt"* (25/11), *"Bắt đầu ngay
  (Recommended)"* (27/11); xem mục *Quyết định … 23–27/11/2026* ở đầu tệp. Nay là hàng **B7** (VN30 + VNMidcap, ô MÔ TẢ,
  không tín hiệu, không bộ lọc), BƯỚC 306 ký ĐO 39 ở `docs/TIEU-CHI-DOC-TRUOC.md`, năm lát (0–4) ở các BƯỚC riêng, và
  **không làm chậm các mốc A/B/C**.
- Rủi ro: phụ thuộc nguồn giá bên ngoài (`vnstock` bị cách ly trên PyPI 25–26/09 rồi hãng gỡ 10/11/2026; đường tạm là điểm cuối công khai không khoá, BƯỚC 267, không có điều khoản công bố); GitHub Actions
  trễ ở khung chuông (`CLAUDE.md`, mục *Quét tự động*); tín hiệu thưa (nhịp vào
  lệnh chưa ổn định); một người vận hành, quyết định đọng lại thì cả dự án đứng;
  xác suất UV-001 qua là thấp ngay từ bản khai.
