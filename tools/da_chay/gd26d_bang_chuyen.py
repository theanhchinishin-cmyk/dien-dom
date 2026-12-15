# Đợt 26d (14/12): sửa 2 lỗi của đợt 26 do người chơi thử tìm ra (_x/choithu2).
#  1. Băng chuyền màn 10, 15: món gỡ bằng kìm quay lại băng bị đè lên món khác. Giờ băng chia thành các chỗ cách nhau 100 px
#     (số chỗ = số món của khay + số món đặt sẵn gỡ được, nên luôn còn chỗ); món quay về vào chỗ trống, ưu tiên chỗ đang khuất.
#     Màn 5: băng dài vừa đúng số món, hết khoảng trống dài giữa hai lượt.
#  2. Gợi ý ở màn không xoay được (màn 5): dây sai hướng thì bảo gỡ ra lấy dây khác, không bảo xoay.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd26d_bang_chuyen.py
import json, shutil, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert 'SoChoBang' not in json.dumps(d), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot26d.json')
def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
A = C
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def REP(x, a=(), s=()): return {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': x, 'conditions': [], 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def N(n, v, op='='): return A('SetNumberVariable', n, op, v)
def NV(n, op, v): return C('NumberVariable', n, op, v)
def SO(a, op, b): return C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def duyet(evs):
    for e in evs: yield e; yield from duyet(e.get('events', []))

# khai báo biến
for L in d['layouts']:
    if L['name'].startswith('Level') or L['name'] == 'HuongDan':
        L['variables'] += [{'name': t, 'type': 'number', 'value': 0} for t in ('SoChoBang', 'DemCho', 'ChoBan', 'ChoTrong', 'ChoTrongKhuat')]

# chiều dài băng: tính sau khi đã tạo các món đặt sẵn của màn
KT = ext('Khởi tạo')[0]['events'][1]['events']
i = next(k for k, e in enumerate(KT) if e.get('actions') and e['actions'][0]['parameters'][:1] == ['DaiBang'])
KT.pop(i)
j = next(k for k, e in enumerate(KT) if any('CreateObjectsFromExternalLayout' in a['type']['value'] for a in e.get('actions', [])))
KT[j + 1:j + 1] = [
    GHI('Đợt 26d: số chỗ trên băng chuyền = số món lúc đầu + số món đặt sẵn mà người chơi gỡ được (có thể quay lên băng). Mỗi chỗ cách nhau 100 px.'),
    EV([NV('BangChuyen', '=', '1')], [N('SoChoBang', 'SoViTri')], [
        EV([NV('BangVoTan', '=', '0'), C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '1'), C('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')],
           [N('SoChoBang', 'Count(LinhKien)', '+')]),
        EV([], [N('DaiBang', 'SoChoBang * 100')])])]

# món quay về băng: tìm chỗ trống
BC = ext('Băng chuyền')
them = next(e for e in duyet(BC) if any(c['parameters'][:1] == ['SoLuongKhay[LoaiKhayDangXet]'] for c in e.get('conditions', [])))
k = next(x for x, a in enumerate(them['actions']) if a['parameters'][:2] == ['OKhay', 'ViTri'] and 'DaiBang' in a['parameters'][3])
tao = them['actions']; tao[k]['parameters'][3] = 'ChoTrong'
them['actions'] = [N('ChoTrong', '-1'), N('ChoTrongKhuat', '-1'), N('DemCho', '0')]
them['events'] = [
    GHI('Đi qua từng chỗ trên băng: chỗ chưa có món nào thì nhớ lại; ưu tiên chỗ đang khuất (ngoài khung 95-450) để món không hiện ra đột ngột.'),
    REP('SoChoBang', [N('ChoBan', '0')], [
        EV([C('NumberObjectVariable', 'OKhay', 'ViTri', '=', 'DemCho')], [N('ChoBan', '1')]),
        EV([NV('ChoBan', '=', '0')], [N('ChoTrong', 'DemCho')]),
        EV([NV('ChoBan', '=', '0'), SO('abs(5 + mod(BangOff + DemCho * 100, DaiBang) - 272.5)', '>', '177.5')], [N('ChoTrongKhuat', 'DemCho')]),
        EV([], [N('DemCho', '1', '+')])]),
    EV([NV('ChoTrongKhuat', '>=', '0')], [N('ChoTrong', 'ChoTrongKhuat')]),
    EV([NV('ChoTrong', '>=', '0')], tao, them['events'])]

# gợi ý ở màn không xoay được
js = next(e for e in duyet(ext('Nút bấm')) if e['type'].endswith('JsCode'))
cu = "cau: 'Gợi ý: món ở ô đang nháy cần xoay lại cho đúng'"
assert js['inlineCode'].count(cu) == 1
js['inlineCode'] = js['inlineCode'].replace(cu, "cau: sv.get('KhongXoay').getAsString() === '' ? 'Gợi ý: món ở ô đang nháy cần xoay lại cho đúng' : 'Gợi ý: dây ở ô đang nháy sai hướng, cậu gỡ ra lấy dây khác nhé'")
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 26d')
