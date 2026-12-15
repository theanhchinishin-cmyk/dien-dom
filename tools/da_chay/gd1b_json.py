# Giai đoạn 1 (tiếp): nút Chọn màn trên bảng thắng, nút Chơi / Chơi lại và Về menu ở màn chọn level dùng ảnh của nhóm.
import json, copy, sys, uuid

SRC = sys.argv[1]
DST = sys.argv[2]
p = json.load(open(SRC, encoding='utf8'))
L = {l['name']: l for l in p['layouts']}
res = p['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True, 'alwaysLoaded': False})
        have.add(f)
    return f


def A(t, *ps): return {'type': {'value': t}, 'parameters': list(ps)}
def C(t, *ps): return {'type': {'value': t}, 'parameters': list(ps)}
def E(c, a, s=None): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': c, 'actions': a, 'events': s or []}


def set_image(o, img, anim=None):
    sp = o['animations'][0]['directions'][0]['sprites'][0]
    sp['image'] = addres(img)


# ================= bảng thắng (Level1-5)
for sc in [f'Level{i}' for i in range(1, 6)]:
    lay = L[sc]
    objs = {o['name']: o for o in lay['objects']}
    if 'NutChonManBang' not in objs:
        o = copy.deepcopy(objs['NutManTiep'])
        o['name'] = 'NutChonManBang'
        set_image(o, 'assets/Nut_chonman_bang.png')
        lay['objects'].append(o)
    for g in lay.get('objectsGroups', []):
        if g['name'] in ('NutBang', 'BangSpr') and not any(m['name'] == 'NutChonManBang' for m in g['objects']):
            g['objects'].append({'name': 'NutChonManBang'})
    # kích thước nút mới 160x51 / 160x48
    for n in ('NutManTiep', 'NutChoiLai'):
        pass

X = [e for e in p['externalEvents'] if e['name'] == 'Sự kiện chung các màn'][0]
thang = [e for e in X['events'] if e.get('name') == 'Thắng'][0]


def walk(evs):
    for e in evs:
        for a in e.get('actions', []):
            ps = a['parameters']
            if a['type']['value'] == 'Create' and ps[1] == 'NutManTiep':
                ps[2], ps[3] = '378', '520'
            if a['type']['value'] == 'Create' and ps[1] == 'NutChoiLai':
                ps[2], ps[3] = '742', '520'
        walk(e.get('events', []))


walk(thang['events'])
sub = thang['events'][1]['events']
cre = sub[7]
names = [a['parameters'][1] for a in cre['actions'] if a['type']['value'] == 'Create']
if 'NutChonManBang' not in names:
    # thứ tự trong event: ... NutManTiep, SetZOrder, NutChoiLai, SetZOrder -> thêm NutChonManBang ở giữa hai nút
    cre['actions'] += [A('Create', '', 'NutChonManBang', '560', '520', ''), A('SetZOrder', 'NutChonManBang', '=', '202')]
# ChonLevel click của bảng thắng nằm ở cùng group cũ: Sự kiện chung các màn group Thắng chứa các event bấm; thêm một event riêng đã đủ.

# objvars cho nút mới (S, Muc, Tho, BaseX, BaseY) trong group NutBang
for sc in [f'Level{i}' for i in range(1, 6)]:
    o = [o for o in L[sc]['objects'] if o['name'] == 'NutChonManBang'][0]
    have_v = {v['name'] for v in o.get('variables', [])}
    for n, v in [('BaseX', 0), ('BaseY', 0), ('S', 1), ('Muc', 1), ('Tho', 0)]:
        if n not in have_v:
            o.setdefault('variables', []).append({'name': n, 'type': 'number', 'value': v})

# ================= ChonLevel: Nut_choi / Nut_choilai, Nut_vemenu, ô khóa
C_ = L['ChonLevel']
objs = {o['name']: o for o in C_['objects']}
# NutChoi có 2 animation: choi / choilai
nc = objs['NutChoi']
a0 = nc['animations'][0]
a0['name'] = 'choi'
set_image(nc, 'assets/Nut_choi.png')
if len(nc['animations']) == 1:
    a1 = copy.deepcopy(a0)
    a1['name'] = 'choilai'
    a1['directions'][0]['sprites'][0]['image'] = addres('assets/Nut_choilai_map.png')
    nc['animations'].append(a1)
set_image(objs['NutVeMenu'], 'assets/Nut_vemenu.png')
for i in C_['instances']:
    if i['name'] == 'NutChoi':
        i['x'], i['y'] = 1090, 630
    if i['name'] == 'NutVeMenu':
        i['x'], i['y'] = 1118, 24
    if i['name'] == 'OSao':
        i['x'], i['y'] = 970, 24
    if i['name'] == 'TxtTongSao':
        i['x'], i['y'] = 1012, 34
C_['instances'] = [i for i in C_['instances'] if i['name'] != 'TxtNutChoi']
C_['objects'] = [o for o in C_['objects'] if o['name'] != 'TxtNutChoi']
s = json.dumps(C_['events'], ensure_ascii=False)
s = s.replace('{"type": {"value": "TextObject::String"}, "parameters": ["TxtNutChoi", "=", "\\"Chơi lại\\""]}',
              '{"type": {"value": "SetAnimationName"}, "parameters": ["NutChoi", "\\"choilai\\""]}')
s = s.replace('{"type": {"value": "TextObject::String"}, "parameters": ["TxtNutChoi", "=", "\\"Chơi\\""]}',
              '{"type": {"value": "SetAnimationName"}, "parameters": ["NutChoi", "\\"choi\\""]}')
C_['events'] = json.loads(s)
assert 'TxtNutChoi' not in s, 'còn tham chiếu TxtNutChoi'

json.dump(p, open(DST, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('ok')
