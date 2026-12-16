# Nút SỔ TAY trong màn: lấy thân nút Gợi ý (hình nhóm), xoá chữ cũ bằng cách kéo dài một cột thân nút, viết chữ mới bằng font Grian.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K = 4
im = Image.open('assets/nut/d10_nut_goiy.png').convert('RGBA')
im = im.resize((im.width * K, im.height * K), Image.LANCZOS)
cot = im.crop((112 * K, 0, 112 * K + 1, im.height))
im.paste(cot.resize((108 * K, im.height)), (6 * K, 0))
dr = ImageDraw.Draw(im); f = ImageFont.truetype('assets/fonts/Font_Grian_sua.otf', 21 * K)
chu = 'SỔ TAY'
x = (im.width - dr.textlength(chu, font=f)) / 2
bb = dr.textbbox((0, 0), 'SO TAY', font=f); y = 21 * K - (bb[1] + bb[3]) / 2   # canh giữa theo chữ không dấu, dấu mũ nằm trên
bong = Image.new('RGBA', im.size, (0, 0, 0, 0))
ImageDraw.Draw(bong).text((x, y + 2 * K), chu, font=f, fill=(10, 10, 60, 120))
im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(K)))
dr.text((x, y), chu, font=f, fill=(255, 255, 255, 255))
im = im.resize((124, 42), Image.LANCZOS)
im.save('assets/nut/d31_nut_sotay.png')
xem = Image.new('RGBA', (420, 60), (40, 40, 70, 255))
for i, f2 in enumerate(('assets/nut/d31_nut_sotay.png', 'assets/nut/d10_nut_goiy.png', 'assets/nut/d10_nut_lamlai.png')):
    xem.alpha_composite(Image.open(f2).convert('RGBA'), (8 + i * 136, 9))
xem = xem.resize((840, 120), Image.LANCZOS); xem.save(r'C:/Users/thequ/AppData/Local/Temp/claude/s/547170030999/scratchpad/nut2.png')
