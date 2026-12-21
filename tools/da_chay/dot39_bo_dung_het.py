# Đợt 39 (21/12): bỏ luật "phải dùng hết đồ trong khay" (người dùng duyệt).
#   Lý do: màn 6 lắp được vòng ngắn hơn đáp án rồi vứt 2 dây cong thừa ra chỗ nào cũng thắng (game chỉ đếm món đã đặt
#   lên bảng). Người dùng chọn bỏ hẳn luật này: chấm theo đúng về điện, linh kiện bài học cần thì đã có luật THIEU
#   (DuLieuLevel.Can), E8 (chưa có pin), DEN_NGOAI / CT_NGOAI, DEN_KHAY. Dây thừa để trong khay cũng được.
#   - bỏ biến DungHet (scene + DuLieuLevel.L<n>.DungHet), mã KHAY_CON, câu Đóm báo và câu gợi ý "khay còn …"
#   - tiêu đề khay: "Khay" (chữ đặt sẵn trong scene), màn băng chuyền "Băng chuyền", không thêm chữ nào khác
# Đóng GDevelop trước khi chạy. Sao lưu: _x/sao_luu/Dom.before-dot39.json.
# Chạy: python -I -X utf8 tools/da_chay/dot39_bo_dung_het.py
import json, re, shutil

F = 'Đóm.json'
d = json.load(open(F, encoding='utf8'))
shutil.copyfile(F, '_x/sao_luu/Dom.before-dot39.json')


def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def co(e, kieu, *p): return any(c['type']['value'] == kieu and c['parameters'][:len(p)] == list(p) for c in e.get('conditions', []))

# --- 1. Khởi tạo: bỏ đọc DungHet, bỏ 3 event đặt tiêu đề theo luật ---
K = ext('Khởi tạo')[0]['events'][1]
n0 = len(K['actions'])
K['actions'] = [a for a in K['actions'] if a['parameters'][:1] != ['DungHet']]
assert len(K['actions']) == n0 - 1
ev = K['events']
assert ev[11]['comment'].startswith('Tiêu đề khay ghi luôn luật dùng đồ') and all(co(ev[i], 'StringVariable', 'DungHet') for i in (12, 13, 14))
del ev[11:15]
assert ev[9]['comment'].startswith('Màn băng chuyền (5, 10, 15) để kìm cố định')
ev[9]['comment'] += ' Tiêu đề khay là chữ "Khay" đặt sẵn trong scene; màn băng chuyền đổi thành "Băng chuyền".'
for l in d['layouts']:
    for o in l['objects']:
        if o['name'] == 'TxtTieuDeKhay':
            assert o['string'] == o['content']['text'] == 'Khay đồ'; o['string'] = o['content']['text'] = 'Khay'
print('1. Khởi tạo: tiêu đề khay "Khay" / "Băng chuyền"')

# --- 2. Kết luận: bỏ luật dùng khay (KHAY_CON) ---
KL = ext('Kiểm tra mạch - Kết luận')[0]['events']
b = KL[3]['events']
assert b[13]['comment'].startswith('Luật dùng khay') and co(b[14], 'StringVariable', 'DungHet')
del b[13:15]
c = KL[1]['events'][0]
assert ', THIEU, KHAY_CON;' in c['comment']; c['comment'] = c['comment'].replace(', THIEU, KHAY_CON;', ', THIEU;')
print('2. Kết luận: bỏ KHAY_CON')

# --- 3. Đóm thông báo: bỏ câu báo và câu gợi ý KHAY_CON ---
TB = ext('Đóm thông báo')
a = TB[0]['events'][1]['events']; assert co(a[13], 'StringVariable', 'KetQua', '=', '"KHAY_CON"'); del a[13]
g = TB[1]['events'][1]['events']; assert co(g[23], 'StringVariable', 'GoiYKieu', '=', '"KHAY_CON"'); del g[23]
print('3. Đóm thông báo: bỏ câu "Khay còn …"')

# --- 4. Biến ---
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
for st in DL['children']: st['children'] = [x for x in st['children'] if x['name'] != 'DungHet']
for l in d['layouts']: l['variables'] = [v for v in l.get('variables', []) if v['name'] != 'DungHet']
S = ext('Sự kiện chung các màn')
def sua(i, cu, moi):
    assert cu in S[i]['comment'], cu; S[i]['comment'] = S[i]['comment'].replace(cu, moi)
sua(2, ' · KHAY_CON = chưa dùng hết đồ phải dùng', '')
sua(9, '\n• DungHet: luật dùng khay: "tat_ca" hoặc "linh_kien"', '')
sua(12, '• TenConLai: tên món khay còn thiếu (KHAY_CON), hoặc câu cần mấy món / đang có mấy món (THIEU)',
    '• TenConLai: câu cần mấy món / đang có mấy món trên vòng mạch (THIEU)')
print('4. bỏ biến DungHet, sửa BẢNG BIẾN và BẢNG MÃ KẾT QUẢ')

raw = json.dumps(d, ensure_ascii=False, indent=2)
for t in ('DungHet', 'KHAY_CON', 'Khay đồ', 'dây thừa cũng được', 'phải dùng hết'):
    assert t not in raw, t
open(F, 'w', encoding='utf8', newline='\r\n').write(raw)
print('đã ghi', F)
