# Thư mục tools: script sửa game

Chạy từ thư mục gốc dự án (chỗ có `Đóm.json`), ví dụ `python -I -X utf8 tools/kiem_tra_man_moi.py`.
Script nào ghi vào `Đóm.json` thì **đóng GDevelop trước**, chạy xong mới mở lại (GDevelop đang mở mà lưu sẽ đè mất phần sửa).
Trước khi sửa, chép `Đóm.json` vào `_x/sao_luu/`.

## Script dùng lại được

| File | Làm gì | Ghi vào `Đóm.json`? |
|---|---|---|
| `excel_15_level.py` | Đọc `tu_nhom/Final_20_Level_Điện_Đóm.xlsx`, viết lại `noidung/man_moi.py` (20 màn, lời Đóm, câu báo lỗi, Sổ tay). Lời Đóm tạm nằm trong script này; tên màn và câu Đóm khi vào / qua màn lấy từ `noidung/cot_truyen.py` | không |
| `ap_loi_thoai.py` | Đưa lời trong `noidung/man_moi.py` và `noidung/cot_truyen.py` vào game (tên nhà, câu vào / qua màn, chữ màn hình cuối game; từ đợt 35 các đoạn truyện là video nên không ghi lời truyện nữa; tự tính trang Sổ tay của từng màn `TrangSoTay` để bảng thắng mở đúng trang; từ đợt 36 câu bảng thắng `SoTayNoiDung` phải trùng câu ghi chú của màn đó trong Sổ tay, và chữ Sổ tay / bảng thắng được nối hai chữ cuối câu bằng dấu cách không ngắt dòng để không có chữ mồ côi). Chạy lại bao nhiêu lần cũng được | có |
| `kiem_tra_man_moi.py` | Mô phỏng phần kiểm tra mạch cho 20 màn: đề phải báo lỗi, lời giải phải thắng | không |
| `kiem_tra_bien.py`, `kiem_tra_bieuthuc.py` | Tìm biến, tên đối tượng chưa khai báo (nguyên nhân dòng đỏ trong GDevelop) | không |
| `kiem_tra_ten_file.py` | **Chạy trước khi đưa game lên mạng (gd.games...)**: tìm file hình / tiếng trùng tên chỉ khác hoa / thường, tên có dấu hoặc khoảng trắng, file thiếu. Thêm đường dẫn bản đã xuất (vd `_x/build_moi`) thì soát luôn bản xuất như máy chủ trên mạng (phân biệt hoa / thường) | không |
| `bo_cham_cuoi.py` | Bỏ dấu chấm cuối câu ở các câu viết thẳng trong event | có |
| `sua_font_grian.py` | Tạo lại `assets/fonts/Font_Grian_sua.otf` từ font gốc của nhóm | không |
| `dong_goi_zip.py` | Đóng gói `../Dien_Dom_game.zip` (game và mọi file game dùng) để gửi nhóm | không |
| `xem_event.py`, `dung_layout.py` | Xem nhanh event, bố cục một scene khi dò lỗi | không |

`da_chay/`: script của từng đợt sửa (đợt 1 đến 39), xuất / nhập file Word lời thoại, điền Worksheet. Mỗi script đã chạy đúng một lần.
Giữ lại để tra cứu, **không chạy lại**: nhiều script sẽ tạo trùng hoặc ghi đè phần đã sửa sau đó. `da_chay/noidung_cu/` là dữ liệu lời thoại trước đợt 10.

## Sửa màn chơi và lời thoại

1. Sửa đề trong file Excel của nhóm, hoặc sửa lời Đóm trong `excel_15_level.py`. Lời cốt truyện (tên nhà, câu vào / qua màn, các đoạn truyện) sửa trong `noidung/cot_truyen.py` (chép từ file PDF cốt truyện của nhóm).
2. `python -I -X utf8 tools/excel_15_level.py` rồi `python -I -X utf8 tools/kiem_tra_man_moi.py` (phải ra "TẤT CẢ ĐÚNG").
3. Đóng GDevelop, chạy `python -I -X utf8 tools/ap_loi_thoai.py`.
4. Cho bot chơi lại 20 màn trên bản xuất mới: `node _x/bot/test_d26.mjs _x/build <thư mục ảnh>`. Đổi gì trong bảng Cài đặt, hướng đồ lấy từ khay hay băng chuyền thì chạy thêm `node _x/bot/test_d30.mjs _x/build <thư mục ảnh>`. Đổi cốt truyện, Sổ tay, thanh thời gian, Bản đồ làng thì chạy `node _x/bot/test_d33.mjs _x/build <thư mục ảnh>` (phải in "TẤT CẢ ĐẠT").

Bản Word lời thoại cũ (15 màn, 18/11) không còn khớp game. Khi nhóm cần sửa lời, xuất bản mới cho 20 màn (mẫu: `da_chay/xuat_loi_thoai_15lv.py`, `da_chay/nhap_loi_thoai_nhom.py`).

## Event trong GDevelop được chia thế nào

External Events **`Sự kiện chung các màn`** chỉ là mục lục: một loạt event Link, mỗi Link gọi một External Events nhỏ, chạy từ trên xuống mỗi khung hình. Đừng đổi thứ tự các Link.

| Phần | Làm gì |
|---|---|
| `Khởi tạo` | Vào màn: đọc dữ liệu màn, vẽ lưới, tạo khay, tạo bảng mạch có sẵn |
| `Hình và cạnh nối` | Tính cạnh có đầu dây, cực +, hình của từng vật khi đặt / xoay / bật tắt |
| `Khay dụng cụ` | Số lượng còn lại dưới ô khay |
| `Băng chuyền` | Băng chuyền màn 5, 10, 15 (đồ chạy vòng trong khung khay) |
| `Kìm gỡ vật` | Cái kìm (chỉ gỡ đồ bằng kìm) |
| `Kéo thả` | Kéo, thả, bấm công tắc |
| `Xoay vật` | Xoay vật (chuột phải hoặc phím R) |
| `Nút bấm` | Nút Kiểm tra, Gợi ý, Làm lại, Sổ tay, Chọn màn |
| `Phím test` | F2 / F3 (chỉ khi `CheDoTest = 1`) |
| `Tắt đèn khi mạch đổi` | Tắt đèn khi mạch đổi; Đóm nhắc bấm KIỂM TRA lại |
| `Kiểm tra mạch - Bắt đầu / Đi dây chính / Kết luận` | Kiểm tra mạch 3 bước: bắt đầu, đi dây từ cực + của pin, kết luận mã lỗi và ô nháy đỏ |
| `Đóm thông báo` | Đóm nói theo mã lỗi, đếm lần sai, thắp đèn |
| `Thắng màn` | Lần thắng đầu màn 1: Đóm mời mở Sổ tay; tính sao, lưu, bảng thắng; lần thắng đầu màn 5, 10, 15, 20 thì chiếu cảnh truyện (scene CotTruyen) |
| `Đồng hồ` | Đếm giờ cho ★2, đếm ngược màn 8, hỏi lại trước khi xem gợi ý |
| `Sơ đồ` | Sơ đồ mạch màn 12-14 |
| `Hiệu ứng` … `Cuối khung hình` | Hiệu ứng, chuột, nền ô, chuyển động giao diện, đổi kí hiệu, thẻ kí hiệu, xoá cờ cuối khung hình |
| `Cài đặt` | Bảng chỉnh âm lượng (dùng ở Menu, bản đồ chọn màn và 20 màn) |

Ý nghĩa từng biến: `tai_lieu/BANG_BIEN.md` (cũng có trong các comment "BẢNG BIẾN" đầu sheet `Sự kiện chung các màn`).
Scene `HuongDan` và sheet `Màn hướng dẫn` đã xoá ở đợt 31 (bỏ khỏi đường chơi từ đợt 26).

## Font

- **Grian** (font nút của nhóm) cho tiêu đề, tên màn, nhiệm vụ, nhãn, khay, bản đồ, nút. Game dùng bản sửa
  `assets/fonts/Font_Grian_sua.otf`, vì font gốc khai báo sai độ rộng chữ ê ế ề ể ễ nên chữ bị giãn ("trê n").
  File gốc của nhóm `assets/fonts/Font_Grian.otf` giữ nguyên.
- **Lexend** chỉ cho đoạn chữ dài: lời Đóm, Sổ tay.
- Grian không có các kí tự `· − ⊕ ⊖ → …`: đừng dùng trong chữ hiện bằng Grian.
