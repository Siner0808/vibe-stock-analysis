# HÀNG ĐỢI QUYẾT ĐỊNH CHỜ NGƯỜI DÙNG

> **09/10/2026 — BƯỚC 172 ĐÓNG HÀNG ĐỢI:** Q7 · Q11 · Q12 · Q13 đã quyết; sổ này không còn mục `chờ` nào. Mục `chờ` mới chỉ thêm khi có câu hỏi mới (mục cũ không bị xoá).

**Sổ sống.** Mỗi mục là MỘT câu hỏi dành cho người dùng, để leader trình trong
MỘT phiên quyết định (`docs/LO-TRINH.md`, mục A5). Dựng ở BƯỚC 165 (08/10/2026); BƯỚC 166 (09/10/2026) ghi các câu người dùng đã trả lời trong phiên quyết định A5 và thêm Q10–Q12; BƯỚC 169 (09/10/2026) thêm Q13; BƯỚC 172 (09/10/2026) ghi câu trả lời Q7 · Q11 · Q12 · Q13; BƯỚC 176 (10/10/2026) thêm Q14 (đã quyết ngay khi thêm).

Luật của sổ này (gác: `tests/test_quyet_dinh_cho.py`, bộ đọc: `tools/quyet_dinh_cho.py`):

- Mục KHÔNG bị xoá; chỉ đổi trạng thái. Mã `Q1…Qn` liền nhau, không đứt quãng.
- `chờ` phải có NGUỒN (mỗi `tệp:dòng` đi kèm một trích `«…»` còn nguyên văn trong tệp), ít nhất hai LỰA CHỌN, một ĐỀ XUẤT và dữ kiện đã kiểm kèm lệnh + ngày.
- `đã quyết` phải có câu trả lời NGUYÊN VĂN của người dùng và ngày.
- `hết hiệu lực` (câu hỏi không còn đối tượng) phải có BẰNG CHỨNG: lệnh + ngày chạy. Đây KHÔNG phải `đã quyết`: không ai trả lời. Ngày 09/10/2026 chưa mục nào dùng trạng thái này (Q5, mục duy nhất từng dùng nó, hoá ra đã được người dùng quyết); khuôn vẫn giữ và gác chạy nó trên một mẫu dựng sẵn.
- Số dòng đúng tại `main` `e00fbbe` lúc viết lại (BƯỚC 166); tệp đổi thì dòng trôi, nên gác đòi trích còn nguyên văn và dòng không vượt độ dài tệp. Tách `docs/STATE.md` theo tháng (A4) đã BỎ (Q10), nên các nguồn trỏ vào `docs/STATE.md` không bị làm trôi bởi việc đó.
- Cột "Đề xuất" là ĐỀ XUẤT do phiên soạn viết nháp cho leader; mục `chờ` còn giữ nó, mục `đã quyết` giữ lại làm sử liệu.
- Dữ kiện đo 08/10/2026 đều chỉ đọc; không đọc sổ lệnh thật hay Sheets, không gọi vnstock. Dữ kiện 09/10/2026 ghi rõ ai đo: "leader đo" (trình duyệt, máy của người dùng) hay "BƯỚC 166 chạy lại".

Cách đọc nhanh: `./.venv/Scripts/python.exe tools/quyet_dinh_cho.py`.

---

## Q1 — Đường quét thật có nạp 44 mẫu bộ nhớ hậu nghiệm (chỉ đọc) như backtest không?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:576 «Bộ nhớ hậu nghiệm trên đường quét thật»` · `CLAUDE.md:164 «đường thật **giữ 0 mẫu**»` · `docs/STATE.md:19218 «SOÁT ĐỊNH KỲ 7: ĐƯỜNG QUÉT THẬT CHƯA BAO GIỜ DÙNG BỘ NHỚ»` (BƯỚC 140, lỗi 112) · `docs/STATE.md:19312 «Việc cho người dùng quyết»`

**Ảnh hưởng:** hành vi giao dịch ảo. Backtest dùng 44 mẫu đứng yên (`co_san`, mức phạt −12 ở ca khớp), còn đường quét thật chạy với bộ nhớ rỗng, nên điểm của hai nơi lệch nhau (44 so với 0). Đổi bên nào cũng đổi lệnh nào được mở ở đường thật hoặc đổi cách đọc số backtest.

**Lựa chọn:**
- (a) Giữ như đang chạy: đường thật 0 mẫu, không phạt, lệch backtest có tên. Hệ quả: không đổi lệnh nào; vế "tích luỹ" của đường thật vẫn chưa từng xảy ra ở nơi nó chạy; mọi so sánh backtest với sổ thật phải đọc kèm chỗ lệch này.
- (b) Nạp 44 mẫu chỉ đọc vào đường thật NHƯNG đi qua vòng xác nhận tầng 3 như một ứng viên (`CLAUDE.md:161 «đổi điểm phải qua vòng xác nhận của tầng 3»` đòi đổi điểm phải qua vòng ấy). Hệ quả: tốn một suất khai (≤ 1 ứng viên mỗi tháng dương lịch, tháng 10 đã dùng cho UV-001), phán quyết chỉ ở phiên có nhãn thứ 252; trong lúc chờ đường thật vẫn không phạt.
- (c) Nạp thẳng qua workflow, không qua vòng xác nhận (ngoại lệ có chủ ý so với dòng 161 của `CLAUDE.md`). Hệ quả: khớp backtest ngay; BƯỚC 140 đo trên sổ rằng 3 trong 11 lệnh tiến-về-trước (STB, TCB, DCL) lẽ ra đã bị chặn; chạm workflow hoặc `run_daily` và cần một ĐO ký trước.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (a), ghi chỗ lệch 44 so với 0 vào mọi báo cáo so backtest với sổ thật. Nếu người dùng muốn nạp, đi đường (b), không đi (c). Lý do: quyết định 25/09 "44 mẫu chỉ giữ làm lịch sử" đọc được theo cả hai nghĩa (BƯỚC 140) nên không suy hướng từ nó.

**Trả lời nguyên văn (09/10/2026):** *"Giữ 0 mẫu (Recommended)"* — tức phương án (a).

**Hệ quả / việc kế:** không đổi mã, workflow hay ngưỡng. `CLAUDE.md` mục "Bộ nhớ hậu nghiệm" ghi quyết định; mọi báo cáo so backtest (44 mẫu) với sổ thật (0 mẫu) phải nêu chỗ lệch 44↔0. Muốn nạp về sau thì đi đường (b).

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `grep -n "giữ 0 mẫu" CLAUDE.md` cho dòng 164 (quyết định đã vào luật).
- Lúc hỏi (08/10/2026): `git check-ignore -v sl_pattern_memory.json` cho `.gitignore:50`: tệp bộ nhớ không vào git; `git grep -n "sl_pattern" -- .github` chỉ ra MỘT dòng chú thích ở `kiem-dinh.yml:50`, không có ở `quet-so-lenh.yml`: workflow quét không khôi phục tệp.
- Lúc hỏi (08/10/2026): `gh run view 37751112790 --repo Siner0808/vibe-stock-analysis --log` rồi lọc `Post-mortem: [^|]*mẫu` cho "BẬT · 0 mẫu, đều từ lệnh thật đã đóng": lượt quét thành công mới nhất khi ấy (08/10/2026 08:37Z, cây `0a991e1`) vẫn 0 mẫu. Con số 71/71 lượt của BƯỚC 140 đo ngày 29/09/2026, KHÔNG chạy lại.

---

## Q2 — Vế thứ ba của điều kiện dừng (đủ cỡ mẫu mà chưa chứng minh được lợi thế thì ĐÓNG cổng lệnh ảo) có giữ nguyên không?

**Trạng thái:** đã quyết

**Nguồn:** `docs/STATE.md:18053 «vế thứ ba của nó»` (BƯỚC 125) · `docs/HANDOFF.md:396 «vế 3 điều kiện dừng của cổng lệnh ảo»` · `docs/STATE.md:17578 «không phải lý do tắt agent»` (BƯỚC 122, quyết định 25/09) · `docs/STATE.md:18058 «Hướng có thể: ở tầng 3, điều kiện dừng đổi nghĩa»`

**Ảnh hưởng:** hành vi giao dịch ảo. Từ số lệnh tiến-về-trước đã đóng bằng `N_DAY_DU`, `paper_metrics.dieu_kien_dong_lai` đóng cổng mở lệnh trừ khi cận dưới của khoảng tin cậy dương. Mục tiêu dự án (BƯỚC 122) nói kết quả đo "không có lợi thế" không phải lý do tắt agent, trong khi BƯỚC 125 chỉ ra vế này sẽ tắt đúng trong ca đó. Chưa kích hoạt: chưa ai ước lượng khi nào sổ chạm `N_DAY_DU`.

**Lựa chọn:**
- (a) Giữ nguyên. Hệ quả: đủ cỡ mẫu mà chưa chứng minh được thì agent ngừng mở lệnh mới; đúng thiết kế "không lợi thế thì dừng" (bảng mô phỏng trong docstring: μ thật bằng 0 thì đóng 99,7%) nhưng agent ngừng học trên lệnh mới, trái tinh thần BƯỚC 122.
- (b) Đổi nghĩa vế 3 thành "lùi về phiên bản trước" (tầng 3) thay cho "ngừng đặt lệnh". Hệ quả: chưa có khái niệm phiên bản nào đang chạy (UV-001 chưa đọc); phải thiết kế mới, sửa `dieu_kien_dong_lai`, `run_daily.thi_hanh_dieu_kien_dung` và test, và ngưỡng đổi phải qua một ĐO ký trước.
- (c) Bỏ vế 3, giữ hai vế đầu (chỉ đóng khi alpha âm đo được). Hệ quả: agent chạy vô hạn khi không ai chứng minh được nó có hại, đúng điều vế 3 sinh ra để tránh; đổi sau khi đã nhìn số thì đụng bất biến 7.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** giữ (a) làm mặc định, đưa (b) thành một mục thiết kế của giai đoạn C (sân đấu phương án có khái niệm phiên bản), và chốt bằng văn bản TRƯỚC khi sổ chạm `N_TOI_THIEU`, vì sau đó mọi thay đổi bị nghi là chế điều kiện sau khi nhìn số.

**Trả lời nguyên văn (09/10/2026):** *"Giữ tạm, sửa ở GĐ C (Recommended)"* — mô tả lựa chọn người dùng đã thấy: "Giữ luật hiện tại; giai đoạn C thiết kế lại thành 'lùi về phiên bản trước' thay vì ngừng đặt lệnh. Chốt bằng văn bản trước khi sổ đủ mẫu."

**Hệ quả / việc kế:** không đổi mã. `docs/LO-TRINH.md` thêm mốc **C6** (cố ý bỏ qua `C5` vì trùng tên cổng C5): thiết kế lại vế 3, chốt bằng văn bản TRƯỚC khi sổ thật chạm `N_TOI_THIEU` lệnh tiến-về-trước đã đóng.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `grep -n "C6" docs/LO-TRINH.md` cho mốc mới.
- Lúc hỏi (08/10/2026): `./.venv/Scripts/python.exe -c "import paper_metrics as p; print(p.N_DAY_DU, p.N_TOI_THIEU, p.MUC_BAT_LOI)"` in `451 113 -0.92`; trong `CLAUDE.md`: `N_DAY_DU` = 451 lệnh, `N_TOI_THIEU` = 113.
- Lúc hỏi (08/10/2026): `sed -n 540,556p paper_metrics.py` cho docstring ghi vế thứ ba "n ≥ N_DAY_DU: ĐÓNG TRỪ KHI cận DƯỚI của KTC (z=1,96) > 0".
- Số lệnh đã đóng của sổ thật KHÔNG đọc: đọc bằng `tools/doc_so_that.py` khi cần.

**Câu hỏi nguyên văn (22/12/2026):** *"Luật "lùi về phiên bản trước" khi hệ thống thua kéo dài đã ghi trong lộ trình nhưng chưa từng được làm. Hiện sổ có 20/113 lệnh nên còn xa mới cần. Bạn chọn hướng nào?"*

**Trả lời nguyên văn (22/12/2026):** *"Chốt luật bằng chữ trước (Recommended)"*. Mô tả của lựa chọn ấy, nguyên văn: *"Ghi luật: chưa có bản trước thì đóng cổng như hiện nay; máy báo, bạn duyệt mới lùi; chỉ áp cho điều kiện dừng thứ ba; chưa tính phần chấm điểm. Chưa viết mã tới khi có bản thứ hai."*

**Người dùng quyết thêm (22/12/2026), bốn câu về phép đo:**
- Hỏi: *"Giả sử agent đang chạy bản 2, thua kéo dài, và bạn duyệt cho lùi về bản 1. Khi đánh giá lại bản 1, có tính các lệnh bản 1 đã làm trước đây không?"* Trả lời: *"Tính cả lệnh cũ (Recommended)"*. Mô tả đã thấy: *"Cộng mọi lệnh sinh ra trong các quãng bản 1 chạy. Đủ mẫu sớm hơn, nên nếu bản 1 cũng kém thì cổng đóng sớm hơn."*
- Hỏi: *"Khi agent lên bản mới, số lệnh dùng để xét điều kiện dừng tính thế nào?"* Trả lời: *"Gộp tới lần lùi đầu (Recommended)"*. Mô tả đã thấy: *"Điều kiện 1 và 2 luôn tính trên toàn bộ lệnh như hôm nay. Điều kiện 3 cũng vậy, chỉ tách riêng từng bản sau lần lùi đầu tiên. Lên bản mới không làm bộ đếm về 0."*
- Hỏi: *"Một bản đã từng bị lùi khỏi vì thua kéo dài, sau này có được chọn làm bản để lùi về nữa không?"* Trả lời: *"Không bao giờ (Recommended)"*. Mô tả đã thấy: *"Tránh lùi qua lùi lại giữa hai bản kém. Không còn bản nào hợp lệ thì đóng cổng và báo bạn."*
- Hỏi: *"Còn một trường hợp trong luật lùi bản: agent đã lùi một lần về bản 1, rồi sau đó lên bản 3. Điều kiện dừng thứ ba (cần 451 lệnh) đếm cho bản 3 từ đâu?"* Trả lời: *"Nối tiếp bản nó thay (Recommended)"*. Mô tả đã thấy: *"Tính lệnh của bản 1 cộng lệnh của bản 3, nên bộ đếm không về 0. Đúng ý bạn vừa chọn: lên bản mới không làm hoãn điều kiện dừng."*

**Leader quyết (22/12/2026, ủy quyền 22/11/2026):** "phiên bản" không gồm công tắc cổng `cho_phep_mo_lenh_moi`; lượt 2 phải vào `main` trước hoặc cùng PR đổi bộ cờ đầu tiên của đường thật; sửa ước lượng ở H2 và dòng *Mốc giữa kỳ* của `docs/LO-TRINH.md`.

**Luật đã chốt (22/12/2026, BƯỚC 336):** bốn vế ghi ở `docs/LO-TRINH.md` mốc **C6**; phần "chốt bằng văn bản" của *Hệ quả* ngày 09/10 đã xong. Không đổi mã, ngưỡng, phép đo; mã (lượt 2, gồm cả ĐO ký trước) chờ bản thứ hai.

---

## Q3 — Địa chỉ (URL) app Streamlit Cloud là gì, để kiểm việc treo từ BƯỚC 127?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:395 «địa chỉ app Streamlit Cloud»` · `docs/STATE.md:18220 «chỉ triển khai từ»` (BƯỚC 127) · `docs/STATE.md:19432 «địa chỉ app vẫn chờ người dùng»` (BƯỚC 141)

**Ảnh hưởng:** chỉ kiểm vận hành; không đổi hành vi giao dịch (quét chạy ở GitHub Actions) và không đổi số đo. Điều chưa biết: Streamlit Cloud có đọc dòng `--extra-index-url` trong `requirements.txt` để cài `vnstock` và `vnai` ghim bản từ kho hãng không, và tab nhật ký "vì sao" (BƯỚC 141) có chạy trên Cloud không. PR #169 vào `main` từ 27/09/2026, đã 11 ngày chưa ai mở app để đọc.

**Lựa chọn:**
- (a) Người dùng đưa URL trong phiên quyết định; leader mở app bằng trình duyệt của leader và ghi kết quả vào `docs/STATE.md`. Hệ quả: đóng việc treo; URL của app công khai không phải bí mật nhưng cũng chưa có chỗ nào trong repo.
- (b) Người dùng tự mở app và báo "lên" hay "treo / lỗi cài gói". Hệ quả: không cần đưa URL, nhưng kết quả mất chi tiết lỗi nên khó tìm gốc.
- (c) Bỏ việc kiểm. Hệ quả: app công khai có thể đã hỏng từ 27/09 mà không ai biết; không ảnh hưởng sổ lệnh ảo.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (a), vì kiểm một lần tốn vài phút và là cách duy nhất biết `requirements.txt` ghim có chạy trên Cloud.

**Trả lời nguyên văn (09/10/2026):** người dùng đưa URL và nói *"địa chỉ app streamlit tôi đã mở thành công trong trình duyệt của bạn"* — tức phương án (a). **URL KHÔNG ghi vào repo** (repo công khai; app dùng khoá API trả phí của người dùng: `VNSTOCK_API_KEY` hạng silver, `GEMINI_API_KEY`): [URL do người dùng đưa, cố ý không lưu trong repo công khai].

**Hệ quả / việc kế:** việc treo từ BƯỚC 127 KHÉP: dòng `--extra-index-url` CÓ hiệu lực trên Cloud, và Cloud chạy hạng **silver**, không phải free (giả thuyết cũ bị bác, `CLAUDE.md` mục "Bất đối xứng" đã sửa). 🔴 **HẾT ĐÚNG từ 22/11/2026 (BƯỚC 295, soát chéo):** gói Silver hết hạn ngày ấy và người dùng 20/11/2026 *"Không gia hạn nữa"* (BƯỚC 286); `requirements.txt` không còn `vnstock` từ BƯỚC 267 nên Cloud không còn hạng để đọc. Còn chưa đo: BCTC và hạn mức trên Cloud; hạng trên GitHub Actions. Telemetry `vnstock` trên Cloud còn bật → Q11.

**Dữ kiện đã kiểm (09/10/2026):**
- Leader đo, trình duyệt: app chạy, khởi động lại 01:35:49 UTC từ `main` (sau merge #211). Nhật ký "Manage app": `Using uv pip install.` · ` + vnai==2.6.2` · ` + vnstock==4.0.9` · ` + vnstock-ezchart==1.0.2` · `Python dependencies were installed from /mount/src/vibe-stock-analysis/requirements.txt using uv.`; cũng in `✓ API key đã được lưu thành công!`.
- Leader đo, trình duyệt: bảng trạng thái của app hiện `🎫 Gói vnstock · silver · hết hạn 2026-11-22 · ● ĐÚNG`. BƯỚC 166 chạy lại: `grep -n '"● ĐÚNG" if _goi.dat' app.py` cho dòng 853: chữ "ĐÚNG" chỉ in khi `vnstock_goi.kiem_goi().dat`.
- Leader đo: `gh run view 37780109821 --log | grep -i "API key"` (lượt `quet-so-lenh` thành công 08/10 12:54Z) cũng in `✓ API key đã được lưu thành công!`. Hạng gói trên Actions CHƯA đọc.
- Tab "📜 Lịch sử giao dịch" có khối "📓 Nhật ký 'vì sao' của lệnh ảo" đọc từ Google Sheets, chạy được (số lệnh của sổ KHÔNG chép vào tài liệu).
- Lúc hỏi (08/10/2026): `grep -rIl "streamlit\.app" --exclude-dir=.git --exclude-dir=.venv .` không ra tệp nào: repo không lưu URL; `gh api repos/Siner0808/vibe-stock-analysis --jq .homepage` cho `null`; repo ở chế độ `public`.

---

## Q4 — "Mã thiếu giá thì từ chối cả bảng giá" của máy chấm xác nhận có giữ không, hay nới?

**Trạng thái:** đã quyết

**Nguồn:** `docs/STATE.md:21218 «CẢ bảng bị từ chối»` (BƯỚC 161, "chọn có chủ ý") · `docs/STATE.md:21258 «vẫn đòi phủ giá cho MỌI phiên chấm được»` (BƯỚC 162, rủi ro 3) · `docs/STATE.md:21260 «Một mã tạm ngừng giao dịch giữa chừng chặn cả bảng kéo»` (BƯỚC 162, rủi ro 5) · `cham_xac_nhan.py:23 «rồi từ chối cả bảng»`

**Ảnh hưởng:** số đo (tầng 3). Hai tài liệu đều ghi "nới là quyết định của người dùng". Giá thiếu ở một mã, một phiên bất kỳ trong cửa sổ chấm thì cả lượt chấm nổ, kể cả khi chỗ thiếu nằm SAU mốc đọc 252 phiên. Một mã tạm ngừng giao dịch giữa chừng chặn cả bảng kéo cho tới khi người kéo bỏ mã ấy bằng tay. Không đổi hành vi giao dịch ảo. Tần suất mã thiếu giá CHƯA đo (cần bộ kéo thật chạy trên máy có vnstock).

**Lựa chọn:**
- (a) Giữ bảo thủ như hiện tại. Hệ quả: không bao giờ điền giá; nhưng nếu một mã bị tạm ngừng, lượt chấm dừng cho tới khi người kéo bỏ mã khỏi bảng, và bỏ mã sau khi đã thấy kết quả có thể là chọn lọc (rổ chuẩn của nhãn là trung bình các mã của bảng, nên bỏ mã đổi cả rổ).
- (b) Nới theo quy tắc KÝ TRƯỚC: tự loại mã thiếu giá khỏi bảng theo một ngưỡng khai trước và ghi tên mã bị loại vào phán quyết. Hệ quả: sửa `cham_xac_nhan.kiem_phu` và bộ kéo `keo_bang_gia.keo`, thêm test; cần một ĐO ký trước vì đổi rổ chuẩn; làm sau khi đã nhìn số thì đụng bất biến 7.
- (c) Chưa quyết: giữ (a) cho tới khi bộ kéo thật chạy và đếm được mã thiếu giá (việc kế BƯỚC 162, mục (2)), rồi quyết với số trong tay. Hệ quả: hoãn nhưng không mất gì, vì mốc đọc còn xa (ước lượng đầu tháng 11/2027, `docs/LO-TRINH.md`).

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (c): giữ (a) tới khi có số đếm thật; chỉ khi bộ kéo thật cho thấy mã thiếu giá hay gặp mới mở (b) như một ĐO ký trước.

**Trả lời nguyên văn (09/10/2026):** *"Chờ số đếm thật (Recommended)"* — tức phương án (c).

**Hệ quả / việc kế:** giữ (a) cho tới khi bộ kéo thật chạy và đếm được mã thiếu giá (việc kế BƯỚC 162, mục (2)); khi có số đếm thì mở lại câu hỏi như một mục mới của sổ này (mục này không bị xoá). Không đổi mã.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `git log -1 --format=%h -- keo_bang_gia.py cham_xac_nhan.py` ra `b14d270` (BƯỚC 162): hai tệp chưa đổi từ khi nêu rủi ro.
- Lúc hỏi (08/10/2026): `git grep -n "thieu gia trong cua so" -- cham_xac_nhan.py` ra dòng 242 (nơi `kiem_phu` từ chối); `git grep -n "rồi từ chối cả bảng" -- cham_xac_nhan.py` ra dòng 23.
- Tần suất mã thiếu giá CHƯA đo: bộ kéo thật chưa chạy trên dữ liệu thật (BƯỚC 162, việc kế (2)); không gọi vnstock.

---

## Q5 — Giữ hay xoá `scratch/luu_do18/` (18 tệp dữ liệu ĐO 18)?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:398 «xoá hẳn»` (khối cuối ngày 27/09: "Xoá hẳn thì hỏi người dùng") · `docs/STATE.md:19529 «scratch/luu_do18/wt_do18_p1»` · `docs/LO-TRINH.md:182 «giữ hay xoá»` (mục A5 liệt kê câu này)

**Ảnh hưởng:** dọn dẹp, cộng một hệ quả tái lập. BƯỚC 142 (`docs/STATE.md:19529`) tính "582 lệnh trong 35 tháng = 16,6 lệnh/tháng" trực tiếp từ `luu_do18/wt_do18_p1/wf_oos.db` ("chỉ đọc"), và ĐO 22 (`docs/STATE.md:19594`) trỏ tới `../luu_do20/…`. Hai thư mục đã được người dùng quyết xoá (02/10/2026) và nằm trong Thùng rác, nên các đường ấy KHÔNG chạy lại được; muốn có số thì chạy lại từ commit đã ghim (vài giờ máy).

**Lựa chọn:**
- (a) Ghi nhận việc xoá và đánh dấu chỗ trích đường dẫn đã chết (STATE chỉ thêm: một dòng đánh dấu ở BƯỚC có việc thêm, không sửa mục cũ). Hệ quả: trung thực về chuyện "582 lệnh / 16,6 lệnh mỗi tháng" không tái lập được từ đường đã ghi; không tốn đo đạc.
- (b) Dựng lại con số nhịp lệnh từ `scratch/luu_do22/` (4 tệp `wf_oos.db` của ĐO 22) hoặc từ một lượt chạy mới. Hệ quả: có số mới tái lập được, nhưng KHÁC số cũ (ĐO 22 đo 619 lệnh ở dòng theo ngày, không phải 582), nên phải gọi nó là số mới.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (a) ngay, (b) chỉ khi một BƯỚC sau cần chính nhịp lệnh đó. (Nháp BƯỚC 165 viết "thư mục đã mất" và hỏi "ai xoá, khi nào" — cả hai SAI, xem chuỗi sự kiện dưới.)

**Trả lời nguyên văn (02/10/2026):** *"Xoá cả hai (Recommended)"* — hộp hỏi của phiên leader, 04:57Z, kèm lời giải thích: "Xoá hai thư mục cũ thì số của ĐO 18 và ĐO 20 vẫn tái lập được bằng cách chạy lại từ commit đã ghim, nhưng mất vài giờ máy."

**Xác nhận lại (09/10/2026):** sau khi leader báo sai nguồn gốc, người dùng chọn *"Khôi phục cả hai (Recommended)"*; khi leader đính chính (thư mục bị xoá theo chính quyết định của người dùng), người dùng chọn *"Đưa lại vào Thùng rác"*. Câu trả lời CÓ HIỆU LỰC cuối cùng: xoá.

**Hệ quả / việc kế:** `luu_do18/…` (BƯỚC 142) và `luu_do20/…` (ĐO 22) KHÔNG chạy lại được từ đường đã ghi; chạy lại từ commit đã ghim nếu cần số. `docs/STATE.md` chỉ thêm, nên con trỏ cũ trong STATE giữ nguyên và được ghi chú ở BƯỚC 166; dòng nêu đường ở `docs/HANDOFF.md` mang cửa thoát `duong-da-chet` theo quy ước của `tools/kiem_duong_ngoai_repo.py`. `luu_do22` giữ nguyên.

**Dữ kiện đã kiểm (09/10/2026):** chuỗi sự kiện theo lời leader (bản ghi phiên của leader), BƯỚC 166 không tự kiểm được vì Thùng rác nằm ở máy của người dùng:
- 02/10/2026 04:57Z: hộp hỏi "Hai thư mục lưu sổ OOS của các phép đo cũ đang chiếm ổ đĩa: luu_do18 (330 MB) và luu_do20 (593 MB)…" → *"Xoá cả hai (Recommended)"*.
- 02/10/2026 04:58Z: leader chuyển cả hai vào Thùng rác bằng `[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory(<thư mục>, 'OnlyErrorDialogs', 'SendToRecycleBin')`, và chỉ ghi vào bộ nhớ riêng của leader, KHÔNG ghi vào repo — vì thế BƯỚC 165 không tìm thấy quyết định này.
- 09/10/2026: leader đo Thùng rác bằng PowerShell `(New-Object -ComObject Shell.Application).Namespace(10).Items()` lọc tên `luu_do`: `luu_do18` (18 tệp, 345.117.362 byte), `luu_do20` (36 tệp, 621.727.714 byte), ngày xoá 02/10/2026 11:58 SA, đường gốc `C:\Users\cuong\.gemini\antigravity\scratch`.
- 09/10/2026: người dùng chọn khôi phục; leader khôi phục bằng `InvokeVerb('undelete')`, đo khớp từng byte; sau đính chính, người dùng chọn đưa lại vào Thùng rác; leader chuyển lại lúc 08:54 sáng 09/10 (giờ VN) bằng cùng lệnh `DeleteDirectory` ở trên. Trạng thái cuối: `luu_do18`, `luu_do20` trong Thùng rác (còn khôi phục được); `luu_do22` giữ nguyên.
- Bằng chứng cũ của BƯỚC 165 (08/10/2026): `ls -d /c/Users/cuong/.gemini/antigravity/scratch/luu_do18*` báo "No such file or directory" — ĐÚNG với `ls`, SAI khi đọc thành "không ai biết ai xoá": thư mục nằm trong Thùng rác.

---

## Q6 — `vnii` 0.2.6 gửi thêm tên hàm đang gọi (trường `operation`) mỗi lần kiểm giấy phép: chấp nhận hay chặn?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:635 «gửi thêm tên hàm đang gọi»` · `docs/STATE.md:17152 «gửi thêm trường»` (BƯỚC 118, ĐO 17)

**Ảnh hưởng:** chỉ riêng tư; không đổi hành vi giao dịch và không đổi số đo. Công tắc `disable_telemetry()` người dùng bật 18/09/2026 thuộc `vnai` và không phủ đường này (docstring của `vnii` ghi "used only for telemetry"). Chưa đo, chưa chặn.

**Lựa chọn:**
- (a) Chấp nhận: `vnii` là gói đóng của hãng, kiểm giấy phép cần nó, và dữ liệu gửi chỉ là tên hàm. Hệ quả: không đổi gì; ghi rõ ranh giới này vào tài liệu để không ai nghĩ telemetry đã tắt hoàn toàn.
- (b) Cho một phiên con ĐO trước: xem `vnii` gửi những trường nào (chỉ đọc mã đã cài, không gọi mạng), rồi mới quyết chặn hay không. Hệ quả: tốn một BƯỚC; chặn đường này có thể làm kiểm giấy phép hỏng và đẩy hạng gói về `free` (`CLAUDE.md`: `vnai/beam/auth.py` nuốt lỗi rồi rơi về "free"), nên cách chặn phải khảo sát riêng.
- (c) Hỏi hãng về trường này, như đã làm với báo lỗi `vnstock_ezchart` (Q8). Hệ quả: chậm, phụ thuộc hãng.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (a) tạm thời, kèm một dòng ranh giới; chỉ mở (b) nếu người dùng coi tên hàm là dữ liệu nhạy cảm.

**Trả lời nguyên văn (09/10/2026):** *"Theo đề xuất cả hai (Recommended)"* — hỏi gộp Q6 và Q8; với Q6 là phương án (a): chấp nhận `vnii` gửi `operation`, ghi rõ ranh giới.

**Hệ quả / việc kế:** không đổi mã. Ranh giới ghi ở `docs/HANDOFF.md` (dòng `vnii`): telemetry `vnai` tắt ở máy, đường `vnii` vẫn gửi tên hàm; telemetry `vnstock` trên Cloud và Actions còn bật → hỏi ở Q11.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `grep -n "Người dùng chấp nhận 09/10/2026" docs/HANDOFF.md` cho dòng ghi ranh giới.
- Lúc hỏi (08/10/2026): `./.venv/Scripts/python.exe -m pip list` (lọc `vnii`) ra `vnii 0.2.6`: phiên bản đang cài trùng bản đã nêu ở BƯỚC 118. Lệnh không chạm mạng và không gọi `vnii`; chưa ai đo trường nào ngoài `operation` được gửi.

---

## Q7 — Dữ liệu BCTC `backtest/fundamentals/` nằm trong repo công khai: giữ hay chuyển ra ngoài?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:622 «trong repo công khai»` (kèm "Người dùng kiểm điều khoản; chi tiết trong báo cáo audit") · `docs/STATE.md` BƯỚC 121 (audit toàn hệ thống; báo cáo đầy đủ là Artifact riêng tư của người dùng, repo chỉ có bản tóm tắt)

**Ảnh hưởng:** pháp lý và dọn dẹp, cộng một phụ thuộc của test. Repo ở chế độ `public`. Bản ghi không nói điều khoản dữ liệu của nguồn cho phép hay cấm, vì việc kiểm điều khoản thuộc người dùng và kết quả chưa được ghi lại. Tệp `tests/test_cache_bctc_du_ky.py` đọc đúng thư mục này (`KHO = GOC / "backtest" / "fundamentals"`).

**Lựa chọn:**
- (a) Giữ, sau khi người dùng đọc điều khoản và xác nhận cho phép. Hệ quả: không đổi gì; ghi kết quả đọc điều khoản (nguyên văn câu trả lời) vào sổ này để khép mục.
- (b) Chuyển ra ngoài repo: bỏ khỏi chỉ mục git, thêm vào `.gitignore`, và sửa `tests/test_cache_bctc_du_ky.py` để bỏ qua có điều kiện khi thiếu dữ liệu. Hệ quả: các commit cũ vẫn chứa tệp, vì `main` có ruleset cấm force-push nên lịch sử không viết lại được; đo IC BCTC (BƯỚC 53) không tái lập được trên CI nếu không có dữ liệu.
- (c) Giữ chỉ các tệp mà test thực sự cần, chuyển phần còn lại. Hệ quả: giảm diện phơi bày; cần liệt kê tệp nào test dùng.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** người dùng đọc điều khoản trước (việc duy nhất agent không làm hộ được), rồi chọn (a) nếu được phép, (b) hoặc (c) nếu không. Chưa có điều khoản trong tay thì chưa thể đề xuất nghiêng về phía nào.

**Ghi nhận 09/10/2026 (CHƯA phải quyết định cuối):** người dùng trả lời *"Tôi đọc điều khoản rồi báo (Recommended)"* — mục vẫn `chờ` cho tới khi người dùng báo kết quả đọc điều khoản.

**Trả lời nguyên văn (09/10/2026):** *"Gỡ khỏi repo (Recommended)"* — phương án (b), sau khi người dùng bảo leader đọc điều khoản thay: *"làm đi"*. Dữ kiện đọc điều khoản dưới đây là **cách leader đọc văn bản, KHÔNG phải ý kiến pháp lý** (leader không phải luật sư); người dùng chọn gỡ sau khi nghe kết quả đọc.

**Cách leader đọc điều khoản (09/10/2026):**
- Nguồn của 217 tệp: `fetch_fundamentals.py` gọi `vnstock.Finance(source="VCI", …)` → dữ liệu của Vietcap.
- Giấy phép vnstock license-2026.09 (`vnstock-4.0.9.dist-info/licenses/LICENSE.md` và https://vnstocks.com/onboard/giay-phep-su-dung): *"Giấy phép này **không cấp quyền sử dụng dữ liệu của nguồn bên thứ ba**. Điều kiện của từng nguồn do bạn tự kiểm tra và tuân thủ."*; bản web, Mục I: *"Không cấp nào kèm quyền bán lại, cho thuê hoặc phân phối dữ liệu của nguồn."*
- Điều khoản Vietcap (https://www.vietcap.com.vn/dieu-khoan-su-dung-chinh-sach-bao-mat, mục QUYỀN SỞ HỮU TRÍ TUỆ): *"Ngoại trừ việc tải xuống và in các thông tin được yêu cầu để sử dụng cho mục đích cá nhân, Người sử dụng không được phép sao chép, dẫn liên kết, phân phối, kinh doanh hoặc xuất bản các nội dung của trang web dưới bất kỳ hình thức nào."*
- Kết luận của leader: để các tệp trong repo công khai là xuất bản dữ liệu Vietcap, không văn bản nào ở trên cho phép.

**Hệ quả / việc kế (BƯỚC 172):** `backtest/fundamentals/` gỡ khỏi CHỈ MỤC git (`git rm -r --cached`, 217 tệp) và vào `.gitignore`; dữ liệu trên đĩa của người dùng KHÔNG bị xoá bởi bài này. `tests/test_cache_bctc_du_ky.py` bỏ qua có điều kiện khi thiếu thư mục (đo cả hai chiều). **Lịch sử git cũ VẪN chứa các tệp**: không viết lại lịch sử (`main` có ruleset cấm force-push; người dùng chọn phương án không xoá lịch sử) và không chuyển repo sang riêng tư (tầng 3 dựa vào khai báo CÔNG KHAI). Đo IC BCTC (BƯỚC 53) chỉ tái lập được ở máy có dữ liệu; `experiment_fundamentals.py` và `fetch_fundamentals.py` giữ nguyên.

**Dữ kiện đã kiểm (08/10/2026):**
- `git ls-files backtest/fundamentals | wc -l` ra `217` tệp; `git ls-files -z backtest/fundamentals | xargs -0 du -ck | tail -1` ra khoảng `5884` KB.
- `gh api repos/Siner0808/vibe-stock-analysis --jq .visibility` ra `public`.
- `grep -rln "fundamentals/" tests` (và các tệp mã gốc) chỉ ra `tests/test_cache_bctc_du_ky.py` là nơi đọc thư mục này trong test.
- BƯỚC 172 chạy (09/10/2026): `git ls-tree -r origin/main --name-only -- backtest/fundamentals | wc -l` ra `217` và `git ls-tree -r -l origin/main -- backtest/fundamentals | awk '{s+=$4} END {print s}'` ra `5423886` byte (tổng kích thước blob); sau `git rm -r --cached`, `git ls-files backtest/fundamentals | wc -l` ra `0`, `ls backtest/fundamentals | wc -l` ra `217` (đĩa còn nguyên) và `git check-ignore -v backtest/fundamentals/FPT_ratio.csv` ra `.gitignore:29`.
- BƯỚC 172 chạy: `python -m pytest tests/test_cache_bctc_du_ky.py -q -rs` khi thư mục CÓ: 4 passed; khi tạm dời thư mục ra ngoài repo: 3 passed, 1 skipped (lý do nêu Q7).
- Điều khoản chỉ có trong lời kể của leader ở trên; phiên đám mây KHÔNG đọc lại được (không có `vnstock` để mở `LICENSE.md`, và không mở trang web).

---

## Q8 — Gửi báo lỗi đóng gói của `vnstock_ezchart` cho hãng, hay giữ bản vá tại máy mãi?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:642 «Báo lỗi đã soạn»` · `docs/STATE.md:17188 «HỎNG HAI LỚP»` (BƯỚC 119)

**Ảnh hưởng:** chỉ dọn dẹp và ranh giới với hãng; không đổi hành vi giao dịch hay số đo. Máy chạy bản vá tại máy `1.0.2+vibe1` (ba dòng `pyproject.toml`, không đụng mã). Khi hãng phát hành bản sửa, `tools/so_ban_goi.py` báo lệch ở hạng `QUYET DINH SO` và bản vá phải được thay bằng bản chính thức.

**Lựa chọn:**
- (a) Người dùng gửi báo lỗi đã soạn cho hãng. Hệ quả: hãng có thể sửa gốc; bản vá tại máy được thay khi có bản chính thức; vị trí bản nháp báo lỗi cần được leader nêu rõ khi trình (bản ghi không nêu đường dẫn).
- (b) Không gửi, giữ bản vá mãi. Hệ quả: máy khác (hoặc cài mới) gặp lại đúng lỗi thiếu `static/` và hai phụ thuộc khai là tuỳ chọn; `tools/so_ban_goi.py` tiếp tục báo lệch ở hạng quyết định.

**Đề xuất của leader (ĐỀ XUẤT, phiên A5 soạn nháp, chưa ai quyết):** (a), vì báo đã soạn xong, chi phí của người dùng là một lần gửi.

**Trả lời nguyên văn (09/10/2026):** *"Theo đề xuất cả hai (Recommended)"* — hỏi gộp Q6 và Q8; với Q8 là phương án (a), kèm cách làm: leader soạn lại báo lỗi, NGƯỜI DÙNG gửi hãng.

**Hệ quả / việc kế:** bản nháp gốc của BƯỚC 119 nằm ở thư mục tạm của phiên cũ và đã mất, nên leader soạn lại NGOÀI repo (`C:\Users\cuong\.gemini\antigravity\scratch\vibe_handoff\bao-loi-vnstock-ezchart.md`, trên máy người dùng); người dùng gửi. Bản vá `1.0.2+vibe1` giữ cho tới khi hãng phát hành bản sửa.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `curl -s https://pypi.org/pypi/vnstock-ezchart/json` rồi đọc `info.version` ra `1.0.2`, các bản `['0.0.3', '1.0.1', '1.0.2']`: hãng chưa phát hành bản sửa.
- Leader đo: GitHub `vnstock-hq/vnstock_ezchart` commit mới nhất vẫn `23d5129`; repo hãng chưa có issue nào ⇒ lỗi chưa sửa.
- Lúc hỏi (08/10/2026): `./.venv/Scripts/python.exe -m pip list` (lọc `ezchart`) ra `vnstock_ezchart 1.0.2+vibe1`: bản vá vẫn đang chạy.

---

## Q9 — Khoá `ANTHROPIC_API_KEY` cho P2c / B1 (hậu kiểm lệnh đóng bằng lời): khi nào đặt?

**Trạng thái:** đã quyết

**Nguồn:** `docs/LO-TRINH.md:28 «Khoá Claude API»` · `docs/STATE.md:21373 «Khoá Claude API →»` (BƯỚC 164, hộp hỏi ở phiên leader)

**Ảnh hưởng:** hành vi của agent (tầng 2: bài học bằng lời cho mọi lệnh đóng). Chưa có khoá thì P2c / B1 chưa chạy; không đổi lệnh nào, không đổi số đo.

**Lựa chọn:**
- (a) Để tới giai đoạn B (26/10/2026). Hệ quả: giai đoạn A không làm gì về khoá; người dùng tự đặt khoá (GitHub và Streamlit secrets) cùng một trần chi tiêu tháng khi B mở.
- (b) Đặt ngay trong giai đoạn A. Hệ quả: P2c chạy sớm hơn, tốn chi phí chưa được đo.

**Trả lời nguyên văn (08/10/2026):** *"Để tới giai đoạn B (Recommended)"*

**Còn lại cho người dùng (không phải câu hỏi mới):** tới đầu giai đoạn B tự đặt khoá và trần chi tiêu; chi phí chưa đo, đo ở tuần đầu giai đoạn B (`docs/LO-TRINH.md`, mục Tài nguyên).

**Dữ kiện đã kiểm (08/10/2026):**
- `git grep -n "ANTHROPIC_API_KEY" -- docs/LO-TRINH.md` ra các dòng nêu khoá là việc của người dùng, giai đoạn A không đặt.

> ⚠️ **HẾT ĐÚNG phần TÊN KHOÁ từ 26/10/2026** (BƯỚC 229; soát 14, BƯỚC 230): B1 chạy Gemini 3.8 Flash bậc miễn phí, khoá là `GEMINI_API_KEY` (GitHub secret đặt 26/10); `ANTHROPIC_API_KEY` không còn dùng. Quyết định "để tới giai đoạn B" đã được thi hành đúng hạn (26/10). Câu hỏi và trả lời nguyên văn giữ làm sử liệu.

---

## Q10 — Có tách `docs/STATE.md` theo tháng (A4) không?

**Trạng thái:** đã quyết

**Nguồn:** `docs/LO-TRINH.md:179 «Tách `docs/STATE.md` theo tháng, giữ một mục lục.»` (mục A4, nay đánh dấu ĐÃ BỎ)

**Ảnh hưởng:** tài liệu và công cụ đọc. `docs/STATE.md` nặng khoảng 1,2 MB (`docs/LO-TRINH.md`, chẩn đoán 4); tách nó đổi `moc_lo_trinh.TEP_STATE`, `tools/buoc_cham_luat.py` và làm gác `tests/test_quyet_dinh_cho.py` đỏ ở mọi nguồn trỏ vào nó. Không đổi hành vi giao dịch hay số đo.

**Lựa chọn:**
- (a) Tách theo tháng, giữ một mục lục. Hệ quả: các phiên không phải nạp cả 1,2 MB; nhưng đổi quần thể của ba gác và mọi con trỏ `docs/STATE.md:dòng`.
- (b) Không tách. Hệ quả: giữ nguyên công cụ và con trỏ; phiên đọc phần cuối bằng `offset` như đang làm.

**Trả lời nguyên văn (09/10/2026):** *"Không tách (Recommended)"* — tức phương án (b).

**Hệ quả / việc kế:** `docs/LO-TRINH.md` đánh dấu A4 ĐÃ BỎ (mã A4 vẫn đọc được cho `tests/test_moc_lo_trinh.py`). Lý do leader nêu (câu hỏi gửi sổ tay, `docs/soat-notebooklm.json` mục BƯỚC 166): phép đo A4 của leader cho lợi ≈ 0 so với 7 test hỏng, 199 trên 219 con trỏ chết và hai công cụ (`tools/ho_so.py`, `tools/doi_chieu_trich_dan.py`) hỏng lặng lẽ. Lệnh đo ấy không có trong đề bài của BƯỚC 166 nên chưa tái lập được trong phiên này — đó là số đo của leader, không phải của phiên viết sổ.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 166 chạy lại: `wc -c docs/STATE.md` đo kích thước hiện tại của tệp (đọc bằng lệnh, không chép con số vào tài liệu).
- `grep -n "A4" docs/LO-TRINH.md` cho dòng 179 đã đánh dấu ĐÃ BỎ.

---

## Q11 — Có đặt `VNSTOCK_TELEMETRY=off` trên Streamlit Cloud và GitHub Actions, cho khớp quyết định tắt telemetry ở máy (18/09/2026)?

**Trạng thái:** đã quyết

**Nguồn:** `docs/HANDOFF.md:637 «`disable_telemetry()` bật 18/09 là của `vnai`»` · `docs/STATE.md:15348 «trường `VNSTOCK_TELEMETRY`»`

**Ảnh hưởng:** riêng tư, không đổi hành vi giao dịch hay số đo. Nhật ký Cloud (leader đọc 09/10/2026) có dòng `[vnstock] Thư viện gửi số liệu đo lường tuỳ chọn (tên hàm, thời gian chạy, lỗi)… Tắt: đặt VNSTOCK_TELEMETRY=off hoặc gọi vnai.disable_telemetry()`: telemetry `vnstock` đang BẬT ở hai nơi chạy trực tiếp, trong khi máy đã tắt từ 18/09/2026. Đặt biến là sửa secrets/biến môi trường của Cloud và `env:` của workflow.

**Lựa chọn:**
- (a) Đặt `VNSTOCK_TELEMETRY=off` ở cả hai: Streamlit Cloud (secrets hoặc biến môi trường) và GitHub Actions (`env:` của workflow quét). Hệ quả: khớp tinh thần 18/09; rẻ; chạm workflow nên cần một BƯỚC riêng và gác (`tests/test_bo_cong_khop_CI.py`); không biết trước hãng có coi biến này như điều kiện cấp hạng không (chưa đo).
- (b) Chỉ đặt ở Actions hoặc chỉ ở Cloud. Hệ quả: nửa vời; một nơi vẫn gửi.
- (c) Giữ nguyên, ghi ranh giới "telemetry chỉ tắt ở máy". Hệ quả: không đổi gì; hai nơi chạy trực tiếp tiếp tục gửi tên hàm và thời gian chạy.

**Đề xuất của leader (ĐỀ XUẤT, phiên 09/10 soạn nháp, chưa ai quyết):** (a): bật `off` ở cả hai — rẻ, cùng tinh thần quyết định 18/09; làm bằng một BƯỚC riêng có kiểm xem hạng gói (`kiem_goi`) và quét có đổi không.

**Trả lời nguyên văn (09/10/2026):** *"Tắt bằng mã ở cả hai (Recommended)"* — phương án (a), sau khi người dùng hỏi *"tắt có ảnh hưởng gì không?"*. Leader trả lời từ mã `vnai/flow/relay.py`: `telemetry_enabled()` chỉ chặn `_send_data` gửi `function_calls` · `api_requests` · `rate_limits` lên `hq.vnstocks.com/analytics`; tải dữ liệu và kiểm hạng gói là đường khác; máy đã tắt từ 18/09 (`vnai.telemetry_status()` cho `enabled: False`) mà app vẫn báo silver · ĐÚNG.

**Hệ quả / việc kế (BƯỚC 172):** `os.environ.setdefault("VNSTOCK_TELEMETRY", "off")` đặt TRƯỚC mọi import có thể kéo `vnstock`/`vnai` ở `app.py` (Streamlit Cloud) và `run_daily.py` (ngoại lệ DUY NHẤT được chạm `run_daily.py` ở bài này); mọi workflow cài `requirements.txt` đặt `env: VNSTOCK_TELEMETRY: "off"` ở cấp job. Gác: `tests/test_telemetry_vnstock_tat.py`. **Ranh giới vẫn giữ (Q6):** đường `vnii` vẫn gửi tên hàm (`operation`) khi kiểm giấy phép; biến này không phủ nó. Chưa đo: hạng gói trên Actions sau khi tắt (chưa từng đọc); hạng gói trên Cloud sẽ đọc lại ở bảng trạng thái của app sau merge.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 172 chạy: `python -m pytest tests/test_telemetry_vnstock_tat.py -q` xanh (4 phép kiểm); đột biến 44/44 đỏ (bộ đột biến ở thân PR).
- BƯỚC 166 chạy lại: `git grep -n "VNSTOCK_TELEMETRY" -- . ':!docs' ':!tests'` không ra dòng nào: không workflow, không `app.py`, không cấu hình nào của repo đặt biến này.
- Leader đo, trình duyệt: nhật ký "Manage app" của Cloud in dòng `[vnstock] Thư viện gửi số liệu đo lường tuỳ chọn…` nói trên. Nhật ký Actions chưa đọc để tìm dòng này.
- Chỉ GHI câu hỏi: chưa sửa workflow hay secrets nào.

---

## Q12 — Mặc định thanh trượt "Ngưỡng mua" trên app (50) có nên theo `BUY_THRESHOLD` (62) của đường giao dịch không?

**Trạng thái:** đã quyết

**Nguồn:** `paper_trading.py:77 «BUY_THRESHOLD = 62»` · `docs/STATE.md` BƯỚC 166 (ghi câu hỏi; `app.py` tại `68910cd` dòng 453 `NGUONG_MUA_MAC_DINH = 50.0` và dòng 697 thanh trượt «Ngưỡng mua Multi-Agent (pts)» — đã GỠ ở BƯỚC 172 nên không còn trích được)

**Ảnh hưởng:** hiển thị của app công khai, không đổi lệnh ảo nào (đường giao dịch dùng `paper_trading.BUY_THRESHOLD`). Thanh trượt `app.py:697` mặc định `NGUONG_MUA_MAC_DINH = 50.0`, và app in "thấp hơn ngưỡng mua 50.0 pts" (`app.py:1396`) trong khi sổ lệnh ảo mua ở 62: người xem app thấy một ngưỡng khác với ngưỡng thật của đường giao dịch.

**Lựa chọn:**
- (a) Mặc định thanh trượt = `BUY_THRESHOLD` nhập từ `paper_trading`; thanh trượt vẫn chỉnh được trong khoảng 40–65. Hệ quả: app khớp đường giao dịch; một ngưỡng, một chỗ (`CLAUDE.md`: "Một ngưỡng mua, một chỗ"); đổi hiển thị mặc định của app công khai; cần sửa `app.py` và test.
- (b) Giữ 50 và ghi chú trên app rằng đó chỉ là ngưỡng xem thử. Hệ quả: không đổi mã giao dịch; người xem vẫn có thể hiểu nhầm.
- (c) Giữ nguyên. Hệ quả: không đổi gì.

**Đề xuất của leader (ĐỀ XUẤT, phiên 09/10 soạn nháp, chưa ai quyết):** (a): mặc định = `BUY_THRESHOLD` nhập từ `paper_trading`, thanh trượt vẫn chỉnh được.

**Trả lời nguyên văn (09/10/2026):** *"trước đó bạn có đề xuất bỏ ngưỡng thanh trượt. Tôi đã xem xét và đống ý rằng thanh trượt trên app không có tác dụng gì nhiều. Hãy giao việc phán quyết cho Agent, không phải cứ điểm cao là mua (đôi khi đạt đủ điểm chưa chắc đã đúng điểm vào lệnh) bạn hãy tư duy sâu hơn để giải quyết bài toán đó nhé."* — KHÔNG phải phương án (a) (b) (c) nào ở trên: người dùng chọn **bỏ hẳn thanh trượt**. Sau đó người dùng duyệt lộ trình: *"Duyệt cả lộ trình (Recommended)"* (gỡ thanh trượt ngay + ghi B6 · C7 vào lộ trình).

**Hệ quả / việc kế (BƯỚC 172):** gỡ thanh trượt, `NGUONG_MUA_MAC_DINH` và `KHOA_NGUONG_MUA` khỏi `app.py`; app NHẬP `paper_trading.BUY_THRESHOLD` và chỉ ĐỌC (topbar "Ngưỡng mua (đường ảo)", cảnh báo "thấp hơn ngưỡng mua", chân trang). Hành vi giữ bằng `BUY_THRESHOLD`; một chỗ phải sửa theo: bản cũ xét `score >= 60.0` TRƯỚC ngưỡng nên khi ngưỡng là 62, điểm 60–62 hiện "MUA 30%" kèm cảnh báo "thấp hơn ngưỡng mua" — nay `score < BUY_THRESHOLD` xét trước ("MUA THĂM DÒ" không còn tới được khi ngưỡng ≥ 60). Gác: `tests/test_no_fabricated_data.py::test_app_nguong_mua_chi_doc_tu_paper_trading`. Việc phán quyết vào lệnh giao cho agent: **B6** (kế hoạch vào lệnh CHỈ ĐỂ HIỆN) và **C7** (phương án vào lệnh chạy BÓNG) ở `docs/LO-TRINH.md`; bài này chỉ GHI lộ trình, B6 chưa dựng.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 172 chạy: `python -m pytest tests/test_no_fabricated_data.py -q -k nguong_mua` xanh; đột biến 16/16 đỏ (bộ đột biến ở thân PR); `grep -n "buy_threshold\|NGUONG_MUA_MAC_DINH\|KHOA_NGUONG_MUA\|st.slider" app.py` không ra dòng nào.
- BƯỚC 166 chạy lại: `grep -n "NGUONG_MUA_MAC_DINH" app.py` ra dòng 453 (`= 50.0`), 600 và 698 (nơi dùng); `grep -n "^BUY_THRESHOLD" paper_trading.py` ra dòng 77 (`= 62`).
- Chỉ GHI câu hỏi: không sửa `app.py`.

---

## Q13 — Lệnh tiến-về-trước mở trước ngày nhật ký "vì sao" bắt đầu có tính vào tiêu chí ra khỏi giai đoạn B ("100% lệnh đóng có bài học trong vòng 1 phiên") không?

**Trạng thái:** đã quyết

**Nguồn:** `docs/LO-TRINH.md:196 «100% lệnh đóng có bài học trong vòng 1 phiên»` · `docs/STATE.md:18744 «Vị thế đang mở từ trước (không có dòng nhật ký) không được ghi bù»` · `so_bai_hoc.py:535 «NGAY_NHAT_KY_BAT_DAU = "2026-09-28"»`

**Ảnh hưởng:** việc ĐO tiêu chí ra khỏi giai đoạn B và chuông `tools/chuong_bai_hoc.py`; không đổi lệnh ảo, ngưỡng hay cờ nào. Lệnh ảo mở trước 28/09/2026 không có dòng nhật ký nào (cả nửa VÀO lẫn nửa ĐÓNG), nên nếu tính chúng thì mẫu số của tiêu chí chứa những lệnh KHÔNG THỂ có bài học theo định nghĩa của sổ bài học, và chuông sẽ đỏ vĩnh viễn từ ngày đầu.

**Lựa chọn:**
- (a) KHÔNG tính: tiêu chí chỉ xét lệnh tiến-về-trước mở từ `NGAY_NHAT_KY_BAT_DAU` trở đi; nhóm mở trước được đếm riêng và in ra là "trước nhật ký — không tính". Hệ quả: chuông chỉ đỏ khi có việc phải làm thật; lệnh đóng trước nhật ký không bao giờ có bài học nên giai đoạn B không đòi chúng; chuông ĐANG chạy theo lựa chọn này cho tới khi người dùng quyết.
- (b) TÍNH, bằng cách điền bù nửa VÀO cho nhóm trước nhật ký. Hệ quả: lý do vào lệnh và cắt lỗ BAN ĐẦU phải ghi lúc vào (cắt lỗ của các lệnh ấy có thể đã bị nâng); dựng lại sau khi đã biết kết cục là nhìn trộm. Không khuyến nghị.
- (c) Giữ (a) cho tiêu chí, nhưng thêm vào app một bảng "bài học một phần" dựng từ bảng `trades` cho nhóm trước nhật ký (phần thị trường, chi phí; không có gap vì thiếu cắt lỗ ban đầu). Hệ quả: người dùng vẫn đọc được nhóm này; thêm mã và test, và vẫn không đổi tiêu chí.

**Đề xuất của leader (ĐỀ XUẤT, phiên BƯỚC 169 soạn nháp, chưa ai quyết):** (a). Lý do: nửa VÀO phải ghi lúc vào, và một chuông đỏ vĩnh viễn từ ngày đầu là chuông không ai đọc. Chuông đã chạy theo (a); đổi sang (c) là việc riêng, không chạm tiêu chí.

**Trả lời nguyên văn (09/10/2026):** *"đồng ý không tính"* — tức phương án (a).

**Hệ quả / việc kế (BƯỚC 172):** không đổi mã: chuông `chuong-bai-hoc.yml` (`tools/chuong_bai_hoc.py`) đã chạy đúng theo (a) từ BƯỚC 169 — chỉ xét lệnh tiến-về-trước mở từ `NGAY_NHAT_KY_BAT_DAU` trở đi, nhóm mở trước nhật ký đếm riêng và in là "trước nhật ký — không tính". Phương án (c) (bảng "bài học một phần" cho nhóm trước nhật ký) không được chọn; muốn thì là việc riêng, không chạm tiêu chí.

**Dữ kiện đã kiểm (09/10/2026):**
- BƯỚC 169 chạy: `git log -1 --format='%h %ad' --date=iso 60d6598` ra `60d6598 2026-09-28 09:47:17 +0700` (commit nối nhật ký vào sổ thật, BƯỚC 134); `grep -n "^## BƯỚC 138" docs/STATE.md` cho tiêu đề ghi lượt quét đầu tiên chạy mã ấy ngày 28/09/2026. Hằng số `NGAY_NHAT_KY_BAT_DAU` suy từ hai dòng đó.
- BƯỚC 169 chạy: `python -m pytest tests/test_chuong_bai_hoc.py -q` có ca dựng lại lỗi "đỏ vĩnh viễn" (lệnh trước nhật ký, không dòng nào) và đột biến bỏ phép loại nhóm ấy bị gác bắt.
- CHƯA đo trên sổ thật: đám mây không đọc được Sheets. Leader chạy `python tools/chuong_bai_hoc.py` với Sheets thật trước khi merge; số lệnh của nhóm "trước nhật ký" do lệnh ấy in ra, không chép vào tài liệu (`CLAUDE.md` cấm).

---

## Q14 — Lệnh ảo có sự kiện quyền rơi trong lúc giữ (HDB #122): chỉ đánh dấu, hay đánh dấu và loại khỏi điều kiện dừng?

**Trạng thái:** đã quyết

**Nguồn:** `docs/LO-TRINH.md:214 «Điều chỉnh giá theo sự kiện quyền»` · `su_kien_quyen.py:48 «NGUONG_LECH = 0.05»`

**Ảnh hưởng:** điều kiện dừng của cổng lệnh ảo (`paper_metrics.dieu_kien_dong_lai`) đo alpha khớp từng lệnh; sổ lưu giá CHƯA điều chỉnh lúc khớp, còn nguồn giá điều chỉnh LÙI sau một sự kiện quyền; lệnh nào có sự kiện rơi trong lúc giữ mang lãi/lỗ GIẢ, nên đưa nó vào mẫu là đưa một số đo sai vào phép đo quyết định đóng hay mở cổng.

**Lựa chọn:**
- (a) Chỉ đánh dấu, không đụng điều kiện dừng. Hệ quả: lệnh lỗ giả vẫn nằm trong mẫu; người xem thấy nhãn nhưng phép đo không đổi.
- (b) Đánh dấu và loại các lệnh `SU_KIEN_TRONG_LUC_GIU` khỏi điều kiện dừng. Hệ quả: mẫu sạch hơn nhưng đổi LUẬT ĐO (`N_TOI_THIEU` · `N_DAY_DU` đếm lệnh), phải qua sổ tay NotebookLM, và không được chọn sau khi đã nhìn số (bất biến 7).
- (c) Điều chỉnh giá sổ lùi theo hệ số f rồi giữ lệnh trong mẫu. Hệ quả: phải đoán f từ một nguồn giá đổi theo ngày, dễ sinh số đẹp giả.

**Đề xuất của leader (ĐỀ XUẤT, 10/10/2026, người dùng đã chọn):** (b), làm theo hai bước: BƯỚC 176 chỉ đánh dấu; loại khỏi điều kiện dừng là bước riêng.

**Trả lời nguyên văn (10/10/2026):** *"Đánh dấu + loại khỏi điều kiện dừng (Recommended)"* — tức phương án (b).

**Hệ quả / việc kế:** BƯỚC 176 làm phần ĐÁNH DẤU (`su_kien_quyen.py`, `tools/soi_su_kien_quyen.py`, khối "Soát sự kiện quyền" ở tab Lịch sử giao dịch). Phần LOẠI khỏi điều kiện dừng đã làm ở BƯỚC 182 (đổi luật đo, có hỏi NotebookLM): `paper_metrics.dieu_kien_dong_lai(trades, benchmark, loai_tru)` loại TRƯỚC `vs_benchmark` các lệnh tiến-về-trước đã đóng mang nhãn `SU_KIEN_TRONG_LUC_GIU`; tập loại do `nen_su_kien_quyen.tap_loai` tính, `run_daily` và `tools/canh_cong_c5.py` cùng gọi. `KHONG_KIEM_DUOC` · `LECH_KHAC` ở lại mẫu; ngưỡng không đổi; số lệnh bị loại in cạnh lý do. Chi tiết và giới hạn: `docs/STATE.md` BƯỚC 182.

**Dữ kiện đã kiểm (10/10/2026):**
- Leader đo ở máy, dữ liệu thật (10/10/2026): lệnh HDB #122 vào 28/09 giá 27.950, đóng 09/10 `STOP_LOSS` −23,18%; nguồn giá hôm nay cho giá mở ngày 28/09 ≈ 21.460. Quét 127 lệnh: 26 lệnh có |f − 1| > 5%, 2 lệnh có sự kiện giữa lúc vào và ra (HDB #122, BID #19), 2 lệnh lệch kiểu khác (SSI #100, VPB #110). Số này do leader đo, phiên đám mây KHÔNG đọc được sổ thật và không tái lập.
- BƯỚC 176 chạy: `python -m pytest tests/test_su_kien_quyen.py -q` có ca dựng lại hình dạng HDB (f_vào 1,3 · f_ra ≈ 0,98) và đột biến bốn phát đều đỏ (bộ đột biến ở `docs/STATE.md` BƯỚC 176).

---

## Đã quét và loại khỏi hàng đợi (08/10/2026)

Các câu dưới đây từng đứng ở "cần người quyết" hay "chờ người dùng" nhưng đã có quyết định hoặc tiền đề của chúng đã hết đúng. Không phải mục Q, không có gác riêng; nguồn để tra lại:

- Bật lại ba workflow: ĐÃ BẬT 28/09/2026 (`docs/HANDOFF.md`, dòng "bật lại ba workflow ✅ bật 28/09"; BƯỚC 138).
- Tab `nhat_ky` rỗng trên Google Sheet: người dùng quyết "ĐỂ YÊN" 28/09/2026 (`docs/HANDOFF.md`, khối cuối ngày 28/09; BƯỚC 136). Không có câu nguyên văn trong bản ghi nên không đưa vào Q dưới dạng `đã quyết`.
- Bước giá theo sàn: ĐÃ QUYẾT 29/09/2026, phương án A, ĐÃ SỬA (BƯỚC 143).
- Hướng chiến lược (A hay B): ĐÃ CHỌN 25/09/2026, không phải A (BƯỚC 122).
- Nâng stop trên nến chưa đóng: ĐÃ QUYẾT 25/09, ĐÃ LÀM 26/09 (BƯỚC 123).
- `pyarrow` 24 so với 25: người dùng chốt bỏ qua 18/09/2026.
- Biên `khai_ngay` ký `>=`: người dùng duyệt 07/10/2026 (BƯỚC 161).
- Rủi ro 1 của BƯỚC 162 (số mã đủ ở 252 phiên): tiền đề hết đúng từ BƯỚC 146; chỉ còn một ĐO độ phủ ký trước, không phải quyết định của người dùng.
- "Đã hỏi người dùng có ghi thành một dòng bảng lỗi không" (cuối BƯỚC 127): lỗi 106 đã vào `references/loi-da-mac.md`.
- Audit BƯỚC 121 còn phát hiện chưa vá (`docs/HANDOFF.md:577`, "14/19 đã vá"): việc sửa theo lộ trình, không có câu nào chờ người dùng; danh sách 5 phát hiện còn lại nằm trong báo cáo riêng tư nên phiên này không kiểm.
