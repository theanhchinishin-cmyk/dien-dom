# (Đợt sửa 5: thẻ kí hiệu, bảng kí hiệu và nút được vẽ lại ở gd5_khung.py / gd5_nut.py; chạy hai file đó SAU file này.)
# Tạo ảnh cho đợt sửa 4: nền ô cố định / ô đi được, chú thích, thẻ "Vật thật → Kí hiệu".
from PIL import Image, ImageDraw, ImageFont
import os
A = 'assets/'
O = A + 'kyhieu/'
os.makedirs(O, exist_ok=True)
F = A + 'fonts/Lexend.ttf'
FG = A + 'fonts/Font_Grian.otf'
VANG = (245, 184, 61, 255)
TRANG = (238, 234, 247, 255)

def font(f, s): return ImageFont.truetype(f, s)

# 1. Nền ô cố định: ô tối, viền xám đặc, ổ khóa nhỏ ở góc trên phải.
im = Image.new('RGBA', (96, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((3, 3, 92, 92), 10, fill=(14, 16, 38, 200), outline=(123, 111, 184, 230), width=2)
khoa = Image.open(A + 'OKhoa.png').convert('RGBA')
bb = khoa.getbbox(); khoa = khoa.crop(bb); khoa.thumbnail((20, 22), Image.LANCZOS)
im.alpha_composite(khoa, (96 - 7 - khoa.width, 7))
im.save(O + 'nen_codinh.png')

# 2. Nền ô đi được: viền xanh lá nét đứt.
im = Image.new('RGBA', (96, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((3, 3, 92, 92), 10, fill=(60, 200, 140, 40))
XANH = (90, 225, 160, 255)
for a in range(8, 88, 12):
    for (x1, y1, x2, y2) in [(a, 3, a + 7, 3), (a, 92, a + 7, 92), (3, a, 3, a + 7), (92, a, 92, a + 7)]:
        d.line((x1, y1, x2, y2), fill=XANH, width=3)
im.save(O + 'nen_didong.png')

# 3. Chú thích nhỏ đặt ngay dưới bảng mạch (cao 26px): loại ô và cách xoay, chữ Grian của nhóm.
FGR = A + 'fonts/Font_Grian_sua.otf'
im = Image.new('RGBA', (780, 26), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
cd = Image.open(O + 'nen_codinh.png').resize((20, 20)); dd = Image.open(O + 'nen_didong.png').resize((20, 20))
nd = Image.open(A + 'ui/O_netdut.png').convert('RGBA').resize((20, 20))
f = font(FGR, 15)
im.alpha_composite(cd, (0, 3)); d.text((25, 3), 'Có sẵn', font=f, fill=TRANG)
im.alpha_composite(nd, (95, 3)); d.text((120, 3), 'Chỗ cần lắp', font=f, fill=TRANG)
im.alpha_composite(dd, (232, 3)); d.text((257, 3), 'Ô đã lắp', font=f, fill=TRANG)
t = 'Chạm vật: xoay  |  Công tắc: chạm để bật/tắt, chuột phải để xoay'
d.text((780 - d.textlength(t, font=f), 3), t, font=f, fill=(255, 197, 49, 255))
im.save(O + 'chu_thich.png')

# 4. Thẻ "Vật thật → Kí hiệu" hiện khi một vật biến thành kí hiệu (600 × 340).
def doc(path, w, h, xoay=0):
    a = Image.open(A + path).convert('RGBA')
    if xoay: a = a.rotate(xoay, expand=True)
    a = a.crop(a.getbbox()); a.thumbnail((w, h)); return a
CAP = {
    'nguon': (doc('Hoppin_3ngan.png', 190, 90, 90), 'manh/nguon_kh_1.png', 'Nguồn điện', ['Hai vạch song song.', 'Vạch dài là cực +, vạch ngắn là cực −.']),
    'den': (doc('manh/den_1.png', 190, 90), 'manh/den_kh_1.png', 'Bóng đèn', ['Vòng tròn có dấu chéo bên trong.']),
    'congtac': (doc('manh/congtac_0_tat.png', 190, 90), 'manh/congtac_kh_0_tat.png', 'Công tắc', ['Thanh gạch: hở ra là mở (đèn tắt),', 'nằm sát là đóng (đèn sáng).']),
    'ampe': (doc('manh/ampe_1.png', 190, 90), 'manh/ampe_kh_1.png', 'Ampe kế', ['Vòng tròn có chữ A.', 'Mắc nối tiếp trên đường dây chính.']),
    'von': (doc('manh/von_1.png', 190, 90), 'manh/von_kh_1.png', 'Vôn kế', ['Vòng tròn có chữ V.', 'Mắc song song với bóng đèn.']),
}
for k, (a, kh, ten, mo) in CAP.items():
    W, H = 600, 340
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 22, fill=(30, 32, 72, 250), outline=VANG, width=3)
    t = 'Kí hiệu mới: ' + ten
    tw = d.textlength(t, font=font(FG, 28)); d.text((W / 2 - tw / 2, 16), t, font=font(FG, 28), fill=VANG)
    b = doc(kh, 190, 90)
    for img, cx, cap in [(a, 150, 'Vật thật'), (b, 450, 'Trên sơ đồ mạch điện')]:
        d.rounded_rectangle((cx - 115, 62, cx + 115, 182), 14, fill=(46, 48, 92, 255))
        im.alpha_composite(img, (cx - img.width // 2, 112 - img.height // 2))
        tw = d.textlength(cap, font=font(F, 14)); d.text((cx - tw / 2, 158), cap, font=font(F, 14), fill=(200, 200, 225, 255))
    d.polygon([(272, 112), (305, 112), (305, 100), (330, 122), (305, 144), (305, 132), (272, 132)], fill=VANG)
    y = 196
    for line in mo:
        tw = d.textlength(line, font=font(F, 18)); d.text((W / 2 - tw / 2, y), line, font=font(F, 18), fill=TRANG); y += 26
    ghi = 'Sơ đồ dùng kí hiệu để ai cũng vẽ và đọc mạch giống nhau.'
    tw = d.textlength(ghi, font=font(F, 13)); d.text((W / 2 - tw / 2, 252), ghi, font=font(F, 13), fill=(170, 170, 200, 255))
    im.save(O + 'the_' + k + '.png')

# 5. Nút "Đã hiểu" cùng kiểu nút Kiểm tra.
im = Image.new('RGBA', (170, 48), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 4, 169, 47), 12, fill=(184, 64, 30, 255))
d.rounded_rectangle((0, 0, 169, 42), 12, fill=(236, 92, 48, 255), outline=(255, 190, 120, 255), width=2)
t = 'ĐÃ HIỂU'; tw = d.textlength(t, font=font(FG, 22)); d.text((85 - tw / 2, 7), t, font=font(FG, 22), fill=(255, 255, 255, 255))
im.save(O + 'nut_dahieu.png')
print('ok')

# 6. Bảng kí hiệu để ôn lại (nút "Kí hiệu" trong màn). Bản n chỉ có n kí hiệu đã học.
THU_TU = [('nguon', 'Hoppin_3ngan.png', 'manh/nguon_kh_1.png', 'Nguồn điện'), ('den', 'manh/den_1.png', 'manh/den_kh_1.png', 'Bóng đèn'),
          ('congtac', 'manh/congtac_0_tat.png', 'manh/congtac_kh_0_tat.png', 'Công tắc'), ('ampe', 'manh/ampe_1.png', 'manh/ampe_kh_1.png', 'Ampe kế'),
          ('von', 'manh/von_1.png', 'manh/von_kh_1.png', 'Vôn kế')]
for n in range(1, 6):
    W, H = 600, 100 + 60 * n
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 22, fill=(30, 32, 72, 250), outline=VANG, width=3)
    t = 'Bảng kí hiệu đã học'; tw = d.textlength(t, font=font(FG, 26)); d.text((W / 2 - tw / 2, 14), t, font=font(FG, 26), fill=VANG)
    for c, x in [('Tên', 40), ('Vật thật', 230), ('Kí hiệu', 440)]:
        d.text((x, 56), c, font=font(F, 14), fill=(170, 170, 200, 255))
    for i, (k, that, kh, ten) in enumerate(THU_TU[:n]):
        y = 80 + i * 60
        d.rounded_rectangle((20, y, W - 20, y + 54), 10, fill=(46, 48, 92, 255))
        d.text((40, y + 15), ten, font=font(F, 18), fill=TRANG)
        a = doc(that, 130, 44, 90 if k == 'nguon' else 0); b = doc(kh, 130, 44)
        im.alpha_composite(a, (265 - a.width // 2, y + 27 - a.height // 2))
        d.polygon([(355, y + 22), (380, y + 22), (380, y + 15), (395, y + 27), (380, y + 39), (380, y + 32), (355, y + 32)], fill=VANG)
        im.alpha_composite(b, (475 - b.width // 2, y + 27 - b.height // 2))
    im.save(O + 'bang_kihieu_' + str(n) + '.png')

# 7. Nút "Kí hiệu" nhỏ, cùng kiểu nút Gợi ý (xanh tím).
im = Image.new('RGBA', (130, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 3, 129, 39), 11, fill=(40, 44, 110, 255))
d.rounded_rectangle((0, 0, 129, 35), 11, fill=(70, 78, 170, 255), outline=(150, 160, 255, 255), width=2)
t = 'KÍ HIỆU'; tw = d.textlength(t, font=font(FG, 19)); d.text((65 - tw / 2, 6), t, font=font(FG, 19), fill=(255, 255, 255, 255))
im.save(O + 'nut_kihieu.png')
print('ok2')
