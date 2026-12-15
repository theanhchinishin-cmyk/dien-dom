# Đợt sửa 5: tạo nút mới từ chính nút gốc của nhóm (cùng khung, màu, font Grian).
# Cách làm: xóa chữ cũ bằng cách kéo giãn một cột "sạch" (không có chữ) của thân nút đè lên vùng chữ,
# rồi viết chữ mới bằng font Grian, chữ trắng, giống các nút gốc.
from PIL import Image, ImageDraw, ImageFont, ImageFilter

GOC = 'Game II_ Điện Đóm/Asset/Asset-20261013T122201Z-1-001/Asset/Vật dụng/'
FG = 'assets/fonts/Font_Grian_sua.otf'
RA = 'assets/'

# (nút gốc, cột sạch, vùng chữ cũ x0..x1, y0..y1)
NEN = {
    'cam': ('Nut_kiemtra.png', 418, (20, 414, 4, 96)),
    'xanh': ('Nut_goiy.png', 372, (34, 372, 18, 116)),
    'cam_to': ('Nut_play.png', 380, (80, 380, 40, 150)),
}


def than_nut(mau):
    f, cot, (x0, x1, y0, y1) = NEN[mau]
    im = Image.open(GOC + f).convert('RGBA')
    col = im.crop((cot, 0, cot + 1, im.height))
    im.paste(col.resize((x1 - x0, im.height)).crop((0, y0, x1 - x0, y1)), (x0, y0))
    return im


def viet(im, chu, co, tam_y, icon=None):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FG, co)
    w = d.textlength(chu, font=f)
    iw = 0
    if icon:
        iw = icon.width + 22
    x = (im.width - w - iw) / 2
    if icon:
        im.alpha_composite(icon, (int(x), int(tam_y - icon.height / 2)))
        x += iw
    bb = d.textbbox((0, 0), chu, font=f)
    y = tam_y - (bb[1] + bb[3]) / 2
    # bóng nhẹ phía dưới giống chữ nút gốc
    bong = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(bong).text((x, y + 4), chu, font=f, fill=(90, 20, 10, 110))
    im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(2)))
    d.text((x, y), chu, font=f, fill=(255, 255, 255, 255))
    return im


def icon_tam_giac(h):
    # tam giác "chơi" giống trên nút MÀN TIẾP / CHƠI gốc
    im = Image.new('RGBA', (int(h * 0.8), h), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(0, 0), (im.width, h / 2), (0, h)], fill=(255, 255, 255, 255))
    return im


def icon_so_do(h):
    # biểu tượng sơ đồ nhỏ: vòng tròn có dấu chéo (kí hiệu đèn), nét trắng
    s = h
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w = max(6, s // 9)
    d.ellipse((w, w, s - w, s - w), outline=(255, 255, 255, 255), width=w)
    k = s * 0.3
    d.line((k, k, s - k, s - k), fill=(255, 255, 255, 255), width=w)
    d.line((k, s - k, s - k, k), fill=(255, 255, 255, 255), width=w)
    return im


def luu(im, ten, cao):
    w = round(im.width * cao / im.height)
    im.resize((w, cao), Image.LANCZOS).save(RA + ten)
    print(ten, w, cao)


# Nút CHƠI ở menu (thay PLAY), cùng cỡ với Nut_sotay.
luu(viet(than_nut('cam_to'), 'CHƠI', 104, 92, icon_tam_giac(66)), 'Nut_choi_menu.png', 121)
# Nút HIỂU RỒI (đóng thẻ kí hiệu): nút cam như KIỂM TRA.
luu(viet(than_nut('cam'), 'HIỂU RỒI', 78, 50), 'kyhieu/nut_dahieu.png', 44)
# Nút KÍ HIỆU: nút xanh như GỢI Ý.
luu(viet(than_nut('xanh'), 'KÍ HIỆU', 78, 66, icon_so_do(66)), 'kyhieu/nut_kihieu.png', 36)
# Nút HƯỚNG DẪN trên bản đồ (xem lại màn hướng dẫn): nút xanh như VỀ MENU.
luu(viet(than_nut('xanh'), 'HƯỚNG DẪN', 74, 66), 'kyhieu/nut_huongdan.png', 41)
