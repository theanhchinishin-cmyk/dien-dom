# Asset do AI tự vẽ / tự tạo trong game "Điện Đóm"

Viết ngày 22/10/2026, dành cho nhóm làm game. Mục đích: **tìm hết những hình, âm thanh do Claude (AI) tự vẽ hoặc tạo bằng code**, để nhóm vẽ / thu lại bằng tay rồi thay vào, tránh game bị "AI".

Cách tôi xác định: so từng ảnh trong game với toàn bộ file nhóm đã giao (thư mục `Game II_ Điện Đóm/Asset` và `18-10`, có xoay / lật / đổi cỡ), và đọc lại các script đã tạo ra từng ảnh (thư mục `tools/`). Ảnh nào khớp ảnh của nhóm thì tính là của nhóm.

## 1. Tóm tắt

| Mức | Ý nghĩa | Số file |
|---|---|---|
| 🔴 **Tự vẽ / tự tạo** | Không có trong asset nhóm, do AI vẽ bằng code (Python/Pillow) hoặc tổng hợp | **106** (kí hiệu 24, giao diện 17, thẻ kí hiệu 13, bản đồ 52; âm thanh 0 vì đã thay bằng của nhóm) |
| 🟡 **Pha** | Hình của nhóm nhưng có phần AI vẽ thêm / sửa / viết chữ | 16 |
| ⚪ **Cần nhóm xác nhận** | Không rõ ai làm / không phải của nhóm | video nền, font Lexend |
| 🟢 **Của nhóm** | Chỉ đổi cỡ, cắt, xoay | phần còn lại (mục 10) |

Ảnh tổng hợp các nhóm 🔴 nằm trong thư mục `DANH_SACH_ASSET_TU_VE_anh/` (đưa kèm file này cho nhóm).

## 2. Thứ tự nên làm (theo mức "lộ AI" và mức học sinh nhìn thấy)

1. **Kí hiệu mạch điện** (mục 3): học sinh nhìn liên tục ở màn 6 đến 15. Quan trọng nhất, và nhìn rõ là code vẽ (nét phẳng, đều tăm tắp).
2. **Giao diện**: khung, bảng thắng, bóng thoại, Sổ tay, thẻ kí hiệu (mục 4, 5). Đã chỉnh màu cho giống nút của nhóm, nhưng vẫn là hình chữ nhật bo góc vẽ bằng code.
3. **Bản đồ chọn màn** (mục 6): cột đèn, đường nét đứt, các thẻ chặng.
4. Còn lại: mục 8, 9, 12. (Âm thanh đã thay bằng của nhóm, xem mục 7.)

**Cách thay:** ghi đè file **cùng tên, cùng cỡ**, nền trong suốt (PNG). Game đọc thẳng các file này nên không cần sửa event. Chỗ nào cần vẽ đủ nhiều hướng thì ghi riêng ở từng mục.

## 3. 🔴 Kí hiệu mạch điện (hình học bằng code, `tools/tao_kyhieu.py`)

Ảnh nguồn 642×642 sinh ra nằm ở `assets/tam/` (tên `Kyhieu_*`), rồi `tools/gd2_assets.py` thu về 96×96. Nhóm vẽ lại cần **đủ các hướng** (chốt + ở trên / phải / dưới / trái, số cuối tên file là số hướng).
Nét dây rộng ≈ 10px ở cỡ 96×96, màu `#FFC531`, hai đầu chạm giữa hai cạnh đối diện của ô (giống `Daydien_2_traiphai.png`).

### 3.1. Trên bảng mạch (96×96, riêng `hoppin_kh` là 96×288)

| Tệp | Cỡ (px) | Dùng làm gì |
|---|---|---|
| `assets/manh/ampe_kh_0.png` | 96×96 | Kí hiệu ampe kế (vòng tròn chữ A), chốt + ở trên (Huong 0) |
| `assets/manh/ampe_kh_1.png` | 96×96 | Kí hiệu ampe kế (vòng tròn chữ A), chốt + bên phải (Huong 1) |
| `assets/manh/ampe_kh_2.png` | 96×96 | Kí hiệu ampe kế (vòng tròn chữ A), chốt + ở dưới (Huong 2) |
| `assets/manh/ampe_kh_3.png` | 96×96 | Kí hiệu ampe kế (vòng tròn chữ A), chốt + bên trái (Huong 3) |
| `assets/manh/congtac_kh_0_bat.png` | 96×96 | Kí hiệu công tắc, ngang, đóng |
| `assets/manh/congtac_kh_0_tat.png` | 96×96 | Kí hiệu công tắc, ngang, mở |
| `assets/manh/congtac_kh_1_bat.png` | 96×96 | Kí hiệu công tắc, dọc, đóng |
| `assets/manh/congtac_kh_1_tat.png` | 96×96 | Kí hiệu công tắc, dọc, mở |
| `assets/manh/den_kh_0.png` | 96×96 | Kí hiệu bóng đèn (vòng tròn dấu chéo), dọc |
| `assets/manh/den_kh_1.png` | 96×96 | Kí hiệu bóng đèn (vòng tròn dấu chéo), ngang |
| `assets/manh/hoppin_kh.png` | 96×288 | Kí hiệu nguồn phủ 3 ô (hộp pin đổi thành kí hiệu ở màn 6) |
| `assets/manh/nguon_kh_0.png` | 96×96 | Kí hiệu nguồn (hai vạch song song), chốt + ở trên (Huong 0) |
| `assets/manh/nguon_kh_1.png` | 96×96 | Kí hiệu nguồn (hai vạch song song), chốt + bên phải (Huong 1) |
| `assets/manh/nguon_kh_2.png` | 96×96 | Kí hiệu nguồn (hai vạch song song), chốt + ở dưới (Huong 2) |
| `assets/manh/nguon_kh_3.png` | 96×96 | Kí hiệu nguồn (hai vạch song song), chốt + bên trái (Huong 3) |
| `assets/manh/von_kh_0.png` | 96×96 | Kí hiệu vôn kế (vòng tròn chữ V), chốt + ở trên (Huong 0) |
| `assets/manh/von_kh_1.png` | 96×96 | Kí hiệu vôn kế (vòng tròn chữ V), chốt + bên phải (Huong 1) |
| `assets/manh/von_kh_2.png` | 96×96 | Kí hiệu vôn kế (vòng tròn chữ V), chốt + ở dưới (Huong 2) |
| `assets/manh/von_kh_3.png` | 96×96 | Kí hiệu vôn kế (vòng tròn chữ V), chốt + bên trái (Huong 3) |

### 3.2. Icon trong khay dụng cụ (80×80)

| Tệp | Cỡ (px) | Dùng làm gì |
|---|---|---|
| `assets/icon/nguon_kh.png` | 80×80 | Icon khay: nguồn dạng kí hiệu |
| `assets/icon/ampe_kh.png` | 80×80 | Icon khay: ampe kế dạng kí hiệu |
| `assets/icon/von_kh.png` | 80×80 | Icon khay: vôn kế dạng kí hiệu |
| `assets/icon/den_kh.png` | 80×80 | Icon khay: đèn dạng kí hiệu |
| `assets/icon/congtac_kh.png` | 80×80 | Icon khay: công tắc (mở) dạng kí hiệu |

## 4. 🔴 Giao diện dựng bằng code (`assets/ui/`, `tools/gd5_khung.py`, `gd4_anh.py`)

Màu lấy từ nút của nhóm (viền tím `#775A9A`, thân xanh `#303E8C`), nhưng khung, bóng thoại, nền đều là hình bo góc phẳng do code vẽ. **Chữ, sao, nút trên bảng thắng / thẻ do code đặt lên trên ảnh**, nên khi vẽ lại hãy chừa trống vùng giữa.

| Tệp | Cỡ (px) | Dùng làm gì |
|---|---|---|
| `assets/ui/Bang_thang.png` | 560×360 | Bảng chúc mừng khi thắng màn (chữ, sao, nút do code đặt lên trên) |
| `assets/ui/Bong_thoai.png` | 380×132 | Bóng thoại của Đóm |
| `assets/ui/Khay_nen.png` | 1200×132 | Nền khay dụng cụ dưới bảng mạch |
| `assets/ui/Khung_nv.png` | 400×480 | Khung thông tin bên phải (tiêu đề, bài học, nhiệm vụ, Đóm) |
| `assets/ui/Khung_sotay.png` | 1120×560 | Khung Sổ tay |
| `assets/ui/Man_toi.png` | 64×64 | Lớp tối mờ phủ cả màn khi hiện bảng thắng / thẻ kí hiệu |
| `assets/ui/Nen_bang.png` | 768×480 | Nền bảng mạch 8×5 ô |
| `assets/ui/O_luoi.png` | 96×96 | Viền mờ của mỗi ô lưới trên bảng mạch |
| `assets/ui/O_muc_sotay.png` | 500×152 | Ô một mục trong Sổ tay |
| `assets/ui/O_netdut.png` | 96×96 | Ô nét đứt "chỗ cần lắp" |
| `assets/ui/Quang.png` | 140×140 | Quầng sáng quanh bóng đèn khi đèn sáng |
| `assets/ui/Quang_duoi.png` | 128×128 | Quầng sáng đuôi Đóm (tô xanh = đúng, đỏ = sai bằng code) |
| `assets/ui/Tab_sotay.png` | 250×50 | Tab chặng trong Sổ tay (thường) |
| `assets/ui/Tab_sotay_chon.png` | 250×50 | Tab chặng trong Sổ tay (đang chọn) |
| `assets/ui/Vien_chon.png` | 108×108 | Viền vàng quanh cái kìm khi hướng dẫn |
| `assets/ui/Vien_goiy.png` | 96×96 | Viền vàng khoanh ô gợi ý / ô cần làm trong hướng dẫn |
| `assets/ui/Vien_loi.png` | 96×96 | Viền đỏ khoanh ô bị lỗi |

## 5. 🔴 Thẻ kí hiệu, bảng kí hiệu, nền ô, chú thích (`assets/kyhieu/`)

**Chữ và hình đã in cứng vào ảnh** (không sửa chữ bằng event được); muốn đổi chữ phải làm lại ảnh.

| Tệp | Cỡ (px) | Dùng làm gì |
|---|---|---|
| `assets/kyhieu/bang_kihieu_1.png` | 600×198 | Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có 1 kí hiệu |
| `assets/kyhieu/bang_kihieu_2.png` | 600×256 | Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có 2 kí hiệu |
| `assets/kyhieu/bang_kihieu_3.png` | 600×314 | Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có 3 kí hiệu |
| `assets/kyhieu/bang_kihieu_4.png` | 600×372 | Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có 4 kí hiệu |
| `assets/kyhieu/bang_kihieu_5.png` | 600×430 | Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có 5 kí hiệu |
| `assets/kyhieu/chu_thich.png` | 780×26 | Dòng chú thích dưới bảng mạch (Có sẵn / Chỗ cần lắp / Cậu đã lắp...) |
| `assets/kyhieu/nen_codinh.png` | 96×96 | Nền ô có sẵn (tối, có ổ khóa nhỏ) |
| `assets/kyhieu/nen_didong.png` | 96×96 | Nền ô người chơi lắp (xanh nét đứt) |
| `assets/kyhieu/the_ampe.png` | 600×350 | Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh) |
| `assets/kyhieu/the_congtac.png` | 600×350 | Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh) |
| `assets/kyhieu/the_den.png` | 600×350 | Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh) |
| `assets/kyhieu/the_nguon.png` | 600×350 | Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh) |
| `assets/kyhieu/the_von.png` | 600×350 | Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh) |

## 6. 🔴 Bản đồ chọn màn (`assets/bando/`, `tools/gd3_bando.py`)

Cột đèn, đường nét đứt, thẻ chặng, bảng thông tin đều tự vẽ. Riêng sao và ổ khóa trên bản đồ là của nhóm đã thu nhỏ (không nằm trong bảng dưới).

| Tệp | Cỡ (px) | Dùng làm gì |
|---|---|---|
| `assets/bando/bd_den_hientai.png` | 80×74 | Đèn đường ở màn đang chơi |
| `assets/bando/bd_den_sang.png` | 80×74 | Đèn đường màn đã mở |
| `assets/bando/bd_den_tat.png` | 80×74 | Đèn đường màn còn khóa |
| `assets/bando/bd_dom_bay.png` | 40×40 | Chấm sáng đom đóm bay trên bản đồ |
| `assets/bando/bd_huyhieu.png` | 157×46 | Huy hiệu tổng số sao |
| `assets/bando/bd_o_sao.png` | 130×44 | Khung ô sao |
| `assets/bando/bd_panel.png` | 320×132 | Bảng thông tin màn ở góc dưới phải |
| `assets/bando/bd_the_hientai.png` | 210×96 | Thẻ chặng đang chơi (viền cam) |
| `assets/bando/bd_the_khoa.png` | 210×96 | Thẻ chặng bị khóa |
| `assets/bando/bd_the_mo.png` | 210×96 | Thẻ chặng đã mở |
| `assets/bando/bd_trang.png` | 187×173 | Chấm sáng / vầng trăng nền |
| `assets/bando/bd_vien_chon.png` | 40×40 | Vòng tròn quanh đèn đang chọn |

### Đường nét đứt nối các màn (40 ảnh)

`assets/bando/bd_doan0_toi.png` … `bd_doan19_sang.png`: mỗi đoạn đường giữa hai cột đèn có hai bản, `_toi` (chưa mở, nét xám) và `_sang` (đã mở, nét vàng). Object `DoanDuong`. Đoạn nào cũng vẽ cong bằng code.

## 7. 🟢 Âm thanh: ĐÃ THAY bằng của nhóm (27/10)

Âm do AI tổng hợp trước đây đã bỏ (cất ở `_x/amthanh_ai_cu/`). Game dùng bản chép y nguyên từ thư mục `Music&Sound` của nhóm, tên đổi sang chữ thường cho bản web: `assets/amthanh/*.mp3` (`tools/gd9_amthanh_nhom.py`). Muốn đổi âm nào thì ghi đè file `.mp3` cùng tên.

| Tệp | Dùng khi |
|---|---|
| `assets/amthanh/dat.mp3` | Thả vật vào bảng mạch |
| `assets/amthanh/nhac.mp3` | Nhấc vật lên |
| `assets/amthanh/xoay.mp3` | Xoay vật |
| `assets/amthanh/congtac.mp3` | Bật / tắt công tắc |
| `assets/amthanh/go.mp3` | Gỡ vật bằng kìm |
| `assets/amthanh/dung.mp3` | Kiểm tra đúng |
| `assets/amthanh/sai.mp3` | Kiểm tra sai / gỡ nhầm vật có sẵn |
| `assets/amthanh/thang.mp3` | Thắng màn |
| `assets/amthanh/nut.mp3` | Bấm nút / gợi ý |
| `assets/amthanh/nhac_nen.mp3` | Nhạc nền (bản `Background_Music.mp3`, 75 phút), phát lặp, âm lượng 35 |

## 8. 🟡 Hình của nhóm nhưng có phần AI vẽ thêm / sửa

| Tệp | Của nhóm | AI làm thêm |
|---|---|---|
| `assets/manh/ampe_0..3.png`, `von_0..3.png`, `assets/icon/ampe.png`, `von.png` | Thân đồng hồ, chốt đỏ / xanh trong `18-10` | Với bản **đặt dọc** (`_0`, `_2`), dây vàng gấp khúc **do code vẽ lại** cho thẳng với dây game; thân đồng hồ được cắt và đặt vào ô 96×96 |
| `assets/manh/congtac_0_bat.png`, `congtac_1_bat.png` | `Congtac_bat_*` | **Tô lại màu hổ phách** cho công tắc đóng nhìn khác công tắc mở (`tools/gd7_congtac_sang.py`). Bản gốc của nhóm hai trạng thái gần giống nhau, nhóm nên vẽ lại cho khác hẳn |
| `assets/manh/o_khoa.png` | Ổ khóa `OKhoa` | **Ô nền tối** phía sau do code vẽ |
| `assets/kyhieu/nut_dahieu.png` (HIỂU RỒI), `nut_kihieu.png` (KÍ HIỆU), `nut_huongdan.png` (HƯỚNG DẪN) | Thân nút từ `Nut_kiemtra` / `Nut_goiy` / `Nut_chonman` | **Xóa chữ cũ, viết chữ mới bằng font Grian** (`tools/gd5_nut.py`). Nhóm nên làm thành nút thật |
| `assets/fonts/Font_Grian_sua.otf` | Font Grian của nhóm | AI sửa độ rộng các chữ ê ế ề ể ễ (font gốc bị giãn chữ). Hình chữ không đổi |

## 9. ⚪ Cần nhóm xác nhận

- **Video nền** `nen_dong_bau_troi.mp4` đến `nen_dong_bau_troi5.mp4`, `nen_dong_dien_dom.mp4`: khung hình khớp ảnh nền của nhóm (`nen_dong_dien_dom` khớp `Play_BG.png` có phố, `nen_dong_bau_troi*` khớp `Play_BG (1).png` bầu trời). Nhưng **phần chuyển động (sao lấp lánh, ánh sáng) không có trong thư mục asset của nhóm**, và file được mã hoá bằng ffmpeg. Tôi không xác định được ai làm chuyển động đó. Nếu nhóm có video nền riêng thì thay vào.
  - `nen_dong_dien_dom2.mp4` và một bản `../../../Downloads/nen_dong_bau_troi.mp4` đã khai báo nhưng game không dùng. Bản trong thư mục Downloads nằm **ngoài** dự án: mang dự án sang máy khác thì sẽ báo thiếu file (không ảnh hưởng chơi).
- **Font `Lexend.ttf`**: không phải của nhóm, cũng không phải AI vẽ (font mã nguồn mở của Google, giấy phép OFL). Dùng cho đoạn chữ dài (lời Đóm, Sổ tay). Nhóm đã quyết định giữ.

## 10. 🟢 Của nhóm (chỉ đổi cỡ / cắt / xoay, không cần thay)

Nền `bg_troi`, `bg_lang`; `logo`; hình Đóm `dom`; các nút `Nut_play`, `Nut_sotay`, `Nut_choi`, `Nut_choi_menu`, `Nut_choilai_map`, `Nut_chonman_bang`, `Nut_vemenu`; `Sao_sang`, `OKhoa`; hộp pin `hoppin_des8` (nguyên bản `Des Game Điện Đóm (8).png`, chỉ đổi tên file để web tải được).
Trên bảng mạch: `day_thang_*`, `day_goc_*`, `pin_0..3`, `den_*` (bóng đèn), `led_*`, `congtac_*_tat`, `re_nhanh_*` (điểm rẽ nhánh), `vat_*` (thìa, dây cao su, thước, đinh, điện thoại).
Icon khay: `pin`, `day_thang`, `day_goc`, `congtac`, `dienthoai`, `thia`, `caosu`, `thuoc`, `dinh`, `go`, `den`.
Thư mục `assets/placeholder/` (tên là "placeholder" nhưng nội dung là nút / sao của nhóm đã thu nhỏ). Sao và ổ khóa trên bản đồ (`bd_sao_*`, `bd_khoa`).

## 11. File thừa (không dùng trong game, bỏ qua hoặc xóa đều được)

- Đã khai báo nhưng không object nào dùng: `bd_bg_bando.png`, `bd_nut_menu.png`, `bd_nut_choi.png`, `bd_duong_sang.png`, `bd_duong_toi.png`, `bd_nhan_chuong.png`, `bd_ic_house.png`, `bd_ic_board.png`, `bd_ic_books.png`, `bd_ic_gauge.png`, `bd_ic_bolt.png`, `assets/placeholder/O_level.png`, `Khoa.png`, `Nut_choi.png`, `Nut_sotay.png`, `Hop_pin_3ngan.png`, `assets/bg_lang.png`, `assets/Nut_play.png`.
- `assets/ui/Khung_tieude.png`, `assets/ui/Trong.png`: file thừa, không khai báo.
- `assets/tam/`: ảnh nguồn 642×642 của các kí hiệu (mục 3), chỉ để sinh ảnh, game không đọc trực tiếp.
- `assets/btn/yellow_jelly_*.png`: nút từ lần làm đầu, không dùng nữa.

## 12. Chữ cũng do AI viết (không phải ảnh, nhưng nên có người duyệt)

Toàn bộ lời Đóm nói, gợi ý 3 bước, lời báo lỗi, nội dung Sổ tay và lời mở đầu 15 màn do AI viết (`tools/noidung/loi_man.py`, `tools/noidung/loi_bao_loi.py`). Nên nhờ giáo viên vật lí kiểm tra kiến thức và giọng văn.

## 13. Một chỗ không khớp nhóm cần biết khi thay asset

Thẻ kí hiệu (`the_*.png`) và bảng kí hiệu (`bang_kihieu_*.png`) **in cứng hình cũ** của hộp pin, ampe kế, vôn kế (làm trước khi nhóm giao asset ngày 18/10). Trên thẻ vẫn là đồng hồ hộp trắng chốt đỏ / xanh, khác với đồng hồ mới đang hiện trong màn chơi (so `3_the_va_bang_kihieu.png` với `5_pha_nhom_va_ai.png`). Khi nhóm có kí hiệu mới, cần làm lại luôn các thẻ này, hoặc nhờ AI dựng lại thẻ từ asset mới.
