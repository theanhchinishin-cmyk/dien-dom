import json, sys
p = json.load(open(sys.argv[1], encoding='utf8'))
X = [e for e in p['externalEvents'] if e['name'] == 'Sự kiện chung các màn'][0]
def cs(e): return [(('!' if c['type'].get('inverted') else '') + c['type']['value'], c['parameters'][:4]) for c in e.get('conditions', []) + e.get('whileConditions', [])]
def dump(e, d=0, mx=99):
    if 'comment' in e: print(' ' * d + '#', e['comment'][:100]); return
    if e['type'].endswith('Group'): print(' ' * d + 'G', e['name']); [dump(k, d + 1, mx) for k in e['events']]; return
    print(' ' * d + e['type'].split('::')[-1], e.get('object', ''), cs(e)[:5])
    for x in e.get('actions', [])[:6]: print(' ' * d + '  ->', x['type']['value'], x['parameters'][:4])
    if d < mx:
        for k in e.get('events', []): dump(k, d + 2, mx)
g = [e for e in X['events'] if e.get('name') == sys.argv[2]][0]
dump(g, 0, int(sys.argv[3]) if len(sys.argv) > 3 else 99)
