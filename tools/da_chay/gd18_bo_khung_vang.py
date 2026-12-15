# Đợt 18 (theo ý nhóm: khung vàng chỉ sẵn đáp án "nhìn là biết game AI"):
#  1. Gợi ý 3 không còn hiện viền vàng các ô lời giải (event tạo VienGoiY từ External Layout "L<n>_GoiY" bị tắt, không xoá,
#     bật lại được trong GDevelop). Gợi ý 3 chỉ còn câu của Đóm.
#  2. Màn 1-3 bỏ các ô nét đứt (OCanLap) đánh dấu sẵn chỗ cần lắp, và bỏ luật "chỉ thả được vào ô nét đứt" (ChiThaONetDut = 0).
#     Màn hướng dẫn (L0) giữ nguyên ô nét đứt vì các bước hướng dẫn dựa vào nó.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd18_bo_khung_vang.py
import json, shutil
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
shutil.copy(P, '_x/Dom.before-dot18.json')
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))

# 1. Tắt viền gợi ý 3
n = 0
for e in duyet(next(x for x in d['externalEvents'] if x['name'] == 'Nút bấm')['events']):
    if any(a['type']['value'] == 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout' and '_GoiY' in a['parameters'][1] for a in e.get('actions', [])):
        e['disabled'] = True; n += 1
    if 'comment' in e and e['comment'].startswith('Màn có GoiYCoVien = 1'):
        e['comment'] = '(Đợt 18: TẮT theo ý nhóm) ' + e['comment']
assert n == 1, n

# 2. Bỏ ô nét đứt màn 1-3
m = 0
for x in d['externalLayouts']:
    if x['name'] in ('L1', 'L2', 'L3'):
        k = len(x['instances']); x['instances'] = [i for i in x['instances'] if i['name'] != 'OCanLap']; m += k - len(x['instances'])
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
for L in DL['children']:
    if L['name'] in ('L1', 'L2', 'L3'):
        next(c for c in L['children'] if c['name'] == 'ChiThaONetDut')['value'] = 0
f = 'tools/noidung/man_moi.py'; t = open(f, encoding='utf8').read()
assert t.count(', ONetDut=True') == 3; open(f, 'w', encoding='utf8').write(t.replace(', ONetDut=True', ''))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 18: tắt viền gợi ý 3, bỏ %d ô nét đứt' % m)
