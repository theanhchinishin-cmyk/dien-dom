# Đợt 7c: ảnh hộp pin (8) lùi sang trái -> ba ngăn xám có lò xo nằm ở CỘT 0.
# Pin của hộp lắp vào cột 0 (trước là cột 1); cột 1 hàng 1-3 là phần nút + / − của ảnh, không thả vật lên.
# Dây đi ra vẫn ở cột 2 như cũ (mạch giữ nguyên). Chỉ áp dụng màn có hộp pin (L2-L6).
import json, re
P = 'Đóm.json'; d = json.load(open(P, encoding='utf8'))
n = 0
for el in d['externalLayouts']:
    if re.fullmatch(r'L[2-6](_.*)?', el['name']):
        for i in el['instances']:
            if i['name'] != 'HopPin' and round(i['x']) == 136 and round(i['y']) in (156, 252, 348):
                i['x'] = 40; n += 1
def tim(evs):
    for e in evs:
        yield e; yield from tim(e.get('events', []))
X = {x['name']: x for x in d['externalEvents']}
# Kiểm tra pin trong hộp (nhánh màn 2) và ngăn ngược (mọi màn có hộp): cột 1 -> 0.
m10 = X['Kiểm tra mạch - Bắt đầu']['events'][0]['events'][2]
nhanh = [m10['events'][5]] + [e for e in m10['events'] if 'NganPinNguoc' in json.dumps(e, ensure_ascii=False)]
for goc in nhanh:
    for e in tim([goc]):
        for a in e.get('conditions', []) + e.get('actions', []):
            p = a['parameters']
            if (p[:3] == ['LinhKien', 'Cot', '='] and p[3] == '1') : p[3] = '0'
            if p[:2] == ['OLoiCot', '='] and p[2] == '1': p[2] = '0'
for e in tim(X['Biến thành kí hiệu']['events']):
    for a in e.get('conditions', []):
        if a['parameters'] == ['LinhKien', 'Cot', '=', '1']: a['parameters'][3] = '0'
# Không thả vật lên phần nút + / − của ảnh hộp pin.
m5 = X['Kéo thả']
for e in tim(m5['events']):
    ev = e.get('events', [])
    for k, s in enumerate(ev):
        if s.get('type', '').endswith('Standard') and any(a['parameters'][:3] == ['ChiThaONetDut', '=', '0'] for a in s.get('conditions', [])) \
                and not any('CoHopPin' in json.dumps(t, ensure_ascii=False) for t in ev[k + 1:k + 2]):
            ev.insert(k + 1, {'type': 'BuiltinCommonInstructions::Standard', 'conditions': [
                {'type': {'value': 'NumberVariable'}, 'parameters': ['CoHopPin', '=', '1']},
                {'type': {'value': 'NumberVariable'}, 'parameters': ['OThaCot', '=', '1']},
                {'type': {'value': 'NumberVariable'}, 'parameters': ['OThaHang', '>=', '1']},
                {'type': {'value': 'NumberVariable'}, 'parameters': ['OThaHang', '<=', '3']}],
                'actions': [{'type': {'value': 'SetNumberVariable'}, 'parameters': ['OChoPhepTha', '=', '0']}], 'events': []})
            break
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('dời', n, 'vật sang cột 0')
# (đã chạy thêm) khung nét đứt OCanLap trong hộp đặt zOrder -1 cho nằm trên ảnh hộp (HopPin -2).
