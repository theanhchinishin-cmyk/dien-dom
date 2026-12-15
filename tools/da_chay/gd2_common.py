# Hàm dùng chung cho các script Giai đoạn 2 (chỉ sinh event Điều kiện - Hành động chuẩn, không JavaScript).
import json, copy, uuid

SRC = '_x/Dom.gd1-done.json'
DST = 'Đóm.json'


def A(t, *ps):
    return {'type': {'value': t}, 'parameters': list(ps)}


def C(t, *ps, inv=False):
    d = {'type': {'value': t}, 'parameters': list(ps)}
    if inv:
        d['type']['inverted'] = True
    return d


def OR(*subs):
    return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(subs)}


def E(conds, acts, sub=None):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': conds, 'actions': acts, 'events': sub or []}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def G(name, evs, comment=None):
    if comment:
        evs = [CM(comment)] + evs
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group',
            'events': evs, 'parameters': []}


def WHILE(whiles, evs, conds=None):
    return {'type': 'BuiltinCommonInstructions::While', 'whileConditions': whiles, 'conditions': conds or [], 'actions': [], 'events': evs}


# --- điều kiện / hành động hay dùng
def SV(name, op, val): return C('StringVariable', name, op, val)
def NV(name, op, val): return C('NumberVariable', name, op, val)
def MS(var, op, val, obj='Manh'): return C('StringObjectVariable', obj, var, op, val)
def MN(var, op, val, obj='Manh'): return C('NumberObjectVariable', obj, var, op, val)
def LOAI(v): return MS('Loai', '=', f'"{v}"')
def LOAI_OR(*vs): return OR(*[LOAI(v) for v in vs])
def SETS(name, val): return A('SetStringVariable', name, '=', val)
def SETN(name, val, op='='): return A('SetNumberVariable', name, op, val)
def LOI(): return [SETN('LoiX', 'X'), SETN('LoiY', 'Y')]


def walk(evs, fn):
    """Duyệt mọi event; fn(event) trả True để dừng."""
    for e in evs:
        if fn(e):
            return True
        if walk(e.get('events', []), fn):
            return True
    return False


def find(evs, pred):
    out = []

    def f(e):
        if pred(e):
            out.append(e)
        return False
    walk(evs, f)
    return out


def sj(e):
    return json.dumps(e, ensure_ascii=False)


def has_cond(e, typ, *params):
    for c in e.get('conditions', []) + e.get('whileConditions', []):
        if c['type']['value'] == typ and c['parameters'][:len(params)] == list(params):
            return True
    return False


def has_act(e, typ, *params):
    for a in e.get('actions', []):
        if a['type']['value'] == typ and a['parameters'][:len(params)] == list(params):
            return True
    return False


def uid():
    return str(uuid.uuid4())


def inst(name, x, y, z=1, vars=None, w=None, h=None):
    i = {'angle': 0, 'customSize': w is not None, 'height': h or 0, 'layer': '', 'name': name, 'persistentUuid': uid(),
         'width': w or 0, 'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []}
    for k, v in (vars or {}).items():
        i['initialVariables'].append({'name': k, 'type': 'string' if isinstance(v, str) else 'number', 'value': v})
    return i


def svar(name, v):
    t = 'string' if isinstance(v, str) else 'number'
    return {'name': name, 'type': t, 'value': v}


def struct(name, d):
    ch = []
    for k, v in d.items():
        ch.append(struct(k, v) if isinstance(v, dict) else svar(k, v))
    return {'name': name, 'type': 'structure', 'children': ch}
