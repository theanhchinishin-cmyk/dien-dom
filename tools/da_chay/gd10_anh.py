# Đợt 10: chuẩn bị ảnh cho giao diện mới (Canva slide 2) và bộ 15 màn mới. KHÔNG vẽ hình mới:
#  - Ngôi nhà bản đồ: tách từ ảnh xuất slide 2 của nhóm (bỏ nền trời), lưu assets/bando_moi/nha_nho.png, nha_to.png.
#  - Nút: thu nhỏ từ file gốc của nhóm (Game II_ Điện Đóm/Asset/.../Vật dụng) vào assets/nut/d10_.
#  - Điốt CHƯA có hình của nhóm: tạo Ô TẠM (khung nét đứt + chữ), ghép hai đầu dây cắt từ hình dây thẳng của nhóm
#    để mạch nhìn liền. Nhóm vẽ xong thì chép đè đúng tên file trong assets/o_tam/ là game tự dùng.
# Chạy: python -I -X utf8 tools/gd10_anh.py <thư mục chứa nha_nho_thu.png, nha_to_thu1.png>
import os, sys
from PIL import Image, ImageDraw, ImageFont

NGUON_NHA = sys.argv[1] if len(sys.argv) > 1 else '.'
GOC_NHOM = 'Game II_ Điện Đóm/Asset/Asset-20261013T122201Z-1-001/Asset/Vật dụng/'
os.makedirs('assets/bando_moi', exist_ok=True); os.makedirs('assets/nut', exist_ok=True); os.makedirs('assets/o_tam', exist_ok=True)

Image.open(os.path.join(NGUON_NHA, 'nha_nho_thu.png')).save('assets/bando_moi/nha_nho.png')
Image.open(os.path.join(NGUON_NHA, 'nha_to_thu1.png')).save('assets/bando_moi/nha_to.png')

# Nút của nhóm, thu nhỏ theo chiều ngang cần dùng (giữ tỉ lệ).
for ten, rong in (('Nut_kiemtra', 190), ('Nut_goiy', 124), ('Nut_lamlai', 124), ('Nut_chonman', 130), ('Nut_vemenu', 150), ('Sao_sang', 26), ('Sao_tat', 26), ('OKhoa', 22)):
    im = Image.open(GOC_NHOM + ten + '.png').convert('RGBA')
    im.resize((rong, round(im.height * rong / im.width)), Image.LANCZOS).save('assets/nut/d10_%s.png' % ten.lower())

F = 'assets/fonts/Font_Grian_sua.otf'
day = Image.open('assets/manh/day_thang_0.png').convert('RGBA')   # dây ngang của nhóm, cắt lấy hai đầu
dau_trai, dau_phai = day.crop((0, 0, 26, 96)), day.crop((70, 0, 96, 96))


def khung_tam(d, box, nen, vien):
    d.rounded_rectangle(box, 6, fill=nen)
    x0, y0, x1, y1 = box
    for x in range(x0, x1, 8):
        d.line((x, y0, min(x + 4, x1), y0), fill=vien, width=2); d.line((x, y1, min(x + 4, x1), y1), fill=vien, width=2)
    for y in range(y0, y1, 8):
        d.line((x0, y, x0, min(y + 4, y1)), fill=vien, width=2); d.line((x1, y, x1, min(y + 4, y1)), fill=vien, width=2)


def diot(ki_hieu):
    # Ảnh nằm ngang, cực dương (đầu dòng điện đi vào) bên PHẢI = hướng 1. Các hướng khác xoay từ ảnh này.
    im = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    im.alpha_composite(dau_trai, (0, 0)); im.alpha_composite(dau_phai, (70, 0))
    d = ImageDraw.Draw(im)
    khung_tam(d, (22, 26, 74, 70), (255, 255, 255, 235) if ki_hieu else (40, 40, 52, 235), (230, 60, 60, 255))
    mau = (20, 20, 20, 255) if ki_hieu else (255, 255, 255, 255)
    d.text((48, 37), 'KH' if ki_hieu else 'ĐIỐT', font=ImageFont.truetype(F, 11), fill=mau, anchor='mm')
    d.text((48, 56), '<', font=ImageFont.truetype(F, 16), fill=mau, anchor='mm')   # dòng điện đi từ phải sang trái
    d.text((68, 31), '+', font=ImageFont.truetype(F, 14), fill=(230, 40, 40, 255), anchor='mm')
    return im


for kh, ten in ((False, 'diot'), (True, 'diot_kh')):
    ngang = diot(kh)
    # hướng 0: + ở trên, 1: + bên phải, 2: + ở dưới, 3: + bên trái
    for h, goc in ((0, 90), (1, 0), (2, 270), (3, 180)):
        ngang.rotate(goc).save('assets/o_tam/%s_%d.png' % (ten, h))
    ngang.resize((80, 80), Image.LANCZOS).save('assets/o_tam/icon_%s.png' % ten)

# Thẻ "Điốt trên bản vẽ" (cùng cỡ thẻ kí hiệu cũ 600×350): ô tạm có chữ.
the = Image.new('RGBA', (600, 350), (0, 0, 0, 0)); d = ImageDraw.Draw(the)
khung_tam(d, (4, 4, 596, 346), (34, 38, 92, 245), (240, 190, 60, 255))
d.text((300, 120), 'ĐIỐT TRÊN BẢN VẼ', font=ImageFont.truetype(F, 34), fill=(245, 200, 80, 255), anchor='mm')
d.text((300, 190), '(ô tạm - chờ nhóm vẽ thẻ)', font=ImageFont.truetype(F, 22), fill=(220, 220, 240, 255), anchor='mm')
the.save('assets/o_tam/the_diot.png')
print('xong')
