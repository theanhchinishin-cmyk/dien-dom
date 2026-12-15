# Đợt 13: màn hướng dẫn chỉ thắng khi đã gỡ dây cong thừa.
# Dây thừa nằm riêng, không nối vào mạch, nên trước đây mạch vẫn kín và bấm Kiểm tra là thắng luôn.
# Thêm mã lỗi DAY_THUA ở bước Kết luận (chỉ khi LevelHienTai = 0, tức màn hướng dẫn): còn dây cong không cố định trên bảng
# thì không tính là đúng, ô dây thừa nháy viền đỏ và Đóm nhắc dùng kìm gỡ. Lời nhắc nằm trong BAO_LOI của man_moi.py.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd13_hd_day_thua.py
import json, shutil, sys
sys.path.insert(0, 'tools/noidung')

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert '"DAY_THUA"' not in json.dumps(d['externalEvents']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-dot13.json')

def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def EV(c, a): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': c, 'actions': a, 'events': []}
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
CAU = 'Mạch kín rồi, nhưng cái dây cong thừa vẫn còn nằm giữa bảng. Lấy kìm gỡ nó ra cho gọn rồi bấm Kiểm tra lại nhé.'

# 1. Kết luận: chèn ngay trước dòng "KetQua rỗng -> OK"
KL = ext('Kiểm tra mạch - Kết luận')[0]['events'][1]['events'][0]['events'][6]['events']
assert KL[-1]['actions'][0]['parameters'] == ['KetQua', '=', '"OK"']
KL.insert(len(KL) - 1, EV([C('StringVariable', 'KetQua', '=', '""'), C('NumberVariable', 'LevelHienTai', '=', '0'),
                           C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"day_goc"'), C('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')],
                          [A('SetStringVariable', 'KetQua', '=', '"DAY_THUA"'),
                           A('SetNumberVariable', 'OLoiCot', '=', 'LinhKien.Cot'), A('SetNumberVariable', 'OLoiHang', '=', 'LinhKien.Hang')]))

# 2. Đóm thông báo: câu cho DAY_THUA, đặt sau câu CAN_CONGTAC
TB = ext('Đóm thông báo')[0]['events'][1]['events']
k = next(i for i, e in enumerate(TB) if any(c['parameters'][-1:] == ['"CAN_CONGTAC"'] for c in e.get('conditions', [])))
TB.insert(k + 1, EV([C('NumberVariable', 'KiemTraNgam', '=', '0'), C('StringVariable', 'KetQua', '=', '"DAY_THUA"')],
                    [A('TextObject::String', 'TxtThoai', '=', json.dumps(CAU, ensure_ascii=False))]))

# 3. man_moi.py: thêm câu vào BAO_LOI để ap_loi_thoai.py / file Word nhận
f = 'tools/noidung/man_moi.py'; t = open(f, encoding='utf8').read()
cu = "BAO_LOI = {\n"
assert t.count(cu) == 1 and 'DAY_THUA' not in t
t = t.replace(cu, cu + "    'DAY_THUA': '%s',  # chỉ ở màn hướng dẫn: mạch kín nhưng chưa gỡ dây cong thừa\n" % CAU)
open(f, 'w', encoding='utf8').write(t)

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 13')
