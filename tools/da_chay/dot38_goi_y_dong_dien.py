# Đợt 38 (20/12): làm lại nút Gợi ý theo kiểu "Đóm đi theo dòng điện" (người dùng duyệt).
#   Trước: gợi ý so bảng với đáp án Excel (DapAn) và chỉ ô sai đầu tiên. Từ đợt 37 game nhận nhiều đường đi đúng,
#   nên gợi ý có thể chỉ vào ô không nằm trên đường học sinh đang đi.
#   Nay: bấm Gợi ý thì game chạy KIỂM TRA ở chế độ gợi ý (biến mới CheDoGoiY = 1). Đóm đi từ cực + của pin dọc theo
#   mạch đang lắp, dừng ở chỗ đầu tiên dòng điện bị chặn, nháy ô đó và nói một câu: chỗ nào + vì sao + làm gì.
#   Không đọc đáp án nữa. Giữ nguyên: bấm lần đầu Đóm báo mất 1 sao, bấm lần nữa mới hiện; mỗi màn 1 lần; mạch đã
#   đúng thì Đóm bảo bấm KIỂM TRA, không mất sao.
# Đóng GDevelop trước khi chạy. Sao lưu: _x/sao_luu/Dom.before-dot38.json.
# Chạy: python -I -X utf8 tools/da_chay/dot38_goi_y_dong_dien.py && python -I -X utf8 tools/ap_loi_thoai.py
import json, re, shutil

F = 'Đóm.json'
NB = ' '   # dấu cách không ngắt dòng, nối hai chữ cuối câu cho khỏi rơi một chữ xuống dòng
d = json.load(open(F, encoding='utf8'))
shutil.copyfile(F, '_x/sao_luu/Dom.before-dot38.json')


def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def cmt(s): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': s, 'comment2': ''}
def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def KHONG(t, *p): return {'type': {'value': t, 'inverted': True}, 'parameters': list(p)}
def HOAC(*ds): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(ds)}
def E(dk, hd, con=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(dk), 'actions': list(hd), 'events': list(con)}
def NHOM(ten, con): return {'type': 'BuiltinCommonInstructions::Group', 'name': ten, 'source': '', 'creationTime': 0, 'colorR': 74, 'colorG': 176, 'colorB': 228, 'events': list(con)}
def sv(ten, gt): return C('SetStringVariable', ten, '=', gt)
def nv(ten, gt): return C('SetNumberVariable', ten, '=', gt)
def kq(ma): return C('StringVariable', 'KetQua', '=', '"%s"' % ma)
def kieu(k): return C('StringVariable', 'GoiYKieu', '=', '"%s"' % k)
def cau(s):   # chuỗi trong biểu thức, nối hai chữ cuối bằng dấu cách không ngắt dòng
    i = s.rfind(' '); return '"' + s[:i] + NB + s[i + 1:] + '"'
GY = 'CheDoGoiY'

# --- 1. Nút bấm: bấm Gợi ý thì chạy KIỂM TRA ở chế độ gợi ý ---
NB_ = ext('Nút bấm')[0]['events']
assert NB_[2]['comment'].startswith('Gợi ý: mỗi màn 1 lần') and NB_[4]['conditions'][-1]['parameters'] == ['SoGoiYDaDung', '=', '0']
NB_[2]['comment'] = ('Gợi ý: mỗi màn 1 lần (dùng rồi thì mất ★3, bấm Làm lại không lấy lại được). Gợi ý kiểu "Đóm đi theo dòng điện" (đợt 38): '
                     'bấm Gợi ý thì chạy KIỂM TRA ở chế độ gợi ý (CheDoGoiY = 1), Đóm đi từ cực + của pin dọc mạch đang lắp và dừng ở chỗ đầu tiên '
                     'dòng điện bị chặn. Câu gợi ý được ghép ở trang "Đóm thông báo", nhóm "Gợi ý". Hai event dưới: bấm khi đã dùng gợi ý rồi thì Đóm nhắc; '
                     'bấm khi chưa dùng thì bắt đầu kiểm tra ở chế độ gợi ý.')
NB_[4]['events'] = [E([], [nv('YeuCauKiemTra', '1'), nv(GY, '1')])]
print('1. Nút bấm: bấm Gợi ý = kiểm tra ở chế độ gợi ý')

# --- 2. Đi dây chính: ở chế độ gợi ý thì dừng ngay ở món đầu tiên chặn dòng điện ---
W = ext('Kiểm tra mạch - Đi dây chính')[0]['events'][1]['events'][5]['events'][2]['events']
ct = W[7]; assert ct['conditions'][1]['parameters'] == ['LinhKien', 'Loai', '=', '"congtac"']
ct['events'][0].setdefault('events', []).append(E([C('NumberVariable', GY, '=', '1')], [sv('TrangThaiDi', '"SW_OFF"'), nv('OLoiCot', 'DiCot'), nv('OLoiHang', 'DiHang')]))
for i, ma in ((11, 'E4'), (13, 'DIOT_NGUOC')):
    e = W[i]; assert any(a['parameters'][-1] == '"%s"' % ma for a in e['actions'])
    for m in (ma, 'NGUOC_DAY'):
        e.setdefault('events', []).append(E([C('NumberVariable', GY, '=', '1'), C('StringObjectVariable', 'LinhKien', 'Loi', '=', '"%s"' % m)], [sv('TrangThaiDi', '"%s"' % m)]))
W[12]['comment'] += ' Ở chế độ gợi ý (CheDoGoiY = 1) thì dừng đi ngay ở món bị ngược đầu tiên (cả LED, cả công tắc đang tắt), để gợi ý chỉ đúng chỗ dòng điện bị chặn trước tiên.'
print('2. Đi dây chính: chế độ gợi ý dừng ở công tắc tắt, LED / điốt ngược đầu tiên')

# --- 3. Kết luận ---
K = ext('Kiểm tra mạch - Kết luận')[0]['events']
a = K[1]['events']; assert a[3]['actions'][0]['parameters'] == ['KetQua', '=', '"E1"']
a[3:3] = [cmt('Chế độ gợi ý (đợt 38): bước đi dây đã dừng ở món chặn dòng điện đầu tiên thì lấy luôn mã đó. LED / điốt gắn sẵn bị ngược mà pin xoay được thì lỗi ở pin (NGUOC_PIN).'),
          E([C('StringVariable', 'KetQua', '=', '""'), C('NumberVariable', GY, '=', '1'),
             HOAC(*[C('StringVariable', 'TrangThaiDi', '=', '"%s"' % m) for m in ('SW_OFF', 'E4', 'DIOT_NGUOC', 'NGUOC_DAY')])],
            [sv('KetQua', 'TrangThaiDi')],
            [E([kq('NGUOC_DAY'), C('NumberVariable', 'PinCoDinh', '=', '0')], [sv('KetQua', '"NGUOC_PIN"'), nv('OLoiCot', 'NguonCot'), nv('OLoiHang', 'NguonHang')])])]
c = K[5]['events']
assert c[0]['actions'][0]['parameters'] == ['KetQua', '=', '"TRONG"'] and c[3]['actions'][0]['parameters'] == ['HienKetQua', '=', '1']
c[0].setdefault('conditions', []).append(C('NumberVariable', GY, '=', '0'))
c[3].setdefault('conditions', []).append(C('NumberVariable', GY, '=', '0'))
c.append(E([C('NumberVariable', GY, '=', '1')], [nv(GY, '2')]))
K[4]['comment'] += ' Chế độ gợi ý (CheDoGoiY = 1) thì không báo TRONG, không để Đóm nói kết quả, mà đặt CheDoGoiY = 2 để nhóm "Gợi ý" ở trang "Đóm thông báo" ghép câu gợi ý.'
print('3. Kết luận: chế độ gợi ý không báo kết quả, chuyển cho nhóm Gợi ý')

# --- 4. Đóm thông báo: nhóm Gợi ý ---
cau_ma = [  # (mã KetQua, câu) — ô nháy là OLoiCot, OLoiHang của lần kiểm tra
    ('E8', 'Gợi ý: mạch chưa có pin nên chưa có dòng điện, cậu kéo pin từ khay lên trước nhé'),
    ('THUA_NGUON', 'Gợi ý: dòng điện gặp viên pin thứ hai ở ô này, mạch chỉ cần một viên, cậu gỡ bớt ra nhé'),
    ('SW_OFF', 'Gợi ý: công tắc này đang tắt nên chặn dòng điện, cậu chạm vào để bật nhé'),
    ('E4', 'Gợi ý: dòng điện đi vào đèn LED này ngược chiều nên đèn không sáng, cậu xoay đèn LED lại nhé'),
    ('DIOT_NGUOC', 'Gợi ý: dòng điện đi vào điốt này ngược chiều nên bị chặn, cậu xoay điốt lại nhé'),
    ('E3', 'Gợi ý: dòng điện chạy một vòng về pin mà chưa qua đèn nào, cậu nối đèn vào vòng mạch nhé'),
    ('DEN_NGOAI', 'Gợi ý: đèn ở ô này nằm ngoài đường dòng điện đi, cậu nối nó vào vòng mạch nhé'),
    ('CT_NGOAI', 'Gợi ý: công tắc ở ô này nằm ngoài đường dòng điện đi, cậu nối nó vào vòng mạch nhé'),
    ('DEN_KHAY', 'Gợi ý: khay còn đèn, cậu thay một đoạn dây trên vòng mạch bằng đèn đó nhé'),
]
ho = [  # mạch hở (E1), theo kiểu ô dòng điện vừa tới
    ('ho_trong', 'Gợi ý: dòng điện chạy tới ô này thì hết đường, cậu lắp tiếp vào ô này nhé'),
    ('ho_mon', 'Gợi ý: món ở ô này chưa nối với dây đi tới'),
    ('ho_codinh', 'Gợi ý: món ở ô này chưa nối vào món gắn sẵn bên cạnh'),
    ('ho_cam', 'Gợi ý: món ở ô này dẫn dòng điện vào ô cấm'),
    ('ho_ngoai', 'Gợi ý: món ở ô này dẫn dòng điện ra ngoài bảng'),
]
ve_truoc = [('phai', 'GoiYCot', 'OLoiCot + 1'), ('trai', 'GoiYCot', 'OLoiCot - 1'), ('duoi', 'GoiYHang', 'OLoiHang + 1'), ('tren', 'GoiYHang', 'OLoiHang - 1')]
o = lambda b, ss, gt: C('NumberVariable', b, ss, gt)
trong_bang = [o('GoiYCot', '>=', '0'), o('GoiYCot', '<=', '7'), o('GoiYHang', '>=', '0'), o('GoiYHang', '<=', '4')]
nhom = NHOM('Gợi ý: Đóm đi theo dòng điện', [
    cmt('GỢI Ý (đợt 38). Bấm Gợi ý thì game chạy KIỂM TRA ở chế độ gợi ý (CheDoGoiY = 1): Đóm đi từ cực + của pin dọc theo mạch người chơi '
        'đang lắp, dừng ở chỗ đầu tiên dòng điện bị chặn. Không so với đáp án, nên học sinh đi đường khác mà vẫn đúng thì gợi ý cũng đi theo '
        'đường đó. Kết luận xong thì CheDoGoiY = 2, nhóm này ghép câu Đóm nói theo KetQua: chỗ nào (ô viền vàng GoiYCot, GoiYHang) + vì sao + '
        'làm gì. GoiYKieu = mã KetQua, riêng mạch hở (E1) chia nhỏ thành ho_trong, ho_mon, ho_codinh, ho_cam, ho_ngoai.'),
    E([C('NumberVariable', GY, '=', '2')],
      [nv(GY, '0'), nv('GoiYCot', 'OLoiCot'), nv('GoiYHang', 'OLoiHang'), sv('GoiYKieu', 'KetQua'), sv('GoiYCau', '""')], [
        cmt('Mạch hở (E1): xem ô dòng điện vừa tới. Ô trống thì lắp tiếp vào ô đó (ho_trong). Có món nhưng chưa nối thì xoay món đó (ho_mon). '
            'Ô đó là món gắn sẵn (ho_codinh), ô cấm (ho_cam) hay ngoài bảng (ho_ngoai) thì lỗi nằm ở món ngay trước, tức ô ở phía CanhVao.'),
        E([kq('E1')], [sv('GoiYKieu', '"ho_trong"')], [
            E([C('NumberObjectVariable', 'LinhKien', 'Cot', '=', 'OLoiCot'), C('NumberObjectVariable', 'LinhKien', 'Hang', '=', 'OLoiHang'),
               C('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '0')], [sv('GoiYKieu', '"ho_mon"')], [
                E([C('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1')], [sv('GoiYKieu', '"ho_codinh"')]),
                E([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"o_khoa"')], [sv('GoiYKieu', '"ho_cam"')])]),
            E([HOAC(o('OLoiCot', '<', '0'), o('OLoiCot', '>', '7'), o('OLoiHang', '<', '0'), o('OLoiHang', '>', '4'))], [sv('GoiYKieu', '"ho_ngoai"')]),
            E([HOAC(kieu('ho_codinh'), kieu('ho_cam'), kieu('ho_ngoai'))], [],
              [E([C('StringVariable', 'CanhVao', '=', '"%s"' % ca)], [nv(b, gt)]) for ca, b, gt in ve_truoc])]),
        cmt('Câu gợi ý theo GoiYKieu. Mạch hở có món chưa nối thì thêm đuôi "cậu xoay nó lại nhé" (màn không xoay được, KhongXoay khác rỗng: "gỡ ra lấy món khác").'),
        *[E([kieu(k)], [sv('GoiYCau', cau(s) if s.endswith('nhé') else '"' + s + '"')]) for k, s in ho],
        E([HOAC(*[kieu(k) for k, _ in ho[1:]])], [sv('GoiYCau', 'GoiYCau + ' + cau(', cậu xoay nó lại nhé'))],
          [E([KHONG('StringVariable', 'KhongXoay', '=', '""')], [sv('GoiYCau', 'GoiYCau + ' + cau(', cậu gỡ ra lấy món khác nhé'))])]),
        *[E([kieu(m)], [sv('GoiYCau', cau(s))]) for m, s in cau_ma],
        E([kieu('SW_OFF'), o('LevelHienTai', '>=', '12')], [sv('GoiYCau', cau('Gợi ý: công tắc này đang mở nên chặn dòng điện, cậu chạm vào để đóng nhé'))]),
        E([kieu('E3')], [nv('GoiYCot', 'NguonCot'), nv('GoiYHang', 'NguonHang')]),
        E([kieu('NGUOC_PIN')], [sv('GoiYCau', '"Gợi ý: pin đang quay ngược nên dòng điện đi vào ngược " + TenNguoc + ' + cau(', cậu xoay pin lại nhé'))]),
        E([kieu('NGUOC_DAY')], [sv('GoiYCau', '"Gợi ý: " + TenNguoc + ' + cau(' ở ô này gắn sẵn, chỉ cho dòng điện đi một chiều, cậu nối dây cho dòng điện đi vòng ngược lại nhé'))]),
        E([kieu('THIEU')], [sv('GoiYCau', '"Gợi ý: màn này cần " + TenConLai + ", cậu thay một đoạn dây bằng " + DungCu[LoaiKhayDangXet].TenThuong + "' + NB + 'nhé"'), nv('GoiYCot', '-1')]),
        E([kieu('KHAY_CON')], [sv('GoiYCau', '"Gợi ý: khay còn " + TenConLai + ' + cau(', màn này phải lắp hết đồ trong khay, cậu nối nó vào vòng mạch nhé')), nv('GoiYCot', '-1')]),
        E([HOAC(kieu('E8'), kieu('DEN_KHAY'))], [nv('GoiYCot', '-1')]),
        cmt('Mạch đã đúng: Đóm bảo bấm KIỂM TRA, không tính là dùng gợi ý. Mạch chưa đúng: bấm lần đầu (ChoGoiY = 0) Đóm báo trước sẽ mất 1 sao; '
            'bấm lần nữa trong 8 giây (ChoGoiY = 1) thì hiện gợi ý (Đóm nói câu GoiYCau, viền vàng VienGoiY nháy ở ô GoiYCot, GoiYHang nếu ô nằm trên bảng).'),
        E([kq('OK')], [C('TextObject::String', 'TxtThoai', '=', cau('Mạch ổn rồi, cậu bấm KIỂM TRA đi')), C('SetAnimationName', 'Dom', '"binhthuong"')]),
        E([KHONG('StringVariable', 'KetQua', '=', '"OK"'), o('ChoGoiY', '=', '1')],
          [nv('SoGoiYDaDung', '1'), nv('GoiYTichLuy', '1'), C('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1'),
           C('TextObject::String', 'TxtThoai', '=', 'GoiYCau'), C('SetAnimationName', 'Dom', '"binhthuong"'), C('ResetTimer', '', '"matdom"'), C('Delete', 'VienGoiY', '')],
          [E(trong_bang, [C('Create', '', 'VienGoiY', '40 + 96 * GoiYCot', '60 + 96 * GoiYHang', ''), C('SetZOrder', 'VienGoiY', '=', '70'), C('ResetObjectTimer', 'VienGoiY', '"song"')])]),
        E([KHONG('StringVariable', 'KetQua', '=', '"OK"'), o('ChoGoiY', '=', '0')],
          [nv('ChoGoiY', '1'), C('ResetTimer', '', '"hoigoiy"'), C('TextObject::String', 'TxtThoai', '=', cau('Xem gợi ý sẽ mất 1 sao, cậu bấm lần nữa để xem nhé')),
           C('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1')]),
    ])])
# KhongXoay != "" viết bằng điều kiện đảo (inverted) của StringVariable = ""; ChoGoiY = 1 xét trước ChoGoiY = 0 để lần bấm đầu không hiện luôn.
ext('Đóm thông báo').append(nhom)
print('4. Đóm thông báo: thêm nhóm "Gợi ý: Đóm đi theo dòng điện"')

# --- 5. Bỏ phần gợi ý cũ không còn dùng: biến, hình mờ BongGoiY, câu GoiYCan / GoiYXoay ---
DC = next(v for v in d['variables'] if v['name'] == 'DungCu')
for mon in DC['children']:
    mon['children'] = [c for c in mon['children'] if c['name'] not in ('GoiYCan', 'GoiYXoay')]
def bo_comment(evs):   # sự kiện, bỏ các dòng chú thích (comment) để đếm chỗ thật sự dùng biến
    return [bo_comment_1(e) for e in evs if e.get('type') != 'BuiltinCommonInstructions::Comment']
def bo_comment_1(e):
    e = dict(e); e['events'] = bo_comment(e.get('events', [])); return e
code = json.dumps([bo_comment(x['events']) for x in d['externalEvents']] + [bo_comment(l.get('events', [])) for l in d['layouts']], ensure_ascii=False)
bo = [t for t in ('GoiYSo', 'GoiYDA', 'GoiYAnh', 'DemDapAn', 'CoTrongDapAn') if not re.search(r'\b%s\b' % t, code)]
for l in d['layouts']:
    l['variables'] = [v for v in l.get('variables', []) if v['name'] not in bo]
    if any(v['name'] == 'YeuCauKiemTra' for v in l['variables']) and not any(v['name'] == GY for v in l['variables']):
        l['variables'].append({'name': GY, 'type': 'number', 'value': 0})
    for ob in l.get('objects', []):
        ob['variables'] = [v for v in ob.get('variables', []) if v['name'] not in bo]
print('5. bỏ biến không còn dùng:', bo, '| thêm biến', GY, 'ở', sum(1 for l in d['layouts'] if any(v['name'] == GY for v in l['variables'])), 'màn')

# --- 6. Bảng biến (comment trong game) ---
S = ext('Sự kiện chung các màn')
def sua(i, cu, moi):
    assert cu in S[i]['comment'], cu; S[i]['comment'] = S[i]['comment'].replace(cu, moi)
sua(8, ', câu gợi ý (GoiYCan, GoiYXoay)', '')
b = S[13]['comment']
dong = [l for l in b.split('\n') if not re.match(r'• (GoiYSo|GoiYDA|GoiYCau, GoiYAnh|GoiYKieu|GoiYCot, GoiYHang):', l)]
i = next(k for k, l in enumerate(dong) if l.startswith('• ChoGoiY:'))
dong[i + 1:i + 1] = ['• CheDoGoiY: 1 = đang kiểm tra ở chế độ gợi ý (bấm Gợi ý), 2 = kiểm tra xong, chờ ghép câu gợi ý',
                     '• GoiYCot, GoiYHang: ô gợi ý chỉ ra (chỗ dòng điện bị chặn đầu tiên; -1 = không nháy ô nào)',
                     '• GoiYKieu: kiểu gợi ý = mã KetQua; mạch hở chia nhỏ: ho_trong, ho_mon, ho_codinh, ho_cam, ho_ngoai',
                     '• GoiYCau: câu Đóm nói khi hiện gợi ý']
S[13]['comment'] = '\n'.join(dong)
if 'CoTrongDapAn' in bo:
    S[14]['comment'] = '\n'.join(l for l in S[14]['comment'].split('\n') if not l.startswith('• CoTrongDapAn:'))
if 'DemDapAn' in bo:
    for k in range(len(S)):
        if S[k].get('comment'): S[k]['comment'] = '\n'.join(l for l in S[k]['comment'].split('\n') if not l.startswith('• DemDapAn:'))
print('6. sửa BẢNG BIẾN')

raw = json.dumps(d, ensure_ascii=False, indent=2)
for t in ['GoiYCan', 'GoiYXoay'] + bo:
    assert not re.search(r'\b%s\b' % t, raw), t
open(F, 'w', encoding='utf8', newline='\r\n').write(raw)
print('đã ghi', F, '- chạy tiếp tools/ap_loi_thoai.py')
