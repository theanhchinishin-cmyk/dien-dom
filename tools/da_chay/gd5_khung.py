# Đợt sửa 5: vẽ lại các khung (bảng thắng, thẻ kí hiệu, bảng kí hiệu, khung sổ tay, bóng thoại)
# theo đúng kiểu nút xanh của nhóm (Nut_goiy, Nut_chonman...): viền tím #775A9A dày, thân xanh #303E8C,
# gờ nổi xanh đậm ở đáy, vệt hồng mảnh dọc mép dưới. Không gradient tím mờ, không viền vàng mảnh, không quầng nhòe.
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 3
VIEN = (119, 90, 154)        # viền tím của nút gốc
THAN = (46, 58, 134)         # thân xanh
THAN_TOI = (36, 44, 112)     # nửa dưới thân
GO = (34, 70, 140)           # gờ nổi đáy
GO_TOI = (24, 48, 104)
HONG = (232, 176, 196)       # vệt hồng mảnh mép dưới
F = 'assets/fonts/Lexend.ttf'
FG = 'assets/fonts/Font_Grian_sua.otf'
TRANG = (255, 255, 255, 255)
KEM = (236, 234, 247, 255)
VANG = (255, 197, 49, 255)    # vàng dây điện #FFC531


def font(f, s): return ImageFont.truetype(f, s * S)


def khung(w, h, r=26, vien=7, go=8):
    """Khung giống nút xanh của nhóm, cỡ w×h (px thật)."""
    W, H, R, V, G = w * S, h * S, r * S, vien * S, go * S
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # gờ nổi phía dưới
    d.rounded_rectangle((0, G, W - 1, H - 1), R, fill=GO_TOI)
    d.rounded_rectangle((0, G // 2, W - 1, H - 1 - G // 2), R, fill=GO)
    # viền tím
    d.rounded_rectangle((0, 0, W - 1, H - 1 - G), R, fill=VIEN)
    # thân xanh: chuyển màu dọc từ THAN (trên) xuống THAN_TOI (dưới), như mặt nút gốc
    inner = (V, V, W - 1 - V, H - 1 - G - V)
    grad = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(grad)
    for y in range(inner[1], inner[3] + 1):
        t = min(1, (y - inner[1]) / max(1, (inner[3] - inner[1])) * 1.4)
        gd.line((0, y, W, y), fill=tuple(int(THAN[i] + (THAN_TOI[i] - THAN[i]) * t) for i in range(3)) + (255,))
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(inner, R - V, fill=255)
    im.paste(grad, (0, 0), m)
    # vệt hồng mảnh chạy dọc mép dưới của viền (giống nút gốc)
    d.line((R, H - G - V // 2, W - R, H - G - V // 2), fill=HONG, width=max(S, V // 4))
    return im


def chu(d, xy, s, f, sz, fill, anchor='la'):
    d.text((xy[0] * S, xy[1] * S), s, font=font(f, sz), fill=fill, anchor=anchor)


def dai(d, s, f, sz):
    return d.textlength(s, font=font(f, sz)) / S


def luu(im, p):
    im.resize((im.width // S, im.height // S), Image.LANCZOS).save(p)
    print(p, im.width // S, im.height // S)


def anh(path, w, h, xoay=0):
    a = Image.open(path).convert('RGBA')
    if xoay: a = a.rotate(xoay, expand=True)
    a = a.crop(a.getbbox()); a.thumbnail((w * S, h * S), Image.LANCZOS)
    if a.width < w * S and a.height < h * S:
        k = min(w * S / a.width, h * S / a.height); a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
    return a


def o_hinh(im, x, y, w, h):
    """Ô nền tối trong khung để đặt hình (không viền)."""
    ImageDraw.Draw(im).rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), 16 * S, fill=(22, 28, 74, 255))


# ---------- Bảng thắng 560×400 (chữ, sao, nút do event đặt lên) ----------
luu(khung(560, 360), 'assets/ui/Bang_thang.png')

# ---------- Khung sổ tay 1120×560 ----------
luu(khung(1120, 560, r=30, vien=8, go=10), 'assets/ui/Khung_sotay.png')

# ---------- Bóng thoại: giấy kem ấm (bớt chói hơn trắng tím), viền tím dày như nút, đuôi chỉ lên Đóm ----------
KEM_AM = (255, 246, 222)
w, h = 380, 132
W, H = w * S, h * S
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 14 * S, W - 1, H - 1), 20 * S, fill=VIEN)
d.polygon([(56 * S, 16 * S), (74 * S, 0), (92 * S, 16 * S)], fill=VIEN)
d.rounded_rectangle((5 * S, 19 * S, W - 1 - 5 * S, H - 1 - 5 * S), 15 * S, fill=KEM_AM)
d.polygon([(63 * S, 20 * S), (74 * S, 8 * S), (85 * S, 20 * S)], fill=KEM_AM)
luu(im, 'assets/ui/Bong_thoai.png')

# ---------- Thẻ "trên bản vẽ" (thẻ kí hiệu mới) 600×300 ----------
A = 'assets/'
THE = {
    'nguon': (anh(A + 'Hoppin_3ngan.png', 190, 84, 90), 'manh/nguon_kh_1.png', 'Nguồn điện', ['Hai vạch song song:', 'vạch dài là cực +, vạch ngắn là cực −.']),
    'den': (anh(A + 'manh/den_1.png', 190, 84), 'manh/den_kh_1.png', 'Bóng đèn', ['Vòng tròn có dấu chéo bên trong.']),
    'congtac': (anh(A + 'manh/congtac_0_tat.png', 190, 84), 'manh/congtac_kh_0_tat.png', 'Công tắc', ['Thanh gạch hở ra: công tắc mở, đèn tắt.', 'Thanh nằm sát: công tắc đóng, đèn sáng.']),
    'ampe': (anh(A + 'manh/ampe_1.png', 190, 84), 'manh/ampe_kh_1.png', 'Ampe kế', ['Vòng tròn có chữ A.', 'Mắc nối tiếp trên đường dây chính.']),
    'von': (anh(A + 'manh/von_1.png', 190, 84), 'manh/von_kh_1.png', 'Vôn kế', ['Vòng tròn có chữ V.', 'Mắc song song với bóng đèn.']),
}
for k, (a, kh, ten, mo) in THE.items():
    w, h = 600, 350
    im = khung(w, h); d = ImageDraw.Draw(im)
    t = ten + ' trên bản vẽ'
    chu(d, (w / 2, 22), t, FG, 30, VANG, 'mt')
    b = anh(A + kh, 190, 84)
    for img, cx, cap in [(a, 155, 'Vật thật'), (b, 445, 'Kí hiệu')]:
        im.alpha_composite(img, (int(cx * S - img.width / 2), int(122 * S - img.height / 2)))
        chu(d, (cx, 184), cap, FG, 16, (200, 206, 245, 255), 'mb')
    d.line((60 * S, 196 * S, (w - 60) * S, 196 * S), fill=(255, 193, 58, 100), width=2 * S)
    # mũi tên kiểu dây điện vàng
    d.polygon([(286 * S, 108 * S), (318 * S, 130 * S), (286 * S, 152 * S)], fill=TRANG)
    y = 206
    for line in mo:
        chu(d, (w / 2, y), line, F, 19, TRANG, 'mt'); y += 28
    luu(im, 'assets/kyhieu/the_' + k + '.png')

# ---------- Bảng kí hiệu đã học (n dòng) ----------
THU_TU = [('Nguồn điện', anh(A + 'Hoppin_3ngan.png', 120, 40, 90), 'manh/nguon_kh_1.png'),
          ('Bóng đèn', anh(A + 'manh/den_1.png', 120, 40), 'manh/den_kh_1.png'),
          ('Công tắc', anh(A + 'manh/congtac_0_tat.png', 120, 40), 'manh/congtac_kh_0_tat.png'),
          ('Ampe kế', anh(A + 'manh/ampe_1.png', 120, 40), 'manh/ampe_kh_1.png'),
          ('Vôn kế', anh(A + 'manh/von_1.png', 120, 40), 'manh/von_kh_1.png')]
for n in range(1, 6):
    w, h = 600, 140 + 58 * n
    im = khung(w, h); d = ImageDraw.Draw(im)
    chu(d, (w / 2, 20), 'Các kí hiệu đã học', FG, 28, VANG, 'mt')
    for i, (ten, a, kh) in enumerate(THU_TU[:n]):
        y = 66 + i * 58
        if i: d.line((40 * S, (y - 4) * S, (w - 40) * S, (y - 4) * S), fill=(255, 193, 58, 90), width=2 * S)
        chu(d, (44, y + 25), ten, FG, 20, TRANG, 'lm')
        im.alpha_composite(a, (int(290 * S - a.width / 2), int((y + 25) * S - a.height / 2)))
        d.polygon([(380 * S, (y + 13) * S), (400 * S, (y + 25) * S), (380 * S, (y + 37) * S)], fill=TRANG)
        b = anh(A + kh, 120, 40)
        im.alpha_composite(b, (int(480 * S - b.width / 2), int((y + 25) * S - b.height / 2)))
    luu(im, 'assets/kyhieu/bang_kihieu_' + str(n) + '.png')

# ---------- Bản đồ: thẻ chặng, bảng thông tin, huy hiệu, ô sao (cùng kiểu khung nút xanh) ----------
B = 'assets/bando/'
luu(khung(210, 96, r=18, vien=5, go=6), B + 'bd_the_mo.png')
im = khung(210, 96, r=18, vien=5, go=6)
d = ImageDraw.Draw(im)  # chặng đang chơi: viền cam như nút KIỂM TRA
d.rounded_rectangle((0, 0, im.width - 1, im.height - 1 - 6 * S), 18 * S, outline=(242, 120, 60), width=5 * S)
luu(im, B + 'bd_the_hientai.png')
im = khung(210, 96, r=18, vien=5, go=6)
im.putalpha(im.getchannel('A').point(lambda a: a * 0.55))
luu(im, B + 'bd_the_khoa.png')
luu(khung(320, 132, r=20, vien=6, go=7), B + 'bd_panel.png')
luu(khung(157, 46, r=14, vien=5, go=5), B + 'bd_huyhieu.png')
im = khung(130, 44, r=14, vien=5, go=5)
sao = Image.open('assets/Sao_sang.png').convert('RGBA'); sao.thumbnail((26 * S, 26 * S), Image.LANCZOS)
im.alpha_composite(sao, (12 * S, int((44 - 5) * S / 2 - sao.height / 2)))
luu(im, B + 'bd_o_sao.png')

# ---------- Nền tối phủ dưới bảng thắng / thẻ (đậm hơn để chữ phía sau không đọc được) ----------
Image.new('RGBA', (64, 64), (11, 13, 36, 205)).save('assets/ui/Man_toi.png')

# ---------- Sổ tay: tab chặng (thường / đang chọn) và ô mục ----------
luu(khung(250, 50, r=16, vien=5, go=6), 'assets/ui/Tab_sotay.png')
im = khung(250, 50, r=16, vien=5, go=6)
ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1 - 6 * S), 16 * S, outline=(242, 120, 60), width=5 * S)
luu(im, 'assets/ui/Tab_sotay_chon.png')
im = Image.new('RGBA', (500 * S, 152 * S), (0, 0, 0, 0))
ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 16 * S, fill=(22, 28, 74, 255))
luu(im, 'assets/ui/O_muc_sotay.png')

# ---------- Ô gợi ý / ô lỗi trên bảng mạch: bo góc như ô "có sẵn", màu lấy từ nút nhóm ----------
def o_vien(path, vien, nen, day=4):
    im = Image.new('RGBA', (96 * S, 96 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3 * S, 3 * S, 92 * S, 92 * S), 12 * S, fill=nen, outline=vien, width=day * S)
    luu(im, path)
o_vien('assets/ui/Vien_goiy.png', (255, 193, 58, 255), (255, 193, 58, 40))   # vàng dây điện, nền trong
o_vien('assets/ui/Vien_loi.png', (232, 64, 42, 255), (232, 64, 42, 36), 5)    # đỏ cam của nút KIỂM TRA
