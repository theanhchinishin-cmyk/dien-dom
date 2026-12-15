# Các bước dọn cuối (trước đây chạy tay): Menu đọc sao L6-L15, bỏ extension có sự kiện JavaScript, thêm comment cho Group thiếu.
import json, sys
sys.path.insert(0, 'tools')
from gd2_common import *

p = json.load(open('Đóm.json', encoding='utf8'))
M = [l for l in p['layouts'] if l['name'] == 'Menu'][0]
g = [x for x in M['events'] if x.get('name') == 'Khởi tạo'][0]
init = [e for e in g['events'] if e.get('type', '').endswith('Standard')][0]
have = sj(init)
for n in range(6, 21):
    if f'"SaoL{n}"' not in have:
        init['events'].append(E([C('GroupExists', '"DienDom"', f'"SaoL{n}"')],
                                [A('LireFichierExp', '"DienDom"', f'"SaoL{n}"', '', 'Tam'), SETN(f'Sao.L{n}', 'Tam')]))
p['eventsFunctionsExtensions'] = [e for e in p['eventsFunctionsExtensions'] if e['name'] != 'PanelSpriteButton']
p['resources']['resources'] = [r for r in p['resources']['resources'] if 'Yellow Jelly' not in r['name'] and 'Rubik' not in r['name']]
for lname, gname, cm in [('Menu', 'Nút bấm', 'Nút Play mở màn chọn level, nút Sổ tay mở các mục kiến thức đã mở khóa. Hành động chỉ chạy khi thả chuột.'),
                         ('ChonLevel', 'Bảng thông tin', 'Bảng góc phải dưới: màn đang chọn, chặng, tên màn, số sao và nút Chơi / Chơi lại.')]:
    L = [l for l in p['layouts'] if l['name'] == lname][0]
    for gg in L['events']:
        if gg.get('name') == gname and not any('comment' in k for k in gg['events'][:2]):
            gg['events'].insert(0, CM(cm))
json.dump(p, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('final ok', sj(p).count('JsCode'))
