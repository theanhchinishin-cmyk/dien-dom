# Đợt 19: hình cho bộ 15 màn mới.
#  1. Kí hiệu điốt (nhóm cho phép Claude tự vẽ theo sách giáo khoa): tam giác chạm vào một vạch, mũi tam giác chỉ chiều dòng điện.
#     Cùng kiểu nét với các kí hiệu có sẵn (vàng #FFC531, dây dày 10 px ở giữa ô 96 px). Ghi đè ô tạm trong assets/o_tam/:
#     diot_kh_0..3 (96×96; hướng = phía dòng điện đi VÀO: 0 trên, 1 phải, 2 dưới, 3 trái), icon_diot_kh (80×80), the_diot (600×350).
#  2. Đèn LED 4 hướng: chỉ xoay hình LED cũ của nhóm (led_1 = cực + bên phải), không vẽ mới -> assets/nhom_1811/led_0..3.png,
#     ô khay icon_led.png (thu nhỏ). Hướng LED = phía dòng điện đi vào (cực +).
#  3. Kí hiệu đèn LED: CHƯA CÓ, làm ô tạm (khung nét đứt đỏ có chữ) để nhóm vẽ: assets/o_tam/led_kh_0..3, icon_led_kh, the_led.
# Chạy: python -I -X utf8 tools/gd19_anh.py
import os
from PIL import Image, ImageDraw, ImageFont

GOLD = (255, 197, 49, 255)
SS = 8                                           # vẽ to gấp 8 rồi thu nhỏ cho mịn
FP = 'assets/fonts/Lexend.ttf'
os.makedirs('assets/nhom_1811', exist_ok=True)

def font(sz, w=b'Bold'):
    f = ImageFont.truetype(FP, sz); f.set_variation_by_name(w); return f

def diot_ngang(S=96, day=10, trai=True):
    """Kí hiệu điốt nằm ngang trong ô S×S, mũi tam giác chỉ sang trái (dòng điện đi vào từ bên phải)."""
    im = Image.new('RGBA', (S * SS, S * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = S / 96 * SS
    c = 48 * k
    xm, xb, nua = 30 * k, 64 * k, 22 * k          # mũi tam giác, đáy tam giác, nửa chiều cao
    d.rectangle([0, c - day / 2 * k, S * SS, c + day / 2 * k], fill=GOLD)                    # dây đi xuyên qua
    d.polygon([(xm, c), (xb, c - nua), (xb, c + nua)], fill=GOLD)                             # tam giác đặc
    d.rectangle([xm - 8 * k, c - nua, xm, c + nua], fill=GOLD)                                # vạch chắn ở mũi
    im = im.resize((S, S), Image.LANCZOS)
    return im if trai else im.transpose(Image.FLIP_LEFT_RIGHT)

# 1. kí hiệu điốt trên bảng: hướng 1 (vào từ phải) = mũi chỉ trái
h1 = diot_ngang()
for h, im in {0: h1.rotate(90), 1: h1, 2: h1.rotate(-90), 3: h1.rotate(180)}.items():
    im.save('assets/o_tam/diot_kh_%d.png' % h)
icon = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); icon.alpha_composite(diot_ngang(80).transpose(Image.FLIP_LEFT_RIGHT))
icon.save('assets/o_tam/icon_diot_kh.png')

# Thẻ "Điốt trên bản vẽ": dựng trên khung thẻ công tắc có sẵn (cùng bộ thẻ), xoá phần ruột rồi đặt hình thật -> kí hiệu.
the = Image.open('assets/kyhieu/the_congtac.png').convert('RGBA')
W, H = the.size
nen = the.getpixel((300, 175))
d = ImageDraw.Draw(the)
d.rectangle([20, 18, W - 20, H - 26], fill=nen)
def ctext(cx, cy, s, sz, col, w=b'Bold'):
    f = font(sz, w); bb = d.textbbox((0, 0), s, font=f); d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), s, font=f, fill=col)
mau_tieu_de = (255, 197, 49, 255)
ctext(W / 2, 42, 'Điốt trên bản vẽ', 30, mau_tieu_de)
that = Image.open('assets/nhom_1111/diot_1.png').convert('RGBA').resize((150, 150), Image.LANCZOS)
the.alpha_composite(that, (75, 52))
kh = diot_ngang(150, day=10)          # mũi chỉ trái, khớp hình thật diot_1 (vạch bên trái = đầu dòng điện đi ra)
the.alpha_composite(kh, (375, 52))
d.polygon([(285, 108), (285, 146), (317, 127)], fill=(255, 255, 255, 255))
ctext(150, 178, 'Vật thật', 18, (190, 200, 255, 255), b'SemiBold'); ctext(450, 178, 'Kí hiệu', 18, (190, 200, 255, 255), b'SemiBold')
d.line([(60, 196), (540, 196)], fill=(230, 230, 255, 255), width=2)
ctext(W / 2, 228, 'Tam giác chạm vào một vạch.', 21, (255, 255, 255, 255), b'Regular')
ctext(W / 2, 262, 'Mũi tam giác chỉ chiều dòng điện.', 21, (255, 255, 255, 255), b'Regular')
the.save('assets/o_tam/the_diot.png')

# 2. LED 4 hướng từ hình của nhóm (led_1.png: cực + bên phải)
goc = Image.open('assets/manh/led_1.png').convert('RGBA')
for h, im in {0: goc.rotate(90), 1: goc, 2: goc.rotate(-90), 3: goc.transpose(Image.FLIP_LEFT_RIGHT)}.items():
    im.save('assets/nhom_1811/led_%d.png' % h)
goc.resize((80, 80), Image.LANCZOS).save('assets/nhom_1811/icon_led.png')

# 3. ô tạm cho kí hiệu LED (nhóm vẽ rồi chép đè đúng tên)
def o_tam(w, h, chu, ten):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rectangle([2, 2, w - 3, h - 3], fill=(245, 245, 250, 235))
    for x in range(2, w - 3, 10):
        dd.line([(x, 2), (min(x + 5, w - 3), 2)], fill=(220, 40, 40, 255), width=3); dd.line([(x, h - 3), (min(x + 5, w - 3), h - 3)], fill=(220, 40, 40, 255), width=3)
    for y in range(2, h - 3, 10):
        dd.line([(2, y), (2, min(y + 5, h - 3))], fill=(220, 40, 40, 255), width=3); dd.line([(w - 3, y), (w - 3, min(y + 5, h - 3))], fill=(220, 40, 40, 255), width=3)
    f = font(max(11, min(w, h) // 6)); bb = dd.multiline_textbbox((0, 0), chu, font=f, align='center')
    dd.multiline_text(((w - bb[2]) / 2, (h - bb[3]) / 2), chu, font=f, fill=(60, 60, 60, 255), align='center')
    im.save('assets/o_tam/' + ten + '.png')
for h in range(4):
    o_tam(96, 96, 'LED\nKH %d' % h, 'led_kh_%d' % h)
o_tam(80, 80, 'LED\nKH', 'icon_led_kh')
o_tam(600, 350, 'Thẻ "Đèn LED trên bản vẽ"\n(nhóm vẽ)', 'the_led')
print('xong hình đợt 19')
