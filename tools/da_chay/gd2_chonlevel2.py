# Dọn màn chọn level: chỉ còn 3 thẻ chặng đặt phía trên đường đi, không đè cột đèn; chữ chặng gọn.
import json, sys
sys.path.insert(0, 'tools')
from gd2_common import *
p = json.load(open('Đóm.json', encoding='utf8'))
CL = [l for l in p['layouts'] if l['name'] == 'ChonLevel'][0]
keep_so = {1, 2, 3}
POS = {1: (40, 330), 2: (470, 190), 3: (940, 120)}   # thẻ phía trên các cụm đèn L1-5, L6-10, L11-15
ICON_OFF = (81, 67)
ins = []
for i in CL['instances']:
    if i['name'] in ('TheChang', 'IconChang', 'KhoaChang', 'TxtSoChang', 'TxtTenChang', 'TxtMetaChang'):
        so = next((v['value'] for v in i['initialVariables'] if v['name'] == 'So'), None)
        if i['name'] == 'KhoaChang':
            if so in (2, 3):
                x0, y0 = POS[so]; i['x'], i['y'] = x0 + 130, y0 + 76
                ins.append(i)
            continue
        if so not in keep_so: continue
        x0, y0 = POS[so]
        off = {'TheChang': (0, 0), 'IconChang': (81, 67), 'TxtSoChang': (14, 11), 'TxtTenChang': (14, 34), 'TxtMetaChang': (110, 12)}[i['name']]
        i['x'], i['y'] = x0 + off[0], y0 + off[1]
    ins.append(i)
CL['instances'] = ins
for v in CL['variables']:
    if v['name'] == 'TenChang':
        v['children'] = [{'type': 'string', 'value': s} for s in ['', 'Nguồn điện', 'Kí hiệu', 'Đồng hồ đo']]
# thẻ: "Chặng N" và tên ngắn; phần "x/15 sao" tính theo từng chặng
s = json.dumps(CL['events'], ensure_ascii=False)
s = s.replace('\\"Màn \\" + ToString(Chon) + \\" · \\" + TenChang[1 + floor((Chon - 1) / 5)]', '\\"Màn \\" + ToString(Chon) + \\" · Chặng \\" + ToString(1 + floor((Chon - 1) / 5)) + \\": \\" + TenChang[1 + floor((Chon - 1) / 5)]')
CL['events'] = json.loads(s)
for g in CL['events']:
    if g.get('name') == 'Khởi tạo':
        for e in g['events']:
            if e.get('type', '').endswith('Standard') and has_cond(e, 'SceneJustBegins'):
                for k in list(e['events']):
                    for a in k.get('actions', []):
                        if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtMetaChang' and 'sao' in a['parameters'][2]:
                            k['conditions'] = [c for c in k['conditions'] if True]
                # chữ "x/15 sao" theo từng chặng
                e['events'].append(E([C('NumberObjectVariable', 'TxtMetaChang', 'So', '=', '1')],
                                    [A('TextObject::String', 'TxtMetaChang', '=', 'ToString(' + ' + '.join(f'Sao.L{i}' for i in range(1, 6)) + ') + "/15 sao"')]))
                e['events'].append(E([C('NumberObjectVariable', 'TxtMetaChang', 'So', '=', '2'), C('NumberObjectVariable', 'TxtMetaChang', 'So', '<=', 'ChangHienTai')],
                                    [A('TextObject::String', 'TxtMetaChang', '=', 'ToString(' + ' + '.join(f'Sao.L{i}' for i in range(6, 11)) + ') + "/15 sao"')]))
                e['events'].append(E([C('NumberObjectVariable', 'TxtMetaChang', 'So', '=', '3'), C('NumberObjectVariable', 'TxtMetaChang', 'So', '<=', 'ChangHienTai')],
                                    [A('TextObject::String', 'TxtMetaChang', '=', 'ToString(' + ' + '.join(f'Sao.L{i}' for i in range(11, 16)) + ') + "/15 sao"')]))
# bỏ các event 'ChangHienTai' chỉ dùng chặng 4,5 trên TheChang (không còn instance) - giữ nguyên, vô hại
json.dump(p, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('ok')
