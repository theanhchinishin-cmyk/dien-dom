# Giai đoạn 1 (phần project): dùng nút Sprite của nhóm ở Menu, font Grian cho tên level/tiêu đề, hover 1.05 / nhấn 0.95.
import json, copy, sys, uuid

SRC = sys.argv[1]
DST = sys.argv[2]
p = json.load(open(SRC, encoding='utf8'))
L = {l['name']: l for l in p['layouts']}
res = p['resources']['resources']
have = {r['name'] for r in res}


def addres(f, kind='image'):
    if f not in have:
        r = {'file': f, 'kind': kind, 'metadata': '', 'name': f, 'userAdded': True}
        if kind == 'image':
            r.update(smoothed=True, alwaysLoaded=False)
        res.append(r)
        have.add(f)
    return f


def A(t, *ps): return {'type': {'value': t}, 'parameters': list(ps)}
def C(t, *ps): return {'type': {'value': t}, 'parameters': list(ps)}
def E(c, a, s=None): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': c, 'actions': a, 'events': s or []}


# ---- font Grian cho tên level, tiêu đề bảng thắng, tiêu đề Sổ tay (và tên level trên bản đồ)
FONT = 'assets/fonts/Font_Grian.otf'
addres(FONT, 'font')


def set_font(layout, names):
    for o in L[layout]['objects']:
        if o['name'] in names:
            o['font'] = FONT
            o['content']['font'] = FONT


for sc in ['Level1', 'Level2', 'Level3', 'Level4', 'Level5']:
    set_font(sc, ('TxtTenLevel', 'TxtThang'))
set_font('SoTay', ('TxtTieuDe',))
set_font('ChonLevel', ('TxtPanelTen',))

# ---- Menu: Sprite NutPlay / NutSoTay thay hai nút Jelly
M = L['Menu']
tpl = [o for o in L['ChonLevel']['objects'] if o['name'] == 'NutVeMenu'][0]


def sprite(name, img):
    o = copy.deepcopy(tpl)
    o['name'] = name
    o['variables'] = [{'name': n, 'type': 'number', 'value': v} for n, v in [('S', 1), ('Muc', 1)]]
    o['animations'][0]['directions'][0]['sprites'][0]['image'] = addres(img)
    return o


M['objects'] = [o for o in M['objects'] if o['name'] not in ('PlayButton', 'CollectionButton', 'YellowJellyButton', 'NutSoTay', 'Nen')]
M['objects'] += [sprite('NutPlay', 'assets/Nut_play.png'), sprite('NutSoTay', 'assets/Nut_sotay.png')]
M['instances'] = [i for i in M['instances'] if i['name'] not in ('PlayButton', 'CollectionButton')]


def inst(name, x, y, z):
    return {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': name, 'persistentUuid': str(uuid.uuid4()), 'width': 0,
            'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []}


M['instances'] += [inst('NutPlay', 510, 372, 3), inst('NutSoTay', 510, 506, 4)]
for g in M['events']:
    if g.get('name') == 'Nút bấm':
        g['events'] = [
            E([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutPlay', '', 'yes', '')], [A('Scene', '', '"ChonLevel"', '')]),
            E([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutSoTay', '', 'yes', '')], [A('Scene', '', '"SoTay"', '')]),
        ]
    if g.get('name') == 'Chuyển động UI':
        s = json.dumps(g, ensure_ascii=False).replace('PlayButton', 'NutPlay').replace('CollectionButton', 'NutSoTay')
        g.clear()
        g.update(json.loads(s))

M['events'] = [g for g in M['events'] if g.get('name') != 'Phản hồi nút']
M['events'].append({'colorB': 120, 'colorG': 160, 'colorR': 60, 'creationTime': 0, 'name': 'Phản hồi nút', 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'parameters': [], 'events': [
    {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0},
     'comment': 'Rê chuột phóng 1.05, nhấn xuống 0.95; hành động chỉ chạy khi thả chuột (MouseButtonReleased trong group Nút bấm).'},
    E([], [A('SetNumberObjectVariable', 'NutPlay', 'Muc', '=', '1'), A('SetNumberObjectVariable', 'NutSoTay', 'Muc', '=', '1')]),
    E([C('IsCursorOnObject', 'NutPlay', '', 'yes', '')], [A('SetNumberObjectVariable', 'NutPlay', 'Muc', '=', '1.05')]),
    E([C('IsCursorOnObject', 'NutSoTay', '', 'yes', '')], [A('SetNumberObjectVariable', 'NutSoTay', 'Muc', '=', '1.05')]),
    E([C('IsCursorOnObject', 'NutPlay', '', 'yes', ''), C('MouseButtonPressed', '', 'Left')], [A('SetNumberObjectVariable', 'NutPlay', 'Muc', '=', '0.95')]),
    E([C('IsCursorOnObject', 'NutSoTay', '', 'yes', ''), C('MouseButtonPressed', '', 'Left')], [A('SetNumberObjectVariable', 'NutSoTay', 'Muc', '=', '0.95')]),
    E([], [
        A('SetNumberObjectVariable', 'NutPlay', 'S', '+', '(NutPlay.Muc - NutPlay.S) * min(1, TimeDelta() * 16)'),
        A('ChangeScale', 'NutPlay', '=', 'NutPlay.S'),
        A('SetNumberObjectVariable', 'NutSoTay', 'S', '+', '(NutSoTay.Muc - NutSoTay.S) * min(1, TimeDelta() * 16)'),
        A('ChangeScale', 'NutSoTay', '=', 'NutSoTay.S'),
    ]),
]})

# ---- Level: hover 1.07/0.94 -> 1.05/0.95 (đúng đặc tả); khay giữ 1.1/0.92 cho dễ thấy
X = [e for e in p['externalEvents'] if e['name'] == 'Sự kiện chung các màn'][0]
for g in X['events']:
    if g.get('name') == 'Chuyển động UI':
        s = json.dumps(g, ensure_ascii=False).replace('"1.07"', '"1.05"').replace('"0.94"', '"0.95"')
        g.clear()
        g.update(json.loads(s))
for g in L['ChonLevel']['events']:
    if g.get('name') == 'Chuyển động UI':
        s = json.dumps(g, ensure_ascii=False).replace('"1.07"', '"1.05"').replace('"0.94"', '"0.95"')
        g.clear()
        g.update(json.loads(s))
json.dump(p, open(DST, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('ok')
