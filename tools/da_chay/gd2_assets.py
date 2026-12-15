# Giai đoạn 2: từ ảnh tạm 642x642 (assets/tam) sinh ảnh trên bảng 96x96 (assets/manh) và icon khay 80x80 (assets/icon).
import os, math
from PIL import Image, ImageDraw, ImageFont

T = 'assets/tam/'
M = 'assets/manh/'
I = 'assets/icon/'
GOLD = (255, 197, 49, 255)


def load(n):
    return Image.open(T + n + '.png').convert('RGBA')


def to(im, sz, path):
    im.resize((sz, sz), Image.LANCZOS).save(path)


# Huong 0..3 = chốt + ở trên / phải / dưới / trái (giống pin_0..3)
POLE = ['duongam_doc', 'amduong_ngang', 'amduong_doc', 'duongam_ngang']
for base, src in [('nguon_kh', 'Kyhieu_nguon'), ('ampe', 'Ampeke'), ('ampe_kh', 'Kyhieu_ampeke'), ('von', 'Vonke'), ('von_kh', 'Kyhieu_vonke')]:
    for h, suf in enumerate(POLE):
        to(load(f'{src}_{suf}'), 96, M + f'{base}_{h}.png')

# đèn kí hiệu: Huong 0 dọc, 1 ngang (giống den_0, den_1)
to(load('Kyhieu_den_doc'), 96, M + 'den_kh_0.png')
to(load('Kyhieu_den_ngang'), 96, M + 'den_kh_1.png')
# công tắc kí hiệu: Huong 0 ngang, 1 dọc (giống congtac_0, congtac_1)
for h, orient in [(0, 'ngang'), (1, 'doc')]:
    to(load(f'Kyhieu_congtac_bat_{orient}'), 96, M + f'congtac_kh_{h}_bat.png')
    to(load(f'Kyhieu_congtac_tat_{orient}'), 96, M + f'congtac_kh_{h}_tat.png')

# điểm rẽ nhánh (Thùng rác/Daydien_3_*): 0 trên-trái-phải, 1 trên-dưới-trái, 2 trên-dưới-phải, 3 dưới-trái-phải
for h, n in enumerate(['Daydien_3_trentraiphai', 'Daydien_3_trenduoitrai', 'Daydien_3_trenduoiphai', 'Daydien_3_duoitraiphai']):
    to(Image.open('assets/' + n + '.png').convert('RGBA'), 96, M + f're_nhanh_{h}.png')

# ô khóa: nền tối + OKhoa thu nhỏ 40%
nen = load('O_khoa_nen').resize((96, 96), Image.LANCZOS)
lk = Image.open('assets/OKhoa.png').convert('RGBA')
s = 0.40 * 96 / lk.height
lk = lk.resize((max(1, round(lk.width * s)), round(lk.height * s)), Image.LANCZOS)
nen.alpha_composite(lk, ((96 - lk.width) // 2, (96 - lk.height) // 2))
nen.save(M + 'o_khoa.png')

# icon khay 80x80
def icon(src, name, tam=True):
    im = Image.open((T if tam else 'assets/') + src + '.png').convert('RGBA')
    im.resize((80, 80), Image.LANCZOS).save(I + name + '.png')


icon('Den_tren', 'den', tam=False)
icon('Kyhieu_nguon_duongam_ngang', 'nguon_kh')
icon('Kyhieu_den_ngang', 'den_kh')
icon('Kyhieu_congtac_tat_ngang', 'congtac_kh')
icon('Ampeke_duongam_ngang', 'ampe')
icon('Kyhieu_ampeke_duongam_ngang', 'ampe_kh')
icon('Vonke_duongam_ngang', 'von')
icon('Kyhieu_vonke_duongam_ngang', 'von_kh')

# kí hiệu nguồn phủ 3 ô (96x288): + ở trên, hai chốt ra cạnh phải ở hàng 1 và hàng 3 (khớp chỗ hộp pin nối dây)
SS = 4
W, H = 96 * SS, 288 * SS
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
th = round(10.6 * SS)


def ln(a, b, w=th):
    d.line([(a[0] * SS, a[1] * SS), (b[0] * SS, b[1] * SS)], fill=GOLD, width=w, joint='curve')


ln((48, 48), (96, 48)); ln((48, 48), (48, 112))     # dây + : cạnh phải hàng 1 -> tấm dài
ln((48, 176), (48, 240)); ln((48, 240), (96, 240))  # dây − : tấm ngắn -> cạnh phải hàng 3
ln((14, 112), (82, 112), round(13 * SS))            # tấm dài (+)
ln((30, 176), (66, 176), round(13 * SS))            # tấm ngắn (−)
f = ImageFont.truetype('assets/fonts/Lexend.ttf', 26 * SS)
f.set_variation_by_name(b'Bold')
for ch, (cx, cy) in [('+', (20, 78)), ('−', (20, 210))]:
    bb = d.textbbox((0, 0), ch, font=f, anchor='ls')
    d.text((cx * SS - (bb[0] + bb[2]) / 2, cy * SS - (bb[1] + bb[3]) / 2), ch, font=f, fill=(255, 255, 255, 255), anchor='ls')
im.resize((96, 288), Image.LANCZOS).save(M + 'hoppin_kh.png')
print('ok', len(os.listdir(M)), len(os.listdir(I)))
