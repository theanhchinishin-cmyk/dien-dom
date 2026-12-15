# Đợt 12 (theo ý nhóm):
#  1. Màn 5 và 15: khay thêm 1 dây thẳng, để học sinh nối kín được mạch khi dây sai còn nằm chỗ bóng đèn và thấy Đóm báo "chập mạch".
#  2. Bỏ khung viền vàng khi bấm / chọn, thay bằng PHÁT SÁNG (hiệu ứng Glow có sẵn của GDevelop, không phải ảnh mới):
#     - màn chơi: ô khay đang bấm / đang kéo đồ ra, và cái kìm khi đang kéo kìm (thay VienKim); màn hướng dẫn bước 3 kìm nhấp nháy sáng;
#     - Sổ tay: bỏ khung vàng quanh 5 biểu tượng, biểu tượng đang xem phát sáng.
#       (SAU ĐÓ NHÓM BẢO GIỮ NGUYÊN SỔ TAY: scene SoTay đã chép lại từ _x/Dom.before-dot12.json, mục 2e coi như bỏ.)
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd12_phat_sang.py
import json, shutil, sys
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert 'PhatSang' not in json.dumps(d['layouts'][3]['objects']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-dot12.json')

def C(t, *p, inv=False):
    r = {'type': {'value': t}, 'parameters': list(p)}
    if inv: r['type']['inverted'] = True
    return r
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def duyet(evs):
    for e in evs:
        yield e, evs; yield from duyet(e.get('events', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
GLOW = {'effectType': 'Glow', 'name': 'PhatSang', 'doubleParameters': {'distance': 14, 'innerStrength': 0, 'outerStrength': 0},
        'stringParameters': {'color': '255;222;110'}, 'booleanParameters': {}}
def sang(obj, muc): return A('SetEffectDoubleParameter', obj, '"PhatSang"', '"outerStrength"', muc)
NHAP_NHAY = '3 + 2 * abs(sin(TimeFromStart() * 4))'

# 1. Thêm 1 dây thẳng vào khay màn 5, 15 (dữ liệu game + file nội dung)
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
for n in (5, 15):
    khay = next(c for c in next(c for c in DL['children'] if c['name'] == 'L%d' % n)['children'] if c['name'] == 'Khay')
    o = next(c for c in khay['children'] if c['name'] == 'day_thang'); assert o['value'] == MAN[n]['Khay']['day_thang']; o['value'] += 1
f = 'tools/noidung/man_moi.py'; t = open(f, encoding='utf8').read()
for cu, moi in (("Khay={'den': 1, 'day_thang': 1}, KhayThem=['day_goc'], Moi='den',", "Khay={'den': 1, 'day_thang': 2}, KhayThem=['day_goc'], Moi='den',"),
                ("Khay={'den': 1, 'day_goc': 1, 'day_thang': 4}, KhayThem=['diot'],", "Khay={'den': 1, 'day_goc': 1, 'day_thang': 5}, KhayThem=['diot'],")):
    assert t.count(cu) == 1, cu; t = t.replace(cu, moi)
open(f, 'w', encoding='utf8').write(t)

# 2a. Object: thêm hiệu ứng PhatSang
for L in d['layouts']:
    for o in L['objects']:
        if (o['name'] in ('OKhay', 'NutKim') and any(x['name'] == 'LinhKien' for x in L['objects'])) or (L['name'] == 'SoTay' and o['name'] == 'IconST'):
            o['effects'] = [g for g in o.get('effects', []) if g['name'] != 'PhatSang'] + [json.loads(json.dumps(GLOW))]

# 2b. Bỏ khung vàng quanh kìm (VienKim): không hiện nữa
for ten in ('Kìm gỡ vật', 'Màn hướng dẫn'):
    for e, _ in duyet(ext(ten)):
        e['actions'] = [a for a in e.get('actions', []) if not (a['type']['value'] == 'Show' and a['parameters'][0] == 'VienKim')
                        and not (a['type']['value'] == 'Opacity' and a['parameters'] == ['NutKim', '=', '90'])]
for e, _ in duyet(ext('Kìm gỡ vật')):
    if 'comment' in e: e['comment'] = e['comment'].replace('cái kìm trong khay mờ đi.', 'cái kìm trong khay phát sáng (xem khối Hiệu ứng).')

# 2c. Hiệu ứng: phát sáng ô khay đang bấm / đang kéo ra và cái kìm đang kéo
HU = ext('Hiệu ứng')[0]['events']
HU += [
    GHI('Phát sáng (thay cho khung viền vàng): ô khay đang bấm hoặc đang kéo đồ ra, và cái kìm khi đang kéo kìm, sáng nhấp nháy màu vàng ấm '
        '(hiệu ứng PhatSang gắn sẵn trên object, chỉnh độ sáng outerStrength; 0 = tắt).'),
    EV([], [sang('OKhay', '0'), sang('NutKim', '0')]),
    EV([C('NumberVariable', 'ChoNhacKhoiKhay', '=', '1'), C('StringObjectVariable', 'OKhay', 'LoaiKhay', '=', 'LoaiKhayDangKeo')], [sang('OKhay', NHAP_NHAY)]),
    EV([C('NumberVariable', 'DangKeo', '=', '1'), C('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1'), C('NumberObjectVariable', 'LinhKien', 'LayTuKhay', '=', '1'),
        C('StringObjectVariable', 'OKhay', 'LoaiKhay', '=', 'LoaiKhayDangKeo')], [sang('OKhay', NHAP_NHAY)]),
    EV([C('NumberVariable', 'DangKeoKim', '=', '1')], [sang('NutKim', NHAP_NHAY)])]

# 2d. Màn hướng dẫn bước 3: kìm nhấp nháy sáng
HD = ext('Màn hướng dẫn')
e = next(e for e, _ in duyet(HD) if [c['parameters'] for c in e.get('conditions', [])] == [['BuocHD', '=', '3']] and not e['actions'])
e['actions'] = [sang('NutKim', NHAP_NHAY)]

# 2e. Sổ tay: bỏ khung vàng 5 ô, biểu tượng đang xem phát sáng
L = next(l for l in d['layouts'] if l['name'] == 'SoTay')
fo = next(e for e, _ in duyet(L['events']) if e.get('object') == 'OBieuTuong')
fo['actions'] = [A('Opacity', 'OBieuTuong', '=', '0')]; fo['events'] = []
fi = next(e for e, _ in duyet(L['events']) if e.get('object') == 'IconST')
fi['actions'].append(sang('IconST', '0'))
fi['events'].append(EV([C('NumberObjectVariable', 'IconST', 'ViTri', '=', 'TrangST')], [sang('IconST', '2.5 + abs(sin(TimeFromStart() * 3))')]))
for e, _ in duyet(L['events']):
    if e.get('comment', '').startswith('Ô biểu tượng'):
        e['comment'] = ('Hàng biểu tượng: ô OBieuTuong trong suốt (chỉ để bấm). Trang chưa mở thì biểu tượng mờ và có ổ khóa; '
                        'biểu tượng của trang đang xem phát sáng (hiệu ứng PhatSang), không còn khung viền vàng.')

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 12')
