# Đợt 8b: sửa ghi chú nói sai so với code, xoá phần thừa, thêm ghi chú "ĐỌC TRƯỚC" cho người mới.
# Không đổi cách chơi. Chạy một lần: python -I -X utf8 tools/gd8_ghi_chu.py
import copy, json, shutil

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert 'ĐỌC TRƯỚC' not in json.dumps(d['externalEvents'], ensure_ascii=False), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-ghichu8.json')
X = {x['name']: x for x in d['externalEvents']}


def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))


def sua_ghi_chu(khoi, cu, moi):
    n = 0
    for e in duyet(X[khoi]['events']):
        if e['type'].endswith('Comment') and cu in e['comment']:
            e['comment'] = e['comment'].replace(cu, moi); n += 1
    assert n == 1, (khoi, cu, n)


# ---------- 1. ghi chú nói sai ----------
sua_ghi_chu('Sự kiện chung các màn', '(tên bắt đầu bằng "Man_")', '(tên tiếng Việt, ví dụ "Khởi tạo", "Kéo thả")')
sua_ghi_chu('Sự kiện chung các màn', 'Tắt đèn khi mạch thay đổi; bật cờ tự kiểm tra ngầm.',
            'Tắt đèn khi mạch thay đổi. Đèn chỉ sáng lại khi bấm Kiểm tra và mạch đúng nhiệm vụ.')
sua_ghi_chu('Kiểm tra mạch - Bắt đầu', '(khi bấm Kiểm tra hoặc khi mạch vừa thay đổi)',
            '(khi bấm Kiểm tra, hoặc khi bấm công tắc lúc Đóm nhờ tắt/bật đèn)')
sua_ghi_chu('Đóm thông báo', 'Ô bị lỗi nháy viền đỏ 1 giây.', 'Ô bị lỗi nháy viền đỏ 2,5 giây (khối Hiệu ứng xoá viền sau 2,5 giây).')
sua_ghi_chu('Chuyển động giao diện', 'mờ dần trong 2 giây; bình thường ẩn.', 'giữ sáng khoảng 2,5 giây rồi mờ dần trong 1 giây; bình thường ẩn.')
sua_ghi_chu('Biến thành kí hiệu', '(chỉ xóa pin ở cột 1)', '(chỉ xóa pin ở cột 0, tức ba ngăn xám của hộp)')
sua_ghi_chu('Thẻ kí hiệu', 'bấm "Đã hiểu" thì', 'bấm nút HIỂU RỒI (object NutDaHieu) thì')
sua_ghi_chu('Thẻ kí hiệu', 'Bấm "Đã hiểu": đóng', 'Bấm nút HIỂU RỒI: đóng')
sua_ghi_chu('Kiểm tra mạch - Đi dây chính', 'màn có hộp pin thì cực + ra cạnh phải ô (1,1) nên bắt đầu ở ô (2,1), đi vào từ cạnh trái.',
            'màn có hộp pin (màn 2–6, hộp chiếm cột 0–1, hàng 1–3; pin nằm ở cột 0, cột 1 là bảng nút +/−) thì dây + đi ra ở mép phải hàng 1 nên bắt đầu ở ô (2,1), đi vào từ cạnh trái.')
sua_ghi_chu('Kiểm tra mạch - Đi dây chính', 'Đang ở cột 1 của màn có hộp pin: đi vào từ cạnh phải ô (1,3) là về cực − của hộp → mạch kín; vào hộp chỗ khác → hở.',
            'Màn có hộp pin: đi tới cột 1 là đã chạm hộp. Chạm ở hàng 3 (từ cạnh phải) là về đúng dây − của hộp → mạch kín; chạm hộp ở chỗ khác → hở.')

# ---------- 1b. xoá phần thừa ----------
kt = X['Kiểm tra mạch - Bắt đầu']
for e in duyet(kt['events']):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'BuiltinCommonInstructions::Or':
            c['subInstructions'] = [s for s in c.get('subInstructions', []) if s['parameters'][:1] != ['KiemTraTuDong']]
    if 'actions' in e:
        e['actions'] = [a for a in e['actions'] if not (a['parameters'][:1] == ['KiemTraTuDong']
                        or (a['parameters'][:1] == ['KiemTraNgam'] and 'KiemTraTuDong' in a['parameters'][2]))]
for e in duyet(X['Biến thành kí hiệu']['events']):
    if 'actions' in e: e['actions'] = [a for a in e['actions'] if a['parameters'][:1] != ['TxtCucHop']]
for l in d['layouts']:
    l['variables'] = [v for v in l['variables'] if v['name'] != 'KiemTraTuDong']
    l['objects'] = [o for o in l['objects'] if o['name'] != 'TxtCucHop']
    for g in l.get('objectsGroups', []):
        g['objects'] = [o for o in g['objects'] if o['name'] != 'TxtCucHop']
    # cây thư mục object: bỏ mục trỏ tới object không còn (TxtCucHop, BangCucHop cũ...)
    con = {o['name'] for o in l['objects']}
    def don(node):
        if 'children' in node:
            node['children'] = [c for c in node['children'] if 'objectName' not in c or c['objectName'] in con]
            for c in node['children']: don(c)
    if 'objectsFolderStructure' in l: don(l['objectsFolderStructure'])
assert 'KiemTraTuDong' not in json.dumps(d, ensure_ascii=False)
assert 'TxtCucHop' not in json.dumps(d, ensure_ascii=False)

# ---------- 2. ghi chú ĐỌC TRƯỚC ----------
mau = next(e for e in X['Sự kiện chung các màn']['events'] if e['type'].endswith('Comment'))


def ghi_chu(text, nen):
    e = copy.deepcopy(mau); e['comment'] = text; e['comment2'] = ''
    e['color'] = {'r': nen[0], 'g': nen[1], 'b': nen[2]}; e['textR'] = e['textG'] = e['textB'] = 0
    return e


DOC_TRUOC = '''ĐỌC TRƯỚC (cho người mới dùng GDevelop)
• Scene = một màn hình của game (Menu, ChonLevel, HuongDan, Level1…Level15, SoTay). Scene Level1…15 gần như trống: chỉ đặt LevelHienTai = số màn rồi Link sang khối này.
• External Events = một trang event dùng chung được nhiều scene. Link = "chạy trang kia ngay tại đây". Vì vậy 15 màn dùng CHUNG một bộ luật; mỗi màn chỉ khác ở dữ liệu.
• Event = một dòng "NẾU (điều kiện bên trái) THÌ (hành động bên phải)". Không có điều kiện = luôn chạy. Event lồng bên trong chỉ chạy khi event cha đúng.
• Game chạy TOÀN BỘ các khối dưới đây từ trên xuống, 60 lần mỗi giây (mỗi lần gọi là một khung hình). Khối sau dùng kết quả khối trước trong cùng khung hình, nên đừng đổi thứ tự Link.
• Biến: biến toàn cục (dùng cho cả game: LevelHienTai, MoKhoa, Sao, DuLieuLevel), biến scene (chỉ trong màn đang chơi: KetQua, SoLanSai…), biến object (mỗi vật một bản: LinhKien.Loai, LinhKien.Huong…). Số 1 = có/bật, 0 = không/tắt.
• Dữ liệu từng màn KHÔNG nằm trong event: lời thoại, gợi ý, số dụng cụ trong khay nằm ở biến toàn cục DuLieuLevel.L<số màn>; vật lắp sẵn nằm ở External Layout "L<số màn>"; lời giải mẫu cho phím test ở "L<số màn>_Dung", "_Sai1"…; viền gợi ý ở "_GoiY". Màn hướng dẫn là L0.
• Bảng mạch là lưới 8 cột × 5 hàng, mỗi ô 96 px, góc trên trái ở (40, 60). Cột 0..7 tính từ trái, hàng 0..4 tính từ trên. Vị trí ô: x = 40 + 96 × Cot, y = 60 + 96 × Hang. Khay dụng cụ nằm từ y = 568 trở xuống.
• "Cờ" một khung hình: VuaThaVat, YeuCauKiemTra, DangKiemTra, HienKetQua, TatDen, CanCapNhat, XoayVat được bật ở khối này rồi khối khác đọc và tắt đi ngay, nên chỉ tồn tại rất ngắn.
• Trước khi sửa bằng script trong thư mục tools/, hãy đóng GDevelop; sửa xong mở lại (nếu không, bấm Lưu trong GDevelop sẽ ghi đè).'''

HUONG = '''BẢNG HƯỚNG XOAY (biến LinhKien.Huong). Mỗi lần xoay Huong tăng 1. "Cạnh có đầu dây" = biến CanhHo (1 = cạnh đó có đầu dây nối được; không phải "hở mạch").
• Dây thẳng: 0 = nằm ngang (trái–phải) · 1 = đứng dọc (trên–dưới).
• Dây góc: 0 = dưới + phải (┌) · 1 = dưới + trái (┐) · 2 = trên + trái (┘) · 3 = trên + phải (└).
• Pin, Nguồn (kí hiệu), Ampe kế, Vôn kế (cả bản thật lẫn kí hiệu): 0 = dọc, cực + ở trên · 1 = ngang, + bên phải · 2 = dọc, + ở dưới · 3 = ngang, + bên trái. (Cạnh có cực + lưu ở CanhCucCong.)
• Bóng đèn, Đèn (kí hiệu), Công tắc, Công tắc (kí hiệu): 0 / 1 là hai hướng. Đèn: 0 = dọc, 1 = ngang. Công tắc: 0 = ngang, 1 = dọc; Bat = 1 là đóng (bật), 0 là mở (tắt).
• Đèn LED (màn 4, 5): luôn nằm ngang; 0 = đầu ⊕ bên trái, 1 = đầu ⊕ bên phải.
• Điểm rẽ nhánh: 0 = trên–trái–phải (┴) · 1 = trên–dưới–trái (┤) · 2 = trên–dưới–phải (├) · 3 = dưới–trái–phải (┬).
• Thìa, đinh, thước, dây cao su: luôn nằm ngang, không xoay. Điện thoại: không nối dây.
• CoDinh = 1: vật có sẵn của màn (không gỡ, không xoay được). CoDinh = 0: vật người chơi lắp.'''

MA_LOI = '''BẢNG MÃ KẾT QUẢ (biến KetQua, do khối "Kiểm tra mạch - Kết luận" chọn, khối "Đóm thông báo" đọc để nói). Lời Đóm nói cho từng mã: xem file LOI_THOAI_DIEN_DOM.docx, mục 3.
• OK = mạch đúng nhiệm vụ → đèn sáng, thắng.
• TRONG = chưa lắp gì (không tính sai).
• Mạch hở: E1 = có chỗ đứt (ô viền đỏ) · PIN_NGANG = pin nằm ngang (màn 1) · E2 = nối bằng vật cách điện · SW_OFF = công tắc đang mở (không tính sai).
• Nguồn: E8 = chưa có nguồn · DIENTHOAI = lắp điện thoại vào chỗ nguồn · E6 = một viên pin trong hộp bị ngược · THIEU_PIN = hộp chưa đủ 3 pin · PIN_THUA = thêm pin thừa khi đã có hộp pin · THUA_NGUON = thêm nguồn thừa.
• Chiều dòng điện / an toàn: E4 = đèn LED ngược cực · E3 = dây nối tắt qua đèn (chập mạch).
• Đồng hồ đo: E5 = ampe kế ở đường vòng cạnh đèn · E7 = vôn kế trên đường chính · E9 = ampe kế / vôn kế mắc ngược đầu +.
• Chưa đủ nhiệm vụ (mạch kín nhưng thiếu): CAN_AMPE · CAN_VON · CAN_CONGTAC · THIEU_CONGTAC (màn 5).
• Ô bị lỗi lưu ở OLoiCot, OLoiHang (-1 = không có ô cụ thể).'''

X['Sự kiện chung các màn']['events'][0:0] = [ghi_chu(DOC_TRUOC, (255, 214, 153)), ghi_chu(HUONG, (214, 234, 255)), ghi_chu(MA_LOI, (255, 222, 222))]
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong: sửa ghi chú, xoá KiemTraTuDong + TxtCucHop, thêm 3 ghi chú đọc trước')
