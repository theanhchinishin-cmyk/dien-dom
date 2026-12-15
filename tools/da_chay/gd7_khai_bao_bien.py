# Đợt 7d: GDevelop gạch đỏ "SoLuongKhay.nguon_kh..." vì biến con chưa khai báo trong scene.
# Bổ sung vào SoLuongKhay của mọi scene các vật có trong DuLieuLevel.Khay (số, mặc định 0).
import json, uuid
P = 'Đóm.json'; d = json.load(open(P, encoding='utf8'))
dl = next(x for x in d['variables'] if x['name'] == 'DuLieuLevel')
khay = [g['name'] for g in next(c for c in dl['children'][0]['children'] if c['name'] == 'Khay')['children']]
n = 0
for l in d['layouts']:
    for v in l['variables']:
        if v['name'] == 'SoLuongKhay':
            have = {c['name'] for c in v['children']}
            for k in khay:
                if k not in have:
                    v['children'].append({'name': k, 'persistentUuid': str(uuid.uuid4()), 'type': 'number', 'value': 0}); n += 1
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('thêm', n, 'biến con')
