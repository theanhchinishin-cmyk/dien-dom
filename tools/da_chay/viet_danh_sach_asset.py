# Viết DANH_SACH_ASSET_TU_VE.md (chạy sau tao_danh_sach_asset.py). python -I -X utf8 tools/viet_danh_sach_asset.py
import json, os
from PIL import Image
d = json.load(open('Đóm.json', encoding='utf8'))
USES = json.load(open('_x/res_uses.json', encoding='utf8'))
RES = {r['file']: r for r in d['resources']['resources']}


def kt(p):
    try:
        return '%d×%d' % Image.open(p).size
    except Exception:
        return '?'


def bang(files, mota):
    s = '| Tệp | Cỡ (px) | Dùng làm gì |\n|---|---|---|\n'
    for f in files:
        s += '| `%s` | %s | %s |\n' % (f, kt(f), mota(f) if callable(mota) else mota)
    return s + '\n'


def L(pre, suf='.png'):
    return sorted(k for k in RES if k.startswith(pre) and k.endswith(suf))


huong = {'0': '+ ở trên', '1': '+ bên phải', '2': '+ ở dưới', '3': '+ bên trái'}


def m_manh(f):
    n = os.path.basename(f)[:-4]
    if n.startswith('hoppin_kh'):
        return 'Kí hiệu nguồn phủ 3 ô (hộp pin đổi thành kí hiệu ở màn 6)'
    if n.startswith('den_kh'):
        return 'Kí hiệu bóng đèn (vòng tròn dấu chéo), ' + ('dọc' if n.endswith('0') else 'ngang')
    if n.startswith('congtac_kh'):
        return 'Kí hiệu công tắc, %s, %s' % ('ngang' if '_0_' in n else 'dọc', 'đóng' if n.endswith('bat') else 'mở')
    nm = {'nguon_kh': 'Kí hiệu nguồn (hai vạch song song)', 'ampe_kh': 'Kí hiệu ampe kế (vòng tròn chữ A)', 'von_kh': 'Kí hiệu vôn kế (vòng tròn chữ V)'}[n[:-2]]
    return '%s, chốt %s (Huong %s)' % (nm, huong[n[-1]], n[-1])


UI = {'Bang_thang': 'Bảng chúc mừng khi thắng màn (chữ, sao, nút do code đặt lên trên)', 'Bong_thoai': 'Bóng thoại của Đóm',
      'Khay_nen': 'Nền khay dụng cụ dưới bảng mạch', 'Khung_nv': 'Khung thông tin bên phải (tiêu đề, bài học, nhiệm vụ, Đóm)',
      'Khung_sotay': 'Khung Sổ tay', 'Man_toi': 'Lớp tối mờ phủ cả màn khi hiện bảng thắng / thẻ kí hiệu', 'Nen_bang': 'Nền bảng mạch 8×5 ô',
      'O_luoi': 'Viền mờ của mỗi ô lưới trên bảng mạch', 'O_muc_sotay': 'Ô một mục trong Sổ tay', 'O_netdut': 'Ô nét đứt "chỗ cần lắp"',
      'Quang': 'Quầng sáng quanh bóng đèn khi đèn sáng', 'Quang_duoi': 'Quầng sáng đuôi Đóm (tô xanh = đúng, đỏ = sai bằng code)',
      'Tab_sotay': 'Tab chặng trong Sổ tay (thường)', 'Tab_sotay_chon': 'Tab chặng trong Sổ tay (đang chọn)',
      'Vien_chon': 'Viền vàng quanh cái kìm khi hướng dẫn', 'Vien_goiy': 'Viền vàng khoanh ô gợi ý / ô cần làm trong hướng dẫn',
      'Vien_loi': 'Viền đỏ khoanh ô bị lỗi'}
KH = {'chu_thich': 'Dòng chú thích dưới bảng mạch (Có sẵn / Chỗ cần lắp / Cậu đã lắp...)', 'nen_codinh': 'Nền ô có sẵn (tối, có ổ khóa nhỏ)',
      'nen_didong': 'Nền ô người chơi lắp (xanh nét đứt)'}


def m_kh(f):
    n = os.path.basename(f)[:-4]
    if n in KH:
        return KH[n]
    if n.startswith('the_'):
        return 'Thẻ "…trên bản vẽ": vật thật → kí hiệu (chữ và hình đã in cứng vào ảnh)'
    return 'Bảng "Các kí hiệu đã học" (chữ và hình đã in cứng), bản có %s kí hiệu' % n[-1]


BD = {'bd_den_hientai': 'Đèn đường ở màn đang chơi', 'bd_den_sang': 'Đèn đường màn đã mở', 'bd_den_tat': 'Đèn đường màn còn khóa',
      'bd_dom_bay': 'Chấm sáng đom đóm bay trên bản đồ', 'bd_huyhieu': 'Huy hiệu tổng số sao', 'bd_o_sao': 'Khung ô sao',
      'bd_panel': 'Bảng thông tin màn ở góc dưới phải', 'bd_the_hientai': 'Thẻ chặng đang chơi (viền cam)',
      'bd_the_khoa': 'Thẻ chặng bị khóa', 'bd_the_mo': 'Thẻ chặng đã mở', 'bd_trang': 'Chấm sáng / vầng trăng nền',
      'bd_vien_chon': 'Vòng tròn quanh đèn đang chọn'}
bando_ai = [k for k in L('assets/bando/') if os.path.basename(k)[:-4] in BD]
bando_doan = [k for k in L('assets/bando/') if 'doan' in k]
sounds = {'dat': 'Thả vật vào bảng mạch', 'nhac': 'Nhấc vật lên', 'xoay': 'Xoay vật', 'congtac': 'Bật / tắt công tắc', 'go': 'Gỡ vật bằng kìm',
          'dung': 'Kiểm tra đúng', 'sai': 'Kiểm tra sai / gỡ nhầm vật có sẵn', 'thang': 'Thắng màn', 'nut': 'Bấm nút / gợi ý'}
snd = []  # đợt 9: âm thanh đã thay bằng file của nhóm (Music&Sound), không còn âm AI
kh_files = [f for f in L('assets/manh/') if os.path.basename(f).startswith(('nguon_kh', 'ampe_kh', 'von_kh', 'den_kh', 'congtac_kh', 'hoppin_kh'))]
ic_files = ['assets/icon/%s.png' % n for n in ('nguon_kh', 'ampe_kh', 'von_kh', 'den_kh', 'congtac_kh')]
ui_files = L('assets/ui/')
kyhieu_all = L('assets/kyhieu/')
nut_mix = [f for f in kyhieu_all if os.path.basename(f).startswith('nut_')]
kyhieu_ai = [f for f in kyhieu_all if f not in nut_mix]
mix = ['assets/manh/ampe_%d.png' % i for i in range(4)] + ['assets/manh/von_%d.png' % i for i in range(4)] + ['assets/icon/ampe.png', 'assets/icon/von.png']
n_ai = len(kh_files) + len(ic_files) + len(ui_files) + len(kyhieu_ai) + len(bando_ai) + len(bando_doan) + len(snd)
n_mix = len(mix) + len(nut_mix) + 3
unused_bd = ['bd_bg_bando', 'bd_nut_menu', 'bd_nut_choi', 'bd_duong_sang', 'bd_duong_toi', 'bd_nhan_chuong', 'bd_ic_house', 'bd_ic_board', 'bd_ic_books', 'bd_ic_gauge', 'bd_ic_bolt']

md = '''# Asset do AI tự vẽ / tự tạo trong game "Điện Đóm"

Viết ngày 22/10/2026, dành cho nhóm làm game. Mục đích: **tìm hết những hình, âm thanh do Claude (AI) tự vẽ hoặc tạo bằng code**, để nhóm vẽ / thu lại bằng tay rồi thay vào, tránh game bị "AI".

Cách tôi xác định: so từng ảnh trong game với toàn bộ file nhóm đã giao (thư mục `Game II_ Điện Đóm/Asset` và `18-10`, có xoay / lật / đổi cỡ), và đọc lại các script đã tạo ra từng ảnh (thư mục `tools/`). Ảnh nào khớp ảnh của nhóm thì tính là của nhóm.

## 1. Tóm tắt

| Mức | Ý nghĩa | Số file |
|---|---|---|
| 🔴 **Tự vẽ / tự tạo** | Không có trong asset nhóm, do AI vẽ bằng code (Python/Pillow) hoặc tổng hợp | **%d** (kí hiệu %d, giao diện %d, thẻ kí hiệu %d, bản đồ %d; âm thanh %d vì đã thay bằng của nhóm) |
| 🟡 **Pha** | Hình của nhóm nhưng có phần AI vẽ thêm / sửa / viết chữ | %d |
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

''' % (n_ai, len(kh_files) + len(ic_files), len(ui_files), len(kyhieu_ai), len(bando_ai) + len(bando_doan), len(snd), n_mix)
md += bang(kh_files, m_manh)
md += '### 3.2. Icon trong khay dụng cụ (80×80)\n\n'
md += bang(ic_files, lambda f: 'Icon khay: ' + {'nguon_kh': 'nguồn', 'ampe_kh': 'ampe kế', 'von_kh': 'vôn kế', 'den_kh': 'đèn', 'congtac_kh': 'công tắc (mở)'}[os.path.basename(f)[:-4]] + ' dạng kí hiệu')
md += '''## 4. 🔴 Giao diện dựng bằng code (`assets/ui/`, `tools/gd5_khung.py`, `gd4_anh.py`)

Màu lấy từ nút của nhóm (viền tím `#775A9A`, thân xanh `#303E8C`), nhưng khung, bóng thoại, nền đều là hình bo góc phẳng do code vẽ. **Chữ, sao, nút trên bảng thắng / thẻ do code đặt lên trên ảnh**, nên khi vẽ lại hãy chừa trống vùng giữa.

'''
md += bang(ui_files, lambda f: UI[os.path.basename(f)[:-4]])
md += '''## 5. 🔴 Thẻ kí hiệu, bảng kí hiệu, nền ô, chú thích (`assets/kyhieu/`)

**Chữ và hình đã in cứng vào ảnh** (không sửa chữ bằng event được); muốn đổi chữ phải làm lại ảnh.

'''
md += bang(kyhieu_ai, m_kh)
md += '''## 6. 🔴 Bản đồ chọn màn (`assets/bando/`, `tools/gd3_bando.py`)

Cột đèn, đường nét đứt, thẻ chặng, bảng thông tin đều tự vẽ. Riêng sao và ổ khóa trên bản đồ là của nhóm đã thu nhỏ (không nằm trong bảng dưới).

'''
md += bang(bando_ai, lambda f: BD[os.path.basename(f)[:-4]])
md += '''### Đường nét đứt nối các màn (%d ảnh)

`assets/bando/bd_doan0_toi.png` … `bd_doan19_sang.png`: mỗi đoạn đường giữa hai cột đèn có hai bản, `_toi` (chưa mở, nét xám) và `_sang` (đã mở, nét vàng). Object `DoanDuong`. Đoạn nào cũng vẽ cong bằng code.

## 7. 🟢 Âm thanh: ĐÃ THAY bằng của nhóm (27/10)

Âm do AI tổng hợp trước đây đã bỏ (cất ở `_x/amthanh_ai_cu/`). Game dùng bản chép y nguyên từ thư mục `Music&Sound` của nhóm, tên đổi sang chữ thường cho bản web: `assets/amthanh/*.mp3` (`tools/gd9_amthanh_nhom.py`). Muốn đổi âm nào thì ghi đè file `.mp3` cùng tên.

| Tệp | Dùng khi |
|---|---|
''' % len(bando_doan)
md += ''.join('| `assets/amthanh/%s.mp3` | %s |\n' % (k, v) for k, v in sounds.items())
md += '| `assets/amthanh/nhac_nen.mp3` | Nhạc nền (bản `Background_Music.mp3`, 75 phút), phát lặp, âm lượng 35 |\n'
md += '''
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

- Đã khai báo nhưng không object nào dùng: %s, `assets/placeholder/O_level.png`, `Khoa.png`, `Nut_choi.png`, `Nut_sotay.png`, `Hop_pin_3ngan.png`, `assets/bg_lang.png`, `assets/Nut_play.png`.
- `assets/ui/Khung_tieude.png`, `assets/ui/Trong.png`: file thừa, không khai báo.
- `assets/tam/`: ảnh nguồn 642×642 của các kí hiệu (mục 3), chỉ để sinh ảnh, game không đọc trực tiếp.
- `assets/btn/yellow_jelly_*.png`: nút từ lần làm đầu, không dùng nữa.

## 12. Chữ cũng do AI viết (không phải ảnh, nhưng nên có người duyệt)

Toàn bộ lời Đóm nói, gợi ý 3 bước, lời báo lỗi, nội dung Sổ tay và lời mở đầu 15 màn do AI viết (`tools/noidung/loi_man.py`, `tools/noidung/loi_bao_loi.py`). Nên nhờ giáo viên vật lí kiểm tra kiến thức và giọng văn.

## 13. Một chỗ không khớp nhóm cần biết khi thay asset

Thẻ kí hiệu (`the_*.png`) và bảng kí hiệu (`bang_kihieu_*.png`) **in cứng hình cũ** của hộp pin, ampe kế, vôn kế (làm trước khi nhóm giao asset ngày 18/10). Trên thẻ vẫn là đồng hồ hộp trắng chốt đỏ / xanh, khác với đồng hồ mới đang hiện trong màn chơi (so `3_the_va_bang_kihieu.png` với `5_pha_nhom_va_ai.png`). Khi nhóm có kí hiệu mới, cần làm lại luôn các thẻ này, hoặc nhờ AI dựng lại thẻ từ asset mới.
''' % ', '.join('`%s.png`' % n for n in unused_bd)
open('DANH_SACH_ASSET_TU_VE.md', 'w', encoding='utf8').write(md)
print('ok', len(md), 'ký tự; AI =', n_ai, 'pha =', n_mix)
