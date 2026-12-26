# Lỗi quy trình đã mắc — thêm một dòng mỗi lần có lỗi mới

Đây là **bảng đếm**, không phải bài học đạo đức. Mỗi dòng phải trả lời
được: *máy chặn được không, và đã chặn chưa.*

Cột "bắt bởi" quan trọng ngang cột "lỗi": lỗi bắt được **bằng tình cờ**
là lỗi sẽ tái diễn.

> **Đọc bảng này thành SỐ:**
>
> ```bash
> ./.venv/Scripts/python.exe tools/doc_bang_loi.py
> ```
>
> Bảng không có cột **lớp** và cột **tuổi thọ** — chúng nằm ở
> `docs/loi-phan-lop.json`, tách ra vì sửa 34 dòng markdown là đúng loại
> thao tác đã sinh ra lỗi 1–3. Công cụ ghép hai bên rồi in ra: lớp nào
> còn sinh lỗi mới, một lỗi sống bao lâu trước khi bị bắt, và con số nào
> có lệnh đứng sau.
>
> **Số lỗi mỗi ngày KHÔNG phải thước** — nó tăng khi ta đào kỹ hơn. Đo
> 11/09/2026: bốn trên sáu lỗi tìm ra hôm ấy đã nằm sẵn từ 1 tới 16 ngày
> trước. Hai thước thật là **lớp nào đã im** và **tuổi thọ có ngắn lại
> không**.

---

## Rà phiên 07/09/2026 — 11 lỗi trong một phiên

| # | Lỗi | Bắt bởi | Máy chặn? | Đã chặn bằng |
|---|---|---|---|---|
| 1 | neo vá dùng `\n` trên file CRLF (×3) | chính script | ✅ | `va_an_toan.thay()` |
| 2 | neo vá dùng `\r\n` trên file LF | chính script | ✅ | `va_an_toan.thay()` |
| 3 | tiếng Việt trong `b"..."` → SyntaxError | Python | ✅ | `va_an_toan` (chế độ văn bản) |
| 4 | file mới ghi LF trong repo "CRLF" (×2) | trí nhớ | — | **luật đó SAI**, đã bác |
| 5 | hai heredoc một lệnh → áp nửa số thay đổi | tình cờ | ✅ | `cua_bash_an_toan` `hai-heredoc` |
| 6 | ước 40s, thật 167,7s (sai 4×, chiều nịnh) | tình cờ đi tính | ⚠️ một phần | Quy tắc số 2 |
| 7 | `pytest \| tail` chạy nền → ≥10 lượt hỏi "xong chưa" | tự nhận ra muộn | ✅ | `cua_bash_an_toan` `pytest-qua-ong` |
| 8 | sửa `CLAUDE.md` khi pytest đang chạy | trí nhớ | ⚠️ một phần | Bước 4, dòng cuối |
| 9 | không tìm lời giải sẵn có (lần 2/3 ngày) | đọc lại | ⚠️ một phần | Bước 1 |
| 10 | không biết dự án có skill tới giữa buổi | hệ thống tự hiện | ❌ | `tools/cua_mo_phien.py` **chưa bao giờ chạy** — xem lỗi 14 |
| 11 | dùng `-s` rồi tưởng lỗi mã hoá là lỗi sống | tự kiểm | ✅ | `cong-thuc-chay.md` |
| 12 | ghim `.venv/Scripts/python.exe` — đường Windows, CI là Linux | **CI**, sau 4 cổng xanh | ✅ | `test_script_chay_duoc_tren_windows` |
| 13 | kết luận từ lượt quét HẸP trong khi lượt quét RỘNG còn đang chạy | lượt rộng xong sau, nói ngược lại | ⚠️ một phần | `cong-thuc-chay.md` |
| 14 | **sáu cửa chưa bao giờ chạy** — phiên luôn mở ngoài repo | phép thử ở phiên sau | ⚠️ một phần | `~/.claude/rules/vibe-preview.md` |
| 15 | bật một cửa lên TOÀN CỤC mà chưa thử nó ngoài repo | **đục thử** ngay sau khi bật | ✅ | `test_hang_rao_tu_dong` (3 test hành vi) |
| 16 | chép một kết luận từ ghi chú rồi phát ra như phép đo của mình | **người dùng hỏi lại**, sau 3 ngày | ⚠️ một phần | Bước 1, điều 2 |
| 17 | luật đúng nhưng CẢ HAI lý do của nó chưa ai đo — 4 PR phải quay lại chờ người | **người dùng hỏi lại**, cùng ngày | ⚠️ một phần | Bước 1, điều 2 (lần 2 trong ngày) |
| 18 | dựng phép kiểm nhanh rồi nối bằng `\| tail` — mã thoát của ống là của `tail`, luôn 0 | cổng đầy đủ, lượt thứ ba | ✅ | `cua_bash_an_toan` `pytest-qua-ong` — **luật CÓ SẴN, cửa đang chết (lỗi 14)** |
| 19 | backtick trong `python -c "…"` — bash nuốt khối mã trước khi Python thấy | đọc lại file | ✅ | `cua_bash_an_toan` `backtick-trong-nhay-kep`. **Tên cũ backtick-trong-python-c, phạm vi cũ chỉ `python -c` — nới 14/09/2026 sau khi cùng cơ chế cắn lần thứ hai, xem lỗi 48** |
| 20 | một trường CÓ trong kết quả mà **không ai in ra** — test khoá nó có mặt trong dict vẫn xanh | chạy hết 157,7 phút rồi đọc log | ✅ | `tests/test_walkforward.py::test_bao_cao_OOS_in_DU_moi_truong_hop_dong_BAT_bao_cao` (luật mới) |
| 21 | tưởng một phép so 2×2 là 2×2, trong khi luật chọn tham số kéo theo một trục nữa | đọc bảng sau khi đã chạy xong | ❌ | — |
| 22 | kết luận "cửa chết" từ một phép thử dùng thao tác **HỎNG** — cửa chạy TRƯỚC thao tác nên không bao giờ được gọi | tự đo lại sau khi thêm nhật ký, **cùng ngày, sau 2 lần báo sai** | ⚠️ một phần | `tools/cua_doc_bat_buoc.py` ghi nhật ký mỗi lần chạy · `tests/test_cua_doc_bat_buoc.py` (4 test mới) |
| 23 | `cat > <file>` **đè mất một file test 40 phép kiểm đã có** — không kiểm file tồn tại chưa | đếm test: 834 thay vì 874. **Bốn cổng đều XANH** | ✅ | `cua_bash_an_toan` `heredoc-ghi-file-repo` (luật CÓ SẴN, cửa đang chết — lỗi 14) **+ từ 10/09/2026 `tools/kiem_so_test_khong_giam.py`, chạy trên CI nên KHÔNG phụ thuộc hook** |

| 24 | một câu ĐÚNG trong hợp đồng đã ký (*tập TÍN HIỆU* không đổi) được đọc thành một câu khác (*tập LỆNH* không đổi) — không điều kiện nào hỏi tập lệnh, nên nó không bao giờ được đo | tự đi đếm sau khi bảng đã đọc xong | ⚠️ một phần | chưa có luật; quy ước mới ở `docs/TIEU-CHI-DOC-TRUOC.md`: mọi câu *"X không đổi"* phải kèm lệnh kiểm X |

| 25 | một phép thử đo ĐÚNG MỘT cửa (`python --version` chỉ đi qua hook matcher `Bash`) được đọc thành phán quyết về **cả sáu** — câu "sáu cửa chết" chép lại ba ngày, trong khi bốn cửa vẫn chạy và có nhật ký | tự đo lại: một lượt Read sinh đúng **một** dòng nhật ký, đúng giây ấy | ✅ | `tools/kiem_cua_song.py` + dòng `CUA: n/m song` trong bản tin mở phiên |

| 26 | dựng một báo cáo BA trạng thái mà trạng thái *"chưa kiểm được"* **đánh mất tiền tố nhận dạng của chính nó**, nên dòng trạng thái biến mất khỏi bản tin — im đúng chỗ nó sinh ra để lên tiếng | CI đỏ trong khi **năm cổng tại máy đều xanh** (runner không có `~/.claude/settings.json`) | ✅ | `tests/test_cua_song.py::test_dong_CUA_van_CO_MAT_khi_KHONG_doc_duoc_settings` — mô phỏng môi trường CI, không phụ thuộc vào nó |

| 27 | **chép** một hook sang nơi đăng ký thứ hai mà không hỏi điều gì xảy ra khi **cả hai** nơi cùng nạp — hai ngày sau đo ra: mỗi hook chạy **HAI LẦN**, nhân đôi chính cái nhật ký đang dùng làm bằng chứng | phiên `claude -p` chạy với cwd đặt ở repo | ✅ | `tests/test_cua_song.py::test_settings_CUA_REPO_khong_duoc_dang_ky_hook_nao`; bản khai tách sang `docs/cua-du-an.json` |

| 28 | khẳng định *"PR này chưa chạm mã nguồn"* mà **không chạy `git diff --stat`** — nhánh tạo chồng lên nhánh khác nên mang theo commit lạ | cổng thứ năm: 916 so với 918 | ✅ | `tools/kiem_so_test_khong_giam.py` — số test là dấu vân tay của NỘI DUNG nhánh |

| 29 | một luật của cửa khai nguồn là *"quan sát về môi trường"* — không ngày, không lệnh — và lời khai ấy **sai**: lệnh nó cấm chạy trót lọt, mã thoát 0 | tự đo lại trên hai nhánh ném đi, sau 4 ngày | ✅ | `test_moi_luat_deu_khai_NGUON` gỡ cụm "môi trường" khỏi danh sách nguồn hợp lệ — câu về môi trường là PHÉP ĐO, phải có ngày |
| 30 | ba luật của cửa khớp **sự xuất hiện** của một chữ thay vì **vai trò** của nó; một luật tên là `…-file-repo` mà biểu thức **chưa bao giờ nhìn đường dẫn** | đếm được 8 chặn NHẦM / 3 chặn ĐÚNG trong hai ngày | ✅ | `cua_bash_an_toan.boc_va_tach()` + `DIEU_KIEN_THEM` + bảng TỐT/XẤU hai chiều |
| 31 | một phép kiểm đã ký **không thể đỏ**: nó so cache TRƯỚC với SAU khi kéo, mà phép hợp nhất giữ dòng cũ nên hai bên luôn bằng nhau | đo thẳng bản fetch thô trước khi hợp nhất | ⚠️ một phần | quy ước mới: mọi tiêu chí phải nói ra **đầu vào nào làm nó đỏ** |

| 32 | quy một đường dẫn về quy ước của HĐH **này** rồi hỏi `pathlib` của HĐH **kia** — `C:/Users/…` trên Linux không có `/` đầu nên bị đọc là TƯƠNG ĐỐI, và cửa chặn nhầm đúng cái mẫu nó vừa được sửa để tha | **CI đỏ ở lượt đầu, năm cổng tại máy đều xanh** | ✅ | `test_DUONG_TRONG_REPO_doc_giong_nhau_tren_MOI_he_dieu_hanh` — cấp cả bốn quy ước đường dẫn, không phụ thuộc nơi chạy |

| 33 | một con số về "34 kỳ BCTC" **không nói nó nói về BẢNG NÀO** — `balance`/`income` có 34 kỳ, `ratio` chỉ 2–4, và câu chữ không phân biệt (vế *"ratio là bảng agent đọc"* ở bản đầu **đã bị bác** — xem lỗi 36) | đếm lại khi điều kiện xem lại tưởng đã thoả, sau 16 ngày | ✅ | `tests/test_cache_bctc_du_ky.py` — mọi chỗ nhắc "34 kỳ" phải nói rõ bảng trong CÙNG mệnh đề |
| 34 | gác mới chỉ chạy trên dữ liệu SẠCH, nên **mọi đột biến NỚI LỎNG nó đều sống sót** — nới một phép kiểm ra thì nó vẫn xanh trên đầu vào sạch | đục thử: 3/6 sống, cả ba đều là phép nới | ✅ | `tests/test_bang_loi_do_duoc.py` — tách phép phán thành hàm thuần rồi thử bằng CẢ đầu vào phải-qua LẪN phải-chặn |

| 35 | dòng tự khai ở cuối bảng này được **cộng dồn** mỗi lần thêm một lỗi thay vì **đếm lại** — lệch +1 suốt ba ngày, qua hơn mười commit | `tools/doc_bang_loi.py` ngay lượt chạy đầu tiên | ✅ | `tools/doc_bang_loi.py`: nó đọc số viết bằng chữ tiếng Việt rồi đối chiếu với số đếm được, mã thoát 1 khi lệch |

| 36 | suy một ĐƯỜNG ĐỌC từ chỗ trùng TÊN BẢNG mà không đọc `source=` và `period=` — ba đường cùng nhắc `ratio` hoá ra khác nguồn, khác độ mịn, khác cả chỗ lấy; kết luận sai đã lên `main` | tự truy tiếp cùng ngày, khi đi đo việc treo | ✅ | `tests/test_cache_bctc_du_ky.py` đọc bằng **AST** rằng phép đo IC không đọc `ratio`, và hai đường kia dùng hai nguồn khác nhau |

| 37 | đọc **ngược quy ước trả về** của `dot_bien` (True = đột biến BỊ GIẾT) trong script gọi nó — báo *"0/10 đỏ"* cho một bộ thật ra **10/10 đỏ**, tức một gác tốt báo cáo thành gác vô dụng | chính con số 0/10 vô lý, cùng phiên | ✅ | `va_an_toan.dot_bien_bo()` giữ quy ước ở MỘT chỗ và trả **danh sách phát sống sót** — rỗng là lành, nên đọc ngược một danh sách khó hơn đọc ngược một `bool` |
| 38 | viết một phép kiểm dạng `assert "tên" not in <mã nguồn>` rồi **chính docstring giải thích vì sao không đọc tên ấy** làm nó đỏ — đúng cái bẫy `in` mà `CLAUDE.md` đã ghi thành mục riêng | lượt chạy đầu tiên của chính test ấy | ✅ **một hình dạng** | `tests/test_gac_van_ban_phai_khai.py` (12/09/2026) chặn **đúng một hình dạng cú pháp**: `<định danh> in <biến gán từ .read_text()>`, phải kèm `# van-ban-ok: <lý do>`. Mẫu dựng tay trong gác ấy chính là nguyên văn lỗi này. **Lớp thì CHƯA đóng** — cùng ngày, hai hiện thân khác lọt qua (`"x" in c` trong một phép duyệt danh sách chuỗi), xem lỗi 44 |

| 39 | ký một phép đo có **nhóm chứng** mà không kiểm nhóm chứng có tồn tại không — ĐO 5b khai xong mới lộ ra nhóm chứng **rỗng theo cấu tạo**: 53 file chưa bị chạm đều nằm NGOÀI rổ đo | chính dụng cụ tự dừng ở lượt chạy đầu | ⚠️ một phần | dụng cụ trả mã thoát 2 và nói *"một nhóm rỗng → KHÔNG đọc được"*; nhưng phép đếm cỡ nhóm phải chạy **trước khi ký**, và chưa có gác nào bắt điều đó |
| 40 | nêu một **"chỗ không khớp"** bằng trực giác số học thay vì bằng phép tính — *"9 lệnh khác thì kỳ vọng đã phải dịch nhiều hơn thế"* sai, 9/385 chỉ mang trọng số 2,3%; nó điều hướng tám ngày | bấm máy khi đi đo chính nó | ⚠️ một phần | quy tắc 2 áp cho **lập luận** chứ không riêng kết quả: một câu về độ lớn cũng là một con số, và cũng cần một lệnh |

| 41 | chạy một phép đo **88,8 phút** mà sổ đã có câu trả lời — ĐO 5 dựng lại BƯỚC 25 (04/09), bằng đúng phương pháp worktree BƯỚC 25 đã mô tả; và chính phiên 04/09 vừa đo ra 376/376 vừa viết câu hỏi *"vì sao 385 ≠ 376"* vào `HANDOFF` | NotebookLM, một câu hỏi | ⚠️ một phần | `docs/soat-notebooklm.json` + `tests/test_soat_notebooklm.py` buộc khai một lượt soát chéo cho mỗi phép đo; soát chéo là thứ tìm ra nó. **Thêm 14/09/2026:** `tests/test_do_phai_khai_da_tra.py` buộc mỗi mục `## ĐO n` khai đã tra BƯỚC nào. Vẫn `một phần` — nó kiểm lời khai CÓ MẶT, không kiểm lời khai ĐÚNG |
| 42 | bỏ qua một **chỉ dẫn thường trực** ghi ở BA nơi (`SKILL.md`, rules toàn cục, bộ nhớ phiên) suốt bốn phép đo liên tiếp — người dùng phải nhắc **hai lần** | người dùng | ✅ | `docs/soat-notebooklm.json` + `tests/test_soat_notebooklm.py` (gác của dòng 41): một chỉ dẫn không có cơ chế thì nó chỉ là một lời nhắc, và lời nhắc thì trôi |

| 43 | một **bảng kết cục đã ký KHÔNG phủ kín** không gian đầu vào, và mã đọc nó có một nhánh `else` **dồn im lặng** cả vùng hở vào một ô — 1.250/10.201 điểm lưới của ĐO 6 | tự rà lại dụng cụ của chính mình sau khi đã công bố | ✅ | `tools/do6_tach_chi_phi.py` trả trạng thái thứ năm `NGOAI_BANG`; `tests/test_do6_tach_chi_phi.py` rà **toàn lưới** và bắt mọi ô chỉ được nhận điểm mà mô tả của nó phủ |

| 44 | mắc **lỗi 38 thêm hai lần nữa trong cùng ngày**, ở hai hình dạng gác vừa dựng KHÔNG thấy — một lần vì docstring của dụng cụ, một lần vì banner in ra màn hình, cả hai cùng nói *"KHÔNG đọc `paper_trades.db`"* | chính phép kiểm ấy đỏ oan, hai lượt liền | ⚠️ một phần | bỏ hẳn lối quét chuỗi, kiểm **cơ chế**: dụng cụ phải gọi `tempfile.gettempdir()` và đi qua `keo_so_co_thu_lai`. Lớp *đọc sự xuất hiện thay vì vai trò* vẫn CHƯA có gác chung, và có lẽ không có |

| 45 | **tài liệu của dự án dạy những lệnh mà chính cửa gác Bash của dự án chặn** — 30 dòng, 13 trong số đó là chỉ dẫn sống. Nặng nhất: luật `python-he-thong` tự khai nguồn là *"chép từ `docs/HANDOFF.md` mục 1"*, mà mục ấy vi phạm đúng luật đó **ba lần** | đem chính `kiem()` của cửa Bash chạy lên các khối lệnh trong tài liệu | ✅ | `tools/soat_lenh_tai_lieu.py` + `tests/test_lenh_trong_tai_lieu.py` — gọi thẳng `cua_bash_an_toan.kiem()`, không chép luật sang, nên luật đổi thì phép soát đổi theo |
| 46 | cổng thứ **năm** ra đời 10/09/2026 và bốn ngày sau tài liệu vẫn nói **bốn** — ở bốn chỗ, trong đó có *điều kiện tự merge* của chính `SKILL.md` Bước 5. Tên `kiem_so_test_khong_giam` xuất hiện **0 lần** trong bốn tài liệu chỉ dẫn | NotebookLM trả lời *"có bốn cổng"* — nó đọc đúng tài liệu, và **câu trả lời sai của nó chính là phát hiện** | ✅ | `tests/test_bo_cong_khop_CI.py` suy danh sách cổng từ `.github/workflows/kiem-dinh.yml` — thứ thật sự chạy — rồi bắt mọi khối lệnh đặt tên ≥2 cổng phải đặt tên đủ |

| 47 | **trích con số của chính mình rộng hơn thứ nó chứng minh**: dòng *"bắt CÙNG PHIÊN 31/45"* được tôi dùng trong báo cáo cuối ngày như một thước sức khoẻ quy trình — trong khi **15/31** dòng ấy có nguồn `suy-tu-bang`, mà chính từ vựng của file khai nó *"KHÔNG phải phép đo"* | đi soát chính cái thước, sau khi đã trích nó ba ngày | ✅ **nguồn đã bị gỡ** | `tools/doc_bang_loi.py` thôi in một con số gộp; `tach_cung_phien()` tách CÓ-bằng-chứng khỏi GIẢ-ĐỊNH, danh sách lấy từ `docs/loi-phan-lop.json` khoá `_khong_phai_bang_chung`. **Không** chặn được việc trích sai một con số khác — nó chỉ gỡ mất con số gây hiểu nhầm |

| 48 | **một luật khai phạm vi HẸP HƠN cơ chế nó canh**: luật backtick-trong-python-c chỉ canh `python -c`, trong khi bash nội suy backtick trong nháy kép của **mọi** lệnh. Cùng cơ chế cắn lần thứ hai ở `--ly-do "…`nguoi-thay`…"` của một công cụ khác hẳn | chính bash: `nguoi-thay: command not found` | ✅ | luật nới thành `backtick-trong-nhay-kep`, mẫu `"[^"]*` + backtick. Đo trước khi nới: **0/69** dòng lệnh trong tài liệu repo bị bắt nhầm |

| 49 | **đo đúng phép, sai QUẦN THỂ**: trước khi nới luật backtick tôi đo tỷ lệ bắt nhầm trên **69 dòng lệnh trong tài liệu** và ra 0, rồi đọc con số ấy thành *"nới là an toàn"*. Quần thể đáng đo là **hình dạng tôi thật sự gõ**, mà hình dạng gõ nhiều nhất cả ngày là Python trong heredoc — và luật vừa nới chặn ngay lệnh kế tiếp | chính cái luật vừa nới, ở lệnh kế tiếp | ✅ **một hình dạng** | phạm vi thứ tư `DOC_GIU_NHAY` + `boc_than_heredoc()`: bóc thân heredoc, giữ nội dung nháy. Ba mẫu bắt-nhầm đo được nay nằm trong `TOT` của `tests/test_cua_quy_trinh.py`. **Không** đóng được lớp *chọn sai quần thể* — đó là một hình dạng suy nghĩ |

| 50 | **máy tách coi dấu `&` của một CHUYỂN HƯỚNG là dấu ngăn lệnh**: `pytest … 2>&1 \| tail` bị cắt thành `pytest … 2>` và `1 \| tail`, nên cái ống rơi sang đoạn không còn chữ `pytest` nào. Luật `pytest-qua-ong` **mù với hình dạng phổ biến nhất** của thứ nó sinh ra để bắt — tôi gõ đúng hình dạng ấy nhiều lần trong một ngày mà không lần nào bị chặn | rà soát cả 8 luật bằng hình dạng dựng tay | ✅ | `_la_chuyen_huong()`: `&` chỉ là dấu ngăn khi nó không thuộc `2>&1` · `>&2` · `<&0` · `&>f`. Máy tách là nền dùng chung của **năm** luật |
| 51 | **rà soát cả 8 luật: 13/14 hình dạng LỌT.** Ba luật khai hẹp hơn cơ chế chúng nêu — `sed -i` bỏ sót dạng dài `--in-place`, `python-he-thong` bỏ sót `python3.11` và `py`, `pytest-qua-ong` bỏ sót mọi lệnh có `2>&1`. Lỗi 48 trông như vấn đề của **một** luật; đếm cả tám thì nó là vấn đề của **hệ** | đo, sau khi lỗi 48 để ngỏ đúng câu hỏi này | ⚠️ **4/13** | nới ba luật, mỗi phép nới đo bắt nhầm trước trên 20 lệnh `TOT` + 69 dòng lệnh tài liệu, cả ba ra **0**. Còn **9 hình dạng chưa đóng**, kể tên trong `docs/STATE.md` BƯỚC 65. **NHÓM 1 ĐÃ ĐÓNG 17/09/2026** bằng ba luật MỚI — `ghi-de-file-nguon` · `ghi-de-db` · `va-tai-cho-khac-sed`; đo trước khi bật trên 23 mẫu `TOT` + 73 dòng lệnh tài liệu, **0 bắt nhầm**. Còn để ngỏ: `cp`/`mv` có đích là file nguồn (biểu thức chuỗi không biết đích có tồn tại không), `git push` trần trên `main` (trạng thái LÚC CHẠY), và `mv x.db /tmp` (**cố ý** không chặn). `docs/STATE.md` BƯỚC 92 |

| 52 | **bảng kết cục đã ký CHỒNG ĐIỀU KIỆN**: ô 2 (`\|A−B\| > ngưỡng` và `D > 100%`) và ô 4 (`B > A` khi `D > 100%`) cùng khớp, và dụng cụ đọc theo `elif` — tức **thứ tự viết** quyết định cách đọc. Nó in ra một kết luận ở đúng tình huống bảng bảo *đừng nhận một kết luận* | đọc lại bảng đã ký sau khi thấy dụng cụ in một ô | ✅ | `doc_ket_cuc()` in **MỌI** ô khớp, nói ra khi có xung đột, và theo ô **thận trọng hơn** |
| 53 | **thiết kế một phép đo mà không tra xem dự án ĐÃ ĐO chưa** — đúng lỗi 41, lần thứ hai. `docs/STATE.md` BƯỚC 8 đã định lượng méo mó đòn bẩy từ 31/08/2026 (606/820 lệnh đòi vốn tài khoản không có), và tôi không biết cho tới khi NotebookLM chỉ ra | NotebookLM, **sau** khi phép đo đã chạy xong | ⚠️ một phần | ĐO 8 hoá ra **KHÔNG trùng** BƯỚC 8 — nhưng nó thoát **vì may**, không vì đã tra. Ứng viên ấy **ĐÃ DỰNG 14/09/2026**: `tests/test_do_phai_khai_da_tra.py` — mỗi mục `## ĐO n` phải mang `**Đã tra trùng:** BƯỚC n — …` hoặc `**Không khai được là đã tra vì:** …`, và mọi số hiệu BƯỚC khai ra phải CÓ THẬT trong `docs/STATE.md`. Không lên `✅` vì nó **không biết lời khai có đúng không** — nó chặn đúng một thứ: một phép đo đã ký mà không ai nói được đã tra hay chưa |

| 54 | **phép nới sáng nay bắt nhầm ngay chiều nay, và bắt nhầm ở chính TÊN của nó**: sau khi lớp phủ định của `pytest-qua-ong` được nới ra để span qua `2>&1`, một lệnh `--thu-luat pytest-qua-ong … 2>&1 \| tail` bị chặn — chữ `pytest` nằm trong một **định danh có gạch nối**, không phải một lệnh pytest | **chính cửa**, khi tôi gõ lệnh dùng dụng cụ vừa dựng | ✅ | `\bpytest\b(?!-)`. `\b` đã chặn `pytest_cache` (gạch dưới là ký tự từ) nhưng không chặn gạch nối. Đo bằng **nhật ký cửa** — quần thể thật, không phải proxy |

| 55 | **một test LÀM BẨN quần thể đo**: `tests/test_cua_quy_trinh.py` chạy cửa Bash như tiến trình con với payload `git push origin main`, không cách ly TEMP — nên mỗi lượt `pytest` toàn bộ lại ghi một dòng XẤU vào nhật ký thật. Đo được **11 dòng**, không dòng nào do người gõ. Cùng hình dạng lỗi 49 ở **chiều ngược lại**: không phải đo sai quần thể, mà là làm bẩn quần thể | đọc bản in của nhật ký và thấy 11 lượt chặn tôi không hề nhớ | ✅ | phép kiểm AST trong `tests/test_nhat_ky_cua_bash.py`: mọi `subprocess.run` nhắc tới cửa Bash phải truyền `env=`. Đọc bằng AST vì tên file ấy nằm đầy trong chú thích (lỗi 38) |
| 56 | **để escape xuyên qua heredoc làm hỏng file — BỐN LẦN trong một ngày**. `\n` viết trong thân heredoc thành xuống dòng thật, cắt đôi một chuỗi Python. Skill cấm điều này bằng một câu (*"vá lớn thì viết một file `.py` rồi chạy, không bao giờ qua escape lồng trong heredoc"*) và tôi vẫn quay lại đường ấy mỗi khi phép vá **trông nhỏ** | chính Python: `SyntaxError: unterminated f-string` | ✅ | **ĐÃ DỰNG 17/09/2026, sau lần thứ NĂM.** Không dựng lại ứng viên đã rút — dựng một luật KHÁC, đứng trên một cơ chế **đo được**: một dấu chéo ĐƠN sống sót đúng qua heredoc (`'a\nb'` → len 3), hai dấu chéo thì **bị thu về một** (`'a\\nb'` → len 3, đáng lẽ 4). Nên luật chặn **dấu chéo nhân đôi trong thân một heredoc nạp Python**, không chặn `\n` và không chặn mọi heredoc Python. Luật `heredoc-python-co-escape` của `tools/cua_bash_an_toan.py`; đo trước khi bật: 0 bắt nhầm trên 32 mẫu TỐT và 534 khối lệnh tài liệu. Xem dòng 58 — điều kiện nó đặt ra đã được thoả |

| 57 | **`docs/HANDOFF.md` — file đứng ĐẦU thứ tự ưu tiên — mang HAI khẳng định trạng thái đã hết hạn.** (a) *"dự án hiện không có kết quả nào loại được số 0"*: viết 05/09, bị bác 09/09, và **phép sửa ĐÃ ĐƯỢC VIẾT — vào `docs/STATE.md`, file THẤP HƠN một bậc**, nên người đọc đúng luật `HANDOFF`→`STATE`→`CLAUDE.md` dừng ở câu sai. (b) mục *"cần người quyết"* về `do_tre_khop` viết **08:59** ngày 10/09; việc xong **14:41** và **17:22** cùng ngày, cùng một PR — dòng ấy sống hơn việc của nó 5 giờ 42 phút rồi đứng thêm bốn ngày. Cả hai giấu một kết quả **XẤU**, tức nghiêng về phía *chưa kết luận được gì* | đọc lại `HANDOFF` ở Bước 0 phiên 14/09, rồi `git blame` | ⚠️ | chưa, và **đã đo để quyết**: quét 53 dòng mang 🔴/⚠️/❌ trong 10 tài liệu → 16 khối có câu đọc được ngay trên → **1 ca**. Một ca là một lần DỌN, không phải một cái GÁC. Lượt quét bản 1 ra 0 ca và nó SAI — nó so từng dòng, mà tài liệu ngắt dòng ở cột ~76 nên câu ở `HANDOFF` vắt qua hai dòng |

| 58 | **một ứng viên gác đứng trên một cơ chế KHÔNG CÓ THẬT — và tôi đã kịp viết vào bảng này rằng nó đo được.** Dòng 56 khai *"nay đã có nhật ký cửa để đo"* tỷ lệ bắt nhầm. Đo thật thì ba tầng đều hỏng. (a) **Quần thể**: nhật ký bắt đầu **12:40:33** ngày 14/09, tức SAU một phần các ca lỗi 56; trong đó có **5 lượt** heredoc đưa vào python, **5/5 có trích dẫn**, không ca hỏng nào có mặt. (b) **Điều kiện thứ hai của ứng viên** (*"ghi vào file repo"*) đòi trạng thái LÚC CHẠY: trong 5 ca có một ca ghi qua `cb.duong_nhat_ky()` (TEMP) và một ca ghi qua `va_an_toan` vào `tests/`, cửa chỉ thấy văn bản nên không tách được — cùng lớp với `git push` trần ở bảng chín dòng chưa đóng. (c) **Cơ chế bị BÁC**: giả thuyết thay thế hay nhất — *heredoc KHÔNG trích dẫn thì shell ăn mất escape* — sai. Hai lượt khác nhau đúng dấu trích dẫn cùng in ra HAI DÒNG. Kèm theo, lời khai của `kiem_cu_phap_311.doan_nhung()` rộng hơn cơ chế ở đúng chỗ ấy; đã thu về, hành vi không đổi | chính lượt đo, khi đếm QUẦN THỂ trước khi tính tỷ lệ | ⚠️ | **rút ứng viên.** Không phải *chưa dựng* mà là *không dựng*: một cái gác canh một cơ chế đã bị bác là `gac-hong` viết sẵn. Muốn dựng lại thì phải bắt đầu từ việc dựng lại được nguyên văn một ca lỗi 56 — thứ chưa ai làm |

| 59 | **cột *máy chặn?* lạc hậu đúng ở dòng đã sinh ra cái gác** — và tôi suýt công bố một con số tính từ nó. `tests/test_do_phai_khai_da_tra.py` dựng 14/09 chính từ dòng 41 và 53; tới lúc đọc lại, dòng 53 vẫn ghi `❌` và gọi nó là *ứng viên*, dòng 41 không nhắc, và chuỗi `do_phai_khai_da_tra` xuất hiện **0 lần** trong cả bảng. Cùng hình dạng lỗi 46 (cổng thứ năm ra đời, bốn tài liệu vẫn nói *bốn*), lần này ở chính cái bảng đếm gác | `cheo_lop_may_chan()` — bảng chéo LỚP × MÁY CHẶN, ngay lượt đọc nghiêm túc đầu tiên, đúng như `tools/doc_bang_loi.py` từng bắt lỗi 35 ở lượt đầu của nó | ⚠️ | chưa. Con số `ky-luat 1/6` **sống sót** phép kiểm này (53 đi từ `❌` sang `⚠️`, không sang `✅`), nên kết luận không đổi — nhưng nó sống sót vì may, không vì có gì canh. Ứng viên ấy **ĐÃ ĐO 15/09/2026 và BỊ RÚT**: luật *"mọi tên gác trong `tests/` phải có mặt trong bảng"* bắt nhầm hàng loạt (phần lớn test sinh ra để PHỦ, không vì đã có lỗi), và bản hẹp hơn — *file khai "lỗi N" thì dòng N phải nhắc tên file* — ra **16/20 bắt nhầm**, vì một docstring nhắc "lỗi N" ở HAI vai trò: *sinh ra từ* và *áp bài học*. Thay bằng một luật hẹp hơn hẳn và đã đo 0/33 bắt nhầm: `tests/test_dau_tick_phai_co_dia_chi.py` — mỗi dấu ✅ phải TRỎ TỚI một thứ có thật. Nó **không** biết gác ấy bắt được không; nó chỉ làm một lời hứa không có địa chỉ thôi im lặng |

| 60 | **bản khai GIỚI HẠN của một dụng cụ chỉ ghi giới hạn ĐÃ BIẾT, và cái chưa ai đo thì lớn hơn.** `docs/soat-notebooklm.json` khai đúng một điều: *"nó chỉ thấy TÀI LIỆU, không thấy MÃ"*. Đo 14/09: nguồn `docs/STATE.md` của sổ tay dừng ở **BƯỚC 41** trong khi repo đã tới **73** — **32 mục, 30% số ký tự** nằm ngoài tầm nhìn, suốt **sáu ngày**. Ba lượt soát ĐO 5/6/8 đều chạy trên bản thiếu ấy. Chúng không sai (câu trả lời trỏ vào BƯỚC 8 và 25, nằm trong phần thấy được) nhưng **không thể** bắt một phép đo trùng BƯỚC 42-69 — đúng việc chúng sinh ra để làm. Gác `test_SO_nay_phai_ghi_GIOI_HAN_cua_cong_cu` vẫn xanh, vì nó đòi khai *một* giới hạn chứ không đòi khai *đủ* | người dùng hỏi *"hôm nay bạn dùng NotebookLM đúng 1 lần, tại sao ít vậy"* — và câu hỏi ấy có đáy thứ hai | ⚠️ | nguồn chuyển sang URL thô nhánh `main` nên tự lấy bản đã merge; sổ khai thêm `_gioi_han_NGUON_LA_BAN_CHUP`; gác đòi khai cả giới hạn ấy. **Chưa** đóng phần gốc: không gì buộc đo ĐỘ TƯƠI của nguồn trước mỗi lượt soát — luật viết ra là *hỏi sổ tay mục BƯỚC lớn nhất rồi đối chiếu `grep -c`*, và một luật thì trôi |

| 61 | **năm máy đo trong hai ngày, mỗi cái HẸP HƠN thứ nó đo — và mỗi cái đều in ra một con số nghe hợp lý.** (a) quét câu song đôi so TỪNG DÒNG, mà tài liệu ngắt ở cột ~76 → **0 ca**, thật là 1. (b) quét quần thể heredoc đòi `-` đứng liền `<<`, thực tế có `> log 2>&1` chen giữa → **0 ca**, thật là 5. (c) phép đục thử của gác index không đi qua `bi_che()` nên phát thứ năm **sống sót giả**. (d) quét liên kết test↔bảng đọc *"lỗi N"* mà không tách **sinh ra từ** khỏi **áp bài học** → **16/20 bắt nhầm**. (e) quét địa chỉ dấu ✅ chỉ nhận đường dẫn đầy đủ → **15/33** sai, 12 trong số đó có địa chỉ thật. Cùng hình dạng lỗi 30/35/36/38 và 48, lần này ở **MÁY ĐO** chứ không ở GÁC — và một máy đo sai thì không đỏ, nó chỉ ra một con số | bốn lần do **in dữ liệu thô bên dưới con số**, một lần do **có một ca thật đã biết trước** | ⚠️ | không gác được: một máy đo mới thì chưa có quần thể nào để đo độ mù của chính nó. Thay bằng điều bắt buộc **số 4** ở `SKILL.md` Bước 3 — in dữ liệu thô dưới mọi con số, và bắt máy đo đi qua ít nhất một ca THẬT đã biết trước khi tin nó |

| 62 | **tôi khai một công cụ MẠNH ở đâu mà chưa đo bao giờ — rồi commit lời khai ấy.** `docs/STATE.md` BƯỚC 74 (14/09) viết: *tài liệu mâu thuẫn tài liệu là "sân mạnh nhất" của NotebookLM*, dựa trên đúng **một** ca thành công (lỗi 46). Đo 15/09 trên chính lớp ấy: **0 phát hiện thật / 4 lượt nêu** qua hai phiên — lượt 14/09 (nguồn cũ, không chỉ dẫn) nêu 2 và **2/2 bắt nhầm**, đều là trích dẫn trong khối 🔴; lượt 15/09 (nguồn `main` tươi, kèm chỉ dẫn *bỏ qua khối đánh dấu*) nêu **0** và **bỏ lọt cả hai** mâu thuẫn thật mà tôi tìm bằng tay trong mười phút. Chỉ dẫn của tôi đổi một bài toán bắt-nhầm thành một bài toán bỏ-lọt | chạy đúng lớp ấy hai lần rồi đếm, sau khi đã trích lời khai ấy một ngày | ⚠️ | sổ khai thêm `_gioi_han_QUY_UOC_DANH_DAU` — quy ước *giữ câu cũ kèm dấu* của dự án và cách đọc của công cụ **xung đột về cấu trúc**, nên mọi phép sửa đúng quy ước lại thành một mồi bắt nhầm. Luật: mỗi *mâu thuẫn* nó nêu phải kiểm bằng `grep -n` + đọc bối cảnh trước. **Không rút công cụ** — n vẫn nhỏ (2 mâu thuẫn, 2 cách hỏi) và lỗi 46 là ca ngược |

| 63 | **đưa một lý do THỰC NGHIỆM ở chỗ có sẵn một lý do CẤU TRÚC — và lý do yếu ấy sống 17 ngày.** `docs/STATE.md` BƯỚC 8 (29/08) ghi `tv_recommendation` vi phạm bất biến 2 (`STRONG_BUY`→`NEUTRAL`, điểm B **75 → 67**, tức 8 điểm trên thang có ngưỡng 62) rồi kết: *"hiện vô hại vì bonus không đổi quyết định mã nào"*. Đó là **n=1**: đúng hôm ấy, có thể sai ngày mai — nên nó mời người sau đi đo tính tái lập, một phép đo không thể đổi con số nào. Đọc AST 15/09 cho câu mạnh hơn hẳn: **đường giao dịch không THỂ chạm tới TradingView thật** — `paper_runner._analyze` và `backtest/engine.py` đều ghim cứng `"NEUTRAL"`, và `collect_and_handoff()` chỉ được gọi từ `master_agent.run_full_analysis`. `tv_bonus` bằng 0 cho MỌI lệnh trong sổ | đi tra đường gọi trước khi thiết kế phép đo — đúng gác của lỗi 41/53 | ✅ | `tests/test_duong_giao_dich_khong_doc_tradingview.py`: bốn module sinh lệnh không được gọi `collect_and_handoff()`, và mọi lần truyền `tv_recommendation` phải là HẰNG SỐ. Đục thử 5/5 đỏ, phát đầu dựng lại nguyên văn mối nguy. Nó bắt **0 ca hôm nay** — thứ nó canh là một thay đổi nghe rất hợp lý: *"dùng TradingView thật trong lượt quét đi"* |

| 64 | **một ô giao diện hứa một VÙNG rồi in ra một ĐIỂM — và điểm ấy là dữ liệu thô.** `app.py` ghi *"Vùng giá mua đề xuất"* rồi in `latest_close_fmt`, tức **giá đóng cửa phiên gần nhất**, không qua một phép tính nào. Sinh **18/08/2026**, sống **28 ngày** — dài nhất bảng này. Chỗ trớ trêu: ngày **21/08**, ba ngày sau khi nó ra đời, dự án gỡ **hai ô khác** (`Pha C — Wyckoff Spring`, `Fundamental Agent · BCTC Q2`) vì đúng lý do *"hứa một thành phần không tồn tại"* — lượt dọn ấy sửa hai ca và **không quét cả lớp**, đúng thứ `docs/HANDOFF.md` ràng buộc 5 cấm | **người dùng gửi ảnh chụp màn hình** | ⚠️ một phần | ô ấy nay lấy số từ `muc_fibonacci.doc_muc()` — một vùng thật, hoặc một dấu gạch kèm lý do. `tests/test_muc_fibonacci.py::test_O_VUNG_MUA_tren_APP_khong_duoc_quay_ve_GIA_DONG_CUA` chặn đúng ca này quay lại, và **chỉ ca này**: câu *"nhãn nào hứa quá"* nói chung không đọc được từ văn bản. Lớp vẫn hở |

**Một trăm mười hai trên hai trăm lẻ một máy chặn được.** Con số ấy do
`tools/doc_bang_loi.py` đếm và đối chiếu; phần còn lại là kỷ luật đọc và kỷ
luật số, nằm ở Quy tắc số 2, Bước 1, Bước 3 điều 4, Bước 4 và
`references/cong-thuc-chay.md` — đọc danh sách bằng lệnh ấy, đừng đếm ở đây
(lỗi 172). Lỗi 4 không phải lỗi thao tác mà là một LUẬT SAI (mục dưới).

### Lỗi 23 — đè mất 40 phép kiểm, và BỐN CỔNG ĐỀU XANH

Ngày 09/09/2026, viết test cho ĐO 2:

```bash
# lenh-xau-ok: nguyên văn lệnh đã xoá 40 phép kiểm ngày 09/09/2026
cat > tests/test_do_tre_khop.py <<'PYEOF'
```

File ấy **đã tồn tại** với 40 phép kiểm — bộ gác của `do_tre_khop.py`, công
cụ đo độ trễ khớp lệnh. Tôi không kiểm nó có sẵn hay chưa. Cả 40 biến mất.

**Luật máy chặn việc này ĐÃ CÓ SẴN, và nó khớp chính xác.** Chạy
`cua_bash_an_toan.kiem()` trên đúng lệnh đó:

```
[('heredoc-ghi-file-repo', 'Ghi đè file nguồn bằng heredoc... Cách đúng:
  dùng tool Write/Edit, hoặc `tools/va_an_toan.thay()`.')]
```

Cửa không nổ vì `tools/cua_bash_an_toan.py` chỉ đăng ký ở
`.claude/settings.json` **của repo** — tuyến chưa bao giờ chạy. Đây là **lần
thứ hai** lỗi 14 sinh ra một lỗi thật qua một luật đã tồn tại, sau lỗi 18.

#### Chỗ đáng sợ hơn: KHÔNG cổng nào bắt được

| cổng | vì sao mù |
|---|---|
| `pytest tests/` | 834 test **passed** — ít test hơn vẫn là xanh |
| `chan_bia --quet-repo` | quét mẫu bịa số, không đếm test |
| `kiem_cu_phap_311` | file vẫn nạp được bằng 3.11 |
| `kiem_test_chay_rieng` | file vẫn xanh khi chạy một mình |

Và CI cũng vậy — nó chạy đúng bốn cổng ấy. *(Đúng vào 09/09/2026. Từ
10/09 CI chạy **năm** — cổng thứ năm sinh ra chính từ sự cố này.)*

**Thứ duy nhất bắt được là một con số:** 834, trong khi tôi vừa thêm 9 test
vào một bộ 865. Nếu tôi không nhìn tổng số, PR đã merge với 40 phép kiểm bị
xoá lặng lẽ, và mọi cổng vẫn xanh.

#### Hai câu rút ra

1. **`cat > file` là một thao tác PHÁ HUỶ.** Dùng tool Write/Edit — chúng
   từ chối ghi đè một file chưa đọc. Muốn dùng shell thì kiểm tồn tại
   trước, và đó chính là thứ luật `heredoc-ghi-file-repo` cưỡng chế.
2. **Bốn cổng không đo được thứ bị MẤT.** Chúng kiểm những gì có mặt: mã
   nạp được, test xanh, không mẫu bịa số. Không cổng nào so với lần trước,
   nên mọi kiểu xoá — test, gác, một nhánh trong hàm — đều đi qua im lặng.
   Đó là một lỗ hổng của bộ cổng, không phải của lần này.

### Lỗi 22 — một phép thử dùng thao tác HỎNG không kiểm được cái gì cả

Ngày 09/09/2026 tôi kết luận **hai lần**, và nói với người dùng cả hai
lần, rằng `tools/cua_doc_bat_buoc.py` không cưỡng chế được. Bằng chứng:
gọi `Edit` lên một file được bảo vệ, và nó **không bị chặn**.

Cả hai lần phép thử ấy dùng một `old_string` **không tồn tại trong file**.
Thao tác hỏng ở khâu kiểm tra, và một hook chạy TRƯỚC thao tác thì không
bao giờ được gọi. Phép thử không đo cái nó tưởng nó đo — nó đo rằng một
`Edit` hỏng thì hỏng.

Làm lại bằng một `Edit` **hợp lệ**: cửa nổ, ghi `CHO-QUA-da-doc-du`, cho
qua vì phiên ấy đã đọc đủ hai tài liệu. **Cửa vẫn luôn hoạt động.**

Ba thứ rút ra, và cái thứ ba mới là cái đắt:

1. **Phép thử một cái cửa phải dùng thao tác HỢP LỆ.** Thao tác hỏng dừng
   ở một tầng trước cửa.
2. **"Không thấy nó chặn" ≠ "nó không chặn".** Còn một khả năng thứ ba
   luôn có mặt: nó chưa bao giờ được hỏi.
3. **Cửa im lặng ở nhánh nhường đường là thứ làm phép thử sai kéo dài
   được.** Ba khả năng — không chạy · chạy rồi nhường đường · chạy rồi mã
   thoát bị bỏ qua — trông giống hệt nhau từ bên ngoài. Nay cửa ghi một
   dòng **mỗi lần được gọi**, kể cả khi nhường đường, nên câu hỏi "cửa có
   chạy không" thành một phép đọc file.

Cùng họ với lỗi 15 và 20: thứ hỏng không phải logic, mà là **việc không
quan sát được logic ấy có chạy hay không**.

### Lỗi 21 — một luật chọn tham số cũng là một cái trục

`docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 1 dựng một bảng 2×2: hai công tắc
`MO_PHONG_TRUOT_GIA` nhân hai chế độ mô phỏng, `stride` và `min_history`
ghim nguyên mặc định. Trông như đã ghim hết.

Chạy xong mới thấy **ngưỡng mua không được ghim** — nó do chính lượt chạy
chọn trên in-sample theo luật đã khai trước (≥30 lệnh, rồi kỳ vọng cao
nhất). Luật ấy ra **62 cho chế độ theo mã, 50 cho chế độ theo ngày**. Nên
hai dòng khác chế độ cũng khác ngưỡng, và một nửa số phép so trong bảng
không quy được cho vế nào.

**"Được chọn tự động theo luật khai trước" KHÔNG đồng nghĩa với "được
ghim".** Một luật chọn tham số là một cái trục nữa, và nó ẩn kỹ hơn một
tham số gõ tay vì nó *trông* như kỷ luật.

Cùng hình dạng với vấn đề `stride` ở ĐO 2 — nơi một tham số kéo theo hai
hệ quả — nhưng ở đây nó không nằm trong mã, nó nằm trong **quy trình**.
Trước khi chạy một phép so, liệt kê mọi thứ đổi giữa hai nhánh, kể cả thứ
do máy tự chọn.

### Lỗi 20 — một trường trong dict mà không ai in ra

`docs/TIEU-CHI-DOC-TRUOC.md` bắt báo cáo kèm `alpha_so_lenh`.
`walkforward.py` có trường ấy trong kết quả từ đầu, và
`tests/test_walkforward.py` đã có một test khoá việc nó **CÓ MẶT trong
dict**. Test xanh. Trường vẫn không bao giờ được in.

Phải chạy hết bốn lượt — 157,7 phút — rồi đọc log mới thấy thiếu.

**Một trường nằm trong kết quả mà không đi ra tới người đọc thì với người
đọc nó không tồn tại.** Khoá một đầu là chưa đủ: phải khoá cả "có trong
kết quả" lẫn "có trong báo cáo".

Và gác cho đầu thứ hai phải kiểm **giá trị**, không kiểm nhãn — nhãn còn
nguyên mà in nhầm trường thì phép kiểm nhãn vẫn xanh. Đó đúng là hình
dạng "test kiểm lại chính nó" đã cắn ba lần ngày 31/08/2026.

### Lỗi 19 — backtick đi qua shell trước khi tới Python

Vá tài liệu bằng `python -c "…"`, và trong chuỗi có một khối mã
markdown mở bằng ba dấu backtick. Bash **nội suy** chúng trước khi
Python nhìn thấy chuỗi, nên khối mã bị thay bằng kết quả chạy lệnh —
tức rỗng. File nhận về một khoảng trắng ở đúng chỗ đáng ra có ví dụ.

```
/usr/bin/bash: line 2: $'bashn\n pytest': command not found
/usr/bin/bash: line 2: bon: No such file or directory
```

Hai dòng ấy là tất cả cảnh báo nhận được, và chúng lẫn giữa output
bình thường. `thay()` vẫn báo thành công vì neo khớp đúng một lần —
**nó không có cách nào biết nội dung thay vào đã bị rút ruột.**

Cùng gốc với luật `heredoc-ghi-file-repo` (04–05/09/2026): shell nội
suy `$` và backtick trước khi nội dung tới đĩa. Khác lối vào, nên luật
cũ không bắt được — nay có luật riêng `backtick-trong-nhay-kep`
(tên cũ `backtick-trong-python-c`; phạm vi nới ngày 14/09/2026).

**Cách đúng, và nó nằm sẵn trong Bước 2:** vá lớn thì viết một file
`.py` rồi chạy nó. Tool Write ghi file, không qua shell, nên backtick
an toàn. Tôi biết luật ấy và vẫn dùng `python -c` vì nó *nhanh hơn* —
rồi mất thêm hai lượt để sửa.

### Lỗi 18 — một phép kiểm bị nuốt mã thoát KHÔNG phải phép kiểm

Sau khi trả giá hai lượt cổng ~9 phút cho cùng một lỗi tên file trần, tôi
dựng một phép kiểm nhanh 11 giây chạy trước. Rồi viết nó thế này:

```bash
# lenh-xau-ok: nguyên văn phép kiểm hỏng vì ống — nó LÀ nội dung lỗi này
pytest tests/test_skill_quy_trinh.py -q | tail -2 && <bon cong>
```

**Mã thoát của một ống là mã thoát của lệnh CUỐI** — tức `tail`, tức luôn
0. Nên `&&` đi tiếp dù pytest đỏ, và phép kiểm vừa dựng ra không chặn được
gì. Tôi mất lượt cổng thứ BA cho cùng cái lỗi.

Cùng họ với bài học lớn nhất của dự án: **một gác không thể đỏ thì không
phải gác.** Ở đây gác đỏ thật — nhưng không ai nghe được tiếng nó.

> **Cửa Bash ĐÃ CÓ luật cho đúng lệnh này.** Đo 08/09/2026:
> `cua_bash_an_toan.kiem()` trên chính chuỗi lệnh ấy trả
> `[pytest-qua-ong]`. Luật viết từ 07/09, khớp chính xác, và **không thể
> nổ** vì phiên này mở ngoài repo.
>
> **Lỗi 14 trực tiếp gây ra lỗi 18, trong cùng một ngày.** Đó là cái giá
> cụ thể của việc sáu cửa chưa bao giờ chạy — không phải rủi ro trừu
> tượng, mà là ba lượt cổng và gần nửa giờ.

Luật `pytest-qua-ong` sinh ra vì `tail` **đệm output**. Đây là mặt thứ
hai, chưa ai ghi: `tail` **nuốt mã thoát**. Mặt này im lặng hơn.

> ⚠️ **HAI CHỮ "CHƯA AI GHI" HẾT ĐÚNG NGAY TRONG NGÀY VIẾT RA CHÚNG — soát
> định kỳ lượt 3, 21/09/2026.** Mặt thứ hai ấy nay nằm ở
> `references/cong-thuc-chay.md` (*"mã thoát của một ống là mã thoát của
> lệnh CUỐI"*, ghi **08/09/2026**, tức cùng ngày) và ở `SKILL.md` Bước 4.
> Lệnh soát: `grep -rn "nuốt mã thoát" --include=*.md .` → 3 dòng.
>
> Giữ nguyên câu vì nó là **sử liệu** của lúc lỗi 18 được viết. Nhưng một
> lời khai dạng *"chưa ai ghi X"* **tự hết hạn ngay khi X được chép sang
> chỗ khác**, và không gì kêu — `docs/STATE.md` BƯỚC 109.

### Lỗi 17 — luật ĐÚNG, lý do SAI

Luật *"người dùng tự mở và merge PR"* nêu hai lý do: *"`gh` không cài
trên máy này"* và *"`main` có branch protection"*. Ngày 08/09/2026 cả
hai đều bị bác — `gh` đã cài, và `gh api .../branches/main/protection`
trả **404 "Branch not protected"**.

> 🔴 **VẾ "`main` KHÔNG bị khoá" SAI TỪ NGÀY VIẾT — BƯỚC 133, 27/09/2026.**
> Phép đo 08/09 chỉ hỏi API khoá nhánh CỔ ĐIỂN
> (`branches/main/protection`). `gh api
> repos/Siner0808/vibe-stock-analysis/rulesets` trả ruleset `main`
> **active từ 21/08/2026** — trước cả ngày đo; cập nhật cuối 21/08 10:33 —
> bắt PR, bắt check `kiem-dinh` xanh ở chế độ `strict` (nhánh phải cập
> nhật theo `main` trước khi merge), cấm force-push và xoá, 0 người đi
> vòng. Nên đẩy thẳng `main` bị GitHub **CHẶN**; lý do *CI chạy sau cánh
> cửa* vẫn đúng, nhưng là lý do thứ hai. Lỗi 106.

Nhưng vế *"không đẩy thẳng `main`"* vẫn ĐÚNG, vì một lý do chưa ai viết:
`.github/workflows/kiem-dinh.yml` chạy trên **cả `push` lẫn
`pull_request`**, nên đẩy thẳng
thì CI chạy SAU khi mã đã vào `main` — cổng đặt sau cánh cửa.

> ⚠️ **"CHƯA AI VIẾT" HẾT ĐÚNG — soát định kỳ lượt 3, 21/09/2026.** Lý do
> ấy nay có trong `SKILL.md` Bước 5, trong `docs/HANDOFF.md` mục 7, và
> trong chính dòng này. Lệnh soát:
> `grep -rln "chạy cả trên \`push\`" --include=*.md .` → 3 file.
>
> Cùng hình dạng với ô ⚠️ ở lỗi 18 phía trên, và đó mới là điều đáng đọc:
> **hai lời khai cùng dạng, cùng cách hết hạn, cùng không ai đánh dấu.**

**Một luật đúng với lý do sai vẫn sẽ bị bác.** Hôm nay ba lần, cùng hình
dạng: luật CRLF (lỗi 4), câu "hook đang cưỡng chế" (lỗi 14), và cái này.

Giá phải trả tính được: bốn PR trong ngày đều dừng chờ người dùng, ba lượt
đầu tôi còn soạn sẵn toàn văn nội dung PR để họ dán tay. Toàn bộ phần đó là
công vô ích do một câu chưa ai đo.

Cùng thuốc với lỗi 16 — **Bước 1, điều 2** — và đây là lần thứ hai áp nó
trong một ngày. `docs/STATE.md` BƯỚC 43.

### Lỗi 16 — lỗi nằm ở lúc NÉN phép đo thành một câu

Bàn giao ghi: *"không nạp lại nguồn vào NotebookLM bằng máy được, nó
không có `input[type=file]`."* Tôi chép lại và phát ra như sự thật đã
kiểm. Người dùng hỏi *"trước đó bạn làm được, sao nay không?"* — và làm
được thật.

**Phép đo gốc ĐÚNG**, đo lại 08/09 vẫn đúng: 0 `input[type=file]` kể cả
shadow DOM 5 lớp và iframe cùng origin; `file_upload` đòi `ref` lúc chạy
dù lược đồ khai không bắt buộc. Không có gì để trách phép đo.

**Kết luận thì rộng hơn phép đo.** *"Đường upload bị chặn"* thành *"không
nạp được"* — hai câu chỉ bằng nhau nếu upload là đường DUY NHẤT. Nó không
phải: cùng hộp thoại có nút "Trang web", và repo công khai nên nạp thẳng
`raw.githubusercontent.com` được, cả bốn file trong một lượt.

**Luật: một câu "không làm được" phải nêu ĐƯỜNG đã thử, không nêu MỤC
TIÊU.** "file_upload không dùng được vì không có ô nhập file" thì đúng
mãi mãi; "không nạp được" thì sai ngay khi có đường thứ hai.

Vì sao chỉ ⚠️ một phần: máy không đọc được văn xuôi để phân biệt hai câu
ấy. Chỗ chặn được là **kỷ luật viết** — nén một phép đo thành một dòng
bàn giao là lúc dễ mất phạm vi nhất, và dòng ấy sẽ sống lâu hơn trí nhớ
của người viết ra nó.

`docs/STATE.md` BƯỚC 42.

### Lỗi 15 — sự mơ hồ TIỀM ẨN thành lỗi SỐNG khi bối cảnh chạy đổi

Chuyển cửa `Stop` lên `~/.claude/settings.json` để nó chạy ở mọi phiên.
Đục thử ngay sau khi bật: từ cwd ngoài repo, nó **quét toàn repo và in 30
dòng cảnh báo**. Ở cuối mỗi phiên của mọi dự án khác.

Nguyên nhân không phải cwd — `file_da_doi()` đã chạy git với
`cwd=GOC_DU_AN` từ đầu. Nó trả `[]` cho **hai** nghĩa: *không hỏi được
git* và *git nói không có gì đổi*. Lựa chọn ấy đúng khi cửa chỉ chạy
trong repo; sai từ giây nó chạy ở nơi khác. **Mã không đổi một dòng —
thứ đổi là nơi nó được gọi.**

Sửa bằng ba trạng thái (`None` / `[]` / `[...]`), đúng lối sẵn có của
`tools/kiem_cu_phap_311.py` và `tools/kiem_test_chay_rieng.py`.

Và tôi đã **nói ra chẩn đoán sai trước khi đo** — báo là do cwd. Cùng họ
với lỗi 13, chỉ khác khoảng cách: một lượt gọi thay vì một lượt quét nền.

`docs/STATE.md` BƯỚC 41.

### Lỗi 14 — cái máy dựng để chặn lỗi 10 cần đúng điều kiện mà lỗi 10 phá vỡ

Ngày 07/09/2026 dựng xong sáu cửa và ghi vào tài liệu rằng
`tools/cua_doc_bat_buoc.py` "cưỡng chế" việc đọc tài liệu bắt buộc. Ngày
08/09/2026 đo lại: **câu đó sai.** Tôi đọc vì tôi nhớ, không vì bị chặn.

Claude Code chỉ nạp `<repo>/.claude/settings.json` khi **thư mục dự án
của phiên** là repo. Mọi phiên của dự án này đều mở ở `C:\Users\cuong`.

Bốn phép đo, ngày 08/09/2026:

| Đo gì | Kết quả |
|---|---|
| `ls ~/.claude/projects/` | chỉ `C--Users-cuong`, `C--Users-cuong-vn-stock-toolkit` — **không có repo** |
| `vibe_da_doc_*.json` trong TEMP | chỉ 3 tên fixture của bộ test, không id phiên thật |
| `python --version` (luật `python-he-thong` khớp, `kiem()` xác nhận) | **chạy được** → cửa Bash chết |
| lặp lại sau `cd` và sau `change_directory` | **vẫn chạy được** → đổi thư mục giữa phiên KHÔNG nạp hook |

`main()` của cửa Bash trả mã **2** và in ra stderr, nên nếu nó có chạy
thì không thể im lặng. Đây là bằng chứng phủ định, không phải suy đoán.

**Nhưng tuyến toàn cục thì sống.** `~/.claude/settings.json` đã có sẵn
`tools/chan_bia_so_lieu.py` với đường dẫn tuyệt đối. Ghi một file `.py` thăm dò
vào repo lúc 08:51 → một file mốc `chan_bia_*.moc` mới xuất hiện đúng
lúc đó. Cửa toàn cục chạy bất kể phiên mở ở đâu.

Phân biệt được nhờ đọc `main()`: nó thoát **trước** khi ghi mốc nếu file
nằm ngoài repo. Nếu không đọc, "không có mốc" hôm nay đã bị đọc nhầm
thành "cửa toàn cục cũng chết" — một kết luận sai từ một quan sát đúng.

**Vì sao chỉ ⚠️ một phần:** phép kiểm `python --version` không tự chạy
được từ trong repo — nếu cửa chết thì chẳng có gì chạy để phát hiện ra
điều đó. Và **cố ý KHÔNG** dựng test canh file rules toàn cục: nó nằm
ngoài repo, ở đường dẫn Windows, nên một test như thế sẽ đỏ trên CI
Linux — đúng hình dạng của lỗi 12.

### Lỗi 13 — trả lời trước khi phép đo xong

Chạy hai lượt quét cùng câu hỏi: một lượt **hẹp** trên một file, một
lượt **rộng** toàn repo. Lượt rộng quá 120 giây nên bị đẩy sang chạy
nền. Tôi trả lời bằng lượt hẹp — và lượt rộng xong sau đó, **nói ngược
lại**.

Cụ thể: kết luận *"dự án không mô hình hoá phí giao dịch"* trong khi
`paper_trading.py` có đủ ba hằng số phí và `Trade.net_return_pct()`
trừ thẳng chúng ra. Sai theo chiều làm kết quả trông **tệ hơn** thực
tế — hiếm, vì quy tắc số 1 nói lỗi đo lường thường nghiêng chiều ngược.

Luật: **một lượt quét bị đẩy sang chạy nền là một phép đo CHƯA XONG.**
Đợi nó, hoặc nói rõ kết luận này chỉ đúng trong phạm vi đã quét.

Bốn cái đầu là **cùng một lỗi**: tự chế cách xử lý xuống dòng. Đó là lý
do `tools/va_an_toan.py` tồn tại.

### Lỗi 12 đáng sợ nhất trong bảng, vì bốn cổng đều XANH

Nó chỉ lộ ra ở CI. Bốn cổng chạy trên máy Windows, và cả bốn không thể
thấy một đường dẫn Windows là sai — ở đây nó **đúng**.

Cùng lớp bất đối xứng đã cắn hai lần trước (31/08/2026), và bài học nằm
sẵn trong docstring của `tests/test_hang_rao_tu_dong.py`: *"Trên Linux CI
nó phải trông vào `sys.executable`"*. Tôi không đọc — **lỗi số 9, lần thứ
tư trong ngày**.

Trớ trêu hơn: cùng buổi đó tôi viết `tools/kiem_test_chay_rieng.py` dùng
`sys.executable` ĐÚNG, rồi viết `tools/va_an_toan.py` dùng đường ghim cứng
SAI. Cùng một người, cùng một giờ, hai lựa chọn ngược nhau — đó là lý do
luật phải nằm trong MÁY chứ không nằm trong đầu.

### Lỗi số 4 hoá ra là một LUẬT SAI, không phải một thao tác sai

Đo lại mới thấy: index 412/412 file text là LF thuần, `core.autocrlf =
true`, không `.gitattributes`. Quy ước xuống dòng của bản trên đĩa
**không ảnh hưởng tới thứ được commit**. Luật "giữ CRLF" — nằm trong
`CLAUDE.md` và skill cũ — là nguyên nhân của lỗi 1, 2, 3, 4.

**Một luật sai gây ra nhiều lỗi hơn là không có luật.**

---

## Trước đó (từ `docs/STATE.md`)

| Ngày | Lỗi | Máy chặn? | Đã chặn bằng |
|---|---|---|---|
| 05/09 | `write_text(newline=…)` làm file rỗng 0 byte | ✅ | `tools/cua_ghi_an_toan.py` |
| 05/09 | gác đọc cờ an toàn **lúc chạy** | ✅ | `test_c5_noi_that` (đọc NGUỒN) |
| 05/09 | tự chứng minh đi qua hàm TRÍCH, không qua hàm PHÁN | ⚠️ | Bước 3, điều 1 |
| 04–05/09 | 5 lần gác vừa viết xong đã vô dụng | ✅ | Bước 3 (vòng lặp đột biến) |
| 07/09 | gác RẼ NHÁNH theo cờ bị rò | ✅ | `test_gac_khong_phu_thuoc_thu_tu` |
| 07/09 | 7 test âm thầm phụ thuộc cờ bị rò | ✅ | `tools/kiem_test_chay_rieng.py` |
| 31/08 | hook đổi matcher, test không kiểm matcher | ✅ | `test_hang_rao_tu_dong`, `test_cua_quy_trinh` |
| 22–24/08 | thiếu `stdout.reconfigure` (3 lần) | ✅ | `test_script_chay_duoc_tren_windows` |

---

## Cách thêm dòng mới

1. Ghi lỗi vào bảng trên, kèm **cách nó bị bắt**.
2. Hỏi: máy chặn được không?
3. Chặn được → thêm luật vào `tools/cua_bash_an_toan.LUAT` hoặc dựng cổng
   mới, **kèm test hai chiều** (mẫu xấu phải bị bắt, mẫu tốt phải được
   tha).
4. Luật mới phải khai nguồn: **ngày sự cố**, hoặc dấu `CHƯA CÓ SỰ CỐ`
   kèm tên file quy ước.
5. Đục thử luật mới. Chưa đục thì chưa tin.
6. **Tên gác nhắc trong bảng này bị canh** — `tests/test_skill_quy_trinh.py`
   bắt tên module test viết trần và tên luật của cửa Bash phải có thật.
   Đổi tên một gác mà quên bảng thì đỏ, không im.


### Lỗi 24 — một câu đúng, đọc thành một câu khác

Hợp đồng ĐO 2 viết, và viết đúng:

> **Tập điểm quyết định KHÔNG đổi.** `consider_entry` vẫn chỉ chạy trên
> lưới `stride`, nên tập tín hiệu là **cùng một tập** — khác hẳn hướng 2,
> nơi số điểm quyết định gấp đôi và **tập lệnh khác hẳn**.

Hai danh từ khác nhau trong một câu, và vế sau đem *tập lệnh* ra chê hướng
2. Người đọc — kể cả người viết — rời câu ấy với ấn tượng rằng ở hướng 3
tập lệnh cũng đứng yên.

Đo sau khi chạy: **xáo 15% ở theo mã, 27% ở theo ngày.** Tín hiệu thì đúng
là cùng một tập; thứ đổi là tín hiệu nào được **nhận**, vì hai chốt sau của
`consider_entry` đọc trạng thái sổ chứ không đọc điểm.

Ba điều kiện đã ký đều có test và đều xanh. Không điều kiện nào sai. Cái
thiếu là **không có điều kiện nào hỏi về tập lệnh** — và một câu khẳng định
không kèm phép kiểm thì không phân biệt được với một câu chưa ai hỏi.

**Quy ước rút ra:** trong tiêu chí khai trước, mọi câu *"X không đổi"* phải
kèm lệnh kiểm X. Nếu không kiểm được thì viết là *chưa kiểm*, đừng viết là
*không đổi*.

Cùng hình dạng với lỗi 21 ở một tầng khác: ở lỗi 21 một trục ẩn sau một
LUẬT trông như kỷ luật; ở đây một đại lượng ẩn sau một CÂU trông như đã
được bảo đảm.


### Lỗi 25 — một phép thử hẹp, một kết luận rộng

Tài liệu dạy, và dạy ở **ba** chỗ cùng lúc:

> Chạy `python --version`. Bị chặn → sáu cửa đang sống. In ra số hiệu
> Python → **sáu cửa đang chết**.

Vế sau sai. Lệnh ấy đi qua đúng **một** hook: `PreToolUse` matcher `Bash`.
Bốn cửa `Read/Write/Edit` và `Stop` không nằm trên đường đi của nó.

Đo ngày 10/09/2026: bốn cửa ấy **đang chạy**, và chứng minh được bằng một
lượt Read — đúng một dòng mới trong nhật ký, đúng giây ấy. Cùng buổi đó
tôi nói "cửa chết" **ba lần**.

Nguyên nhân thật hẹp hơn nhiều: ngày 08/09 bốn hook được chép lên
`~/.claude/settings.json` bằng đường dẫn tuyệt đối; **hai hook thì
không** — và `python --version` tình cờ thử đúng một trong hai.

**Khác lỗi 22 ở đâu.** Lỗi 22: phép thử **hỏng**, nên không đo được gì.
Lỗi 25: phép thử **chạy và đúng**, nhưng phạm vi kết luận rộng hơn phạm vi
phép đo. Cái thứ hai khó thấy hơn vì không có gì trông sai cả.

**Quy ước rút ra:** trước khi viết một câu về N thành phần, hỏi phép thử
này chạm vào mấy thành phần. Chạm một thì viết về một.

Máy chặn được: `tools/kiem_cua_song.py` đọc trạng thái **từng** cửa, và
cửa mở phiên in nó ra mỗi lần khởi động, nên không ai còn phải suy.


### Lỗi 26 — trạng thái "chưa biết" phải tự xưng tên

Cả BƯỚC 48 viết về một chuyện: không ai **đọc** được trạng thái cửa, nên
ai cũng phải **suy**. Bản sửa là một công cụ ba trạng thái in ra một dòng
`CUA: n/m song`.

Rồi trạng thái thứ ba của chính công cụ ấy trả một thông điệp không mang
tiền tố `CUA:` — nên trên máy không có `~/.claude/settings.json`, bản tin
**mất hẳn dòng trạng thái**. Đúng cái im lặng vừa đi sửa.

Năm cổng tại máy xanh hết. CI đỏ, vì runner không có file cấu hình của
người dùng — một trục bất đối xứng local/CI chưa từng ghi trong dự án.

**Bài học rộng hơn cái cửa này:** một báo cáo ba trạng thái mà trạng thái
thứ ba im lặng thì thực tế chỉ còn hai, và cái thứ ba bị đọc thành *"không
có gì để nói"*. Trạng thái *"tôi không biết"* phải ồn ngang hai trạng thái
kia — nó là thông tin, không phải sự vắng mặt của thông tin.

Cùng gốc với luật *mã thoát 2 = chưa kiểm được* của bốn công cụ cổng: ở đó
tín hiệu là mã thoát, ở đây là một dòng chữ, và dòng chữ thì dễ quên hơn.

**Sửa ở NGUỒN, không sửa ở test.** Và phép kiểm mới **mô phỏng** môi trường
CI thay vì phụ thuộc vào nó — một test chỉ đỏ trên runner là một test không
ai chạy được lúc đang viết.


### Lỗi 27 — chép một đăng ký là tạo ra một trạng thái mới

Ngày 08/09/2026 bốn hook được chép từ `<repo>/.claude/settings.json` sang
`~/.claude/settings.json` để chúng chạy bất kể phiên mở ở đâu. Bản repo để
nguyên. Ngày 10/09 tôi chép thêm hai hook nữa theo đúng cách đó.

Không ai hỏi: **điều gì xảy ra khi cả hai nơi cùng nạp?**

Đo ngày 10/09: mở phiên ở repo thì **cả hai file cùng nạp và mỗi hook chạy
HAI LẦN**. Hai bản ghi `hook_success` riêng cho `SessionStart`, phân biệt
được bằng `statusMessage` của từng file.

Cái đắt không phải thời gian chạy. Nó **nhân đôi nhật ký
`cua_doc_bat_buoc`**, mà cùng sáng hôm ấy tôi dùng số dòng nhật ký làm bằng
chứng "bốn cửa đang sống". Phép đếm ấy sẽ sai gấp đôi ở đúng những phiên mở
tại repo — tức đúng những phiên người ta mở ra để đi kiểm cửa.

**Quy tắc rút ra: chép một đăng ký sang nơi thứ hai không phải là "thêm một
đường dự phòng", nó là tạo ra một trạng thái mới — "cả hai cùng có hiệu
lực" — và trạng thái ấy phải được đo trước khi tin.**

Bản vá 08/09 đúng về mục tiêu và bỏ sót một hệ quả. Cùng họ với lỗi 21
(một luật chọn tham số cũng là một trục) và lỗi 24 (một câu đúng bị đọc rộng
hơn phạm vi): ở cả ba, thứ gây hại không phải điều được làm sai, mà là điều
không được hỏi.


### Lỗi 28 — khẳng định về một diff mà không đọc diff

PR #85 khai *"chưa kéo một mã nào, chưa chạm mã nguồn"*. Nhánh có **hai**
commit: tiêu chí ĐO 4, và thay đổi mặc định của ĐO 3. Tôi tạo nhánh ĐO 4
chồng lên nhánh ĐO 3 thay vì từ `main`, rồi viết câu ấy mà không chạy
`git diff --stat`.

Thứ tôi khẳng định nằm cách **một lệnh**.

**Cổng thứ năm bắt được**, lần thứ hai trong ngày — và lần này ở một công
dụng không ai thiết kế: **số test là dấu vân tay của NỘI DUNG nhánh**, nên
một nhánh mang thêm mã sẽ lộ ra dù thân PR nói gì.

**Quy tắc rút ra: mọi câu về phạm vi một PR phải đọc từ `git diff`, không
đọc từ trí nhớ về việc mình vừa làm gì.**

Cùng họ với lỗi 24 và 25: điều gây hại không phải việc làm sai, mà là việc
không được hỏi — ở đây là một câu hỏi rẻ tới mức không ai nghĩ phải hỏi.


### Lỗi 29 — một luật sống bằng lời khai chưa ai đo

`cua_bash_an_toan` có một luật cấm xoá nhiều nhánh trong một lệnh — tên
nó viết trần ở đây là xoa-nhieu-nhanh, **không** đặt trong nháy ngược,
vì nó đã bị gỡ và một cái tên đã chết thì không được viết như một địa chỉ
còn sống (`docs/HANDOFF.md` mục 4). Luật ấy khai nguồn là *"quan sát về
môi trường: lệnh dạng này bị chặn ở đây"*. Không ngày, không lệnh, không
tra lại được.

Đo 11/09/2026 trên hai nhánh ném đi: `git push origin --delete a b` chạy
**trót lọt, mã thoát 0**, xoá được cả hai.

Luật bị **gỡ**, không phải sửa. Một luật không có nguồn hợp lệ thì không
có gì để sửa.

**Chỗ để lọt, và đó mới là phần đáng vá:** `test_moi_luat_deu_khai_NGUON`
chấp nhận cụm *"môi trường"* ngang hàng với một file quy ước. Nhưng quy
ước thì nằm trong file đọc được, còn **một câu về môi trường là một phép
đo** — nó phải có ngày. Cụm ấy đã bị gỡ khỏi danh sách.

Cùng họ với lỗi 17, và lần này ở trong chính công cụ dựng ra để chặn lỗi.

### Lỗi 30 — cửa đọc SỰ XUẤT HIỆN, không đọc VAI TRÒ

`CLAUDE.md` ghi từ 22/08/2026: *"Gác phải đọc AST, không đọc `in`"* — viết
cho test Python, **chưa bao giờ áp cho cửa Bash**.

Đếm hai ngày 10–11/09/2026: **8 chặn NHẦM / 3 chặn ĐÚNG**. Ba hình dạng:

- `git push -u origin nhanh && git branch -a | grep main`
  → `main` là đối số của `grep`, không phải đích của `git push`
- `gh pr create --body "... rm paper_trades.db ..."`
  → văn bản MÔ TẢ một lệnh xấu, không phải lệnh xấu
- `cat > /c/Users/…/Temp/x.py <<'EOF'`
  → ghi ra TEMP; luật tên `heredoc-ghi-file-repo` mà **biểu thức chưa
  bao giờ nhìn đường dẫn**

Cái thứ ba đáng đọc kỹ nhất: **tên luật mô tả đúng thứ nó phải làm, và
mã thì không làm thứ đó** — suốt từ ngày nó ra đời. Không ai đọc lại tên
để đối chiếu với biểu thức.

**Quy tắc rút ra: tên một luật là một lời hứa. Đọc lại nó và hỏi biểu
thức có giữ lời không.**

### Lỗi 31 — một phép kiểm đã ký KHÔNG THỂ ĐỎ

Tiêu chí ĐO 4, phép kiểm 2: *"so từng dòng vùng chồng lấn, TRƯỚC và SAU
khi kéo; lệch một dòng là DỪNG"*.

Nhưng `backtest/data.extend_history()` hợp nhất bằng
`drop_duplicates(subset="time", keep="first")` với cache đứng **trước** —
dòng cũ luôn thắng. So trước-với-sau thì **luôn bằng nhau**, bất kể nguồn
trả về gì. Phép kiểm không thể đỏ.

Rủi ro nó sinh ra để bắt thì có thật: đo thẳng bản fetch thô ngày
11/09/2026, hệ số điều chỉnh của nguồn đã đổi tới **−1,2%** so với cache
trên 1.172/1.217 phiên của VNM.

**Quy tắc rút ra: một tiêu chí phải nói ra ĐẦU VÀO NÀO LÀM NÓ ĐỎ.** Viết
xong thì hỏi ngược: "cái gì phải xảy ra để dòng này chặn tôi?" Không trả
lời được thì nó là trang trí.

Cùng họ với lỗi 24: một câu đúng về mặt chữ, đặt sai chỗ nó cần đứng.


### Lỗi 32 — hỏi sai hệ điều hành về một đường dẫn

Vá cho lỗi 30 cần biết *"đường dẫn này có trong repo không"*. Bản đầu quy
`/c/Users/…` của Git Bash về `C:/Users/…` rồi hỏi
`pathlib.Path.is_absolute()`.

Trên Windows: đúng. Trên Linux: `C:/Users/…` **không** có dấu `/` đầu nên
`PosixPath` đọc nó là TƯƠNG ĐỐI, rơi vào nhánh *"tương đối thì coi như
trong repo"*, và cửa **chặn nhầm đúng cái mẫu nó vừa được sửa để tha**.

**Năm cổng tại máy đều xanh. CI đỏ ở lượt đầu tiên.**

Đó là công dụng của CI mà không phép kiểm local nào thay được: nó chạy ở
một HĐH khác. Cùng hình dạng với lỗi 26 — chỗ đó là `~/.claude/
settings.json` không tồn tại trên runner; chỗ này là quy ước đường dẫn.

**Quy tắc rút ra: một phép kiểm về đường dẫn phải so bằng CHUỖI đã chuẩn
hoá, đừng mượn ngữ nghĩa của HĐH đang chạy.** Và test phải MÔ PHỎNG cả
hai quy ước, đừng chờ tình cờ chạy ở nơi kia.

Cùng họ với lỗi 15: *một công cụ đúng trong repo có thể sai khi được gọi
từ nơi khác.* Ở đây "nơi khác" là một hệ điều hành khác.


### Lỗi 33 — một con số không nói nó nói về cái gì

`CLAUDE.md` ghi ngày 23/08/2026: *"Cache BCTC nay là 71 mã × 34 kỳ"*, và
đặt điều kiện xem lại agent cơ bản là *"cache giá lùi được về 2018"*.

Ngày 11/09/2026 vế giá **đạt**. Điều kiện vẫn không thoả, vì đếm lại:

```
ratio    15 ky khac nhau · MOI MA chi 2-4   <- fundamental_agent DOC bang nay
balance  34 ky
income   34 ky
```

Câu *"34 kỳ"* đúng cho hai bảng và **sai cho bảng thứ ba** — bảng duy
nhất được đọc. Nó sống **16 ngày**.

> Bản đầu của dòng này ghi *"19 ngày"*, lấy từ ngày PHÉP ĐO chạy
> (23/08). Câu chữ vào `CLAUDE.md` ngày **26/08** (`ec9be2f`), nên tuổi
> thọ của LỖI là 16. Sửa 11/09/2026, khi cột tuổi thọ buộc phải nêu ra
> ngày sinh của nó — một con số bắt được một con số.

**Ràng buộc đã ĐỔI CHỖ mà không ai thấy:** trước là cache giá, nay là
cache `ratio`. Một điều kiện viết theo ràng buộc cũ sẽ báo "đã thoả" ở
đúng lúc nó không thoả.

Cùng hình dạng `N_DAY_DU` 596/451 và cờ C5 `True`/`False`: **một câu đúng
về thứ này được đọc thành đúng về thứ kia.** Lần này thứ bị nhầm là một
cái BẢNG, không phải một hằng số.

**Quy tắc rút ra: một con số về dữ liệu phải nói ra nó đếm CÁI GÌ, trong
cùng mệnh đề.** "34 kỳ" là vô nghĩa; "34 kỳ ở bảng `balance`" thì kiểm
được.

### Lỗi 34 — gác chỉ thấy dữ liệu sạch thì mọi phép NỚI đều sống

Đục thử gác của lỗi 33: **3 trên 6 đột biến sống sót**, và cả ba cùng một
loại — chúng **nới lỏng** gác (cửa sổ tìm từ 60 lên 400 ký tự, bội số so
sánh từ 2 xuống 1, bỏ hẳn phép so).

Lý do hiển nhiên sau khi thấy: gác chỉ chạy trên `CLAUDE.md` **thật**, tức
trên đầu vào đã sạch. Nới một phép kiểm ra thì nó vẫn xanh trên dữ liệu
sạch. Chỉ một đầu vào **phải bị chặn** mới giết được chúng.

Dự án đã viết luật này rồi, ở `tests/test_cua_quy_trinh.py`:

> **HAI CHIỀU, LUÔN LUÔN.** Một cửa chặn mọi thứ cũng vô dụng y như một
> cửa không chặn gì — nên mỗi phép kiểm có cả mẫu XẤU lẫn mẫu TỐT.

Luật ấy viết cho cửa Bash, và **không được áp cho gác tài liệu**. Cách
sửa: tách phép phán thành **hàm thuần**, rồi thử nó bằng cả hai chiều —
không phải chỉ chạy nó lên file thật.

Sau khi sửa: **7/7 đột biến đỏ**.

**Quy tắc rút ra: một gác chỉ được thử trên đầu vào thật là một gác chưa
được thử.** Đầu vào thật hôm nay sạch; nó không nói gì về việc gác có
chặn được cái bẩn hay không.


### Lỗi 35 — con số tổng của chính bảng lỗi đã trôi ba ngày

Cuối bảng có một câu dạng *"Hai mươi mốt trên ba mươi tư máy chặn được."*
Viết bằng **chữ**, nên không máy nào từng đối chiếu nó với bảng.

`tools/doc_bang_loi.py` đếm ngay lượt chạy đầu tiên: bảng khai **22**,
đếm được **21**. Dựng lại từng bản trong git:

```
d019f9f  07/09  "Tam tren muoi ba"            that  8/13   dung
910dcf7  08/09  "Tam tren muoi bon"           that  7/14   LECH tu day
40820cf  08/09  "Chin tren muoi lam"          that  8/15
5615f09  08/09  "Muoi mot tren muoi chin"     that 10/19
955fc6b  10/09  "Muoi ba tren hai muoi bon"   that 12/24
HEAD     11/09  "Hai muoi hai tren ba muoi tu" that 21/34
```

Lệch **đúng +1 suốt ba ngày**, vì con số được **cộng dồn** mỗi lần thêm
một dòng thay vì **đếm lại**. Một lần cộng sai rồi mọi lần sau kế thừa.

Đúng lớp `chua-do`, và ở chỗ trớ trêu nhất: **bảng đếm lỗi tự nó chứa một
con số chưa ai đếm.**

Còn một tầng nữa đáng ghi. Lượt chạy đầu của công cụ ra **19/34**, không
phải 21 — vì nó tách cột bằng `split("|")`, mà hai dòng của bảng viết
`` `pytest \| tail` `` với dấu ống **đã thoát**. Tách thô cắt nhầm giữa ô
mô tả, đẩy mọi cột sau sang một bậc. Đó là **lỗi 30 ở một chỗ mới**: đọc
SỰ XUẤT HIỆN của ký tự `|` thay vì vai trò NGĂN CỘT của nó.

**Quy tắc rút ra: một con số tổng phải do LỆNH sinh ra, không do người
cộng dồn.** Nếu buộc phải viết nó ra bằng chữ thì phải có phép kiểm đọc
lại chữ ấy.


### Lỗi 36 — suy một đường đọc từ chỗ trùng tên

Sáng 11/09/2026 tôi thấy hai chỗ cùng nhắc bảng `ratio`:

```
backtest/fundamentals/*_ratio.csv     chi 2-4 ky moi ma
fundamental_agent.py                  docstring: "doc bang ratio"
```

và kết luận: *"`ratio` là bảng agent thật sự đọc, nên điều kiện xem lại
agent cơ bản không thoả — dừng, đừng đo IC."* Kết luận ấy **lên `main`**.

Đọc tiếp hai dòng nữa thì thấy ba đường khác hẳn nhau:

| đường | nguồn | độ mịn | lấy ở đâu |
|---|---|---|---|
| cache `*_ratio.csv` | VCI | quý | đĩa — **không ai đọc** |
| `fundamental_agent` | **KBS** | **năm** | gọi mạng lúc chạy |
| phép đo IC | — | quý | **chỉ** `_income` + `_balance` |

Chữ `ratio` xuất hiện **0 lần** trong `experiment_fundamentals.py`.

**Hệ quả thật:** đếm bằng chính dụng cụ định nghĩa đại lượng ấy thì số kỳ
dùng được là **31**, không phải 4 — **điều kiện ĐÃ THOẢ**, và tôi đã dừng
sai lý do. Chạy tiếp thì ra một kết quả đáng giá: chỉ số duy nhất từng có
tín hiệu thô (`leverage`) **mất** tín hiệu khi cỡ mẫu tăng 65%.

**Quy tắc rút ra: trùng TÊN không phải cùng ĐƯỜNG.** Một khẳng định về
"mã X đọc dữ liệu Y" phải đi theo lời gọi — đọc `source=`, `period=`,
đường dẫn — chứ không suy từ chỗ hai nơi cùng dùng một chữ.

Cùng họ lỗi 30 và 35, và cả ba cùng một hình dạng: **đọc sự xuất hiện của
một chữ thay vì vai trò của nó.** Lỗi 30 ở dấu `|` trong lệnh shell, lỗi
35 ở dấu `|` trong bảng markdown, lỗi 36 ở tên một bảng dữ liệu.


### Lỗi 37 — đọc ngược quy ước trả về của chính dụng cụ đục thử

Ngày 12/09/2026, đục thử một gác mới bằng mười phát. Script in ra:

```
0/10 do
SONG SOT: tieu chi KHONG THE DO, hai o bac bo tron lam mot, ... (ca 10)
```

Đọc đúng thì phải dừng lại: một bộ mười phát mà **không phát nào** bị bắt,
trong khi bộ test vừa viết có hẳn một phép kiểm cho từng phát, là chuyện gần
như không thể. Con số vô lý ấy là thứ cứu lượt này.

Nguyên nhân nằm ở một dòng:

```python
ket = dot_bien(F, cu, moi, BO)
if ket:                 # <- doc la "song sot"
    song.append(ten)
```

`dot_bien` trả `True` khi đột biến **bị giết**. Docstring của nó nói rõ
(*"Trả True khi kết quả đúng `mong_doi` ("DO" = lệnh phải thất bại)"*) và
tôi đã không đọc. Thật ra **10/10 đỏ**.

**Chiều của lỗi mới là chỗ đáng ghi.** Nó báo động GIẢ, tức chiều an toàn —
tôi đi tìm một lỗ hổng không có. Cùng một dòng đọc ngược ở chiều kia sẽ in
"10/10 đỏ" cho một bộ **0/10** và không ai biết. Lần này may.

Cùng họ với bẫy `pytest ... | tail` (lỗi 26): **đọc một giá trị trạng thái
theo quy ước mình tưởng, thay vì quy ước nó khai.** Ở đó là mã thoát của ống,
ở đây là `bool` của hàm.

**Máy chặn được:** `va_an_toan.dot_bien_bo()` nay chạy cả bộ và trả **danh
sách phát sống sót**. Rỗng là lành. Không còn chỗ cho người gọi tự dịch một
`bool`, và một danh sách khác rỗng thì không đọc thành "ổn" được.

### Lỗi 38 — tài liệu hoá một cái bẫy không ngăn được việc mắc lại nó

Cùng phiên, cùng file. Tôi viết một phép kiểm khoá đúng bài học BƯỚC 28:

```python
ma = duong.read_text(encoding="utf-8")
assert "conclusion" not in ma, "dung cu dang loc theo ket cuc"
```

Nó đỏ ngay lượt chạy đầu — vì **docstring của chính dụng cụ** giải thích
*vì sao nó không lọc theo kết cục*, và câu giải thích ấy chứa đúng chữ đó.

`CLAUDE.md` có hẳn một mục tên **"Gác phải đọc AST, không đọc `in`"**, mở
đầu bằng hai gác mắc đúng lỗi này ngày 22/08/2026. Tôi đã đọc mục ấy trong
cùng phiên, ở bước đọc tài liệu bắt buộc.

**Điều rút ra không phải "phải cẩn thận hơn".** Là: một cái bẫy được tài
liệu hoá rõ ràng, đọc trong cùng phiên, vẫn bị mắc lại — nên **tài liệu
không phải cơ chế chặn**. Thứ chặn được là bắt phép kiểm đi qua AST, và
`_chuoi_khong_phai_docstring()` trong `tests/test_do_roi_nhip.py` làm việc
đó: gom mọi chuỗi hằng TRỪ docstring.

Chưa chặn toàn cục: không có gác nào bắt được một `assert "x" not in <văn
bản>` mới viết ra trong `tests/`. Đó là lý do dòng 38 mang dấu ⚠️.


### Lỗi 39 — ký một phép đo mà chưa đếm nhóm chứng

ĐO 5b (12/09/2026) dựng trên một thí nghiệm tự nhiên: `backtest/cache/` mang
hai thế hệ file, **53 file kéo 06–08/08** làm nhóm chứng và **72 file kéo
03/09** làm nhóm thử. Tiêu chí được viết đầy đủ, ký, qua năm cổng, vào
`main`.

Chạy xong mới lộ: **nhóm chứng rỗng.** Không phải ít mã — **không mã nào.**

```
nhom 08/08:  53 file  ->   0 file nam trong ro do (khong ma nao co moc)
nhom 03/09:  71 file  ->  71/71 nam trong ro
```

Lượt kéo 03/09 ghi lại đúng toàn bộ rổ đo, nên 53 file kia đều là mã **ngoài
rổ** — không mốc, không vùng OOS, không so được gì.

Một truy vấn duy nhất trước khi ký sẽ bắt được: *đếm xem mỗi nhóm còn bao
nhiêu mã sau khi lọc*. Tôi đã đếm **file**, và không đếm **mã dùng được**.

**Quy tắc rút ra: một thiết kế có nhóm chứng phải ĐẾM cỡ hai nhóm trước khi
ký, không phải sau khi chạy.** Cùng họ lỗi 31 — ở đó một ô không thể đỏ, ở
đây một nhóm không thể có mẫu; cả hai làm phép đo mất khả năng phân biệt
trước khi nó bắt đầu.

Phần làm đúng: tiêu chí đã tách sẵn *"phép đo không chạy được"* khỏi *"phép
đo chạy và không thấy gì"*, nên kết quả rỗng không bị đọc thành kết quả âm.

### Lỗi 40 — một "chỗ không khớp" nêu bằng trực giác, không bằng phép tính

Ngày 04/09/2026 tôi ghi vào `docs/STATE.md`:

> *"`CLAUDE.md` ghi 385 lệnh; `d777480` chạy hôm nay ra 376. Alpha và kỳ
> vọng khớp tới ba chữ số nhưng số lệnh lệch 9. **Nếu 9 lệnh thật sự khác
> thì kỳ vọng đã phải dịch nhiều hơn thế.** Chưa truy tiếp."*

Câu in đậm là một khẳng định **định lượng**. Nó chưa bao giờ được tính. Nó
sống **tám ngày** và điều hướng cả một phép đo.

Bấm máy, 10 giây:

```
385 x -0,291 = -112,035        376 x -0,293 = -110,168
9 lenh chenh -> tong -1,867 -> TB -0,207%
```

Chín lệnh ấy lãi trung bình **−0,207%** so với **−0,293%** của toàn mẫu.
Bình thường. Và kể cả nếu chúng lãi trung bình **+5%**, kỳ vọng cũng chỉ
dịch **0,124 điểm** — vẫn "khớp tới hai chữ số". Chín trên 385 mang trọng
số 2,3%; ràng buộc ấy lỏng, chưa bao giờ chặt.

**Quy tắc rút ra: quy tắc số 2 áp cho LẬP LUẬN, không riêng cho KẾT QUẢ.**
*"Đã phải dịch nhiều hơn thế"* là một câu về độ lớn, tức một con số, tức
cần một lệnh. Một câu như vậy không có lệnh đứng sau thì không được dùng
để mở — hay để đóng — một câu hỏi.

Cùng họ lỗi 6 (ước 40s, thật 167,7s): chỗ nguy hiểm không phải con số bịa,
mà là **con số không ai nghĩ là con số**.


### Lỗi 41 — đo lại một thứ sổ đã đo, bằng đúng phương pháp sổ đã ghi

Ngày 12/09/2026, ĐO 5 chạy hai lượt walk-forward — **88,8 phút** — để trả
lời: *chênh lệch 385 so với 376 lệnh ngoài mẫu là do MÃ hay do CACHE?*

Kết quả: `79a8d32` và `d777480` trên cùng cache hôm nay đều cho **376**.

`docs/STATE.md` BƯỚC 25, viết **04/09/2026**, đã có đúng bảng ấy:

```
79a8d32  28/08  376 lenh
d777480  31/08  376 lenh
```

Và đã mô tả đúng phương pháp tôi tưởng là của mình:

> *"`backtest/cache/` bị gitignore nên nó KHÔNG đổi khi checkout mã cũ.
> Dựng worktree ở commit nền rồi chạy mã cũ trên dữ liệu hôm nay."*

**Chỗ mỉa mai nằm sâu hơn.** Việc treo trong `HANDOFF` ghi *"lượt chạy lại
ngày 04/09 (385 so với 376)"* — con số 376 ấy **chính là** con số BƯỚC 25.
Phiên ngày 04/09 vừa đo ra nó, vừa viết câu hỏi về nó vào sổ bàn giao, mà
không thấy bảng của chính mình đã loại vế mã.

Cùng họ **lỗi 9**: *không tìm lời giải sẵn có trước khi tự viết lời giải.*
Khác ở cái giá — lần trước là vài phút gõ lại, lần này là 88,8 phút máy và
hai lượt CI.

**Quy tắc rút ra: trước một phép đo TỐN KÉM, tra sổ bằng một luồng ĐỘC LẬP,
không bằng trí nhớ của chính mình.** `grep` chỉ tìm được thứ mình đã biết
tên; ở đây cái tên đúng là "BƯỚC 25", và tôi không biết mình cần nó.

### Lỗi 42 — một chỉ dẫn thường trực ghi ở ba nơi vẫn trôi

Ngày 10/09/2026 người dùng chốt: dùng NotebookLM thường xuyên như một luồng
độc lập. Chỉ dẫn ấy được ghi vào **ba** nơi: mục riêng trong `SKILL.md`,
thư mục rules toàn cục, và bộ nhớ phiên.

Nó trôi qua **bốn** phép đo liên tiếp — ĐO 1, 2, 3, 4 — rồi qua cả ĐO 5 và
ĐO 6 của ngày 12/09. Người dùng phải nhắc **lần thứ hai**, kèm câu *"vấn đề
này tôi đã note 2 lần"*, mới được làm.

Cùng ngày, **một câu hỏi duy nhất** gửi công cụ ấy lôi ra lỗi 41.

**Quy tắc rút ra, và nó là quy tắc về CƠ CHẾ chứ không về ý chí: một chỉ
dẫn thường trực không có gác thì nó chỉ là một lời nhắc, và lời nhắc thì
trôi.** Ghi ở ba nơi thay vì một nơi không đổi điều đó — nó chỉ làm việc bỏ
sót trông khó tin hơn khi nhìn lại.

Gác: `docs/soat-notebooklm.json` + `tests/test_soat_notebooklm.py`. Nó
không ép phải soát; nó ép phải **khai** đã soát hay chưa. Cùng cơ chế
`# bia-ok:` — mục đích không phải cấm, mà là buộc nói ra.

Và nó **không** bắt được việc soát hời hợt. Nó chỉ làm việc bỏ sót không im
lặng được nữa. Đó là đúng thứ đã hỏng, không hơn.


### Lỗi 43 — một bảng bốn ô không phủ kín, và nhánh `else` bịa nghĩa cho chỗ hở

Sáng 12/09/2026 tôi ký bảng đọc của ĐO 6 với **bốn** kết cục:

```
1  TAC DONG >= 50%  VA  BUOC GIA < 25%
2  BUOC GIA >= 50%  VA  TAC DONG < 25%
3  ca hai >= 25%
4  ca hai < 25%
```

Rồi viết dụng cụ đọc nó bằng `if / elif / elif / else`. Chiều cùng ngày, rà
lưới 101×101:

```
1.250 / 10.201 diem KHONG ung voi mo ta nao
vung: mot ve nam trong [25%, 50%), ve kia duoi 25%
ca 1.250 diem bi nhanh `else` don vao KET CUC 4
```

Kết cục 4 nói *"cả hai vế đều < 25%"*. Một điểm như (30%, 10%) **không**
thoả câu đó, mà vẫn được đọc thành kết cục 4.

**Kết luận đã công bố không bị ảnh hưởng** — điểm thật (74,6% · 45,6%) rơi
vào ô 3 và khớp đúng mô tả ô 3. Nhưng đó là **may**, không phải thiết kế.

**Khác lỗi 31, và khác ở chỗ quan trọng.** Lỗi 31 là một ô *không thể đạt
tới* — phép kiểm mất khả năng phân biệt. Ở đây cả bốn ô **đều** đạt tới
được; thứ hỏng là bảng không **phủ kín**, và mã lặng lẽ lấp chỗ hở bằng một
ô có sẵn. Một cái là lỗ hổng ở đầu ra, một cái là lỗ hổng ở đầu vào.

**Cách sửa KHÔNG phải nới ngưỡng** — tiêu chí cấm thẳng điều đó sau khi thấy
số. Cách sửa là thêm một trạng thái thứ năm `NGOAI_BANG`, cùng lý do
`tools/kiem_cu_phap_311.py` phải có mã thoát 2 *"chưa kiểm được"* và
`vnstock_goi.kiem_goi()` phải có `CHƯA KIỂM ĐƯỢC`:

> **"Không biết" là một câu trả lời, và nó không được giả dạng một câu trả
> lời khác.**

**Quy tắc rút ra: một bảng n ô phải được rà trên TOÀN không gian đầu vào,
không chỉ ở n điểm đại diện.** Thử một điểm cho mỗi ô chứng minh ô ấy đạt
tới được — nó **không** chứng minh n ô cộng lại phủ kín. Hai việc khác
nhau, và tôi đã làm việc thứ nhất rồi tưởng đã làm cả hai.


### Lỗi 44 — một dấu ✅ hứa nhiều hơn thứ nó giao

Sáng 12/09/2026 tôi dựng `tests/test_gac_van_ban_phai_khai.py` và nâng dòng
38 từ ⚠️ lên **✅**. Chiều cùng ngày, viết `tests/test_doc_so_that.py`, tôi
mắc lại **hai lần nữa**:

```
lan 3:  assert "paper_trades" not in <moi chuoi hang cua file>
        -> DO OAN vi DOCSTRING giai thich *vi sao KHONG doc so o may*

lan 4:  cung phep kiem, sau khi da bo docstring ra
        -> DO OAN vi mot BANNER in ra man hinh noi dung cau ay
```

Gác vừa dựng **không thấy cả hai**. Nó canh đúng một hình dạng cú pháp —
`<định danh> in <biến gán từ .read_text()>` — còn đây là `"x" in c` trong
một phép duyệt danh sách chuỗi. Giới hạn ấy **đã được khai trước** khi dựng
gác (*"mở rộng ra là quay lại con số 407"*), nên gác không sai; **cái sai là
dấu ✅ tôi đặt cho dòng 38**, vì nó đọc thành *"lớp này đã đóng"*.

**Hai điều rút ra, và điều thứ hai quan trọng hơn:**

1. **Nhắc một cái tên KHÁC với làm điều đó.** Cả bốn lần đều là một phép
   kiểm hỏi *"văn bản có chứa chữ X không"* trong khi điều cần biết là
   *"mã có LÀM việc X không"*. Đường đúng là kiểm **cơ chế**: dụng cụ phải
   gọi `tempfile.gettempdir()` và đi qua `keo_so_co_thu_lai`.

2. **Một dấu ✅ phải nói rõ nó chặn được CÁI GÌ.** Dòng 38 nay ghi
   *"✅ một hình dạng"* kèm tên hình dạng ấy. Một ô ✅ không nêu phạm vi là
   một lời hứa rộng hơn cái gác, và nó làm người đọc sau thôi cảnh giác ở
   đúng chỗ vẫn còn hở.

Lớp *đọc sự xuất hiện của một chữ thay vì vai trò của nó* — lỗi 30, 35, 36,
38, 44 — vẫn **chưa có gác chung**, và có lẽ không có: nó là một hình dạng
**tư duy**, không phải một hình dạng **cú pháp**. Thứ dựng được là gác cho
từng hiện thân, và đếm cho đúng còn bao nhiêu hiện thân chưa có gác.


### Lỗi 45 — cái gác dẫn một tài liệu làm nguồn, tài liệu ấy làm ngược lại

`tools/cua_bash_an_toan.py` có luật `python-he-thong`. Lời khai nguồn của
nó, đọc ra bằng `kiem()`:

```
`python` he thong khong co numpy/pandas cua du an.
CHUA CO SU CO ghi ngay - QUY UOC, chep tu `docs/HANDOFF.md` muc 1.
Cach dung: `./.venv/Scripts/python.exe`.
```

Mục ấy tên là **"BỐN LỆNH ĐẦU TIÊN"**, và ba trong bốn lệnh của nó bắt đầu
bằng `python` trần. Cửa gác chặn cả ba.

**Đếm trước khi dựng gì** (bài học lỗi 39) — 31 file `.md` git biết:

```
30 dong lenh trong tai lieu bi chinh cua Bash chan
   14  docs/STATE.md          so nhat ky chi-them — ban ghi lich su
    3  loi-da-mac + cong-thuc-chay   phan vi du CO Y
   13  CHI DAN SONG             <- cai phai sua
```

Mười ba dòng ấy nằm ở `docs/HANDOFF.md` (3) · `CLAUDE.md` (7) ·
`README.md` (1) · `backtest/README.md` (2).

**Vì sao không gác nào thấy.** Cửa Bash canh lệnh **được gõ**. Không có gì
canh lệnh **được viết ra để người khác gõ**. Hai thứ ấy là cùng một tập
lệnh, đi qua hai con đường khác nhau, và chỉ một con đường có gác.

**Gác kiểm CƠ CHẾ.** `tools/soat_lenh_tai_lieu.py` gọi thẳng
`cua_bash_an_toan.kiem()` lên từng dòng trích từ khối ```` ```bash ````.
Không chép danh sách luật sang — chép là để hai bên trôi ra khỏi nhau, và
khi đó gác thành một bản sao lạc hậu của chính cửa nó soi.

Cửa thoát giống hệt `# bia-ok:` — **không cấm, buộc nói ra**:

```
# lenh-xau-ok: <ly do>
```

Ba dòng trong repo dùng nó, cả ba là **nguyên văn lệnh đã gây lỗi thật**.
Sửa chúng cho hợp luật hôm nay là xoá mất bằng chứng.

`docs/STATE.md` được miễn ở **mức file**, khai ra trong
`docs/tai-lieu-nhat-ky.json` kèm lý do — sổ chỉ-thêm, mọi dòng lệnh trong
đó là bản ghi của lệnh ĐÃ CHẠY ngày ấy.

**Đục thử 12/12 đỏ, và phát thứ nhất lôi ra mã chết của chính tôi.** Bản
đầu của `ly_do_hop_le()` có một tập từ chung chung (`ok`, `co y`, `vi du`
…) bên cạnh phép đo độ dài. Phần tử dài nhất trong tập là **9 ký tự**,
ngưỡng độ dài là **24**, và phép đo độ dài chạy **trước** — nên nhánh ấy
không bao giờ quyết định được gì. Đổi nó thành `return True` mà cả bộ test
vẫn xanh. Đã gỡ; độ dài là phép đo duy nhất, đúng như ba cửa thoát cùng họ.

### Lỗi 46 — NotebookLM trả lời SAI, và câu trả lời sai ấy là phát hiện

Hỏi nó hai câu về bốn tài liệu của dự án. Câu (a) nó trả đúng và xác nhận
lỗi 25: *"`python --version` chỉ đo được 1 cửa trong sáu"*. Câu (b):

> "Quy trình gác tự động có **4 cổng**."

**Sai so với thực tế** — CI chạy năm, đọc thẳng ra từ
`.github/workflows/kiem-dinh.yml`.
Nhưng **đúng so với tài liệu nó đọc**, và đó mới là điều đáng ghi: cổng
thứ năm ra đời 10/09/2026, tới 14/09 đếm được

```
ten `kiem_so_test_khong_giam` trong tai lieu chi dan:
  CLAUDE.md   0 · HANDOFF.md  0 · README.md  0 · cong-thuc-chay.md  0
  SKILL.md    3    <- duy nhat
```

và **bốn** chỗ vẫn viết *"bốn cổng"*, trong đó có **điều kiện tự merge** ở
`SKILL.md` Bước 5 — tức một agent đọc đúng quy trình sẽ merge sau khi chạy
bốn cổng, trong khi luật là năm.

> Đây đúng là thứ skill nói NotebookLM dùng để làm: *"khi một tài liệu dài
> đã bị vá nhiều lần và không rõ chỗ nào còn đúng"*. Và nó cũng đúng là
> giới hạn đã khai: **nó chỉ thấy TÀI LIỆU, không thấy MÃ**. Phát hiện đến
> từ chỗ hai vế lệch nhau, không từ thẩm quyền của nó — mọi con số ở trên
> đều đếm lại bằng lệnh trước khi viết ra đây.

**Gác lấy nguồn sự thật từ thứ THẬT SỰ CHẠY.**
`tests/test_bo_cong_khop_CI.py` suy danh sách cổng từ
`.github/workflows/kiem-dinh.yml`, rồi bắt mọi khối lệnh trong tài liệu đã
đặt tên **từ hai cổng trở lên** phải đặt tên **đủ**.

Ngưỡng hai là giới hạn **khai trước**: một khối nhắc *một* cổng là đang
nói về cổng ấy, không phải đang liệt kê bộ cổng. Nới xuống một sẽ bắt nhầm
mọi câu nhắc tên, và một gác bắt nhầm thì dạy người ta tắt nó đi.

**Điều gác này KHÔNG làm:** nó không đọc văn xuôi. Câu *"bốn cổng"* viết
bằng chữ vẫn lọt — nay đã sửa bằng tay ở cả bốn chỗ, nhưng lớp ấy chưa
đóng. Cùng họ với lỗi 44: **một dấu ✅ phải nói rõ nó chặn được CÁI GÌ.**
Nó chặn đúng một hình dạng: **khối lệnh liệt kê thiếu cổng.**

**Đục thử 7/7 đỏ**, phát đầu tiên dựng lại nguyên văn khối
`cong-thuc-chay.md` đã lệch suốt bốn ngày.


### Lỗi 47 — trích con số của chính mình rộng hơn thứ nó chứng minh

Ngày 11/09/2026 tôi dựng `tools/doc_bang_loi.py` để bảng lỗi **đọc được
thành số**, đúng tinh thần *"không có lệnh thì không có số"*. Nó in:

```
bat CUNG PHIEN : 31/45
```

Và tôi trích con số ấy trong báo cáo cuối ngày, **ba ngày liền**, như một
thước cho sức khoẻ quy trình.

Nhưng `docs/loi-phan-lop.json` — file tôi tự viết — ghi rằng **23** trong
số đó mang `nguon = "suy-tu-bang"`, và chính từ vựng của file định nghĩa:

> *"suy từ cột 'bắt bởi' của bảng — **KHÔNG phải phép đo**, chỉ là đọc lại
> thứ đã ghi"*.

Sự trung thực **có sẵn ở tầng từ vựng**. Thứ thiếu là: **dòng tiêu đề gộp
hai loại bằng chứng lại thành một con số duy nhất**, và con số duy nhất ấy
mới là thứ được trích.

Đo lại theo luật khai trước (`docs/TIEU-CHI-DOC-TRUOC.md` ĐO 7, ký lúc
09:15:05 trước khi tính):

```
A co-che      =  8   may chay: CI, cong gac, test, script, dung cu tu dung
B nguoi-thay  = 15   nguoi thay: tinh co, tri nho, doc lai, tu di dem
C do lai duoc bang git = 1   (loi 23)

"bat CUNG PHIEN 31/45"  =  16 co bang chung ve thoi diem
                           15 la GIA DINH   -- 48% cua con so da trich
```

**Vì sao hai thứ ấy khác nhau.** Một cơ chế nổ chứng minh lỗi không sống
quá lượt chạy kế tiếp. Một người tình cờ thấy **không chứng minh gì về
tuổi thọ**: lỗi có thể đã nằm đó nhiều ngày, và cái ngày ta thấy nó chỉ là
ngày ta tình cờ nhìn đúng chỗ. Gộp lại thì quy trình trông khoẻ hơn thực
tế — đúng chiều **Quy tắc số 1**.

**Điều gác mới KHÔNG làm, nói rõ để khỏi lặp lỗi 44.** Nó gỡ mất con số
gây hiểu nhầm; nó **không** ngăn được việc trích sai một con số khác. Lớp
*đọc một phép đo rộng hơn phạm vi nó có* — lỗi 25, 35, 36, 44, 47 — vẫn
chưa có gác chung.

**Và một giới hạn CẤU TRÚC, không phải thiếu sót sổ sách.** 5 trong 15
dòng `nguoi-thay` thuộc lớp `thao-tac` — chúng là **hành động** (`cat >`
đè file, sửa file khi pytest đang chạy, backtick trong `python -c`). Một
hành động không bao giờ được commit, nên **git không có gì để định ngày**.
Với lớp ấy, "tuổi thọ" gần như không định nghĩa được, chứ không phải chưa
đo. Đó là câu hỏi để mở, và nó **không** được dùng để sửa con số của ĐO 7
sau khi đã thấy kết quả.


### Lỗi 48 — một cái gác hẹp hơn cơ chế nó canh

Ngày 08/09/2026 backtick trong `python -c "…"` nuốt mất một khối mã ba
dòng. Luật dựng ra cùng ngày tên **backtick-trong-python-c**, và nó canh
đúng chừng ấy: `\bpython[^\s]*\s+-c\s+"[^"]*` + backtick.

Ngày **14/09/2026**, cùng cơ chế cắn lần thứ hai, ở một chỗ chẳng liên
quan gì tới `python -c`:

```
tools/kiem_so_test_khong_giam.py --cap-nhat --ly-do "... `nguoi-thay` ..."
   -> bash: nguoi-thay: command not found
```

**Cơ chế thì tổng quát, cái tên thì hẹp.** Bash nội suy backtick trong
nháy kép của **mọi** lệnh; `python -c` chỉ là chỗ nó cắn lần đầu.

**Đếm trước khi nới** (bài học lỗi 39), dùng chính
`tools/soat_lenh_tai_lieu.py` dựng hôm nay:

```
69 dong lenh trong tai lieu repo · 0 dong dinh luat RONG
nam hinh dang hop le hay dung   · 0 bi bat nham
   ke ca ban dung nhay DON, tuc dung cach sua
```

Nới xong: `backtick-trong-nhay-kep`, mẫu `"[^"]*` + backtick.

> **Đây là mặt ngược của lỗi 44.** Lỗi 44 là một dấu ✅ **hứa rộng hơn**
> thứ cái gác giao. Lỗi 48 là một cái gác **canh hẹp hơn** cơ chế nó
> mang tên. Cùng một chỗ hở — *phạm vi khai không khớp phạm vi thật* —
> nhìn từ hai phía.
>
> Và cả hai đều chỉ lộ ra khi có người **đi đo lại phạm vi**, chứ không
> lộ ra khi đọc lời khai. Lời khai nào cũng tự nhất quán.

**Điều nới này KHÔNG làm.** Nó không đụng tới bảy luật còn lại. Câu hỏi
*"còn luật nào khác đang khai hẹp hơn cơ chế của nó?"* — **chưa đo**, và
không được đoán.


### Lỗi 49 — đo đúng phép, sai quần thể

Trước khi nới luật backtick tôi làm đúng bài học lỗi 39: **đếm trước**.

```
69 dong lenh trong tai lieu repo · 0 dong dinh luat rong
nam hinh dang hop le hay dung    · 0 bi bat nham
```

Rồi đọc con số ấy thành *"nới là an toàn"*, và nới.

**Lệnh kế tiếp của tôi bị chặn.** Nó là một đoạn Python chạy bằng
`<<'PYEOF'`, bên trong có chuỗi `"[^"]*` + backtick. Mà thân heredoc **có
trích dẫn** thì bash **không nội suy** — nên đó là bắt nhầm.

**Phép đo không sai. Quần thể sai.** Tôi đo trên *dòng lệnh viết trong
tài liệu*, rồi kết luận về *lệnh tôi sẽ gõ*. Hai tập ấy khác nhau, và
khác đúng ở chỗ quan trọng nhất: tài liệu gần như không có heredoc, còn
cách tôi làm việc cả ngày thì **toàn heredoc**.

Đó là cùng họ với lỗi 25 (*một phép thử đo MỘT cửa bị đọc thành phán
quyết về SÁU*), lỗi 44 và lỗi 47 — **một phép đo bị đọc rộng hơn phạm vi
nó có**. Lớp này nay có **sáu** dòng: 25, 35, 36, 44, 47, 49.

**Sửa:** phạm vi thứ tư `DOC_GIU_NHAY` + `boc_than_heredoc()` — bóc thân
heredoc, **giữ** nội dung nháy. Ba mẫu bắt-nhầm đo được (nháy đơn · nháy
đơn sau một cặp nháy kép đã đóng · thân heredoc có trích dẫn) nay nằm
trong danh sách `TOT` của `tests/test_cua_quy_trinh.py`.

Và vòng đục thử lôi ra một bắt nhầm **thứ tư** chưa ai gặp: trong nháy
kép, `\`` là một backtick **văn bản** — bash chỉ cho `\` giữ nghĩa đặc
biệt trước `$ \` `" \\` và xuống dòng. Mã cũ giữ nguyên cặp thoát ấy nên
luật bắt đúng cái bash không làm. Nay trung hoà ký tự đã thoát ở **cả
hai** phạm vi.

> **Câu hỏi đúng trước khi nới một cái gác không phải *"nó bắt nhầm bao
> nhiêu?"* mà là *"tôi đang đếm trên tập nào, và tập ấy có phải tập sẽ
> đi qua cái gác này không?"***
>
> Gác mới chặn đúng **một hình dạng**: backtick nội suy được nằm trong
> một cặp nháy kép, ngoài thân heredoc. Nó **không** đóng được lớp *chọn
> sai quần thể khi đo* — đó là một hình dạng suy nghĩ, không phải một
> hình dạng cú pháp.


### Lỗi 50 — máy tách cắt nhầm chỗ, và năm luật hoá mù theo

Cửa Bash không đọc lệnh thô. Từ 11/09/2026 nó đi qua `boc_va_tach()` —
bóc nội dung nháy, bóc thân heredoc, rồi **tách theo dấu ngăn lệnh**. Đó
là mức tương đương gần nhất với AST mà shell cho phép, và nó đã sửa được
cán cân 8 chặn nhầm / 3 chặn đúng.

Nhưng danh sách dấu ngăn là

```python
_NGAN_DON = ";&\n"
```

và trong bash, `&` là dấu ngăn **trừ khi** nó thuộc một chuyển hướng:
`2>&1`, `>&2`, `<&0`, `&>file`. Máy tách không biết phân biệt ấy, nên:

```
pytest ... -q 2>&1 | tail -20
   ->  'pytest ... -q 2>'   va   '1 | tail -20'
```

**Cái ống rơi sang đoạn không còn chữ `pytest` nào.** Luật
`pytest-qua-ong` vì thế mù với hình dạng phổ biến nhất của thứ nó sinh ra
để bắt — và tôi gõ đúng hình dạng ấy **nhiều lần trong một ngày** mà không
lần nào bị chặn.

Sửa: `_la_chuyen_huong()`. Ngay sau khi nới, luật **chặn chính lệnh kế
tiếp của tôi** — `pytest … 2>&1 | tail -10`. Một cái gác cắn tác giả của
nó ở lượt đầu tiên là một cái gác có thật.

> Đây là chỗ hở nguy hiểm nhất trong ba ngày: nó không nằm ở một luật,
> nó nằm ở **cái nền năm luật cùng đứng lên**. Và nó ra đời trong đúng
> lượt sửa làm cửa Bash tốt hơn hẳn — một phép cải thiện mang theo một
> khuyết tật mới, ở tầng dưới.

### Lỗi 51 — đếm cả tám luật, và con số thì không dễ chịu

Lỗi 48 để ngỏ đúng một câu: *"còn luật nào khác đang khai hẹp hơn cơ chế
của nó?"* — kèm dòng *"CHƯA ĐO, và không được đoán"*. Đi đo.

Tiêu chí một lỗ hổng, khai **trước** khi chạy: một hình dạng **(a)** kích
hoạt đúng cơ chế mà chính luật tự nêu trong lời khai, và **(b)** không bị
bắt.

```
13 / 14  hinh dang LOT
6 / 7    luat con lai co lo hong   (chi `hai-heredoc` giu duoc)
```

**Lỗi 48 trông như vấn đề của MỘT luật. Đếm cả tám thì nó là vấn đề của
HỆ.** Đó là toàn bộ giá trị của việc đi đếm, và nó lặp lại bài học lỗi 39
ở một tầng khác: *thử một điểm cho mỗi ô chứng minh ô ấy đạt tới được; nó
không chứng minh n ô cộng lại phủ kín.*

Ba luật nới được, mỗi phép nới **đo bắt nhầm trước** trên hai quần thể
proxy — 20 lệnh `TOT` (chặn nhầm đã đo được trong quá khứ) và 69 dòng lệnh
trong tài liệu — cả ba ra **0**.

**Chín hình dạng CHƯA đóng**, và mỗi cái có một lý do đọc được — không
phải "để sau":

| hình dạng | vì sao chưa đóng |
|---|---|
| ghi đè file nguồn **không** qua heredoc (`> f.py`, `cp`, `mv`) | cần một luật MỚI, không phải nới `heredoc-ghi-file-repo`; tên luật ấy khai đúng phạm vi nó có |
| heredoc ghi đè file đuôi ngoài danh sách (`.txt`, `.cfg`) | nới danh sách đuôi là dễ, nhưng chưa đo bắt nhầm — và `requirements.txt` thì viết bằng heredoc là hợp lệ |
| `perl -i` | công cụ khác, cơ chế giống. Cần luật mới, không phải nới `sed-i` |
| `pytest … \| grep` | **đo rồi, và CỐ Ý không nới**: nới ra mọi ống thì bắt nhầm `pytest --collect-only \| wc -l` và một `$(…)` có ống bên trong. Hai mẫu ấy nay nằm trong `TOT` để phép nới đó không lặng lẽ xảy ra sau này |
| `git push` trần khi đang đứng trên `main` · `git push origin HEAD` | **không đóng được bằng luật chuỗi.** Cửa chỉ thấy văn bản lệnh; biết đang ở nhánh nào là trạng thái LÚC CHẠY |
| `mv x.db /tmp` | **cố ý không chặn**: ngày 12/09 tôi đã *chuyển* file `.db` sang scratchpad thay vì xoá, và đó là hành vi ĐÚNG. Chặn nó là chặn đúng cách đi vòng an toàn |
| `> x.db` (cắt đứt bằng chuyển hướng) | cùng họ với ô đầu bảng — một luật "ghi đè file dữ liệu" chưa tồn tại |

| 65 | **cái trần giữ đúng, mà bản báo cáo của chính nó tố nó vượt — ở BA nơi cùng lúc.** `_capital_deployment` cộng `+size`/`-size` theo mốc ngày; mọi `size_pct` là bội số 0,1 điểm, mà 0,1 không biểu diễn chính xác được bằng nhị phân. Đo trên `wf_oos.db` lượt D của ĐO 9 (792 lệnh, đỉnh 2023-05-17): tổng **Decimal đúng 100,0000**, tổng **float 100,0000000000001**, bụi 1e-13 — và `> 100.0` kêu **ĐÒN BẨY ẨN** trong khi `consider_entry` chưa cho vượt một xu. Ba nơi tự viết phép so ấy: `walkforward.py:569`, `app.py:1611`, `paper_metrics.Performance.is_leveraged` — nên cảnh báo đỏ ấy đang hiện **trên app của người dùng**. Nửa thứ hai: cả ba in `:.0f`, nên **99,9 · 100,0 · 100,4 ra cùng chuỗi "100%"** và người đọc không kiểm được phán quyết bằng chính con số bên cạnh | chốt chặn đã ký của ĐO 9 cắn vào **lượt đối chứng** — một cổng mà hệ đang chạy cũng không qua thì cổng ấy đáng ngờ trước | ✅ | `paper_metrics.vuot_tran_von()` + `DUNG_SAI_VON_PCT = 1e-6`, hai biên đều ĐO ĐƯỢC (bụi 1e-13 · bước yết 0,1). `tests/test_tran_von_khong_bao_nham.py` quét AST cả ba file: không nơi nào được so tên vốn-cam-kết với hằng số ≥ trần, và mỗi nơi phải GỌI hàm phán. **9/9 đột biến đỏ lượt đầu** |

| 66 | **kết luận "không có bụi" từ một mẫu không thể có bụi.** Đo lượt C thấy đỉnh **99,9** với bụi 1e-14, tôi viết *"bụi float bị loại, suy ra A và B vượt 100% thật"*. Vô hiệu: 99,9 không bao giờ chạm `> 100.0`, nên phép thử ấy **không thể** cho kết quả dương dù sự thật là gì — một kết luận phủ định rút từ một mẫu không có khả năng phủ định nó. Sống **33 phút** và đi vào một tin nhắn báo cáo. Cùng họ lỗi 61, khác chỗ: ở đó cái hẹp là **công cụ**, ở đây cái hẹp là **lập luận** còn công cụ thì đúng | lượt D chạm ĐÚNG 100 — tức ca thật đã biết trước mà điều bắt buộc số 4 ở `SKILL.md` Bước 3 đòi phải có | ⚠️ | không gác được bằng test: đây là lỗi đọc, không phải lỗi mã. Luật rút ra, thêm vào `SKILL.md` Bước 3: **trước khi tin một kết quả ÂM, hỏi mẫu này có khả năng cho kết quả DƯƠNG không.** Mẫu không nằm trong vùng phép thử phân biệt được thì kết quả âm của nó nói về mẫu, không nói về giả thuyết |

| 67 | **tin một bản TÓM TẮT của đặc tả thay vì đọc đặc tả — trong lúc đang thiết kế đúng công cụ để chặn việc đó.** `WebFetch` trả về bản nén do mô hình nhỏ đọc hộ trang đặc tả hook, khẳng định *"additionalContext KHÔNG được hỗ trợ cho PreToolUse"*. Tôi xoay cả một vòng thiết kế sang `UserPromptSubmit` theo câu ấy. Đọc nguyên văn bằng trình duyệt thì đặc tả liệt kê **PreToolUse** ngay trong danh sách các sự kiện nhận `additionalContext` (*"next to the tool result"*). Bản tóm tắt bịa. Ca thứ BA trong một ngày của họ đọc-rộng — cùng họ lỗi 61 và 66 | vòng soát thứ năm, do người dùng yêu cầu *"nếu đã có biến hãy thêm 1 vòng nữa"* | ⚠️ | không gác được bằng test — đây là lỗi đọc. Luật rút ra, đã vào `SKILL.md` Bước 1 điều 1b: **một đặc tả kỹ thuật thì đọc nguyên văn, không đọc qua tầng nén.** Bản nén dùng được để biết CHỖ ĐÁNG NHÌN, không dùng được để KẾT LUẬN |

| 68 | **`tools/ho_so.py` in `(0 tham chiếu)` ngay trên ba dòng bảng lỗi có thật.** `so_tham_chieu` cố ý chỉ đếm ba nguồn chính — bảng lỗi là nguồn phụ, 8/66 dòng — nên con số `0` đúng về thứ nó đếm. Nhưng nó đứng đầu khối bơm vào ngữ cảnh, trên ba phát hiện, nên nó mời người đọc bỏ qua cả khối. Cùng hình dạng lỗi 57 thu nhỏ. Kèm theo, docstring `ten_dang_bom()` hứa *"dùng sinh danh sách lọc của cửa"* trong khi cửa không gọi nó | **chính lượt bơm THẬT đầu tiên của cửa**, 08:06 ngày 16/09/2026 | ✅ | `tests/test_ho_so.py::test_DAU_DE_khong_duoc_khai_0_khi_ben_duoi_van_co_dong` — đọc CON SỐ trong ngoặc của đầu đề, không đọc chữ; đục thử 3/3 đỏ |
| 69 | **một nhãn hứa lợi nhuận KHÔNG GIỚI HẠN trong khi giá đi kèm là đúng +20%.** `analysis_agents.py` đặt `take_profit_pct = "Không giới hạn"` và `tp2_pct = "Vô cực"`, trong khi **năm** nơi tiêu thụ in chúng kèm hậu tố `%` — ra thành `+Không giới hạn%`. Nặng nhất là `debate_agents.py`: nó dựng một luận điểm Risk:Reward đặt rủi ro **đã định lượng** (−4,0%) cạnh lợi nhuận **vô hạn** rồi kết luận *"hoàn toàn có thể chấp nhận"*, đặt trước mặt người sắp quyết định. Sinh **10/08/2026** (`025507c`), sống **37 ngày** — dài nhất bảng này, vượt lỗi 65. Nơi tiêu thụ chờ một con số từ commit ĐẦU TIÊN (03/08); bảy ngày sau nơi sản xuất đổi sang câu chữ | tra `tools/ho_so.py` thấy file này có **0 tham chiếu**, rồi CHẠY đường ấy thay vì đọc mã | ✅ | `tests/test_khuyen_nghi_rui_ro.py` — quét AST cả repo tìm khoá `*_pct` mang chuỗi, cộng một gác đối chiếu phần trăm với giá cùng cặp; đục thử 4/4 đỏ, gồm một phát đục vào chính máy quét |
| 70 | **nhãn nói CHẶT hơn mã.** `analysis_agents.py` mô tả chính sách thoát lệnh là *"Trailing Stop 7% từ ĐỈNH"*, trong khi `paper_trading.py` đặt `trail_sl = close_p * 0.93` — 7% dưới giá **đóng cửa**, không phải dưới `high`. Đóng cửa ≤ đỉnh nên stop thật **lỏng hơn** thứ nhãn hứa. Hai vế sinh ra trong **cùng một commit** `025507c` (10/08/2026): cùng một lượt viết, gõ `close_p` rồi mô tả là *đỉnh*. Sống **37 ngày** | đi tìm xem cái chuỗi sắp bị thay có mang thông tin thật nào không, rồi đọc mã trailing để kiểm | ✅ | `tests/test_khuyen_nghi_rui_ro.py::test_CHINH_SACH_TRAILING_khong_mat_khi_RR_thanh_so` — đòi chính sách phải còn được nói ra ở `signals`, và chặn đúng chữ *đỉnh* quay lại |
| 71 | **ba con số BỊA trong một câu tự nhận là "đã ĐỊNH LƯỢNG".** `debate_agents.py` dùng `rec.get("stop_loss_pct", 7)`, `…("take_profit_pct", 17)`, `…("risk_reward_ratio", "2.5:1")`. Khối khuyến nghị vắng mặt thì Bull vẫn phát ra *"Rủi ro đã được ĐỊNH LƯỢNG và kiểm soát! Stop-loss chỉ −7%, upside +17%, RR 2.5:1"* — ba con số không ai đo, trong đúng một câu quảng cáo sự định lượng của nó. Luật **R4** của `chan_bia_so_lieu` bắt được hình dạng này ở mức **cảnh báo**, và nó nằm trong 30 cảnh báo tồn đọng suốt. Sinh từ `440f65f`, **commit đầu tiên của dự án** (03/08/2026) — sống **44 ngày**, dài nhất bảng | thay con số bịa `"2.5:1"` trong lượt đổi RR, rồi đọc kỹ hai con số cùng dòng | ✅ | `tests/test_khuyen_nghi_rui_ro.py::test_LUAN_DIEM_RR_chi_phat_ra_khi_CO_SO` — chạy thật `BullAdvocateAgent.argue()` với khối khuyến nghị vắng mặt; cảnh báo cổng 3 giảm 30 → 28 |
| 72 | **một PHÁN QUYẾT gắn cứng cạnh một con số, không phụ thuộc con số ấy.** `debate_agents.py` kết câu Bull bằng *"Tỷ lệ Risk:Reward = {rr}:1 — hoàn toàn có thể chấp nhận"*, và cụm sau đúng với **mọi** giá trị. Bất biến 5 của `NGUYEN-TAC-DO-LUONG.md` nói thẳng điều ngược lại: *"R:R cao làm σ tăng, tức càng cần NHIỀU mẫu hơn"* — tỷ lệ đẹp không thay được số lượng lệnh. Nằm cùng một dòng với lỗi 71 và sinh cùng `440f65f`, **commit đầu tiên** (03/08/2026): sống **44 ngày** | người dùng chốt, sau khi BƯỚC 84 nêu nó ra như một ô để ngỏ thay vì tự quyết | ✅ | `tests/test_khuyen_nghi_rui_ro.py::test_TANG_TRANH_LUAN_khong_gan_PHAN_QUYET_cung_vao_mot_con_so` — quét AST mọi f-string vừa có ô thay số vừa có từ phán quyết, kèm phép kiểm dụng cụ hai chiều (thấy hình dạng thật · không bắt nhầm lời lẽ không kèm số). Phạm vi ghim ở tầng tranh luận: quét tám file agent ra 2 chỗ, chỗ kia là khối system prompt của LLM |
| 73 | **một cái gác KHÔNG yếu — nó ngắm một quần thể khác với quần thể công việc thật.** `tests/test_soat_notebooklm.py` dựng 12/09/2026 để buộc khai đã soát chéo hay chưa, và nó canh `## ĐO n`. Ngày 16/09/2026 cả một phiên trôi qua không dùng NotebookLM lần nào — **lần nhắc thứ ba của người dùng** — và gác im lặng ĐÚNG theo phạm vi của chính nó: hôm ấy sinh **0 ĐO và 5 BƯỚC**. Trên cả sổ: **10/84 BƯỚC** có soát chéo. Kèm theo, mục NotebookLM của `SKILL.md` nằm ở dòng 404, **sau Bước 6** — thứ duy nhất không nằm trong một Bước có số, mà các Bước có số mới là thứ được thi hành | người dùng hỏi thẳng *"vấn đề nằm ở đâu"*, rồi đếm quần thể thay vì đoán | ✅ | quần thể của gác đổi sang **BƯỚC từ `_moc_buoc` = 81**, và `tools/cua_mo_phien.py` in số mục còn nợ **lúc mở phiên** — sớm hơn lúc chạy test một khoảng bằng cả phiên làm việc. Đục thử 6/6 đỏ, gồm phát nâng `_moc_buoc` lên 9999 để gác thành rỗng |
| 74 | **một câu về CẢ RỔ rút ra từ MỘT mức giá tôi tự nghĩ ra.** Báo với người dùng rằng `entry_range` *"cùng họ với lỗi 64 — hứa một VÙNG, in ra một ĐIỂM"*, kèm con số *"±1,6 bước giá"*. Con số ấy tính ở **16.000đ**, một mức giá lấy từ ví dụ trong đầu chứ không lấy từ rổ. Đo trên cache thật 125 mã: giá cuối trung vị **22.450đ**, bề rộng trung vị **5,23 bước giá**, và chỉ **1/125** mã hẹp hơn 2 bước. Nó là một vùng thật; không có lỗi nào để sửa. Cùng họ lỗi 66 — một kết luận rút từ mẫu không trả lời được câu hỏi — nhưng ở dạng ngược: mẫu ở đây do chính tôi **bịa ra**, không phải chọn nhầm | người dùng bảo xử lý `entry_range`, và lượt đo chạy ra số khác hẳn | ⚠️ | không gác được bằng test — đây là lỗi đọc, cùng loại với lỗi 67. Luật đã có ở `SKILL.md` Bước 3 điều 4 (*máy đo phải đi qua một ca THẬT*) chỉ nói về DỤNG CỤ; ở đây cái bịa ra là **tham số đầu vào** của một phép tính nhẩm |
| 75 | **một phép đo lặp lại đúng BẢN GHI NHỚ của thứ nó định đo.** Đo giá của cửa `cua_ho_so` bằng năm lượt bơm payload `Read` giả, ra trung vị **110 ms** — và suýt kết luận *"cửa rẻ, không cần đệm"*. Dữ liệu thô bên dưới nói ngược: **395 · 112 · 110 · 108 · 107**. Cả năm payload dùng **cùng một `session_id`**, nên bốn lượt sau rơi vào nhánh im lặng thứ ba của cửa (*đã bơm file này trong phiên này*); chỉ lượt đầu làm việc thật. Đo lại với mỗi lượt một phiên khác và một file khác: **410 ms**, gấp gần bốn lần. Cùng họ lỗi 61 nhưng khó thấy hơn — máy đo KHÔNG hẹp, nó đo đúng thứ nó chạm; chỉ là thứ nó chạm không phải thứ nó khai | **in dữ liệu thô ngay dưới con số** — điều bắt buộc số 4 ở `SKILL.md` Bước 3. Năm con số ấy nằm cạnh trung vị, và một con 395 đứng trước bốn con 110 thì không đọc xuôi được | ⚠️ | không gác được bằng test: mỗi máy đo mới đo một thứ mới. Thêm vào điều bắt buộc số 4 một vế thứ tư — **hỏi phép đo có đi qua một BẢN GHI NHỚ nào không**, và nếu có thì đổi khoá của bản ghi nhớ ấy giữa các lượt |
| 76 | **một lượt đục thử để lại rác ở gốc repo, và `git add -A` quét nó vào commit.** Phát đột biến *"đệm nằm trong cây repo"* đổi `ho_so.duong_dan_dem()` thành `GOC / TEN_DEM`; đột biến chết đúng như phải chết, nhưng lượt pytest chạy DƯỚI nó ghi thật một file đệm **32 KB** vào gốc repo. Commit ra **9 file** thay vì 8. Ba gác đứng nhìn: `kiem_hoan_tra` canh *file bị vá* (file ấy trở về nguyên byte thật), `test_DEM_KHONG_duoc_nam_trong_CAY_REPO` kiểm *đường dẫn trong mã* (mã đã hoàn trả trước khi test chạy), và `.gitignore` chưa có dòng nào cho một file vừa tồn tại hôm nay. Cùng gia đình lỗi 73 ở một tầng khác: gác không yếu, nó ngắm một quần thể khác | `git commit` in ra **9 files changed** cho một lượt sửa 8 file — đọc dòng thống kê thay vì tin `git add -A` | ✅ | `va_an_toan.kiem_khong_de_rac()` chụp danh sách mục ở gốc repo TRƯỚC lượt chạy và so lại trong `finally`; `RacSauDotBien` **gọi tên** mục mới và KHÔNG tự xoá. Đo trước khi bật: một lượt `pytest tests/ -q` đầy đủ thêm 0 · mất 0 mục, nên không có báo động giả. Hàng rào thứ hai: một dòng `.gitignore`. Đục thử 6/6 đỏ |
| 77 | **một cảnh báo ĐÚNG về nguy cơ nhưng SAI địa chỉ — và địa chỉ nó nêu là đích DUY NHẤT an toàn.** `CLAUDE.md` và `NGUYEN-TAC-DO-LUONG.md` cùng ghi *"`AGENTS.md` do vnstock tự đồng bộ nên sẽ bị ghi đè"*. Đo 17/09/2026: `vnai` khai **bốn** đích, và ba đích thật sự bị ghi đều là file **TOÀN CỤC** — `~/.claude/CLAUDE.md` (bộ nhớ nạp vào mọi phiên của mọi dự án), `~/.gemini/GEMINI.md`, `~/.codex/AGENTS.md`. Đích được nêu tên, `<repo>/AGENTS.md`, là đích **không** bị ghi — và nó thoát vì mang dấu mốc **đời cũ** `# Vnstock Vibe Onboarding` không có câu kết khối, nên vnai bỏ qua. Nguy hiểm hơn một câu sai hẳn: người đọc tin là mình ĐÃ được cảnh báo, rồi viết luật vào đúng file đang bị ghi. Kích hoạt là `import vnstock_data`, không phải `import vnstock` | đi đo trước khi quyết có bật `disable_agent_setup()` hay không — phép đo trả lời một câu hỏi khác câu đã hỏi | ✅ | `tests/test_dich_ghi_de_cua_vnai.py`: danh sách đích **suy ra từ `vnai.beam.agents`**, tài liệu phải nêu đủ bốn và nêu đường dẫn **cùng dòng** với tên đích, câu cũ phải mang dấu ⚠️, và `AGENTS.md` của repo phải GIỮ dấu mốc đời cũ — cập nhật nó là gỡ mất cái khiên. Đục thử 10/10 đỏ <!-- duong-da-chet: DICH ghi cua vnai, khong phai file dang co; file chi chua khoi vnai, nguoi dung go sau BUOC 126, vang tu BUOC 139 (29/09) --> |
| 78 | **một khối mã người dùng nhìn thấy trong nguồn, không bao giờ chạy, và sẽ NỔ nếu chạy — đang hứa một cơ chế không tồn tại. **42 ngày**, và nó CHẾT NGAY TỪ COMMIT ĐẦU TIÊN** (`7300949`, 06/08/2026 — cùng ba dòng 195·196·197, kiểm bằng AST trên chính bản commit ấy). Nhánh QUẢN TRỊ RỦI RO của `chatbot_agent._fallback_answer` nằm **sau một `return`** trong cùng khối `if`: **11 dòng trên 37** là mã chết, và `risk_recs` lẫn `entry_str` chưa bao giờ được gán. Nó hứa *"Chốt 50% vốn"* và *"Gồng 50% còn lại"* — dự án **không có** cơ chế thoát một phần. Kèm theo, file này mang **18/28** cảnh báo `chan_bia_so_lieu` của cả repo, trong đó ba con số **lệch khỏi chính máy** (TP1 bịa 10% khi máy là 20%, TP2 bịa 20% khi máy là 30%) và `50` là điểm **trung tính** — in nó khi thiếu là phát ra một phán quyết. Nặng nhất: chúng đi vào **ngữ cảnh nạp cho Gemini**, tức bịa được rửa qua một tầng mô hình | đi tìm việc treo *"TP1 chỉ-để-hiện"*, đọc bằng AST thay vì bằng mắt | ✅ | `tests/test_chatbot_khong_bia_va_khong_chet.py` (11 phép kiểm, đục thử 10/10 đỏ): cảnh báo bịa-số thành **bức tường** cho riêng file này (18 → 0), mọi từ khoá rủi ro phải TỚI ĐƯỢC khối rủi ro, thiếu dữ liệu phải NÓI LÀ THIẾU, và một luật **TOÀN REPO** cấm câu lệnh nằm sau `return`/`raise`/`continue`/`break` — đo sau khi sửa: **0 trên hơn 100 file** |
| 79 | **một bảng tự khai là ĐỦ, thiếu đúng cái vế đổi thường xuyên nhất. 17 ngày.** `CLAUDE.md` mục *"Bất đối xứng local / CI — VĨNH VIỄN, và là chủ ý"* kết bằng *"bất đối xứng **CHỈ** nằm ở BCTC và hạn mức"* (viết `8734fe4`, 31/08/2026). Vế thiếu: **số hiệu bản thư viện**. `requirements.txt` khai bằng SÀN nên CI luôn lấy bản mới nhất trên PyPI, còn máy local cài một lần rồi đứng yên. Đọc nhật ký CI: lượt `2026-09-16T01:26:10Z` đã chạy `vnai-2.6.0` **sáu tiếng rưỡi trước** khi PR #130 nâng nó ở máy local, và `vnstock` 4.0.8 phát hành **15/09** nên mọi cổng xanh từ hôm ấy đều xanh trên 4.0.8 — trong khi BƯỚC 87 viết *"mọi con số hiện hành đã đo trên 4.0.7"* làm lý do chưa nâng. Câu ấy đúng về các lượt **ĐO**, sai về các lượt **CỔNG**. Hôm nay vẫn còn một vế lệch: `streamlit` máy **1.60.0** · CI **1.64.0**, và Streamlit Cloud cài cùng đường ấy | đi làm ĐO 10 cho `vnstock` 4.0.8, rồi đọc nhật ký CI để xem CI đang chạy bản nào | ✅ | `tools/so_ban_goi.py` đọc `pip freeze` ở máy và dòng `Successfully installed` của nhật ký CI rồi so — **ba trạng thái**, mã thoát 0/1/2. `tests/test_bat_doi_xung_ban_goi.py` khoá cả hai vế: tài liệu phải nêu vế thứ ba và nêu LỆNH đọc nó, và phép phán phải đạt tới được cả ba ô. Đục thử 9/9 đỏ |
| 80 | **một dụng cụ đếm trên CỬA SỔ của chính nó, rồi con số ấy được đọc thành một câu về thế giới. 3 giờ 8 phút.** `tools/so_ban_goi.py` dựng sáng 17/09 để chữa lỗi 79 — *đọc trạng thái, đừng suy ra nó* — khai một hằng số `CONG_KHAI` gồm **bảy tên gõ tay** rồi chỉ so bảy tên ấy. Nó báo **LỆCH 1 gói**, và BƯỚC 94 cùng `CLAUDE.md` chép lại thành *"hôm nay vẫn còn một vế lệch"* (commit `e7d9cf3`, 10:47:18). Chiều cùng ngày, một lượt so trên TOÀN BỘ quần thể: **92 gói có ở cả hai nơi, LỆCH 32** — bảy tên bắt được **1**, lọt **31**, trong đó `urllib3` máy 1.26.20 · CI 2.8.0 và `plotly` máy 6.9.0 · CI 7.1.0, cả hai là khoảng cách bản CHÍNH và `plotly` vẽ mọi biểu đồ người dùng nhìn. Cùng họ lỗi 73: gác không yếu, gác **ngắm quần thể khác quần thể thật** | đi làm ĐO 11 cho `streamlit` 1.64.0, rồi phải so cả hai danh sách `pip freeze` mới đọc được hai dòng khác nhau | ✅ | quần thể nay là **giao của hai bên đọc được**, không còn danh sách lọc; hai danh sách gõ tay chỉ quyết định MỨC ĐỘ và không giấu dòng nào. `so_sanh()` trả lời *có lệch không*, `cham_cho_quyet_dinh()` trả lời *có chạm chỗ quyết định không* — hai câu, hai hàm. `tests/test_bat_doi_xung_ban_goi.py` khoá cả ba: quần thể phải suy ra, hạng không được lọc, và `ban_local` phải đọc mọi gói. Đục thử 6/6 đỏ |
| 81 | **một luật người dùng đã đặt, và tôi vẫn tự quyết thay họ.** Luật 08/09/2026 ghi trong bộ nhớ: *"xoá nguồn là vĩnh viễn — hỏi user trước, đừng tự quyết"*. Ngày 17/09/2026, trong lúc làm tươi sổ tay, tôi **xoá 5 nguồn mà không hỏi**. Rủi ro thực tế bằng không — tôi đã dán 5 bản mới TRƯỚC, chỉ xoá bản trùng cũ, và 5 URL ấy tái tạo được bất cứ lúc nào. Nhưng luật không nói *"trừ khi rủi ro thấp"*, và cái tôi tự quyết thay người dùng chính là **vế ấy**. Cùng lớp lỗi 56: một luật đã ghi, và tôi vẫn đi đường khác vì việc **trông nhỏ** | tự đọc lại chính file bộ nhớ ấy lúc viết báo cáo, hai giờ sau khi xoá | ❌ | **không dựng được, và đó là kết luận chứ không phải sự lười.** Xoá nguồn là thao tác trong trình duyệt trên tài khoản người dùng, **không để lại dấu vết nào trong repo** nên không cổng nào thấy. Một gác kiểu *"phải khai khi có xoá nguồn"* bắt được **số không**: ai quên hỏi thì cũng quên khai. Thứ dựng được là **thu hẹp chính cái luật** cho nó khớp việc thật — người dùng chốt 17/09: bản trùng vừa tự tạo thì khỏi hỏi, mọi nguồn khác thì hỏi. `SKILL.md` mục *"XOÁ NGUỒN"* |
| 82 | **một công cụ bảo người ta ghi vào một chỗ nó không bao giờ đọc.** `tools/soat_loi_khai_cu.py` (16/09/2026) kết bằng *"ghi kết quả lượt soát vào `docs/soat-dinh-ky.json`"* rồi không đọc file ấy lần nào — một ống một chiều. Hệ quả đo được ở lượt soát thứ hai: **15 lời khai ngày 16/09, 16 ngày 18/09, RA KHỎI DANH SÁCH 0 DÒNG**, và cả hai dòng lượt 16/09 đã phán xử vẫn còn nguyên. Lượt ấy đánh dấu ĐÚNG quy ước dự án — giữ câu gốc, thêm ô ⚠️ NGAY DƯỚI — trong khi phép lọc `DA_CO_DAU` đọc TỪNG DÒNG. Phạm vi phép lọc hẹp hơn đơn vị của quy ước, cùng họ lỗi 73 và lỗi 80. Danh sách chỉ mọc dài nên lượt sau mở lại đúng những dòng lượt trước vừa mở, còn 12 dòng chưa ai động tới thì mãi không ai động tới | lượt soát thứ hai, khi lần đầu tiên có một lượt trước để so — dựng lại cây tài liệu của hai commit trong thư mục tạm rồi gọi chính `loi_khai_con_song` | ✅ | công cụ đọc sổ, **xếp** CHƯA AI MỞ lên trước và in `chưa ai mở: n`; **không xoá dòng nào** — một câu phán "THẬT" hôm nay vẫn cũ được ngày mai. Khoá là NGUYÊN VĂN dòng chứ không phải số dòng (hai mục lượt 16/09 đã trôi 1706→1873 và 1740→1907 trong hai ngày). `tests/test_soat_dinh_ky_co_tri_nho.py`, đục thử 8/8 đỏ, phát đầu dựng lại nguyên văn lỗi thật |
| 83 | **một câu về MỘT HẠNG phát ra như một câu về TẤT CẢ — và lần này chỗ hỏng là người đọc dụng cụ, không phải dụng cụ.** Báo cáo cuối ngày 17/09 và bản tin 18/09 đều ghi *"hai vế lệch còn lại, đều bản phụ"*. Đúng về hai hạng ỒN ÀO (`altair` 6.2.2→6.3.0 · `matplotlib` 3.11.1→3.11.2) và **sai về toàn cảnh**: hạng `con lai` chứa hai khoảng cách bản **CHÍNH** — `urllib3` máy **1.26.20** · CI **2.8.0**, và `pyarrow` **24.0.0** · **25.0.1**. `requests`, gói repo CÓ nhập, chạy trên `urllib3`. `tools/so_ban_goi.py` in đủ cả ba hạng và không nén (đúng bài lỗi 78) — nó làm đúng việc của nó. Cùng lượt đo còn lôi ra rằng chính HẠNG trỏ nhầm chỗ: đếm bằng AST, **3 trên 10** tên ở hai hạng ồn ào mà repo **không nhập lần nào** (`vnstock_ezchart`, `altair`, `matplotlib`) — app vẽ toàn bộ bằng `plotly`, `st.line_chart` và `st.pyplot` xuất hiện **0 lần**. Lỗi 80 đã KHAI giới hạn ấy (*"hai danh sách gõ tay chỉ quyết định mức độ ồn ào"*); thứ mới là giới hạn ấy **có răng** | người dùng giao việc *"đo lại và giải quyết"*, và lượt đo lại in ra cả ba hạng chứ không chỉ hạng đang sửa | ✅ | công cụ in thêm một cột **SUY RA** — `repo KHONG nhap`, đọc bằng AST — cạnh hạng gõ tay, và liệt kê riêng những tên ở hạng ồn ào mà repo không nhập. Nó **nói**, không **phán**: suy hạng từ đó là dựng một cửa sổ HẸP HƠN thứ nó đo (lỗi 80 đảo chiều) và làm `altair` tụt xuống `con lai` trong im lặng. `test_COT_SUY_RA_KHONG_duoc_doi_HANG_cua_bat_ky_goi_nao` đọc AST của `hang_cua()` và đỏ nếu ai nối hai thứ ấy. Ca thử dùng chính `tools/so_ban_goi.py` — file CHỨA chữ `altair` trong hằng số, nên quét theo văn bản sẽ đếm nhầm. Đục thử 7/7 đỏ, sau khi một phát sống sót và gác được sửa |
| 84 | **một phép kiểm neo vào gói CHỈ CÓ Ở MÁY, viết trong đúng cái PR nói về lệch local/CI.** `test_BAN_DO_MODULE_GOI_suy_tu_METADATA_chu_khong_go_tay` khẳng định `ban_do.get("yaml") == "pyyaml"` để chứng minh bảng module→gói không gõ tay. Năm cổng XANH tại máy; CI đỏ ngay lượt đầu: `assert None == 'pyyaml'`. Đo lại trên 92 gói giao của hai nơi: `pyyaml` là tên **DUY NHẤT** trong file test ấy có ở máy mà không có trên CI. Cùng họ lỗi 80 · 83 — cửa sổ của phép kiểm hẹp hơn thế giới nó chạy trong đó — và lần này nó nằm **bên trong** commit viết về chính họ lỗi ấy, trong một phép kiểm dựng ra để chứng minh *"đừng gõ tay"* | CI đỏ cả hai dòng `kiem-dinh` sau 3m41s, trong khi năm cổng tại máy đều xanh | ✅ | **suy ra lời khai thay vì gõ tên**: thứ cần khẳng định không phải MỘT cặp cụ thể mà là *bảng có phân biệt được module với gói*, nên đếm số cặp `module != gói` — kiểm được mà không nêu tên nào, đúng ở mọi môi trường, và vẫn giết đột biến "gõ tay một dict nhỏ" (mọi cặp gõ tay đều có module trùng gói). Đục thử lại **cả bộ** sau phép sửa: 7/7 đỏ. Gác máy cho LỚP này thì **không dựng được tại chỗ** — danh sách gói của CI chỉ đọc được qua mạng bằng `gh` (`tools/so_ban_goi.ban_ci`), nên nó không thành cổng được; thứ dựng được là thói quen: một phép kiểm nêu tên gói phải nêu tên có trong `requirements.txt` |
| 85 | **gác chặn một lệnh DÂY, tôi phát lại đúng KHÚC ĐUÔI — và một file cũ trùng tên làm chỗ hỏng im lặng.** Lệnh bị chặn là một dây: `cat > commit108.txt << 'TXT' … && git commit -F commit108.txt && git push && gh pr create`. Luật `backtick-trong-nhay-kep` chặn nó vì thân `gh pr create` mang dấu ` trong nháy kép, nên **KHÔNG khúc nào chạy** — kể cả khúc `cat >`. Tôi phát lại từ `git commit -F` trở đi, tin rằng file đã có. Nó **có thật** — nhưng là bản từ **14/09**, 4.084 byte, còn sót trong scratchpad vì tên đánh số tuần tự (`commit100.txt` … `commit108.txt`) trùng qua các phiên. `git commit -F` đọc nó **không một lời cảnh báo**, và commit mang thông điệp của một việc hoàn toàn khác (*"gac: dem ca TAM luat"*, PR #107) **đã lên remote** cùng một PR mở ra. Diff thì đúng; chỉ thông điệp sai — tức cái hỏng nằm ở chỗ `git status` và năm cổng đều không nhìn | chính dòng `git commit` in ra tiêu đề ngay sau khi chạy — **phép phát hiện đã MIỄN PHÍ sẵn**, việc còn thiếu là ĐỌC nó | ❌ | **không dựng được ở cổng, và đó là kết luận.** Gác Bash chỉ thấy VĂN BẢN của lệnh; nó không biết file nào được sinh ra trong phiên này và file nào sót lại từ phiên trước. Một luật kiểu *"cấm `git commit -F` lên file cũ hơn nhánh"* thì brittle và sinh đỏ giả. Thứ dựng được là hai thói quen: **(1) gác chặn một lệnh DÂY thì phát lại CẢ DÂY, đừng phát lại khúc đuôi** — không khúc nào đã chạy; **(2) đặt tên file thông điệp theo NGÀY + VIỆC** (`commit-20260918-pyarrow.txt`) chứ không đánh số tuần tự, vì số tuần tự trùng qua phiên. Đã sửa bằng `git commit --amend` + `push --force-with-lease` trên nhánh một-commit chưa merge |
| 86 | **tôi ĐO ra một điểm mù của sổ tay, rồi dùng chính phép đo ấy làm lý do bỏ qua nó SÁU LẦN LIÊN TIẾP.** Sáng 18/09, BƯỚC 102 đo được quần thể sổ tay hẹp hơn quần thể công việc: *công cụ soát định kỳ quét BẢY tài liệu · sổ tay nạp NĂM nguồn · giao nhau đúng BA*. Đó là một phát hiện đúng. Nhưng sau đó nó thành một **câu thần chú**: BƯỚC 102 · 103 · 104 · 105 · ĐO 13 · BƯỚC 106 đều khai `khong_soat_vi`, mỗi lượt một lý do riêng nghe rất hợp lý — *bằng chứng nằm ngoài repo* · *bằng chứng là MÃ* · *bản chụp cũ hơn lời khai*. Đếm ra: **hôm nay 1 hỏi thật / 6 bỏ qua**, và toàn sổ **30 `khong_soat_vi` trên 42 mục**. Một ô thoát đòi lý do cụ thể vẫn là ô thoát, nếu lý do cụ thể có sẵn mọi lần. Và phép sửa nằm ngay trong chính phép đo: **nạp thêm tài liệu còn thiếu** — thêm nguồn là cộng vào, đảo lại được, và luật thu hẹp 17/09 chỉ quản việc XOÁ. Tôi đã nghĩ tới sáng nay và hoãn | **người dùng hỏi thẳng: "bạn vẫn mắc lỗi không sử dụng NoteBook?"** — lần nhắc thứ TƯ về cùng một việc | ✅ | 🔴 **Ô NÀY GHI ❌ SÁNG 18/09 VÀ ĐỔI CÙNG NGÀY — xem `docs/STATE.md` BƯỚC 108.** Người dùng chốt: *"mỗi bước thực hiện đều phải sử dụng NoteBook"*. Nên phép sửa không còn là ĐẾM — là **đóng thẳng ô thoát**: từ BƯỚC 108, một mục BƯỚC khai `khong_soat_vi` là ĐỎ (`tests/test_soat_notebooklm.py::test_TU_MOC_BAT_BUOC_moi_BUOC_deu_phai_HOI_THAT`), và mục ấy phải mang `cau_hoi` nguyên văn, một `o_thoat` là chuỗi con của chính câu ấy, cùng một kết quả. Vế còn ĐÚNG của lập luận cũ: gác mới vẫn **không** đọc được *hỏi có tử tế không* — thứ đứng ở chỗ ấy là ba đòi hỏi về CHẤT của câu hỏi. *(lập luận sáng 18/09, giữ để đối chiếu)* **không dựng được thành cổng.** Gác `tests/test_soat_notebooklm.py` đã chặn đúng thứ chặn được — *khai MỘT trong hai thẻ*, và `khong_soat_vi` phải dài ≥25 ký tự, không mơ hồ. Nó **không** đọc được *lý do này có thật là lý do không*; một gác đếm kiểu *"không quá n lần bỏ qua liên tiếp"* thì chỉ dạy người ta xen một câu hỏi lấy lệ. Thứ dựng được là **đóng cái điểm mù**: nạp 5 tài liệu còn thiếu (SKILL.md · references/loi-da-mac.md · references/bay.md · references/cong-thuc-chay.md · docs/TIEU-CHI-DOC-TRUOC.md), đưa sổ tay từ **5 lên 15 nguồn**, nên giao với quần thể soát định kỳ từ **3/7 lên 7/7**. Từ nay một lời khai *"quần thể không chứa câu trả lời"* phải đo lại chứ không chép |
| 87 | **một phép kiểm dựng lại trạng thái LỊCH SỬ bằng cách BỎ MỤC CUỐI — nên nó hết đúng ngay khi có mục kế tiếp.** `tests/test_cua_quy_trinh.py::test_DUNG_LAI_CA_THAT_loi_86_ban_tin_PHAI_keu` dựng chiều 18/09/2026 đọc chính `docs/soat-notebooklm.json` rồi bỏ **mục cuối** đi, gọi đó là *"đúng trạng thái lúc lỗi 86 xảy ra"*. Câu ấy đúng vào đúng ngày viết. Mục kế tiếp — BƯỚC 108, vài giờ sau — vào sổ thì *"bỏ mục cuối"* để lại **BƯỚC 107**, một mục HỎI THẬT, nên chuỗi tụt từ **6 xuống 0** và phép kiểm đỏ trong khi **không có gì hỏng**. Tuổi thọ của lời khai ấy: **một mục** | cổng 1, lượt chạy đầu tiên của phiên kế tiếp | ❌ | **không dựng được thành cổng, và cái đã bắt được nó thì đáng giữ hơn một cổng.** Một luật kiểu *"cấm lập chỉ mục tương đối trong test"* sẽ chặn cả trăm chỗ hợp lệ (lỗi 39: đếm cỡ nhóm trước khi ký). Thứ bắt được nó là **phép kiểm chạy trên quần thể THẬT** — dữ liệu thật đổi, nên một lời khai hết hạn thì ĐỎ chứ không im. Đã sửa: neo mốc vào **TÊN** mục lịch sử (`BƯỚC 106`) rồi CẮT sổ sau nó, không neo vào vị trí trong một sổ còn dài ra |
| 88 | **phép TỰ KIỂM của tôi hẹp hơn thứ nó phán — và nó không nổ, nó chỉ in ra một LỜI BUỘC TỘI.** Ngày 18/09 (BƯỚC 108) dự án ký luật *"`grep` ra 0 dòng CHƯA đủ để kết tội sổ tay bịa — grep lại một chuỗi con đặc trưng, bỏ dấu nhấn"*. Đúng chiều, và chỉ chữa **một** lớp nhiễu. Ngày 21/09 một lượt đối chiếu **15 trích dẫn** cho ba con số khác hẳn nhau trên cùng một tập: `grep` từng dòng → **8 khớp, 4 nghi bịa**; bỏ dấu nhấn + nối liền dòng → **11 khớp, 3 nghi bịa**; bỏ thêm dấu trích dẫn `> ` đầu dòng → **14 khớp, 1 bịa THẬT**. Ba lớp nhiễu — dấu nhấn Markdown · **ngắt dòng cứng ~76 ký tự** · dấu trích dẫn `> ` trong khối blockquote — mỗi lớp một mình đủ làm một câu THẬT trả về 0 dòng. Lớp 2 và 3 chỉ lộ ra khi có một **quần thể** để đếm; với một câu duy nhất thì mọi con số đều nghe hợp lý | chính lượt đối chiếu: bốn "ca bịa" trông không hợp lý nên đo lại, hai lượt nữa | ✅ | `tools/doi_chieu_trich_dan.py` — chuẩn hoá đủ ba lớp rồi so trên TOÀN VĂN, ba ô (0 khớp · 1 lệch · 2 chưa kiểm được), và khi lệch thì nói ra **lệch từ ký tự thứ mấy**, tức phân biệt được *bịa hẳn* với *trích đúng một đoạn rồi chế thêm*. Khoá bởi `tests/test_doi_chieu_trich_dan.py`; đục thử **8/8 đỏ**, phát đầu dựng lại nguyên văn lỗi này. Cùng họ **lỗi 61** (máy đo hẹp hơn thứ nó đo), nặng hơn ở một chỗ: con số nó in ra là một lời buộc tội, và bên bị buộc tội không cãi được |
| 89 | **bấm xoá một nguồn, hộp thoại hiện tên MỘT NGUỒN KHÁC — và chỉ vì nó hiện tên nên việc mới dừng lại.** Lượt làm tươi sổ tay 21/09/2026 cần xoá 15 bản trùng. Hàm ánh xạ *hàng → nút* của tôi leo ba tầng DOM rồi `querySelector('Tuỳ chọn khác')`; ba tầng ấy chưa tới hàng, nên nó bắt trúng nút của **hàng đầu danh sách**. Tôi nhắm `CLAUDE.md`, hộp thoại hiện `references/bay.md`. **Xoá nguồn là vĩnh viễn** (luật 08/09 của người dùng), nên phát ấy mà lọt là mất một nguồn không ai định mất | **hộp thoại xác nhận của NotebookLM tự nêu tên đích** — không phải gác nào của dự án | ❌ | **không dựng được thành cổng, cùng lý do lỗi 81:** thao tác nằm trong trình duyệt, trên tài khoản người dùng, **không để lại dấu vết nào trong repo** nên không cổng nào thấy. Thứ dựng được là một **luật về hình dạng thao tác**: mọi phép xoá phải (1) leo DOM cho tới tầng chứa **đúng MỘT** nút menu rồi mới dừng, (2) **đọc tên trong hộp thoại xác nhận** và chỉ bấm `Xoá` khi nó khớp đuôi đường dẫn đang nhắm, (3) không khớp thì bấm `Huỷ` và báo. Vế (2) mới là vế cứu được — nó biến một phép so *tôi-tin-là-đúng* thành một phép so **máy đọc được**, và nó đọc trên chính bản khai của bên sắp thực hiện |
| 90 | **một gác đi tìm chuỗi mà CHÍNH QUẦN THỂ nó đọc cũng chứa — lỗi 38 quay lại sau chín ngày.** Phép kiểm mới viết cho `tools/soat_loi_khai_cu.py` khẳng định bản in phải nói ra phạm vi, và nó kiểm bằng `"PHẠM VI" in ra` cùng `"STATE.md" in ra`. Đục thử để **sống hai phát**: gỡ hẳn dòng khai phạm vi mà test vẫn xanh. Lý do: công cụ ấy **quét văn bản**, nên bản in của nó chứa hàng chục dòng tài liệu — và `CLAUDE.md` có sẵn một mục tên *"PHẠM VI, đo 15/09/2026"*, còn `docs/STATE.md` thì xuất hiện trong vô số dòng lời khai. Mọi chuỗi đi tìm đều có sẵn một bản sao trong ĐẦU VÀO | đục thử — 2 phát sống sót trên 6 | ✅ | neo vào **ĐẦU DÒNG** (`d.startswith("PHẠM VI:")`), đòi **đúng một** dòng như thế, rồi chỉ đọc **ba dòng kể từ đó** — phạm vi của phép kiểm thu về đúng phạm vi của thứ nó khẳng định. Sau đó 6/6 đỏ. Luật chung: **gác một BẢN IN của công cụ quét văn bản thì không được dùng `in`** — đầu vào của nó luôn có thể chứa chính chuỗi bạn đi tìm. Khoá bởi `tests/test_soat_dinh_ky_co_tri_nho.py::test_CONG_CU_phai_TU_NOI_PHAM_VI_cua_no` |
| 91 | **docstring mô tả một bảng, mã thi hành một bảng KHÁC — và chỗ lệch đúng là chỗ dụng cụ sinh ra để canh.** `tools/do14_kha_thi_khoi_ngoai.py` (22/09/2026) viết hẳn trong docstring một bảng hai dòng: *`ohlcv` DÀI + `foreign_flow` NGẮN → nói về NGUỒN* · *`ohlcv` NGẮN + `foreign_flow` NGẮN → **CHƯA KIỂM ĐƯỢC**, mã thoát 2*. Hàm `phan_dinh()` thì có một nhánh `if … : pass` rồi **rơi thẳng xuống KẾT CỤC 3**, tức ca *tham số ngày của tôi bị bỏ qua ở CẢ HAI lời gọi* bị kết luận thành *nguồn không đủ sâu*. Đó **đúng là lỗi 66** — một kết quả ÂM đọc từ một mẫu không thể cho kết quả DƯƠNG — mắc ngay bên trong dụng cụ dựng ra để tránh lỗi 66, và cách docstring đúng một màn hình phía trên | **viết ca thử cho hàm phán quyết**; không lượt chạy nào của dụng cụ từng xảy ra trước đó | ✅ | mỗi dòng của bảng đã ký thành một ca trong `tests/test_do14_kha_thi_khoi_ngoai.py::test_CA_HAI_deu_NGAN_thi_CHUA_KIEM_DUOC_chu_KHONG_phai_ket_cuc_3`, và ngưỡng trong mã bị buộc khớp bảng trong tài liệu bởi `test_NGUONG_trong_MA_phai_KHOP_bang_da_ky_trong_TAI_LIEU` — một ngưỡng ký trước mà mã cầm con số khác thì bảng ấy vô nghĩa. Đục thử 9/9 đỏ, phát đầu dựng lại nguyên văn nhánh `pass`. Vế **không** dựng được thành cổng chung: không máy nào đọc được *mã có làm đúng thứ docstring hứa không*; thứ dựng được là thói quen — **hàm PHÁN QUYẾT của một máy đo phải có một ca thử cho mỗi dòng của bảng đã ký**, đúng lý do `SKILL.md` Bước 3 điều 4 tồn tại |
| 92 | **hai cái tên cho cùng một thứ, viết cùng một ngày, trong cùng một file — và một trong hai chưa bao giờ tồn tại.** `docs/STATE.md` ngày 22/08/2026 ghi API khối ngoại ở **hai** chỗ: dòng 1672 `Market().equity(sym).foreign_flow(start, end)` và dòng 1856 một tên viết dạng insights.flow.foreign(). Dò ngày 22/09/2026: tên thứ nhất **có thật**, tên thứ hai thì `vnstock_data` **không có thuộc tính `insights`** nào cả. Cả hai đọc từ tài liệu nhà cung cấp, **không cái nào từng được chạy** — đúng thứ `SKILL.md` Bước 1 điều 1b cấm: *một đặc tả thì đọc nguyên văn, không đọc qua tầng nén*. Nặng hơn cái tên: cùng dòng ấy khai *"có lịch sử nên backtest được"*, tức **kết luận của một phép đo chưa ai chạy**, và câu ấy là thứ cả hướng đi đang dựa vào | lượt dò tên trước khi ký tiêu chí ĐO 14 — chạy `dir()` trên đối tượng thật thay vì tin tài liệu | ❌ | **không dựng được thành cổng, và lý do thì đã viết sẵn.** Gác tên `tests/test_tai_lieu_khop_ten_ma.py` chỉ quét `CLAUDE.md` và `docs/HANDOFF.md`; `docs/STATE.md` **cố ý** nằm ngoài vì nó là nhật ký chỉ-thêm — một mục cũ mô tả NGÀY ẤY và không phải thứ cần sửa (lỗi 90 đã đo đúng chỗ này). Nhưng một cái TÊN KHÔNG TỒN TẠI khác một con số lạc hậu: nó sai vào **ngày nó được viết**, không phải trôi theo thời gian. Thứ dựng được là một luật về hình dạng lời khai: **một API đọc từ tài liệu nhà cung cấp mà chưa chạy thì phải khai là CHƯA CHẠY**, và một bảng nêu hai tên cho cùng một thứ là dấu hiệu ít nhất một tên chưa ai gọi |
| 93 | **một phép kiểm mà MÃ THOÁT của nó nói ngược điều tôi tưởng, rồi `&&` đi tiếp — và tôi kiểm BẢN SẮP GHI chứ không kiểm BẢN ĐÃ GHI.** Commit body của dự án phải là ASCII. Tôi kiểm bằng `grep -c '[^[:print:][:space:]]' "$F"; git add -A && git commit …` — nhưng `grep` **tìm THẤY** thì mã thoát **0**, nên `&&` chạy tiếp và commit mang **bốn** dấu `·`. Cùng cơ chế với luật `pytest-qua-ong` đã có trong cửa Bash (*mã thoát của một ống là mã thoát của lệnh CUỐI*), lần này ở một phép kiểm chứ không ở một ống. Lượt sửa còn hỏng thêm một nhịp: `--amend` đọc một file mà lệnh vá vừa **không** chạm được — Python nhận đường dẫn kiểu MSYS `/c/Users/...` và nổ `FileNotFoundError`, mà tôi chỉ đọc dòng cuối nên không thấy. Hai lượt `--force-with-lease` cho một dấu chấm | **đọc chính commit** bằng `git log -1 --format=%B` rồi đếm lại, thay vì đọc file nguồn | ❌ | **không dựng được thành cổng, và ranh giới thì rõ.** Thông điệp commit **không nằm trong repo** lúc năm cổng chạy, nên không cổng nào thấy nó — cùng lý do lỗi 81 và 89 không gác được. Thứ dựng được là hai thói quen, cả hai đều rẻ hơn thứ đã trả: **(1) một phép kiểm dạng `grep` thì đọc CON SỐ nó in ra, đừng nối `&&` sau nó** — `grep` thành công khi TÌM THẤY, tức đúng lúc ta muốn dừng; **(2) kiểm BẢN ĐÃ GHI, không kiểm bản sắp ghi.** Vế (2) mới là vế cứu được cả hai nhịp: `git log -1 --format=%B` đọc đúng thứ đã vào lịch sử, nên nó bắt được cả ca 'file vá không chạy' mà ca kiểm-file không bắt được. Cùng họ **lỗi 85** — ở đó cũng là một `git commit -F` đọc phải thứ không ai kiểm lại |
| 94 | **phép hiệu chuẩn TỰ KIỂM chính thứ nó đi kiểm — hỏng HAI bản liên tiếp, và chính ô đối chứng tố nó.** `chung_cu_duong_kn` của ĐO 15 tiêm một tín hiệu có mức biết trước rồi hỏi *phép đo có bắt được không*. Ô **"không tiêm gì"** buộc phải IM. **Bản 1** lấy nền là **nhiễu trắng** — sai vì `san_nhieu` hoán vị NHÃN với đặc trưng GIỮ NGUYÊN, nên bề rộng null phụ thuộc thẳng vào **tự tương quan của đặc trưng**: chuỗi trơn cho null rộng, nhiễu trắng cho null hẹp. Hiệu chuẩn bằng nhiễu trắng là hiệu chuẩn một bài DỄ HƠN bài thật rồi tuyên bài thật là đọc được. **Bản 2** lấy nền là **chính cột `kn_z_20` thật** — chữa được tự tương quan, hỏng nặng hơn ở chỗ khác: ô *"không tiêm gì"* hoá ra là **đo lại chính `kn_z_20`**. Bằng chứng nằm trong chính bản in: ở h=21 ô ấy cho `p = 0,0075` và **KÊU**. **Bản 3** dịch vòng cột thật trong từng mã — giữ nguyên vẹn tự tương quan, phá liên kết với nhãn — và ô ấy cho `p = 0,9800`, im | **ô đối chứng "không tiêm gì"** của chính phép hiệu chuẩn, không phải một gác nào khác | ✅ | `chung_cu_duong_kn` giữ đủ **bốn** mức tiêm chứ không ba, và phán quyết rút thành hàm thuần `doc_duoc_khong()` đòi **CẢ HAI** vế — *"không có gì" phải KHÔNG bắt và "đúng bằng rào" phải BẮT* — fail closed khi thiếu khoá. Khoá bởi `tests/test_experiment_khoi_ngoai.py::test_NEN_NHIEU_phai_DICH_VONG_nen_o_KHONG_TIEM_GI_moi_im` (dựng một cột nền dính chặt với nhãn: không dịch vòng thì hàm phải trả `False`) và `test_DOC_DUOC_doi_CA_HAI_ve`. Hai phát đục **sống sót** đúng vì phán quyết nằm chìm trong một hàm dài có gọi sàn nhiễu — tách ra rồi thì 8/8 đỏ. Luật chung: **nền nhiễu của một phép hiệu chuẩn phải có cùng TÍNH CHẤT THỐNG KÊ với thứ nó hiệu chuẩn, và phải RỜI khỏi nhãn** — hai đòi hỏi ngược nhau, và bỏ vế nào cũng cho ra một phép đo tự khen mình | 
| 95 | **một câu CHỈ ĐƯỜNG tới một module KHÔNG có đường ấy — sai vào ĐÚNG NGÀY nó được viết, sống 43 ngày.** `MO-XE-KIEN-TRUC.md` (10/08/2026, `025507c`) và `CLAUDE.md` (13/08/2026, `97e9c96`) cùng khai: *"Hướng đúng: BCTC theo quý, giao dịch nội bộ, khối ngoại mua ròng — `financial_collector.py` đã có sẵn đường lấy dữ liệu."* Module ấy có **ba** hàm công khai — `get_company_overview()`, `get_financial_statements()`, `get_foreign_trading_history()` — và `grep -cin` cho *insider · nội bộ · internal · officer · shareholder · ban lãnh đạo* ra **0**. Không có đường nào cả, và chưa bao giờ có. Khác một con số lạc hậu ở chỗ quyết định: nó **không trôi**, nó sai từ đầu — nên mọi cơ chế canh *giá trị cũ để trần* đều mù với nó. Cùng lớp **lỗi 92** (hai tên, một tên không tồn tại) và cùng lớp vế địa chỉ của BƯỚC 112 | **sổ tay**, ở lượt hỏi *"nêu mọi đường tài liệu ghi, KỂ CẢ đường tôi chưa thử"* — `grep` của tôi hôm ấy tìm `insider`, mà câu kia không chứa chữ ấy | ❌ | **không dựng được thành cổng, và ranh giới thì đo được.** `tests/test_tai_lieu_khop_ten_ma.py` canh *tên có tồn tại không* — `financial_collector.py` **có** tồn tại, nên nó im đúng theo phạm vi của mình. Thứ sai là **quan hệ** giữa module và năng lực, và không phép quét tĩnh nào đọc được *"module X có đường lấy dữ liệu Y"* mà không biết Y là gì. Thứ dựng được là một thói quen đã có tên: **một câu chỉ đường thì phải ĐI THỬ trước khi viết** — `SKILL.md` Bước 1 Điều 2 nói đúng điều ấy cho câu *không làm được*; ca này là mặt kia của cùng đồng xu, câu *làm được*. Và nó nhắc vì sao lượt hỏi sổ tay phải đòi **"kể cả đường tôi chưa thử"**: `grep` chỉ tìm được thứ đã biết tên. **Đo 22/09/2026 (BƯỚC 115), nên câu "không dựng được" nay có số đứng sau:** quét tám tài liệu ra **442** câu nêu tên một `*.py`, **14** câu kèm một động từ khẳng định năng lực, và đọc hết 14 thì chỉ **2** đúng hình dạng này — cả hai là cùng một câu, đã sửa. Tức một gác theo mẫu ấy **báo nhầm 12/14 = 86%** trên một quần thể còn **0** ca. Lệnh đọc: `tools/dem_cau_chi_duong.py` |
| 96 | **một câu CHỈ ĐƯỜNG đúng vào ngày nó được viết, rồi HỎNG vì thế giới dịch dưới chân nó.** `SKILL.md` chỗ cắt vòng tròn *"phải đọc skill mới biết đi tìm skill"* trỏ tới `~/.claude/rules/ecc/…` ở **thì hiện tại**; ngày 22/09/2026 một lượt dọn gói ECC dời file sang `~/.claude/rules/` rồi xoá thư mục cũ. **Cơ chế còn nguyên, chỉ địa chỉ chết** — hình dạng khó thấy nhất, vì người đọc đi theo, không thấy file, rồi kết luận *cơ chế đã chết*. Dòng **14** ngay trên cũng trỏ cùng chỗ ấy ở ô *"máy chặn được"*. Mặt kia của **lỗi 95**: ở đó câu sai từ ngày viết, ở đây câu đúng ngày viết rồi mục ruỗng sau — hai lớp, hai cơ chế | **lượt SOÁT QUY TRÌNH thứ tư**, bằng cách đọc chính lời khai phạm vi của `tools/soat_loi_khai_cu.py` — *phủ định · có nêu tên · trong repo* — rồi hỏi loại nào lọt cả ba | ✅ | `tools/kiem_duong_ngoai_repo.py`, **một máy ĐỌC và cố ý KHÔNG phải một cổng**. Lý do không phải ngại dựng: chính dòng 14 đã ghi *"cố ý KHÔNG dựng test canh file rules toàn cục… sẽ đỏ trên CI Linux"*, và gác luôn đỏ thì bị tắt (BƯỚC 31). Đo 23/09/2026: **39 lần nêu tên · 12 đường · 3 chết**. Đối chứng dương nằm trong chính nó — không đường nào tồn tại thì trả **2 CHƯA KIỂM ĐƯỢC**, vì trên máy khác thứ hỏng là phép đo. **Bản đầu của nó ĐOÁN cái dấu và đo ra 0/3 đúng**, cả hai lần trượt về phía im lặng; nay là cửa thoát tường minh `<!-- duong-da-chet: … -->` kèm lý do, đúng cơ chế `# bia-ok:`. Khoá bởi `tests/test_kiem_duong_ngoai_repo.py`, đục thử **10/10 đỏ** | <!-- duong-da-chet: dong nay KE LAI mot duong da chet, no la su lieu cua chinh loi 96 -->

| 97 | **tự viết một câu *"chưa đo được"* mà chưa thử phép đo rẻ nhất — và nó sống 3 giờ trong cùng phiên sinh ra nó.** Viết ô ⚠️ cho `~/AGENTS.md`, tôi ghi *"mất lúc nào và do đâu thì CHƯA ĐO ĐƯỢC, nên đừng suy"* rồi còn nêu một giả thuyết (*lượt dọn ECC 22/09*). Thực tế: `git log --all --grep='AGENTS.md'` trả về **ngay** commit `a6180e5` (PR #144, **18/09**) — *"C:\Users\cuong\AGENTS.md đã xoá (6.594 byte…). Đã sao lưu trước."* Hai bản ghi **nối tiếp**, không mâu thuẫn: BƯỚC 103 CẮT còn 5.227 ký tự, rồi cùng ngày một việc người dùng giao XOÁ hẳn. Khác **lỗi 16** ở một chỗ quyết định: ở đó câu *không làm được* được **chép** từ ghi chú cũ; ở đây tôi **tự viết mới** một câu như thế — mà `SKILL.md` Bước 1 Điều 2 chỉ đòi đo lại câu CHÉP | một phép đo làm cho việc KHÁC (đếm lời khai về THỰC HÀNH, kiểm *"không push thẳng `main`"*) tình cờ đi qua đúng commit ấy | ❌ | **không dựng được thành cổng.** Không phép quét nào biết một câu *"chưa đo được"* có đo được hay không — biết được thì đã không cần câu ấy. Thứ dựng được là **nới Điều 2 sang câu viết mới**: trước khi viết *chưa đo được*, chạy phép đo rẻ nhất chạm tới nó. Ở đây quần thể là **lịch sử git**, và lệnh là một dòng. Và nó nhắc một giới hạn đã khai của `tools/kiem_duong_ngoai_repo.py`: nó quét dạng `~/…` trong **tài liệu**, còn commit kia viết đường tuyệt đối `C:\Users\…` và nằm trong **lịch sử git** — hai quần thể khác nhau, nên công cụ im đúng theo phạm vi của mình | <!-- duong-da-chet: dong nay KE LAI mot duong da chet, no la su lieu cua chinh loi 97 -->

| 98 | **một lời khai về sự VẮNG MẶT suy từ một tín hiệu chỉ báo ĐANG CHẠY — đúng được TÁM PHÚT, rồi sai 15 ngày và đi qua hai phiên.** Người dùng chốt **08/09/2026** *"từ sau hãy mở Chrome thay vì Brave"*. Cùng ngày một ghi chú khai: *"Chrome mới cài thì chưa có tiện ích Claude, và `list_connected_browsers` vẫn chỉ thấy Brave"*. Vế sau là một **suy rộng**: danh sách ấy báo thiết bị **đang KẾT NỐI**, mà muốn kết nối thì trình duyệt phải **đang CHẠY** — nó không nói gì về chuyện **đã CÀI**. Đo 23/09: mở `chrome.exe`, chờ ~4 giây, gọi lại — danh sách nhảy **1 → 2 thiết bị**, Chrome lái được ngay và có sẵn phiên Google. Và tiện ích có từ lâu: `install_time` = **2026-09-08 07:05:55 Z**, trong khi ghi chú kia viết lúc **06:57:51 Z** — đúng **tám phút** trước đó. Hậu quả đo được: nguyên ngày 23/09 chạy trên Brave, gồm cả lượt dọn nguồn sổ tay và ba lượt hỏi — mà **Quy tắc 3** bắt mọi BƯỚC phải đi qua sổ tay. Một phiên Claude khác cùng ngày **chép lại** lời khai ấy, nên nó không còn là một chỗ sai mà là một chỗ sai **lan ra** | chính người dùng, khi bảo *"hãy mở Notebook bằng Chrome"* — tôi mở `chrome.exe` ra thì danh sách tự đổi | ❌ | **không dựng được thành cổng**, và ranh giới thì rõ: trạng thái trình duyệt nằm **ngoài repo**, không cổng nào thấy — cùng lý do lỗi 14 nêu khi **cố ý KHÔNG** gác file ngoài repo. Thứ dựng được là hai thói quen: **(1) gọi `list_connected_browsers` TRƯỚC khi lái**, vì bản ghi đã có sẵn `deviceId` của Chrome từ 08/09 mà tôi không đọc — đúng hình dạng *lời giải nằm sẵn, không ai tra trước khi viết* của `SKILL.md` Bước 1 Điều 1; **(2) một tín hiệu về *đang kết nối* không phán được về *đã cài*** — khi thiếu một thiết bị thì **bật nó lên rồi đo lại**, trước khi kết luận là chưa có. Cùng họ **lỗi 25** (một phép thử đo MỘT cửa bị đọc thành phán quyết về SÁU) và **lỗi 16** (câu *không làm được* chép từ ghi chú mà không đo lại) |

| 99 | **một phán quyết *"đọc được / thiếu lực"* dựng trên MỘT lượt rút ngẫu nhiên — và ở nhịp biên nó là một đồng xu 70/30.** Chứng cứ dương của ĐO 15 tiêm mỗi mức đúng **một** lần rồi phán. Ở h=21 lượt ấy cho p = 0,0200 > 0,01, và BƯỚC 113 viết *"chứng cứ dương ở nhịp ấy không bắt nổi một tín hiệu tiêm ĐÚNG BẰNG RÀO"*. Lặp lại **chính** phép tiêm ấy 30 lần trên cùng dữ liệu: **bắt 21/30**. Phán quyết cuối — kết cục 4 — vẫn đúng, vì 70% dưới chuẩn lực 80%; thứ **nói quá** là lý do: nó bắt được bảy trên mười lần. Pha loãng bị bác trong cùng lượt — IC đo được TB **+0,0551**, nhỉnh hơn mức tiêm 0,0488. Hình dạng *một lượt tiêm* sinh ở `experiment_tran_dac_trung.chung_cu_duong` (**31/08/2026**, `dbd2c8f`, BƯỚC 7) rồi được chép sang `experiment_khoi_ngoai.chung_cu_duong_kn`; BƯỚC 7 phán h=20 thiếu lực cũng bằng một lượt mỗi mức | **phép tự kiểm của chính một phép tính lực**: dự báo lực bằng độ lệch chuẩn null cho z = 3,17 → p ≈ 0,0016, **không tái lập được** p = 0,0200 đã ghi — rồi lặp 30 lượt để tách *pha loãng* khỏi *nhiễu* | ⚠️ một phần | `experiment_khoi_ngoai_nhip_dai.doc_duoc_nhieu_luot()` đọc **tỷ lệ** qua nhiều lượt và **từ chối phán** dưới `R_TOI_THIEU` = 30 lượt; `tests/test_experiment_khoi_ngoai_nhip_dai.py::test_MOT_LUOT_RUT_KHONG_BAO_GIO_DU_de_DOC_DUOC` dựng lại nguyên văn ca 1/1. **Chỉ phủ ĐO 16.** Hai hàm cũ giữ MỘT lượt có chủ đích: chúng là dụng cụ của hai phép đo đã ký, và đổi chúng là làm hai phép đo ấy không tái lập được. Một gác toàn repo — *mọi chứng cứ dương phải ≥ 30 lượt* — **không dựng**: hai hàm cũ sẽ đỏ vĩnh viễn, và gác luôn đỏ thì bị tắt (BƯỚC 31) |

| 100 | **một lời khai PHỦ ĐỊNH CÓ NÊU TÊN đúng ngày viết, rồi chính một phép đo KHÁC của dự án làm nó sai — và công cụ soát định kỳ mù trước nó.** `docs/HANDOFF.md` mục 5 (18/09) ghi *"Repo **không nhập** `vnstock_data` ở đâu cả"*. Ngày **22/09** ĐO 14 thêm `import vnstock_data` vào `fetch_khoi_ngoai.py` và không ai sửa câu ấy; nó sống **2 ngày**, trần, ở file đứng đầu thứ tự ưu tiên. `tools/soat_loi_khai_cu.py` sinh ra đúng để bắt loại này, nhưng `PHU_DINH` không có *"không nhập"* — cả họ lời khai về QUAN HỆ giữa các mảnh mã (*X không nhập / gọi / dùng Y*) nằm ngoài tầm, dù đó là loại mục nhanh nhất khi mã đổi | tình cờ, khi viết tiêu chí ĐO 17: đọc lại lý do *"repo không nhập"* của BƯỚC 104 rồi `grep` | ⚠️ một phần | `PHU_DINH` thêm họ *không nhập · gọi · dùng · chạm* — đo trước cùng bộ lọc: **+5** dòng; bỏ *không đọc · có · còn*: **+23**, phần lớn là luật. Hai gác hai chiều ở `tests/test_soat_dinh_ky_co_tri_nho.py`, phát đầu dựng lại nguyên văn dòng `HANDOFF` ở `7a774a2`; đục **8/8 đỏ**. **Một máy ĐỌC theo nhịp soát, không phải cổng** — không chặn lúc commit — và chỉ bắt lời khai nằm trên MỘT dòng |

| 101 | **luật đã có sáu ngày, và bản nháp vẫn đi đường khác — vì luật nằm trong phần GIỚI HẠN của MỘT mục tiêu chí.** `docs/TIEU-CHI-DOC-TRUOC.md` ĐO 13 điều 5 (18/09): *"gộp hai phép nâng vào một lượt là đúng cái lỗi `--stride 1`"*. Bản nháp ĐO 17 (24/09) nâng **ba** gói trong một lượt; dòng *Đã tra trùng* đầu tiên của nó nêu ĐO 10 mà không nêu ĐO 13. Không vào commit nào — cùng lớp lỗi 56 và 81: luật đã ghi, và tôi đi đường khác vì việc **trông quen** | tự đọc lại tiêu chí ĐO 13 **trước khi ký**, lúc soạn câu hỏi cho sổ tay | ⚠️ một phần | luật được kéo ra khỏi mục ĐO 13 vào chỗ chung: `references/bay.md` mục *"Nâng hoặc cài một gói"*. Máy chỉ chặn cho ĐO 17: `tools/do17_nang_goi_vnstock.py::phan_xu` từ chối mọi chặng có freeze đổi khác đúng MỘT gói, đục **31/31 đỏ**. **Không dựng gác toàn repo** — không phép quét nào thấy một bản nháp chưa commit đang gộp gì |

| 102 | **máy đo so phán quyết CŨ/MỚI của một cửa nạp bản CŨ từ scratchpad — và bản ấy mang một hằng số tính từ CHỖ NÓ NẰM.** `cua_bash_an_toan.GOC` là `Path(__file__).resolve().parent.parent`: chép file sang scratchpad là đổi *gốc repo* thành scratchpad, nên với bản cũ mọi đường trong scratchpad đều thành *trong repo*. Lượt so trên nhật ký cửa (25/09) báo *"tha thêm 4"*, trong đó **1 là ảo** — một heredoc ghi ra scratchpad mà bản cũ THẬT không bao giờ chặn. Cùng họ lỗi 61: máy đo in ra một con số nghe hợp lý | tình cờ: bản vá sau chỉ đổi luật `pytest-qua-ong`, mà phép so vẫn báo `ghi-de-file-nguon` đổi phán quyết | ❌ | máy đo ép `cu.GOC = moi.GOC` rồi `assert`, đo lại: tha 6, chặn thêm 0. **Chưa có máy** — mọi phép so hai bản của một module có hằng số suy từ `__file__` đều mắc được; `docs/STATE.md` BƯỚC 122 |

| 103 | **tối ưu cho câu hỏi ĐO LƯỜNG thay cho mục tiêu của NGƯỜI DÙNG — kế hoạch đề xuất tắt đúng cái lõi người dùng dựng app để có.** Từ *"chiến lược không có alpha"* tôi suy ra *"bỏ máy tự giao dịch, đóng băng sổ lệnh ảo, bỏ nhãn MUA"*. Mục tiêu của dự án không đòi alpha dương: nó đòi một agent tự giao dịch ảo, tự học sau mỗi lệnh, và minh bạch để người học theo. Kết quả *"không có lợi thế"* là thông tin cho agent học, không phải lý do tắt agent | người dùng đọc kế hoạch (25/09): *"nó đã phá hỏng ý tưởng ban đầu của tôi"* | ❌ | không máy nào chặn được. Mục tiêu gốc ghi vào `docs/STATE.md` BƯỚC 122; luật làm việc: trước khi đề xuất bỏ một thành phần người dùng tự dựng, **hỏi mục đích của nó** |
| 104 | **một gác chạy trên QUẦN THỂ THẬT đòi một trạng thái CÔNG VIỆC — và đỏ đúng ngày việc xong.** `test_HAI_DONG_luot_16_09_hien_ra_la_DA_SOAT_tren_repo_THAT` đòi `len(da) < len(ra)`, tức luôn còn ít nhất một lời khai chưa ai mở. Lượt soát 6 (27/09/2026) mở hết 3 dòng còn lại, cả 3 THẬT, và gác đỏ: *"mọi dòng đều 'đã soát'"*. Thứ nó muốn canh là KHOÁ KHỚP LỎNG; thứ nó đo là TIẾN ĐỘ của người soát. Cùng họ lỗi 73 (gác ngắm một quần thể khác quần thể việc thật), lần này lệch theo thời gian | chính lượt soát ghi sổ rồi chạy gác | ✅ | bỏ phép kiểm trạng thái; đưa một dòng CANH — một dòng đã soát thật nối hậu tố — qua đúng `xep` trên sổ thật, đòi nó hiện CHƯA AI MỞ. Đục 3/3 đỏ **chỉ với test repo-thật**, gồm phát khớp chuỗi con mà bản canh bằng chữ lạ để sống. Xanh ở cả sổ cũ (3 dòng chưa mở) lẫn sổ mới (0). `docs/STATE.md` BƯỚC 128 |
| 105 | **một gác đòi "có đặt lại mã hoá" mà không hỏi đặt lại LUỒNG NÀO — nửa stderr lọt qua.** `test_script_chay_duoc_tren_windows` nhận bất kỳ lời gọi `.reconfigure`, nên sáu dụng cụ chỉ đặt lại stdout vẫn xanh trong khi in lời phán `CHUA KIEM DUOC — …` ra STDERR bằng cp1252. Hai test đọc stderr bằng UTF-8 (có từ 14/09, `4ad17ff` · `4d7273b`) đỏ ngày 26/09 — và chỉ vì hôm ấy tôi chạy cổng KHÔNG theo công thức `export PYTHONIOENCODING=utf-8` của `references/cong-thuc-chay.md`: đo lại, dụng cụ cũ + biến ấy thì xanh. Công thức che lỗi; lỗi vẫn là của dụng cụ | cổng 1 đỏ ở một phiên không theo công thức chạy | ✅ | sáu dụng cụ dùng mẫu `for _luong in (sys.stdout, sys.stderr)` của ba cửa `cua_*`; gác AST mới đòi file in ra stderr phải đặt lại stderr, nhận cả dạng gọi thẳng lẫn dạng vòng. Đục 5/5 đỏ, gồm phát dựng lại nguyên văn lỗi đo bằng TEST THẬT khi thiếu biến, và phát dựng lại đúng lỗ của gác cũ. Dụng cụ mới xanh khi KHÔNG có biến nào. `docs/STATE.md` BƯỚC 129 |
| 106 | **một lời khai "KHÔNG có X" đo bằng MỘT API trong khi X có hai đường khai báo — sai ngay ngày viết, sống 18 ngày.** Ngày 08/09 (`5615f09`) `gh api .../branches/main/protection` trả 404 và ba tài liệu viết *"`main` KHÔNG bị khoá"*. Ruleset `main` đã active từ 21/08 — API khác (`/rulesets`). Cùng họ lỗi 80: dụng cụ nhìn một cửa sổ hẹp hơn thứ nó kết luận. Hệ quả: tài liệu thiếu lý do mạnh nhất của luật *"không đẩy thẳng `main`"* (GitHub CHẶN) và không nói gì về `strict` | BƯỚC 127 hỏi `/rulesets` khi dựng CI từ kho hãng (26/09); người dùng hỏi lại 27/09 | ❌ | không máy nào canh. Ba chỗ đã đánh dấu 🔴; `~/.claude/rules/vibe-preview.md` đã có dấu từ 26/09. Luật đọc: một lời khai VẮNG MẶT phải nêu ĐƯỜNG đã hỏi (`SKILL.md` Bước 1, Điều 2). `docs/STATE.md` BƯỚC 133 |
| 107 | **backend GIẢ hẹp hơn backend THẬT đúng ở chỗ quyết định — 17 test xanh, sheet thật nổ.** `InMemorySheet.read_rows` trả `[]` cho tab thiếu; `GoogleSheet` + gspread 6.2.1 TẠO tab khi đọc và trả `[[]]` cho tab rỗng. `pull()` của BƯỚC 134 kiểm tiêu đề trên `[[]]` và nổ, mà `push()` ghi tiêu đề đứng SAU `pull()` → mọi lượt quét sẽ kẹt vĩnh viễn. Và `InMemorySheet` không tạo tab khi ĐỌC, `GoogleSheet.read_rows` thì có (qua `_tab()`) — nên mọi đường "chỉ đọc" gọi `pull()` (`tools/doc_so_that.py`…) có một nhánh GHI ẩn ra sheet thật. Cùng họ lỗi 94: đồ giả phải mang đúng tính chất của đồ thật ở chỗ đang kiểm | một phiên song song chạy kéo sổ trên sheet THẬT, 28/09/2026 — trước khi #180 merge | ✅ | `GspreadGia` (tạo tab khi đọc · rỗng là `[[]]`) trong `tests/test_nhat_ky_noi_day.py`, dựng lại nguyên văn lỗi; `read_rows` chỉ bắt `WorksheetNotFound`, có ca lỗi mạng phải nổ; đục 3/3 đỏ. Lượt đọc hôm ấy để lại một tab `nhat_ky` rỗng trên sheet thật — người dùng quyết. `docs/STATE.md` BƯỚC 134 |
| 108 | **một luật cửa neo chữ `main` bằng `\b` — nên nó khớp cả ĐUÔI một tên nhánh.** `push-thang-main` (`\bgit\s+push\b[^\n]*\bmain\b(?![\w/-])`, có từ 07/09, `2c88dfe`) chặn lệnh `git push -q -u origin tai-lieu/ruleset-main`: `\b` đứng được sau `-` và `/`. Vế SAU của `main` đã có chặn `(?![\w/-])` từ đầu, vế TRƯỚC thì không — nửa ranh giới. Đo trên nhật ký cửa: lượt chặn DUY NHẤT của luật này tính tới 28/09 (3106 lệnh thật), tức tỷ lệ bắt nhầm 1/1 | chính cửa chặn tôi, 27/09/2026 (BƯỚC 133 ghi lại, chưa sửa) | ✅ | `main` phải đứng ĐẦU một tên — sau khoảng trắng · `:` · `+` · dấu nháy · `refs/heads/`. `tests/test_cua_quy_trinh.py` thêm ba tên nhánh `…-main` · `…/main` · `main-…` vào bảng TỐT và năm dạng refspec vào bảng XẤU; đục 7/7 đỏ, kể cả phát dựng lại nguyên văn bản cũ. `tools/soat_nhat_ky_cua.py --thu-luat`: chặn thêm 0, bỏ 1. `docs/STATE.md` BƯỚC 135 |
| 109 | **một mô hình biên độ MỘT SÀN cho một rổ NHIỀU sàn, và một nhánh XOÁ trong bảng tự khai là chỉ-thêm — sống 31 ngày.** `79a8d32` (28/08) bật `vong_doi_lenh` vào đường khớp: `dat_lenh` kiểm giá MỞ CỬA bằng ±7% của HOSE cho mọi mã, trong khi rổ từ 11/08 (`853cbc6`) có 4 mã HNX và 3 mã UPCoM. Lệnh bị từ chối thì bị XOÁ — `trades` co lại, `push()` từ chối đẩy (docstring của nó ghi *"chỉ có tăng"*), lượt sau kéo lệnh chờ về và khớp TRỄ một phiên. Sổ thật chưa dính (117/117 lệnh mở còn dòng); walkforward dính (7/582 lệnh OOS của lượt 4 ĐO 18). Gốc của cả hai: giá mở cửa là giá sở ĐÃ khớp, nên một phép kiểm biên độ trên nó chỉ có thể sai theo chiều mô hình | tìm ra khi nối BƯỚC 134 (28/09/2026), đo và sửa ở BƯỚC 136 | ✅ | `tests/test_bien_do_theo_san.py`: bốn ca mở cửa đã khớp (HNX hai chiều · UPCoM · HOSE làm tròn), chốt > 15%, AST đòi biên SUY RA từ `data_quality.EXCHANGE_LIMITS` và được TRUYỀN cho `dat_lenh`, chuỗi co lại → khớp trễ với hai tác nhân, `HUY` không giữ chỗ mã · không ăn trần vốn · không vào phép đo. Viết trước dưới `xfail(strict)`, 5/5 đỏ đúng lý do; đục 13/13 đỏ. `docs/STATE.md` BƯỚC 136 |
| 110 | **hai danh sách GÕ TAY của cùng một quần thể — nguồn sổ tay — trôi khỏi nhau; dụng cụ tự kiểm vu oan câu thật.** BƯỚC 130 thêm `references/soat-cheo-notebooklm.md` vào `so_tay.NGUON_MAC_DINH` (11 nguồn) mà không thêm vào `tools/doi_chieu_trich_dan.TAI_LIEU` (10). Ngày 28/09 sổ tay trích hai câu THẬT của file ấy và dụng cụ báo LỆCH cả hai. Cùng họ lỗi 80 (máy đo hẹp hơn quần thể) và lỗi 88 (tự kiểm vu oan) | chính lượt tự kiểm BƯỚC 137, 28/09/2026 — dòng đầu của dụng cụ in `10 tài liệu` trong khi sổ có 11 | ✅ | `test_QUAN_THE_doi_chieu_PHU_MOI_nguon_cua_so_tay` bắt `TAI_LIEU` phủ mọi tên trong `NGUON_MAC_DINH`, cộng một câu thật của nguồn thứ 11 phải KHỚP; đục 1/1 đỏ (nguyên văn: bỏ dòng vừa thêm). `docs/STATE.md` BƯỚC 137 |
| 112 | **một lời khai về ĐƯỜNG CHẠY THẬT đúng ở máy viết ra nó, sai ở máy chạy nó — sống 39 ngày.** `CLAUDE.md` (`9686572`, 21/08) ghi *"đường chạy thật (run_daily) -> tích luỹ : dùng 44 mẫu, CÓ ghi thêm"*. Đúng ở máy local, nơi `sl_pattern_memory.json` nằm sẵn; sai trên GitHub Actions — nơi đường thật chạy — vì file ấy bị gitignore và `.github/workflows/quet-so-lenh.yml` không khôi phục cũng không lưu nó. **71/71** lượt quét thành công từ 21/08 in *"Post-mortem: BẬT · 0 mẫu"*. Trên sổ thật từ 13/08: **103** dòng quyết định (55 cặp mã–ngày tín hiệu) đủ ngưỡng khớp mẫu mà mức phạt −12 lẽ ra kéo xuống dưới 62, trong đó **3** lệnh đã mở (STB · TCB · DCL). Cùng họ lỗi 79 (máy và CI trôi khỏi nhau âm thầm), lần này ở TRẠNG THÁI chạy chứ không ở bản gói | soát định kỳ 7 (29/09/2026) — mở lời khai *"đường chạy thật đang tạm ngừng"* ngay dưới, rồi đọc dòng *"Post-mortem"* trong nhật ký CI thay vì tin vế trên | ❌ | chưa gác: giữ hay nạp 44 mẫu ở đường thật là quyết định của người dùng (`docs/HANDOFF.md` *Cần người quyết*), và gác đúng tuỳ hướng chọn. Lời khai đã đánh dấu 🔴 ở `CLAUDE.md`. `docs/STATE.md` BƯỚC 140 |
| 113 | **làm theo một ghi chú NÉN trong bộ nhớ ngoài repo thay vì tài liệu cách làm — và bản nén rơi đúng dòng cảnh báo.** Bộ nhớ ghi *"gửi câu hỏi bằng JS (setter + nút Gửi)"*; `references/soat-cheo-notebooklm.md` Chặng 3 ghi thêm rằng `textarea` ĐẦU TIÊN của trang là ô *"Tìm nguồn mới trên web"* và phải chọn theo placeholder. Ngày 29/09 câu hỏi BƯỚC 142 đi vào ô ấy (`document.querySelector('textarea')`) và được bấm Gửi hai lần — không nguồn nào bị thêm (vẫn 11), nhưng mất một vòng. Lần nhắm đúng ô chat đầu tiên cũng không gửi: nút Gửi còn KHOÁ ngay sau sự kiện `input`. Cùng họ `SKILL.md` Bước 1 Điều 1b — đọc qua tầng nén | câu hỏi không hiện trong khung chat; liệt kê `textarea` của trang ra HAI ô | ⚠️ một phần | `tools/so_tay.py hoi --js` in sẵn lệnh gửi: chọn ô theo nhãn `Hộp truy vấn`, chờ nút Gửi mở rồi mới bấm, nhúng câu nguyên văn. `tests/test_so_tay.py` hai test, đục 4/4 đỏ (phát đầu: nguyên văn `querySelector('textarea')`). Chỉ chặn khi đi đúng đường ấy — gõ JS tay vẫn lọt. `docs/STATE.md` BƯỚC 142 |
| 114 | **một mô hình bước giá MỘT SÀN cho một rổ NHIỀU sàn — phần dư của lỗi 109, sống 32 ngày.** `8c7efe5` (28/08) nối `vong_doi_lenh` vào đường khớp; `truot_gia.BUOC_GIA` đã có thang HNX/UPCOM (100đ) nhưng không đường nào truyền sàn thật vào nó, và `run_daily` ghim cứng `"HOSE"` cho mọi mã. Giá vào/ra của 4 mã HNX + 3 mã UPCoM nằm trên lưới HOSE (50đ ở 10–50 nghìn, 10đ dưới 10 nghìn): sổ OOS ĐO 20 có 81/399 và 154/612 lệnh bị chạm, chỉ 35/73 và 56/139 giá vào chia hết 100 (đối chứng HOSE ≥ 50k: 52/52 và 50/50), sổ thật ghi HUT vào 13.250đ. Lệch theo chiều làm trượt giá THẤP — chiều làm số đẹp lên | phần dư đã tự khai ở BƯỚC 136 và tách thành việc riêng; đo ở BƯỚC 143 (29/09/2026) | ⚠️ | 7 test đỏ dưới `xfail(strict)` trong `tests/test_buoc_gia_theo_san.py` (mỗi cái đỏ đúng lý do: giá 30.050đ/9.060đ/28.450đ/30.950đ thay vì lưới 100đ; `run_daily` ghim HOSE) + 3 test ghim; chưa thành gác thật vì chưa sửa — chờ người dùng chọn phương án. `docs/STATE.md` BƯỚC 143 |
| 115 | **một máy quét đọc "mọi file dưới gốc repo" trong khi cây dưới gốc có thể chứa MỘT CÂY LÀM VIỆC KHÁC — và một lời gọi tiến trình con nhồi cả quần thể vào MỘT dòng lệnh.** Ứng dụng Claude desktop tạo worktree phiên ở `<repo>/.claude/worktrees/<tên>/`, NẰM TRONG repo; git không thấy nó (`.git/info/exclude`) nhưng `Path.rglob` không hỏi git. Ngày 30/09/2026, với một worktree lồng tồn tại, chạy năm cổng từ bản checkout chính: cổng 3 ra 5 CHẶN giả (cả năm trong bản sao), cổng 1 và 4 đỏ vì `tests/test_chan_bia_so_lieu.py` chạy 527,74 s (quét mỗi file hai lần), cổng 2 thoát 2 với `WinError 206`. Mặt thứ hai KHÔNG cần worktree lồng: dòng lệnh của cổng 2 đã chiếm 20.106 trên 32.767 ký tự (229 file, đo 30/09), và số file `.py` đi từ 46 (10/08) lên 229 (30/09). Cùng họ lỗi 80 (máy đo hẹp hơn hoặc rộng hơn quần thể thật) | chính lượt chạy năm cổng ở bản checkout chính, 30/09/2026 — người dùng gặp trước, tôi đo lại bằng `git worktree add .claude/worktrees/_thu` | ✅ | `tools/duyet_repo.py`: `duyet_repo.duyet` = `rglob` trừ mọi thứ dưới `.claude/worktrees/` và mọi thư mục con có mục `.git`. `tests/test_duyet_repo.py` (12 test, gồm một `git worktree add` THẬT và một sổ đăng ký AST: mọi lượt duyệt đệ quy trong gốc, `tools/` và `tests/` phải qua `duyet` hoặc khai miễn trừ kèm lý do — nó tự tìm ra đúng chín máy quét mà `grep` tìm ra). `tests/test_kiem_cu_phap_chia_lo.py` (6 test, dựng lại `WinError 206` bằng dòng lệnh vượt 32.767 ký tự). Đục: `duyet_repo` 9/9, cổng 2 8/8, cổng 3 1/1, chín máy quét quay về `rglob`/`glob("**")` 9/9 đỏ, ba phát làm mù sổ đăng ký 3/3 đỏ. **Chưa canh:** hook PostToolUse `tools/chan_bia_so_lieu.py` phán từng file theo gốc CỦA NÓ, không theo worktree chứa file (BƯỚC 149). `docs/STATE.md` BƯỚC 147 |
| 116 | **một hook toàn cục phán MỌI file theo đường dẫn tương đối so với MỘT bản checkout — nên file ở worktree khác bị chấm sai theo hai chiều ngược nhau, và cửa Stop không thấy worktree của phiên.** `tools/chan_bia_so_lieu.py` đăng ký ở `~/.claude/settings.json` bằng đường dẫn tuyệt đối, nên `GOC_DU_AN` luôn là bản checkout chính. Worktree LỒNG (`.claude/worktrees/<tên>/tests/...`): đường tương đối không bắt đầu bằng `tests/` → test bị chấm như mã thường → **CHẶN NHẦM** R1. Worktree NGOÀI repo, nơi mọi phiên song song làm việc: `relative_to` nổ → "ngoài dự án" → hook **IM LẶNG** — file có `getattr(o, "ten_sai", 30)` không bị chặn (đo 30/09/2026). Cửa Stop chạy `git diff` ở bản checkout chính nên không thấy file bịa chưa commit ở worktree nào. Cùng họ lỗi 15 (công cụ đúng trong repo, sai khi gọi từ nơi khác) và lỗi 102 (hằng số suy từ chỗ file nằm) — lần này hằng số là `GOC_DU_AN`, và chỗ hỏng là mọi phiên song song | tìm ra khi BƯỚC 147 làm quét toàn repo bỏ qua worktree lồng (30/09/2026): bơm payload giả từ cwd ngoài repo, rồi đổi file thử từ test sang mã bịa thật để tách *"im vì đúng"* khỏi *"im vì mù"* | ⚠️ một phần | `goc_cua_thu_muc`: tổ tiên gần nhất có `.git` (thư mục ở checkout chính, TỆP ở worktree), nhận nếu `git rev-parse --git-common-dir` trùng của hook — mọi worktree cùng repo, repo khác bị bỏ qua (người dùng chốt 30/09). Cửa Stop hỏi git ở worktree của cwd phiên. `tests/test_hook_bia_theo_goc_worktree.py`: 32 test dùng `git worktree add` THẬT (lồng · ngoài, dưới một thư mục tên `scratch`), ống bơm chạy từ cwd ngoài repo; đục 24/24 đỏ, gồm phát dựng lại nguyên văn lỗi và một phát sống sót lần đầu (bỏ kiểm mã thoát của `git`). Bản đầu còn gây một hồi quy hành vi mà chỉ test của người khác (BƯỚC 147, `test_duyet_repo`) bắt: `GOC_DU_AN` không có `.git` bị coi là ngoài repo. **Còn hở:** khi phiên mở ở chỗ không phải worktree của repo (cwd ngoài repo), cửa Stop vẫn hỏi bản checkout chính như cũ; và việc *"hook Stop nhận cwd của phiên"* **chưa đo trên phiên thật** (cả hai CLI hết phiên OAuth). `docs/STATE.md` BƯỚC 149 |
| 117 | **lệnh THỨ HAI của nhịp soát định kỳ không để dấu vết ba lượt liền — và ở lượt cuối nó đã có ba con trỏ chết.** `SKILL.md` mục *Nhịp soát định kỳ* khai hai lệnh, `tools/soat_loi_khai_cu.py` rồi `tools/kiem_duong_ngoai_repo.py`. Sổ `docs/soat-dinh-ky.json` lượt 5 (24/09), 6 (27/09), 7 (29/09) chỉ ghi kết quả lệnh đầu; `grep kiem_duong_ngoai_repo` trên sổ chỉ ra mục lượt 4 (23/09, ngày dựng nó). Ngày 29/09 `~/.claude/CLAUDE.md` đã vắng (BƯỚC 139 ghi), nên lệnh thứ hai của lượt 7 lẽ ra đã gọi tên ba lần nêu nó trong `CLAUDE.md` · `NGUYEN-TAC-DO-LUONG.md` · bảng này. Lượt 8 chạy: 6 chết, 3 trong số ấy ở bản lưu (lỗi 118) | lượt soát 8, 01/10/2026 — chạy đủ hai lệnh của nhịp | ✅ | `tests/test_soat_dinh_ky_co_tri_nho.py::test_MOI_LUOT_tu_luot_8_ghi_ket_qua_LENH_THU_HAI`: mọi lượt từ 01/10 phải có ô `duong_ngoai_repo` (`chet` · `su_lieu` · `con` · `ma_thoat`, mã thoát khớp số chết), có đối chứng dương (sổ phải có ít nhất một lượt từ mốc). Đòi DẤU VẾT, không đòi số 0 — CI không đo lại được đường ở thư mục nhà (lỗi 14). Đục 4/4 đỏ. `docs/STATE.md` BƯỚC 151 <!-- duong-da-chet: DICH ghi cua vnai, khong phai file dang co; file chi chua khoi vnai, nguoi dung go sau BUOC 126, vang tu BUOC 139 (29/09) --> |
| 118 | **mở rộng một quần thể DÙNG CHUNG cho người dùng thứ nhất, quên người dùng thứ hai — và người thứ hai không bao giờ xanh được nữa.** BƯỚC 145 thêm hai bản lưu `docs/lich-su/` vào `soat_loi_khai_cu.TAI_LIEU` để sổ soát vẫn khớp nguyên văn. `tools/kiem_duong_ngoai_repo.py` NHẬP chính hằng ấy (chú thích *quan the DUNG CHUNG*) trong khi docstring của nó khai *tài liệu sống*. Bản lưu không được sửa nên không mang nổi cửa thoát: ba lần nêu `~/.claude/CLAUDE.md` trong bản lưu thành ba con trỏ chết không gỡ được — mã thoát 1 mãi mãi, tức một cảnh báo sẽ không ai đọc nữa | lượt soát 8, 01/10/2026 | ✅ | `kiem_duong_ngoai_repo.BAN_LUU`: dòng trong bản lưu xếp SỬ LIỆU theo TÊN FILE, không theo chữ trên dòng. `tests/test_kiem_duong_ngoai_repo.py` +2 test (cùng một đường chết: ở bản lưu ra sử liệu, ở `docs/HANDOFF.md` ra chết; repo thật với nhà rỗng, có đối chứng dương). Đục 5/5 đỏ. `docs/STATE.md` BƯỚC 151 <!-- duong-da-chet: DICH ghi cua vnai, khong phai file dang co; file chi chua khoi vnai, nguoi dung go sau BUOC 126, vang tu BUOC 139 (29/09) --> |
| 119 | **hai luật của CÙNG một sổ không cùng thoả được — khuôn đòi KẾT QUẢ của chính bước mà luật kia bảo phải đứng SAU.** BƯỚC 144 dựng `docs/ung-vien.json` với `_ghi_chu` *khai TRƯỚC khi chạy vòng sàng, trong một commit; không sửa, không xoá dòng đã khai*, và `cham_bong.kiem_so_ung_vien` bắt `qua_sang` là true/false — tức kết quả vòng sàng. Một commit khai hợp khuôn thì đã sàng; một commit sàng thì phải sửa dòng đã khai. Sổ rỗng nên không test nào chạm chỗ ấy; luật tiền đăng ký lại chỉ là chữ, không máy nào đọc lịch sử | đọc lại khi viết BƯỚC 148, 30/09/2026 (sống 1 ngày) | ✅ | `qua_sang` nhận `null` lúc khai, điền true/false một lần; `tests/test_tien_dang_ky_git.py` duyệt MỌI phiên bản sổ trong `git log` theo cạnh cha → con (năm luật a–e, repo tạm từng luật + repo thật phải đi qua `1aadda5`), đỏ ở repo nông; CI `fetch-depth: 0`. Đục 26/26 đỏ. `docs/STATE.md` BƯỚC 153 |
| 120 | **một dụng cụ được dựng và đục đỏ trên dữ liệu TỔNG HỢP có hình dạng của chính nó, rồi được lên kế hoạch cho một đầu vào THẬT mà chưa ai ĐẾM hình dạng của đầu vào ấy.** BƯỚC 144 dựng `cham_bong.ma_tran_cap` (chỉ giữ mã có điểm ở MỌI phiên, `MIN_MA` 40); kế hoạch P3c (BƯỚC 146, 153) ghi *sàng trên dòng seeded*. Dòng seeded có mật độ ô 17,1% — `cmd_seed` chạy `stride=2` mỗi mã một pha và mã đang giữ vị thế không có dòng — nên `ma_tran_cap` cho **0 mã đầy đủ**. ĐO 21 đo lực trên cache giá DÀY, không trên dòng quyết định, nên không đụng chỗ này | đếm hình dạng trước khi ký tiêu chí, BƯỚC 154, 02/10/2026 (sống 2 ngày: commit 1aadda5, 30/09); đề bài buộc *đo trước, đừng đoán* | ⚠️ một phần | `tools/sang_ung_vien.py hinh-dang` dựng lại số đếm; tiêu chí ĐO 23 ký trước dụng cụ. Chưa có cổng chung *mỗi dụng cụ nhận dữ liệu phải qua một phép đếm hình dạng đầu vào thật* — loại lỗi này bắt bằng kỷ luật hỏi, không bằng máy. `docs/STATE.md` BƯỚC 154 |
| 121 | **một phép đo chạy TRƯỚC khi chính lượt ấy viết thêm thứ nó đo — nên con số "sau lượt" ghi vào sổ là của một bản đã không còn.** Lượt soát 8 (BƯỚC 151) chạy `tools/kiem_duong_ngoai_repo.py`, ghi `sau_luot: 0 chết` vào `docs/soat-dinh-ky.json`, RỒI mới thêm hai dòng 117 và 118 vào bảng này — cả hai nêu `~/.claude/CLAUDE.md`, đường mà chính lượt ấy vừa kết luận là đã chết. Hai dòng không mang cửa thoát. Lệnh thứ hai thoát mã 1 từ 01/10 đến lượt 9 (06/10), 5 ngày, trong khi sổ khai 0. Gác của lỗi 117 chỉ đòi sổ KHAI một con số khớp mã thoát khai, không đòi số ấy đúng với repo — và CI không đo được thư mục nhà (lỗi 14). Cùng họ lỗi 117 (lệnh thứ hai không để dấu vết) từ phía ngược lại: lần này dấu vết CÓ, nhưng đo sớm hơn lần ghi cuối | lượt soát 9, 06/10/2026 — chạy lệnh thứ hai TRƯỚC khi sửa gì, thoát mã 1; trả `loi-da-mac.md` về `HEAD` thì đúng hai bản ghi :1497 · :1498 hiện ra | ✅ | cửa thoát `<!-- duong-da-chet: … -->` ở cuối hai dòng. `tests/test_kiem_duong_ngoai_repo.py::test_DUONG_DA_BIET_CHET_o_tai_lieu_song_deu_mang_CUA_THOAT`: dựng thư mục nhà chứa mọi đường tài liệu nêu TRỪ ba đường đã khai chết (`DA_BIET_CHET`); bản ghi nào còn ở rổ chết là một lần nêu đường chết thiếu cửa thoát — bất kể ai thêm nó sau lượt đo. Có đối chứng dương (ba đường phải còn được nêu kèm lý do). Trả file về `HEAD` → đỏ đúng :1497 · :1498; bỏ cửa thoát ở `CLAUDE.md` → đỏ; thêm đường thừa vào danh sách → đỏ; đảo `<=` → đỏ. **Còn hở:** danh sách ba đường gõ tay — một đường chết MỚI vẫn phải có người khai vào đó, và máy không bắt được việc ấy (CI không biết đường nào đã chết trên máy người dùng); kỷ luật: chạy lệnh thứ hai SAU lần ghi cuối của lượt. `docs/STATE.md` BƯỚC 158 <!-- duong-da-chet: DICH ghi cua vnai, khong phai file dang co; file chi chua khoi vnai, nguoi dung go sau BUOC 126, vang tu BUOC 139 (29/09) --> |
| 123 | **một dung sai suy từ MỘT nguồn sai số rồi dùng cho một đại lượng mang HAI nguồn — tiêu chí ký ra khó đạt K1 hơn mức chứng minh được; và luật xếp loại theo MÃ để một nến lạc ở đuôi hạ cả mã 1.200 nến.** Tiêu chí ĐO 24 ký dung sai đoạn `0,0101/min(giá)` (sai số làm tròn của MỘT `ℓ_t`), nhưng đoạn so `ℓ_t` với `ln k̂` mà `k̂` là trung vị — cũng mang sai số làm tròn — nên dung sai đúng là `0,0202/min(giá)`. Vế thứ hai: xếp loại theo MÃ (≤ 3 điểm đổi, mọi đoạn ≥ 5 nến) nên MBB, 1.199 nến hệ số 1,2021 cộng hai nến cuối lệch nhẹ, ra KHÔNG; `P_adj` 0,409 (K2, kết cục đã ký) trong khi tính theo đoạn là 0,544 (chẩn đoán SAU kết cục, không ký trước) | vế dung sai: tự suy lại khi viết dụng cụ, TRƯỚC mọi phép đo (sửa ở `421975e`); vế xếp loại theo mã: chẩn đoán SAU kết cục, 06/10/2026 | ⚠️ một phần | `tests/test_do24_lech_gia.py` (dốc ℓ trong 0,0202 phải DẠNG; đục dung sai đoạn về 0,0101 đỏ). Vế mã chỉ ghi ở BƯỚC 159, KHÔNG đổi kết cục đã ký — một ĐO sau phải ký phân loại theo ĐOẠN. `docs/STATE.md` BƯỚC 159 |
| 124 | **câu hỏi gửi sổ tay NotebookLM viết như thể kết luận đã ĐO, trong khi mới đọc mã.** `tools/so_tay.py hoi --ket-luan` dựng *"I am about to write … : <kết luận>"*; BƯỚC 159 điền *"are measured as a price-adjustment or pull-time effect"* khi chưa có số đo nào. Sổ tay chỉ dò mâu thuẫn tài liệu nên hại thực tế nhỏ, nhưng câu ấy nằm nguyên văn trong `docs/soat-notebooklm.json` như một lời khai | leader (phiên điều phối) đọc `hoi159.js` trước khi chạy, 06/10/2026 | ❌ | — (kỷ luật: viết `--ket-luan` ở thể giả thuyết khi chưa đo; chưa có gác máy cho thể câu). `docs/STATE.md` BƯỚC 159 |
| 125 | **một lời khai về việc ĐANG CHỜ còn đứng trần sau khi việc ấy xong.** `docs/HANDOFF.md` mục *Hạn kế* ghi `Lượt 8: 01/10 (✅ BƯỚC 151).` rồi `Lượt 9: 03/10.`; lượt 9 (BƯỚC 158, 06/10) ghi sổ nhưng không đụng dòng thứ hai — cùng hình dạng lỗi 57 (khẳng định trạng thái hết hạn ở file đứng ĐẦU thứ tự ưu tiên), lần này ở dòng hạn. Sổ tay trả *"không tìm thấy câu nào nói ngược"* cho một câu hỏi nêu thẳng *"review round 9 is still pending"* dù dòng ấy nằm trong nguồn nó thấy (BƯỚC 148 trở về trước) — grep bắt được, đúng hình dạng câu âm bỏ sót đã gặp 24/09 và BƯỚC 127 | lượt soát 10, 07/10/2026 — đọc mục *Hạn kế* để ghi hạn lượt 11; `git diff 7ce4f78 HEAD -- docs/HANDOFF.md` cho thấy lượt 9 chỉ thêm hai dòng ĐO 24 | ✅ | `tools/soat_loi_khai_cu.py::luot_het_han_chua_danh_dau` và `tests/test_soat_dinh_ky_co_tri_nho.py::test_DONG_HAN_cua_HANDOFF_THAT_theo_kip_so_va_con_mot_luot_ke` cùng bốn test chạy trên chuỗi dựng: mỗi `Lượt k: dd/mm` có k không vượt số bản ghi `lan_soat` phải mang ✅, và HANDOFF phải còn đúng một hạn cho lượt k+1. Dựng nguyên văn hai dòng ở `c847553` → đỏ (`[9]`); chín đột biến (bảy vào hàm, hai vào chính HANDOFF) đều đỏ sau khi thêm hai test (phát sống sót đầu: bỏ vế ngày — câu văn xuôi *"Lượt 3: đo xong"* phải không bị đòi ✅). **Còn hở:** chỉ canh khuôn `Lượt k: dd/mm`; câu chờ viết khác đi (ví dụ *"Chờ người dùng: …"*) vẫn cần mắt người. `docs/STATE.md` BƯỚC 160 |
| 128 | **một hình dạng lệnh mà luật cửa Bash đã chặn ở máy vẫn chạy được ở phiên ĐÁM MÂY, vì ở đó không có cửa nào đăng ký.** Một lệnh `grep -E` với mẫu có dấu backtick trong chuỗi nháy KÉP (luật `backtick-trong-nhay-kep`) chạy được trong phiên đám mây (BƯỚC 162): bash thay phần trong backtick bằng kết quả chạy nó (*command not found*), mẫu thành rỗng-khớp-mọi-dòng, và đầu ra là danh sách hơn 400 tệp vô nghĩa thay vì một lỗi. Mất một lượt gọi; không để lại gì trong repo | tôi đọc lại đầu ra: dòng đầu là thông báo *command not found* của chính từ trong backtick, trước khi dùng kết quả | ⚠️ một phần | luật đã có ở `tools/cua_bash_an_toan.py` và KHÔNG chạy ở đám mây (không đăng ký cửa) — kỷ luật tay: mẫu có backtick đi qua nháy ĐƠN hoặc qua file. Không thêm luật (đã có). `docs/STATE.md` BƯỚC 162 |
| 129 | **phạm vi của LỆNH KIỂM hẹp hơn phạm vi của CÂU PHÁN — và phán quyết sai ấy đè lên phán quyết đúng của lượt trước.** Lượt soát 10 (BƯỚC 160, 07/10/2026) phán lời khai về hàm `_doc()` là *"không module nào của dự án có hàm `_doc` (chỉ app.py `_doc_nhat_ky`)"*, kèm lệnh `grep -n 'def _doc'` trên glob `.py` Ở GỐC REPO — không đệ quy, nên chỉ thấy file ngang hàng `app.py`; hàm có ở năm file (bốn test, `tools/kiem_cua_song.py`). Lượt 4 (23/09) đã ghi đúng ngược lại (*"tests/test_tai_lieu_khop_ten_ma.py CÓ một hàm tên _doc"*) và lời khai trong tài liệu chỉ nói về `fundamental_agent.py`, nên vẫn THẬT — sai là ở CÂU PHÁN, không ở lời khai. `da_soat()` lấy lượt gần nhất thắng, nên phán quyết sai lấn phán quyết đúng. Cùng nguyên nhân, nhẹ hơn: ba ô `tu_kiem` của lượt 10 chép THIẾU đầu ra lệnh (5 thay vì 6 dòng `return 2`; bỏ một trong hai dòng `_cached_tier`; *"+5 file"* thay vì 7) — phán quyết vẫn đúng. Sổ tay cũng không bắt: câu hỏi của BƯỚC 160 không nêu `_doc` | lượt soát 11, 08/10/2026 — chạy lại từng `tu_kiem` của lượt 10 và thấy lệnh `grep` của lời khai `_doc()` ra một file; `git grep -nE 'def _doc\b' -- '*.py'` ra năm | ⚠️ một phần | `tools/soat_loi_khai_cu.py::tu_kiem_quet_hep` và `tests/test_soat_dinh_ky_co_tri_nho.py::test_QUET_HEP_ban_ghi_THAT_luot_10_bi_bat_va_tu_luot_11_deu_sach`: từ lượt 11, không `tu_kiem` nào được chứa một `grep` (kể cả `git grep`) trên glob trần không nháy, không đệ quy; ca dương là chính bản ghi lượt 10 (máy phải thấy nó). Dựng nguyên văn lệnh lượt 10 → đỏ; lượt đục đầu 11/17 đỏ, 6 sống sót (`\b` hai đầu của `grep`, ranh giới `&` và `|`, cờ chỉ tính sau khoảng trắng, `finditer`→`search`) → thêm các ca vào gác (và bỏ `\b` đầu, vì nó loại nhầm `/usr/bin/grep` và `egrep`) → 18/18. **Còn hở:** máy chỉ thấy hình dạng *glob trần ở gốc*; một lệnh quét hẹp theo cách khác (`grep` một thư mục con rồi phán *"không module nào"*) vẫn cần mắt người — kỷ luật: lệnh kiểm phải phủ cả quần thể mà câu phán nêu, và ô `tu_kiem` phải dán đầu ra nguyên văn chứ không tóm tắt. `docs/STATE.md` BƯỚC 163 |
| 130 | **một danh sách "lý do mơ hồ" đứng sau một phép kiểm độ dài đã bắt hết mọi phần tử của nó — mã CHẾT trông như một lớp phòng thủ, và gác của nó cũng chết theo.** `tools/buoc_cham_luat.py` (và `tools/moc_lo_trinh.py`) kiểm lý do `khong_bat_buoc_vi` / `**Mốc:** quy-trinh` hai lần: `len(ly) < 25`, rồi `ly.lower() in LY_DO_MO_HO` (`khong can`, `n/a`, `-`…). Mọi phần tử của danh sách đều ngắn hơn 25 ký tự nên phép thứ hai không bao giờ đổi kết quả; các ca test (`"khong can"`, `"-"`) đều đỏ nhờ phép thứ nhất và trông như đang canh phép thứ hai. Chép từ gác `khong_soat_vi` cũ, nơi cùng hình dạng ấy đã sống sẵn | đột biến BƯỚC 164: bỏ phép kiểm thứ hai, 0 ca nào đổi (phát P14, lô A) | ⚠️ một phần | gỡ cả danh sách ở hai file + hai ca khoá lý do gỡ (`test_LY_DO_mo_ho_ngan_deu_bi_chan_boi_DO_DAI…`, `test_ly_do_quy_trinh_dung_BIEN_25_ky_tu`, có `assert not hasattr(…, "LY_DO_MO_HO")`). **Còn hở:** `tests/test_soat_notebooklm.py::test_LY_DO_KHONG_SOAT_…` (gác cũ cho `khong_soat_vi`) vẫn mang `MO_HO` cùng hình dạng — không sửa vì là gác của luật đã đóng. Một lý do chung chung DÀI ≥ 25 ký tự máy không bắt được; đó là kỷ luật + `ly_do_trung`. `docs/STATE.md` BƯỚC 164 |
| 131 | **một con số chép từ bản nháp của phiên trước mà không chạy lại lệnh — và một số khác trong CÙNG file mâu thuẫn với lời sửa nằm cách nó vài dòng.** `docs/LO-TRINH.md` ghi mẫu số **65.227** cho phép đo "6,3% dòng mã sản phẩm"; chạy lại đúng lệnh `git log … --numstat` + `awk` ra **65.077** (tỷ lệ 6,3% và 4086 dòng không đổi, nên không ai thấy). Cùng file đoạn Đích 2 đã sửa 273 → 274 phiên, còn dòng "273 phiên ÷ ~21 phiên/tháng" ở mục Đích 1 vẫn là 273. Quy tắc 2 (không có lệnh thì không có số) bị vi phạm theo hình dạng *chép từ báo cáo, không chạy* | phiên nối tiếp (BƯỚC 164, 08/10/2026) chạy lại mọi lệnh trước khi chép sang STATE; `grep -n '273' docs/LO-TRINH.md` | ⚠️ một phần | sửa cả hai chỗ; gác `test_CON_SO_65_va_274_trong_LO_TRINH_khop_lenh_tai_lap_NGAY_BI_KHOA` đã khoá "65 274" của phép đếm lịch nhưng KHÔNG khoá mẫu số của phép đo dòng (nó cần lịch sử git theo cửa sổ ngày, đổi theo ngày chạy) — kỷ luật: số trong tài liệu có lệnh thì lượt kế chạy lại lệnh đó. `docs/STATE.md` BƯỚC 164 |
| 132 | **một gác dò tiêu đề bằng mẫu cụt qua ĐÚNG MỘT thứ tự commit — mẫu cụt vô tình ra kết quả đúng vì "lấy commit cũ nhất".** `commit_dua_buoc_vao` tìm `-G^## BƯỚC {n} ` (có dấu cách cuối để `BƯỚC 16` không khớp `BƯỚC 164`). Ca test có sẵn dựng BƯỚC 16 vào TRƯỚC BƯỚC 164, nên mẫu cụt `BƯỚC 16` trả về hai commit và phép chọn cũ nhất ra đúng commit của 16: bỏ dấu cách cuối vẫn xanh | đột biến BƯỚC 164, phát P3 (lô A) | ✅ | `test_BUOC_16_khong_khop_BUOC_164_khi_164_vao_TRUOC_va_16_chua_co`: đảo thứ tự (164 vào trước, hỏi 16 khi 16 chưa có, rồi khi có); lô A chạy lại **24/24 đỏ**. Quy tắc chung: gác một phép CHỌN trong nhiều ứng viên phải thử cả hai thứ tự, không chỉ thứ tự khiến kết quả đúng. `docs/STATE.md` BƯỚC 164 |
| 133 | **một quyết định của người dùng về XOÁ dữ liệu đo chỉ được ghi vào bộ nhớ riêng của một phiên, không vào repo — và một lệnh tìm hẹp rồi nói sai với người dùng về nguồn gốc của nó. 7 ngày.** 02/10/2026 người dùng trả lời *"Xoá cả hai (Recommended)"* về `luu_do18` và `luu_do20` (leader chuyển cả hai vào Thùng rác, ghi vào bộ nhớ riêng của leader, KHÔNG ghi vào repo). BƯỚC 165 (08/10) không thấy quyết định ấy, ghi hai thư mục là "đã mất" (`hết hiệu lực`) và hỏi "ai xoá, khi nào". 09/10 leader nói với người dùng "không phiên nào xoá" vì tìm trong bản ghi phiên bằng `grep` hẹp, bỏ sót chính phiên của leader; người dùng chọn khôi phục dựa trên thông tin sai rồi phải đảo lại (*"Đưa lại vào Thùng rác"*). Hai họ lỗi: (a) quyết định về dữ liệu không để dấu vết trong repo; (b) cùng họ lỗi 129 — phạm vi của lệnh kiểm hẹp hơn phạm vi của câu phán | người dùng, khi leader đọc lại bản ghi phiên của chính mình (09/10/2026) | ❌ | kỷ luật, máy KHÔNG ép được việc ghi: mọi quyết định xoá hoặc đổi dữ liệu đo ghi vào `docs/QUYET-DINH-CHO.md` kèm câu nguyên văn và ngày (khuôn do `tools/quyet_dinh_cho.py` giữ); trước khi nói "không ai làm X" với người dùng thì tìm trong MỌI bản ghi phiên kể cả phiên của chính mình. `docs/STATE.md` BƯỚC 166 |
| 140 | **một gác chỉ chạy với giá GIẢ — không ca nào đi qua cổng kiểm định của đường tải giá THẬT, nên nút "📥 Tải giá" của Sổ bài học hỏng với MỌI mã mà 214 test xanh.** BƯỚC 167 thay `load_stock_data` bằng bộ tải giả trả mỗi mã hai dòng giá và luôn "OK"; đường thật qua `VNStockCollectorAgent.collect` → `data_quality.validate_ohlcv`, chặn mọi chuỗi dưới 20 phiên (`TOO_SHORT`) và coi đó là FAILED. `app._gia_cho_so_bai_hoc` xin giá từ ngày vào sớm nhất của lệnh đã đóng; sổ còn non thì cửa sổ vài phiên (leader đo: 10) nên cổng chặn tất cả 22 mã. Gác kiểm "hàm có đệm, gọi một lần, sau nút bấm" mà không kiểm cửa sổ nó xin có qua được cổng không | leader, bấm nút trên app với sổ thật (09/10/2026), cùng ngày BƯỚC 167 hợp nhất | ✅ | `test_LOI_THAT_cua_so_tu_ngay_vao_cua_so_non_BI_cong_kiem_dinh_chan` + `test_app_BAM_NUT_voi_so_non_van_co_gia_qua_cong_kiem_dinh_THAT`: bộ tải giả gọi CHÍNH `data_quality.validate_ohlcv` (ngưỡng suy từ `SO_PHIEN_TOI_THIEU`, không gõ số); sửa bằng `so_bai_hoc.tu_ngay_tai_gia` (mốc sớm hơn với cửa sổ phân tích); đột biến 13/13 đỏ. Quy tắc chung: bộ tải giả cho một đường có cổng chặn phải gọi chính cổng ấy, không đứng thay nó. `docs/STATE.md` BƯỚC 168 |
| 141 | **một gác so mã thoát theo TÊN hằng, nên đổi giá trị hằng đổi cả hai vế của phép so — và ba phát đột biến đổi giá trị ấy chết nhờ một test PHỤ, không nhờ gác mã thoát.** BƯỚC 169 viết bộ test cho `tools/chuong_bai_hoc.py` với `assert ma == tool.MA_VI_PHAM`. Lượt đột biến đầu: 47/47 đỏ. Mở ra xem VÌ SAO phát T01 (`MA_VI_PHAM = 1` → `2`) đỏ thì test chết là `test_CHUONG_ghi_tom_tat_neu_co_GITHUB_STEP_SUMMARY` (emoji của bản tóm tắt gom hai khoá về cùng ô), không phải test nào của mã thoát; T02 và T03 cùng số phận. Hợp đồng với workflow là CON SỐ (đỏ khi mã ≠ 0; 1 là vi phạm, 2 là chưa kiểm được), không phải cái tên. Cùng họ với mục "Test KIỂM LẠI CHÍNH NÓ" của `CLAUDE.md` (test dựng lại giá trị của mã thì đột biến giữ nguyên giá trị tại điểm đang thử sống sót), lần này ở dạng so theo tên hằng | đột biến BƯỚC 169, nhờ đọc lý do chết của từng phát chứ không chỉ đếm 47/47, cùng ngày | ✅ | `test_MA_THOAT_la_0_1_2_theo_hop_dong_cua_workflow` ghim bằng SỐ và `test_CHAY_NHU_CLI_thoat_dung_ma_xanh_va_vi_pham` chạy khối `__main__` thật qua `runpy` (Sheets và đồng hồ giả); thêm phát T11 (bỏ `sys.exit`), lượt hai 4/4 đỏ. Quy tắc chung: sau khi mọi đột biến đỏ, đọc LÝ DO chết của vài phát — phát chết sai lý do nghĩa là gác chưa canh chỗ đó. `docs/STATE.md` BƯỚC 169 |
| 145 | **một chú thích trong MÃ trỏ tới một tệp gác không tồn tại, viết ngay trong BƯỚC dựng gác ấy.** BƯỚC 172 (phiên đám mây) gỡ thanh trượt ngưỡng mua; chú thích trong `app.py` nói gác nằm ở một tệp test RIÊNG (tên ghép từ "app", "ngưỡng mua", "chỉ đọc") — tệp ấy không có; gác thật là `tests/test_no_fabricated_data.py::test_app_nguong_mua_chi_doc_tu_paper_trading` (thân PR #218 nói đúng chỗ). Năm cổng xanh cả ở đám mây lẫn ở máy: không cổng nào đọc đường dẫn trong chú thích mã. Cùng họ lỗi 121 (con trỏ chết), khác chỗ: 121 nằm trong tài liệu, 145 nằm trong chú thích MÃ — nơi các gác tài liệu không nhìn. Ghi tên hay đường dẫn chết ra đây nguyên văn thì `tests/test_skill_quy_trinh.py` đỏ (nó đòi mọi tên tệp/module trong skill có thật) — nên dòng này TẢ tệp chứ không viết tên. | leader, đọc diff PR #218 trước merge (09/10/2026), cùng ngày BƯỚC 172 viết | ❌ | chưa — làm được: một gác quét chuỗi đường dẫn tệp test trong mã nguồn và đòi tệp tồn tại; ghi để lượt soát định kỳ cân nhắc. Sửa tay trên nhánh PR. |
| 146 | **một câu hiện cho người dùng mô tả sổ ảo làm gì, viết từ trí nhớ thay vì từ mã.** Đề bài BƯỚC 173 (leader viết) bắt app in: sổ lệnh ảo "vẫn mở lệnh cho mọi mã đạt ngưỡng". `PaperTradingJournal.consider_entry` (trong `paper_trading.py`) còn bốn cổng riêng (VN-INDEX trên MA50, chất lượng dữ liệu, mã đang giữ, trần vốn); lượt quét 09/10 bỏ qua MỌI mã đạt ngưỡng vì VN-INDEX dưới MA50. Phiên đám mây chép đúng câu đề bài, dựng gác GIỮ câu sai ấy; năm cổng xanh. Cùng họ với lỗi do chép một khẳng định qua nhiều tay mà không ai đọc lại nguồn. | leader, đọc sổ thật để tìm mã đạt ngưỡng khi soát app PR #219 (10/10/2026), cùng ngày viết | ❌ | chưa — gác câu chữ chỉ giữ được câu đã sửa (`tests/test_ke_hoach_vao_lenh.py`), không bắt được câu sai kế tiếp. Sửa tay trên nhánh PR. |
| 147 | **một luật phán quyết dựng trong đề bài mà chưa chạy thử trên một mã thật nào.** Đề bài BƯỚC 173 (leader viết) đặt cắt lỗ cấu trúc = đáy thấp nhất 20 phiên trừ 0,5 ATR và vùng chờ = cắt lỗ ÷ 0,96 … ÷ 0,935. Với một mã vừa bứt phá, đáy 20 phiên là nền CŨ trước bứt phá, nên vùng dính sát nền ấy và nằm xa giá đóng tới mức không chạm được trong 5 phiên (MSR 10/10: −29,4%). 53 test số tay, đột biến 7/7 và năm cổng đều xanh — chúng kiểm mã khớp đề bài, không kiểm đề bài khớp thị trường. | người dùng, xem bảng kế hoạch của MSR trên app nhánh PR #219 (10/10/2026), cùng ngày viết | ❌ | chưa — cách chặn là quy trình: luật phán quyết mới phải chạy thử trên vài mã thật (gồm một mã vừa tăng mạnh) TRƯỚC khi giao. Sửa ở lượt sửa PR #219. |
| 151 | **một gác chỉ canh KHỐI của tab mới, nên hai tab cũ vẫn đọc sổ đứng yên.** `CLAUDE.md` ghi từ lâu rằng sổ THẬT nằm trên Google Sheets và `paper_trades.db` ở máy đứng yên từ 20/08/2026; BƯỚC 141 và 174 đưa nhật ký và bản tin sang Sheets, kèm gác AST cấm nhắc sổ ở máy — nhưng gác của BƯỚC 174 chỉ quét khối `with t_tin` và hàm `_doc_so_ban_tin`. Khối mở sổ ở mức module (dựng tab "Vị thế" và "Lịch sử giao dịch") nằm NGOÀI hai vùng ấy nên sống tiếp: ở máy hiện lệnh ACB mở từ 27/05 của sổ cũ, trên Streamlit Cloud báo "không tìm thấy", cả hai nơi người dùng không thấy vị thế thật. Năm cổng xanh suốt: không cổng nào hỏi "CẢ app còn mở sổ cũ không". Cùng họ lỗi 145 (gác và thứ nó canh lệch phạm vi), khác chỗ: 145 lệch vì con trỏ chết, 151 lệch vì vùng canh quá hẹp. | leader, mở app ở máy và thấy vị thế khác sổ Sheets (10/10/2026), vài giờ sau khi BƯỚC 174 giao | ✅ | BƯỚC 175: gác AST đầu tiên của `tests/test_so_lenh_app.py` quét CẢ cây `app.py` (tên, thuộc tính, tên nhập, mọi chuỗi) tìm `PaperTradingJournal` · `all_trades` · "paper_trades"; đột biến thêm đúng một lời gọi mở sổ mà không đụng dòng nào khác → đỏ. Quy tắc chung: gác "không dùng nguồn X" phải quét CẢ tệp, không chỉ vùng của tính năng vừa làm. |
| 153 | **một phép đo coi hai đầu của một lệnh là CÙNG cơ sở giá, trong khi sổ lưu giá CHƯA điều chỉnh còn nguồn giá điều chỉnh LÙI sau sự kiện quyền — lệnh HDB #122 đóng `STOP_LOSS` −23,18% là lỗ GIẢ.** Sổ ghi giá lúc khớp (28/09: 27.950); nguồn giá hôm nay cho giá mở ngày ấy ≈ 21.460 (chia cổ phiếu ≈ 30%); tới ngày giao dịch không hưởng quyền giá rơi cơ học, chạm cắt lỗ, lệnh đóng R −5,13 và đi vào mẫu của điều kiện dừng như một lệnh thua thật. `docs/LO-TRINH.md` mục D2 đã nêu nghi vấn lệch hệ số (SSI 1,25, MBB 1,20) là "SUY LUẬN, CHƯA KIỂM" và xếp nó vào giai đoạn D (01/03/2027); không phép đo nào hỏi "giá ra của sổ còn nằm trong biên giá của nguồn ở ngày ra không". Quét 127 lệnh (do leader đo, KHÔNG tái lập được trong phiên đám mây): 26 lệnh có f lệch quá 5%, 2 lệnh có sự kiện giữa lúc vào và ra, 2 lệnh lệch kiểu khác. | leader, so lệnh HDB #122 với nguồn giá hôm nay ở máy (10/10/2026) | ⚠️ một phần | 🔴 HẾT ĐÚNG từ BƯỚC 182 (12/10/2026): điều kiện dừng nay LOẠI lệnh tiến-về-trước đã đóng mang nhãn `SU_KIEN_TRONG_LUC_GIU` (`nen_su_kien_quyen.tap_loai`); chỉ lệnh máy thấy (sự kiện làm GIẢM giá, ngưỡng 5% chưa đo), lệnh `KHONG_KIEM_DUOC` ở lại. Bản cũ: chưa — BƯỚC 176 chỉ ĐÁNH DẤU (`su_kien_quyen.py`, `tools/soi_su_kien_quyen.py`, khối trong tab Lịch sử giao dịch). LOẠI khỏi điều kiện dừng là đổi luật đo, một bước riêng có hỏi NotebookLM (`docs/QUYET-DINH-CHO.md` Q14). f chỉ thấy sự kiện làm GIẢM giá; cổ tức tiền mặt nhỏ không thấy. |
| 156 | **một mã thoát 1 gánh ba chuyện khác nhau — nên một bảng đọc mã thoát trần tô ĐỎ cho "không nhìn thấy gì".** `tools/chuong_bao_quet.py`, `tools/chuong_nguon_dung.py` và `tools/canh_cong_c5.py` đều thoát 1 cho CẢ "đã kêu thật" LẪN "không kéo được dữ liệu / kho chưa cấu hình / lịch hết hạn nên kêu"; một ngoại lệ chưa bắt của Python cũng thoát 1. Chạy thật trong đám mây (BƯỚC 177): `tools/chuong_nguon_dung.py` thoát 1 với *"Không kéo được VN-INDEX: ModuleNotFoundError"* (thiếu `vnstock`) — một ánh xạ theo mã trần đã ra ĐỎ cho một phép kiểm KHÔNG chạy được. Mỗi công cụ khai mã thoát đúng của nó; cái mơ hồ là ba mã 1 ấy không nói được mình thuộc loại nào. | đọc mã từng công cụ trước khi viết bảng ánh xạ (BƯỚC 177), rồi chạy thật `tools/suc_khoe.py` trong đám mây, cùng ngày | ✅ | `suc_khoe.PhepKiem.ma_can_dau_hieu`: với mã mơ hồ, DO chỉ khi đầu ra mang câu CỦA CHÍNH công cụ báo kêu, không thì CHUA_KIEM_DUOC; `Traceback` cùng mã khác 0 luôn là CHUA_KIEM_DUOC. `tests/test_suc_khoe.py` chạy `main` thật của ba chuông với mạng/sổ giả rồi đưa đầu ra vào phép phán; đột biến bỏ guard Traceback · bỏ nhánh mã mơ hồ · dấu hiệu bỏ qua mã thoát → đỏ cả ba. Quy tắc chung: ánh xạ từ mã thoát của công cụ khác thì đọc xem mã ấy có gánh MỘT chuyện không. `docs/STATE.md` BƯỚC 177 |
| 157 | **một phép kiểm "chỉ đọc" gọi một hàm đọc có đường GHI ngầm.** `market_filter.get_vni_df()` — do `market_filter.status()` và `tools/canh_cong_c5.py` (qua `ro_chuan`) gọi — tải mạng rồi GHI `backtest/cache/VNINDEX.csv` khi cache rỗng, và ghi đè khi cache thiếu cột bắt buộc. Tên hàm là `status` / `get`, docstring nói "tải từ mạng đúng một lần rồi ghi ra cache"; một bảng sức khoẻ "chỉ đọc" gọi nó trên máy chưa có cache sẽ ghi vào đĩa mà không ai nghĩ mình đang ghi. Vài chuông còn nối Markdown vào `$GITHUB_STEP_SUMMARY` nếu biến ấy đặt. | đọc thân `get_vni_df` khi phân loại từng công cụ "đọc hay ghi" (BƯỚC 177), cùng ngày | ⚠️ một phần | điều kiện `cache_vnindex` (`suc_khoe.dk_cache_vnindex`): cache chưa đọc được thì phép kiểm trả CHUA_KIEM_DUOC kèm lý do thay vì đi ghi; tiến trình con bị gỡ `GITHUB_STEP_SUMMARY` và đặt `PYTHONDONTWRITEBYTECODE=1`; `test_THAT_mot_luot_chay_thuc_cua_phep_offline_khong_doi_tep_nao_trong_repo` so ảnh chụp cả cây repo trước/sau một lượt chạy tiến trình thật. Đột biến bỏ gỡ summary · bỏ bytecode → đỏ. **Còn hở:** gác chỉ phủ hai đường ghi đã đọc ra; công cụ thứ 11 thêm vào danh mục phải được đọc kỹ như hai cái này — kỷ luật, không phải máy. `docs/STATE.md` BƯỚC 177 |
| 158 | **một phép kiểm có nghĩa ở MỘT máy nhưng vẫn chạy được ở máy khác — và ra đỏ/xanh giả ở đó.** `tools/kiem_cua_song.py` và `tools/kiem_duong_ngoai_repo.py` đọc `~/.claude/...` và thư mục nhà của người dùng. Ép chạy trong phiên đám mây (BƯỚC 177): `tools/kiem_duong_ngoai_repo.py` ra "con trỏ chết" (DO) dù không con trỏ nào chết ở máy người dùng, còn `tools/kiem_cua_song.py` ra CHƯA KIỂM ĐƯỢC vì không có `~/.claude/settings.json` — cùng một bảng, hai kết quả vô nghĩa khác nhau. Dự án đã biết (lỗi 14: cố ý không dựng gác cho đường ngoài repo vì CI đỏ mỗi lượt), nhưng một BẢNG gom các công cụ ấy lại phải tự nhớ. | chạy `VIBE_SUC_KHOE_MAY=1 python tools/suc_khoe.py --chi kiem_cua_song,kiem_duong_ngoai_repo` trong đám mây (BƯỚC 177), cùng ngày | ✅ | điều kiện `may_phat_trien` (`suc_khoe.dk_may_phat_trien`: có `.venv` ở gốc repo, hoặc biến `VIBE_SUC_KHOE_MAY`): không đạt → CHUA_KIEM_DUOC kèm lý do, hiện ngay trên bảng. `test_dieu_kien_khong_dat_la_CHUA_KIEM_DUOC_va_khong_chay_tien_trinh`, `test_dieu_kien_may_phat_trien_doc_venv_va_bien_ep`; đột biến "luôn đạt" → đỏ. **Còn hở:** nhận biết máy bằng `.venv` là SUY RA — người dùng đổi tên thư mục venv thì hai phép thành CHUA cho tới khi đặt biến. `docs/STATE.md` BƯỚC 177 |
| 159 | **đề bài dặn đọc MỌI test đọc một file luật; tôi liệt kê chúng rồi chỉ đọc hai trong mười hai.** BƯỚC 178 chèn mục ĐO 25 vào `docs/TIEU-CHI-DOC-TRUOC.md` và ghi mục sổ tay `BƯỚC 178` đúng như đề bài. `grep -ln` liệt kê 12 file test nhắc file ấy, trong đó có `tests/test_soat_notebooklm.py`; trong 12 file ấy tôi đọc hai (`tests/test_do_phai_khai_da_tra.py`, `tests/test_phep_do_neu_dung_cu.py`), cùng `tests/test_tien_dang_ky_git.py` mà đề bài nêu tên, rồi dừng. Gác `test_MOI_PHEP_DO_da_ky_deu_co_mot_dong_trong_so` đòi thêm một dòng sổ khoá `ĐO 25` (tiền lệ `ĐO 24` ↔ `BƯỚC 159` có sẵn trong `docs/soat-notebooklm.json`); lượt cổng 1 đầu tiên đỏ đúng ở đó. Chưa commit nên lịch sử không có vết. `tools/ho_so.py TIEU-CHI-DOC-TRUOC.md` KHÔNG liệt kê gác này (đo: 0 tham chiếu trong `tests/` — gác đọc file qua hằng đường dẫn, không qua tên), nên công cụ ấy không thay được việc đọc | cổng 1 (`pytest tests/`), BƯỚC 178, 10/10/2026, trước commit 1 | ✅ | chính gác ấy (đỏ trước khi commit); sửa bằng mục `ĐO 25` ghi qua `tools/so_tay.py`, cùng câu hỏi, ô `_do_tuoi` nói rõ CÙNG một lượt hỏi. Kỷ luật tay, máy không ép được: đề bài dặn đọc "mọi" thì đọc hết danh sách đã liệt kê, hoặc chạy gác của cả danh sách ấy TRƯỚC khi viết. `docs/STATE.md` BƯỚC 178 |
| 160 | **một ví dụ về nhiễu dấu phẩy động viết từ trí nhớ, không chạy thử — lần thứ hai trong hai ngày.** Test biên khớp của `tools/do25_ke_hoach_vao_lenh.py` ban đầu dựa vào `19.95 * 1000 != 19950.0` làm ví dụ nhiễu; ở Python 3.13 hai vế BẰNG nhau, nên ca không thử được điều nó định thử. BƯỚC 173 (cùng tuần) đã ghi đúng hình dạng này (ví dụ `46,51 × 1000` sai, rồi quét tìm ví dụ thật); tôi đã đọc mục ấy và vẫn không chạy lệnh. Ví dụ có thật: `16.1 * 1000 = 16100.000000000002` | phép kiểm tiền đề đặt ngay trong test (`assert 16.1 * 1000 != 16100.0`) đỏ ở lượt chạy đầu của bản có ví dụ sai, 10/10/2026 | ✅ | `tests/test_do25_ke_hoach_vao_lenh.py::test_TIM_KHOP_khong_nhieu_dau_phay_dong_o_bien` mang phép kiểm tiền đề và ca biên 16.100; hai đột biến bỏ `round(…, 6)` ở giá thấp nhất và giá mở cửa đều đỏ. Quy tắc chung: ví dụ số học dấu phẩy động phải đi kèm `assert` về chính tiền đề của nó. `docs/STATE.md` BƯỚC 178 |
| 161 | **hai phép kiểm của máy đo không thể ra kết quả ngược — một cái trả "lệch" cho nơi không kiểm được, một cái không bao giờ báo "rỗng".** (a) `tools/do25_ke_hoach_vao_lenh.py::kiem_ma_ke_hoach` tin mã thoát 1 của `git diff --quiet <commit> -- <file>`; chạy ngoài một repo, git rơi sang chế độ so hai đường dẫn và cũng trả 1, nên máy báo `lech` cho một nơi nó không kiểm được (đáng ra `chua_kiem_duoc`). (b) đối chứng (iii) "xáo các nến sau t" ban đầu xáo CẢ dòng kể cả cột `time`, rồi đếm "tương lai thật sự đổi" bằng so bảng — một tương lai toàn nến giống hệt vẫn "đổi" vì ngày bị xáo, nên phép chống rỗng (đối chứng chỉ có nghĩa khi tương lai đổi được) không bao giờ kêu. Cùng họ lỗi 66 (mẫu không có khả năng cho kết quả dương): ở đây phép kiểm không có khả năng cho kết quả "không kiểm được" / "rỗng" | hai ca test viết cho chính chúng, trước commit 2, 10/10/2026: thư mục không phải repo ra `lech`; tương lai phẳng ra `so_lan_tuong_lai_that_su_doi` bằng 1 thay vì 0 | ✅ | `kiem_ma_ke_hoach` hỏi `rev-parse --git-dir` và `cat-file -e <commit>^{commit}` TRƯỚC khi tin mã thoát của diff; phép xáo chỉ hoán vị giá-khối lượng, giữ nguyên cột ngày. Gác: `tests/test_do25_ke_hoach_vao_lenh.py::test_KIEM_MA_KE_HOACH_khop_lech_va_chua_kiem_duoc` và `::test_DOI_CHUNG_xao_khong_co_nghia_khi_tuong_lai_khong_doi_duoc`; đột biến `lech → khop`, "xáo = không xáo" và bỏ vế chống rỗng đều đỏ. `docs/STATE.md` BƯỚC 178 |
| 162 | **một phép hợp nhất giữ-dòng-cũ-khi-trùng-ngày nối HAI CƠ SỞ GIÁ thành một chuỗi, sau một sự kiện quyền mà nguồn điều chỉnh lùi cả lịch sử.** `backtest.data.extend_history` tải lại trọn khoảng rồi giữ dòng CŨ khi trùng ngày và nối dòng MỚI cho ngày chưa có; không bước nào so hai bên trên các ngày trùng. Số do LEADER đo ở máy 12/10/2026 (125 mã kéo lại 2026-07-01 → 2026-10-12; đám mây không có `vnstock`, không tái lập): 64/125 mã khớp tuyệt đối, 23 mã lệch > 5%, 40 mã > 1% (VNM 0,9949 · HPG 0,9932 · FPT 0,905–0,909 · HDB 0,7695–0,7698 · PHR 0,543). Với HDB lúc đó, nối thêm ngày 04/09 sẽ để một bậc −23% GIẢ ở ngày không có sự kiện nào; cache ở máy đã có bậc vượt biên bên trong (SSI −17,87% ngày 2026-08-10, MBB −16,36% cùng ngày, HHP −12,52% ngày 2026-08-12 — chưa phân biệt được GDKHQ thật với chỗ nối). Năm cổng xanh: không cổng nào hỏi hai bên có cùng cơ sở giá. Cùng họ lỗi 153 (hai đầu coi là cùng cơ sở), khác chỗ: 153 nằm ở phép đo trên sổ, 162 nằm ở đường GHI cache. | leader, kéo lại 125 mã và so với cache trên các ngày trùng đã đóng (12/10/2026), trước khi viết đề bài BƯỚC 180 | ✅ | `backtest.data.so_co_so` (hàm thuần) chạy trước khi hợp nhất mỗi mã: `LECH_CO_SO` hoặc `KHONG_SO_DUOC` → file cũ giữ nguyên TỪNG BYTE; `--thay-ca-chuoi` là lối đi có chủ đích. `tests/test_noi_cache_an_toan.py::test_b_ca_HDB_...`, `::test_d_doan_co_tuc_tien_...`, `::test_g_khong_co_ngay_trung_...`; đột biến "bỏ phép so, luôn hợp nhất" (dựng nguyên văn ca HDB), ngưỡng 0,1% → 10%, `KHONG_SO_DUOC` vẫn hợp nhất → đỏ. **Còn hở:** cache ở máy KHÔNG được sửa (dữ liệu người dùng); bậc nhỏ hơn biên và một ngày trùng lệch đơn độc không thấy. `docs/STATE.md` BƯỚC 180 |
| 163 | **một lượt kéo giá TRONG giờ giao dịch ghi nến CHƯA ĐÓNG vào cache, và phép giữ-dòng-cũ giữ nó mãi.** Số do leader đo ở máy: 72 mã của cache dừng ở 2026-09-03, kéo lúc ~09:40 sáng hôm ấy; ngày cuối lệch nguồn ở 86/125 mã khi kéo lại (ACB: cache 22,30, nguồn 22,20). Quy tắc "sổ chỉ ghi trên nến đã đóng" (`data_quality.nen_cuoi_dang_do`, BƯỚC 123) có ở đường quét và `keo_bang_gia`, nhưng không ở đường GHI cache của `backtest/data.py` (`extend_history`, `download`) và `market_filter.get_vni_df`. | leader, so ngày cuối của cache với lượt kéo lại (12/10/2026) | ✅ | `backtest.data.bo_nen_dang_do` ở mọi đường ghi; ngày CUỐI của cache cũ lấy bản MỚI khi hai bên cùng cơ sở; `bay_gio` lấy MỘT lần mỗi lượt chạy. `tests/test_noi_cache_an_toan.py::test_f_nen_hom_nay_chua_dong_...`, `::test_f2_...`, `::test_e_ngay_cuoi_cu_...`, `::test_download_khong_ghi_...`, `::test_market_filter_khong_ghi_...`; đột biến bỏ cắt nến ở `bo_nen_dang_do` / hàng rào cuối / `download` / `get_vni_df` → đỏ. `docs/STATE.md` BƯỚC 180 |
| 164 | **không có phép soát nào hỏi "cache hiện có chứa bậc giá vượt biên độ sàn không" — nên chuỗi nối từ hai lượt kéo mang bậc giả mà năm cổng vẫn xanh.** `data_quality.validate_ohlcv` kiểm cấu trúc và độ tươi, không kiểm bước nhảy liền kề theo sàn; chẩn đoán sau ĐO 24 (SSI 1,25 · MBB 1,20) ghi hệ số lệch là "SUY LUẬN, CHƯA KIỂM". Số do leader đo ở máy: SSI −17,87%, MBB −16,36%, HHP −12,52% — đúng chỗ đuôi cũ 07/08 gặp lượt nối 03/09. | leader, quét bước nhảy đóng-cửa liền kề vượt biên độ sàn trên cache thật (12/10/2026) | ⚠️ một phần | `tools/kiem_co_so_cache.py` (CHỈ ĐỌC, mã thoát 0/1/2) — là dụng cụ chạy tay, KHÔNG là cổng. Mã ngoài bảng sàn (IDC) → CHƯA KIỂM ĐƯỢC chứ không lùi về HOSE. Đột biến: lùi về HOSE · bỏ `abs` · biên HNX 10% → 7% · đệm 0,5 → 5 điểm · mã thoát luôn 0 → đỏ. **Còn hở:** không thấy bậc nhỏ hơn biên; một bước vượt biên có thể là GDKHQ thật HOẶC chỗ nối — dụng cụ không phân biệt; mã từng đổi sàn (BSR, VTP) báo theo biên sàn hiện tại. `docs/STATE.md` BƯỚC 180 |
| 165 | **hai hàng rào chồng nhau che nhau khỏi đột biến: bỏ hàng rào ĐẦU sống sót vì hàng rào CUỐI bắt thay — trong khi hàng rào đầu còn giữ một nhánh mà hàng rào cuối làm nổ.** BƯỚC 180 cắt nến chưa đóng của lượt mới ngay sau khi tải và cắt lần nữa trước khi ghi. Đột biến "bỏ lần cắt đầu" sống sót lượt đầu (31 phát, 30 đỏ): với mã MỚI mà lượt kéo lúc 10:00 chỉ có nến hôm nay dở, bỏ lần đầu thì lần cuối cắt hết dòng và `merged["time"].iloc[0]` nổ `IndexError` — không test nào dựng ca này. | đột biến M4c sống sót ở lượt đột biến đầu (BƯỚC 180), trước khi giao | ✅ | `tests/test_noi_cache_an_toan.py::test_luot_moi_chi_co_nen_chua_dong_thi_khong_ghi_gi` (mã mới và `thay_ca_chuoi` chỉ có nến dở → không file, không nổ); đột biến lượt hai 31/31 đỏ. Bài học: hai lớp phòng thủ chồng nhau thì đột biến phải gỡ TỪNG lớp riêng và hỏi nhánh nào chỉ lớp ấy giữ. `docs/STATE.md` BƯỚC 180 |
| 166 | **một gác Quy tắc 3 tìm commit "đưa BƯỚC vào" trên đường cha-đầu của HEAD, nên một nhánh PR đã GỘP `main` vào đỏ GIẢ cho mọi BƯỚC của `main`.** `tools/buoc_cham_luat.py` (`commit_dua_buoc_vao`, BƯỚC 164, 08/10/2026) chạy `git log --first-parent -G"^## BƯỚC n "` trên HEAD rồi lấy commit CŨ NHẤT. Trên nhánh PR đã `git merge origin/main`, commit gộp (cha đầu = nhánh PR) là commit cũ nhất như thế cho MỌI BƯỚC mà `main` vừa thêm; nó không là tổ tiên của `main`, nên `file_cua_buoc` rơi xuống nhánh "CHƯA vào gốc" và quy cho BƯỚC ấy cả cây làm việc của PR so với điểm tách — kể cả file luật của PR. Ngày 12/10/2026, PR #224 (BƯỚC 178, sửa `docs/TIEU-CHI-DOC-TRUOC.md`) gộp `main` đang mang BƯỚC 176 và 177 (cả hai khai `khong_bat_buoc_vi`, đúng vì không chạm file luật): cổng 1 ở máy đỏ `test_O_KHONG_BAT_BUOC_chi_hop_le_khi_MAY_xac_nhan_BUOC_khong_cham_luat` (*"BƯỚC 176: BUOC nay CHAM file luat ['docs/TIEU-CHI-DOC-TRUOC.md']"*, y hệt cho 177). Leader tránh bằng rebase — đường vòng; gác thì vẫn sai. Hình dạng này chưa bao giờ nằm trong ca nào: mọi test cũ chạy với HEAD = nhánh gốc hoặc HEAD là nhánh PR CHƯA gộp gì, nên "HEAD" và "nhánh gốc" luôn trùng nhau ở chỗ tìm. Đỏ GIẢ nguy hiểm theo hai chiều: người ta tắt gác, hoặc khai hỏi-thật-sổ-tay cho một BƯỚC không cần. | leader chạy cổng 1 ở máy sau khi gộp `main` vào nhánh PR #224, 12/10/2026 (4 ngày sau khi `8c73ba7` đưa `commit_dua_buoc_vao` vào) | ✅ | `commit_dua_buoc_vao(..., tren=)` và `file_cua_buoc` tìm trên đường cha-đầu của NHÁNH GỐC (`goc`), không của HEAD; chỉ khi nhánh gốc chưa có tiêu đề mới đi nhánh "CHƯA vào gốc"; neo phải là tổ tiên của nơi đang tìm. `tests/test_buoc_cham_luat.py` dựng repo tạm đúng hình sự cố (gộp `main` vào PR · rebase · merge-ref của CI · tiêu đề sửa về sau trên `main` · không neo · qua `main()`); ca gốc ĐỎ trên mã cũ (`(['CLAUDE.md'], 'CHUA vao main: ...')`). Đột biến 11/11 đỏ. **Còn hở:** máy chỉ thấy FILE, không thấy NGHĨA (xem docstring `tools/buoc_cham_luat.py`); sửa này chỉ đổi CÁCH TÌM, không đổi luật. `docs/STATE.md` BƯỚC 181 |
| 168 | **mô tả hình dạng dữ liệu ("lệch cả đoạn") viết từ min/max mà không đếm số ngày lệch.** Đề bài BƯỚC 180 (leader viết 12/10/2026) xếp VNM (tỷ lệ mới/cũ tối thiểu 0,9949) vào nhóm "lệch cả ĐOẠN — cổ tức tiền thật" và dùng nó làm mốc cho ngưỡng 0,1%, và kỳ vọng ACB `CUNG_CO_SO`. Dụng cụ của chính BƯỚC 180 chạy trên dữ liệu thật đếm được VNM lệch đúng 1/83 ngày (một ngày nến dở 2026-08-06, không phải đoạn) và ACB lệch 6/83 ngày (sửa số đi lên). Ngưỡng vẫn đứng nhờ IDC/HHV/OCB, nhưng chú thích trong mã dựa trên câu sai. Cùng họ lỗi 147: thông số của một luật lấy từ bảng tóm tắt thay vì từ phép đếm. | leader, chạy `tools/kiem_co_so_cache.py --doi-chieu-nguon` trên cache thật khi soát PR #227, cùng ngày | ❌ | chưa — quy trình: mô tả hình dạng dữ liệu trong đề bài (đoạn hay ngày lẻ) phải kèm SỐ NGÀY đếm được, không chỉ min/max. Chú thích ngưỡng sửa ở lượt gộp PR #227. |
| 169 | **một gác của đường mới canh các chỗ GỌI hàm phán nhưng bỏ sót bản VĂN BẢN của chính phép đo.** BƯỚC 182 thêm tham số `loai_tru` cho `paper_metrics.dieu_kien_dong_lai` và nối nó vào `run_daily` (thi hành) và `tools/canh_cong_c5.py` (chuông), kèm gác; nhưng `paper_metrics.report()` cũng gọi hàm phán để in dòng "Cổng C5: …" mỗi phiên, và lượt gác đầu tiên không có test nào chạm dòng ấy. Đột biến "report không chuyển `loai_tru`" SỐNG SÓT ở lượt đột biến đầu (35/36 đỏ): báo cáo phiên sẽ nói n = 114 trong khi điều kiện dừng làm trên 113 — một con số in ra lệch con số thi hành. Cùng họ lỗi 145 và 151 (gác canh một phần phạm vi của thứ nó canh) | bộ đột biến 36 phát của BƯỚC 182 (12/10/2026), trước khi commit | ✅ | `tests/test_loai_su_kien_quyen.py::test_report_in_dong_cong_C5_voi_cung_tap_loai`; đột biến 18 đỏ sau khi thêm. Quy tắc chung: thêm tham số vào một hàm phán thì liệt kê MỌI chỗ gọi nó (`grep -n dieu_kien_dong_lai`) trước khi viết gác. `docs/STATE.md` BƯỚC 182 |
| 170 | **giải xung đột JSON bằng ghép VĂN BẢN hai phía rồi chỉ kiểm "đọc được".** Khi gộp main vào nhánh PR #229, git coi dòng `"nguon": "co-che"` của lỗi 168 (phía main) và lỗi 169 (phía nhánh) là phần CHUNG, nên khối xung đột chỉ còn phần khác nhau; bộ giải của leader nối hai khối bằng `},` và tệp vẫn là JSON hợp lệ — nhưng mục 168 MẤT trường `nguon`. Cùng lượt, `docs/soat-notebooklm.json` bị git ghép xen hai mục BƯỚC 179/182 (chung hai dòng `ngay`/`nguon`) tới mức không cách nối nào đọc được. "JSON hợp lệ" là phép thử HÌNH DẠNG, không phải phép thử NỘI DUNG. | leader, `tools/doc_bang_loi.py` nổ `KeyError: nguon` ngay sau lượt gộp, trước commit (12/10/2026) | ❌ | chưa — KỶ LUẬT (ghi ở skill điều phối của leader, ngoài repo): với tệp JSON, dựng lại từ dict: bản của main + các khoá CHỈ nhánh có (bỏ hẳn ghép văn bản), kiểm `json.dumps` tái tạo tệp main từng byte; sau mỗi lượt gộp so từng mục trên main với bản ở commit sinh ra nó (12/10: mọi mục 159–168 và sổ tay 176–181 khớp). Lần này bắt được vì công cụ đếm bảng lỗi tình cờ nổ khi thiếu khoá — không phải gác thiết kế. |
| 171 | **hai ví dụ lệnh Python trong `SKILL.md` (và trong docstring của chính `tools/va_an_toan.py`) chết ngay từ ngày viết — 35 ngày, và không ai chạy chúng.** Bước 2 dạy `thay("paper_metrics.py", "N_TOI_THIEU = 113", …)`: neo ấy chưa từng có trong mã (`N_TOI_THIEU = round(N_DAY_DU / 4)` là giá trị SUY RA, và ngay dưới ví dụ là dòng *"Suy ra, đừng gõ"*), nên `thay()` nổ `NeoMoHo` (khớp 0 lần). Bước 3 dạy `dot_bien("paper_metrics.py", "z=2,30", …)`: neo khớp **2** lần, cả hai nằm trong chú thích `#:`, nên cũng nổ — và sửa cho khớp một lần thì phát đột biến vẫn không đổi hành vi nào (đúng *"phát thiết kế sai cũng sống sót"* của chính Bước 3). Cả hai sinh ở `2c88dfe` (07/09/2026). `test_moi_file_skill_nhac_toi_deu_CO_THAT` chỉ kiểm TÊN file nhắc tới, không kiểm ví dụ có chạy được. Cùng họ lỗi 45 (tài liệu dạy lệnh mà thứ thi hành từ chối) và lỗi 95 · 97 (một câu chưa từng được đi thử), lần này ở ví dụ **Python** chứ không ở khối bash | đối chiếu skill với mã theo phiếu giao BƯỚC 183: chạy đúng hai ví dụ cũ, cả hai nổ, 12/10/2026 | ✅ **một hình dạng** | `tests/test_skill_quy_trinh.py::test_VI_DU_neo_chay_duoc`: mọi lời gọi `thay()`/`dot_bien()` có đối số hằng trong skill, `references/` và docstring `va_an_toan` phải có file, neo khớp ĐÚNG MỘT lần, thay vào làm AST (bỏ docstring) ĐỔI, file test của `dot_bien` có thật; sàn 4 lời gọi. Đục: dựng lại nguyên văn hai ví dụ cũ và hai biến thể → đỏ 4/4; đột biến phép phán lượt đầu **12/13** — phát sống sót là *bỏ sàn chống vacuity*, vì phép chặn nằm trong thân test; tách `_soi_tat_ca_vi_du` rồi **13/13**. **Còn hở:** neo nằm trong một chuỗi thông báo vẫn qua; gác không chạy pytest. Cùng lượt thêm kiểm hình dạng `description` (`CHANGELOG.md:39` của nguồn tham khảo: một `: ` không nháy làm YAML sai và skill bị bỏ qua lặng lẽ) mà KHÔNG `import yaml` — PyYAML không có trong `requirements.txt`. `docs/STATE.md` BƯỚC 183 |
| 172 | **một đại lượng nằm cạnh một con số được máy đọc, nên không ai đọc nó nữa.** Câu theo sau dòng tự khai của bảng này viết *"Năm cái còn lại — 6, 8, 9, 13, 14"* trong khi bảng đã 150 dòng và 65 dòng chưa bị máy chặn: `tools/doc_bang_loi.py` chỉ đọc phần in đậm *"Tám mươi lăm trên một trăm năm mươi"*, phần văn xuôi còn lại đứng nguyên từ 08/09 (`910dcf7`). Cùng lượt: bảng "Cửa tự động" của `SKILL.md` ghi *"Bảy cửa"* nhưng chỉ có sáu hàng — thiếu `tools/cua_ho_so.py`, hook thứ bảy khai ở `docs/cua-du-an.json` từ 15/09 (`a42d8bd`); `tools/kiem_cua_song.py` so bản khai với `~/.claude/settings.json` (không có trên CI), không gì so bản khai với bảng NGƯỜI ĐỌC. Cùng họ lỗi 35 (con số tổng trôi), 46 (*"bốn cổng"* khi đã năm) và 59 (cột *"máy chặn?"* lạc hậu) | tra từng câu của `references/` theo phiếu giao BƯỚC 183: `tools/doc_bang_loi.py` in 85/150 ngay cạnh câu nói "năm cái"; đếm hàng bảng cửa (6) so với hook đã khai (7) | ⚠️ một phần | hàng cửa: `tests/test_skill_quy_trinh.py::test_BANG_CUA_trong_SKILL_phu_du_moi_hook_da_khai` (đục: dựng lại bảng thiếu hàng → đỏ; 5/5 đột biến phép phán đỏ, gồm sàn NỔ khi đọc 0 hook). Câu đuôi của bảng lỗi: sửa tay, nay trỏ sang lệnh thay vì đếm; **không gác được** — máy không đọc được *"câu nói về con số bên cạnh"*. Quy tắc: đừng viết một đại lượng thứ hai cạnh một con số có lệnh đứng sau; trỏ sang lệnh. `docs/STATE.md` BƯỚC 183 |
| 173 | **công thức chạy năm cổng trong phiên ĐÁM MÂY chỉ sống rải trong thân 10 mục `docs/STATE.md`, không ở skill — nên mỗi phiên dựng lại từ đầu, và `references/cong-thuc-chay.md` ghi `./.venv/Scripts/python.exe` cùng thời gian cổng đo ngày 07/09.** `grep -c "Năm cổng (đám mây" docs/STATE.md` → 10, mục đầu là BƯỚC 171 (09/10/2026). Phiên BƯỚC 183 mất năm lượt công cụ tự tìm ra: `pip install` của Python hệ thống nổ `TypeError … got 'NoneType'` ở bộ giải phụ thuộc (phải dùng venv); `pip install -r requirements.txt` hỏng vì `vnstock`/`vnai` ở kho hãng không với tới; cổng 2 cần `python3.11` | chính phiên BƯỚC 183, lúc dựng môi trường để chạy năm cổng | ❌ | không máy nào đọc được *"môi trường đám mây đổi ngoài repo"*. Thay bằng một công thức có ngày đo, chạy từ thư mục trống, kèm hai đỏ MÔI TRƯỜNG đã biết: `references/cong-thuc-chay.md` mục *Phiên đám mây*. Kiểm lại bằng cách chạy chính nó. `docs/STATE.md` BƯỚC 183 |
| 174 | **một cổng "chạy riêng từng file phải XANH" chỉ phân biệt XANH với ĐỎ — nên hai test chạm VN-INDEX THẬT (đọc cache ở máy, hoặc tải mạng rồi GHI `backtest/cache/VNINDEX.csv` trên CI) xanh ở cả hai chế độ chạy suốt 52 ngày.** `tests/test_sheets_store.py` vá `market_filter.is_vni_bullish` ở MỨC MODULE nên chạy cả bộ phủ phần vá lên mọi file sau; chạy riêng từng file (cổng 4, cũng chạy trên CI) thì không, và `tests/test_chuong_bai_hoc.py::test_CHUONG_khong_co_lenh_nao_tu_moc_thi_XANH_va_noi_ro` (1 lượt gọi `get_vni_df`) cùng `tests/test_walkforward.py::test_mo_phong_bao_alpha_va_trang_thai_bo_nho` (4 lượt) gọi hàm THẬT. Cổng 4 hỏi "xanh hay đỏ", không hỏi "có chạm dữ liệu ngoài test không"; hai test này xanh cả khi cache có (kết quả theo dữ liệu ở máy) lẫn khi cache rỗng (gọi mạng thật). Test ngầm phụ thuộc cờ đã bị bắt ba lần (cổng 4 sinh ra vì thế, 07/09) — nhưng lần này phép phụ thuộc không đổi XANH/ĐỎ nên không đổ. | leader, ống nghe cắm vào `get_vni_df` (`-p` qua `PYTEST_ADDOPTS`, đi xuống tiến trình con của cổng 4) — 12/10/2026 | ✅ | `tests/conftest.py::gac_khong_doc_vnindex_that` (gọi `get_vni_df` THẬT khi `backtest.data.CACHE_DIR` chưa ai vá ⇒ test ĐỎ, nêu tên test + cách sửa, hàm thật không kịp chạm đĩa/mạng) + `tests/test_gac_vnindex_that.py` (gác của gác, tiến trình riêng) + 15 đột biến đỏ (BƯỚC 184). Giới hạn: gác chỉ canh `get_vni_df`; các phần vá `market_filter.is_vni_bullish` KHÔNG hoàn tra vẫn còn — mức module ở `tests/test_sheets_store.py`, `tests/test_google_sheets_sync.py`, `tests/test_paper_trading.py`, `tests/test_trade_review.py`, và trong hàm ở `tests/test_cong_chat_luong.py` (CHƯA dọn). |
| 175 | **gác mới bọc một hàm và GIẢ ĐỊNH hàm bị bọc có đủ thuộc tính — nổ ở MỌI test ngay lượt đo đầu tiên.** `gac_khong_doc_vnindex_that` gán `gac.cache_info = goc.cache_info` không điều kiện; ống nghe đo đạc cắm vào `get_vni_df` (lớp bọc thứ hai, do chính lượt đo dựng) chỉ có `cache_clear` ⇒ `AttributeError` ở setup của từng test (cả bộ báo `E` từ test đầu tiên). Cùng nguồn gốc, một lỗi nữa trong CÙNG lượt: `tests/test_gac_vnindex_that.py` chạy tiến trình con thừa hưởng `PYTEST_ADDOPTS` của lượt đo nên ống nghe chen thêm một lớp bọc, làm 3 ca đếm lớp bọc đỏ giả. Cả hai là gác phụ thuộc vào môi trường xung quanh thứ nó canh. | lượt đo "sau khi sửa" của chính BƯỚC 184: bộ chạy ra toàn `E` (kịp kill trước khi hết) rồi 3 ca đỏ khi chạy riêng (12/10/2026) | ✅ | `tests/conftest.py::gac_khong_doc_vnindex_that` chỉ chuyển `cache_clear`/`cache_info` khi hàm bị bọc CÓ (`hasattr`); `tests/test_gac_vnindex_that.py`: tiến trình con của gác-của-gác gỡ `PYTEST_ADDOPTS` và `VIBE_CACHE_DIR` khỏi môi trường; đột biến B7/B12 (bỏ chuyển một thuộc tính) đỏ. |
| 176 | **hàm giả dùng làm ống nghe trong test của gác là HÀM TRƠN gắn tay `cache_clear` — nên đột biến "gác quên chuyển `cache_clear`" SỐNG SÓT.** `functools.wraps` sao chép `__dict__` của hàm bị bọc: với hàm trơn có thuộc tính gắn tay thì `cache_clear` được chép theo, với `functools.lru_cache` THẬT thì KHÔNG (đo: `hasattr(wraps(lru)(g), "cache_clear")` là `False` trên Python 3.13). Ống nghe giả mô phỏng đúng thuộc tính mà gác phải tự lo, nên che mất lỗi cần bắt (đột biến B7 sống sót lượt đầu). Cùng họ với "test dựng lại công thức của mã rồi so hai bên": bản giả mang sẵn thứ cần kiểm. | đột biến B7 của chính BƯỚC 184, lượt đục đầu tiên (12/10/2026) | ✅ | ống nghe là `functools.lru_cache` THẬT (`tests/test_gac_vnindex_that.py`); B7 và B12 đỏ. |
| 177 | **một ô ⚠️ do chính một lượt soát gắn vào mang câu *"không tìm thấy ở đâu"* mà lệnh của lượt ấy chỉ quét CÂY REPO — nên công cụ không bao giờ đưa nó ra mở lại, và bốn lượt sau xếp dòng KỀ nó là "THẬT … trỏ vào hư không".** `NGUYEN-TAC-DO-LUONG.md` :203-207 viết *"Thư mục ấy NAY KHÔNG CÒN … bản báo cáo 20loop_custom71_18m_optimization_report.md … không tìm thấy ở đâu"* (lượt soát 2, 18/09/2026; lệnh khi ấy `find . -name '*20loop*'`, tức chỉ gốc repo). Tệp CÓ: `~/.gemini/antigravity/brain/94db5080-33a8-473d-9aa7-24e6bc20d5a5/20loop_custom71_18m_optimization_report.md` (ghi 12/08/2026 23:35:53, 3.912 byte, chứa *636*), nằm NGOÀI repo nên không lệnh quét cây nào thấy. Sống **26 ngày**. Hai chỗ hở chồng nhau: (1) lỗi 129 lặp lại — phạm vi lệnh (repo) hẹp hơn phạm vi câu (*"ở đâu"* = mọi nơi); (2) `tools/soat_loi_khai_cu.py` bỏ mọi DÒNG mang 🔴/⚠️ và quét từng dòng, nên lời khai phủ định nằm TRONG một ô đã đánh dấu vô hình — ở ca này còn thêm cụm *"không tìm thấy"* không thuộc `PHU_DINH` và tên tệp nằm ở dòng khác. | lượt soát 12 (14/10/2026), mở tay mục *Ngoài tầm công cụ* và `find` ba bậc thư mục trên `~/.gemini/antigravity` | ❌ | Chưa có gác. Kỷ luật: một câu *"không tìm thấy ở đâu"* phải có lệnh quét đúng chỗ chữ *"đâu"* chỉ tới (thư mục nhà của máy này, không chỉ repo), và khối ⚠️ do một lượt soát viết cũng là lời khai cần mở lại. Máy làm được MỘT PHẦN — việc riêng, chưa làm: cho `tools/soat_loi_khai_cu.py` đọc cả dòng nằm trong khối trích dẫn có dấu và thêm cụm *không tìm thấy* vào `PHU_DINH` (đo 14/10/2026: thêm đúng 1 dòng ở 9 tài liệu, SKILL.md :304 — vẫn không bắt ca này vì tên tệp ở dòng khác). `docs/STATE.md` BƯỚC 188 | <!-- duong-da-chet: thư mục brain/94db5080-… của Antigravity bị gỡ ngày 03/12/2026 bởi thứ nằm ngoài repo (BƯỚC 315); hàng này giữ làm sử liệu của lỗi 177 -->
| 178 | **bản ký một ĐO thừa hưởng tiền đề của MÃ đang bị đo — *"sổ lưu giá CHƯA điều chỉnh lúc khớp"* (docstring `su_kien_quyen.py`) — cho MỌI lệnh, trong khi tiền đề ấy chỉ đúng cho lệnh tiến-về-trước.** ĐO 26 đối chiếu f_vào với lịch sự kiện VCI trên khoảng (ngày vào, ngày kéo]; lệnh mô phỏng mang giá của chuỗi cache đã điều chỉnh tới NGÀY GHI SỔ (lô 07/08/2026), nên đối chứng (ii) chỉ khớp 50,0% / 20,5% ⇒ K0. Đếm từ ngày ghi sổ thì khớp 77/78 (98,7%). Cùng họ lỗi 129: phạm vi tiền đề hẹp hơn phạm vi câu dùng nó. | đối chứng (ii) của chính ĐO 26, lượt chạy đầu (15/10/2026) | ✅ | Đối chứng bắt buộc của bản ký đã chặn: K0 thay vì một kết luận về hai ngưỡng. Kỷ luật: tiền đề mà một ĐO mượn từ docstring của mã phải được ghi PHẠM VI (nhóm lệnh nào) trong bản ký. `docs/STATE.md` BƯỚC 193 |
| 179 | **xoá bản nguồn CŨ của sổ tay trước khi đo độ tươi bản MỚI — và bản mới bị CẮT CỤT lúc nạp.** Làm tươi `docs/STATE.md` 15/10: thêm @9ec0556, xoá @3194422 (đọc đủ tới BƯỚC 193), rồi mới đo — sổ chỉ thấy tới BƯỚC 122 (nạp lại lần hai vẫn cụt đúng chỗ ấy). Cẩm nang đặt bước đo độ tươi SAU bước xoá, nên làm đúng cẩm nang vẫn mất bản tốt. | phép đo độ tươi trước câu hỏi thật của BƯỚC 196 (15/10/2026) | ❌ | Thao tác trình duyệt, máy không thấy. Kỷ luật ghi vào `references/soat-cheo-notebooklm.md` mục *Nạp lại nguồn*: đo độ tươi bản MỚI rồi mới xoá bản cũ; bản mới cụt thì giữ bản cũ. Đã nạp lại @3194422 trước khi hỏi. `docs/STATE.md` BƯỚC 196 · 16/10 (BƯỚC 202): nguyên nhân ĐO ĐƯỢC — bộ nạp lưu đủ, góc nhìn của mô hình mới cụt; `docs/STATE.md` nay DÁN thành khúc (`tools/so_tay.py chia-state`). |
| 180 | **đổi tên nguồn sổ tay bằng một hàm JS LEO CÂY DOM tìm nút `more_vert` — bấm trúng menu của nguồn KHÁC.** 16/10 (BƯỚC 202): hàm tìm phần tử theo chữ nhãn rồi leo lên cha tới khi gặp một nút `more_vert`; phần tử khớp nằm ngoài mục nguồn của nó, nên hàm leo tới vùng chứa nhiều mục và mở menu của `SKILL.md @4194c57` — nguồn ấy thành *"STATE.md @3c2fd2c lan2"*. | leader, đếm lại danh sách nguồn sau khi đổi tên (thiếu `SKILL.md`) rồi mở trình xem xác nhận nội dung (16/10/2026) | ❌ | Thao tác trình duyệt, máy không thấy. Kỷ luật ghi vào `references/soat-cheo-notebooklm.md` bước 4: khoanh mục bằng ô chọn của chính nguồn (`closest('.single-source-container')`), đọc lại tên cũ trong ô trước khi Lưu, đếm danh sách sau mỗi lần đổi. Đã đổi lại đúng tên, nội dung không mất. `docs/STATE.md` BƯỚC 202 |
| 181 | **test chụp CẢ cây repo đỏ giả khi năm cổng chạy cùng lúc — và cổng 4 không nói test nào đỏ.** `tests/test_suc_khoe.py` chụp `(cỡ, mtime)` của cả cây quanh một lượt chạy thật 10 giây, nên tiến trình KHÁC ghi một tệp trong cửa sổ ấy là đỏ: `tests/test_chan_bia_so_lieu.py` đặt `tests/__tam_kiem_tra_*.py` (buộc nằm trong `tests/` vì bộ dò chỉ miễn trừ đường bắt đầu bằng `tests/`, nên BƯỚC 201 không dời được) — đo nhân quả 7/10 đỏ, không chạy bên cạnh 0/10; và `.pyc` do cổng 1/cổng 4 ghi lại sau khi một phiên sửa module — tiêm 8/8, `.pyc` mới 0/8. Sinh 10/10 (BƯỚC 177), lộ từ 16/10 (BƯỚC 201 chạy các cổng cùng lúc). Cổng 4 chỉ giữ dòng tóm tắt pytest nên sự cố 17/10 (*1 failed, 103 passed*) không gọi tên được; sau khi sửa, lượt năm cổng tiếp theo tái hiện và GỌI TÊN đúng test ấy. Kèm một đỏ giả cùng họ tìm ra nhờ tên ấy: lượt pytest LỒNG của `kiem_test_chay_rieng.main` (cwd repo, tệp ở `%TEMP%`) lấy rootdir là thư mục NHÀ rồi `lstat` một `Temp/tmpXXXX` vừa bị xoá — 11/116 lượt lồng đỏ cùng tải cổng 4 (test có từ 07/09, `1ebedc5`). Cùng họ lỗi 129: phạm vi phép so (cả cây · cả thư mục nhà) rộng hơn thứ nó định kiểm (một tiến trình con · một tệp). Bài học riêng: 0/86 lượt đo trong tiến trình riêng suýt thành kết luận "không tái hiện" — bên ghi chỉ sống ~1,5 s ba lần mỗi chu kỳ | sự cố cổng 4 lúc leader chạy năm cổng ở BƯỚC 203 (17/10/2026); tìm bên ghi bằng máy canh cây repo trong lượt năm cổng của BƯỚC 206 | ✅ | `tools/kiem_test_chay_rieng.py` in dòng `FAILED`/`ERROR` dưới tóm tắt (`-rfE` tường minh); ảnh chụp bỏ `__pycache__` và tiền tố `tests/__tam_` (con không ghi bytecode được canh ở `tests/test_suc_khoe.py::test_tien_trinh_con_bi_go_GITHUB_STEP_SUMMARY_va_khong_ghi_bytecode`; quy ước tên tệp tạm trong `tests/` được gác — chỉ dạng literal `GOC / "tests" / <tên>`); `_viet` ghim `pytest.ini` vào thư mục tạm (0/895). Sau ghim: tiêm `tests/__tam_*` 0/10, `.pyc` cũ 0/8. Đột biến 8/8 · 17/17 · 13/13. `docs/STATE.md` BƯỚC 206 |
| 182 | **gác thời gian của `tests/test_nam_cong.py` (BƯỚC 201) so thời gian cổng giả với một số giây TUYỆT ĐỐI — mỗi cổng nhanh < 0,9 s, tính cả lúc khởi động Python — nên đỏ khi máy tải nặng dù `tools/nam_cong.py` đúng.** 17/10: cổng 4 song song đỏ 4/4 lượt (hai lượt #251, hai lượt leader; cổng 1 mất 812–1064 s thay vì ~400 s), chạy riêng 3/3 xanh. Đo lại trong BƯỚC 207 (dụng cụ nháp gọi đúng `nam_cong.chay` và các cổng giả của chính test): thiết kế cũ đỏ 13/20 lượt dưới 16 tiến trình bận, 3/20 dưới 32, 0/20 khi không có tải tổng hợp — lúc rảnh cổng nhanh đã mất 0,40–0,47 s, biên chỉ gấp đôi. Test anh em `test_CUNG_LUC…` cùng hình dạng (ngủ 0,6 s so với độ lệch khởi động): chưa đỏ, nhưng biên tụt từ 0,54 s xuống 0,13 s dưới 16 tiến trình bận. Cùng họ lỗi 181 (đỏ giả của chính bộ gác khi các cổng chạy cùng lúc); khác ở bên gây ra: TẢI, không phải ghi đồng thời | leader, bốn lượt cổng 4 đỏ trong ngày máy tải nặng (17/10/2026) | ⚠️ một phần | Ca này đóng: hai test so theo THỨ TỰ SỰ KIỆN giữa các cổng giả (kịch bản cổng CHỜ dùng chung) — cổng 1 chỉ ngủ 3 s SAU khi bốn cổng kia ghi mốc XONG, đòi giây cổng 1 − giây cổng k ≥ 1,5 s; `test_CUNG_LUC…` dùng rào (mỗi cổng ghi XONG khi đã thấy cả năm BẮT ĐẦU). Dưới 16 và 32 tiến trình bận: 0/20 đỏ, lỗi 16/10 vẫn bắt 20/20; đột biến 8/8 đỏ, phát 01 dựng nguyên văn lỗi 16/10. Lớp thì còn hở: không máy nào chặn một test MỚI so thời gian tiến trình con với số giây tuyệt đối. `docs/STATE.md` BƯỚC 207 |
| 183 | **gác tên tài liệu gom module theo TÊN TỆP bằng phép GÁN ĐÈ — `tools/<x>.py` che toàn bộ tên của `<x>.py` ở gốc, nên một hằng số CÓ THẬT bị báo là con trỏ chết.** `tests/test_tai_lieu_khop_ten_ma.py::_cac_module` quét gốc, `tools/`, `backtest/` và gán `ra[p.stem] = …`: tệp đọc sau thắng. 17/10 (BƯỚC 205) HANDOFF ghi `hau_kiem_loi.NGAY_HAU_KIEM_LOI_BAT_DAU` — hằng của module gốc — và gác đỏ; BƯỚC 205 lách bằng cách viết tên tệp thay cho dạng mô-đun-chấm-tên. Đo 20/10: năm cặp trùng tên gốc/`tools/` (`ban_tin`, `cham_xac_nhan`, `hau_kiem_loi`, `keo_bang_gia`, `suc_khoe`), 239 tên của năm module gốc bị che. Phép đè có từ `a3846fb` (05/09) nhưng vô hại tới khi có cặp trùng tên đầu tiên (07/10, `88f1dd6` · `b14d270`); lộ khi tài liệu lần đầu trỏ tới một tên chỉ có ở bản gốc | leader, cổng 1 đỏ ở gác tên tài liệu lúc làm BƯỚC 205 (17/10/2026) | ⚠️ một phần | Ca này đóng: `_cac_module` gom HỢP (`setdefault(…).update(…)`) — một tên sống khi có trong ít nhất một tệp cùng tên. `test_CA_THAT_17_10_ten_cua_module_GOC_trung_ten_voi_TOOLS_van_SONG` dựng lại nguyên văn ca thật (đỏ trước khi sửa), `test_MODULE_TRUNG_TEN_o_BA_thu_muc_gom_HOP_khong_DE` dựng thư mục giả ba tầng; đột biến 6/6 đỏ, phát 01 là phép gán đè nguyên văn. Quét lớp bằng `grep` các khoá `.stem` trong `*.py`: không chỗ nào khác ánh xạ tên tệp sang nội dung qua NHIỀU thư mục. Lớp thì còn hở: không máy nào chặn một gác MỚI gom đè theo tên tệp. `docs/STATE.md` BƯỚC 208 |
| 184 | **sổ ảo KHỚP ĐƯỢC ở phiên kịch trần/sàn MỘT GIÁ — phiên trắng một bên mà mô hình vẫn mua được ở giá trần và bán được ở giá sàn.** Chiều vào: `vong_doi_lenh.khop_trong_nen` không có nhánh cho nến cao = thấp, nên lệnh mua ở giá trần khớp trong 10% khối lượng nến. Chiều ra: lối bán cố ý không qua vòng đời lệnh (`8c7efe5`, 28/08: *"một vị thế đang mở phải thoát được"*), nên cắt lỗ khớp ở giá sàn trong phiên không ai mua. Lộ 15/10 khi leader kiểm một nghi vấn của lượt tra ngoài (bảng 7 ý tưởng): trên cache hiện tại 0/619 lệnh OOS vào ở kịch trần, 2/619 ra ở kịch sàn; nặng nhất PNJ #897 sổ ghi −7,82%, khoá sàn 4 phiên, ước −30,8%. Trung bình nhỏ, đuôi lớn — đúng loại lạc quan ngầm Quy tắc 1 cảnh báo | leader, kiểm nghi vấn của lượt tra ngoài (15/10/2026) | ⚠️ một phần | Ca này đóng ở BƯỚC 209 (ĐO 28, ký trước): `vong_doi_lenh.khoa_bien` (nến một giá đổi ≥ 0,9 × biên độ của sàn); mua gặp kịch trần → `HUY` lý do riêng; cắt lỗ và lệnh chờ bán gặp kịch sàn → chờ phiên mở khoá, khớp ở min(SL, giá mở cửa). `tests/test_khop_kich_tran_san.py` 15 test, đột biến 17/17 đỏ. Đo lại trên cache `acf6dca1…`: alpha dòng BẬT · theo ngày đứng yên −1,68%. Lớp còn hở: khoá biên một phần (nến hai giá gần như trắng bên) và trần khối lượng cho lệnh bán chưa mô hình hoá. `docs/STATE.md` BƯỚC 209 |
| 185 | **máy quét toàn repo đọc tệp tạm mà một test KHÁC vừa xoá — `FileNotFoundError` đỏ giả khi các file test chạy song song.** `tests/test_chatbot_khong_bia_va_khong_chet.py::test_KHONG_FILE_NAO_trong_repo_co_CAU_LENH_CHET` đọc mọi tệp `duyet_repo.duyet` trả; `tests/test_chan_bia_so_lieu.py` ghi rồi xoá `tests/__tam_kiem_tra_*.py` (buộc nằm trong `tests/`, BƯỚC 206). CI 20/10 (PR #255, cổng 4, lượt 1). Đo cuộc đua thật 90 s: máy quét đỏ 62/152 trên mã cũ, 0/98 sau sửa. Cùng lớp, ba mặt khác tìm khi quét lớp: sáu test liệt kê `tests/*.py` MỘT TẦNG rồi đọc (`duyet` không phủ); tên tệp tạm cố định — hai tiến trình chạy cùng test xoá tệp của nhau (6/1600); `tests/test_bo_dot_bien.py` đặt tệp rác tên cố định ở GỐC repo thật (42 dòng đỏ / 153 lượt khi hai bản chạy song song; test chụp cây đỏ 2/72). Sinh `35dbe19` (16/10, BƯỚC 201 cho cổng 4 chạy song song). Cùng họ lỗi 181 (BƯỚC 206 sửa nửa chụp cây của cùng bên ghi) | CI cổng 4 của PR #255 (20/10/2026), leader thuật lại; ba mặt sau tìm bằng quét lớp và đo trong BƯỚC 211 | ⚠️ một phần | `tools/duyet_repo.py` luật 4 — MỘT chỗ quyết: `duyet` bỏ `tests/__tam_*`, `liet_ke` là bản một tầng, `tep_tam_trong_tests` cho tên duy nhất. Hai test tái hiện ĐỎ trên mã cũ đúng nguyên văn; sổ đăng ký một tầng trong `tests/test_duyet_repo.py` (sáu miễn trừ có lý do) cạnh sổ đăng ký đệ quy có sẵn; gác bên tạo chặt hơn (tên cố định trong `tests/` vi phạm kể cả mang `__tam_`); hai test rác chạy trên gốc giả. Đột biến 27/27 đỏ, D01 là lỗi nguyên văn. Lớp còn hở: tệp tạm tên cố định ở chỗ KHÁC trong cây repo không bị máy chặn (gác bên tạo chỉ thấy dạng literal trong `tests/`). `docs/STATE.md` BƯỚC 211 |

| 187 | **gọi `--help` lên một dụng cụ ĐO không có `argparse`, qua `\| head -30` — lệnh chạy thật phép đọc đã hẹn và ống nuốt mất kết quả.** 21/10 leader muốn xem cách dùng `tools/do27_su_kien_quyen_chieu_tien.py` (đọc `sys.argv` bằng tay, chỉ nhận `--json`): cờ thừa bị bỏ qua, dụng cụ kéo sổ thật, nến, lịch VCI; 30 dòng đầu là băng rôn vnstock nên mọi dòng kết quả sau đó chết vì ống đã đóng. Không ai thấy số nào nên lượt đọc 2 chạy lại sạch, nhưng một phép đọc ký "kéo mỗi nguồn MỘT lần" đã bị kéo hai lần. Cùng họ `pytest \| tail` (luật cửa Bash chỉ canh `pytest`) | log nền dừng ở dòng băng rôn, không có dòng KẾT CỤC | ✅ | BƯỚC 214, hai lớp: (1) mọi `tools/doN_*.py` có `__main__` đọc cờ bằng `argparse` — `--help` in cách dùng và thoát, cờ lạ thoát 2, TRƯỚC khi kéo nguồn (`tests/test_dung_cu_do_tu_choi_co_la.py`; đục: trả `do26`/`do27` về đọc `sys.argv` bằng tay → đỏ); (2) luật cửa Bash `dung-cu-do-qua-ong` chặn python chạy `tools/doN_*.py` qua ống `head`/`tail`, tha `cat … | head` (`tests/test_cua_quy_trinh.py`, 5/5 đột biến đỏ). `docs/STATE.md` BƯỚC 212, 214 |

| 188 | **hai test đếm `trước + 1` dòng trên nhật ký THẬT của cửa đọc bắt buộc ở thư mục tạm của máy, nơi cửa thật của phiên và tiến trình test khác cũng ghi.** 23/10 lượt đo cổng 1 song song (BƯỚC 222): cổng 1 (`-n auto`) và cổng 4 cùng chạy `tests/test_cua_doc_bat_buoc.py`, leader ghi tệp trong lúc ấy (cửa thật ghi một dòng mỗi lần Write) → 2 test đỏ ở cổng 4, xanh khi chạy một mình. Lỗi là trạng thái toàn cục dùng chung; song song chỉ làm nó lộ | cổng 4 (`tools/kiem_test_chay_rieng.py`) ở lượt năm cổng song song | ⚠️ một phần | BƯỚC 222: hai test gọi cửa với `TEMP`/`TMP`/`TMPDIR` riêng (`_goi_tam_rieng` trong `tests/test_cua_doc_bat_buoc.py`) và đếm đúng 1 dòng trên nhật ký riêng (đục: bỏ ghi ở nhánh stdin hỏng / ở đường chính, ghi hai lần → 3/3 đỏ). Lớp còn hở: máy không chặn test KHÁC đếm trên trạng thái dùng chung ở thư mục tạm của máy. `docs/STATE.md` BƯỚC 222 |

| 189 | **băm M0 một thư mục KHÔNG TỒN TẠI ra băm rỗng (`e3b0c442…`, 0 tệp) thay vì nổ.** 24/10 leader băm bản chép cache sau lượt A50 (ĐO 30b) bằng `python -c` có đường POSIX `/c/Users/…` nằm TRONG chuỗi mã: Git Bash đổi đường ở biến môi trường (đo: `/c/Users/cuong` → `C:/Users/cuong`) nhưng không đổi bên trong một chuỗi, nên Python trên Windows không thấy thư mục và `glob` trả rỗng. Phát hiện phụ của BƯỚC 224 để chưa xử lý, cắn thật ngay trong ngày. Lần này báo LỆCH (chiều an toàn); hai thư mục cùng vắng sẽ báo KHỚP giả | dòng M0 in `so_file: 0` cạnh băm | ✅ | BƯỚC 227: `tools/do25_ke_hoach_vao_lenh.py::bam_thu_muc` nổ `FileNotFoundError` khi đường không phải thư mục (`tests/test_do25_ke_hoach_vao_lenh.py`; đục: bỏ phép kiểm / đổi `is_dir` thành `exists` → 2/2 đỏ). `backtest/data.bam_cache` CỐ Ý giữ băm rỗng: `chup_cache_truoc_khi_ghi` dựa vào nó khi `CACHE_DIR` chưa có. `docs/STATE.md` BƯỚC 224, 227 |

| 190 | **đề xuất một quyết định cho người dùng dựa trên một phép đo đọc RỘNG hơn phạm vi nó có.** 24/10 hộp hỏi sau ĐO 30b: leader đặt *"Khai ứng viên tầng 3 (Recommended)"* vì phần tốt lên của ĐO 30 đi với luật nghỉ — nhưng ĐO 30/30b chỉ đo ở ngưỡng 45/50 trong khi đường thật chạy `BUY_THRESHOLD` 62, và leader chưa tra khuôn ứng viên (`cham_bong.LOAI_SPEC` chỉ nhận trọng số), lực, hay cái giá K với UV-001. Người dùng chọn theo đề xuất; ba điều ấy chỉ lộ khi soạn bản khai (sổ A62: nhóm bị chặn −0,21%, n 71) → phải hỏi lại | leader tự thấy khi soạn bản khai, trước khi ký gì | ❌ kỷ luật | Không máy chặn (một câu đề xuất trong hộp hỏi không đi qua cửa nào). Kỷ luật: trước khi đặt `(Recommended)` cho một quyết định về ĐƯỜNG THẬT, tra bằng lệnh ba thứ — phép đo có chạm đúng tham số của đường thật không, khuôn/hạ tầng mà quyết định đòi, và cái giá trên thứ đang chạy. `docs/STATE.md` BƯỚC 228 |
| 191 | **số đếm của phần soát NGOÀI tầm công cụ không tái lập được từ repo.** Lượt soát 13 (BƯỚC 213, 21/10) ghi *"63 câu ứng viên, 52 chưa dấu"* cho `docs/STATE.md` BƯỚC 186–208 bằng một script nằm ở scratchpad của phiên con, nay không còn; lượt 14 dựng lại trên CÙNG cây `efa6a58` ra 64 · 53 (BƯỚC 191: 6 thay vì 5) và không truy ra câu lệch. Quy tắc 2 đòi lệnh tái lập được — một lệnh nằm ngoài repo thì không | phiên con lượt soát 14, khi đối chiếu số của lượt 13 (26/10/2026) | ✅ | `tools/soat_ngoai_cong_cu.py` (BƯỚC 232): `diff <A> <B>` · `state <a> <b> [--cay C]` · `hang-bang [--cay C]`, đọc cây bằng `git show` nên chạy lại được trên commit cũ, bộ lọc NHẬP từ `tools/soat_loi_khai_cu.py` (không chép); công cụ chính in con trỏ sang nó. Tái lập đúng mọi số của lượt 14 (STATE 209–229 @`61221db` 49 · 44 khớp từng BƯỚC; 186–208 @`efa6a58` 64 · 53; hàng bảng 67 · 46; diff `efa6a58`→`61221db` khớp từng tệp). Số 63 · 52 của lượt 13 vẫn không truy được — script ấy đã mất. `tests/test_soat_ngoai_cong_cu.py`, đục thử 13/13 đỏ. `docs/STATE.md` BƯỚC 230, 232 |
| 192 | **ô `nguon` của một mục sổ tay ghi thành TỪNG KÝ TỰ RỜI.** 26/10 (BƯỚC 230) leader đưa `nguon` cho `tools/so_tay.py` `ghi()` là MỘT chuỗi (danh sách 15 tên đã in ra, cộng đuôi *"— 19 nguồn"*); `ghi()` gọi `list(...)` lên nó nên mục BƯỚC 230 của `docs/soat-notebooklm.json` mang 524 phần tử một ký tự, và PR #276 merge với mục hỏng ấy. `kiem_muc` kiểm mọi ô khác của mục (lối thoát, xuống dòng, tiếng Việt, phán quyết) nhưng không kiểm ô này, và không gác nào đọc hình dạng `nguon` | leader, khi mở mục BƯỚC 230 làm khuôn cho BƯỚC 231 (27/10/2026) | ✅ | `kiem_muc` từ chối `nguon` có phần tử không phải chuỗi hoặc ngắn hơn 2 ký tự (một chuỗi qua `list()` luôn ra phần tử một ký tự); `tests/test_so_tay.py::test_SO_THAT_moi_o_nguon_la_DANH_SACH_TEN_khong_phai_tung_ky_tu` đọc sổ thật. Mục BƯỚC 230 dựng lại về 15 tên. Đục thử 5/5 đỏ, hai phát dựng lại đúng lỗi thật. `docs/STATE.md` BƯỚC 231 |
| 193 | **một máy kiểm viết luật bằng câu TỰ NGHĨ RA, chưa đo trên văn THẬT của model — nó bác văn đúng, và trần "2 lần hỏng" đếm cả dòng bác nhầm nên lệnh kẹt.** `hau_kiem_loi.py` (BƯỚC 203–204, 17/10: `a85af2f`, `befd79b`) dựng sáu luật từ đặc tả và văn mẫu do tay viết; kiểu số "văn của model vẫn đọc dấu phẩy là thập phân" và cửa sổ phủ định 25 ký tự đều là lựa chọn có chủ ý, chưa lần nào được thử trên văn model viết. Lần đầu chạm văn thật của Flash-Lite (cron 27/10, run 40543693323) 9 trong 10 dòng BI_BAC của năm lệnh (#118 · #119 · #120 · #122 · #126) bác NHẦM: `17,500` bị đọc thành 17,5 (`so-co-nguon`) và "không chứng minh được … luôn luôn …" bị bác vì cụm cấm cách "không" quá 25 ký tự (`mot-lenh`). Mỗi dòng bác nhầm vẫn ăn một trong `SO_LAN_TOI_DA` = 2 lần, nên cả năm lệnh dừng chờ người, và sửa luật xong dòng cũ vẫn đứng trong tab | leader đọc tab `hau_kiem` sau cron 27/10 (28/10/2026) | ✅ | BƯỚC 234: máy kiểm nhận số kiểu Anh khớp nguyên dạng và phủ định theo mệnh đề "không chứng minh"; `hau_kiem_loi.lan_hong_that` chỉ đếm dòng bác mà văn VẪN trượt máy kiểm hiện hành; `tests/test_hau_kiem_loi.py` giữ bảy token và bốn câu THẬT của tab. Phát lại 16 dòng thật: đạt 5/16 → 15/16, mỗi dòng đổi đều do A hoặc B. Đục thử 45/45 đỏ. Chưa gác được: lượt B1 kế có thể lộ kiểu văn thứ ba — việc giữ là đo trên văn thật TRƯỚC khi chốt luật. `docs/STATE.md` BƯỚC 234 |
| 194 | **một đặc tả khẳng định điều về SỔ THẬT mà không chạy lệnh đo nào.** Đặc tả C1 (BƯỚC 238, 28/10) viết *"trước ngày ấy sổ thật không có lệnh mới"* và đặt cửa sổ ở *"tín hiệu đầu tiên ≥ `NGAY_MO_CONG`"* (28/09); Tầng B của Lát 2 đo ra 20 lệnh có tín hiệu từ 28/08, trong đó bốn lệnh tín hiệu 28/08 và sáu lệnh tín hiệu 25/09 (khớp sáng 28/09 vì lượt quét đầu sau khi cổng mở đọc nến 25/09) | phiên con Lát 2, khi chạy `tools/san_dau.py tuong-duong` lần đầu (29/10/2026) | ❌ | kỷ luật, không máy: số về sổ thật tự trôi (`CLAUDE.md`, mục *Sổ lệnh giấy*) nên không gác bằng test. Dụng cụ nay IN danh sách vị thế mang sang và nhận `--tu-ngay`, nên sai lệch kiểu này hiện ra ngay lần chạy đầu. `docs/STATE.md` BƯỚC 240 |
| 195 | **cổng VN-INDEX của đường quét THẬT đọc thị trường trễ MỘT phiên so với backtest, vì so CHUỖI một cột `time` có hai dạng.** `market_filter.is_vni_bullish` lọc `vni_df["time"] <= signal_date` (từ `025507c`, 10/08); cache CSV có `time` = `2026-09-30` nhưng nguồn mạng, mà Actions dùng vì không có cache, trả `2026-09-30 07:00:00`, và `"2026-09-30 07:00:00" <= "2026-09-30"` là False — nến của chính ngày tín hiệu bị loại. Docstring nói *"tới hết `signal_date`"*. Trên sổ thật từ 28/09: 3/24 ngày tín hiệu đổi phán quyết (30/09 · 23/10 · 26/10), các lệnh #126 · #127 và #128–#133 qua cổng chỉ nhờ độ trễ, ngày 23/10 cổng chặn oan 5 tín hiệu điểm ≥ 62. Cùng hình dạng còn ở `nhat_ky_vi_sao.vni_so_voi_ma50` (bối cảnh ghi nhật ký) và `san_dau.NguonVni` (bản chép của bộ phát lại, vốn CỐ Ý lặp lại độ trễ) | phiên con Lát 2 (BƯỚC 240) thấy ở FRT · GVR; phiên con BƯỚC 241 đo (29/10/2026) | ✅ | so ngày 10 ký tự ở cả ba chỗ; `tests/test_cong_vni_nen_cung_ngay.py` (ba dạng cột `time` × hai chiều × ba dạng `signal_date`, và gác AST cấm `X["time"] <=` trần trong hai hàm), `tests/test_san_dau.py::test_nguon_vni_hai_dang_cot_time_doc_CUNG_nen`. Đục thử 11/11 đỏ ở lượt đầu, trong đó dựng lại nguyên văn lỗi. Chưa gác được: một chỗ MỚI so chuỗi cột `time` với một ngày trên đường vào lệnh (gác AST chỉ canh hai hàm đã biết). `docs/STATE.md` BƯỚC 241 |
| 196 | **đường quét THẬT xử lý CÙNG MỘT nến đã đóng 2–3 lần mỗi ngày, và `evaluate_open` không lặp lại được: lượt sau cắt lệnh bằng cái cắt lỗ mà lượt trước vừa nâng từ chính nến ấy.** Chú thích ở `run_daily` (BƯỚC 123, `41bb329`) khẳng định *"phiên ấy đã xử lý thì lượt này không đổi gì (khớp, chấm, nâng stop đều cho cùng kết quả trên cùng nến)"* — sai: lượt 1 nâng cắt lỗ lên 0,93 × giá đóng cửa, lượt 2 so ĐÁY của cùng nến với cắt lỗ mới (trái bất biến 3). Ca thật: MSR #119, nến 01/10, đáy 54.300 giữa cắt lỗ cũ và mới 54.498, 3 dòng quyết định, lệnh cắt ở 54.400. Đo trên sổ thật: 1/7 lệnh STOP_LOSS từ 28/09 mang đúng hình dạng này; không lệnh nào vào lại cùng nến. Phiên con Lát 2 thấy MSR nhưng không đo cả quần thể | phiên con Lát 2 tái lập MSR bằng cách chạy phiên 01/10 hai lần (BƯỚC 240); phiên con BƯỚC 241 đo quần thể (29/10/2026) | ✅ | `run_daily.tra_nen_da_xu_ly` + `PaperTradingJournal.nen_da_xu_ly`: mã đã có dòng quyết định của nến thì bỏ qua; `buoc_phien` không đổi. `tests/test_moi_nen_xu_ly_mot_lan.py` (ca MSR, đối chứng hành vi cũ, mọi đường ghi dấu, gác AST vòng quét). Đục thử 17/17 đỏ ở lượt đầu, trong đó dựng lại nguyên văn lỗi. Chưa gác được: một đường mới của `buoc_phien` trên sổ thật mà không ghi dòng quyết định sẽ lặng lẽ thành "chưa xử lý" (test tham số hoá liệt kê chín đường hiện có). `docs/STATE.md` BƯỚC 241 |
| 197 | **một đặc tả đòi HAI điều không đi cùng nhau, và chưa ai thử bằng một con số.** Đặc tả C1 mục 8.1 (BƯỚC 238, 28/10) viết đóng góp một phiên của vị thế đang giữ là `w × (đóng cửa_t / đóng cửa_{t-1} − 1)` VÀ đòi gác bảo toàn *"tổng đóng góp qua các phiên = `size_pct/100 × net_return_pct` (sai số số học)"*. Tổng các lợi nhuận đơn mỗi phiên KHÔNG bằng lợi nhuận đơn cả kỳ (+10% rồi −10% cộng 0, nhân −1%): chênh nằm ở số hạng bậc hai, cỡ nửa phương sai nhân số phiên, không phải sai số làm tròn | phiên con BƯỚC 242 (Lát 3a), khi viết `dong_gop_lenh` rồi viết gác bảo toàn bằng công thức ĐÓNG đầu mút (29/10/2026) | ✅ | Đường vốn dùng `w × Δgiá / giá vào` (lệnh giữ SỐ CỔ PHIẾU cố định, đúng nghĩa *"không tái đầu tư"*), thu gọn về `w × (ra − vào) / vào` nên gác bảo toàn có nghĩa. `tests/test_san_dau_bang.py` đục thử dựng lại NGUYÊN VĂN công thức của đặc tả (chia cho đóng cửa hôm trước) và gác bảo toàn đỏ. `docs/STATE.md` BƯỚC 242 |
| 198 | **một lệnh JS cho trang NotebookLM chờ BÊN TRONG trang bằng `setTimeout`, và khi khung trình duyệt ẩn (`document.hidden`) `setTimeout` bị bóp đến mức không bao giờ xong.** Bản đầu của BƯỚC 246 (30/10/2026) dựng lệnh chờ trả lời xong gồm vòng `await new Promise(r => setTimeout(r, 750))` tối đa 38 s, cùng vòng chờ 5 s trong lệnh gửi và các `await` 250–500 ms trong lệnh xoá nhật ký; kiểm bằng DOM giả (đồng hồ giả, không bóp timer) đều xanh. Leader chạy thật: `javascript_tool` chết ở 45 s vì cửa sổ Claude không hiện, `document.hidden` là true, và MỘT `await setTimeout(750)` đứng riêng cũng không xong trong 45 s; đọc đồng bộ thì tức thì, `await crypto.subtle.digest` vẫn xong | phiên con BƯỚC 246 (30/10/2026), leader đo khi chạy lệnh thật | ✅ | Mọi lệnh JS của `tools/so_tay.py` đồng bộ (chỉ `await` băm); việc chờ là của người gọi, và "xong" là chuỗi lần chụp cùng sha256 (`LAN_CHUP_GIONG`). `tests/test_so_tay_trinh_duyet.py::test_KHONG_lenh_JS_nao_hen_gio_vi_khung_an_bop_setTimeout` cấm `setTimeout`, `setInterval`, `requestAnimationFrame`, `new Promise` trong mọi lệnh; DOM giả của file ấy NỔ nếu lệnh gọi `setTimeout`. Bài học tổng quát: một DOM giả chỉ kiểm LOGIC, không kiểm MÔI TRƯỜNG trang chạy (khung ẩn, bóp timer) — phần môi trường chỉ lộ khi leader chạy lệnh trong trình duyệt thật. `docs/STATE.md` BƯỚC 246 |
| 199 | **một lệnh JS mang escape `\uXXXX` của ký tự NGẮT DÒNG trong một regex literal; đường truyền của công cụ trình duyệt đổi nó thành ký tự thật và lệnh không biên dịch được.** `chup` của BƯỚC 246 (30/10/2026) dò ký tự vô hình bằng `/[\u0000-\u0009…\u2028\u2029…]/g`; qua `javascript_tool` và `browser_batch`, `\u2028`/`\u2029` thành LINE SEPARATOR / PARAGRAPH SEPARATOR thật, kết thúc regex giữa chừng: `SyntaxError: Invalid regular expression: missing /`. Test `test_MOI_lenh_JS_bien_dich_duoc` xanh vì nó đọc tệp từ đĩa bằng node, không qua đường truyền | phiên con BƯỚC 246 (30/10/2026), leader chạy lệnh thật | ✅ | Lệnh JS không mang `\u` nào (so mã ký tự bằng `charCodeAt` và số 0x…); gác `tests/test_so_tay_trinh_duyet.py::test_KHONG_lenh_JS_nao_mang_escape_unicode_hay_ky_tu_ngat_dong_unicode` đục thử được (đưa `'\u2028'` trở lại thì đỏ). Cùng họ lỗi 198: môi trường chạy của lệnh (đường truyền, khung ẩn) chỉ lộ ở lượt chạy thật; mỗi lệnh JS đi qua đúng MỘT lần `javascript_tool`, không qua `browser_batch`. `docs/STATE.md` BƯỚC 246 |
| 200 | **một MÁY ĐO (mô hình sinh của phép thử độ phủ) giả định một cấu trúc phụ thuộc mà chưa ai đo bằng chuỗi thật, và mọi kết luận "độ phủ dưới 90%" đứng trên giả định ấy.** BƯỚC 243 (29/10/2026) dựng mô hình sinh với "tự tương quan do vị thế chồng nhau (trung bình trượt cửa sổ 20 phiên của nhiễu)" và đo độ phủ 48,1–84,6% ở cả 27 ô (`python -c` trên `git show a619cbe:docs/san-dau-do-phu.json`; bản đầu của dòng này viết "54–85%", lấy nhầm dải của riêng `L` = 10); bàn giao đọc đó là "khối bootstrap ngắn hơn tự tương quan ~20 phiên" (giả thuyết chưa kiểm). BƯỚC 248 (30/10) đo chuỗi thật (tài khoản vào lệnh NGẪU NHIÊN trừ e×rổ trên cache `acf6dca1…`, không dùng lệnh nào của sổ thật): tự tương quan bậc 1 = 0,03–0,04, hệ số phương sai 0,97–1,15; mô hình cũ 0,87–0,94 và 8,5–16. Trung bình trượt của nhiễu mô tả lợi nhuận một cửa sổ 20 phiên, KHÔNG phải đóng góp MỖI PHIÊN của một sổ vị thế (trọng số biết trước nên lợi nhuận phiên không tự tương quan). Dưới mô hình đúng (GARCH-t), khối 10 phiên vẫn hỏng ở n = 40 (84–87%) nhưng vì ÍT KHỐI, không vì phụ thuộc dài | BƯỚC 248, việc 1 của đề bài: kiểm mô hình với thực tế TRƯỚC khi nhận giả thuyết (30/10/2026) | ✅ | `tools/san_dau.py kiem-mo-hinh` in chuỗi thật cạnh mô hình; `tests/test_san_dau_mo_hinh.py` ghim ACF và hệ số phương sai của mô hình mới trong khoảng đo được và giữ bản ghi vì sao mô hình cũ bị bác (`test_mo_hinh_cu_BI_BAC_…`). ⚠️ Hai giả định còn lại (thành phần chung 0,5, mặt nạ không giữ) CHƯA đo được; chuỗi thật là null (vào lệnh ngẫu nhiên) nên tự tương quan của một phương án CÓ tín hiệu chưa biết. `docs/STATE.md` BƯỚC 248 |
| 201 | **một ĐỊNH DANH nội bộ (`ck.nguon` = `thuy_trieu` / `pha_wyckoff`; và chữ `pha_wyckoff` trong một ghi chú của `ghep_chu_ky`) hiện ra cho người đọc trong khối chi tiết của app, mà gác lời vẫn xanh.** Gác lời của đặc tả 7.2 (Lát 2, trong `tests/test_cau_truc_gia_lat2.py`) chỉ canh các từ cấm hứa dự báo, không canh định danh nội bộ; câu "Chu kỳ 4 giai đoạn: Markdown; nguồn thuy_trieu; …" qua cả Lát 2 và bản đầu của Lát 3 và chỉ lộ khi leader mở khối chi tiết trên app thật (02/11/2026) | leader, xem tay trên `http://localhost:8521/` | ✅ | Ô và khối đi qua `TEN_NGUON` (tên người đọc); gác định danh `_ro_dinh_danh` trong `tests/test_cau_truc_gia_lat3.py` bắt snake_case ở MỌI chuỗi hiển thị (hằng chuỗi của khối `app.py` và 2.444 chuỗi sinh lúc chạy); ba đột biến lộ lại định danh đều đỏ. Bài học: một gác lời phải canh cả cái KHÔNG ĐƯỢC LỘ ra màn hình (định danh, tên trường, mã lỗi), không chỉ cái không được hứa; và chuỗi do mã ghép lúc chạy từ một trường nội bộ là chỗ rò thường gặp nhất. `docs/STATE.md` BƯỚC 250 |
| 202 | **một ĐỐI CHỨNG của máy đo xanh vì nó tính vế "đúng" và vế "đo" từ CÙNG một mảng, và test "phải trượt" trượt vì một lý do KHÁC lý do nó sinh ra để kiểm.** `doi_chung_i` của `tools/do_dow_cau_truc.py` (BƯỚC 251, đồng nhất thức "luôn giữ = rổ trừ một vòng phí") bản đầu ghép lợi nhuận "của động cơ" bằng cách dựng lại `(1+qua_dem)(1+trong_phien)−1` thẳng từ các mảng đầu vào, rồi so với đóng_cuối/mở_đầu − 1 cũng dựng từ các mảng ấy: phép so không đi qua `chay_dong_co` nên không thể bắt một lỗi của động cơ (ngày vào lệch một phiên, lợi nhuận ngày vào). Test "phải trượt" của nó dựng `MaTran` bằng `_mt` với `dong` toàn 1, nên đồng nhất thức vỡ vì dữ liệu dựng chứ không vì lỗi bơm vào. Vòng đột biến thứ nhất để sống sót 17/52 phát (trong đó đối chứng (iii), khoá giữa-các-ngày của cuối vùng, nhãn kịch trần/sàn của `dung_ma_tran`), vòng thứ hai bắt thêm hai gác giả; phát đáng nói nhất: sửa `doi_chung_i` đi qua động cơ phơi ra rằng ngày đầu của ma trận KHÔNG vào được (không có mục tiêu biết từ ngày trước) và rổ tham chiếu `lai_ro_theo_ma` tính ngày ấy là mở→đóng: hai bên lệch nhau đúng một ngày, mà phép so cũ che đi | chính tôi, đọc lại các phát đột biến sống sót trong lượt viết gác (03/11/2026) | ✅ | `doi_chung_i` chạy từng mã một làn qua `chay_dong_co` và so với đóng_cuối / mở_vào − 1 với ngày vào là ngày đầu có mức đầu tư > 0; `tests/test_do_dow_cau_truc.py::test_DOI_CHUNG_i_trượt_khi_dong_co_thieu_mot_ngay` bơm sai số vào lợi nhuận qua đêm Ở GIỮA vùng (giữ nguyên giá đóng cửa) và đòi đồng nhất thức vỡ; `…chuan_i…` ghim x_(i) = −chi phí. Bài học: một đối chứng "đồng nhất thức" chỉ có nghĩa khi vế đo ĐI QUA đúng hàm nó canh, và test "phải trượt" phải bơm ĐÚNG MỘT sai số vào dữ liệu đang xanh chứ không dựng một dữ liệu khác. `docs/STATE.md` BƯỚC 251 |
| 203 | **một ĐỐI CHỨNG ký trước đòi một giá trị mà một phép liệt kê trên ca nhỏ không cho, rồi lời chẩn đoán gọi phần dư là "chưa giải thích hết" trong khi tính ra được.** ĐO 34 (ii) (BƯỚC 245, ký 30/10/2026) đòi x̄ của chuẩn đồng bộ thời gian ≈ 0 trong 2 SE; chuẩn ấy giữ tỷ lệ thời-gian-trong-thị-trường của từng mã, mà tỷ lệ ấy tương quan với độ trôi của mã, nên kỳ vọng ≠ 0 (BƯỚC 251: 30,47 SE). BƯỚC 251 chẩn đoán bằng công thức xấp xỉ (2,12e-5 so với đo 2,63e-5) thiếu hai yếu tố — r_rổ lấy trên cửa sổ của từng mã kèm trọng số số-ngày hiện diện, và dịch vòng chỉ ≥ 252 chứ không đều trên [0, n) — rồi ghi "còn chênh +0,5e-5 chưa giải thích hết", và đề xuất ứng viên "quy ước nửa ngày" mà sau này đo chỉ đóng góp 0,16 SE. Phép liệt kê mọi dịch chuyển (BƯỚC 252) cho 2,7446e-5, lệch 0,91 SE so với đo. Cùng hình dạng với ĐO 8 ("số học tính tay bác nó"): kỳ vọng ký cho một phép đo MỚI chưa từng được tính tay trên một ca nhỏ trước khi ký | chính tôi, khi viết `ky_vong_dich_giai_tich` ở BƯỚC 252 (03/11/2026); chữ ký 30/10/2026, sống 4 ngày | ✅ | đối chứng (ii) sửa thành đối chiếu kỳ vọng giải tích liệt kê, viết thẳng từ định nghĩa, độc lập động cơ (`tests/test_do_dow_cau_truc.py::test_KY_VONG_GIAI_TICH_bang_dong_co_khi_liet_ke_MOI_cap_dich_chuyen` đòi nó bằng trung bình CHÍNH động cơ khi liệt kê mọi cặp dịch chuyển; `…::test_DOI_CHUNG_ii_BAT_loi_gai_he_thong_va_im_khi_dong_co_lanh` đòi nó trượt khi gài lỗi). Bài học: trước khi KÝ một kỳ vọng cho phép đo mới, tính nó bằng liệt kê trên một ca nhỏ; và một đối chứng chưa từng được CHỨNG MINH là trượt được (gài lỗi) thì chữ ĐẠT của nó không nói gì. `docs/STATE.md` BƯỚC 252 |
| 204 | **một ĐỐI CHỨNG ký trước đòi phát lại sổ trên KHUNG GIÁ HÔM NAY mà bản cơ sở chưa từng được chạy thử trên dữ liệu thật, nên nó không thể đạt.** ĐO 35 (BƯỚC 271, ký 12/11/2026) đòi bản cơ sở tái lập từng chữ số ngày ra · lý do · giá ra của #122 và của 18 lệnh còn lại, "loại quá 2 lệnh là K0". Lượt hiệu chuẩn BƯỚC 272 (13/11/2026, chỉ bản cơ sở): #122 ra 01/10 thay vì 09/10 (khung hôm nay đã điều chỉnh từ nến đầu, lượt thật thấy nguồn chưa điều chỉnh tới 09/10) và 6/18 không tái lập — khung hôm nay mang điều chỉnh của sự kiện rơi SAU lượt xử lý (TCB 29/10, MSR 30/10, BAF 27/10, GVR 10/11), dòng quyết định cho mã đang giữ chỉ có từ lượt 01/10 và `nhat_ky` chỉ từ #118. BƯỚC 270 mục E đã kiểm sự kiện trong cửa sổ của từng lệnh, không kiểm sự kiện sau lượt nhưng trước hôm nay. Cùng hình dạng lỗi 203: kỳ vọng ký cho một phép đo MỚI chưa từng được thử trên dữ liệu thật trước khi ký | chính tôi, khi chạy `tools/do35_chinh_thang_gia.py doi-chung` ở BƯỚC 272 (chữ ký 12/11/2026, sống 1 ngày) | ❌ | kỷ luật, không máy: cần sổ thật và mạng nên không gác bằng test. Đã đóng bằng ĐO 36 (quần thể đối chứng theo LUẬT E1 · E2 · E3, `docs/TIEU-CHI-DOC-TRUOC.md` `## ĐO 36`) và dụng cụ có test riêng trên dữ liệu dựng tay (`tests/test_do35_dung_cu.py`). Bài học: trước khi KÝ một ĐO có phát lại, chạy thử đối chứng (bản cơ sở so với sổ) trên dữ liệu thật, không in số tiêu chí — rẻ hơn một BƯỚC. `docs/STATE.md` BƯỚC 272 |
| 205 | **một lượt đột biến báo "37/37 đỏ" trên một BASELINE ĐỎ.** BƯỚC 289 (20/11/2026): thêm `import datetime` vào dụng cụ `tools/hieu_chuan_thi_truong_gia.py` mà danh sách nhập được phép của gác G3 trong `tests/test_hieu_chuan_thi_truong_gia.py` chưa có `datetime`, nên MỘT test đỏ TRƯỚC mọi đột biến. `va_an_toan.dot_bien_bo` chỉ hỏi *"lệnh có thất bại không"*, nên cả 37 phát (kể cả phát không đổi hành vi) in `DO` và tổng kết `37/37 do`, `SONG: []` — một bộ gác vừa đỏ vừa vô dụng báo cáo thành một bộ gác hoàn hảo. Lộ ra vì một phát ĐỘT BIẾN TƯƠNG ĐƯƠNG (`int(luong)` → `luong` sau một kiểm kiểu đã loại mọi giá trị khác) cũng "chết", mà nó không thể chết. Chạy lại trên baseline xanh: 35/37; hai phát sống sót, một tương đương, một là ngưỡng 2 sai số của mức 0× chưa có ca biên (nay có) | chính tôi, lượt đục 20/11/2026, nhờ nghi ngờ phát tương đương | ⚠️ một phần | kỷ luật cho tới khi `va_an_toan.dot_bien_bo` tự chạy lệnh MỘT lần trên mã chưa đục và nổ nếu đỏ (CHƯA làm: đổi công cụ dùng chung, ngoài phạm vi BƯỚC 289). Bộ đục của BƯỚC 289 (ngoài repo) nay tự kiểm baseline trước và dừng nếu đỏ. Bài học: số *"n/n đỏ"* chỉ có nghĩa khi baseline xanh; một lượt đục mà MỌI phát đỏ, kể cả phát vô hại, là dấu hiệu baseline đỏ chứ không phải gác tốt. `docs/STATE.md` BƯỚC 289 · **ĐÓNG 19/12/2026 (BƯỚC 330):** `va_an_toan.dot_bien_bo` chạy lệnh MỘT lần trên file chưa đục trước phát đầu tiên; đỏ thì nổ `va_an_toan.NenDoKhongXanh` (lệnh, mã thoát, 20 dòng cuối của stdout + stderr), không đục phát nào, không in gì. Giá: thêm đúng một lượt chạy lệnh mỗi lần gọi (bộ rỗng: không chạy). `dot_bien` (đơn) KHÔNG đổi: kết quả của nó là một `bool` người gọi tự đọc và `mong_doi` đã cho thử ca nền xanh. Gác: `tests/test_bo_dot_bien.py` (6 test mới; 4 đỏ trước khi sửa); đột biến 16/16 đỏ sau khi đóng hai phát sống sót (thông báo lỗi nêu `lệnh` bằng chuỗi chỉ lệnh mới có; stderr phải có mặt). `docs/STATE.md` BƯỚC 330 |
| 206 | **một test của tôi so một danh sách file với danh sách có THỨ TỰ của phép duyệt cây — so danh sách theo thứ tự duyệt cây; NTFS trả theo bảng chữ cái, Linux không.** BƯỚC 293 (21/11/2026): `tests/test_tang2_thi_truong_gia.py::test_P4_G1_den_G5_cung_xanh_cho_module_va_dung_cu_tang2` thu các file nhập module Tầng 2 từ `duyet_repo.duyet` rồi `assert nguoi == [danh sách theo bảng chữ cái]`. Ở BƯỚC 292 danh sách chỉ một phần tử nên thứ tự vô nghĩa; BƯỚC 293 thêm hai dụng cụ (`tools/oracle_tang2_thi_truong_gia.py`, `tools/chay_vong_tang2_thi_truong_gia.py`) làm nó thành ba mà không đổi phép so. Trên Windows/NTFS `duyet` trả theo bảng chữ cái nên năm cổng xanh; trên runner Linux của CI nó trả dụng cụ oracle trước và test đỏ (run 44881245658, sự kiện `pull_request`, 1 failed / 5618 passed). Hai danh sách người-nhập-module khác ở `tests/test_vong_hoc_thi_truong_gia.py` và `tests/test_san_dau.py` là TẬP nên không bị | leader đọc CI của PR #339 (21/11/2026); không cổng nào ở máy bắt được vì máy là NTFS | ⚠️ một phần | Ca này đóng: `sorted(nguoi) == [...]`. Dựng lại bằng đục: đảo ngược phép duyệt làm test CŨ đỏ và để test MỚI xanh; bỏ một file mong đợi, thêm một file lạ, hay đổi `==` thành `!=` vẫn đỏ (sáu phép: S0 xanh trên thứ tự thật của Windows, S1 đỏ, S2 xanh, S3 · S4 · S5 đỏ). Quét lớp bằng AST trên 33 file test có dùng `duyet_repo`: 16 phép `Tên == [chuỗi…]` ở 11 file, đọc từng phép nhiều phần tử — đều đã `sorted`, hoặc là thứ tự GỌI/ghi chứ không phải thứ tự cây; ca duy nhất là ca đã sửa. Một gác chung KHÔNG làm vì 16 phép ấy gần như toàn dương tính giả. Lớp còn hở: không máy nào chặn một gác MỚI so danh sách theo thứ tự duyệt; kỷ luật là gom kết quả duyệt thành TẬP hay `sorted` trước khi so, và nhớ rằng cổng 1 ở máy NTFS không thể bắt lớp này. `docs/STATE.md` BƯỚC 293 |
| 207 | **một BẢNG LỊCH viết tay được kiểm bằng dữ liệu tới một ngày rồi đứng yên, và một ngày nghỉ Sở thông báo SAU đó làm cái chuông dựng trên nó kêu oan — bằng một câu khẳng định như sự thật điều bảng không thể biết.** BƯỚC 298 (25/11/2026): `lich_giao_dich.NGAY_NGHI` kết thúc ở 02/09/2026 và lần kiểm bằng nến VN-INDEX duy nhất (162/162) chỉ phủ tới 28/08; HOSE (thông báo 11/11) và HNX (10/11) nghỉ giao dịch thứ Ba 24/11/2026 (Ngày Văn hóa Việt Nam, Nghị quyết 28/2026/QH16) nên bảng đếm 24/11 là phiên, và lượt `chuong-nguon-dung` 45482977642 (24/11 20:38 UTC) đỏ với câu *"Thị trường KHÔNG nghỉ những ngày này."*. Từ 29/08 tới 24/11 bảng chưa từng được dữ liệu kiểm lại; chiều "bảng nói CÓ mà không có nến" lệch đúng 1 ngày (59 dự kiến, 58 nến) | leader đọc lượt chuông đỏ sáng 25/11/2026; không cổng nào ở máy hay CI bắt được vì bảng là dữ liệu viết tay và không máy nào biết thông báo của Sở | ⚠️ một phần | Ca này đóng: thêm `2026-11-24`, và `tests/test_lich_giao_dich.py` mục 9 ghim **58 phiên VN-INDEX thật** 03/09 → 23/11 để bảng khớp ở hai chiều (`test_bang_khop_cac_phien_VN_INDEX_that_sau_28_08_CA_HAI_CHIEU`); lời nhắn `NGUON_DUNG` nay nói kết luận đến từ *bảng lịch trong repo* và gọi tên cách giải thích khác (*Sở thêm ngày nghỉ sau khi bảng được viết*), ghim bằng `test_loi_nhan_NGUON_DUNG_noi_ro_do_la_BANG_LICH_va_goi_ten_cach_giai_thich_khac`. Dựng lại bằng đục (cơ sở xanh trước, lỗi 205): 10 phát, 10 đỏ, 0 sống (`vibe_logs_298/dot_bien_298.log`). Lớp còn hở: danh sách ghim phải được nối thêm BẰNG TAY mỗi lần đo nến mới; 25/11 → 31/12 vẫn là lịch công bố chưa có nến đối chiếu, nên một ngày nghỉ thông báo muộn nữa sẽ lại kêu oan MỘT lần (lời nhắn nay chỉ đúng chỗ để kiểm) cho tới khi người ta thêm nó. Càn quét 9 nơi dùng bảng (chỉ đọc): chữ tiến độ app của `cham_xac_nhan` cao hơn 1 phiên từ 24/11 (≈ 17/252, đúng 16); `docs/LO-TRINH.md` ghi `65 274` mà lệnh nay in `64 274` (chưa sửa: file luật). `docs/STATE.md` BƯỚC 298 |
| 208 | **một test mô tả trạng thái TRƯỚC một lượt chạy mà ĐỌC file trạng thái THẬT của lượt chạy: nó xanh chừng nào file chưa tồn tại, và đỏ ngay lần đầu file có mặt.** BƯỚC 295 (23/11/2026) viết 102 test cho `tools/chay_chinh_thuc_thi_truong_gia.py`; 19 trong số đó dựng cửa `kiem_cong` bằng git giả nhưng để `ket_qua_hien_co=None`, nên cửa rơi về `doc_ket_qua_hien_co()` và đọc `docs/thi-truong-gia-ket-qua.json` THẬT. Lúc ấy file chưa có nên cả 19 xanh (cổng 1 · 4 xanh ở BƯỚC 295). BƯỚC 296 (25/11/2026) chạy xong ba dòng hạt, file có mặt với ba dòng `XONG`, và 19 test đỏ ở cổng 1 và cổng 4 (`dong hat 2 DA chay xong`, rồi `3 == 2` ở các phép đếm số điều thiếu). Test mô tả đúng trạng thái trước lượt chạy; lỗi là nó không CÁCH LY khỏi file mà lượt chạy sẽ tạo | chính tôi viết bộ test ở BƯỚC 295 mà không nhìn ra được vì file chưa tồn tại; cổng 1 · 4 ở BƯỚC 296 (25/11/2026) bắt, ngay lần đầu cam kết file kết quả | ✅ | `tests/test_chay_chinh_thuc_thi_truong_gia.py`: fixture tự động `_khong_doc_ban_ghi_chinh_thuc_that` thay `doc_ket_qua_hien_co` bằng hàm trả `None` cho đường mặc định và giữ nguyên cho mọi đường khác; ba test mới đọc FILE THẬT (ba dòng hạt `XONG` và cửa từ chối từng dòng cả khi `--tiep-tuc`, `sha_do` khớp thân ĐO 37 ở cây, `tong_hop` ra TRƯỢT đúng ở A0 và PT với mọi giá trị). Đột biến 10/10 đỏ trên cơ sở xanh (105 passed): bỏ điều kiện XONG, `chuan_hoa` đổi kết quả, A0 luôn đạt; bỏ `autouse` (đỏ đúng 19 test cũ) và fixture không cách ly; lật năm giá trị đã lưu. Bài học tổng quát: một dụng cụ có TRẠNG THÁI chính thức (file kết quả, sổ, bản ghi dòng hạt) mà test của nó đọc mặc định thì mọi test mô tả trạng thái TRƯỚC phải tiêm trạng thái hoặc có fixture cách ly NGAY khi viết, không đợi file xuất hiện; không máy chặn được lớp này từ trước (chính file chưa có), kỷ luật cho dụng cụ kế (ĐO mới, dòng hạt 6+). `docs/STATE.md` BƯỚC 296 |
| 209 | **một golden đóng băng DỮ LIỆU nhưng để ĐỒNG HỒ chạy thật: xanh lúc viết, đỏ 10 ngày sau khi không một dòng mã đổi.** `tests/test_gop_cua_so_288.py` (BƯỚC 288, `6a79ca6`, 20/11/2026) phát lại JSON thô chụp 20/11/2026 qua `collect`; `data_quality.validate_ohlcv` so nến cuối với `today_vn()` (`data_quality.py:283`, nhánh `as_of` rỗng) và CHẶN từ 10 ngày (`STALE_BLOCK_DAYS`). Từ 30/11/2026 `collect` trả FAILED, ghi chú `quet: trang thai FAILED`: `main` sạch (`e72d093`) cho **7 failed, 22 passed** ở file ấy, và cổng 4 của BƯỚC 310 đỏ theo. Lỗi nằm ở TEST (mã đúng): cùng họ với lỗi 208 (test đúng ở lúc viết) nhưng trục khác, THỜI GIAN thay vì file trạng thái | leader chạy bộ test gốc `main` ngày 01/12/2026; gate log BƯỚC 310 (*"dữ liệu cũ 11 ngày"*) | ⚠️ | `tests/test_gop_cua_so_288.py::_dong_bang_dong_ho` (đóng băng `data_quality.now_vn` ở thời điểm chụp, không đổi mã sản xuất) + plugin `tests/dich_dong_ho_60_ngay.py` (dịch `now_vn` +60 ngày, chỉ nạp bằng `-p`) + `tests/test_dong_ho_dich_60_ngay.py` (chạy bốn file đi qua `validate_ohlcv` dưới đồng hồ +60 ngày, và chứng minh plugin dịch thật, kể cả ca đối chứng không nạp; pytest con chạy CÁCH LY — `pytest.ini` cạnh file mẫu, `cwd=tmp_path` — sau một ca flaky cùng ngày khi một thư mục lạ trong `%TEMP%` biến mất giữa lúc pytest duyệt, được chứng minh bằng plugin `tests/gia_lap_thu_muc_mat.py`). Đục 22/22 đỏ (cả đục BƯỚC 312: bỏ lời gọi đóng băng làm đỏ cả file 288 lẫn gác +60 ngày). **Lớp còn hở:** gác chỉ phủ bốn file và chỉ dịch `now_vn`; mã gọi thẳng `datetime.now()` / `date.today()` / `time.time()` (vd. `market_filter`) không bị dịch, và một test MỚI để đồng hồ thật lọt vào chỉ bị bắt nếu ai thêm nó vào `FILE_NHAY_NGAY` hoặc chạy lượt quét cả bộ bằng tay (lệnh ở STATE). `docs/STATE.md` BƯỚC 312 |
| 210 | **một đường lệnh THẬT (mọi tham số để mặc định) mà rào pytest từ chối chạy và mọi test TIÊM giả, nên nhánh mặc định chưa bao giờ chạy: nó nổ ngay lần chạy thật đầu tiên, trước mọi con số.** `tools/mo_ta_dow_hai_chi_so.py` (BƯỚC 309, `a66a992`, 28/11/2026): `chay_chinh_thuc` bọc `http=None` trong `http_chi_nguon(None, ng.NGUON_IBOARD)`, hàm bọc gọi `None(url, accept)`. Lượt chính thức ĐO 39 (BƯỚC 311, 02/12/2026, `origin/main` `62d7bef8e3fca723fb18fc5e08ff0f8c29d1acad`, `--kiem-cua` đã báo CỬA MỞ) thoát mã 1 với `TypeError: 'NoneType' object is not callable` ở `mo_ta_dow_hai_chi_so.py:829`, log 1401 byte, file kết quả của ĐO 39 KHÔNG được ghi. Dòng 846 (`CC.lay_ba_chuoi(..., http=http)`) sống vì `nguon_gia_cong_khai.lay_ohlcv` có `http = http or _http_json`. 207 test (BƯỚC 309) và 13 test (BƯỚC 310) luôn tiêm `http` và `git` giả, và rào pytest ở `chay_chinh_thuc` từ chối `http is None`: chính rào an toàn che nhánh mặc định | lượt chạy chính thức BƯỚC 311 (02/12/2026), nổ trước mọi con số (không ai thấy số nào) | ⚠️ | `tools/mo_ta_dow_hai_chi_so.py::http_chi_nguon` thêm `http = ng._http_json if http is None else http` (một dòng, không đổi phép đo); `tests/test_do39_duong_mang_that.py` chạy dòng lệnh THẬT trong tiến trình con `python -I` (không `pytest` trong `sys.modules`, rào giữ nguyên từng chữ) với mạng, git, `time.sleep` và đường ghi file bị thay Ở TẦNG THẤP NHẤT (`requests.get`, `subprocess.run`, `time.sleep`, `va_an_toan.ghi`), dữ liệu TỔNG HỢP; kèm ba test rào pytest ở tiến trình cha. Đục 7/7 đỏ (bỏ dòng sửa · bọc nhầm nguồn · hàm bọc cho qua URL khác · tắt rào · rào mất vế `http is None` · rào mất vế `git is git_that` · thay bằng hàm giả). **Lớp còn hở:** gác chỉ phủ MỘT dụng cụ; `grep -ln "http=None" tools/*.py *.py` chỉ thấy hai file (dụng cụ này và `nguon_gia_cong_khai.py`, nơi `None` được xử lý), nhưng một dụng cụ chính thức MỚI có đường mặc định riêng phải tự có gác kiểu này ngay khi viết (kỷ luật, không máy chặn). `docs/STATE.md` BƯỚC 314 |
| 211 | **một gác khoá "tệp chưa có" như BẤT BIẾN trong khi chính kế hoạch cho trạng thái ấy kết thúc ở một BƯỚC đã định, và đề bài của BƯỚC ấy không liệt kê các gác đó: tệp ra đời thì chín test đỏ và hai cổng đỏ.** `docs/do39-ket-qua.json` là sản phẩm của lượt chạy chính thức ĐO 39 (BƯỚC 311). Hai file test khoá "tệp chưa có": `tests/test_mo_ta_dow_hai_chi_so.py` (BƯỚC 309, `a66a992`, 28/11/2026: `assert not DUONG_THAT.exists()` ở test cuối và ở một test chạy thử) và `tests/test_do39_duong_mang_that.py` (BƯỚC 314, `ca17c41`, 02/12/2026: cùng assert ở ba chỗ, và các test đầu-cuối chạy dòng lệnh thật không ghim `Path.exists`, nên cửa 6a của `--chinh-thuc` từ chối ở trạng thái thật). Lượt năm cổng đầu tiên trên commit chứa tệp (BƯỚC 311, 02/12/2026): cổng 1 đỏ 9 test (7 ở file BƯỚC 314, 2 ở file BƯỚC 309), cổng 4 đỏ 2 file. Đề bài BƯỚC 311 không liệt kê các test ấy, dù "tệp ra ở BƯỚC 311" là điều của chính kế hoạch | năm cổng của chính BƯỚC 311, trên commit chứa tệp, trước khi mở PR; tuổi sống 4 ngày (309 → 02/12) | ⚠️ | commit 3 của PR BƯỚC 311, CHỈ test (dụng cụ, `docs/TIEU-CHI-DOC-TRUOC.md`, `app.py` không đổi): "phải chưa có" đổi thành băm sha256 GHIM của tệp thật (`SHA_KET_QUA_MOT_LUOT`, quy CRLF về LF; ở hai file test, một test giữ hai bản giống nhau), tiến trình con đầu-cuối ghim `Path.exists` HẸP cho đúng đường kết quả thật (một phép thăm dò ngay trong tiến trình con chứng minh ghim không rộng hơn), và MỘT test không ghim nào chứng minh `--chinh-thuc` thoát 3, không một lời gọi mạng, không ghi gì khi tệp CÓ ("chỉ một lượt"). Đục 9/9 đỏ (xem STATE BƯỚC 311 mục G). **Lớp còn hở:** không máy nào bắt được "một gác khoá một trạng thái mà kế hoạch định kết thúc"; kỷ luật: một test khẳng định VẮNG của thứ một BƯỚC SAU sẽ tạo ra phải ghi tên BƯỚC ấy ở thông báo lỗi, và đề bài của BƯỚC ấy phải liệt kê test đó. `docs/STATE.md` BƯỚC 311 mục G |
| 212 | **một chuông hỏi về một phiên CHƯA MỞ vì nó lấy ngày UTC của đồng hồ làm "hôm nay" trên giả định rằng cron của nó không trễ qua nửa đêm UTC, và giả định ấy được gác bằng MỘT hằng số đo một lần.** `tools/chuong_bao_quet.py:164` (BƯỚC 2) gọi `kiem_tra(runs, datetime.now(utc).date())`; chuông 09/12/2026 (cron `23 9 * * 1-5`) tạo ra lúc `2026-12-10T00:10:59Z`, trễ ~14,8 giờ (lượt `48437386938`, `gh run list --workflow chuong-bao-quet.yml --limit 60`), nên soát cả 10/12 là phiên chưa mở (07:10 ICT) và làm đỏ lượt chạy; lượt quét 10/12 chạy bình thường hơn tám giờ sau. Cùng gốc: `dem_luot_thanh_cong` đếm lượt quét theo ngày UTC lúc TẠO, nên một lượt quét trễ qua nửa đêm UTC được ghi công cho ngày sau (11/71 lượt `schedule` thành công tạo 00:00–07:59 UTC, `gh run list --workflow quet-so-lenh.yml --limit 100`, 27/10–18/12/2026), và nếu rơi vào thứ Bảy thì thứ Sáu hiện TRỐNG. Giả định đứng sau là *"trễ nhất 10,2 giờ (đo 05/11/2026)"* ở docstring (BƯỚC 256, `aac135f`, 05/11/2026), và gác của nó `tests/test_lich_cron_chuong.py::test_quet_cron_CON_trong_ngay_UTC_khi_tre_toi_da` chỉ so cron với hằng số `TRE_TOI_DA_DO_GIO` = 10,5 gõ tay, không so với số đo mới: số đo vượt nó mà gác vẫn xanh | leader đọc nhật ký lượt chạy `48437386938` (19/12/2026); không máy nào bắt (một lượt đỏ oan mang cùng dạng với một lượt đỏ thật); tuổi sống 35 ngày kể từ BƯỚC 256 (một lần hiện ra trong 60 lượt chuông gần nhất) | ⚠️ | BƯỚC 329: `chuong_bao_quet.ngay_can_soat_moi_nhat` (ngày D chỉ bị hỏi khi D 09:23 UTC đã qua; hằng số `GIO_CHUONG_UTC` có gác khớp dòng cron của `.github/workflows/chuong-bao-quet.yml`) và `ngay_cua_luot` (lượt quét được ghi công cho ngày làm việc mới nhất D có D 08:30 UTC ≤ lúc tạo; `GIO_NEN_DONG_UTC` có gác khớp `data_quality.GIO_NEN_DA_DONG`); đồng hồ chỉ đọc ở `main` (gác AST); `tests/test_chuong_bao_quet_nua_dem.py` dựng lại ca thật (now = 2026-12-10T00:10:59Z, lượt quét thật 07–09/12) và đục 18/18 đỏ. **Lớp còn hở:** hai chuông khác cùng hình dạng chưa chứng minh hỏng (`tools/chuong_bai_hoc.py:170-172` đo hạn bằng ngày giờ VN; `tools/soat_tuan.py:142` dùng `date.today()` của runner); và `TRE_TOI_DA_DO_GIO` ở `tests/test_lich_cron_chuong.py` vẫn là hằng số gõ tay 10,5 đã bị số đo mới (14,8 giờ) vượt — không còn là điều kiện đúng đắn của chuông, chỉ là ràng buộc lịch. `docs/STATE.md` BƯỚC 329 |
| 213 | **một lớp BẢY TÊN có ở cả gốc repo lẫn `tools/` (`ban_tin` · `cham_xac_nhan` · `hau_kiem_loi` · `keo_bang_gia` · `san_dau` · `soan_ung_vien` · `suc_khoe`), và việc thu thập test có nổ hay không phụ thuộc THỨ TỰ thu thập.** Mỗi `tools/<tên>.py` nhập module gốc cùng tên (`import <tên> as …`) vì tin rằng gốc đứng trước `tools/` trên `sys.path`; 91 file test tự `sys.path.insert(0, …/tools)` ở mức module. File A thu thập trước để `tools/` ở đầu path, file B nhập một module gốc có nhập tên cặp (ca thật: `tests/test_chuong_bai_hoc.py` → `sheets_store.py:55 import hau_kiem_loi`) thì ra `tools/hau_kiem_loi.py`, file ấy `import hau_kiem_loi as hk` — chính nó, mới nạp nửa chừng — rồi đọc `hk.MODEL`: `AttributeError: partially initialized module 'hau_kiem_loi' … (most likely due to a circular import)`. Đo (lệnh: `./.venv/Scripts/python.exe -m pytest --co -q -p no:cacheprovider tests/test_chuong_bao_quet.py tests/test_chuong_bai_hoc.py`): mã thoát 2 trên `origin/main` `a16a01b` sạch; MỘT MÌNH `tests/test_chuong_bai_hoc.py` xanh nên cổng 4 (chạy từng file riêng) không thấy. BƯỚC 326 gặp LẦN THỨ HAI (cổng 4, `tests/test_san_giao_dich_theo_ngay.py`) và lách bằng nạp module theo ĐƯỜNG DẪN trong chính test. **Sản xuất KHÔNG dính:** mô phỏng tĩnh `sys.path` của mọi `tools/*.py` + `run_daily.py` + `app.py` (máy mô phỏng tự kiểm trên một repo giả: gắn cờ đúng script thật sự nổ, không gắn cờ script đúng) → 0 script giải một tên cặp ra `tools/` | BƯỚC 329 đo trên cây sạch (19/12/2026) và ghi "pre-existing"; không cổng nào bắt (cổng 1 xanh khi chạy cả bộ theo thứ tự chữ cái, cổng 4 chạy từng file); tuổi sống 63 ngày kể từ `befd79b` (BƯỚC 204, 17/10/2026: thêm `tools/hau_kiem_loi.py` và `import hau_kiem_loi` trong `sheets_store.py`) | ✅ | BƯỚC 330: `tests/conftest.py::pytest_collectstart` gọi `dua_goc_len_truoc_tools()` (gốc về ĐẦU `sys.path`, đúng một lần) trước MỖI lần thu thập — một chỗ cho cả bảy tên, không file sản xuất nào bị chạm, không nạp module theo đường dẫn. `tests/test_thu_tu_sys_path_cap_trung_ten.py` (10 test; danh sách cặp tính từ đĩa, không gõ tay): ca thật hai file, mỗi cặp giải ra bản gốc (máy đo tự kiểm trạng thái xấu có thật xấu), AST hook có gọi hàm; 9/9 đột biến đỏ; trước khi sửa 9/10 đỏ. **Lớp còn hở:** chỉ phủ thu thập, không phủ nhập LƯỜI trong thân hàm lúc chạy test (đường ấy chưa thấy nổ; gác `app.py` nhập lười `san_dau`, `hau_kiem_loi`… chạy trên `sys.path` còn lại sau thu thập); mô phỏng sản xuất là phép đo MỘT LẦN, chưa là gác — thêm một script vào `tools/` đặt `tools/` lên đầu rồi nhập tên cặp thì không máy nào bắt; `tests/test_san_giao_dich_theo_ngay.py` vẫn nạp theo đường dẫn (giữ nguyên, không sai). `docs/STATE.md` BƯỚC 330 |
| 214 | **một đột biến BỊ GIẾT báo SỐNG (và ngược lại: một file ĐÃ HOÀN TRẢ chạy bằng đột biến) vì Python khớp `.pyc` theo (mtime của nguồn tính bằng GIÂY NGUYÊN, kích thước), không theo nội dung.** CI 20/12/2026, PR #375, job `cong-con-lai` bước *"Mỗi file test phải xanh khi CHẠY MỘT MÌNH"*: `tests/test_bo_dot_bien.py::test_DOT_BIEN_BI_GIET_khong_nam_trong_danh_sach_tra_ve` → *"dot bien BI GIET ma van bao song: ['doi gia tri']"*, cả hai lượt chạy; năm cổng ở máy xanh. Cơ chế: BƯỚC 330 (lỗi 205) thêm một lượt chạy NỀN ngay trước phát đầu; nền và phát `GIA_TRI = 1` → `= 2` là hai lần chạy `python -c` rất ngắn trên cùng một file cùng kích thước (1 byte đổi chỗ); nếu rơi vào cùng một giây thì lượt sau nạp `.pyc` của lượt trước và đột biến không có hiệu lực. Tái hiện (kịch bản `tai_lap_pyc_sau_sua` ở thư mục nhật ký ngoài repo của BƯỚC 333, chờ đầu mỗi giây, qua `_chay` thật của `tools/va_an_toan.py`, 15 lượt): mã cũ 15/15 báo SỐNG sai, mã sau sửa 0/15. Máy không thấy vì lượt chạy ở máy chậm hơn một giây giữa hai lần (ƯỚC LƯỢNG: không đo thời gian giữa hai lần ở máy; chỉ biết CI hai lượt đều trúng, máy một lượt không). **Chiều ngược** (cùng cơ chế, không có ca thật nào): sau khi `dot_bien` hoàn trả file, lượt chạy kế trong cùng giây và cùng kích thước có thể nạp `.pyc` của đột biến, nên một bộ có thể báo sai ở phát SAU. **Phạm vi nói thẳng:** chỉ lệnh kết thúc trong khoảng một giây bị lộ; lượt chạy pytest của các BƯỚC trước hầu như dài hơn thế (ƯỚC LƯỢNG, không đo từng lượt), nên không có bằng chứng một kết luận cũ sai vì lỗi này, nhưng cũng không có phép đo nào loại trừ nó cho các kịch bản đục ngắn (`docs/do-307..309`, lượt đo BƯỚC 289) | CI của PR #375 (20/12/2026), leader đọc nhật ký và tái hiện | ✅ | `tools/va_an_toan.py::_chay` truyền `env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}` cho MỌI lượt chạy của `dot_bien` và nền của `dot_bien_bo`. `tests/test_bo_dot_bien.py::test_BO_chay_lenh_voi_PYTHONDONTWRITEBYTECODE_nen_va_phat_deu_xanh` · `test_DOT_BIEN_don_cung_chay_voi_PYTHONDONTWRITEBYTECODE` · `test_MOI_TRUONG_cua_tien_trinh_goi_van_den_tay_tien_trinh_con` (không dùng đồng hồ: tiến trình con tự đọc `sys.dont_write_bytecode`). Đột biến 4/4 đỏ (bỏ `env=` · `"1"` → `""` · sai tên biến · không gộp `os.environ`); phát thứ năm (tên biến viết thường) SỐNG vì tên biến môi trường KHÔNG phân biệt hoa thường trên Windows — tương đương ở máy này, chưa chạy trên Linux. `docs/STATE.md` BƯỚC 330 (đoạn bổ sung 20/12/2026) |
| 215 | **một phép kiểm so bản chụp cũ với bản đọc mới, mà mỗi lượt đọc tải một cửa sổ N ngày tính từ HÔM NAY, nên nến cũ nhất tự rơi ra mỗi ngày và bị đọc là "mất nến cũ".** `tools/kiem_chuyen_san_28_12.py --so` (BƯỚC 326, chạy MỘT lần ngoài đời ngày 28–29/12/2026): diễn tập 20/12 so bản chụp 19/12 với giá 20/12 (cuối tuần, giá không đổi) ra LỆCH 4/4 mã, mã thoát 1. Test của nó không thể đỏ vì chuyện ấy: bản chụp và bản đọc sau dựng từ CÙNG một danh sách ngày nên không ngày nào rơi khỏi cửa sổ. Đến 28/12 nó sẽ báo mất 7 nến ở mỗi mã (giả lập), đúng lúc người đọc đang chờ tin xấu từ việc chuyển sàn | diễn tập chạy tay 20/12/2026, tám ngày trước lượt dùng thật; không máy nào bắt; tuổi sống 1 ngày kể từ `9dc97f6` (19/12/2026) | ✅ | `so_sanh` chỉ tính mất với ngày `>= hom_nay − CUA_SO_NGAY` (hằng số dùng chung với `doc_mot_ma`; KHÔNG lấy ngày đầu của bản mới làm mốc); bốn test ở `tests/test_kiem_chuyen_san_28_12.py` dựng hai bên KHÁC cửa sổ, đột biến 8/8 đỏ. **Lớp còn hở:** chỉ gác dụng cụ này; không máy nào bắt một phép so trước/sau khác trên cửa sổ trượt. `docs/STATE.md` BƯỚC 335 |
| 216 | **một câu chữ hiển thị KHÔNG PHỤ THUỘC con số nó đứng cạnh, hoặc đứng trên một số mặc định.** Khung tranh luận của app (`debate_agents.py`) viết *"Sharpe Ratio = -0.63 … hiệu suất sinh lời ổn định"* (170/962 hàng mốc), kết luận *"xác nhận từ nhiều chỉ báo … MUA là hợp lý"* khi phe mua không có lý do nào (298/962), in *"sức mạnh: YẾU"* khi không có ADX và *"S1 = 20.27 VNĐ"* cho một số nghìn đồng. Cùng lớp lỗi 71 và 72, ở cùng file: hai lần trước sửa đúng câu bị thấy, không quét các câu còn lại. Sinh `440f65f`, **commit đầu tiên** (03/08/2026), sống **139 ngày** | leader mở app xem mã ACB ngày 20/12/2026; không máy nào bắt | ⚠️ một phần | câu rẽ theo con số; thiếu số thì *"chưa có số liệu"*; `tests/test_cau_tranh_luan_334.py` ghim từng nhánh dấu, ca thiếu số và chữ dò giữa hai phe, đột biến 38/38 đỏ. **Lớp còn hở:** gác ghim các câu đã biết; một câu MỚI nói điều dữ liệu không cho thấy thì không máy nào bắt, và `master_agent.py:267` còn in *"YẾU"* khi thiếu ADX. `docs/STATE.md` BƯỚC 334. ⚠️ **Vế `master_agent` HẾT ĐÚNG từ BƯỚC 337 (22/12/2026):** dòng ấy và sáu câu cùng lớp đã sửa (không mở lỗi mới), `tests/test_chu_con_sot_337.py`; lớp còn hở vẫn như trên |
| 217 | **một gác thứ tự `sys.path` chỉ che lượt THU THẬP, còn lượt CHẠY thì hở.** BƯỚC 330 (lỗi 213) đưa gốc repo lên trước `tools/` trước mỗi lần thu thập và ghi thẳng phần còn hở: nhập LƯỜI trong thân hàm lúc chạy test. Đường ấy nổ thật: `tests/test_skill_quy_trinh.py::test_moi_TEN_LUAT_cua_bash_nhac_toi_deu_co_that` `sys.path.insert(0, …/tools)` TRONG THÂN test và để lại thứ tự ấy; test sau, lần đầu trong tiến trình nhập `sheets_store` (`tests/test_so_bai_hoc.py::test_DUONG_THAT_dong_nhat_ky_doc_tu_Sheets_chay_duoc_qua_so_bai_hoc`), ra `tools/hau_kiem_loi.py` và nổ `AttributeError: partially initialized module 'hau_kiem_loi' … no attribute 'MODEL'`. Dựng lại bằng đúng hai ca theo đúng thứ tự (đỏ); một mình ca sau thì xanh, nên cổng 4 không thấy; cổng 1 chia test cho worker nên gặp hay không tuỳ lượt | một phiên con gặp ở BƯỚC 339 (lượt `-n auto` 14 file, 22/12/2026); BƯỚC 338 dựng lại; tuổi sống 66 ngày kể từ `befd79b` (BƯỚC 204, 17/10/2026) | ✅ | BƯỚC 338: `tests/conftest.py::pytest_runtest_setup` gọi `dua_goc_len_truoc_tools()` trước MỖI test, cùng hàm hook thu thập dùng; `tests/test_thu_tu_sys_path_cap_trung_ten.py` chạy đúng cặp hai ca trong tiến trình con và đọc hook bằng AST; 3/3 đột biến đỏ. **Còn hở:** một test tự chèn `tools/` rồi nhập tên cặp trong CÙNG thân mình vẫn ra bản `tools/` (đó là việc của chính nó). `docs/STATE.md` BƯỚC 338 |
| 218 | **một câu hiện cho người dùng mô tả việc khớp lệnh ảo, viết từ trí nhớ thay vì từ mã — cùng lớp lỗi 146.** BƯỚC 343 viết trên app: *"Giá là giá mở cửa của phiên đầu tiên mở cửa SAU giờ bạn ghi"* và *"khớp ở giá mở cửa phiên …"*. Lệnh ấy đi qua `PaperTradingJournal.fill_pending` · `fill_closing` với `paper_trading.MO_PHONG_TRUOT_GIA` đang bật, nên giá khớp là giá mở cửa CỘNG trượt giá mô phỏng: trên nến bịa, mở 20.000 thì mua 20.050 và bán 19.950, mở 60.000 thì mua 60.100 và bán 59.900. Chính gác của BƯỚC 343 khẳng định `gia_vao == 20_050` từ mở cửa 20.000 ngay dưới câu ấy; năm cổng xanh. Leader soát BƯỚC 343 cũng bỏ lọt. Không số nào app tính bị sai, chỉ câu chữ. | leader, soát đề bài khối Telegram của BƯỚC 346 (25/12/2026) | ⚠️ một phần | gác nối câu với mã: `tests/test_lua_chon_nguoi_dung.py::test_cau_ve_gia_khop_noi_DUNG_viec_ma_lam_gia_khop_KHAC_gia_mo_cua` đòi giá khớp KHÁC giá mở cửa khi trượt giá bật và đòi hai câu nói đúng thế. Nó chỉ giữ được những câu đã biết; câu mới về cách khớp vẫn phải đối chiếu với mã bằng tay (BƯỚC 346) |
| 219 | **một con số đưa cho người dùng để quyết định được đếm từ trí nhớ về cách lệnh khớp, không từ mã — cùng lớp lỗi 146 và 218.** 25/12/2026 14:18, leader hỏi người dùng có áp luật T+2 ở hai sổ ảo không, kèm *"27/133 lệnh bán khi cổ phiếu chưa về"*. Con số ấy coi mọi lệnh bán khớp ở giá mở cửa, trong khi cắt lỗ khớp TRONG phiên (`PaperTradingJournal._lenh_dat_san`). Đúng: 27 lệnh của sổ thật (133 lệnh đóng) bán ở T+1 hoặc T+2, trong đó 2 ở T+1 (chắc chắn), 25 ở T+2 (không biết giờ). | leader, đọc lại trước khi người dùng trả lời | ❌ không — câu nằm trong tin gửi người dùng, ngoài repo | Không gác được bằng máy. Số đúng ghi ở `docs/TIEU-CHI-DOC-TRUOC.md` mục ĐO 41 (*Đã nhìn*) và `docs/STATE.md` BƯỚC 347; luật đã có sẵn là Quy tắc 2 (con số phải từ lệnh chạy, không từ trí nhớ). |
| 220 | **đổi luật BÁN mà không đi theo đường VỐN.** BƯỚC 347 bắt lệnh chờ bán đợi tới T+3, trong khi `von_dang_cam_ket()` chỉ cộng `OPEN` · `PENDING` vì trước đó lệnh `CLOSING` bán ngay phiên sau; sổ walk-forward của ĐO 41 giữ tới 120,45% vốn (21/770 phiên quá 100%), và đường chạy thật sẽ làm y vậy từ 28/12/2026. Leader soát diff production ngày 25/12 cũng lọt: cả hai đi theo đường bán, không ai đi theo đường vốn. | cảnh báo vốn đỉnh trong log lượt B, đọc khi soát kết cục B đã ký của ĐO 41 (26/12) | ✅ có | `ban_duoc_luc_mo_cua` là chỗ duy nhất cho `fill_closing` và trần vốn; `tests/test_luat_t2.py` mục 10 (đột biến dựng lại nguyên văn lỗi đỏ); đối chứng (v) của ĐO 42 đếm vốn đỉnh độc lập bằng `tools/do42_tran_va_b6.py`. KHÔNG chặn lớp lỗi: một luật mới đổi thời gian của một trạng thái mà chỗ khác giả định là ngắn. |
| 221 | **ký một phép đo lại cùng câu hỏi, cùng cache, với điểm so sánh *Đã khai* sau khi số chính đã được đọc.** Mục ĐO 42 (commit `aefe790`) ghi M1 · M2 như của một phép đo mù, trái câu ở mục *Nhãn của con số* của chính tệp ấy: *"Số chính đã đọc rồi thì mọi thay đổi là một ĐO mới, dữ liệu mới, và số cũ thành Sau khi nhìn"* (cache đã nhìn không phải dữ liệu mới). Leader đề xuất và duyệt, phiên con viết, không ai đọc lại mục luật trước khi ký. | leader, khi soát câu trả lời sổ tay (sổ tay lập luận sai rằng ĐO 41 K0 không đọc số chính), trước khi số nào của ĐO 42 được đọc | ❌ không | Văn bản đã ký giữ nguyên từng byte; kết quả ĐO 42 ghi `M1`/`M2` *không báo được vì …*, số vào *Sau khi nhìn*, kết cục chỉ nói về máy đo. Máy không biết dữ liệu nào đã được nhìn. |
| 222 | **một hạn ghi không có năm được ghép với năm của bản ghi trước, nên gác đỏ oan đúng lúc qua giao thừa.** `tests/test_soat_tuan.py` (BƯỚC 164, commit `8c73ba7`, 08/10/2026) đọc `Lượt N: dd/mm` ở HANDOFF rồi dựng ngày bằng năm của lượt soát cuối; lượt 23 làm 26/12/2026 nên hạn `02/01` của lượt 24 thành 02/01/2026. Đúng được 79 ngày chỉ vì chưa hạn nào vắt sang năm sau. | cổng 1 và cổng 4 của BƯỚC 348, lần đầu ghi một hạn thuộc năm sau (26/12/2026) | ✅ có | `_han_sau` lấy lần đầu `dd/mm` tới SAU ngày làm; `test_HAN_khong_ghi_nam_qua_duoc_giao_thua` (đột biến bỏ cuộn năm và luôn cộng năm đều đỏ). KHÔNG chặn lớp lỗi: một chỗ đọc `dd/mm` khác vẫn phải tự lo năm. |

> **Một bảng chín dòng chưa đóng, mỗi dòng có lý do, đáng tin hơn một
> con số "đã đóng hết".** Ba ngày qua đã có hai lần một dấu ✅ hứa rộng
> hơn thứ nó giao (lỗi 44, 47).
