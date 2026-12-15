# Đợt 7: công tắc của nhóm (Congtac_bat/tat) hai trạng thái gần như giống nhau -> trên bảng mạch
# khó thấy đã đóng chưa. Chỉ sửa bản dùng trong game (assets/manh/congtac_{0,1}_bat.png):
# thân công tắc màu xám đậm -> màu hổ phách sáng (công tắc đang có điện). File gốc của nhóm giữ nguyên.
import os, shutil
from PIL import Image
for h in (0, 1):
    p = f'assets/manh/congtac_{h}_bat.png'
    bk = f'_x/asset_cu_congtac/congtac_{h}_bat.png'
    os.makedirs('_x/asset_cu_congtac', exist_ok=True)
    if not os.path.exists(bk): shutil.copy(p, bk)
    im = Image.open(bk).convert('RGBA'); px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a > 0 and max(r, g, b) - min(r, g, b) < 14 and 50 <= r <= 140:
                k = (r - 50) / 90  # giữ độ đậm nhạt của viền
                px[x, y] = (int(215 + 35 * k), int(150 + 50 * k), int(30 + 30 * k), a)
    im.save(p)
print('xong công tắc sáng')
