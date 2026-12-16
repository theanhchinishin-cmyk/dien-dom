# Đợt 31, trả lại cách xáo băng chuyền của đợt 30 (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_bang_rai_deu.py
# Lúc gọn code (dot31_don_2_gop.py) đoạn JavaScript xáo băng được thay bằng event xáo ngẫu nhiên thường, làm mất cách
# "món cùng loại rải đều quanh vòng băng" đã chốt ở đợt 30 (món hiếm như công tắc, điốt có lúc dồn một chỗ).
# Giờ làm lại đúng cách cũ, chỉ bằng event:
#   1. Gom món theo loại + hướng: NhomBang[loại_hướng].Tong = số món của nhóm.
#   2. Mỗi nhóm một số ngẫu nhiên Lech (0..1). Món thứ Dem của nhóm nhận OKhay.Khoa = (Dem + Lech) / Tong.
#   3. Xếp các món theo Khoa từ nhỏ đến lớn (event "Lặp cho mỗi object" có sắp xếp): món đầu nằm chỗ 0, món sau chỗ 1, ...
import copy, json, re, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
assert any(v['name'] == 'ChoDoi' for v in LEVELS[0]['variables']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-bangraideu.json')

KT = ext(d, 'Khởi tạo')
cha = next(e for e in duyet(KT) if any(x.get('comment', '').startswith('Xáo trộn băng chuyền') for x in e.get('events', [])))
i = next(i for i, x in enumerate(cha['events']) if x.get('comment', '').startswith('Xáo trộn băng chuyền'))
cu = cha['events'][i + 1]
assert 'ChoDoi' in json.dumps(cu, ensure_ascii=False) and 'BangChuyen, =, 1' in ren(cu)

K = 'NhomBang[OKhay.LoaiKhay + "_" + ToString(OKhay.Huong)]'
sap = MOI('OKhay', [], [A('SetNumberObjectVariable', 'OKhay', 'ViTri', '=', 'DemBang'), A('SetNumberVariable', 'DemBang', '+', '1')])
sap['orderBy'] = 'OKhay.Khoa'
sap['order'] = 'asc'
moi = E([C('NumberVariable', 'BangChuyen', '=', '1')], [A('SetNumberVariable', 'DemBang', '=', '0')], [
    MOI('OKhay', [], [A('SetNumberVariable', K + '.Tong', '+', '1')]),
    MOI('OKhay', [], [], [
        E([C('NumberVariable', K + '.Dem', '=', '0')], [A('SetNumberVariable', K + '.Lech', '=', 'RandomFloat(1)')]),
        E([], [A('SetNumberObjectVariable', 'OKhay', 'Khoa', '=', '(' + K + '.Dem + ' + K + '.Lech) / ' + K + '.Tong + RandomFloat(0.001)'),
               A('SetNumberVariable', K + '.Dem', '+', '1')])]),
    sap])
cha['events'][i] = CM('Xáo trộn băng chuyền (màn 5, 10, 15) mỗi lần vào màn, món cùng loại rải đều quanh vòng băng để món hiếm '
                      '(công tắc, điốt) không dồn một chỗ, người chơi không phải chờ cả vòng mới thấy món mình cần. '
                      'Gom món theo loại + hướng (NhomBang[loại_hướng]: Tong = số món, Lech = số ngẫu nhiên của nhóm). '
                      'Món thứ Dem của nhóm nhận số OKhay.Khoa = (Dem + Lech) / Tong. Cuối cùng lặp các món theo Khoa từ nhỏ đến lớn: '
                      'món đầu nằm chỗ 0, món sau chỗ 1, ...')
cha['events'][i + 1] = moi

for l in LEVELS:
    l['variables'] = [v for v in l['variables'] if v['name'] != 'ChoDoi']
    l['variables'].append({'name': 'NhomBang', 'type': 'structure', 'children': []})
    ok = next(o for o in l['objects'] if o['name'] == 'OKhay')
    ok['variables'].append({'name': 'Khoa', 'type': 'number', 'value': 0})

CHUNG = ext(d, 'Sự kiện chung các màn')
n = 0
for c in CHUNG:
    t = c.get('comment', '')
    if '• DemBang, ChoDoi:' in t or 'ChoDoi' in t:
        c['comment'] = re.sub(r'• DemBang, ChoDoi: [^\n]*', '• DemBang: biến đếm khi xáo trộn băng\n'
                              '• NhomBang: khi xáo băng, đếm món theo loại + hướng (Tong, Dem) và số ngẫu nhiên của nhóm (Lech)', t)
        n += 1
    if t.startswith('BẢNG BIẾN – Biến của mỗi ô khay'):
        c['comment'] = t.replace('• ViTri:', '• Khoa: số dùng để xếp thứ tự khi xáo băng chuyền\n• ViTri:', 1)
        assert '• Khoa:' in c['comment'], t[:300]
assert n == 1, n
md = open('tai_lieu/BANG_BIEN.md', encoding='utf8').read()
md = md.replace('| DemBang, ChoDoi | biến tạm khi xáo trộn băng |',
                '| DemBang | biến đếm khi xáo trộn băng |\n| NhomBang | khi xáo băng, đếm món theo loại + hướng (Tong, Dem) và số ngẫu nhiên của nhóm (Lech) |')
assert 'NhomBang' in md
md = md.replace('| ViTri |', '| Khoa | số dùng để xếp thứ tự khi xáo băng chuyền |\n| ViTri |', 1)
assert '| Khoa |' in md
open('tai_lieu/BANG_BIEN.md', 'w', encoding='utf8').write(md)
save(d)
print('xong')
