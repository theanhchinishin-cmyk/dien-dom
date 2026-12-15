# Đợt sửa 5: Sổ tay chia 3 trang theo chặng (tab trên cùng), mỗi trang 5 mục, chữ to dễ đọc.
# Mục chưa mở hiện ổ khóa của nhóm (OKhoa) và "Thắng màn n để mở".
import json, copy, uuid

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
L = {l['name']: l for l in d['layouts']}
s = L['SoTay']
ob = {o['name']: o for o in s['objects']}

res = d['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
        have.add(f)
    return f


def I(t, *ps, inv=False):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    return o


def EV(cond=(), act=(), sub=(), loai='Standard', **kw):
    e = {'type': 'BuiltinCommonInstructions::' + loai, 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}
    e.update(kw)
    return e


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def GROUP(name, evs):
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': evs}


def sprite(ten, anims, bien=()):
    o = copy.deepcopy(ob['KhungSoTay'])
    o['name'] = ten
    o['variables'] = [{'name': v, 'type': 'number', 'value': 0} for v in bien]
    base = o['animations'][0]
    o['animations'] = []
    for an, img in anims:
        a = copy.deepcopy(base); a['name'] = an
        a['directions'][0]['sprites'][0]['image'] = addres(img)
        o['animations'].append(a)
    return o


def text(ten, co, mau, font='Lexend.ttf', dam=False, can='left', bien=()):
    o = copy.deepcopy(ob['TxtMuc'])
    o['name'] = ten
    o['variables'] = [{'name': v, 'type': 'number', 'value': 0} for v in bien]
    c = o['content']
    c.update({'characterSize': co, 'color': mau, 'font': font, 'bold': dam, 'textAlignment': can})
    o.update({'characterSize': co, 'font': font, 'bold': dam, 'textAlignment': can})
    return o


def inst(ten, x, y, z=3, w=0, h=0, bien=None):
    i = {'angle': 0, 'customSize': bool(w), 'height': h, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()),
         'width': w, 'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []}
    if bien:
        i['initialVariables'] = [{'name': k, 'type': 'number', 'value': v} for k, v in bien.items()]
    return i


# Object mới
moi = [
    sprite('TabChang', [('thuong', 'assets/ui/Tab_sotay.png'), ('chon', 'assets/ui/Tab_sotay_chon.png')], ['SoThuTu']),
    text('TxtTabChang', 18, '255;255;255', 'assets/fonts/Font_Grian_sua.otf', True, 'center', ['SoThuTu']),
    sprite('OMuc', [('v', 'assets/ui/O_muc_sotay.png')], ['ViTri']),
    sprite('KhoaMuc', [('v', 'assets/OKhoa.png')], ['ViTri']),
    text('TxtTenMuc', 19, '255;197;49', 'Lexend.ttf', True, 'left', ['ViTri']),
    text('TxtNoiDungMuc', 16, '236;234;247', 'Lexend.ttf', False, 'left', ['ViTri']),
]
s['objects'] = [o for o in s['objects'] if o['name'] != 'TxtMuc'] + moi
s['objectsFolderStructure']['children'] = [c for c in s['objectsFolderStructure']['children'] if c.get('objectName') != 'TxtMuc'] + [{'objectName': o['name']} for o in moi]
s['instances'] = [i for i in s['instances'] if i['name'] != 'TxtMuc']
for i in s['instances']:
    if i['name'] == 'KhungSoTay': i['x'], i['y'] = 80, 140
    if i['name'] == 'TxtTieuDe': i['y'] = 22
    if i['name'] == 'NutVeMenu': i['x'], i['y'] = 40, 24
# 3 tab, mỗi tab 250 rộng
for k in range(3):
    s['instances'].append(inst('TabChang', 255 + k * 262, 80, 2, bien={'SoThuTu': k + 1}))
    s['instances'].append(inst('TxtTabChang', 255 + k * 262, 90, 3, 250, 30, {'SoThuTu': k + 1}))
# 5 ô mục: 2 cột (3 bên trái, 2 bên phải)
VT = [(110, 166), (110, 334), (110, 502), (670, 166), (670, 334)]
for k, (x, y) in enumerate(VT):
    s['instances'].append(inst('OMuc', x, y, 2, bien={'ViTri': k}))
    s['instances'].append(inst('KhoaMuc', x + 18, y + 18, 3, 26, 30, {'ViTri': k}))
    s['instances'].append(inst('TxtTenMuc', x + 20, y + 14, 3, 460, 26, {'ViTri': k}))
    s['instances'].append(inst('TxtNoiDungMuc', x + 20, y + 50, 3, 460, 96, {'ViTri': k}))
s['variables'] = [{'name': 'TrangSoTay', 'type': 'number', 'value': 1}, {'name': 'SoMuc', 'type': 'number', 'value': 0}]

s['events'] = [
    GROUP('Hiển thị sổ tay', [
        CM('Sổ tay chia 3 trang theo chặng (TrangSoTay = 1..3), mỗi trang 5 mục. Mỗi ô mục có ViTri = 0..4, nên số mục = (TrangSoTay − 1) × 5 + ViTri + 1. '
           'Màn đã thắng (Sao > 0) thì hiện tên và nội dung; chưa thắng thì hiện ổ khóa và "Thắng màn n để mở".'),
        EV([I('SceneJustBegins', '')],
           [I('TextObject::String', 'TxtTieuDe', '=', '"Sổ tay của Đóm"'), I('Video::Play', 'Background'),
            I('SetNumberVariable', 'TrangSoTay', '=', 'min(3, floor((min(MoKhoa, 15) - 1) / 5) + 1)')],
           [EV([], [I('TextObject::String', 'TxtTabChang', '=', '"Chặng " + ToString(TxtTabChang.SoThuTu) + ": " + TenChangSoTay[TxtTabChang.SoThuTu]')], loai='ForEach', object='TxtTabChang')]),
        CM('Mỗi khung hình: tô tab đang chọn, ghi chữ vào 5 ô mục theo trang.'),
        EV([], [I('SetAnimationName', 'TabChang', '"thuong"')]),
        EV([I('NumberObjectVariable', 'TabChang', 'SoThuTu', '=', 'TrangSoTay')], [I('SetAnimationName', 'TabChang', '"chon"')]),
        EV([], [I('SetNumberVariable', 'SoMuc', '=', '(TrangSoTay - 1) * 5 + TxtTenMuc.ViTri + 1')],
           [EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '>', '0')],
               [I('TextObject::String', 'TxtTenMuc', '=', 'ToString(SoMuc) + ". " + DuLieuLevel["L" + ToString(SoMuc)].SoTayTieuDe'),
                I('SetX', 'TxtTenMuc', '=', 'OMucX[TxtTenMuc.ViTri] + 20')]),
            EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '<=', '0')],
               [I('TextObject::String', 'TxtTenMuc', '=', 'ToString(SoMuc) + ". Chưa mở"'),
                I('SetX', 'TxtTenMuc', '=', 'OMucX[TxtTenMuc.ViTri] + 56')])], loai='ForEach', object='TxtTenMuc'),
        EV([], [I('SetNumberVariable', 'SoMuc', '=', '(TrangSoTay - 1) * 5 + TxtNoiDungMuc.ViTri + 1')],
           [EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '>', '0')],
               [I('TextObject::String', 'TxtNoiDungMuc', '=', 'DuLieuLevel["L" + ToString(SoMuc)].SoTayNoiDung')]),
            EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '<=', '0')],
               [I('TextObject::String', 'TxtNoiDungMuc', '=', '"Thắng màn " + ToString(SoMuc) + " để mở mục này."')])], loai='ForEach', object='TxtNoiDungMuc'),
        EV([], [I('SetNumberVariable', 'SoMuc', '=', '(TrangSoTay - 1) * 5 + KhoaMuc.ViTri + 1')],
           [EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '>', '0')], [I('Hide', 'KhoaMuc')]),
            EV([I('BuiltinCommonInstructions::CompareNumbers', 'Sao["L" + ToString(SoMuc)]', '<=', '0')], [I('Show', 'KhoaMuc', '')])],
           loai='ForEach', object='KhoaMuc'),
    ]),
    GROUP('Nút bấm', [
        CM('Bấm tab để đổi trang; bấm Về menu để quay lại màn hình đầu.'),
        EV([I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'TabChang', '', 'yes', '')],
           [I('SetNumberVariable', 'TrangSoTay', '=', 'TabChang.SoThuTu')]),
        EV([I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'NutVeMenu', '', 'yes', '')], [I('Scene', '', '"Menu"', '')]),
    ]),
]
s['variables'] += [
    {'name': 'TenChangSoTay', 'type': 'array', 'children': [{'type': 'string', 'value': v} for v in ['', 'Nguồn điện', 'Kí hiệu', 'Đồng hồ đo']]},
    {'name': 'OMucX', 'type': 'array', 'children': [{'type': 'number', 'value': x} for x, _ in VT]},
]
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong sổ tay')
