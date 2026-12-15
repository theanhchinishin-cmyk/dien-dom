# Đợt 7b: hộp pin = NGUYÊN ảnh nhóm "18-10/Des Game Điện Đóm (8).png" (không cắt, không chỉnh, giữ nền đen).
# Ảnh rộng hơn 1 ô nên lùi sang trái: mép phải ảnh trùng mép phải ô hộp cũ (x = 232), cao 3 hàng (288).
# Mạch giữ nguyên. Khi biến thành kí hiệu nguồn (màn 6) thì trả về đúng ô cũ 96x288.
import json
from PIL import Image
SRC = 'assets/hoppin_des8.png'  # chép y nguyên từng byte từ 18-10/Des Game Điện Đóm (8).png, chỉ đổi tên cho bản web tải được
w0, h0 = Image.open(SRC).size
W = round(288 * w0 / h0); X = 232 - W
P = 'Đóm.json'; d = json.load(open(P, encoding='utf8'))
R = d['resources']['resources']
R[:] = [r for r in R if r['name'] not in ('18-10/Des Game Điện Đóm (8).png', 'assets/hoppin/hop.png', 'assets/hoppin/bang_cuc.png')]
if not any(r['name'] == SRC for r in R):
    R.append({'file': SRC, 'kind': 'image', 'metadata': '', 'name': SRC, 'smoothed': True, 'userAdded': True})
for l in d['layouts']:
    l['objects'] = [o for o in l['objects'] if o['name'] != 'BangCucHop']
    for o in l['objects']:
        if o['name'] == 'HopPin':
            for a in o['animations']:
                if a['name'] == 'hop':
                    for dd in a['directions']:
                        for s in dd['sprites']: s['image'] = SRC
for el in d['externalLayouts']:
    el['instances'] = [i for i in el['instances'] if i['name'] != 'BangCucHop']
    for i in el['instances']:
        if i['name'] == 'HopPin':
            i['x'] = X; i['customSize'] = True; i['width'] = W; i['height'] = 288
def tim(evs):
    for e in evs:
        yield e; yield from tim(e.get('events', []))
x17 = next(x for x in d['externalEvents'] if x['name'] == 'Biến thành kí hiệu')
for e in tim(x17['events']):
    if 'actions' in e:
        e['actions'] = [a for a in e['actions'] if not (a['type']['value'] in ('Width', 'Height', 'MettreX') and a['parameters'][0] == 'HopPin')]
x17['events'] = [e for e in x17['events'] if 'BangCucHop' not in json.dumps(e, ensure_ascii=False)]
for e in tim(x17['events']):
    acts = e.get('actions', [])
    if any(a['type']['value'] == 'SetAnimationName' and a['parameters'][:2] == ['HopPin', '"kh"'] for a in acts) \
            and not any(a['type']['value'] == 'MettreX' and a['parameters'][0] == 'HopPin' for a in acts):
        # tween "phong" phóng từ tâm: đặt tâm vào giữa ô cũ (136 + 48) để kí hiệu 96x288 nằm đúng ô.
        acts.append({'type': {'value': 'MettreX'}, 'parameters': ['HopPin', '=', '184 - HopPin.Width() / 2']})
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong: ảnh (8) nguyên vẹn, x =', X, 'rộng', W)
