# Đợt sửa 5, phần lỗi logic (theo báo cáo QA):
#  1. Kẹt ở trạng thái "xemthe" khi thẻ kí hiệu mới hiện chồng lên bảng kí hiệu.
#  2. Thả vật đang kéo lên nút bên phải thì bấm luôn nút đó.
#  3. Màn 10: gỡ dây góc / công tắc kí hiệu thì mất vì khay không có ô cho chúng.
#  4. Kiểm tra lúc đèn đang đổi sang kí hiệu: đèn bị tô xám sau khi thắng; quầng sáng lệch.
#  5. Mã CAN_AMPE / CAN_VON / CAN_CONGTAC / THIEU_CONGTAC: Đóm nói "đèn sáng rồi" nhưng đèn không sáng.
#  6. Số đo hiện cả trên đồng hồ không nằm trong mạch.
#  7. Bản đồ: màn 15 đã thắng vẫn hiện "màn hiện tại".
#  + Bấm đúng ranh giới hai ô: chỉ chọn vật gần chuột nhất. Không nhấc vật đang đổi sang kí hiệu.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X if g.get('name')}
L = {l['name']: l for l in d['layouts']}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=(), loai='Standard', **kw):
    e = {'type': 'BuiltinCommonInstructions::' + loai, 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}
    e.update(kw)
    return e


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def OR(*xs): return I('BuiltinCommonInstructions::Or', sub=list(xs))


def tim(evs, pred):
    """Trả về mọi event (đệ quy) thỏa pred."""
    out = []
    for e in evs:
        if pred(e): out.append(e)
        out += tim(e.get('events', []), pred)
    return out


def co_dk(e, t, *ps):
    return any(c['type']['value'] == t and c['parameters'][:len(ps)] == list(ps) for c in e.get('conditions', []))


def co_hd(e, t, *ps):
    return any(a['type']['value'] == t and a['parameters'][:len(ps)] == list(ps) for a in e.get('actions', []))


for l in LV:
    for n, t, v in [('VuaThaVat', 'number', 0)]:
        if not any(x['name'] == n for x in l['variables']):
            l['variables'].append({'name': n, 'type': t, 'value': v})
    for o in l['objects']:
        if o['name'] == 'LinhKien' and not any(v['name'] == 'TrenMach' for v in o['variables']):
            o['variables'].append({'name': 'TrenMach', 'type': 'number', 'value': 0})

# ---------- 1. Kẹt "xemthe" ----------
the = G['Thẻ kí hiệu']['events']
hien = [e for e in the if co_hd(e, 'SetNumberVariable', 'TheDaMo', '=', '1')][0]
hien['conditions'].insert(0, I('StringVariable', 'TrangThaiGame', '!=', '"xemthe"'))
dong = [e for e in the if co_dk(e, 'IsCursorOnObject', 'NutDaHieu')][0]
dong['events'].append(EV([I('StringVariable', 'TrangThaiGame', '=', '"xemthe"')], [I('SetStringVariable', 'TrangThaiGame', '=', '"choi"')]))
the[0]['comment'] += ' Thẻ chỉ hiện khi không có thẻ/bảng nào đang mở (nếu đang mở bảng kí hiệu thì chờ đóng bảng rồi mới hiện).'

# ---------- 2. Thả vật lên nút ----------
keo = G['Kéo thả']['events']
tha = [e for e in keo if co_dk(e, 'NumberVariable', 'DangKeo', '=', '1') and co_dk(e, 'MouseButtonPressed', '', 'Left')][0]
tha['actions'].insert(1, I('SetNumberVariable', 'VuaThaVat', '=', '1'))
nut_evs = tim(X, lambda e: co_dk(e, 'MouseButtonReleased', '', 'Left') and any(
    c['type']['value'] == 'IsCursorOnObject' and c['parameters'][0] in ('NutKiemTra', 'NutGoiY', 'NutLamLai', 'NutChonMan', 'NutKiHieu', 'NutDaHieu')
    for c in e['conditions']))
for e in nut_evs:
    e['conditions'].insert(0, I('NumberVariable', 'VuaThaVat', '=', '0'))
print('chặn nút sau khi thả:', len(nut_evs))
# xóa cờ ở cuối mỗi khung hình
G['Theo dõi chuột']['events'].append(CM('VuaThaVat = 1 trong đúng khung hình vừa thả một vật đang kéo, để cú thả đó không bấm luôn nút nằm dưới chuột (Kiểm tra, Gợi ý, Làm lại...).'))
G['Theo dõi chuột']['events'].append(EV([], [I('SetNumberVariable', 'VuaThaVat', '=', '0')]))
# Theo dõi chuột đang ở trước "Nền ô"... cờ phải xóa SAU mọi nút: đưa event xóa cờ ra cuối danh sách group.
xoa = G['Theo dõi chuột']['events'][-2:]
del G['Theo dõi chuột']['events'][-2:]
X.append({'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': 'Cuối khung hình', 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': xoa})

# ---------- 3. Màn 10: khay có ô cho dây góc và công tắc kí hiệu ----------
kt = G['Khởi tạo']['events'][1]['events']
mau_khay = [e for e in kt if co_dk(e, 'NumberVariable', 'SoLuongKhay.day_goc', '>', '0')][0]
for loai in ('day_goc', 'congtac_kh'):
    e = json.loads(json.dumps(mau_khay).replace('day_goc', loai))
    e['conditions'] = [I('NumberVariable', 'SoLuongKhay.' + loai, '=', '0'), I('NumberVariable', 'LevelHienTai', '=', '10')]
    i = kt.index([x for x in kt if x.get('actions') and x['actions'][0]['type']['value'] == 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout'][0])
    kt.insert(i, e)
i = kt.index([x for x in kt if x.get('actions') and x['actions'][0]['type']['value'] == 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout'][0])
kt.insert(i - 2, CM('Màn 10: các dây có sẵn đều gỡ được, nên khay cần ô cho dây góc và công tắc kí hiệu (ban đầu ×0) để gỡ ra rồi lắp lại được.'))

# ---------- 4. Đèn bị tô xám sau khi thắng / quầng lệch ----------
cn = G['Cập nhật cạnh hở']['events'][1]['events']
xam = [e for e in cn if co_hd(e, 'ChangeColor', 'LinhKien', '"85;85;85"')][0]
xam['conditions'].append(I('StringVariable', 'KetQua', '!=', '"OK"'))
tb = G['Thông báo kết quả']['events'][1]['events']
sang = [e for e in tb if co_dk(e, 'StringVariable', 'KetQua', '=', '"OK"') and e.get('events') and e['events'][0]['type'].endswith('ForEach')][0]
for a in sang['events'][0]['actions']:
    if a['type']['value'] == 'Create' and a['parameters'][1] == 'QuangSang':
        a['parameters'][2] = '40 + 96 * LinhKien.Cot - 22'
        a['parameters'][3] = '60 + 96 * LinhKien.Hang - 22'

# ---------- 5. Mạch kín nhưng chưa đủ yêu cầu: đèn vẫn sáng ----------
sang['conditions'] = [OR(*[I('StringVariable', 'KetQua', '=', f'"{k}"') for k in ('OK', 'THIEU_CONGTAC', 'CAN_AMPE', 'CAN_VON', 'CAN_CONGTAC')])]
sang_cmt = [e for e in tb if e['type'].endswith('Comment') and e['comment'].startswith('Mạch đúng: đèn sáng')]
if sang_cmt: sang_cmt[0]['comment'] = 'Mạch kín (đúng, hoặc chỉ còn thiếu dụng cụ theo yêu cầu): đèn sáng (màu gốc + quầng sáng vàng phía sau).'

# ---------- 6. Số đo chỉ hiện trên đồng hồ nằm trong mạch ----------
km = G['Kiểm tra mạch']['events'][1]
km['actions'].insert(0, I('SetNumberObjectVariable', 'LinhKien', 'TrenMach', '=', '0'))
dong_ho = tim([km], lambda e: (co_hd(e, 'SetNumberVariable', 'AmpeDoDuoc', '=', '1') or co_hd(e, 'SetNumberVariable', 'VonDoDuoc', '=', '1')
                               or co_hd(e, 'SetNumberVariable', 'AmpeNguoc', '=', '1') or co_hd(e, 'SetNumberVariable', 'VonNguoc', '=', '1')))
for e in dong_ho:
    e['actions'].append(I('SetNumberObjectVariable', 'LinhKien', 'TrenMach', '=', '1'))
print('đánh dấu đồng hồ trên mạch:', len(dong_ho))
so_do = [e for e in tb if e['type'].endswith('ForEach') and any(a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtSoDo' for a in e['actions'])]
for e in so_do:
    e['conditions'].append(I('NumberObjectVariable', 'LinhKien', 'TrenMach', '=', '1'))
print('số đo:', len(so_do))

# ---------- 7. Bản đồ: màn đã thắng luôn sáng ----------
c = L['ChonLevel']['events'][0]['events']
k = [e for e in c if e.get('conditions') and e['conditions'][0]['type']['value'] == 'SceneJustBegins' and tim(e.get('events', []), lambda x: co_hd(x, 'SetAnimationName', 'CotDen', '"hientai"'))][0]
idx = [j for j, x in enumerate(k['events']) if co_hd(x, 'SetAnimationName', 'CotDen', '"tat"')][0]
k['events'].insert(idx + 1, EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(CotDen.SoThuTu)]', '>', '0')],
                              [I('SetAnimationName', 'CotDen', '"sang"')], loai='ForEach', object='CotDen'))

# ---------- Chỉ chọn vật gần chuột nhất khi bấm (tránh bấm trúng ranh giới 2 ô) ----------
bam = tim([G['Gỡ'], G['Kéo thả'], G['Xoay']], lambda e: any(c['type']['value'] == 'IsCursorOnObject' and c['parameters'][0] == 'LinhKien' for c in e.get('conditions', [])))
for e in bam:
    j = [n for n, c in enumerate(e['conditions']) if c['type']['value'] == 'IsCursorOnObject' and c['parameters'][0] == 'LinhKien'][0]
    e['conditions'].insert(j + 1, I('PickNearest', 'LinhKien', 'CursorX()', 'CursorY()', ''))
print('chọn vật gần nhất:', len(bam))
# Không nhấc vật đang đổi sang kí hiệu (đang thu nhỏ / phóng to).
nhac = [e for e in G['Kéo thả']['events'] if co_hd(e, 'SetNumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1') and co_dk(e, 'NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')][0]
nhac['conditions'] += [I('NumberObjectVariable', 'LinhKien', 'BuocBienKiHieu', '!=', '1'), I('NumberObjectVariable', 'LinhKien', 'BuocBienKiHieu', '!=', '2')]

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong sửa lỗi')
