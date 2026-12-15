# Giai đoạn 1: đưa asset mới của nhóm vào assets/, thu về đúng cỡ hiển thị trong game (ảnh gốc giữ nguyên ở Game II_ Điện Đóm/Asset).
import glob, os, shutil
from PIL import Image, ImageDraw, ImageFont

A = glob.glob('Game II_ Điện Đóm/Asset/Asset-*/Asset')[0]
V = A + '/Vật dụng/'
OUT = 'assets/'
FP = 'assets/fonts/Lexend.ttf'


def fit(name, size, out=None, box=None, canvas=None):
    im = Image.open(V + name + '.png').convert('RGBA')
    if box:
        im = im.crop(box)
    if canvas:
        cw, ch = canvas
        s = size[0] / im.width
        im = im.resize((cw if size[0] == cw else size[0], max(1, round(im.height * s))), Image.LANCZOS)
        c = Image.new('RGBA', canvas, (0, 0, 0, 0))
        c.alpha_composite(im, ((cw - im.width) // 2, (ch - im.height) // 2))
        im = c
    else:
        im = im.resize(size, Image.LANCZOS)
    im.save(OUT + (out or name) + '.png')
    return im.size


# nút (chữ đã in sẵn trên ảnh)
for name, size, out in [
    ('Nut_play', (260, 121), None), ('Nut_sotay', (260, 98), None),
    ('Nut_choi', (138, 44), None), ('Nut_choilai', (138, 44), 'Nut_choilai_map'),
    ('Nut_vemenu', (130, 41), None),
    ('Nut_kiemtra', (120, 38), None), ('Nut_goiy', (104, 36), None), ('Nut_lamlai', (118, 40), None),
    ('Nut_chonman', (100, 30), None),
    ('Nut_mantiep', (160, 51), None), ('Nut_choilai', (160, 51), None), ('Nut_chonman', (160, 48), 'Nut_chonman_bang'), ('Nut_vemenu', (160, 51), 'Nut_vemenu_sotay'),
    ('Sao_sang', (72, 71), None), ('Sao_tat', (72, 71), None),
    ('OKhoa', (24, 33), None),
]:
    print(out or name, fit(name, size, out))

# vật dẫn / cách điện: ảnh trên bảng 96x96 (chạm hai cạnh trái-phải), icon khay 80x80
for name, bbox in [('Thia_inox', (2, 219, 548, 341)), ('Dinh', (0, 0, 555, 113)), ('Thuoc_nhua', (46, 277, 599, 367)), ('Day_caosu', (7, 209, 552, 339))]:
    fit(name, (96, 0), name, box=bbox, canvas=(96, 96))
    icon = 'Day_caosu_icon' if name == 'Day_caosu' else name
    src = V + icon + '.png'
    im = Image.open(src).convert('RGBA')
    if icon == 'Day_caosu_icon':
        im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
    else:
        im = im.crop(bbox)
    s = 76 / im.width
    im = im.resize((76, max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); c.alpha_composite(im, (2, (80 - im.height) // 2))
    c.save(OUT + name + '_icon.png')

# ngôi sao nhỏ cho màn chọn level
for n, out in [('Sao_sang', 'sao_sang'), ('Sao_tat', 'sao_tat')]:
    for sz in (12, 20):
        im = Image.open(V + n + '.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 90 else 0).getbbox())
        im = im.resize((sz, sz), Image.LANCZOS); im.save(OUT + 'bando/bd_' + out + '_' + str(sz) + '.png')

# bóng đèn thay LED: dây + và − ra hai cạnh trái-phải (bản _tren)
for n in ['Bongden_duongam_tren', 'Bongden_amduong_tren', 'Bongden_duongam_phai', 'Bongden_amduong_phai']:
    im = fit(n, (96, 96))
    a = Image.open(OUT + n + '.png').getchannel('A')
    L = [y for y in range(96) if a.getpixel((0, y)) > 60]; R = [y for y in range(96) if a.getpixel((95, y)) > 60]
    T = [x for x in range(96) if a.getpixel((x, 0)) > 60]; B = [x for x in range(96) if a.getpixel((x, 95)) > 60]
    import sys
    print(n, 'trai y=', L[:1] and (L[0], L[-1]), 'phai y=', R[:1] and (R[0], R[-1]), 'tren x=', T[:1] and (T[0], T[-1]), 'duoi x=', B[:1] and (B[0], B[-1]))

# hộp pin 3 ngăn: giữ dấu + mờ và nhãn ngăn như bản cũ
h = Image.open(V + 'Hoppin_3ngan.png').convert('RGBA').resize((94, 288), Image.LANCZOS)
c = Image.new('RGBA', (96, 288), (0, 0, 0, 0)); c.alpha_composite(h, (1, 0))
d = ImageDraw.Draw(c)
f1 = ImageFont.truetype(FP, 22); f1.set_variation_by_name(b'SemiBold')
f2 = ImageFont.truetype(FP, 11); f2.set_variation_by_name(b'SemiBold')
for i, right in enumerate([True, False, True]):
    x = 80 if right else 8
    d.text((x, 6 + 96 * i), '+', font=f1, fill=(236, 235, 245, 110))
    t = f'Ngăn {i + 1}'
    d.text(((96 - d.textlength(t, font=f2)) / 2, 76 + 96 * i), t, font=f2, fill=(236, 235, 245, 150))
c.save(OUT + 'Hoppin_3ngan.png')

# font: bỏ ngoặc vuông và dấu cách trong tên
os.makedirs('assets/fonts', exist_ok=True)
shutil.copy(glob.glob(A + '/Font/*.otf')[0], 'assets/fonts/Font_Grian.otf')
# ghi đè đúng tên file mà project đang dùng (ảnh cũ đã sao lưu ở _x/backup_assets)
for src, dst in [
    ('Nut_kiemtra', 'placeholder/Nut_kiemtra'), ('Nut_goiy', 'placeholder/Nut_goiy'), ('Nut_lamlai', 'placeholder/Nut_lamlai'),
    ('Nut_chonman', 'placeholder/Nut_chonman_nho'), ('Nut_mantiep', 'placeholder/Nut_mantiep'), ('Nut_choilai', 'placeholder/Nut_choilai'),
    ('Nut_sotay', 'placeholder/Nut_sotay'), ('Nut_vemenu_sotay', 'placeholder/Nut_vemenu'),
    ('Sao_sang', 'placeholder/Sao_sang'), ('Sao_tat', 'placeholder/Sao_tat'), ('OKhoa', 'bando/bd_khoa'),
]:
    shutil.copy(OUT + src + '.png', OUT + dst + '.png')
print('ok')
