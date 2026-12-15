# Đợt 23 (theo ý nhóm 23/11):
#  1. Bỏ nút SỔ TAY trên bảng thắng (dòng "Đã cập nhật Sổ tay" vẫn giữ). Sổ tay vẫn mở được từ Menu.
#  2. Xoay vật chỉ bằng chuột phải (hoặc phím R). Chạm nhanh chuột trái không xoay nữa, tránh xoay nhầm khi kéo thả.
#     Riêng công tắc người chơi tự lắp: chạm nhanh chuột trái vẫn bật/tắt như cũ.
#  3. Gỡ đồ chỉ bằng kìm: kéo vật đã lắp về khay thì vật quay lại ô cũ và Đóm nhắc dùng kìm.
#     Vật vừa lấy từ khay mà chưa đặt (thả lại khay / thả chỗ sai) thì vẫn về khay như cũ.
#  4. Sửa các câu Đóm nói "chạm nhanh để xoay" thành "bấm chuột phải".
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd23_xoay_kim.py
import json, shutil, sys

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
s = open(P, encoding='utf8').read()
assert 'Muốn gỡ thì cậu dùng kìm nhé' not in s, 'đã chạy rồi'
# ---------- 4. câu chữ (thay trên văn bản JSON) ----------
DOI = [
    ('Chạm nhanh vào pin để xoay cho nó đứng dọc', 'Bấm chuột phải vào pin để xoay cho nó đứng dọc'),
    ('Chạm nhanh vào nó để lật, cho đầu +', 'Bấm chuột phải vào nó để lật, cho đầu +'),
    ('(chấm đỏ): chạm nhanh để xoay đầu +', '(chấm đỏ): bấm chuột phải để xoay đầu +'),
    ('Chạm nhanh = xoay. Kéo kìm thả lên vật = gỡ. Chạm vào công tắc = đóng hoặc mở.',
     'Chuột phải = xoay. Kéo kìm thả lên vật = gỡ. Chạm vào công tắc = bật hoặc tắt.'),
    ('Mỗi lần chạm, dây xoay 90 độ', 'Mỗi lần bấm chuột phải, dây xoay 90 độ'),
    ('Hãy xoay pin sao cho khớp với mạch', 'Bấm chuột phải vào pin để xoay cho khớp với mạch'),
]
for a, b in DOI:
    assert a in s, a
    s = s.replace(a, b)
d = json.loads(s)
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot23.json')

def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def C(t, *p, inv=False):
    c = {'type': {'value': t}, 'parameters': list(p)}
    if inv: c['type']['inverted'] = True
    return c
def OR(*sub): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(sub)}
def CM(t): return {'type': 'BuiltinCommonInstructions::Comment', 'comment': t, 'color': {'r': 255, 'g': 230, 'b': 109}, 'textR': 0, 'textG': 0, 'textB': 0}
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']

# ---------- 1. bảng thắng ----------
TM = ext('Thắng màn')[0]['events']
tao = TM[1]['events'][7]
tao['actions'] = [a for a in tao['actions'] if 'NutSoTayBang' not in a['parameters']]
nut = next(e for e in TM if any('NutSoTayBang' in c['parameters'] for c in e.get('conditions', [])))
nut['disabled'] = True

# ---------- 2. chạm nhanh chỉ còn bật/tắt công tắc ----------
KT = ext('Kéo thả')[0]['events'][16]
cham = KT['events'][1]
assert cham['actions'][0]['parameters'][:2] == ['LinhKien', 'XoayVat']
cham['conditions'].append(OR(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac"'),
                             C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac_kh"')))
KT['events'][0]['comment'] = ('Chạm nhanh vào công tắc người chơi đã lắp (bấm rồi thả, chuột đi chưa tới 12px) thì bật/tắt (XoayVat = 1, group Xoay xử lý). '
                              'Vật khác không xoay khi chạm nhanh nữa (đợt 23): xoay bằng chuột phải hoặc phím R.')
XV = ext('Xoay vật')[0]['events']
XV[0]['comment'] = ('Xoay vật đã lắp 90°: bấm chuột phải vào vật, hoặc rê chuột lên rồi bấm phím R (chuột trái chỉ để kéo thả). '
                    'Dây thẳng, đèn, công tắc có 2 hướng; dây góc, pin, nguồn và đồng hồ có 4 hướng.')
XV[2]['comment'] = 'Chạm nhanh chuột trái (XoayVat = 1) giờ chỉ đặt cho công tắc người chơi đã lắp: bật/tắt. Nhánh xoay bên dưới giữ lại cho chắc, không còn vật nào khác vào đây.'
for e in ext('Sự kiện chung các màn'):
    if e.get('comment', '').startswith('Xoay vật: Xoay vật'): e['comment'] = 'Xoay vật: chuột phải hoặc phím R.'

# ---------- 3. kéo vật đã lắp về khay: không gỡ, quay về ô cũ ----------
tra = KT['events'][4]['events']
tra[0]['comment'] = ('Vật vừa lấy từ khay (LayTuKhay = 1) mà thả vào khay hoặc chỗ không hợp lệ thì trả về khay. '
                     'Vật đã lắp trên bảng thì không gỡ bằng tay được (đợt 23): thả đâu cũng quay về ô cũ; thả vào khay thì Đóm nhắc dùng kìm.')
assert tra[1]['conditions'][0]['parameters'][:2] == ['CursorX()', '>=']
tra[1]['conditions'].append(C('NumberObjectVariable', 'LinhKien', 'LayTuKhay', '=', '1'))
assert tra[3]['conditions'][0]['parameters'][:2] == ['CursorX()', '<']
tra[3]['conditions'].pop(0)
tra[3]['events'] = [{'type': 'BuiltinCommonInstructions::Standard',
                     'conditions': [C('BuiltinCommonInstructions::CompareNumbers', 'CursorX()', '>=', '820')],
                     'actions': [A('TextObject::String', 'TxtThoai', '=', '"Muốn gỡ thì cậu dùng kìm nhé"')], 'events': []}]
# thứ tự: nhánh 1 (khay, từ khay) xoá vật; nhánh 3 cần chạy trước để không đọc vật đã xoá -> các nhánh loại trừ nhau theo LayTuKhay nên không sao

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 23')
