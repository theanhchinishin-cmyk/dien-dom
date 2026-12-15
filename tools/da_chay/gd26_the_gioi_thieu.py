# Đợt 26 (13/12, góp ý các nhóm "nên có tut cho từng vật phẩm mới"): thẻ giới thiệu đồ mới, hiện lúc vào màn có đồ đó lần đầu
# (kìm màn 3, công tắc màn 6, đèn LED màn 7, điốt màn 9). Cùng khuôn với thẻ kí hiệu (khung assets/kyhieu/the_congtac.png của các thẻ cũ),
# hình là hình của nhóm đang dùng trong game. Ra assets/kyhieu/gt_<đồ>.png.
# Chạy: python -I -X utf8 tools/gd26_the_gioi_thieu.py
from PIL import Image, ImageDraw, ImageFont

GOLD = (255, 197, 49, 255)
FP = 'assets/fonts/Lexend.ttf'
def font(sz, w=b'Bold'):
    f = ImageFont.truetype(FP, sz); f.set_variation_by_name(w); return f

def the(tieu_de, hinh, dong):
    t = Image.open('assets/kyhieu/the_congtac.png').convert('RGBA'); W, H = t.size
    d = ImageDraw.Draw(t); d.rectangle([20, 18, W - 20, H - 26], fill=t.getpixel((300, 175)))
    def ct(cx, cy, s, sz, col, w=b'Bold'):
        f = font(sz, w); bb = d.textbbox((0, 0), s, font=f); d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), s, font=f, fill=col)
    ct(W / 2, 42, tieu_de, 30, GOLD)
    im = Image.open(hinh).convert('RGBA'); im = im.crop(im.split()[3].getbbox())
    k = min(150 / im.width, 120 / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    t.alpha_composite(im, (round(W / 2 - im.width / 2), round(127 - im.height / 2)))
    d.line([(60, 196), (540, 196)], fill=(230, 230, 255, 255), width=2)
    for i, s in enumerate(dong): ct(W / 2, 228 + 34 * i, s, 21, (255, 255, 255, 255), b'Regular')
    return t

THE = {
    'gt_kim': ('Đồ mới: Kìm', 'assets/icon/go.png', ['Kéo kìm thả lên món đặt nhầm để gỡ về khay.', 'Gỡ xong thì lắp lại món đó cho đúng chỗ.']),
    'gt_congtac': ('Đồ mới: Công tắc', 'assets/manh/congtac_0_bat.png', ['Công tắc dùng để nối hoặc ngắt mạch điện.', 'Bấm vào công tắc để bật hoặc tắt đèn.']),
    'gt_led': ('Đồ mới: Đèn LED', 'assets/nhom_1811/led_1.png', ['Đèn LED chỉ sáng khi dòng điện đi đúng chiều.', 'Dòng điện phải đi vào đầu + của đèn LED.']),
    'gt_diot': ('Đồ mới: Điốt', 'assets/nhom_1111/diot_1.png', ['Điốt chỉ cho dòng điện đi qua một chiều.', 'Dòng điện vào đầu không có vạch, ra đầu có vạch.']),
}
for ten, (td, hinh, dong) in THE.items():
    the(td, hinh, dong).save('assets/kyhieu/%s.png' % ten)
    print('đã lưu assets/kyhieu/%s.png' % ten)
