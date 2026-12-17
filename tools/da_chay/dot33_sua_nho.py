# Đợt 33 (5): chỉnh nhỏ sau khi chụp màn hình thử. Đóng GDevelop trước khi chạy:
#   python -I -X utf8 tools/da_chay/dot33_sua_nho.py
# - Bản đồ làng: Đóm nhỏ lại một chút và bay hẳn sang phải ngôi nhà, không che 3 ngôi sao trên mái.
# - Cảnh truyện: chữ "Chờ hình: ..." nằm giữa khung hình; dòng "Hoàn thành!..." ở màn kết nằm trên một dòng.
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-sua-nho.json')
CL, CT = scene(d, 'ChonLevel'), scene(d, 'CotTruyen')
for i in CL['instances']:
    if i['name'] == 'DomBay':
        i['width'], i['height'] = 90, 81
dem = 0
for e in duyet(CL['events']):
    for a in e.get('actions', []):
        if ins(a).startswith('MettreXY(DomBay'):
            a['parameters'][2] = 'Nha.X() + Nha.Width() - 4'
            a['parameters'][4] = 'Nha.Y() - 24 + 6 * sin(TimeFromStart() * 2.2)'
            dem += 1
assert dem == 1, dem
for i in CT['instances']:
    if i['name'] in ('TxtHoanThanh', 'TxtTongSao', 'TxtChoiLai'):
        i['x'], i['width'] = 90, 1100
g = CT['events'][3]
assert g['name'] == 'Hiện khung truyện'
g['events'][1]['actions'].append(A('MettreY', 'TxtCanh', '=', 'KhungCanh.Y() + (KhungCanh.Height() - TxtCanh.Height()) / 2'))
g['events'][0]['comment'] = g['events'][0]['comment'].replace('khung chờ hình nền', 'khung chờ hình nền (chữ "Chờ hình" nằm giữa khung)')
assert 'nằm giữa khung' in g['events'][0]['comment']
save(d)
print('xong: chỉnh nhỏ')
