# Đợt 33: làm hình cho game từ asset của nhóm (không vẽ hình mới). Chạy lại được:
#   python -I -X utf8 tools/da_chay/dot33_hinh.py
# Nguồn (đều là hình của nhóm):
#   tu_nhom/goc/drive_16-12/canva/x*.png   hình gốc lấy ra từ file PDF của trang Canva "Des Game Điện Đóm" (bản đồ rắn,
#                                           nhà, nhà lễ hội, đường chấm sáng, sao vàng / sao bạc, cuốn sổ Đóm cầm)
#   tu_nhom/goc/drive_16-12/chap/          6 tờ, mỗi tờ 4 dáng Chập (Drive "Chập")
#   tu_nhom/goc/drive_16-12/bang_chuyen.gif băng chuyền dọc (Drive 16/12)
#   assets/ui/Khung_nv.png, assets/nut/*    khung và nút cũ của nhóm (chỉ cắt ghép, đổi chữ)
# Ra: assets/nhom_1612/*.png
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

G = 'tu_nhom/goc/drive_16-12/'
R = 'assets/nhom_1612/'
os.makedirs(R, exist_ok=True)
FONT = 'assets/fonts/Font_Grian_sua.otf'


def cat(im):
    """Cắt bỏ phần trong suốt xung quanh."""
    return im.crop(im.getbbox())


def luu(im, ten):
    im.save(R + ten)
    print(ten, im.size)


# 1. Cuốn sổ Đóm cầm: hình cuốn sổ trong Canva (x1034) đặt đúng chỗ, đúng góc nghiêng như trong mockup Đóm cầm sổ,
#    tính theo khung ảnh Đóm 485 x 435 (assets/ui/dom.png). Trong game hình này nằm SAU Đóm (tay Đóm che lên sổ).
#    Số đo lấy từ phép biến đổi của hình trong Canva (vị trí, ma trận xoay) và cỡ Đóm trong mockup (rộng 177 px).
so = Image.open(G + 'canva/x1034.png').convert('RGBA')
k = 485 / 177
O = ((654.9073 - 635.2855) * 400 / 33.6963, (464.9402 - 454.7167) * 267 / 22.6247)
O = ((O[0] - 123) * k, (O[1] - 19) * k)
a, b, c, d = 4.8024, 2.2305, -2.0278, 4.3658
sx = 400 / 33.6963 * k
sy = 267 / 22.6247 * k
A = (a * sx / 160, c * sx / 146, b * sy / 160, d * sy / 146)
det = A[0] * A[3] - A[1] * A[2]
ia, ib, id_, ie = A[3] / det, -A[1] / det, -A[2] / det, A[0] / det
ic = -(ia * O[0] + ib * O[1])
if_ = -(id_ * O[0] + ie * O[1])
to = 4
lon = so.resize((160 * to, 146 * to), Image.LANCZOS)
lon = lon.transform((485 * to, 500 * to), Image.AFFINE, (ia, ib, ic * to, id_, ie, if_ * to), resample=Image.BICUBIC)
sotay = lon.resize((485, 500), Image.LANCZOS).crop((0, 0, 427, 464))   # góc trên trái trùng góc ảnh Đóm
luu(sotay, 'dom_cam_sotay.png')

# 2. Bản đồ rắn: nhà thường, nhà lễ hội (màn 5, 10, 15), 4 đoạn đường chấm sáng, sao vàng / sao bạc.
luu(cat(Image.open(G + 'canva/x1130.png').convert('RGBA').crop((0, 0, 200, 200))), 'nha.png')
luu(cat(Image.open(G + 'canva/x1134.png').convert('RGBA').crop((160, 0, 320, 160))), 'nha_le.png')
for so_hinh, ten in (('1160', 'duong_phai'), ('1161', 'duong_trai'), ('1162', 'duong_xuong_phai'), ('1163', 'duong_xuong_trai')):
    luu(cat(Image.open(G + 'canva/x%s.png' % so_hinh).convert('RGBA')), ten + '.png')
for so_hinh, ten in (('1058', 'sao_sang'), ('1059', 'sao_tat')):
    s = cat(Image.open(G + 'canva/x%s.png' % so_hinh).convert('RGBA'))
    luu(s.resize((72, round(72 * s.height / s.width)), Image.LANCZOS), ten + '.png')

# 3. Băng chuyền: khung đầu của GIF (240 x 220, đúng 10 nan, mỗi nan 22 px) thu nhỏ một nửa -> 120 x 110, ghép nối dọc liền mạch.
g = Image.open(G + 'bang_chuyen.gif')
g.seek(0)
luu(g.convert('RGBA').resize((120, 110), Image.LANCZOS), 'bang_chuyen.png')

# 4. Chập: mỗi tờ 1254 x 1254 có 4 dáng (a trên trái, b trên phải, c dưới trái, d dưới phải). Chỉ lấy các dáng dùng trong truyện.
DANG = {'2a': 'ngac', '2b': 'cuoi', '2c': 'chong_nanh', '2d': 'lao_toi', '3b': 'keo_day', '3c': 'cam_pin', '3d': 'cuoi_to',
        '4b': 'cam_so', '4d': 'giay_bay', '5c': 'ngai', '6a': 'che_mat', '6b': 'he_mat', '6c': 'phung_phiu'}
for ma, ten in DANG.items():
    to_ = Image.open(G + 'chap/chap_to_%s.png' % ma[0]).convert('RGBA')
    x, y = {'a': (0, 0), 'b': (627, 0), 'c': (0, 627), 'd': (627, 627)}[ma[1]]
    o = to_.crop((x, y, x + 627, y + 627))
    al = o.split()[3].point(lambda v: 0 if v < 25 else v)     # bỏ lớp mờ rất nhạt quanh tờ
    o.putalpha(al)
    o = o.crop(o.split()[3].point(lambda v: 255 if v > 60 else 0).getbbox())
    o = o.resize((round(o.width * 320 / o.height), 320), Image.LANCZOS)
    luu(o, 'chap_%s.png' % ten)

# 5. Hình đơn giản vẽ bằng code (chỉ là hình khối): mũi tên chỉ vào Đóm, đuôi khung thoại (cùng màu Khung_nv.png).
mt = Image.new('RGBA', (48 * 4, 56 * 4), (0, 0, 0, 0))
dr = ImageDraw.Draw(mt)
pts = [(14, 2), (34, 2), (34, 26), (45, 26), (24, 53), (3, 26), (14, 26)]
dr.polygon([(x * 4, y * 4) for x, y in pts], fill=(255, 214, 70, 255), outline=(120, 60, 10, 255), width=10)
luu(mt.resize((48, 56), Image.LANCZOS), 'mui_ten.png')

dt = Image.new('RGBA', (22 * 4, 36 * 4), (0, 0, 0, 0))
ImageDraw.Draw(dt).polygon([(0, 18 * 4), (22 * 4, 0), (22 * 4, 36 * 4)], fill=(28, 32, 74, 215))
luu(dt.resize((22, 36), Image.LANCZOS), 'duoi_thoai.png')


# 6. Nút mới: lấy thân nút cũ của nhóm, xoá chữ cũ bằng cách kéo dài một cột thân nút, viết chữ mới bằng font Grian
#    (giống cách làm nút SỔ TAY ở đợt 31).
def nut(goc, cot_x, tu_x, rong, chu, co, ten, rong_moi=None):
    K = 4
    im = Image.open(goc).convert('RGBA')
    if rong_moi:   # kéo dài thân nút (giữ hai đầu bo tròn)
        w, h = im.size
        moi = Image.new('RGBA', (rong_moi, h))
        moi.paste(im.crop((0, 0, w // 2, h)), (0, 0))
        moi.paste(im.crop((w // 2, 0, w, h)), (rong_moi - (w - w // 2), 0))
        moi.paste(im.crop((cot_x, 0, cot_x + 1, h)).resize((rong_moi - w + 2, h)), (w // 2 - 1, 0))
        im = moi
    im = im.resize((im.width * K, im.height * K), Image.LANCZOS)
    cot = im.crop((cot_x * K, 0, cot_x * K + 1, im.height))
    im.paste(cot.resize((rong * K, im.height)), (tu_x * K, 0))
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, co * K)
    x = (im.width - dr.textlength(chu, font=f)) / 2
    bb = dr.textbbox((0, 0), 'BO QUA', font=f)   # canh giữa theo chữ in hoa không dấu, dấu nằm phía trên
    y = im.height * 0.47 - (bb[1] + bb[3]) / 2
    bong = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(bong).text((x, y + 2 * K), chu, font=f, fill=(10, 10, 60, 120))
    im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(K)))
    dr.text((x, y), chu, font=f, fill=(255, 255, 255, 255))
    luu(im.resize((im.width // K, im.height // K), Image.LANCZOS), ten)


nut('assets/nut/d10_nut_goiy.png', 112, 6, 108, 'BỎ QUA', 21, 'nut_boqua.png')
nut('assets/nut/d10_nut_goiy.png', 112, 6, 168, 'XEM TRUYỆN', 21, 'nut_xemtruyen.png', rong_moi=184)

# Tờ xem thử (chỉ để kiểm tra bằng mắt, không dùng trong game)
xem = Image.new('RGBA', (1500, 760), (40, 40, 80, 255))
x, y, cao = 8, 8, 0
for f in sorted(os.listdir(R)):
    im = Image.open(R + f).convert('RGBA')
    im.thumbnail((240, 240))
    if x + im.width > 1490:
        x, y, cao = 8, y + cao + 8, 0
    xem.alpha_composite(im, (x, y))
    x, cao = x + im.width + 8, max(cao, im.height)
xem.save(os.environ.get('XEM_THU', '_x/d33_hinh.png'))
