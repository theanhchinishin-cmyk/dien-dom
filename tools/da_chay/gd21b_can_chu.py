# Đợt 21b: chỉnh sau khi xem ảnh chụp đợt 21.
#  - Lời Đóm: căn dọc trong khung không có tác dụng ở bản chạy web, nên hạ khung xuống ngang tầm Đóm (y 600) để 1-2 dòng nằm giữa dải dưới.
#  - Bảng thắng: chữ to hơn nên xếp lại: dòng Sổ tay hạ xuống dưới hàng sao, dòng "Đồ mới" và nút SỔ TAY xuống một hàng, hàng nút dưới cùng hạ thêm.
#  - Chữ "Sơ đồ" và dấu "?" màu trắng cho dễ đọc trên khung tím.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd21b_can_chu.py
import json, shutil, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot21b.json')
CAC_MAN = ['Level%d' % i for i in range(1, 16)] + ['HuongDan']
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
for L in (l for l in d['layouts'] if l['name'] in CAC_MAN):
    for i in L['instances']:
        if i['name'] == 'TxtThoai': i['y'], i['height'] = 600, 100
    for o in L['objects']:
        if o['name'] == 'TxtThoai': o['content']['verticalTextAlignment'] = 'top'
        if o['name'] in ('TxtTenSoDo', 'TxtNhoe'):
            o['color'] = {'r': 255, 'g': 255, 'b': 255}; o['content']['color'] = '255;255;255'
            o['content']['isOutlineEnabled'] = True; o['content']['outlineColor'] = '70;20;140'; o['content']['outlineThickness'] = 2
        if o['name'] == 'TxtTenSoDo': o['characterSize'] = o['content']['characterSize'] = 22
        if o['name'] == 'TxtDoMoi': o['characterSize'] = o['content']['characterSize'] = 18
VT = {'TxtSoTay': ('396', '308'), 'IconDoMoi': ('396', '394'), 'TxtDoMoi': ('458', '406'), 'NutSoTayBang': ('765', '394'),
      'NutManTiep': ('388', '456'), 'NutChoiLai': ('732', '456'), 'NutChonManBang': ('560', '458')}
n = 0
for e in duyet(next(x for x in d['externalEvents'] if x['name'] == 'Thắng màn')['events']):
    for a in e.get('actions', []):
        if a['type']['value'] == 'Create' and a['parameters'][1] in VT:
            a['parameters'][2:4] = list(VT[a['parameters'][1]]); n += 1
assert n == 7, n
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 21b')
