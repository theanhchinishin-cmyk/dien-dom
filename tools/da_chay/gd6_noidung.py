# Ghi lời chữ từ tools/noidung/ vào Đóm.json:
#   tools/noidung/loi_man.py     -> DuLieuLevel (nhiệm vụ, lời mở đầu, 3 gợi ý, sổ tay, lời đổi kí hiệu)
#   tools/noidung/loi_bao_loi.py -> câu Đóm nói theo mã KetQua (Đóm thông báo)
# Chạy lại bao nhiêu lần cũng được: chỉ ghi đè chữ, không đổi logic.
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'noidung'))
from loi_man import MAN, KI_HIEU
from loi_bao_loi import BAO_LOI

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))

# 1. Lời từng màn
CAM_GRIAN = '·−⊕⊖→…'
dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
for c in dl['children']:
    kh = {x['name']: x for x in c['children']}
    for k, v in MAN.get(c['name'], {}).items():
        if k in ('NhiemVu', 'Ten', 'BaiHoc'):
            assert not any(ch in v for ch in CAM_GRIAN), f'{c["name"]}.{k} có kí tự font Grian không có: {v}'
        kh[k]['value'] = v
    if c['name'] in KI_HIEU:
        kh['LoiGiaiThichKiHieu']['value'] = KI_HIEU[c['name']]

# 2. Câu báo lỗi: tìm event "KetQua = <mã>" có hành động đổi TxtThoai trong Đóm thông báo
tb = [x for x in d['externalEvents'] if x['name'] == 'Đóm thông báo'][0]
da_ghi = set()


def walk(evs):
    for e in evs:
        ma = [c['parameters'][2].strip('"') for c in e.get('conditions', [])
              if c['type']['value'] == 'StringVariable' and c['parameters'][:2] == ['KetQua', '=']]
        man = [c['parameters'][2] for c in e.get('conditions', [])
               if c['type']['value'] == 'NumberVariable' and c['parameters'][0] == 'LevelHienTai']
        for a in e.get('actions', []):
            if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai' and ma:
                key = ma[0]
                if key == 'PIN_THUA':
                    key = 'PIN_THUA_3' if man == ['3'] else 'PIN_THUA_4'
                if key in BAO_LOI:
                    a['parameters'][2] = BAO_LOI[key]
                    da_ghi.add(key)
        walk(e.get('events', []))


walk(tb['events'])
thieu = set(BAO_LOI) - da_ghi
assert not thieu, f'không tìm thấy event cho mã: {thieu}'
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã ghi', len(MAN), 'màn và', len(da_ghi), 'câu báo lỗi')
