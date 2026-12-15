# Soi định danh trong biểu thức / tên đối tượng của external events so với scene gắn kèm (associatedLayout).
import json, re, collections
d = json.load(open('Đóm.json', encoding='utf8'))
L = {l['name']: l for l in d['layouts']}
glob = {v['name'] for v in d['variables']}
FUNC_OK = set()
def tim(evs):
    for e in evs:
        yield e; yield from tim(e.get('events', []))
def ins(e):
    def sub(a):
        for s in a.get('subInstructions', []): yield s; yield from sub(s)
    for k in ('conditions', 'actions', 'whileConditions'):
        for a in e.get(k, []): yield a; yield from sub(a)
TOK = re.compile(r'(?<![\w.])([A-Za-z_]\w*)(?!\w)(\s*\()?')
res = collections.defaultdict(collections.Counter)
for x in d['externalEvents']:
    l = L[x.get('associatedLayout') or 'Level1']
    names = {v['name'] for v in l['variables']} | glob | {o['name'] for o in l['objects']} | {g['name'] for g in l.get('objectsGroups', [])}
    names |= {'CursorX', 'CursorY', 'TimeDelta', 'Count', 'clamp', 'min', 'max', 'round', 'floor', 'abs', 'ToString', 'ToNumber', 'sqrt', 'yes', 'no', 'true', 'false', 'MouseX', 'Pi', 'mod', 'Lerp', 'lerp', 'if', 'ceil', 'sign', 'pow', 'sin', 'cos', 'int', 'rint', 'GetArgumentAsString', 'StrLength', 'SubStr', 'Random', 'RandomInRange', 'Time', 'SceneWindowWidth', 'SceneWindowHeight', 'TimerElapsedTime', 'LayerDefaultZOrder'}
    names |= {v['name'] for o in l['objects'] for v in o.get('variables', [])} | {b['name'] for o in l['objects'] for b in o.get('behaviors', [])}
    names |= {o['name'] for o in d.get('objects', [])} | {v['name'] for o in d.get('objects', []) for v in o.get('variables', [])}  # object toàn cục (đợt 30)
    names |= {'Escape', 'Left', 'Right', 'Middle', 'F2', 'F3', 'r', 'R', 'assets', 'amthanh', 'dung', 'sai', 'go', 'nhac', 'xoay', 'nut', 'thang', 'congtac', 'dat', 'nhac_menu', 'nhac_man', 'nhac_bang_chuyen'}
    for e in tim(x['events']):
        objs = [e['object']] if e.get('object') else []
        for a in ins(e):
            for i, q in enumerate(a['parameters']):
                if not isinstance(q, str) or not q: continue
                s = re.sub(r'"[^"]*"', '""', q)
                for m in TOK.finditer(s):
                    t = m.group(1)
                    if m.group(2): continue  # hàm: bỏ qua
                    if t in names or re.fullmatch(r'\d+', t) or t in ('and', 'or'): continue
                    res[x['name']][t] += 1
for n, c in sorted(res.items()): print(f'{n:26}', dict(c.most_common(14)))
print('XONG')
