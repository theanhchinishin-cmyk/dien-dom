# Đợt sửa 6: chỉnh giao diện theo lần soi thứ hai (so với asset của nhóm).
#  - Chữ dưới ô khay căn giữa đúng tâm ô (trước căn trái nên lệch khỏi hình).
#  - Thẻ chặng trên bản đồ: bỏ icon nét mảnh (nhà, bảng, đồng hồ, tia sét) - kiểu icon web không hợp asset nhóm;
#    chặng đã mở dùng ngôi sao của nhóm, chặng khoá dùng ổ khoá của nhóm (đã có sẵn KhoaChang).
#  - Chặng 4: chỉ ghi "Sắp có" một lần.
#  - Ô gợi ý / ô lỗi đã vẽ lại trong gd5_khung.py (bo góc, màu nút nhóm).
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
L = {l['name']: l for l in d['layouts']}


def tim(evs, pred):
    out = []
    for e in evs:
        if pred(e): out.append(e)
        out += tim(e.get('events', []), pred)
    return out


# 1. Chữ khay căn giữa: TxtKhay rộng 96px đặt dưới ô khay (ô 80px ở ViTriKhayX).
for l in d['layouts']:
    if not l['name'].startswith('Level'): continue
    for o in l['objects']:
        if o['name'] == 'TxtKhay':
            o['content']['textAlignment'] = 'center'; o['textAlignment'] = 'center'
for x in d['externalEvents']:
    for e in tim(x['events'], lambda e: True):
        for a in e.get('actions', []):
            p = a['parameters']
            if a['type']['value'] == 'Create' and len(p) > 2 and p[1] == 'TxtKhay':
                p[2] = 'ViTriKhayX - 25'
kt = [x for x in d['externalEvents'] if x['name'] == 'Khởi tạo'][0]
# Chữ khay cần chiều rộng cố định để căn giữa: đặt ngay sau khi tạo.
for e in tim(kt['events'], lambda e: any(a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtKhay' for a in e.get('actions', []))):
    i = [k for k, a in enumerate(e['actions']) if a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtKhay'][0]
    if not any(a['type']['value'] == 'TextObject::WrappingWidth' for a in e['actions']):
        e['actions'][i + 1:i + 1] = [{'type': {'value': 'TextObject::SetWrapping'}, 'parameters': ['TxtKhay', 'yes']},
                                     {'type': {'value': 'TextObject::WrappingWidth'}, 'parameters': ['TxtKhay', '=', '130']}]

# 2. Bản đồ: icon chặng -> sao của nhóm (Sao_sang) cho chặng mở, ẩn ở chặng khoá (đã có ổ khoá).
c = L['ChonLevel']
ob = {o['name']: o for o in c['objects']}
ic = ob['IconChang']
res = d['resources']['resources']
if not any(r['name'] == 'assets/Sao_sang.png' for r in res):
    res.append({'file': 'assets/Sao_sang.png', 'kind': 'image', 'metadata': '', 'name': 'assets/Sao_sang.png', 'smoothed': True, 'userAdded': True})
for an in ic['animations']:
    an['directions'][0]['sprites'][0]['image'] = 'assets/Sao_sang.png'
for i in c['instances']:
    if i['name'] == 'IconChang':
        i['customSize'] = True; i['width'] = 30; i['height'] = 30; i['x'] += 4; i['y'] += 2
for e in tim(c['events'], lambda e: True):
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'ChangeColor' and p[0] == 'IconChang':
            a['type']['value'] = 'ChangeColor'; p[1] = '"255;255;255"'
        if a['type']['value'] == 'Opacity' and p[0] == 'IconChang':
            p[2] = '0'
        if a['type']['value'] == 'TextObject::String' and p[0] == 'TxtSaoChang' and p[2] == '"Sắp có"':
            p[2] = '""'
for v in c['variables']:
    if v['name'] == 'TenChang':
        for ch in v.get('children', []):
            if ch.get('value') == 'Chưa có màn': ch['value'] = 'Sắp có'
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong ui đợt 6')
