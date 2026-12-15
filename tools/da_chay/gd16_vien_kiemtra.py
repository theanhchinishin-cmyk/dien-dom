# Đợt 16: màn hướng dẫn bước 5, khung nhấp nháy quanh nút KIỂM TRA còn đặt cứng ở chỗ cũ (x 1036) nên lệch sang phải sau khi dời nút (đợt 14).
# Đặt khung theo vị trí nút (khung 96 px x 2.1 x 0.78 = 201 x 75, nút 190 x 61): căn giữa đúng nút, sau này dời nút khung cũng theo.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd16_vien_kiemtra.py
import json, shutil
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
shutil.copy(P, '_x/Dom.before-dot16.json')
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
n = 0
for e in duyet(next(x for x in d['externalEvents'] if x['name'] == 'Màn hướng dẫn')['events']):
    for a in e.get('actions', []):
        if a['type']['value'] == 'Create' and a['parameters'][1:4] == ['VienHuongDan', '1036', '562']:
            a['parameters'][2:4] = ['NutKiemTra.X() + NutKiemTra.Width() / 2 - 100.5', 'NutKiemTra.Y() + NutKiemTra.Height() / 2 - 37.5']; n += 1
assert n == 1, n
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 16')
