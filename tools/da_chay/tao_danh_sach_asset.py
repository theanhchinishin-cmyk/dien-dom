# Tạo ảnh tổng hợp các asset do AI (Claude) tự vẽ / tạo bằng code, để đưa cho nhóm.
# Chạy: python -I -X utf8 tools/tao_danh_sach_asset.py   (ghi vào DANH_SACH_ASSET_TU_VE_anh/)
import json, os
from PIL import Image, ImageDraw, ImageFont
OUT = 'DANH_SACH_ASSET_TU_VE_anh/'; os.makedirs(OUT, exist_ok=True)
FN = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 12)
def sheet(files, name, cell=(230, 150), cols=5, bg=(52, 54, 100, 255)):
    rows = (len(files) + cols - 1) // cols
    o = Image.new('RGBA', (cols * cell[0], rows * cell[1]), bg); d = ImageDraw.Draw(o)
    for i, f in enumerate(files):
        im = Image.open(f).convert('RGBA'); im.thumbnail((cell[0] - 12, cell[1] - 30), Image.LANCZOS)
        x, y = (i % cols) * cell[0], (i // cols) * cell[1]
        o.alpha_composite(im, (x + (cell[0] - im.width) // 2, y + 4)); d.text((x + 5, y + cell[1] - 20), os.path.basename(f), font=FN, fill=(255, 255, 255, 255))
    o.convert('RGB').save(OUT + name); print(name, len(files))
m = lambda *n: ['assets/manh/' + x + '.png' for x in n]
sheet(m(*[f'{b}_{h}' for b in ('nguon_kh', 'ampe_kh', 'von_kh') for h in range(4)], 'den_kh_0', 'den_kh_1', 'congtac_kh_0_bat', 'congtac_kh_0_tat', 'congtac_kh_1_bat', 'congtac_kh_1_tat', 'hoppin_kh')
      + ['assets/icon/' + x + '.png' for x in ('nguon_kh', 'ampe_kh', 'von_kh', 'den_kh', 'congtac_kh')], '1_kihieu_mach.png', cell=(150, 150), cols=7)
sheet(sorted('assets/ui/' + f for f in os.listdir('assets/ui')), '2_giao_dien_ui.png', cell=(300, 200), cols=4)
sheet(sorted('assets/kyhieu/' + f for f in os.listdir('assets/kyhieu')), '3_the_va_bang_kihieu.png', cell=(380, 240), cols=4)
bd = sorted('assets/bando/' + f for f in os.listdir('assets/bando') if 'doan' not in f)
sheet(bd, '4_ban_do_chon_man.png', cell=(230, 170), cols=5)
sheet(['assets/bando/bd_doan%d_%s.png' % (i, s) for i in (0, 5, 10, 19) for s in ('toi', 'sang')], '4b_ban_do_duong_di.png', cell=(300, 200), cols=4)
sheet(m('congtac_0_bat', 'congtac_1_bat', 'ampe_0', 'ampe_1', 'ampe_2', 'ampe_3', 'von_0', 'von_1', 'von_2', 'von_3', 'o_khoa') + ['assets/kyhieu/nut_dahieu.png', 'assets/kyhieu/nut_kihieu.png', 'assets/kyhieu/nut_huongdan.png'], '5_pha_nhom_va_ai.png', cell=(190, 150), cols=7)
