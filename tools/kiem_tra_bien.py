# Kiểm tra biến dùng trong external events so với biến đã khai báo (nguyên nhân của dòng đỏ trong GDevelop).
# Chạy: python -I -X utf8 tools/kiem_tra_bien.py
import json, re, collections
d = json.load(open('Đóm.json', encoding='utf8'))
glob = {v['name']: v for v in d['variables']}
scenes = [l for l in d['layouts'] if l['name'].startswith('Level')]
def tim(evs, ex):
    for e in evs:
        yield ex, e; yield from tim(e.get('events', []), ex)
def ins(e):
    for k in ('conditions', 'actions'):
        for a in e.get(k, []):
            yield a; yield from sub(a)
    for a in e.get('whileConditions', []): yield a
def sub(a):
    for s in a.get('subInstructions', []): yield s; yield from sub(s)
PATH = re.compile(r'\b([A-Za-z_]\w*)((?:\.[A-Za-z_]\w*|\[[^\]]*\])*)')
loi = collections.defaultdict(set)
for x in d['externalEvents']:
    for _, e in tim(x['events'], x['name']):
        for a in ins(e):
            t = a['type']['value']; p = a['parameters']
            if t == 'Tween::TweenSceneVariableNumber3':   # Tween biến của màn: (cảnh, tên tween, biến, giá trị tới, kiểu, số giây)
                p = [p[2]] + p
            if (re.search(r'(Set|Is|Compare)?(Number|String|Boolean)Variable$', t) and 'Object' not in t and 'Scene' not in t or t == 'Tween::TweenSceneVariableNumber3') and p:
                m = re.match(r'[A-Za-z_]\w*', p[0]); loi_root = m.group(0) if m else p[0]
                for l in scenes:
                    sv = {v['name'] for v in l['variables']}
                    if loi_root not in sv and loi_root not in glob: loi[(x['name'], 'biến chưa khai báo')].add(p[0])
            if re.search(r'Object(Number|String|Boolean)?Variable', t) and len(p) > 1:
                for l in scenes:
                    ob = {o['name']: o for o in l['objects']}
                    grp = {g['name'] for g in l.get('objectsGroups', [])}
                    bien = p[3] if 'Tween' in t else p[1]   # Tween biến đối tượng: (đối tượng, hành vi Tween, tên tween, biến, ...)
                    if p[0] in ob and not any(v['name'] == bien.split('.')[0].split('[')[0] for v in ob[p[0]].get('variables', [])):
                        loi[(x['name'], 'biến đối tượng ' + p[0])].add(bien)
            for q in p:
                for m in re.finditer(r'\b(SoLuongKhay|DuLieuLevel)((?:\[[^\]]*\])?)\.([A-Za-z_]\w*)(?:\.([A-Za-z_]\w*))?', q):
                    if m.group(1) == 'SoLuongKhay':
                        for l in scenes:
                            v = next((v for v in l['variables'] if v['name'] == 'SoLuongKhay'), None)
                            if not v or m.group(3) not in {c['name'] for c in v['children']}: loi[(x['name'], 'SoLuongKhay con')].add(m.group(3))
for (x, k), s in sorted(loi.items()): print(f'{x:28} {k}: {sorted(s)[:12]}')
print('XONG, số nhóm lỗi =', len(loi))
