# Những điều cần hỏi lại (cập nhật 16/12, đợt 31)

Chỉ giữ những câu **còn mở**. Câu đã trả lời hoặc không còn đúng (vì bộ 15 màn cũ đã thay) đã bỏ.
Bản cũ đầy đủ (nhật ký từ 14/10) cất ở `luu_tru/ghi_chu_cu/HOI_LAI_SAU.cu-1911.md`.

## Cần nhóm trả lời / gửi

1. **Lời thoại** (bản tạm Claude viết theo giọng nhóm): bản Word 15 màn gửi nhóm ngày 18/11 (`luu_tru/loi_thoai_cu/LOI_THOAI_DOM_15-level.docx`, `SO_TAY_DOM_15-level.docx`) không còn khớp game 20 màn. Nhóm cần sửa lời thì Claude xuất bản Word mới.
2. **Xem lại kí hiệu điốt, LED Claude vẽ theo hình tham khảo** (`assets/o_tam/diot_kh_*`, `led_kh_*`, thẻ `the_diot`, `the_led`). Muốn sửa thì chép đè đúng tên.
3. **Màn 16-20 (file 20-Level-Điện-Đóm, nay ở `luu_tru/excel_cu/`; file Final vẫn ghi như vậy):** Claude sửa 2 chỗ Excel ghi nhầm, nhóm xác nhận giúp:
   - Màn 16 ô F4 (đáp án) ghi │ nhưng hai bên là dây ngang, F3 là ô cấm -> đang dùng ──.
   - Màn 17 ô A3 (đáp án) ghi D↑ nhưng ban đầu là nguồn N↑, khay không có điốt, đáp án không còn nguồn nào -> đang dùng N↑.
   - Màn 16 khay 16 dây thẳng nhưng mạch chỉ cần 14 (Excel ghi "phải dùng hết"). Màn 20 điốt D3 nằm ngoài vòng mạch (giữ như Excel).
   - Màn 20 "Lỗi cài sẵn" ghi dây G2 sai vị trí, nhưng G2 là ô cấm (chắc là G1).
   - Sao màn 16-20 đang tính như các màn khác, chưa theo "★3 ≤ 3 lần thử hỏng, ★2 ≤ 5 lần" trong Excel.
   - Lời Đóm, tên màn, dòng Sổ tay màn 16-20 là bản tạm Claude viết (trong `tools/excel_15_level.py`).
4. **Ô không chỉnh sửa** (hình Thắng gửi 13/12): Claude lót ô này dưới mọi mảnh cố định (không gỡ, không xoay được), trừ ô cấm, giống chấm trắng trong bản demo. Vì mảnh đặt sẵn nào không có ô này là gỡ được, ở các màn có dây lỗi đặt sẵn (ví dụ màn 4, 8, 13, 18) người chơi có thể nhìn ô nền mà đoán dây lỗi. Nhóm thấy lộ quá thì bảo, Claude tắt vòng "For each" cuối trong External Events `Nền ô` là bỏ.
5. **Câu Đóm nhắc sau khi sửa mạch** (đợt 30, câu tạm Claude viết): người chơi bấm KIỂM TRA bị báo lỗi, sau đó đổi mạch (lắp, gỡ, xoay) thì câu báo lỗi cũ được thay bằng "Sửa xong rồi thì cậu bấm KIỂM TRA lại nhé". Nhóm muốn câu khác thì gửi, Claude thay trong External Events `Tắt đèn khi mạch đổi`.
6. **Hình bảng Cài đặt** (đợt 30): Claude ghép từ hình có sẵn của nhóm, không vẽ mới: bảng thắng làm khung, nền khay làm rãnh, đoạn dây vàng làm thanh, bóng đèn mới làm nút kéo, nút Gợi ý / Kiểm tra gốc viết chữ "CÀI ĐẶT" / "XONG" bằng font Grian (`assets/caidat/`). Nhóm có hình riêng cho thanh kéo, nút Cài đặt thì gửi, Claude chép đè đúng tên.
7. **Câu hỏi trắc nghiệm** (đợt 31, bản tạm Claude viết): 9 câu sau lần thắng đầu ở màn 1, 6, 7, 9, 10, 11, 12, 13, 14, nằm trong `tools/noidung/man_moi.py` (mục `TRAC_NGHIEM`, mỗi câu có 3 lựa chọn và lời Đóm giải thích cho từng lựa chọn). Nhóm đọc lại kiến thức và giọng văn; sửa xong chạy `tools/ap_loi_thoai.py`.
8. **Câu báo lỗi mới** (đợt 31, bản tạm): câu nào cũng nói thêm vì sao sai (ví dụ "Công tắc đang tắt nên mạch bị ngắt, cậu chạm vào để bật nhé"). Màn 12 trở đi (công tắc trên bản vẽ) nói "đang mở … để đóng". Câu ở `man_moi.py` (`BAO_LOI`); ba câu ghép tên món (pin ngược, dây đi ngược, khay còn đồ) nằm thẳng trong sheet `Đóm thông báo`.
9. **Hình nút SỔ TAY và QUAY LẠI** (đợt 31): Claude ghép từ thân nút Gợi ý và nút Menu của nhóm, chữ font Grian (`assets/nut/d31_nut_sotay.png`, `d31_nut_quaylai.png`). Nhóm có hình riêng thì chép đè đúng tên.

## Đã chốt với nhóm (ghi lại để khỏi hỏi lại)

- 20 màn theo `tu_nhom/Final_20_Level_Điện_Đóm.xlsx` (13/12). Giữ điều khiển của game (kéo thả, chuột phải xoay, chỉ gỡ bằng kìm), không theo demo; không có màn hướng dẫn; bảng tổng vẫn 8×5, mạch mỗi màn to dần (3×3 → 5×4 → 5×5).
- **Không làm:** hạt sáng, nút "Thử mạch" (giữ nút KIỂM TRA của nhóm), xoay ngược. (Sao và đồng hồ màn 8 nay làm theo Excel Final.)
- Gợi ý: mỗi màn 1 lần, kiểu demo (ô sai đầu tiên nháy khung vàng, hiện mờ mảnh đúng 2 giây, Đóm nói cần gì). Dùng rồi thì Làm lại cũng không lấy lại.
- Không có màn hướng dẫn (bỏ khỏi đường chơi từ đợt 26, scene `HuongDan` xoá hẳn ở đợt 31).
- Người chơi chỉ biết đúng sai sau khi bấm KIỂM TRA; không báo trước (người dùng dặn 16/12).
- Câu hỏi trắc nghiệm (đợt 31, người dùng chọn): chỉ ở màn có đồ hoặc kiến thức mới, chỉ lần thắng đầu, không tính sao; chọn sai thì Đóm giải thích vì sao rồi cho chọn lại.
- Nút SỔ TAY trong màn (đợt 31): cùng hàng Gợi ý, Làm lại; bấm thì màn tạm dừng (đồng hồ ★2 cũng dừng), Sổ tay có nút QUAY LẠI về đúng màn, mạch đang lắp còn nguyên.
- Sổ tay: chỉ hiện đồ đã nhận; nhận đồ khi thắng màn ngay trước màn có đồ đó (như nhận cây mới trong game). Bảng thắng ghi "Đã cập nhật Sổ tay", có nút SỔ TAY và báo "Đồ mới cho màn sau".
- Lời thoại: câu ngắn khoảng 1 dòng, không dấu chấm cuối câu; công tắc thật nói bật/tắt, công tắc trên bản vẽ nói đóng/mở.
- Chỉ dùng hình của nhóm; thiếu thì để ô tạm và ghi danh sách. Kí hiệu (điốt, LED) Claude vẽ theo hình tham khảo của nhóm.
- Ô cấm dùng hình nhóm gửi 13/12 (ô có dấu X; trước đó là ô xám trơn, không cây, bàn, ghế). Nguồn điện dùng pin có sẵn. Thẻ kí hiệu dùng chung kiểu cũ, màn 9 không có thẻ riêng. (Ô xám giữa màn 1 đã bỏ từ đợt 28.)

- Nhạc nền (Thắng gửi 13/12): Menu, Sổ tay, Chọn màn dùng bản menu; màn thường một bản; màn băng chuyền (5, 10, 15) một bản riêng. Đổi scene mà vẫn cùng bản thì nhạc chạy tiếp.
- Cài đặt (đợt 30, người dùng chọn): nút CÀI ĐẶT ở Menu (góc trên phải), bản đồ chọn màn (thêm ở đợt 31, cạnh nút VỀ MENU) và trong mọi màn chơi (cạnh nút CHỌN MÀN); bảng có hai thanh kéo Nhạc nền, Tiếng hiệu ứng; mở bảng thì game dừng. Không làm xoay bằng chạm (người dùng không cần).
- Đồ lấy từ khay nằm đúng hướng hình trong khay (đợt 30): pin thật đứng dọc, pin kí hiệu nằm ngang, điốt và LED (thật, kí hiệu) nằm ngang như hình trong khay, bóng đèn nằm ngang (hiện chưa màn nào có bóng đèn trong khay).
- Băng chuyền màn 5, 10, 15 xáo trộn mỗi lần vào màn, món cùng loại rải đều quanh vòng băng (đợt 30).
- Ba nhà bản đồ mới Thắng gửi 13/12 (`tu_nhom/goc/drive_15-12/hinh/Des Game Điện Đóm (23)`, `(24)`, `(25)`) **không dùng**: người dùng dặn giữ nguyên chỗ chọn màn (15/12); ở đó chỉ đổi nhạc.

## Giới hạn đã biết (chưa sửa, ít gặp)

- Vòng kiểm tra dừng ở lỗi gặp đầu tiên tính từ cực + của pin, nên có lúc báo lỗi phía trước trong khi lỗi người chơi đang để ý nằm phía sau.

## Ghi nhớ khi sửa game

- **Đóng GDevelop trước khi chạy script sửa `Đóm.json`**, mở lại sau khi xong (GDevelop đang mở mà lưu sẽ đè mất phần sửa). Chép `Đóm.json` vào `_x/sao_luu/` trước khi sửa.
- Dữ liệu 20 màn: sửa Excel, chạy `tools/excel_15_level.py` (viết lại `tools/noidung/man_moi.py`; lời Đóm tạm nằm trong script này), rồi `tools/ap_loi_thoai.py`. Các bước chi tiết trong `tools/README.md`.
- Kiểm tra: `tools/kiem_tra_man_moi.py` (mô phỏng mạch 20 màn), bot `_x/bot/test_d26.mjs` (chơi thật 20 màn trong trình duyệt, trên bản xuất `_x/build/`), `_x/bot/do_nhac_hinh.mjs` (nhạc từng scene, ô không chỉnh sửa, hình đèn và ô cấm), `_x/bot/test_d30.mjs` (bảng Cài đặt, lưu âm lượng, câu nhắc kiểm tra lại, hướng đồ lấy từ khay, xáo trộn băng chuyền), `_x/bot/test_d31.mjs` (Cài đặt ở bản đồ, nút Sổ tay trong màn, câu hỏi trắc nghiệm, ô nháy đỏ khi có hai lỗi, câu báo lỗi công tắc), `_x/bot/chup_kiemtra.mjs` (ghi lại kết quả KIỂM TRA, gợi ý của 20 màn để so trước và sau khi sửa code), `_x/bot/chup_man.mjs` (chụp các màn), `_x/bot/chup_hinh.mjs` (ghi hình và màu mọi món ở 20 màn để so trước và sau khi sửa code).
- Ý nghĩa từng biến: `tai_lieu/BANG_BIEN.md` (cũng nằm trong các comment "BẢNG BIẾN" đầu sheet `Sự kiện chung các màn`). Thêm biến mới thì ghi vào cả hai chỗ.
- Âm lượng: mọi lệnh phát nhạc dùng biến toàn cục `AmLuongNhac`, mọi lệnh phát tiếng dùng `AmLuongHieuUng` (đợt 30). Thêm tiếng mới thì để âm lượng là `AmLuongHieuUng`, đừng gõ số 100. Bản xuất cho bot phải bắt đầu ở Menu (`"firstLayout":"Menu"` trong `_x/build/data.js`).

## Thư mục (dọn ngày 15/12)

- `Đóm.json`: game, mở bằng GDevelop. `assets/`: mọi hình, tiếng, font, video game dùng (video nền ở `assets/video/`).
- `tu_nhom/`: đồ nhóm gửi (Excel 20 màn, bản demo, Worksheet). `tu_nhom/goc/`: hình, nhạc gốc nhóm tải về (đồ Thắng gửi 13/12 ở `tu_nhom/goc/drive_15-12/`); game dùng bản chép trong `assets/`.
- `tai_lieu/`: góp ý của các nhóm khác (`Nhóm 6.xlsx`), nguồn hình và font (`CREDITS.md`), báo cáo 2 lượt chơi thử (`choi_thu/`), bảng biến (`BANG_BIEN.md`).
- `tools/`: script sửa game. `luu_tru/`: file cũ đã có bản mới thay, và 113 hình game không dùng; cần thì vẫn mở được.
- `_x/`: chỗ làm việc của Claude: bot (`bot/`), bản xuất mới nhất (`build/`), bản lưu `Đóm.json` (`sao_luu/`: trước đợt 26, 28, 29, 30, trước khi dọn, và trước từng bước của đợt 31), việc của đợt 31 (`d31/`). Chỗ cũ và chỗ mới của từng file đã dời: `_x/don_dep_15-12.txt`.

## Nhật ký gần đây (tóm tắt)

- **Đợt 31 (16/12):** người dùng giao 5 việc rồi đi ngủ (chọn: gọn code nhưng giữ cách chơi; câu hỏi ở màn có đồ hoặc kiến thức mới; sai thì Đóm giải thích, chọn lại; xong thì đẩy lên). (1) Sửa lỗi hai lỗi cùng lúc thì ô nháy đỏ không khớp câu Đóm nói (biến LinhKien.Loi). (2) Câu báo lỗi nói cả vì sao sai; 9 câu hỏi trắc nghiệm sau lần thắng đầu ở màn 1, 6, 7, 9–14 (man_moi.py TRAC_NGHIEM, biến toàn cục TracNghiem; không mất sao; sao chỉ lưu sau khi trả lời đúng và bấm HIỂU RỒI). (3) Nút CÀI ĐẶT ở bản đồ; nút SỔ TAY trong màn cạnh Gợi ý, Làm lại (PushScene, nút QUAY LẠI về đúng màn, mạch giữ nguyên; biến SoTayTuMan). (4) Âm thanh: người dùng tự làm. (5) Gọn code chỉ còn event: bỏ nhánh event không bao giờ chạy, gộp event giống nhau, thay 2 khối JavaScript (dò ô gợi ý, xáo băng chuyền) bằng event, bỏ 41 biến + 3 biến LinhKien + 6 object không dùng, xoá scene HuongDan, viết lại chú thích bằng lời thường, thêm BẢNG BIẾN (chú thích đầu "Sự kiện chung các màn" và `tai_lieu/BANG_BIEN.md`). Số đếm trước → sau: event 822 → 615, điều kiện 1173 → 803, hành động 1698 → 1236, JavaScript 2 → 0, biến (toàn cục + màn) 159 → 126, scene 24 → 23. So trước/sau bằng bot tìm ra 2 chỗ gọn code làm đổi cách chơi, đã sửa: câu gợi ý công tắc ("bật, tắt đèn" màn 1–11, "đóng, mở mạch" từ màn 12) và băng chuyền rải đều món cùng loại như đợt 30 (giờ bằng event "Lặp cho mỗi OKhay" sắp theo OKhay.Khoa). Lỗi tìm được khi thử: bấm HIỂU RỒI ở câu hỏi lọt sang nút CHỌN MÀN của bảng thắng vừa hiện cùng khung hình (đã đặt event đóng câu hỏi sau event hiện bảng thắng). Kiểm tra trên bản xuất mới: test_d31 mọi mục ĐẠT; test_d26 20/20 màn OK; test_d30 qua (băng màn 15 hai điốt nằm xa nhau); do_nhac_hinh đúng cả 20 màn; chup_kiemtra 447 lần KIỂM TRA giống hệt bản cũ (chỉ khác chữ câu báo lỗi), gợi ý giống hệt (chỉ 1 dòng màn 13 do thẻ giới thiệu hiện chậm); chup_hinh hình và màu mọi món trên bảng giống hệt (chỉ khác món đang thấy trên băng, vì băng xáo ngẫu nhiên); chụp 20 màn xem bằng mắt ổn. Script `tools/da_chay/dot31_*.py`, bản lưu `_x/sao_luu/Dom.before-dot31*.json`. Skill ponytail chỉ đọc cách viết trên GitHub, chưa cài.

- **Đợt 30 (15/12):** người dùng hỏi "có thể cải thiện gì" rồi chọn 4 việc. (1) **Cài đặt**: nút CÀI ĐẶT ở Menu và trong 20 màn, bảng có thanh kéo Nhạc nền (mặc định 35%) và Tiếng hiệu ứng (mặc định 100%), kéo bóng đèn dọc sợi dây vàng hoặc bấm thẳng lên thanh; thả chuột là lưu vào bộ nhớ máy, mở game lại vẫn nhớ; trong màn, mở bảng thì game dừng (TrangThaiGame = "caidat", đồng hồ cũng dừng), bấm XONG hoặc Esc thì chơi tiếp. External Events mới `Cài đặt`, 9 object toàn cục (tên bắt đầu bằng CD, NutCaiDat, NutCDXong), 3 hình ghép trong `assets/caidat/`. (2) **Câu báo lỗi cũ**: đổi mạch sau khi bị báo lỗi thì Đóm nói "Sửa xong rồi thì cậu bấm KIỂM TRA lại nhé" (biến màn `LoiVuaBao`). (3) **Xáo trộn băng chuyền** màn 5, 10, 15 (đoạn JavaScript trong `Khởi tạo`). (4) **Hướng đồ lấy từ khay** khớp hình trong khay: pin thật 0, pin kí hiệu 3, điốt thật 1, điốt kí hiệu 3, LED 3, bóng đèn 1 (trước đây pin luôn nằm ngang, điốt và LED luôn dọc). Bot: `test_d26` 20/20 màn thắng; `test_d30` qua cả 5 phần. Script `tools/da_chay/dot30_caidat_va_sua.py`, bản lưu `_x/sao_luu/Dom.before-dot30.json`.

- **Đợt 29 (15/12):** áp nhạc và hình Thắng gửi 13/12 (Drive), giữ nguyên chỗ chọn màn. Ba nhạc nền: `assets/amthanh/nhac_menu.mp3` (Menu, Sổ tay, Chọn màn), `nhac_man.mp3` (màn thường), `nhac_bang_chuyen.mp3` (màn 5, 10, 15); biến toàn cục `NhacNen` nhớ bản đang phát để cùng bản thì nhạc chạy tiếp. Bỏ `nhac_nen.mp3` 181 MB vào Thùng rác (bản gốc còn ở `tu_nhom/goc/Music&Sound/Background_Music.mp3`), zip gửi nhóm từ 183,5 MB còn 25,2 MB. Bóng đèn mới có hai đầu dây (khớp dây thẳng, lệch dưới 1 px; cả 20 màn đèn đặt sẵn đều nằm ngang), ô cấm mới, ô không chỉnh sửa lót dưới mảnh cố định (bật lại một vòng trong `Nền ô`). Hình thu về cỡ ô trong `assets/nhom_1312/`; 5 hình cũ cất vào `luu_tru/hinh_khong_dung/`. Bot: 20/20 màn thắng; nhạc đúng ở mọi scene, chạy tiếp khi cùng bản; số ô không chỉnh sửa khớp số mảnh cố định ở cả 20 màn. Script `tools/da_chay/dot29_nhac_hinh_1312.py`.

- **Dọn thư mục (15/12):** xếp lại như mục "Thư mục" ở trên. 7 video nền và 14 hình rời trong `assets/` vào thư mục con (sửa đường dẫn trong `Đóm.json`; xuất lại, bot chơi lại 20 màn). Đưa vào Thùng rác: 16 bản xuất cũ, các bản lưu `Đóm.json` cũ, bot và ảnh chụp của các đợt trước trong `_x/`, file tự lưu cũ của GDevelop. Script `tools/da_chay/don_thu_muc.py`.
  Script của các đợt dưới đây nay nằm trong `tools/da_chay/`; bản lưu, bot, ảnh chụp cũ trong `_x/` ghi ở các đợt dưới đây đã xóa, trừ những gì còn trong `_x/`.

- **Đợt 28 (15/12):** sửa giao diện và các việc sau lượt chơi thử 2: LED chưa sáng dễ thấy hơn; nhà chưa mở trên bản đồ tô tối, bấm vào có lời nhắc; bỏ ô xám giữa màn 1 (thay ý nhóm 21/11, vì 5/8 người chơi thử nhầm); vùng sơ đồ màn 12-14 không thả đồ được; dòng điện ngược vào LED / điốt cố định thì bảo xoay pin (NGUOC_PIN) hoặc nối lại dây (NGUOC_DAY); bảng thắng tô từng sao đúng điều kiện và ghi lý do; tiêu đề khay ghi luật dùng đồ; gợi ý báo trước mất 1 sao, câu gợi ý nói cả vì sao; thống nhất "Dây cong". `tools/da_chay/gd28_giao_dien.py`, bản lưu `_x/sao_luu/Dom.before-dot28.json`, bot `_x/bot/test_d28.mjs`, `_x/bot/test_d26.mjs` qua.

- **Đợt 27 (15/12):** bảng thắng hiện đồng bộ: dòng "Đồ mới cho màn sau" trước đây bật ra ngay, giờ mờ dần và trượt lên cùng bảng, chữ, nút (đo từng khung hình: lệch 0); canh giữa dòng "Đồ mới", nút bớt sát viền, "cực −" không tách dòng. `tools/da_chay/gd27_bang_thang.py`, đo bằng `_x/bot/do_thang2.mjs`, rà giao diện bằng `_x/bot/do_ui.mjs`.

- **Đợt 26d (14/12):** sau lượt chơi thử 2 (8 vai Sonnet, `tai_lieu/choi_thu/lan2/TONG_HOP.md`): món gỡ về băng chuyền vào chỗ trống, không đè món khác; băng màn 5 hết khoảng trống dài; gợi ý màn 5 không còn bảo xoay. `tools/da_chay/gd26d_bang_chuyen.py`, bot `_x/bot/test_d26.mjs` qua.

- **Đợt 26c (14/12):** sửa lỗi của đợt 26: bỏ màn hướng dẫn làm 3 trang Sổ tay (Dây dẫn, Bóng đèn, Nguồn điện) không bao giờ mở với người chơi mới. Giờ 3 trang mở khi thắng màn 1. `tools/da_chay/gd26c_so_tay.py`, bot qua.

- **Đợt 26 (13/12):** áp `tu_nhom/Final_20_Level_Điện_Đóm.xlsx` (bản `tu_nhom/Điện-Đóm_Demo.html` chỉ tham khảo luật). Đề mới màn 1, 2, 3, 5; sao ★1 qua màn, ★2 trong số giây của màn, ★3 không dùng gợi ý; màn 8 đếm ngược (hết giờ vẫn chơi, mất ★2); mọi màn 1 lần gợi ý kiểu demo (ô sai nháy, hiện mờ mảnh đúng, Đóm nói cần gì; khối JavaScript dò ô); màn 1, 5 không xoay; kìm từ màn 3; luật dùng khay (KHAY_CON); băng chuyền màn 5, 10, 15 (khung khay có sẵn); bỏ màn hướng dẫn (CHƠI vào thẳng bản đồ); thẻ giới thiệu đồ mới (kìm 3, công tắc 6, LED 7, điốt 9); âm thanh to hơn (hiệu ứng 100, nhạc 60). Script `tools/excel_15_level.py` (đọc file Final), `tools/da_chay/gd26_the_gioi_thieu.py`, `tools/da_chay/gd26_final.py`, `tools/da_chay/gd26b_khai_bao.py`; bản lưu `_x/sao_luu/Dom.before-dot26.json`. Bot `_x/bot/test_d26.mjs` qua.

- **Đợt 25 (01/12):** sửa lỗi nhóm tìm ra: màn nhiều đèn chỉ cần một vòng kín qua 1 đèn là thắng. Giờ còn đèn / LED (DEN_NGOAI) hoặc công tắc (CT_NGOAI) ngoài vòng mạch, hoặc khay còn đèn chưa lắp (DEN_KHAY) thì chưa thắng, ô lỗi nháy đỏ. `tools/da_chay/gd25_den_ngoai_mach.py`; mô phỏng `tools/kiem_tra_man_moi.py` thêm phép thử đèn ngoài mạch; bot qua.

- **25/11:** thẻ "Nguồn điện trên bản vẽ" (màn 11): hình vật thật đổi từ hộp 3 pin sang viên pin của nhóm (`assets/manh/pin_1.png`). Chạy lại `tools/da_chay/gd5_khung.py` sẽ ghi đè lại hộp pin.

- **24/11:** công tắc thật dùng lại hình đen gốc của nhóm cho cả lúc bật (bỏ bản tô vàng của đợt 7).

- **Đợt 24 (24/11):** thêm màn 16-20 (chặng 4) theo `20-Level-Điện-Đóm.xlsx` (nay ở `luu_tru/excel_cu/`): bảng 8×5, toàn kí hiệu, không sơ đồ, không gợi ý; scene Level16-20 chép từ Level15; `ManCuoi` = 20; Sổ tay thêm 5 dòng ghi chú. `tools/excel_15_level.py` giờ đọc cả 20 màn, `tools/da_chay/gd24_20_level.py`. Mô phỏng 20 màn đúng, bot qua.

- **Đợt 23 (23/11):** bỏ nút SỔ TAY trên bảng thắng; xoay chỉ bằng chuột phải (hoặc phím R), chạm chuột trái chỉ còn bật/tắt công tắc tự lắp; gỡ đồ chỉ bằng kìm (kéo vật đã lắp về khay thì vật quay lại ô cũ, Đóm nhắc dùng kìm); các câu "chạm nhanh để xoay" đổi thành "bấm chuột phải". `tools/da_chay/gd23_xoay_kim.py`, bot qua.

- **Đợt 22 (22/11):** bỏ ô nền dưới các mảnh (ô tối có ổ khóa, ô viền xanh nét đứt); bảng chỉ còn dây, linh kiện và ô cấm xám. Event bị tắt trong khối "Nền ô". `tools/da_chay/gd22_bo_o_nen.py`. Worksheet 4 điền bằng `tools/da_chay/dien_worksheet4.py`.

- **Đợt 21 (22/11):** chữ to, căn giữa (lời Đóm 22, khay 18, bảng thắng 20); Sổ tay theo đúng bản dựng trong Canva (nút Menu, khung biểu tượng cắt từ Canva; khung đang xem đổi xanh bằng hiệu ứng có sẵn); sửa lỗi trùng tên TxtSoDo làm mất nhãn "Sơ đồ". Script `tools/da_chay/gd21_chu_sotay.py`, `tools/da_chay/gd21b_can_chu.py`. Bot test_d19 qua.

- **Đợt 20 (22/11):** đồ họa nhóm (Drive 21/11): LED thật 4 hướng, khung sơ đồ + nút SƠ ĐỒ, Sổ tay kiểu cuốn sổ, 4 nét mặt Đóm; kí hiệu điốt / LED vẽ lại theo hình tham khảo; ô cấm xám, ô giữa màn 1 xám; mở lại màn 14, 15. Script `tools/da_chay/gd20_anh.py`, `tools/da_chay/gd20_do_hoa.py`. Bot test_d19 qua.

- **Đợt 19 (18-19/11, đã áp vào `Đóm.json` 19/11, bot test_d19 qua; zip mới `../Dien_Dom_game.zip`):** thay 15 màn theo Excel mới (xem phần "Đã chốt"), LED 4 hướng, sơ đồ màn 12-14, màn 1 tự xoay dây, màn 12 phải đặt đúng ô như sơ đồ, Sổ tay 6 trang. Script `tools/da_chay/gd19_15_level.py`, `tools/da_chay/gd19_anh.py`.
- **Đợt 18 (18/11):** nhập lời nhóm sửa màn 7-10 (bộ màn cũ); bỏ khung vàng gợi ý 3 và ô nét đứt màn 1-3.
- **Đợt 17 (18/11):** nhập lời nhóm sửa hướng dẫn, màn 1-6; bỏ dấu chấm cuối câu ở mọi câu.
- **Đợt 16 (17/11):** khung nháy nút KIỂM TRA ở màn hướng dẫn đi theo vị trí nút.
- **Đợt 14-15 (11/11):** căn lại 3 nút KIỂM TRA / GỢI Ý / LÀM LẠI; thêm biến `ManCuoi` để khoá màn chưa đủ hình.
- **Đợt 12-13 (11/11):** kìm và ô khay phát sáng thay khung vàng; màn hướng dẫn phải gỡ dây thừa mới thắng; rút gọn lời thoại.
- **Trước đó (14/10-10/11):** dựng game, bản đồ làng, Sổ tay, âm thanh và hình của nhóm, đổi tên khối event sang tiếng Việt. Chi tiết trong bản cũ `luu_tru/ghi_chu_cu/HOI_LAI_SAU.cu-1911.md`.
