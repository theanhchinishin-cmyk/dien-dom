# Những điều cần hỏi bạn sau (làm Level 6–15)

Mình làm xong Giai đoạn 2 + L6–L15 trong lúc bạn ngủ, theo đúng file prompt. Dưới đây là những chỗ mình phải tự quyết định, hoặc đặc tả chưa khớp. Chỗ nào không chắc mình đã làm theo nghĩa đen của đặc tả và ghi lại ở đây.

## Cần bạn xác nhận / chọn

1. **Giai đoạn 1 mình KHÔNG dừng chờ bạn chạy thử.** Prompt ghi "DỪNG, chờ tôi chạy thử L1–L5", nhưng bạn bảo cứ làm tiếp. Mình đã tự chạy bot chơi L1–L5 nhiều lần, thắng đủ. Bạn vẫn nên chơi thật L1–L5 một lượt.
2. **Một scene `Level` dùng chung?** Prompt giả định có, nhưng project có `Level1…Level5` riêng (mỗi scene Link tới External Events `Sự kiện chung các màn`). Theo khuyên của advisor (Opus) và bạn đã chọn, mình **nhân bản Level6…Level15** (mỗi cái chỉ khác `LevelHienTai` và video nền). Nếu thầy yêu cầu gộp về một scene, báo mình, sẽ làm lại.
3. **Bóng đèn L4–L5.** Mình đã thay ảnh LED bằng `Bongden_*` nhưng **chưa gắn lại đầu + − của ảnh cho khớp `CucCong` trong event**. Hiện `led_0` (+ bên trái) và `led_1` (+ bên phải) dùng ảnh `Bongden_duongam_tren` / `Bongden_amduong_tren`: dây + ở bên trái / phải. Mình chưa kiểm tra bằng mắt khi chơi thật (bot chỉ kiểm tra logic). Bạn xem giúp L4–L5 trông có đúng không.
4. **Bản đồ (đã làm lại theo yêu cầu mới):** 4 cụm, mỗi cụm 5 màn: L1–5, L6–10, L11–15 và chặng 4 (L16–L20) để sẵn, khóa, ghi "Sắp có". Đường nét đứt vẽ lại thành 20 đoạn, đi một chiều (không vòng lại). Tọa độ cột đèn nằm trong `tools/gd3_bando.py` (biến `PTS`), muốn dời thì sửa ở đó rồi chạy lại.
6. **"Tổng sao" trên bản đồ** giờ là x / 45 (15 màn × 3 sao), không phải 15. Trước đây là 15 vì 5 màn.
7. **Số đo "0,3 A" và "3 V"** là chữ cố định theo prompt, không tính từ mạch.
8. **Phím test F3** giờ chọn bẫy bằng biến `LanSai` (mỗi lần bấm F3 trong cùng một lần vào màn sẽ lắp bẫy kế tiếp: `L<n>_Sai1`, `Sai2`, …). Chỉ hoạt động khi `IsPreview` hoặc `CheDoTest = 1`.

## Đặc tả mâu thuẫn mình đã xử lý (theo nghĩa đen, báo lại để bạn xem)

- **L6.** Prompt ghi `(1,1)–(1,3)` hộp pin đã lắp đủ và `(6,2)` đèn thật. Layout dựng đúng như vậy. Khi thắng hộp pin biến thành kí hiệu nguồn dọc phủ 3 ô, ba viên pin biến mất cùng lúc.
- **L7.** Nguồn kí hiệu ở `(1,2)`, + ở trên. Công tắc ở `(6,2)` ban đầu mở và khóa nhưng vẫn bấm được (mình cho phép bấm công tắc dù `Khoa = 1`). Khi người chơi đặt bóng đèn, nó biến thành kí hiệu ⊗ ngay lúc thả.
- **L10 (bonus).** Layout "mạch hỏng" nằm sẵn khi vào màn; chỉ nguồn và đèn khóa. Mình dùng thước nhựa ở `(3,1)`, dây góc sai hướng ở `(6,3)`, công tắc mở ở `(4,3)`. Bẫy F3 của L10 là chính layout mạch hỏng (cho ra E2 vì thước nhựa gặp trước). Sửa lần lượt được vì "kiểm tra chỉ báo lỗi đầu tiên gặp".
- **L11.** Prompt ghi ampe kế ở `(6,2)` thắng khi "chốt + ở DƯỚI". Mình đặt `Huong = 2` (chốt + ở dưới) cho lời giải. Cả hai bẫy F3: dây thẳng → `CAN_AMPE`; ampe kế `Huong = 0` (chốt + ở trên) → `E9`. Bot xác nhận cả hai.
- **L12.** Nguồn kí hiệu `(1,2)` với `+ ở dưới` (`Huong = 2`). Dòng điện đi ra từ dây hàng dưới. Mình dùng kí hiệu ampe kế (`ampe_kh`) nhưng vẫn cho kiểm tra theo `ampe`; ô `(4,4)`, `(5,4)` là ô khóa. Thiếu ampe kế → `CAN_AMPE`.
- **L13.** Điểm rẽ `(2,1)` và `(6,1)`: `Daydien_3_trentraiphai` (`re_nhanh` Huong 0) và `Daydien_3_trenduoitrai` (Huong 1), `CanhNhanh = tren`. Nhánh đo ở hàng 0. Mình dùng **vôn kế thật** (`von`) ở `(3,0)` Huong 3 (+ bên trái). Ba bẫy F3 cho đúng `E7`, `E3`, `E9` (bot xác nhận).
- **L14.** `Daydien_3_trenduoiphai` ở `(6,3)` và `(6,1)`, `CanhNhanh = phai`. Vôn kế `(7,2)` Huong 2 (+ ở dưới) thắng. F3: vôn kế `Huong = 0` → `E9`.
- **L15.** Hàng 1: ampe kế + bên trái; ô `(6,2)`: công tắc dọc, hàng 3: dây thẳng. Prompt dặn "ampe kế ở ô (6,2) thì + ở trên, hàng 3 thì + bên phải". Với bản dữ liệu của bạn, **ampe kế đã đặt ở hàng 1** (`(3,1)`, + trái), nên 2 trường hợp còn lại chỉ dùng cho bẫy F3 (`E9` đặt ampe kế hàng 3 với + trái, mình làm đúng như ghi). Nếu bạn muốn người chơi thử ampe kế ở các hàng khác nhau thì cần viết lại lời giải đa dạng; hiện chỉ có **một** lời giải đúng.
- **L9.** Layout F2 là vòng chữ nhật cột 3–6, hàng 1–3 như ghi. Mình **không** làm "thắng với bất kỳ vòng kín nào": kiểm tra mạch hiện chỉ theo dõi đường dẫn từ cực + của nguồn, nên mọi vòng kín có nguồn + đèn + công tắc đóng đều thắng (đã thử bằng lời giải mẫu). Mình chưa thử bằng một vòng khác. Nên thử.
- **Ô khóa (`o_khoa`).** Dùng `OKhoa` thu 40% trên nền tối; ô không thả được vì có sẵn Manh (đi vào sẽ ra E1 vì `DanDien = 0` nhưng `Ho` rỗng).

## Những chỗ mình thấy đặc tả mơ hồ

- **`CAN_CONGTAC` ở L5.** Prompt cũ dùng `THIEU_CONGTAC` cho L5; mình giữ luật cũ và thêm `CanCongTac` cho L8, L9, L15 (dữ liệu `DuLieuLevel`).
- **Thứ tự mã lỗi:** `E2, E1, THUA_NGUON, E7, E5, E3, E4, E9, SW_OFF, CAN_AMPE, CAN_VON, CAN_CONGTAC, OK`. Vòng đi dây dừng ở lỗi gặp đầu tiên, nên nếu có cả `THUA_NGUON` và ô hở thì báo cái nào gặp trước.
- **Hộp pin trong L6:** vì L6 có `CoHop = 1`, event "Kiểm tra" coi cột 1 là hộp pin. Nên không đặt vật khác vào cột 1 ở L6.
- **Màn 5 dùng nhóm "Yêu cầu bật tắt" dùng chung** (theo `DuLieuLevel[K].CoYeuCau`), nên L5, L8, L15 chạy cùng một đoạn event với lời thoại riêng (`YcTat`, `YcBat`, `YcXong`).

## Kết quả kiểm tra bằng bot (đã chạy)

- Đi liền từ Menu: Play → Chọn màn → Chơi, rồi F2 + Kiểm tra → "Màn tiếp" qua **cả 15 màn**, không lỗi JavaScript, tổng sao 45/45.
- **F3:** L4 → `E4`; L11 → `CAN_AMPE`, `E9`; L13 → `E7`, `E3`, `E9`; L14 → `E9`; L15 → `E5`, `E7`, `E9`.
- Yêu cầu bật tắt L5, L8, L15: tắt → số đo "0 A", "0 V"; bật lại → thắng.
- Mình **chưa** chơi thủ công trong GDevelop Preview. Bạn nên chơi thật L6–L15, đặc biệt: kéo thả dụng cụ mới, xoay ampe kế/vôn kế (chuột phải hoặc R), nhìn hiệu ứng "biến thành kí hiệu".

## Việc mình đã tự làm thêm ngoài prompt (cần bạn biết)

- **Bỏ extension `PanelSpriteButton` của GDevelop** (nút Jelly cũ) vì nó chứa 3 sự kiện JavaScript, mà prompt cấm tuyệt đối sự kiện JS. Menu đã dùng nút Sprite `Nut_play` / `Nut_sotay`, nên không ảnh hưởng. File ảnh Jelly vẫn còn trên đĩa trong `assets/btn/`. Bản trước khi bỏ: `_x/Dom.before-xoa-ext.json`.
- Sửa lỗi cũ của event kéo thả (khay tăng vô hạn; lỗi đã sửa ở phiên trước, ghi lại để bạn biết).
- Thêm `Dom_test_gd1b.json` đã được dọn; file chính là `Đóm.json`.

## Chưa làm / không làm (theo prompt)

- Không thêm nhạc, bảng xếp hạng, cài đặt, level 16+, hiệu ứng trang trí ngoài phần "biến thành kí hiệu".
- Chưa vẽ ảnh kí hiệu chính thức (đang là ảnh tạm trong `assets/tam/`, danh sách ở `TODO_ASSETS.md`).

## Cách khởi động lại các bước nếu cần
Các script nằm ở `tools/`: `xu_ly_asset_gd1.py` (ảnh nút), `tao_kyhieu.py` + `gd2_assets.py` (ảnh kí hiệu), `gd2_engine.py` → `gd2_build.py` → `gd2_chonlevel.py` + `gd2_chonlevel2.py` (event, level, bản đồ; đọc `_x/Dom.gd1-done.json`, ghi `Đóm.json`). Bản gốc trước Giai đoạn 1 là `_x/Dom.before-gd1.json`.

## Việc nên làm đầu tiên khi bạn thức dậy
1. Mở `Đóm.json` trong GDevelop (nếu GDevelop đang mở project cũ thì **đóng không lưu** rồi mở lại).
2. Chơi thật: Menu → Play → màn 6 (kéo thả, xoay ampe kế bằng chuột phải), L10, L13, L15.
3. Đọc lại phần "Cần bạn xác nhận / chọn" ở đầu file này.

## Đã sửa sau khi bạn chơi thử (14/10)
- **Nút Chọn màn trên bảng thắng không bấm được:** event bấm nút bị mất khi dựng lại project (script cũ thêm vào rồi script sau ghi đè). Giờ event nằm trong `tools/gd2_engine.py`, chạy lại vẫn còn. Bot đã bấm thử cả 3 nút: Màn tiếp, Chọn màn, Chơi lại.
- **Hộp pin biến mất ở L6 sau khi nối mạch đúng:** điều kiện "Tween đã chạy xong" bị ghi sai tên (`Tween::TweenBehavior::HasFinished` thay vì `Tween::HasFinished`). Tween thu nhỏ hộp về 0,01 rồi không bao giờ phóng lại, nên hộp coi như biến mất. Lỗi này cũng làm ampe kế/vôn kế ở L12, L14 biến mất khi thắng. Giờ hộp pin đổi thành kí hiệu nguồn và phóng lại đúng.

## Đã sửa lần 2 (14/10)
- **Kí hiệu đèn xoay lệch dây (L8, và cả L10–L15):** luật cạnh hở của `den_kh` bị ngược với ảnh (Huong 0 là ảnh dọc nhưng luật coi là ngang). Đã đổi luật cho khớp ảnh, giống bóng đèn thật: Huong 0 = dọc, 1 = ngang; dữ liệu các level đã lật lại tương ứng.
- **Chữ của Đóm sát mép bóng thoại:** chữ dời xuống 18px và thụt vào 4px, nằm gọn trong thân bóng (`tools/gd3_thoai.py`).
- **Bản đồ:** đường đi một chiều từ trái-dưới lên phải-trên, không vòng lại; L16–L20 đi tiếp thẳng. Thẻ chặng đặt phía trên từng cụm, thẻ Chặng 4 ở dưới cụm L16–L20.

## Đợt sửa 13 (11/11)
- Màn hướng dẫn: phải gỡ dây cong thừa mới thắng. Chưa gỡ mà bấm Kiểm tra thì đèn không sáng, ô dây thừa nháy đỏ, Đóm nhắc "Mạch kín rồi, nhưng cái dây cong thừa vẫn còn nằm giữa bảng..." (mã lỗi mới `DAY_THUA`, chỉ có ở màn hướng dẫn). Script `tools/gd13_hd_day_thua.py`, sao lưu `_x/Dom.before-dot13.json`.
- Rút gọn lời thoại khi chơi (theo ý nhóm: ngắn, đơn giản): viết lại toàn bộ 84 câu (mở đầu, gợi ý, báo lỗi, hướng dẫn, câu chung), mỗi câu khoảng 1 dòng, dài nhất 67 chữ. Bản cũ: `_x/man_moi.before-rutgon2.py`, `_x/Dom.before-rutgon2.json`.
- Kiểm tra toàn bộ: 15 màn thắng bằng lời giải, bot chơi thật (hướng dẫn, màn 5, 11, 12), bản đồ, sổ tay đều đúng. Nhạc nền `nhac_nen.mp3` 181 MB (75 phút) — chờ nhóm quyết có cắt nhẹ không.

## Đợt sửa 12 (11/11): chập mạch thấy được + phát sáng thay khung vàng
- Màn 5 và 15: khay thêm 1 dây thẳng. Giờ nối kín mạch mà dây sai còn ở chỗ bóng đèn thì Đóm báo "chập mạch" (đã thử: màn 5 báo chập mạch, lắp đèn vào thì thắng).
- Bỏ khung viền vàng: cái kìm khi kéo và ô khay đang bấm / đang kéo đồ ra giờ phát sáng vàng ấm (hiệu ứng Glow có sẵn của GDevelop, tên `PhatSang`). Màn hướng dẫn bước 3: kìm nhấp nháy sáng.
- Sổ tay giữ nguyên như trước (khung vàng quanh trang đang xem; trang chỉ mở khi đã thắng màn tương ứng). Phần đổi Sổ tay của đợt 12 đã gỡ, sao lưu `_x/Dom.before-dot12b.json`.
- Script: `tools/gd12_phat_sang.py`. Bản trước: `_x/Dom.before-dot12.json`.

## Đợt sửa 11 (11/11): hình của nhóm trên Drive
- Điốt thật (ngang, dọc) của nhóm thay ô tạm: lật cho đủ 4 hướng. Vạch trắng = đầu dòng điện đi ra; lời gợi ý / báo lỗi / sổ tay về điốt đổi từ "dấu +" sang "đầu trơn / đầu có vạch".
- Bản đồ dùng nhà sáng (đã qua) / nhà tối (chưa qua) của nhóm, cả nhà nhỏ trang 1 và nhà to trang 2.
- Còn ô tạm: kí hiệu điốt (4 hướng + ô khay), thẻ "Điốt trên bản vẽ" (xem `CAN_NHOM_VE_dot10.md`). Script: `tools/gd11_anh_nhom.py`. Bản trước: `_x/Dom.before-dot11.json`.

## Đợt sửa 10 (10/11): giao diện theo Canva slide 2 + bộ 15 màn mới (file 15_LV_đầu_Game_II)
- **Màn chơi** (khung Canva): lưới bên trái giữ nguyên; khay đồ thành cột dọc bên phải (2 ô một hàng, cái kìm ở ô cuối, chữ MỚI trên dụng cụ mới); Đóm + lời thoại + KIỂM TRA / GỢI Ý / LÀM LẠI ở dải dưới. Bỏ khung nhiệm vụ, dòng "Bài học", dòng chú thích ô, nút bảng kí hiệu (nhiệm vụ do Đóm nói).
- **15 màn mới** đúng file Excel (vị trí từng ô chép từ ảnh Đề / Đáp án). Dữ liệu + lời thoại nằm ở `tools/noidung/man_moi.py`. Bỏ ampe kế, vôn kế, vật dẫn / cách điện, hộp pin khỏi 15 màn này (code vẫn giữ để dùng cho nhà 16-20 sau này). Màn cũ chỉ còn trong `_x/Dom.before-dot10.json`.
- **Điốt** (mới): xoay 4 hướng, dòng điện phải đi vào phía dấu +; ngược thì Đóm báo "điốt ngược" (xét trước chập mạch, vì điốt ngược chặn dòng điện). Hình điốt đang là **ô tạm**, nhóm vẽ theo `CAN_NHOM_VE_dot10.md`.
- **Kí hiệu**: màn 11 nguồn, 12 công tắc, 13 bóng đèn, 14 điốt (bảng `DungCu.<loại>.MoKiHieu`). Màn mở kí hiệu: dụng cụ trong khay là hình thật có chữ MỚI, thả xuống thì biến thành kí hiệu + hiện thẻ. Các màn sau: hiện kí hiệu cả trong khay và trên bảng. Hai màn sau khi mở: rê chuột lên kí hiệu thì hiện hình thật nhỏ. Dây giữ màu cam của nhóm.
- **Vật lỗi đặt sẵn** (dây đặt sai, dây cong xoay sai, điốt ngược) gỡ / xoay / dời được; công tắc đặt sẵn đang mở thì chạm để đóng. Từ màn 4, vật đặt sẵn không có ô nền nữa để không lộ vật nào là lỗi.
- **Bản đồ làng** 2 trang (nhà 01-15, 16-20 để sẵn): ngôi nhà tách từ mockup Canva, nhà đã qua sáng, chưa qua mờ, nhà đang tới nhấp nháy, 3 sao dưới nhà, đường nét đứt kẻ bằng code theo mockup, bấm nhà để chơi.
- **Sổ tay kiểu 2**: 5 biểu tượng (điốt, pin, công tắc, dây, bóng đèn) mở dần theo màn đã thắng; mỗi trang có tên, hình thật + kí hiệu, mô tả, cột "Em đã học" (thay cho cột ảnh, đến khi nhóm có ảnh).
- **Lời thoại tạm** (Claude viết): `LOI_THOAI_DIEN_DOM_dot10.docx`, nhóm ghi bản sửa vào cột "Nhóm sửa" rồi gửi lại.
- **Lời thoại viết lại cho tự nhiên (humanizer):** Đóm nói ngắn, có cảm thán, có chi tiết (nhà bác Tư, bà Năm, "tớ lóa cả mắt"), bớt giọng hướng dẫn. Gồm lời 15 màn, báo lỗi, hướng dẫn, sổ tay và các câu khi chơi (hết đồ, vật có sẵn, kìm). Nguồn: `tools/noidung/man_moi.py`, đưa vào game bằng `tools/ap_loi_thoai.py`.
- Advisor Fable soát lại: sửa màn 5 (gỡ dây cong lỗi bằng kìm thì mất dây vì khay không có ô dây cong) và bỏ một video hỏng trong danh sách tài nguyên. Còn để nguyên: màn hướng dẫn thắng được mà không gỡ dây cong thừa.
- Kiểm tra: bot thắng đủ 15 màn bằng lời giải; bot chơi thật (kéo, xoay, kìm) màn hướng dẫn, màn 11, 12; ảnh chụp bản đồ, sổ tay. Script: `tools/gd10_anh.py`, `tools/gd10_man_choi.py`, `tools/gd10_bando_sotay.py`, `tools/kiem_tra_man_moi.py` (mô phỏng kiểm tra mạch cho file dữ liệu màn).

## Đợt sửa 9 (27/10): âm thanh và nhạc nền của nhóm
- Thay 9 tiếng động AI tổng hợp bằng file của nhóm (`Music&Sound/*.mp3` → chép y nguyên sang `assets/amthanh/*.mp3`, tên chữ thường). Bản AI cũ cất ở `_x/amthanh_ai_cu/`.
- Thêm nhạc nền `Background_Music.mp3` → `assets/amthanh/nhac_nen.mp3`: phát lặp, kênh nhạc 1, âm lượng 35, bắt đầu từ **cú bấm chuột đầu tiên** (trình duyệt chặn nhạc trước khi người chơi bấm), chạy liền qua mọi màn hình (tắt "dừng âm thanh khi vào scene" ở 19 scene).
- Nhạc khai báo là Music (phát dạng stream). **File nhạc rất nặng: 75 phút, 181 MB** → bản web/instant build sẽ nặng hơn ~180 MB. Nếu cần nhẹ, nên cắt còn vài phút hoặc nén thấp hơn.
- Script: `tools/gd9_amthanh_nhom.py`. Bản trước: `_x/Dom.before-amthanh9.json`.

## Đợt sửa 8 (23/10): đổi tên khối External Events sang tiếng Việt
- Bỏ tiền tố `Man_01_`…: `SuKienLevel` → **Sự kiện chung các màn**, `Man_01_KhoiTao` → **Khởi tạo**, `Man_10a_KiemTra_BatDau` → **Kiểm tra mạch - Bắt đầu**… (bảng đầy đủ trong `tools/gd8_doi_ten_khoi.py`). Link và ghi chú đã đổi theo; thứ tự chạy giữ nguyên (theo thứ tự Link, không theo tên).
- Phát hiện: dự án từng được lưu bằng GDevelop từ một bản đang mở cũ, làm mất 8 biến con của `SoLuongKhay` (đã thêm lại). **Đóng GDevelop trước khi chạy script sửa `Đóm.json`, mở lại sau khi xong.**
- Sửa 10 ghi chú nói sai so với code (tên `Man_`, "tự kiểm tra ngầm", "cột 1", "1 giây", "2 giây", "Đã hiểu"…); bỏ biến thừa `KiemTraTuDong`, object thừa `TxtCucHop` (`tools/gd8_ghi_chu.py`, bản trước: `_x/Dom.before-ghichu8.json`).
- Đầu khối **Sự kiện chung các màn** có 3 ghi chú mới cho người mới: **ĐỌC TRƯỚC** (scene, Link, event, khung hình, biến, dữ liệu màn nằm đâu, lưới, cờ một khung hình), **BẢNG HƯỚNG XOAY** (Huong của từng loại vật), **BẢNG MÃ KẾT QUẢ** (KetQua).
- Bản trước đợt này: `_x/Dom.before-doiten-khoi.json`.

## Đợt sửa 7 (21/10): asset 18-10 + góp ý nhóm chơi thử + màn Hướng dẫn
- **Asset mới của nhóm (thư mục `18-10`):** hộp pin 3 ngăn (có chấm + đỏ / − xanh), pin, ampe kế, vôn kế đã thay vào game (`tools/gd7_asset_1810.py`, bản cũ ở `_x/asset_cu_1810/`). Bỏ nhãn "+ / −" vàng cạnh hộp pin vì hộp mới đã in sẵn dấu.
- **Kìm kéo thả:** giữ chuột vào cái kìm ở góc khay, kéo thả lên vật cần gỡ (vật có sẵn thì rung + kêu "sai") (`tools/gd7_choi.py`).
- **Âm thanh:** đặt, nhấc, xoay, bật/tắt công tắc, gỡ, đúng, sai, thắng, gợi ý. File ở `assets/amthanh/*.wav` là âm tổng hợp tạm (`tools/gd7_amthanh.py`), nhóm có thể ghi đè file cùng tên bằng âm đẹp hơn.
- **Đuôi Đóm:** bấm Kiểm tra đúng → đuôi sáng xanh, sai → sáng đỏ, giữ 2,5 giây rồi mờ dần (`tools/gd7_duoi_ro.py`).
- **Đèn không cho mò:** bỏ kiểm tra ngầm; đèn chỉ sáng khi bấm Kiểm tra và mạch đúng *nhiệm vụ*. Thay đồng hồ bằng dây thẳng thì đèn không sáng nữa, Đóm nói "Mạch nối kín rồi, nhưng…".
- **Công tắc** của nhóm hai trạng thái gần giống nhau, nên bản trong game khi đóng sẽ sáng màu hổ phách (`tools/gd7_congtac_sang.py`; file gốc giữ nguyên).
- **Màn Hướng dẫn** (scene `HuongDan`, event `Màn hướng dẫn`, `tools/gd7_huongdan.py`): lần đầu bấm CHƠI thì vào hướng dẫn: kéo pin vào ô → chạm để xoay → kéo kìm gỡ cái thước → chạm bật công tắc → bấm Kiểm tra; khung vàng nháy chỉ chỗ cần làm. Xong tự về bản đồ. Lần sau bấm CHƠI vào thẳng bản đồ; muốn xem lại bấm nút **HƯỚNG DẪN** trên bản đồ. Đã xem được lưu ở `DienDom/DaXemHuongDan`.
- **Hộp pin = nguyên ảnh nhóm "Des Game Điện Đóm (8)"** (màn 2–6), không cắt/chỉnh; game dùng bản chép y nguyên `assets/hoppin_des8.png` (tên gốc có dấu cách nên bản web không tải được). Ảnh lùi sang trái: ba ngăn xám có lò xo ở cột 0 (pin lắp ở đây), nút + / − và chữ "Hộp Pin" ở cột 1 (không thả vật lên được), dây ra ở cột 2 như cũ (`tools/gd7_hoppin8.py`, `tools/gd7_pin_cot0.py`).
- Bản trước đợt này: `_x/Dom.before-dot7.json`.

## Đợt sửa 6 (17/10): thống nhất thiết kế với nhóm, chia code, viết lại lời chữ
- **Code chia nhỏ:** `Sự kiện chung các màn` giờ chỉ là mục lục, gọi 22 External Events nhỏ tên `Man_01…Man_19` (kiểm tra mạch tách 4 bước `Man_10a…10d`). Xem `tools/README.md`.
- **Font:** Grian của nhóm cho mọi chữ ngắn (tiêu đề, nhiệm vụ, khay, bản đồ, nút); Lexend chỉ cho lời Đóm và sổ tay. Sửa lỗi giãn chữ "trê n" của Grian trong bản `Font_Grian_sua.otf` (file gốc nhóm giữ nguyên).
- **Giao diện:** ô gợi ý / ô lỗi bo góc theo màu nút nhóm (bỏ ô nâu đục); mũi tên trong thẻ kí hiệu đổi thành tam giác đặc như icon nút CHƠI; icon nét mảnh trên thẻ chặng thay bằng ngôi sao của nhóm; chữ khay căn giữa.
- **Lời chữ:** gợi ý 3 bước (nghĩ → nhìn → làm), sổ tay có ví dụ đời thường, mỗi câu báo lỗi có "vì sao" và "sửa thế nào". Sửa ở `tools/noidung/` rồi chạy `python tools/gd6_noidung.py`.
- **Giữ nguyên theo bạn:** dây cao su, pin thừa, không thêm số cột, không làm màn kết. Hộp pin chờ asset mới của nhóm.
- **Lần soi thứ hai (`tools/gd6_ui2.py` + vẽ lại ảnh):** bóng thoại màu kem ấm; thẻ / bảng kí hiệu bỏ ô tối lồng nhau (chỉ còn vạch phân cách vàng mờ); nút KÍ HIỆU dời lên ngay dưới CHỌN MÀN, Đóm to hơn; ô có sẵn dùng ổ khóa của nhóm (to, dễ thấy), viền tím của nút nhóm; đường lưới mờ hơn; bảng thắng thấp lại, hết khoảng trống; chú thích dưới bảng gọn hơn, chữ Grian; tiêu đề sổ tay / bảng thắng có bóng như chữ trên nút; số màn trên bản đồ to hơn. Icon trên nút LÀM LẠI / CHỌN MÀN là asset gốc của nhóm nên giữ nguyên.
- Bản trước đợt này: `_x/Dom.before-chia.json`.

## Đợt sửa 5 (16/10): soi lỗi bằng 3 subagent + giao diện theo asset của nhóm
**Giao diện (theo bộ nút gốc của nhóm, thư mục `Game II_ Điện Đóm/Asset`):**
- Mọi khung (bảng thắng, thẻ kí hiệu, bảng kí hiệu, sổ tay, bản đồ, bóng thoại) vẽ lại cùng kiểu nút xanh GỢI Ý: viền tím, thân xanh, gờ nổi đáy (`tools/gd5_khung.py`). Bỏ gradient tím mờ, viền vàng mảnh, quầng nhòe.
- Nút mới cắt từ chính nút gốc, chữ font Grian: CHƠI (thay PLAY), HIỂU RỒI, KÍ HIỆU (`tools/gd5_nut.py`).
- Kí hiệu công tắc vẽ lại: hai chấm tiếp điểm + thanh gạt (trước nhìn như dây "thắt eo"). Icon khay công tắc kí hiệu là hình *mở*.
- Sổ tay chia 3 trang theo chặng, chữ to, mục chưa mở có ổ khóa (`tools/gd5_sotay.py`).
- Bản đồ: thẻ chặng gọn, chữ to hơn, L16–L20 mờ hẳn; màn đã thắng luôn sáng.
**Lỗi logic đã sửa (`tools/gd5_loi.py`):** kẹt game khi thẻ kí hiệu hiện chồng bảng kí hiệu; thả vật lên nút thì bấm luôn nút; màn 10 gỡ dây góc/công tắc là mất; đèn bị tô xám sau khi thắng; mạch kín nhưng thiếu đồng hồ mà đèn không sáng; số đo hiện trên đồng hồ ngoài mạch; bấm ranh giới 2 ô chọn nhầm 2 vật.
**Gameplay (`tools/gd5_gameplay.py`, `tools/gd5_congtac.py`):**
- Làm lại không xóa số lần sai / gợi ý (tránh gian 3 sao); bấm Kiểm tra khi chưa lắp gì không tính sai.
- Xoay bằng **chạm nhanh** vào vật (dùng được cả màn cảm ứng); công tắc người chơi lắp kéo đi được, chạm nhanh để bật/tắt, xoay công tắc bằng chuột phải/R.
- Đèn tự sáng ngay khi mạch kín; muốn thắng vẫn phải bấm Kiểm tra.
- Màn 10 bắt buộc có công tắc; vôn kế hiện 4,5 V (3 pin × 1,5 V); lời báo lỗi E8, E3 viết lại; ô lỗi nháy 2,5 giây; phím F2/F3 chỉ chạy khi `CheDoTest = 1`.
**Theo hai học sinh thử (subagent vào vai Minh lớp 7 chưa biết gì, Lan lớp 8 học chưa vững), `tools/gd5_hocsinh.py`:**
- Viết lại lời Đóm / gợi ý / sổ tay 15 màn: giải thích từ khó bằng ví dụ đời thường (dòng điện, nối tiếp, song song, hiệu điện thế, đóng công tắc = bật...), gợi ý dẫn dắt thay vì đọc đáp án, bỏ toạ độ kiểu "(5,1)" vì bảng không có số.
- Lời báo lỗi thêm "vì sao" và "sửa thế nào" (E2, E3, E4, E5, E6, E7, E9, CAN_AMPE, CAN_VON, SW_OFF).
- Hộp pin có nhãn "+" / "−" vàng ở hai đầu dây ra. Màn 10 Đóm dạy cách dùng kìm. Gợi ý 3 khoanh ô 6 giây.
- Chú thích dưới bảng: Có sẵn · Chỗ cần lắp · Cậu đã lắp · cách xoay / bật tắt.
- **Chưa làm (cần bạn quyết):** đổi màu dây cao su khỏi màu vàng dây điện; bỏ pin thừa trong khay màn 11, 14 (hiện là bẫy cố ý); thêm số cột/hàng quanh bảng; màn kết sau màn 15.
- Bản trước đợt này: `_x/Dom.before-fix6.json`.

## Đợt sửa 4 (15/10)
- **Đổi tên cho dễ đọc.** Bảng tên đầy đủ nằm ở ghi chú đầu tiên của External Events `Sự kiện chung các màn`. Hay gặp nhất: `Manh` → `LinhKien`, `Khoa` → `CoDinh`, `KhayO` → `OKhay`, `KhayGo` → `NutKim`, `K` → `MaMan`, `Kho` → `SoLuongKhay`, `SaiSo` → `SoLanSai`, `VaoTu`/`RaTu` → `CanhVao`/`CanhRa`, `X`/`Y` (khi đi dây) → `DiCot`/`DiHang`, `L5Buoc` → `BuocBatTat`, nhóm `UI...` → `Nhom...`. Script: `tools/gd4_doiten.py`.
- **Sửa lỗi:** công tắc kí hiệu không còn bị nhấc lên khi bấm; đèn kí hiệu tối đi khi chưa sáng; bỏ event trùng ở ChonLevel. Cách tính sao giữ nguyên (sai 5 lần = 1 sao), chỉ sửa lại ghi chú cho đúng.
- **Kìm:** bấm kìm, gỡ một vật là tự thôi; bấm ra chỗ khác cũng thôi.
- **Ô có sẵn / ô người chơi lắp:** ô tối có ổ khóa nhỏ = có sẵn; ô viền xanh nét đứt = người chơi lắp. Có chú thích ngay dưới bảng mạch (object `NenOVat`, `ChuThichO`).
- **Kí hiệu:** khi một vật đổi sang kí hiệu (màn 6, 7, 8, 12, 14), game dừng lại và hiện thẻ "Kí hiệu mới: ..." so sánh vật thật với kí hiệu, kèm lời giải thích; bấm "Đã hiểu" để chơi tiếp. Từ màn 7 có nút **Kí hiệu** mở bảng các kí hiệu đã học. Ảnh do `tools/gd4_anh.py` vẽ (thư mục `assets/kyhieu/`); muốn đổi lời trên thẻ thì sửa script rồi chạy lại.
- Bản trước đợt sửa này: `_x/Dom.before-fix5.json`.

## Lỗi advisor (Opus) chỉ ra mà mình CHƯA sửa (chỉ xảy ra khi người chơi lắp những kiểu ít gặp)
- **Ô viền đỏ báo lỗi có thể nằm sai chỗ** khi một lần kiểm tra dính hai lỗi cùng lúc (ví dụ LED ngược và vôn kế ngược): mã lỗi đúng thứ tự ưu tiên, nhưng `LoiX/LoiY` lấy theo lần ghi cuối.
- **Hai nguồn xuất phát:** nếu mạch có hai vật nguồn đều khóa thì điểm xuất phát có thể chọn nhầm, dẫn tới báo `THUA_NGUON` nhầm. Các level hiện tại chỉ có một nguồn nên chưa gặp.
- **Thứ tự lỗi trong vòng đi dây:** vòng đi dừng ở lỗi gặp đầu tiên, nên nguồn thừa đứng trước ô hở sẽ báo `THUA_NGUON` thay vì `E1`.
Đã sửa 3 lỗi khác advisor nêu: nguồn thừa bị ghi đè thành "kín", vôn kế trên nhánh hở vẫn tính là đo được, và đi vào điểm rẽ qua cạnh dẫn nhánh.

## Đợt sửa 14 (11/11): căn lại nút

- Nút GỢI Ý chồng lên LÀM LẠI 2 px, LÀM LẠI sát mép màn hình. Đã căn cả cụm 3 nút theo giữa khung Khay đồ (x 1036):
  KIỂM TRA x 941, GỢI Ý x 904, LÀM LẠI x 1044 (cách nhau 16 px). Khung lời thoại TxtThoai thu từ 830 xuống 700 px cho khỏi lấn nút.
- Script `tools/gd14_tach_nut.py`, bản lưu `_x/Dom.before-dot14.json`. Bot test_choi_that và test_d13 chạy lại đều qua.
- Kí hiệu điốt (`assets/o_tam/diot_kh_*`, `icon_diot_kh`, `the_diot`) vẫn là ô tạm, nhóm chưa gửi (Drive chưa có).

## Đợt sửa 15 (11/11): tạm khóa màn 14, 15 (chưa có kí hiệu điốt)

- Biến toàn cục mới `ManCuoi = 13`. Bản đồ chỉ cho vào tới màn 13; nhà 14, 15 tối, không sao, bấm thì kêu "sai" (kể cả máy đã lưu sao 14, 15).
  Thắng màn 13 bấm "Màn tiếp" thì về bản đồ.
- Sổ tay: kí hiệu và ghi chú của màn > ManCuoi không hiện, nên trang Điốt không còn ô tạm kí hiệu. Trang không có kí hiệu (Dây dẫn, Điốt) thì hình thật đặt giữa.
- **Khi nhóm gửi kí hiệu điốt:** chép hình đè vào `assets/o_tam/`, rồi đặt biến toàn cục ManCuoi = 15 là mở lại hết.
- Script `tools/gd15_khoa_diot_kh.py`, `tools/gd15b_bando_khoa.py`; bản lưu `_x/Dom.before-dot15.json`. Bot test_d15, test_dot10, test_bando qua.

## Đợt sửa 16 (17/11): khung nháy nút KIỂM TRA ở màn hướng dẫn

- Bước 5 màn hướng dẫn, khung nhấp nháy còn đặt cứng ở chỗ nút cũ (x 1036) nên lệch phải sau đợt 14. Giờ khung tính theo vị trí nút NutKiemTra, căn giữa đúng nút.
- Script `tools/gd16_vien_kiemtra.py`, bản lưu `_x/Dom.before-dot16.json`. Bot test_choi_that chạy qua, ảnh bước 5 đúng.

## Đợt sửa 17 (18/11): lời thoại nhóm sửa

- Nhập 45 câu nhóm sửa trong `LOI_THOAI_DIEN_DOM_moi.docx` (hướng dẫn, màn 1–6). Các câu còn lại (màn 7–15, báo lỗi, Sổ tay, câu chung) viết lại theo giọng nhóm.
  Quy ước: không dấu chấm cuối câu; công tắc thật nói bật/tắt, công tắc kí hiệu (màn 11–15) nói đóng/mở.
- Sửa nhỏ trên câu nhóm: HD.B3 "dung kìm" → "dùng kìm"; L6.MoDau "bấm để đóng" → "bấm để bật".
- Bỏ dấu chấm cuối ở 17 câu viết cứng trong event (`tools/bo_cham_cuoi.py`).
- Script `tools/nhap_loi_thoai_nhom.py`; bản lưu `_x/man_moi.before-nhomsua.py`, `_x/Dom.before-nhomsua.json`. File Word mới: `LOI_THOAI_DIEN_DOM_18-11.docx`.
- Bot test_dot10 (15 màn), test_d13, test_choi_that đều qua.

## Đợt sửa 18 (18/11): nhóm sửa thêm màn 7-10, bỏ khung vàng

- Nhập lời nhóm sửa thêm (màn 7-10) từ `LOI_THOAI_DIEN_DOM_moi.docx`. Câu nhóm luôn được ưu tiên; script nay thay câu theo từng màn
  (màn 8 và 10 từng dùng chung một câu gợi ý). Sửa nhỏ: L10.GoiY3 "Đóng công tắc" → "Bật công tắc" (công tắc thật);
  L1.GoiY3 "Tớ tô vàng chỗ cần lắp…" → "Mỗi chỗ đứt cậu lắp một dây thẳng vào nha" (vì bỏ tô vàng).
- Gợi ý 3 không còn viền vàng ô lời giải (event bị TẮT trong khối "Nút bấm", bật lại được). Màn 1-3 bỏ ô nét đứt và luật chỉ thả vào ô nét đứt.
  Màn hướng dẫn giữ ô nét đứt và khung nhấp nháy.
- Script `tools/gd18_bo_khung_vang.py`; bản lưu `_x/Dom.before-dot18.json`. Bot test_d18, test_dot10, test_choi_that qua.

## Đợt sửa 19 (18/11): thay 15 màn theo file Excel "15-Level-Điện-Đóm"

- Dữ liệu: `tools/excel_15_level.py` đọc trang Du_lieu_luoi của Excel và viết lại `tools/noidung/man_moi.py` (lời thoại tạm cũng nằm trong script này).
  Đổi đề thì sửa Excel rồi chạy lại script đó; nhập lời nhóm sửa (2 file: `LOI_THOAI_DOM_15-level.docx` lời Đóm khi chơi, `SO_TAY_DOM_15-level.docx` nội dung Sổ tay) bằng `tools/nhap_loi_thoai_nhom.py`
  (lưu ý: chạy lại excel_15_level.py sẽ ghi đè lời đã nhập, nên chép lời nhóm vào bảng LOI trong script trước).
- Dựng game: `tools/gd19_15_level.py` rồi `tools/ap_loi_thoai.py`. Hình: `tools/gd19_anh.py`. Bản lưu `_x/Dom.before-15lv-excel.json`.
- Theo ý nhóm: bảng tổng vẫn 8×5, mạch mỗi màn 3×3 / 5×4 / 5×5; ô cấm = ô khóa; hướng dẫn mạch 3×3 (bỏ bước công tắc); không hạt sáng,
  giữ nút KIỂM TRA, giữ cách xoay và cách tính sao; gợi ý 1 câu (màn 15 không có); LED 4 hướng; màn 1 dây tự xoay khi thả đúng ô;
  màn 12 phải đặt đúng ô như sơ đồ; sơ đồ màn 12 (luôn hiện), 13 (3 giây, xem lại 1 lần), 14 (2 ô nhòe);
  bảng thắng: "Đã cập nhật Sổ tay", nút SỔ TAY (mở đúng trang, quay lại về bản đồ), "Đồ mới cho màn sau";
  Sổ tay 6 trang, chỉ hiện đồ đã nhận (nhận khi thắng màn trước màn có đồ đó). ManCuoi = 13 (thiếu kí hiệu LED).
- Chưa làm theo Excel (nhóm đã chọn bỏ hoặc chờ hình): hạt sáng, nút Thử mạch, xoay ngược, sao theo từng màn, đồng hồ màn 8,
  thẻ "Quy tắc vừa học" màn 9, trang trí B2 màn 1. Danh sách hình: `CAN_NHOM_VE_15level.md`.
- Bot `_x/test_d19.mjs`: 15 màn giải được, hướng dẫn chơi thật, màn 1 tự xoay, màn 12 sai sơ đồ, sơ đồ 13/14, gợi ý, bảng thắng, Sổ tay.
