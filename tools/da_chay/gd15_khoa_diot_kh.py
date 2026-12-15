# Đợt 15: nhóm chưa vẽ kí hiệu điốt, nên tạm khóa các màn dùng kí hiệu điốt (màn 14, 15) và bỏ kí hiệu điốt khỏi Sổ tay.
# Thêm biến toàn cục ManCuoi = 13 (màn cuối đang mở). Khi nhóm gửi hình kí hiệu điốt: đặt ManCuoi = 15 là mở lại hết, không phải sửa gì khác.
#  1. Bản đồ làng: màn mới nhất = min(MoKhoa, ManCuoi), nhà 14, 15 tối và bấm vào không vào được (kêu "sai").
#  2. Thắng màn: thắng màn ManCuoi thì nút "Màn tiếp" về bản đồ, không sang màn 14.
#  3. Sổ tay: kí hiệu và ghi chú của màn > ManCuoi không hiện (kí hiệu điốt mở ở màn 14 nên ẩn).
#     Trang không có kí hiệu (Dây dẫn, và Điốt lúc này) thì hình thật đặt giữa (x 340) thay vì lệch trái (x 230).
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd15_khoa_diot_kh.py
import json, shutil

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(v['name'] == 'ManCuoi' for v in d['variables']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-dot15.json')

def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def SS(a, b): return C('BuiltinCommonInstructions::CompareNumbers', a, '<=', b)
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)['events']

d['variables'].append({'name': 'ManCuoi', 'type': 'number', 'value': 13})

# 1. Bản đồ làng
n = 0
for e in duyet(lay('ChonLevel')):
    for a in e.get('actions', []):
        if a['parameters'] == ['ManMoiNhat', '=', 'min(MoKhoa, 15)']:
            a['parameters'][2] = 'min(MoKhoa, ManCuoi)'; n += 1
assert n == 1

# 2. Thắng màn: nút Màn tiếp
n = 0
for e in duyet(ext('Thắng màn')):
    cs = e.get('conditions', [])
    if any(c['parameters'][:1] == ['NutManTiep'] for c in cs):
        for c in cs:
            if c['type']['value'] == 'NumberVariable' and c['parameters'][0] == 'LevelHienTai':
                if c['parameters'][1:] == ['=', '15']: c['parameters'][1:] = ['>=', 'ManCuoi']; n += 1
                elif c['parameters'][1:] == ['<', '15']: c['parameters'][2] = 'ManCuoi'; n += 1
assert n == 2, n

# 3. Sổ tay
n = 0
for e in duyet(lay('SoTay')):
    acts = e.get('actions', [])
    if any(a['type']['value'] == 'SetAnimationName' and a['parameters'][0] == 'HinhThatST' for a in acts):
        acts.append(A('MettreX', 'HinhThatST', '=', '340')); n += 1
    if any(a['type']['value'] == 'SetAnimationName' and a['parameters'][0] == 'HinhKiHieuST' for a in acts):
        e['conditions'].append(SS('SoTayTrang[TrangST].KiHieu', 'ManCuoi'))
        acts.append(A('MettreX', 'HinhThatST', '=', '230')); n += 1
    if any(a['parameters'][:1] == ['GhiChu'] and 'GhiChu[Dem].Cau' in a['parameters'][2] for a in acts):
        e['conditions'].append(SS('SoTayTrang[TrangST].GhiChu[Dem].Man', 'ManCuoi')); n += 1
    if 'comment' in e and e['comment'].startswith('Trang đang xem'):
        e['comment'] += (' Màn > ManCuoi (đang tạm khóa) thì kí hiệu và ghi chú của màn đó không hiện. '
                         'Không có kí hiệu thì hình thật đặt giữa (x 340), có kí hiệu thì hình thật x 230, kí hiệu x 450.')
assert n == 3, n

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 15')
# Bổ sung sau: tools/gd15b_bando_khoa.py (nhà bị khóa trên bản đồ luôn tối, không hiện sao).
