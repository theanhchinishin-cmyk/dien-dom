import glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob('assets/tam/*.png'))
sz = 260
c = Image.new('RGBA', (6 * sz, ((len(fs) + 5) // 6) * (sz + 20)), (60, 64, 110, 255))
d = ImageDraw.Draw(c)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGBA').resize((sz, sz))
    x, y = (i % 6) * sz, (i // 6) * (sz + 20)
    d.rectangle([x, y, x + sz - 1, y + sz - 1], outline=(100, 104, 150, 255))
    c.alpha_composite(im, (x, y))
    d.text((x + 3, y + sz + 2), os.path.basename(f)[:-4], fill=(255, 255, 255, 255))
c.save('_x/gd1/tam.png')
print(len(fs))
