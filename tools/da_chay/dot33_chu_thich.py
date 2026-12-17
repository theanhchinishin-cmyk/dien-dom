# Đợt 33 (7): sửa chú thích còn nói "nút SỔ TAY trong màn chơi" (nút này đã bỏ, giờ chạm Đóm cầm Sổ tay), và thêm vào BẢNG BIẾN
# (đầu trang "Sự kiện chung các màn") biến GocX, GocY của các object giao diện mới. Đóng GDevelop trước:
#   python -I -X utf8 tools/da_chay/dot33_chu_thich.py
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-chu-thich.json')
dem = 0
for e in duyet(scene(d, 'SoTay')['events']):
    c = e.get('comment', '')
    if 'Mở Sổ tay từ nút SỔ TAY trong màn chơi' in c:
        e['comment'] = c.replace('Mở Sổ tay từ nút SỔ TAY trong màn chơi',
                                 'Mở Sổ tay từ màn chơi (chạm Đóm đang cầm Sổ tay, hoặc chạm Đóm sau lần thắng đầu màn 1)')
        dem += 1
assert dem == 1, dem
BB = next(x for x in d['externalEvents'] if x['name'] == 'Sự kiện chung các màn')['events']
assert BB[15]['comment'].startswith('BẢNG BIẾN – Biến của mỗi ô khay (OKhay)')
BB[15]['comment'] = BB[15]['comment'].rstrip() + ('\n\nBẢNG BIẾN – Biến của object giao diện\n'
    '• KhungThoai, DuoiThoai, TxtGo (khung thoại xanh đậm, đuôi khung, chữ hiện dần), NenBangChuyen (hình băng chuyền, màn 5, 10, 15): '
    'GocX, GocY = vị trí gốc, để hiệu ứng trượt vào đưa về đúng chỗ')
save(d)
print('xong: sửa chú thích Sổ tay, thêm biến object giao diện vào BẢNG BIẾN')
