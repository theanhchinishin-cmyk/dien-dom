# Sinh ảnh tạm 642x642 nền trong suốt cho kí hiệu, đồng hồ đo và ô khóa. Nhóm vẽ lại thì ghi đè đúng tên file trong assets/tam/.
# Nét dây đo từ Daydien_2_traiphai.png: dày 71px, màu #FFC531 (255,197,49), hai đầu chạm cạnh trái/phải ở y=321 (giữa ô).
import math, os
from PIL import Image, ImageDraw, ImageFont

S = 642
C = S // 2
W = 71
GOLD = (255, 197, 49, 255)
OUT = 'assets/tam/'
os.makedirs(OUT, exist_ok=True)
FP = 'assets/fonts/Lexend.ttf'
SS = 2  # vẽ gấp đôi rồi thu nhỏ để mịn cạnh


def font(sz, w=b'Bold'):
    f = ImageFont.truetype(FP, sz * SS)
    f.set_variation_by_name(w)
    return f


def canvas():
    im = Image.new('RGBA', (S * SS, S * SS), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def save(im, name):
    im.resize((S, S), Image.LANCZOS).save(OUT + name + '.png')


def rot(im, direction):
    """direction: 'ngang' (gốc) -> 'doc' xoay 90° ngược chiều kim đồng hồ; chữ được vẽ riêng lại nên không dùng cho vật có chữ."""
    return im.rotate(90, expand=False)


def line(d, a, b, w=W, col=GOLD):
    d.line([(a[0] * SS, a[1] * SS), (b[0] * SS, b[1] * SS)], fill=col, width=w * SS)


def text_c(d, xy, s, size, col=(255, 255, 255, 255), w=b'Bold'):
    f = font(size, w)
    bb = d.textbbox((0, 0), s, font=f, anchor='ls')
    d.text((xy[0] * SS - (bb[0] + bb[2]) / 2, xy[1] * SS - (bb[1] + bb[3]) / 2 + (bb[1] + bb[3]) / 2 + 0), s, font=f, fill=col, anchor='ls')


def ctext(d, cx, cy, s, size, col=(255, 255, 255, 255), w=b'Bold'):
    f = font(size, w)
    bb = d.textbbox((0, 0), s, font=f, anchor='ls')
    d.text((cx * SS - (bb[0] + bb[2]) / 2, cy * SS - (bb[1] + bb[3]) / 2), s, font=f, fill=col, anchor='ls')


def circle(d, cx, cy, r, w, col=GOLD, fill=None):
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], outline=col, width=w * SS, fill=fill)


# ---------- thanh dây ngang xuất phát từ hai cạnh; dùng ở mọi kí hiệu
def wire_h(d, x0, x1):
    if x0 > 0:
        line(d, (0, C), (x0, C))
    if x1 < S:
        line(d, (x1, C), (S, C))


# ---------- kí hiệu không cực
def den_kh(vertical):
    im, d = canvas()
    r = 150
    wire_h(d, C - r, C + r)
    circle(d, C, C, r, 34)
    k = r * 0.707
    line(d, (C - k, C - k), (C + k, C + k), 34)
    line(d, (C - k, C + k), (C + k, C - k), 34)
    if vertical:
        im = im.rotate(90)
    return im


def congtac_kh(is_open, vertical):
    # Hai chấm tiếp điểm to (rõ hơn dây), thanh gạt dày gần bằng dây: mở thì chéo lên, đóng thì nằm sát nối hai chấm.
    im, d = canvas()
    a, b = C - 130, C + 130
    wire_h(d, a, b)
    r = 44
    if is_open:
        line(d, (a, C), (b - 30, C - 150), 56)
    else:
        line(d, (a, C), (b, C), 56)
    for x in (a, b):
        d.ellipse([(x - r) * SS, (C - r) * SS, (x + r) * SS, (C + r) * SS], fill=GOLD)
    if vertical:
        im = im.rotate(90)
    return im

# ---------- kí hiệu có cực (+ bên trái mặc định = "ngang_tr" ; cho 4 hướng)
def pos_neg_marks(d, plus_xy, neg_xy, size=78):
    ctext(d, plus_xy[0], plus_xy[1], '+', size, (255, 255, 255, 255))
    ctext(d, neg_xy[0], neg_xy[1], '−', size, (255, 255, 255, 255))


def with_pole(builder, name):
    """Sinh 4 hướng: duongam_ngang (+ trái), amduong_ngang (+ phải), duongam_doc (+ trên), amduong_doc (+ dưới).
    Chữ +, −, A, V luôn đứng thẳng nên được vẽ sau khi xoay nền."""
    res = builder()
    base, marks = res[0], res[1]
    letter = res[2] if len(res) > 2 else None
    imgs = {'duongam_ngang': (base.copy(), 'left'), 'amduong_ngang': (base.transpose(Image.FLIP_LEFT_RIGHT), 'right'),
            'duongam_doc': (base.rotate(-90), 'up'), 'amduong_doc': (base.rotate(90), 'down')}
    for suffix, (img, key) in imgs.items():
        d = ImageDraw.Draw(img)
        for (xy, ch) in marks[key]:
            ctext(d, xy[0], xy[1], ch, 78, (255, 255, 255, 255))
        if letter:
            ctext(d, C, C, letter, 130, (255, 255, 255, 255))
        save(img, f'{name}_{suffix}')


def nguon_kh():
    im, d = canvas()
    # hai vạch song song: vạch dài là +, vạch ngắn là −. Chốt + bên trái.
    xp, xn = C - 38, C + 38
    wire_h(d, xp, xn)
    line(d, (xp, C - 170), (xp, C + 170), 40)       # vạch dài (+)
    line(d, (xn, C - 95), (xn, C + 95), 40)         # vạch ngắn (−)
    marks = {'left': [((xp - 70, C - 150), '+'), ((xn + 70, C - 150), '−')],
             'right': [((C * 2 - (xp - 70), C - 150), '+'), ((C * 2 - (xn + 70), C - 150), '−')],
             'up': [((C - 150, C * 2 - (xp - 70)) if False else (C - 150, xp - 70), '+'), ((C - 150, xn + 70), '−')],
             'down': [((C - 150, C * 2 - (xp - 70)), '+'), ((C - 150, C * 2 - (xn + 70)), '−')]}
    return im, marks


def dong_ho_kh(letter):
    def b():
        im, d = canvas()
        r = 160
        wire_h(d, C - r, C + r)
        circle(d, C, C, r, 34)
        # chốt + bên trái, − bên phải; nhãn nằm phía trên dây, sát vòng tròn
        marks = {'left': [((C - r - 40, C - 62), '+'), ((C + r + 40, C - 62), '−')],
                 'right': [((C + r + 40, C - 62), '+'), ((C - r - 40, C - 62), '−')],
                 'up': [((C - 62, C - r - 40), '+'), ((C - 62, C + r + 40), '−')],
                 'down': [((C - 62, C + r + 40), '+'), ((C - 62, C - r - 40), '−')]}
        return im, marks, letter
    return b


def dong_ho_thuc(letter):
    """Ampe kế / vôn kế thật: hộp xám bo góc, mặt đồng hồ trắng có kim, chữ, hai chốt ⊕ đỏ và ⊖ xanh ở hai đầu.
    Phần xoay được (hộp, dây, chốt) vẽ ở đây; mặt đồng hồ (cung chia vạch, kim, chữ) vẽ sau xoay để luôn đứng thẳng."""
    def b():
        im, d = canvas()
        line(d, (0, C), (S, C))
        x0, y0, x1, y1 = 140, 190, 502, 452
        d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], 46 * SS, fill=(120, 124, 138, 255), outline=(70, 74, 88, 255), width=8 * SS)
        d.rounded_rectangle([(x0 + 18) * SS, (y0 + 18) * SS, (x1 - 18) * SS, (y1 - 18) * SS], 36 * SS, fill=(172, 176, 188, 255))
        d.rounded_rectangle([190 * SS, 220 * SS, 452 * SS, 422 * SS], 22 * SS, fill=(250, 250, 250, 255), outline=(60, 62, 72, 255), width=6 * SS)
        for (px, col) in [(x0 - 4, (210, 50, 50, 255)), (x1 + 4, (50, 90, 200, 255))]:
            d.ellipse([(px - 36) * SS, (C - 36) * SS, (px + 36) * SS, (C + 36) * SS], fill=col, outline=(255, 255, 255, 255), width=5 * SS)
        marks = {'left': [((x0 - 4, C), '+'), ((x1 + 4, C), '−')], 'right': [((x1 + 4, C), '+'), ((x0 - 4, C), '−')],
                 'up': [((C, x0 - 4), '+'), ((C, x1 + 4), '−')], 'down': [((C, x1 + 4), '+'), ((C, x0 - 4), '−')]}
        return im, marks, letter
    return b


def mat_dong_ho(d, letter, doc):
    """Mặt đồng hồ đứng thẳng: ngang = mặt 306x212 ở giữa; dọc = mặt xoay 90° nhưng chữ và kim vẫn đứng."""
    cx, cy = C, C
    R = 92
    ctr = (cx, cy + 42) if not doc else (cx, cy + 34)
    d.arc([(ctr[0] - R) * SS, (ctr[1] - R) * SS, (ctr[0] + R) * SS, (ctr[1] + R) * SS], 215, 325, fill=(40, 40, 40, 255), width=6 * SS)
    for k in range(11):
        ang = math.radians(215 + 11 * k)
        L = 18 if k % 5 == 0 else 10
        d.line([((ctr[0] + R * math.cos(ang)) * SS, (ctr[1] + R * math.sin(ang)) * SS),
                ((ctr[0] + (R - L) * math.cos(ang)) * SS, (ctr[1] + (R - L) * math.sin(ang)) * SS)], fill=(40, 40, 40, 255), width=4 * SS)
    ang = math.radians(255)
    d.line([(ctr[0] * SS, ctr[1] * SS), ((ctr[0] + 78 * math.cos(ang)) * SS, (ctr[1] + 78 * math.sin(ang)) * SS)], fill=(200, 40, 40, 255), width=7 * SS)
    d.ellipse([(ctr[0] - 11) * SS, (ctr[1] - 11) * SS, (ctr[0] + 11) * SS, (ctr[1] + 11) * SS], fill=(40, 40, 40, 255))
    ctext(d, ctr[0], ctr[1] - 30, letter, 80, (30, 30, 30, 255))


def with_pole_real(builder, name):
    res = builder()
    base, marks, letter = res
    imgs = {'duongam_ngang': (base.copy(), 'left', False), 'amduong_ngang': (base.transpose(Image.FLIP_LEFT_RIGHT), 'right', False),
            'duongam_doc': (base.rotate(-90), 'up', True), 'amduong_doc': (base.rotate(90), 'down', True)}
    for suffix, (img, key, doc) in imgs.items():
        d = ImageDraw.Draw(img)
        mat_dong_ho(d, letter, doc)
        for (xy, ch) in marks[key]:
            ctext(d, xy[0], xy[1], ch, 58, (255, 255, 255, 255))
        save(img, f'{name}_{suffix}')


def no_pole(builder, name):
    base = builder()
    save(base, f'{name}_ngang')
    save(base.rotate(90), f'{name}_doc')


# ---------- ô khóa: ô tối hơn, có ổ khóa 40% ở giữa
def o_khoa():
    im, d = canvas()
    d.rounded_rectangle([6 * SS, 6 * SS, (S - 6) * SS, (S - 6) * SS], 40 * SS, fill=(14, 16, 40, 200))
    kh = Image.open('assets/OKhoa.png').convert('RGBA') if os.path.exists('assets/OKhoa.png') else None
    save(im, 'O_khoa_nen')


if __name__ == '__main__':
    no_pole(lambda: den_kh(False), 'Kyhieu_den')
    save(congtac_kh(True, False), 'Kyhieu_congtac_tat_ngang')
    save(congtac_kh(True, True), 'Kyhieu_congtac_tat_doc')
    save(congtac_kh(False, False), 'Kyhieu_congtac_bat_ngang')
    save(congtac_kh(False, True), 'Kyhieu_congtac_bat_doc')
    with_pole(nguon_kh, 'Kyhieu_nguon')
    with_pole(dong_ho_kh('A'), 'Kyhieu_ampeke')
    with_pole(dong_ho_kh('V'), 'Kyhieu_vonke')
    with_pole_real(dong_ho_thuc('A'), 'Ampeke')
    with_pole_real(dong_ho_thuc('V'), 'Vonke')
    o_khoa()
    print(sorted(os.listdir(OUT)))
