# Đợt 27 (15/12): bảng thắng hiện đồng bộ (bạn chơi thấy "hiệu ứng hiện ra không đồng bộ").
#  Nguyên nhân: hình và chữ "Đồ mới cho màn sau" (IconDoMoi, TxtDoMoi) không nằm trong nhóm hiệu ứng nào nên bật ra ngay ở vị trí cuối,
#  trong khi bảng, chữ, nút còn đang mờ dần và trượt lên; chữ trên bảng lại trễ hơn bảng 0,05 giây.
#  1. Đưa IconDoMoi, TxtDoMoi vào nhóm trượt + nhóm mờ dần; chữ, bảng, nút, đồ mới cùng bắt đầu ở 0,1 giây, hiện đủ ở 0,4 giây.
#     (Ba ngôi sao vẫn bật ra lần lượt sau khi bảng đã hiện xong.)
#  2. Canh lại: dòng "Đồ mới" vào giữa bảng, hình ngang tầm chữ; ba nút nhích lên 8 px cho khỏi sát viền dưới.
#  3. "cực −", "cực +" không bị tách dòng (dấu cách không ngắt).
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd27_bang_thang.py
import json, shutil, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
def duyet(evs):
    for e in evs: yield e; yield from duyet(e.get('events', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
THEM = {'NhomBangThangTruot': ['IconDoMoi', 'TxtDoMoi'], 'NhomBangThangHinh': ['IconDoMoi'], 'NhomBangThangChu': ['TxtDoMoi']}
n = 0
for L in d['layouts']:
    if not (L['name'].startswith('Level') or L['name'] == 'HuongDan'): continue
    for g in L['objectsGroups']:
        for o in THEM.get(g['name'], []):
            assert not any(x['name'] == o for x in g['objects']), 'đã chạy rồi'
            g['objects'].append({'name': o}); n += 1
    for o in L['objects']:
        if o['name'] in ('IconDoMoi', 'TxtDoMoi'):
            for v in ('GocX', 'GocY'):
                if not any(x['name'] == v for x in o['variables']): o['variables'].append({'name': v, 'type': 'number', 'value': 0})
assert n == 21 * 4, n
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot27.json')

cu = 0
for e in duyet(ext('Chuyển động giao diện')):
    if 'comment' in e and e['comment'].startswith('Bảng thắng: nền tối hiện dần'):
        e['comment'] = 'Bảng thắng: nền tối hiện dần; bảng, chữ, nút và dòng "Đồ mới" cùng mờ dần và trượt lên một lúc (0,1 - 0,55 giây); sau đó ba ngôi sao bật ra lần lượt (ThuTu 0..2) rồi lấp lánh.'
    for a in e.get('actions', []):
        if a['parameters'][:1] == ['NhomBangThangChu']:
            assert '- 0.15) / 0.3' in a['parameters'][2]; a['parameters'][2] = a['parameters'][2].replace('- 0.15) / 0.3', '- 0.1) / 0.3'); cu += 1
assert cu == 1, cu

for e in duyet(ext('Thắng màn')):
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'Create' and p[1] in ('NutManTiep', 'NutChoiLai', 'NutChonManBang'): p[3] = str(int(p[3]) - 8); cu += 1
        if a['type']['value'] == 'Create' and p[1] == 'IconDoMoi': p[3] = '388'; cu += 1
    if any(a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtDoMoi' for a in e.get('actions', [])):
        # hình 56 px + 6 px + chữ, canh giữa bảng (x = 640)
        e['actions'] += [A('MettreX', 'IconDoMoi', '=', '640 - (62 + TxtDoMoi.Width()) / 2'), A('MettreX', 'TxtDoMoi', '=', 'IconDoMoi.X() + 62')]; cu += 1
assert cu == 6, cu

def nbsp(s): return s.replace('cực −', 'cực −').replace('cực +', 'cực +')
for v in d['variables']:
    if v['name'] == 'DuLieuLevel':
        for c in v['children']:
            for x in c['children']:
                if x['name'] == 'SoTayNoiDung': x['value'] = nbsp(x['value'])
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 27')
