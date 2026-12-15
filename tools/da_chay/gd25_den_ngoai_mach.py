# Đợt 25 (01/12): sửa lỗi nhóm tìm ra — màn có nhiều đèn chỉ cần nối một vòng kín qua 1 đèn là thắng.
# Nguyên nhân: Kết luận chỉ cần mạch kín và CoDen = 1 (có ít nhất 1 đèn trên vòng), không xét các đèn khác trên bảng.
# Sửa:
#  1. Bắt đầu kiểm tra: mọi LinhKien QuaMach = 0. Đi dây chính: ô nào đi qua thì LinhKien.QuaMach = 1.
#  2. Kết luận (khi mạch kín, chưa có lỗi khác), trước bước sơ đồ:
#     - còn đèn / đèn LED nào trên bảng có QuaMach = 0  -> KetQua = "DEN_NGOAI", ô đó nháy đỏ;
#     - còn công tắc nào có QuaMach = 0                  -> KetQua = "CT_NGOAI";
#     - khay còn đèn hoặc đèn LED chưa lắp               -> KetQua = "DEN_KHAY".
#     (Đã kiểm: không màn nào cố ý để đèn / công tắc ngoài vòng, số đèn trong khay luôn đúng bằng số cần lắp.)
#  3. Đóm nói câu tương ứng (lời ở tools/excel_15_level.py -> man_moi.BAO_LOI).
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd25_den_ngoai_mach.py
import json, shutil, sys, copy
sys.path.insert(0, 'tools/noidung')
from man_moi import BAO_LOI

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert 'DEN_NGOAI' not in json.dumps(d, ensure_ascii=False), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot25.json')

def C(t, *p, inv=False):
    c = {'type': {'value': t}, 'parameters': list(p)}
    if inv: c['type']['inverted'] = True
    return c
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def OR(*s): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(s)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def LOAI(*ds): return OR(*[C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"%s"' % x) for x in ds])

# 1a. reset
bd = ext('Kiểm tra mạch - Bắt đầu')[0]['events'][2]
i = next(k for k, a in enumerate(bd['actions']) if a['parameters'][:2] == ['LinhKien', 'TrenMach'])
bd['actions'].insert(i + 1, A('SetNumberObjectVariable', 'LinhKien', 'QuaMach', '=', '0'))
# 1b. đánh dấu ô đi qua
chon = ext('Kiểm tra mạch - Đi dây chính')[0]['events'][1]['events'][4]['events'][4]
assert [c['parameters'][:2] for c in chon['conditions'][2:4]] == [['LinhKien', 'Cot'], ['LinhKien', 'Hang']], chon['conditions']
chon['actions'].append(A('SetNumberObjectVariable', 'LinhKien', 'QuaMach', '=', '1'))

# 2. kết luận
kin = ext('Kiểm tra mạch - Kết luận')[0]['events'][1]['events'][0]['events'][6]['events']
vt = next(k for k, e in enumerate(kin) if 'comment' in e and 'SAI_SO_DO' in e['comment'])
def kq(ma, *dk):
    return EV([C('StringVariable', 'KetQua', '=', '""')] + list(dk),
              [A('SetStringVariable', 'KetQua', '=', '"%s"' % ma), A('SetNumberVariable', 'OLoiCot', '=', 'LinhKien.Cot'),
               A('SetNumberVariable', 'OLoiHang', '=', 'LinhKien.Hang')])
kin[vt:vt] = [
    GHI('Đợt 25: mạch kín nhưng còn đèn / đèn LED (DEN_NGOAI) hoặc công tắc (CT_NGOAI) nằm ngoài vòng mạch (QuaMach = 0, do bước Đi dây chính đánh dấu), '
        'hoặc khay còn đèn chưa lắp (DEN_KHAY) thì chưa thắng. Trước đây màn nhiều đèn chỉ cần một vòng qua 1 đèn là thắng.'),
    kq('DEN_NGOAI', LOAI('den', 'den_kh', 'led', 'led_kh'), C('NumberObjectVariable', 'LinhKien', 'QuaMach', '=', '0')),
    kq('CT_NGOAI', LOAI('congtac', 'congtac_kh'), C('NumberObjectVariable', 'LinhKien', 'QuaMach', '=', '0')),
    EV([C('StringVariable', 'KetQua', '=', '""'), C('BuiltinCommonInstructions::CompareNumbers', 'SoLuongKhay["den"] + SoLuongKhay["led"]', '>', '0'),
        C('NumberVariable', 'CheDoTest', '=', '0')],   # phím test F2 lắp lời giải không trừ khay
       [A('SetStringVariable', 'KetQua', '=', '"DEN_KHAY"')]),
]

# 3. lời Đóm (chép khuôn event DIOT_NGUOC)
TB = ext('Đóm thông báo')[0]['events'][1]['events']
mau = next(e for e in TB if any(c['parameters'] == ['KetQua', '=', '"DIOT_NGUOC"'] for c in e.get('conditions', [])))
vt = TB.index(mau) + 1
for ma in ('DEN_NGOAI', 'CT_NGOAI', 'DEN_KHAY'):
    e = copy.deepcopy(mau)
    e['conditions'][1]['parameters'][2] = '"%s"' % ma
    e['actions'][0]['parameters'][2] = '"%s"' % BAO_LOI[ma]
    TB.insert(vt, e); vt += 1

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 25')
