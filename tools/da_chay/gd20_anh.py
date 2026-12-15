# Đợt 20: hình theo đồ họa nhóm gửi trên Drive 21/11 (chép vào assets/nhom_2111/, tên không dấu).
#  1. Đèn LED thật 4 hướng: từ 3 hình LED của nhóm (dọc cực + trên, dọc cực + dưới, ngang cực + trái), chỉ đặt vào ô vuông
#     cho dây ra đúng giữa cạnh rồi thu về 96×96; hướng 1 (cực + phải) là bản ngang lật trái phải. Ghi đè assets/nhom_1811/led_0..3, icon_led.
#  2. Kí hiệu điốt và LED vẽ theo hình tham khảo của nhóm (tam giác RỖNG chạm vạch; LED thêm hai mũi tên tỏa ra), nét vàng như các kí hiệu khác.
#     Hướng = phía dòng điện đi VÀO: 0 trên, 1 phải, 2 dưới, 3 trái. Ghi đè assets/o_tam/diot_kh_*, led_kh_*, icon_*_kh, the_diot, the_led.
#  3. Ô cấm màu xám (nhóm: "để màu xám, đồ trang trí rối mắt"): cùng khuôn ô khóa cũ, tô xám, bỏ ổ khóa -> assets/nhom_2111/o_cam.png.
#  4. Biểu cảm Đóm (buồn, hoảng, ngạc nhiên, bình thường): cắt sát nhân vật rồi thu về đúng cỡ assets/dom.png (485×435).
# Chạy (sau tools/gd19_anh.py nếu chạy lại cái đó): python -I -X utf8 tools/gd20_anh.py
from PIL import Image, ImageDraw, ImageFont

N = 'assets/nhom_2111/'
GOLD = (255, 197, 49, 255)
SS = 8
FP = 'assets/fonts/Lexend.ttf'
def font(sz, w=b'Bold'):
    f = ImageFont.truetype(FP, sz); f.set_variation_by_name(w); return f

# 1. LED thật
def vuong(im, cx, cy, canh):
    """Đặt im vào ô vuông cạnh 'canh' sao cho điểm (cx, cy) của im nằm giữa ô."""
    o = Image.new('RGBA', (canh, canh), (0, 0, 0, 0)); o.alpha_composite(im, (canh // 2 - cx, canh // 2 - cy)); return o.resize((96, 96), Image.LANCZOS)
tren = Image.open(N + 'led_doc_cong_tren.png').convert('RGBA')                     # dây ở x 28..70, cao 450
duoi = Image.open(N + 'led_doc_cong_duoi.png').convert('RGBA').crop((0, 7, 133, 459))  # bỏ 7 hàng trống ở đầu
ngang = Image.open(N + 'led_ngang_cong_trai.png').convert('RGBA')                  # dây ở y 158..200, rộng 452
LED = {0: vuong(tren, 49, 225, 452), 2: vuong(duoi, 49, 226, 452), 3: vuong(ngang, 226, 179, 452)}
LED[1] = LED[3].transpose(Image.FLIP_LEFT_RIGHT)
for h, im in LED.items(): im.save('assets/nhom_1811/led_%d.png' % h)
ic = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); ic.alpha_composite(LED[3].resize((80, 80), Image.LANCZOS)); ic.save('assets/nhom_1811/icon_led.png')

# 2. Kí hiệu điốt / LED (mũi tam giác chỉ sang trái = dòng điện vào từ bên phải, hướng 1)
def ki_hieu(S=96, led=False, day=10, net=5):
    im = Image.new('RGBA', (S * SS, S * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = S / 96 * SS; c = 50 * k if led else 48 * k
    xm, xb, nua = 32 * k, 64 * k, 17 * k
    d.rectangle([0, c - day / 2 * k, xm, c + day / 2 * k], fill=GOLD)                 # dây vào vạch
    d.rectangle([xb, c - day / 2 * k, S * SS, c + day / 2 * k], fill=GOLD)            # dây vào đáy tam giác
    d.line([(xb, c - nua), (xb, c + nua), (xm, c), (xb, c - nua)], fill=GOLD, width=int(net * k), joint='curve')   # tam giác rỗng
    d.rectangle([xm - 3 * k, c - nua - 2 * k, xm + 3 * k, c + nua + 2 * k], fill=GOLD)  # vạch chắn ở mũi
    if led:                                                                            # hai mũi tên tỏa ra phía trên
        for x0 in (44, 57):
            a, b = (x0 * k, c - nua - 3 * k), ((x0 - 10) * k, c - nua - 17 * k)
            d.line([a, b], fill=GOLD, width=int(3.5 * k))
            d.polygon([(b[0] - 2 * k, b[1] - 2 * k), (b[0] + 7 * k, b[1] + 1 * k), (b[0] + 1 * k, b[1] + 7 * k)], fill=GOLD)
    return im.resize((S, S), Image.LANCZOS)
for ten, led in (('diot', False), ('led', True)):
    h1 = ki_hieu(led=led)
    for h, im in {0: h1.rotate(90), 1: h1, 2: h1.rotate(-90), 3: h1.rotate(180)}.items():
        im.save('assets/o_tam/%s_kh_%d.png' % (ten, h))
    ki_hieu(80, led).transpose(Image.FLIP_LEFT_RIGHT).save('assets/o_tam/icon_%s_kh.png' % ten)

def the(tieu_de, that, kh, dong):
    t = Image.open('assets/kyhieu/the_congtac.png').convert('RGBA'); W, H = t.size
    d = ImageDraw.Draw(t); d.rectangle([20, 18, W - 20, H - 26], fill=t.getpixel((300, 175)))
    def ct(cx, cy, s, sz, col, w=b'Bold'):
        f = font(sz, w); bb = d.textbbox((0, 0), s, font=f); d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), s, font=f, fill=col)
    ct(W / 2, 42, tieu_de, 30, GOLD)
    t.alpha_composite(that.resize((150, 150), Image.LANCZOS), (75, 52)); t.alpha_composite(kh, (375, 52))
    d.polygon([(285, 108), (285, 146), (317, 127)], fill=(255, 255, 255, 255))
    ct(150, 178, 'Vật thật', 18, (190, 200, 255, 255), b'SemiBold'); ct(450, 178, 'Kí hiệu', 18, (190, 200, 255, 255), b'SemiBold')
    d.line([(60, 196), (540, 196)], fill=(230, 230, 255, 255), width=2)
    for i, s in enumerate(dong): ct(W / 2, 228 + 34 * i, s, 21, (255, 255, 255, 255), b'Regular')
    return t
the('Điốt trên bản vẽ', Image.open('assets/nhom_1111/diot_1.png').convert('RGBA'), ki_hieu(150),
    ['Tam giác chạm vào một vạch.', 'Mũi tam giác chỉ chiều dòng điện.']).save('assets/o_tam/the_diot.png')
the('Đèn LED trên bản vẽ', LED[3], ki_hieu(150, True).transpose(Image.FLIP_LEFT_RIGHT),
    ['Giống điốt, có thêm hai mũi tên tỏa ra.', 'Mũi tam giác chỉ chiều dòng điện.']).save('assets/o_tam/the_led.png')

# 3. Ô cấm xám: ô vuông bo góc trơn, cùng khung với ô khóa cũ (không có ổ khóa)
khoa = Image.open('assets/manh/o_khoa.png').convert('RGBA'); x0, y0, x1, y1 = khoa.split()[3].getbbox()
o = Image.new('RGBA', (96 * SS, 96 * SS), (0, 0, 0, 0))
ImageDraw.Draw(o).rounded_rectangle([x0 * SS, y0 * SS, (x1 - 1) * SS, (y1 - 1) * SS], radius=10 * SS, fill=(118, 118, 132, 255),
                                    outline=(150, 150, 165, 255), width=2 * SS)
o.resize((96, 96), Image.LANCZOS).save(N + 'o_cam.png')

# 4. Biểu cảm Đóm
for ten in ('buon', 'hoang', 'ngac', 'binhthuong'):
    im = Image.open(N + 'dom_%s.png' % ten).convert('RGBA')
    im.crop(im.getbbox()).resize((485, 435), Image.LANCZOS).save(N + 'dom_%s_485.png' % ten)
print('xong hình đợt 20')
