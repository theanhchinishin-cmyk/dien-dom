# Hàm dùng chung cho các script đợt 31 (dọn code). Không tự chạy.
import json

P = 'Đóm.json'


def load():
    return json.load(open(P, encoding='utf8'))


def save(d):
    json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)


def ins(c):
    s = ('NOT ' if c['type'].get('inverted') else '') + c['type']['value'] + '(' + ', '.join(c['parameters']) + ')'
    return s + ''.join('{' + ins(x) + '}' for x in c.get('subInstructions', []))


def ren(e):
    return ' & '.join(ins(c) for c in e.get('conditions', []) + e.get('whileConditions', [])) + ' -> ' + ' ; '.join(ins(a) for a in e.get('actions', []))


def ext(d, n):
    return next(x for x in d['externalEvents'] if x['name'] == n)['events']


def scene(d, n):
    return next(l for l in d['layouts'] if l['name'] == n)


def moi_danh_sach(d):
    """Mọi danh sách event gốc: External Events và event của từng scene."""
    for x in d['externalEvents']:
        yield x['name'], x['events']
    for l in d['layouts']:
        yield 'scene:' + l['name'], l['events']


def duyet(evs):
    for e in evs:
        yield e
        yield from duyet(e.get('events', []))


def xoa_event(evs, dk):
    """Xoá (đệ quy) mọi event mà dk(e) đúng. Trả về số event đã xoá."""
    n = 0
    giu = []
    for e in evs:
        if dk(e):
            n += 1
            continue
        if 'events' in e:
            n += xoa_event(e['events'], dk)
        giu.append(e)
    evs[:] = giu
    return n


def C(t, *p, inv=False, sub=None):
    c = {'type': {'value': t}, 'parameters': list(p)}
    if inv:
        c['type']['inverted'] = True
    if sub is not None:
        c['subInstructions'] = sub
    return c


A = C


def E(dk=(), hd=(), con=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(dk), 'actions': list(hd), 'events': list(con)}


def CM(text):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 109}, 'comment': text, 'comment2': ''}


def LAP(so, hd=(), con=()):
    return {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': so, 'conditions': [], 'actions': list(hd), 'events': list(con)}


def MOI(obj, dk=(), hd=(), con=()):
    return {'type': 'BuiltinCommonInstructions::ForEach', 'object': obj, 'conditions': list(dk), 'actions': list(hd), 'events': list(con)}


def HOAC(*sub):
    return C('BuiltinCommonInstructions::Or', sub=list(sub))


def loai(x, op='='):
    return C('StringObjectVariable', 'LinhKien', 'Loai', op, '"%s"' % x)


def tim(evs, *dau_hieu, so=1):
    """Tìm event (không phải comment) có đủ các dấu hiệu trong ren(e)."""
    kq = [e for e in duyet(evs) if 'comment' not in e and all(x in ren(e) for x in dau_hieu)]
    assert len(kq) == so, (dau_hieu, len(kq))
    return kq[0] if so == 1 else kq
