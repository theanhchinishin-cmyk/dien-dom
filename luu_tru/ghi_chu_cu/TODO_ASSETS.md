# TODO_ASSETS – Điện Đóm (Chương 1–3, level 1–15)

Cập nhật sau khi thêm Level 6–15 và thay nút/vật dụng bằng asset mới của nhóm.
Mọi ảnh dưới đây ghi đè **đúng tên file** là game tự dùng, không cần sửa event.

## 1. Ảnh tạm cần nhóm vẽ lại (`assets/tam/`)
Sinh bằng `tools/tao_kyhieu.py` (Python + Pillow): 642×642 PNG nền trong suốt, nét dây dày 71px màu `#FFC531`, hai đầu nối chạm giữa hai cạnh đối diện của ô như `Daydien_2_traiphai.png`. Chữ trên ảnh luôn đứng thẳng.

| Nhóm | File (mỗi tên có 4 hướng `_duongam_doc`, `_amduong_doc`, `_amduong_ngang`, `_duongam_ngang`) | Dùng ở |
|---|---|---|
| Kí hiệu nguồn | `Kyhieu_nguon_*` | L6–L12, L14, L15 |
| Kí hiệu ampe kế | `Kyhieu_ampeke_*` | L12, L14, L15 |
| Kí hiệu vôn kế | `Kyhieu_vonke_*` | L14, L15 |
| Ampe kế thật | `Ampeke_*` | L11, L12 |
| Vôn kế thật | `Vonke_*` | L13, L14 |
| Kí hiệu bóng đèn (không cực) | `Kyhieu_den_ngang`, `Kyhieu_den_doc` | L7–L15 |
| Kí hiệu công tắc | `Kyhieu_congtac_{bat,tat}_{ngang,doc}` | L8–L15 |
| Nền ô khóa | `O_khoa_nen` | L9, L12 |

Từ các ảnh tạm này `tools/gd2_assets.py` sinh ảnh 96×96 vào `assets/manh/` (`nguon_kh_*`, `ampe_*`, `ampe_kh_*`, `von_*`, `von_kh_*`, `den_kh_*`, `congtac_kh_*`, `re_nhanh_*`, `o_khoa`, `hoppin_kh`) và icon khay 80×80 vào `assets/icon/`. Vẽ xong chạy lại `python tools/gd2_assets.py`.

## 2. Ảnh của nhóm đã dùng (không còn là placeholder)
- Nút: `Nut_play`, `Nut_sotay`, `Nut_choi`, `Nut_choilai`, `Nut_chonman`, `Nut_goiy`, `Nut_kiemtra`, `Nut_lamlai`, `Nut_mantiep`, `Nut_vemenu`; sao `Sao_sang`/`Sao_tat`; ổ khóa `OKhoa`.
- `Hoppin_3ngan` (hộp pin 3 ngăn), `Thia_inox`, `Dinh`, `Thuoc_nhua`, `Day_caosu`, `Day_caosu_icon`, `Bongden_*` (bóng đèn hai dây + −, dùng thay đèn LED).
- Điểm rẽ nhánh `Daydien_3_*` (L13–L15, đặt sẵn và khóa). `Daydien_4` không dùng.
- Font `Font_Grian.otf` cho tên level, tiêu đề bảng thắng, tiêu đề Sổ tay, tên level trên bản đồ.

`tools/xu_ly_asset_gd1.py` thu ảnh gốc của nhóm (trong `Game II_ Điện Đóm/Asset`, giữ nguyên) về đúng cỡ hiển thị. Ảnh cũ đã sao lưu ở `_x/backup_assets/`.

## 3. Còn là ảnh tự vẽ bằng code (có thể giữ)
`assets/ui/*` (nền bảng, viền ô lưới, ô nét đứt, viền lỗi, quầng sáng, khung nhiệm vụ, khay, bóng thoại, bảng thắng), `assets/bando/*` (bản đồ chọn màn), `assets/placeholder/Hop_pin_3ngan.png` (đã được ghi đè bằng `Hoppin_3ngan`).

## 4. Chưa có
- Âm thanh (chưa làm theo yêu cầu).
- Màn chọn level chỉ có 3 thẻ chặng: Chặng 4 và 5 trong bản đồ cũ đã bỏ (xem `HOI_LAI_SAU.md`).
