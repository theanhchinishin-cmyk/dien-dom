# Đợt 31, dọn code phần 3 (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_don_3_bien.py
# a) Sửa lỗi đã biết: một lần KIỂM TRA gặp hai lỗi thì Đóm nói lỗi ưu tiên nhưng ô nháy đỏ có thể là ô của lỗi kia.
#    Giờ món bị dòng điện đi ngược ghi mã lỗi của nó vào LinhKien.Loi; kết luận xong mới chọn ô nháy theo đúng lỗi Đóm báo.
# b) Xoá biến, biến của object, object không còn event nào đọc tới.
import re, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
assert not any(v['name'] == 'Loi' for v in next(o for o in LEVELS[0]['objects'] if o['name'] == 'LinhKien')['variables']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-phan3.json')

# ---------------------------------------------------------------- a) ô nháy đỏ đúng lỗi
for l in LEVELS:
    next(o for o in l['objects'] if o['name'] == 'LinhKien')['variables'].append({'name': 'Loi', 'type': 'string', 'value': ''})
BD = ext(d, 'Kiểm tra mạch - Bắt đầu')
e = tim(BD, 'SetNumberObjectVariable(LinhKien, QuaMach, =, 0)')
e['actions'].insert(1, A('SetStringObjectVariable', 'LinhKien', 'Loi', '=', '""'))
DD = ext(d, 'Kiểm tra mạch - Đi dây chính')
for bien, ma in (('LedNguoc', 'E4'), ('DiotNguoc', 'DIOT_NGUOC')):
    e = tim(DD, 'SetNumberVariable(%s, =, 1)' % bien)
    n = len(e['actions'])
    e['actions'] = [a for a in e['actions'] if a['parameters'][0] not in ('OLoiCot', 'OLoiHang')]
    assert len(e['actions']) == n - 2
    e['actions'].append(A('SetStringObjectVariable', 'LinhKien', 'Loi', '=', '"%s"' % ma))
    sub = tim(e['events'], 'CoDinh, =, 1', 'CoDinhNguoc')
    sub['actions'].append(A('SetStringObjectVariable', 'LinhKien', 'Loi', '=', '"NGUOC_DAY"'))
for c in duyet(DD):
    if c.get('comment', '').startswith('Điốt: dòng điện'):
        c['comment'] = ('Điốt: dòng điện đi vào đúng cạnh có dấu + thì qua được; đi vào ngược thì điốt chặn dòng điện (DiotNguoc = 1). '
                        'Món bị ngược ghi mã lỗi vào LinhKien.Loi để bước Kết luận nháy đúng ô (món cố định ghi NGUOC_DAY).')
KL = ext(d, 'Kiểm tra mạch - Kết luận')
goc = KL[0]['events'][1]
i = next(i for i, e in enumerate(goc['events']) if 'HienKetQua' in ren(e))
goc['events'][i:i] = [
    CM('Ô nháy đỏ của lỗi "món bị ngược" (E4, DIOT_NGUOC, NGUOC_DAY) là ô của món mang đúng mã lỗi Đóm sẽ báo. '
       'Chọn ô sau khi đã có KetQua, nên mạch có hai lỗi thì ô nháy vẫn khớp với câu Đóm nói.'),
    E([C('StringObjectVariable', 'LinhKien', 'Loi', '=', 'KetQua'), C('StringObjectVariable', 'LinhKien', 'Loi', '!=', '""')],
      [A('SetNumberVariable', 'OLoiCot', '=', 'LinhKien.Cot'), A('SetNumberVariable', 'OLoiHang', '=', 'LinhKien.Hang')])]

# ---------------------------------------------------------------- b) biến không còn ai đọc
BOT_DOC = {'CoKim', 'DangKeo', 'DangKiemTra', 'GoiYCot', 'GoiYHang', 'HetGio', 'HienKetQua', 'KetQua', 'KhongXoay', 'LoiVuaBao',
           'OLoiCot', 'OLoiHang', 'SoGoiYDaDung', 'SoLuongKhay', 'SoSao', 'ThoiGianChoi', 'TrangThaiGame', 'AmLuongHieuUng',
           'AmLuongNhac', 'CheDoTest', 'ChoGoiY', 'GoiYTichLuy', 'LevelHienTai', 'MoKhoa', 'NhacNen', 'Sao'}
GHI = ('SetNumberVariable', 'SetStringVariable', 'SetBooleanVariable')


def chu_doc():
    """Toàn bộ chữ của các chỗ ĐỌC biến (điều kiện, giá trị, chỉ số trong ngoặc của biến được ghi)."""
    ds = []
    for _, evs in moi_danh_sach(d):
        for e in duyet(evs):
            ds.append(e.get('repeatExpression', '') + ' ' + e.get('object', '') + ' ' + e.get('target', ''))
            for k in ('conditions', 'whileConditions', 'actions'):
                for c in e.get(k, []):
                    for x in [c] + c.get('subInstructions', []):
                        p = x['parameters']
                        if k == 'actions' and x['type']['value'] in GHI and p:
                            ds.append(p[0][len(re.match(r'[\w]*', p[0]).group(0)):])   # phần [chỉ số] / .con
                            ds.extend(p[1:])
                        else:
                            ds.extend(p)
    return '\n'.join(ds)


def duoc_doc(ten, chu):
    return re.search(r'(?<![\w.])%s(?!\w)' % re.escape(ten), chu) is not None


bo_bien = set()
while True:
    chu = chu_doc()
    khai = set()
    for l in d['layouts']:
        khai |= {v['name'] for v in l['variables']}
    khai |= {v['name'] for v in d['variables']}
    chet = {v for v in khai if v not in BOT_DOC and not duoc_doc(v, chu)}
    if not chet:
        break
    bo_bien |= chet
    for _, evs in moi_danh_sach(d):
        for e in duyet(evs):
            if 'actions' in e:
                e['actions'] = [a for a in e['actions'] if not (a['type']['value'] in GHI and re.match(r'\w*', a['parameters'][0]).group(0) in chet)]
    for l in d['layouts']:
        l['variables'] = [v for v in l['variables'] if v['name'] not in chet]
    d['variables'] = [v for v in d['variables'] if v['name'] not in chet]
    for _, evs in moi_danh_sach(d):
        xoa_event(evs, lambda e: e['type'] == 'BuiltinCommonInstructions::Standard' and not e.get('conditions') and not e.get('actions') and not e.get('events'))
print('biến đã bỏ (%d):' % len(bo_bien), ' '.join(sorted(bo_bien)))

# Biến của LinhKien không còn dùng
chu_all = '\n'.join(ren(e) + e.get('repeatExpression', '') for _, evs in moi_danh_sach(d) for e in duyet(evs))
bo_bdt = []
for ten in ('Ten', 'XoayVat', 'TrenMach', 'DanDien', 'CanhNhanh'):
    assert not re.search(r'LinhKien\.%s\b|LinhKien, %s,' % (ten, ten), chu_all), ten
    bo_bdt.append(ten)
for l in LEVELS:
    o = next(o for o in l['objects'] if o['name'] == 'LinhKien')
    o['variables'] = [v for v in o['variables'] if v['name'] not in bo_bdt]
for el in d['externalLayouts']:
    for ins_ in el['instances']:
        ins_['initialVariables'] = [v for v in ins_.get('initialVariables', []) if v['name'] not in bo_bdt]
print('biến LinhKien đã bỏ:', ' '.join(bo_bdt))

# Object không còn event, nhóm hay bản đặt nào nhắc tới
import json
chu_ev = '\n'.join(json.dumps(evs, ensure_ascii=False) for _, evs in moi_danh_sach(d))
bo_obj = {}
for l in d['layouts']:
    dung = {i['name'] for i in l['instances']}
    for el in d['externalLayouts']:
        if el['associatedLayout'] == l['name'] or l['name'].startswith('Level'):
            dung |= {i['name'] for i in el['instances']}
    nhom = {o for g in l['objectsGroups'] for o in [x['name'] for x in g['objects']]}
    giu = []
    for o in l['objects']:
        n = o['name']
        if n in dung or n in nhom or re.search(r'(?<![\w.])%s(?!\w)' % re.escape(n), chu_ev):
            giu.append(o)
        else:
            bo_obj.setdefault(n, []).append(l['name'])
    l['objects'] = giu
    for g in l['objectsGroups']:
        g['objects'] = [x for x in g['objects'] if any(o['name'] == x['name'] for o in giu)]
print('object đã bỏ:', {k: len(v) for k, v in bo_obj.items()})

save(d)
