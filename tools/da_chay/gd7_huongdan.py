# Đợt sửa 7: màn HƯỚNG DẪN chơi (scene "HuongDan", LevelHienTai = 0).
# Lần đầu bấm CHƠI ở menu thì vào hướng dẫn; xong (hoặc bấm Chọn màn để bỏ qua) thì về bản đồ chọn màn
# và lưu "DaXemHuongDan" để lần sau vào thẳng bản đồ. Ở bản đồ có thể xem lại bằng nút "Hướng dẫn".
# Màn hướng dẫn dùng chung toàn bộ cách chơi (Sự kiện chung các màn), cộng thêm External Events "Màn hướng dẫn"
# dẫn từng bước: 1 kéo pin vào ô -> 2 chạm để xoay pin -> 3 kéo kìm gỡ thước -> 4 chạm đóng công tắc -> 5 bấm Kiểm tra.
import json, copy, uuid

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
L = {l['name']: l for l in d['layouts']}
EE = {x['name']: x for x in d['externalEvents']}


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def GROUP(name, evs):
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': evs}


def OR(*xs): return I('BuiltinCommonInstructions::Or', sub=list(xs))


def AM(ten): return I('PlaySound', '', 'assets/amthanh/' + ten + '.wav', 'no', '70', '1')


def LK(x, y, **v):
    return {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'LinhKien', 'persistentUuid': str(uuid.uuid4()), 'width': 0,
            'x': 40 + 96 * x, 'y': 60 + 96 * y, 'zOrder': 5, 'numberProperties': [], 'stringProperties': [],
            'initialVariables': [{'name': k, 'type': 'string' if isinstance(val, str) else 'number', 'value': val} for k, val in v.items()]}


# ---------- 1. Bảng mạch hướng dẫn (External Layout "L0") ----------
l1 = [x for x in d['externalLayouts'] if x['name'] == 'L1'][0]
l0 = copy.deepcopy(l1); l0['name'] = 'L0'; l0['associatedLayout'] = 'HuongDan'
inst = []
for i in l0['instances']:
    i['persistentUuid'] = str(uuid.uuid4())
    v = {a['name']: a.get('value') for a in i.get('initialVariables', [])}
    if i['name'] == 'LinhKien' and (i['x'] - 40) // 96 == 3 and (i['y'] - 60) // 96 == 3:
        inst.append(LK(3, 3, Loai='congtac', Huong=0, CoDinh=1, Bat=0))   # công tắc có sẵn, đang mở
        continue
    inst.append(i)
inst.append(LK(3, 2, Loai='vat_thuoc', Huong=0, CoDinh=0))               # thước nhựa đặt nhầm, cần gỡ bằng kìm
l0['instances'] = inst
d['externalLayouts'] = [x for x in d['externalLayouts'] if x['name'] != 'L0'] + [l0]

# ---------- 2. Dữ liệu màn L0 ----------
dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
dl['children'] = [c for c in dl['children'] if c['name'] != 'L0']
c0 = copy.deepcopy([c for c in dl['children'] if c['name'] == 'L1'][0]); c0['name'] = 'L0'
k = {x['name']: x for x in c0['children']}
for kh in k['Khay']['children']:
    kh['value'] = 1 if kh['name'] == 'pin' else 0
for ten, val in {'Ten': 'Hướng dẫn chơi', 'BaiHoc': 'Làm quen cách chơi', 'NhiemVu': 'Làm theo lời Đóm từng bước.',
                 'MoDau': 'Chào cậu! Tớ là Đóm. Giữ chuột vào viên Pin dưới khay rồi kéo nó vào ô nét đứt đang nhấp nháy.',
                 'GoiY1': 'Làm theo lời tớ trong bóng thoại này nhé, từng bước một.',
                 'GoiY2': 'Ô nhấp nháy vàng là chỗ cậu cần làm tiếp.',
                 'GoiY3': 'Chạm nhanh = xoay. Kéo kìm thả lên vật = gỡ. Chạm công tắc = bật/tắt.',
                 'SoTayTieuDe': '', 'SoTayNoiDung': '', 'CoHopPin': 0, 'ChiThaONetDut': 1, 'CanCongTac': 0, 'SoBayF3': 0,
                 'SoKiHieuDaHoc': 0, 'TheKiHieu': '', 'CoYeuCauBatTat': 0, 'GoiYCoVien': 0}.items():
    if ten in k: k[ten]['value'] = val
dl['children'].insert(0, c0)

# ---------- 3. Scene HuongDan: chép Level1 ----------
d['layouts'] = [l for l in d['layouts'] if l['name'] != 'HuongDan']
hd = copy.deepcopy(L['Level1']); hd['name'] = 'HuongDan'; hd['title'] = ''
for i in hd['instances']: i['persistentUuid'] = str(uuid.uuid4())
ob = {o['name']: o for o in hd['objects']}
vien = copy.deepcopy(ob['VienGoiY']); vien['name'] = 'VienHuongDan'
hd['objects'].append(vien); hd['objectsFolderStructure']['children'].append({'objectName': 'VienHuongDan'})
for n, v in [('BuocHD', 0), ('BuocHDCu', -1), ('PinDaNgang', 0)]:
    hd['variables'].append({'name': n, 'type': 'number', 'value': v})
hd['events'] = [
    GROUP('Hướng dẫn', [
        CM('Scene hướng dẫn chơi: LevelHienTai = 0. Cách chơi chung nằm trong Sự kiện chung các màn; các bước hướng dẫn nằm trong Màn hướng dẫn.'),
        EV([I('SceneJustBegins', '')], [I('SetNumberVariable', 'LevelHienTai', '=', '0'), I('Video::Play', 'Background')])]),
    {'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': 'Sự kiện chung các màn'},
    {'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': 'Màn hướng dẫn'},
]
i_lv = [k for k, l in enumerate(d['layouts']) if l['name'] == 'ChonLevel'][0]
d['layouts'].insert(i_lv + 1, hd)

# ---------- 4. Các bước hướng dẫn ----------
PIN_O = [I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"pin"'), I('NumberObjectVariable', 'LinhKien', 'Cot', '=', '1'),
         I('NumberObjectVariable', 'LinhKien', 'Hang', '=', '2'), I('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '0')]
LOI = {1: 'Chào cậu! Tớ là Đóm. Giữ chuột vào viên Pin dưới khay rồi kéo nó vào ô nét đứt đang nhấp nháy.',
       2: 'Giỏi lắm! Pin đang nằm ngang nên chưa chạm hai đầu dây. Chạm nhanh vào viên pin để xoay cho nó đứng dọc.',
       3: 'Đúng rồi! Có cái thước nhựa bị đặt nhầm trên bảng. Giữ chuột vào cái kìm ở góc phải khay, kéo tới cái thước rồi thả ra để gỡ nó.',
       4: 'Gọn rồi! Công tắc đang hở. Chạm vào công tắc để đóng nó lại (đóng công tắc = bật).',
       5: 'Mạch đã đủ rồi. Bấm nút KIỂM TRA để xem đèn có sáng không nhé!'}
# vị trí ô viền nhấp nháy (x, y, tỉ lệ ngang, tỉ lệ dọc)
VT = {1: ('136', '252', '1', '1'), 2: ('136', '252', '1', '1'), 3: ('328', '252', '1', '1'), 4: ('328', '348', '1', '1'),
      5: ('846', '480', '1.38', '0.54')}
buoc = [
    CM('Tính bước hiện tại từ trạng thái bảng mạch (làm sai thứ tự vẫn được): 1 chưa có pin trong ô nét đứt; 2 pin còn nằm ngang; '
       '3 còn cái thước nhựa; 4 công tắc còn mở; 5 chỉ còn bấm Kiểm tra.'),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"choi"')], [I('SetNumberVariable', 'BuocHD', '=', '1')],
       [EV(PIN_O, [I('SetNumberVariable', 'BuocHD', '=', '2')],
           [EV([OR(I('NumberObjectVariable', 'LinhKien', 'Huong', '=', '0'), I('NumberObjectVariable', 'LinhKien', 'Huong', '=', '2'))],
               [I('SetNumberVariable', 'BuocHD', '=', '3')])]),
        EV([I('NumberVariable', 'BuocHD', '=', '3'), I('BuiltinCommonInstructions::CompareNumbers', 'SoThuocTrenBang', '=', '0')],
           [I('SetNumberVariable', 'BuocHD', '=', '4')],
           [EV([I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac"'), I('NumberObjectVariable', 'LinhKien', 'Bat', '=', '1')],
               [I('SetNumberVariable', 'BuocHD', '=', '5')])])]),
    CM('Đếm thước nhựa còn trên bảng (dùng ở trên ngay khung hình sau).'),
    EV([], [I('SetNumberVariable', 'SoThuocTrenBang', '=', '0')],
       [EV([I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"vat_thuoc"')], [I('SetNumberVariable', 'SoThuocTrenBang', '=', 'Count(LinhKien)')])]),
    CM('Pin vừa đặt vào ô lần đầu: cho nó nằm ngang để người chơi tập xoay.'),
    EV(PIN_O + [I('NumberVariable', 'PinDaNgang', '=', '0')],
       [I('SetNumberVariable', 'PinDaNgang', '=', '1'), I('SetNumberObjectVariable', 'LinhKien', 'Huong', '=', '1'),
        I('SetNumberObjectVariable', 'LinhKien', 'CanCapNhat', '=', '1')]),
    CM('Bước đổi: Đóm nói câu của bước mới, ô viền nhấp nháy dời tới chỗ cần làm.'),
]
for b in range(1, 6):
    x, y, sx, sy = VT[b]
    buoc.append(EV([I('NumberVariable', 'BuocHD', '=', str(b)), I('NumberVariable', 'BuocHDCu', '!=', str(b))],
                   [I('SetNumberVariable', 'BuocHDCu', '=', str(b)), I('TextObject::String', 'TxtThoai', '=', '"' + LOI[b] + '"'),
                    I('Delete', 'VienHuongDan', ''), I('Create', '', 'VienHuongDan', x, y, ''), I('SetZOrder', 'VienHuongDan', '=', '60'),
                    I('ChangeScaleWidth', 'VienHuongDan', '=', sx), I('ChangeScaleHeight', 'VienHuongDan', '=', sy)]
                   + ([AM('dung')] if b > 1 else [])))
buoc.append(EV([I('NumberVariable', 'BuocHD', '=', '3')], [I('Show', 'VienKim', '')]))
buoc.append(EV([], [I('Opacity', 'VienHuongDan', '=', '120 + 135 * abs(sin(TimeFromStart() * 4))')]))
xong = [
    CM('Mạch đúng: thay vì hiện bảng thắng, Đóm khen rồi tự về bản đồ chọn màn sau 3 giây. Lưu DaXemHuongDan để lần sau không vào hướng dẫn nữa.'),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"thang_cho"')],
       [I('SetStringVariable', 'TrangThaiGame', '=', '"hd_xong"'), I('ResetTimer', '', '"hd"'), I('Delete', 'VienHuongDan', ''),
        I('TextObject::String', 'TxtThoai', '=', '"Đèn sáng rồi! Cậu đã biết cách chơi. Cùng tớ thắp sáng cả làng nhé!"'),
        I('EcrireFichierExp', '"DienDom"', '"DaXemHuongDan"', '1'), AM('thang')]),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"hd_xong"'), I('CompareTimer', '', '"hd"', '>', '3')], [I('Scene', '', '"ChonLevel"', '')]),
    CM('Bấm Chọn màn để bỏ qua hướng dẫn: cũng lưu là đã xem.'),
    EV([I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'NutChonMan', '', 'yes', '')], [I('EcrireFichierExp', '"DienDom"', '"DaXemHuongDan"', '1')]),
]
dau = [
    CM('Chữ trên khung phải của màn hướng dẫn.'),
    EV([I('SceneJustBegins', '')], [I('TextObject::String', 'TxtTenMan', '=', '"Hướng dẫn chơi"'),
                                     I('TextObject::String', 'TxtBaiHoc', '=', '"Bài học: Làm quen cách chơi"')]),
]
EE_hd = {'associatedLayout': 'HuongDan', 'lastChangeTimeStamp': 0, 'name': 'Màn hướng dẫn',
         'events': [GROUP('Hướng dẫn từng bước', dau + buoc + xong)]}
d['externalEvents'] = [x for x in d['externalEvents'] if x['name'] != 'Màn hướng dẫn'] + [EE_hd]
hd['variables'].append({'name': 'SoThuocTrenBang', 'type': 'number', 'value': 1})

# ---------- 5. Menu: lần đầu bấm CHƠI thì vào hướng dẫn ----------
m = L['Menu']
nut = [e for e in m['events'] if e.get('name') == 'Nút bấm'][0]['events']
play = [e for e in nut if any(c['parameters'][:1] == ['NutPlay'] for c in e.get('conditions', []))][0]
play['actions'] = []
play['events'] = [
    EV([I('GroupExists', '"DienDom"', '"DaXemHuongDan"')], [I('Scene', '', '"ChonLevel"', '')]),
    EV([I('GroupExists', '"DienDom"', '"DaXemHuongDan"', inv=True)], [I('Scene', '', '"HuongDan"', '')]),
]
nut[0]['comment'] = 'Nút Chơi: lần đầu (chưa lưu DaXemHuongDan) thì vào màn Hướng dẫn, các lần sau vào thẳng bản đồ chọn màn. Nút Sổ tay mở các mục kiến thức. Chỉ chạy khi thả chuột.'

# ---------- 6. Bản đồ: nút xem lại hướng dẫn (góc trên trái, cạnh "Bản đồ làng") ----------
c = L['ChonLevel']
cob = {o['name']: o for o in c['objects']}
if 'NutHuongDan' not in cob:
    n = copy.deepcopy(cob['NutVeMenu']); n['name'] = 'NutHuongDan'
    n['animations'][0]['directions'][0]['sprites'][0]['image'] = 'assets/kyhieu/nut_huongdan.png'
    c['objects'].append(n); c['objectsFolderStructure']['children'].append({'objectName': 'NutHuongDan'})
    c['instances'].append({'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'NutHuongDan', 'persistentUuid': str(uuid.uuid4()),
                           'width': 0, 'x': 200, 'y': 26, 'zOrder': 5, 'numberProperties': [], 'stringProperties': [],
                           'initialVariables': [{'name': 'CoNhipTho', 'type': 'number', 'value': 0}]})
    for g in c['objectsGroups']:
        if g['name'] == 'NhomNutBanDo': g['objects'].append({'name': 'NutHuongDan'})
    bam = [e for e in c['events'] if e.get('name') == 'Bấm'][0]['events']
    bam.append(EV([I('MouseButtonReleased', '', 'Left'), I('IsCursorOnObject', 'NutHuongDan', '', 'yes', '')], [I('Scene', '', '"HuongDan"', '')]))
    bam[0]['comment'] += ' Nút "Hướng dẫn" (góc trên trái) mở lại màn hướng dẫn chơi.'

res = d['resources']['resources']
if not any(r['name'] == 'assets/kyhieu/nut_huongdan.png' for r in res):
    res.append({'file': 'assets/kyhieu/nut_huongdan.png', 'kind': 'image', 'metadata': '', 'name': 'assets/kyhieu/nut_huongdan.png', 'smoothed': True, 'userAdded': True})
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong màn hướng dẫn')
