# Đợt sửa 4, bước 2 (chạy sau gd4_doiten.py):
#  - sửa lỗi: công tắc kí hiệu bị nhấc lên khi bấm, đèn kí hiệu không tối, event trùng ở ChonLevel
#  - kìm Gỡ: gỡ xong (hoặc bấm ra chỗ khác) thì tự thôi chế độ Gỡ
#  - nền ô: ô có sẵn (tối, ổ khóa) và ô người chơi lắp (viền xanh) + chú thích dưới bảng mạch
#  - thẻ "Vật thật → Kí hiệu" khi một vật đổi thành kí hiệu, nút "Kí hiệu" mở bảng kí hiệu đã học
#  - viết lại ghi chú (comment) cho dễ hiểu
import json, copy, uuid

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]
L = {l['name']: l for l in d['layouts']}


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=(), loai='Standard', **kw):
    e = {'type': 'BuiltinCommonInstructions::' + loai, 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}
    e.update(kw)
    return e


def CM(text):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': text}


def GROUP(name, evs):
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': evs}


def OR(*xs): return I('BuiltinCommonInstructions::Or', sub=list(xs))


# ============ Tài nguyên + object mới ============
res = d['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
        have.add(f)
    return f


def sprite_tu(mau, ten, anims, bien=None):
    o = copy.deepcopy(mau)
    o['name'] = ten
    if bien is not None: o['variables'] = bien
    base = o['animations'][0]
    o['animations'] = []
    for an, img in anims:
        a = copy.deepcopy(base)
        a['name'] = an
        a['directions'][0]['sprites'][0]['image'] = addres(img)
        o['animations'].append(a)
    return o


K = 'assets/kyhieu/'
for l in LV:
    ob = {o['name']: o for o in l['objects']}
    mau = ob['VienLoi']
    moi = [
        sprite_tu(mau, 'NenOVat', [('codinh', K + 'nen_codinh.png'), ('didong', K + 'nen_didong.png')]),
        sprite_tu(mau, 'ChuThichO', [('v', K + 'chu_thich.png')]),
        sprite_tu(mau, 'TheKiHieu', [(k, K + 'the_' + k + '.png') for k in ['nguon', 'den', 'congtac', 'ampe', 'von']]
                  + [('bang' + str(n), K + 'bang_kihieu_' + str(n) + '.png') for n in range(1, 6)]),
        sprite_tu(mau, 'NutDaHieu', [('v', K + 'nut_dahieu.png')]),
        sprite_tu(ob['NenToi'], 'NenToiThe', [('v', 'assets/ui/Man_toi.png')]),
        sprite_tu(ob['NutGoiY'], 'NutKiHieu', [('v', K + 'nut_kihieu.png')]),
    ]
    l['objects'] += moi
    l['objectsFolderStructure']['children'] += [{'objectName': o['name']} for o in moi]
    l['instances'] += [
        {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'ChuThichO', 'persistentUuid': str(uuid.uuid4()),
         'width': 0, 'x': 124, 'y': 541, 'zOrder': -5, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []},
        {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'NutKiHieu', 'persistentUuid': str(uuid.uuid4()),
         'width': 0, 'x': 1094, 'y': 282, 'zOrder': 2, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []},
    ]
    for g in l['objectsGroups']:
        if g['name'] == 'NhomNutPhai': g['objects'].append({'name': 'NutKiHieu'})
    for n, t, v in [('TheKiHieuMan', 'string', ''), ('TheDaMo', 'number', 0), ('TrangThaiTruocThe', 'string', ''),
                    ('SoKiHieuDaHoc', 'number', 0), ('VuaGo', 'number', 0)]:
        l['variables'].append({'name': n, 'type': t, 'value': v})

# Dữ liệu: thẻ kí hiệu của từng màn và số kí hiệu đã học trước khi vào màn.
THE = {6: 'nguon', 7: 'den', 8: 'congtac', 12: 'ampe', 14: 'von'}
DA_HOC = {6: 0, 7: 1, 8: 2, 9: 3, 10: 3, 11: 3, 12: 3, 13: 4, 14: 4, 15: 5}
dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
for c in dl['children']:
    n = int(c['name'][1:])
    c['children'].append({'name': 'TheKiHieu', 'type': 'string', 'value': THE.get(n, '')})
    c['children'].append({'name': 'SoKiHieuDaHoc', 'type': 'number', 'value': DA_HOC.get(n, 0)})

# ============ Sự kiện chung các màn ============
# Khởi tạo: đọc thẻ kí hiệu của màn; màn chưa học kí hiệu nào thì bỏ nút "Kí hiệu".
kt = G['Khởi tạo']['events'][1]
kt['actions'] += [I('SetStringVariable', 'TheKiHieuMan', '=', 'DuLieuLevel[MaMan].TheKiHieu'),
                  I('SetNumberVariable', 'SoKiHieuDaHoc', '=', 'DuLieuLevel[MaMan].SoKiHieuDaHoc')]
kt['events'].append(EV([I('NumberVariable', 'SoKiHieuDaHoc', '=', '0')], [I('Delete', 'NutKiHieu', '')]))

# Lỗi 2: đèn kí hiệu cũng tối đi khi mạch chưa đúng.
def them_den_kh(e):
    orr = e['conditions'][0]
    assert orr['type']['value'] == 'BuiltinCommonInstructions::Or'
    orr['subInstructions'].append(I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"den_kh"'))
cn = G['Cập nhật cạnh hở']['events'][1]['events']
e16 = [e for e in cn if e.get('actions') and e['actions'][0]['type']['value'] == 'ChangeColor'][0]
them_den_kh(e16)
them_den_kh(G['Đèn']['events'][1]['events'][0])

# Lỗi 1: bấm công tắc kí hiệu không làm nó bị nhấc lên.
for e in G['Kéo thả']['events']:
    cs = [c['parameters'] for c in e.get('conditions', [])]
    if ['LinhKien', 'CoDinh', '=', '0'] in cs and ['LinhKien', 'Loai', '!=', '"congtac"'] in cs:
        e['conditions'].append(I('StringObjectVariable', 'LinhKien', 'Loai', '!=', '"congtac_kh"'))
        break
else:
    raise SystemExit('không tìm thấy event nhấc vật')

# Kìm: gỡ xong một vật là thôi chế độ Gỡ.
go = G['Gỡ']['events']
go[1]['events'][0]['actions'][0]['parameters'][2] = '"Chế độ Gỡ: bấm vào một vật cậu đã lắp để trả nó về khay."'
go[1]['events'][1]['actions'][0]['parameters'][2] = '"Đã thôi chế độ Gỡ."'
go[2]['events'][0]['actions'].append(I('SetNumberVariable', 'VuaGo', '=', '1'))
r = go[2]['events'][1]['actions']
r.insert(0, I('TextObject::String', 'TxtThoai', '=', '"Đã gỡ " + LinhKien.Ten + " về khay."'))
r.append(I('SetNumberVariable', 'VuaGo', '=', '1'))
G['Theo dõi chuột']['events'].insert(1, EV(
    [I('NumberVariable', 'CheDoGo', '=', '1'), I('MouseButtonPressed', '', 'Left'), I('NumberVariable', 'DangGiuChuot', '=', '0'),
     I('IsCursorOnObject', 'NutKim', '', 'yes', '', inv=True)],
    [I('SetNumberVariable', 'CheDoGo', '=', '0')],
    [EV([I('NumberVariable', 'VuaGo', '=', '0')], [I('TextObject::String', 'TxtThoai', '=', '"Đã thôi chế độ Gỡ."')]),
     EV([], [I('SetNumberVariable', 'VuaGo', '=', '0')])]))
G['Theo dõi chuột']['events'].insert(1, CM(
    'Kìm chỉ dùng cho một lần bấm: đang ở chế độ Gỡ mà bấm chuột (trừ bấm lại vào kìm) thì thôi chế độ Gỡ. '
    'Event này đặt ở cuối để các group phía trên xử lý cú bấm trước. VuaGo = 1 nghĩa là cú bấm này vừa gỡ (hoặc chạm) một vật nên Đóm không nói "Đã thôi".'))

# Nền ô: vẽ lại mỗi khung hình dưới từng vật trên bảng mạch.
nen = GROUP('Nền ô', [
    CM('Mỗi vật trên bảng mạch có một ô nền bên dưới để nhìn là biết: ô tối có ổ khóa = có sẵn, không gỡ được (CoDinh = 1); '
       'ô viền xanh nét đứt = người chơi lắp, kéo, gỡ được. Xóa rồi vẽ lại mỗi khung hình nên luôn đúng vị trí.'),
    EV([], [I('Delete', 'NenOVat', '')]),
    EV([I('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '0'), I('NumberObjectVariable', 'LinhKien', 'Cot', '>=', '0')],
       [I('Create', '', 'NenOVat', '40 + 96 * LinhKien.Cot', '60 + 96 * LinhKien.Hang', ''), I('SetZOrder', 'NenOVat', '=', '-3')],
       [EV([I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1')], [I('SetAnimationName', 'NenOVat', '"codinh"')]),
        EV([I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')], [I('SetAnimationName', 'NenOVat', '"didong"')])],
       loai='ForEach', object='LinhKien'),
])

# Thẻ kí hiệu.
def mo_the(anim, y_the, y_nut):
    return [I('SetStringVariable', 'TrangThaiTruocThe', '=', 'TrangThaiGame'), I('SetStringVariable', 'TrangThaiGame', '=', '"xemthe"'),
            I('Create', '', 'NenToiThe', '0', '0', ''), I('ChangeScale', 'NenToiThe', '=', '20'), I('SetZOrder', 'NenToiThe', '=', '300'),
            I('Create', '', 'TheKiHieu', '340', y_the, ''), I('SetZOrder', 'TheKiHieu', '=', '301'), I('SetAnimationName', 'TheKiHieu', anim),
            I('Create', '', 'NutDaHieu', '555', y_nut, ''), I('SetZOrder', 'NutDaHieu', '=', '302')]

the = GROUP('Thẻ kí hiệu', [
    CM('Giúp người chơi hiểu hình mới là kí hiệu. Khi một vật vừa đổi xong sang kí hiệu (BuocBienKiHieu = 3), hiện thẻ "Vật thật → Kí hiệu" '
       '(TheKiHieuMan lấy từ DuLieuLevel, mỗi màn hiện một lần nhờ TheDaMo). Trong lúc xem thẻ, TrangThaiGame = "xemthe" nên mọi thao tác khác tạm dừng; '
       'bấm "Đã hiểu" thì trả lại trạng thái cũ (TrangThaiTruocThe). Nếu màn đã thắng, bảng thắng hiện sau khi đóng thẻ.'),
    EV([I('StringVariable', 'TheKiHieuMan', '!=', '""'), I('NumberVariable', 'TheDaMo', '=', '0'),
        OR(I('NumberObjectVariable', 'LinhKien', 'BuocBienKiHieu', '=', '3'), I('NumberObjectVariable', 'HopPin', 'BuocBienKiHieu', '=', '3'))],
       [I('SetNumberVariable', 'TheDaMo', '=', '1'), I('SetNumberVariable', 'SoKiHieuDaHoc', '+', '1')] + mo_the('TheKiHieuMan', '170', '524')),
    CM('Bấm "Đã hiểu": đóng thẻ hoặc bảng kí hiệu.'),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"xemthe"'), I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'NutDaHieu', '', 'yes', '')],
       [I('Delete', 'NenToiThe', ''), I('Delete', 'TheKiHieu', ''), I('Delete', 'NutDaHieu', ''),
        I('SetStringVariable', 'TrangThaiGame', '=', 'TrangThaiTruocThe')]),
    CM('Nút "Kí hiệu" (từ màn 7): mở bảng các kí hiệu đã học, bảng thứ SoKiHieuDaHoc (1 đến 5 dòng).'),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"choi"'), I('NumberVariable', 'DangKeo', '=', '0'), I('NumberVariable', 'SoKiHieuDaHoc', '>', '0'),
        I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'NutKiHieu', '', 'yes', '')],
       mo_the('"bang" + ToString(min(SoKiHieuDaHoc, 5))', '95', '577')),
])
X.insert(len(X) - 2, nen)  # trước "Chuyển động UI" và "Biến thành kí hiệu" (thứ tự không ảnh hưởng)
X.append(the)

# ============ ChonLevel: bỏ event trùng / ghi sai rồi bị ghi đè ============
ch = L['ChonLevel']['events'][0]['events']
def la_ghi_sao(e):
    a = e.get('actions', [])
    return a and a[0]['type']['value'] == 'TextObject::String' and a[0]['parameters'][0] == 'TxtSaoChang' and '/15 sao' in a[0]['parameters'][2]
# Nhóm thứ nhất (0.2.x) có 3 event ghi số sao; nhóm 0.4.x có lại 3 event đó + 1 event ghi sai. Bỏ 3 event ở 0.2.x và event ghi sai ở 0.4.x.
e02 = ch[2]; e04 = ch[4]
e02['events'] = [s for s in e02['events'] if not la_ghi_sao(s)]
e04['events'] = [s for s in e04['events'] if not (la_ghi_sao(s) and s['conditions'][0]['parameters'][1:] == ['SoThuTu', '=', 'ChangHienTai'])]

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong sửa')
