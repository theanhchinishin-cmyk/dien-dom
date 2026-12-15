# Đóng gói game để gửi nhóm: ../Dien_Dom_game.zip gồm Dom/Dom.json và mọi file tài nguyên (hình, âm thanh, font) mà Đóm.json dùng,
# giữ nguyên đường dẫn dưới thư mục Dom/. Mở zip ra, mở Dom/Dom.json bằng GDevelop là chạy được.
# Chạy: python -I -X utf8 tools/dong_goi_zip.py
import json, os, zipfile
d = json.load(open('Đóm.json', encoding='utf8'))
OUT = os.path.join('..', 'Dien_Dom_game.zip')
files = sorted({r['file'] for r in d['resources']['resources'] if r.get('file')})
thieu = [f for f in files if not os.path.isfile(f)]
tong = 0
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write('Đóm.json', 'Dom/Dom.json')
    for f in files:
        if os.path.isfile(f):
            z.write(f, 'Dom/' + f.replace('\\', '/')); tong += os.path.getsize(f)
print('%d file, %.1f MB' % (len(files) - len(thieu) + 1, os.path.getsize(OUT) / 1e6), '| thiếu:', thieu[:10])
