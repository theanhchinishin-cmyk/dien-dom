# Đợt 34: sửa 3 lỗi người dùng báo (17/12). Đóng GDevelop trước khi chạy:
#   python -I -X utf8 tools/da_chay/dot34_sua3loi.py
# 1. Bản đồ làng hiện nhà chưa chơi như đã thắng (sáng, sao vàng). Nguyên nhân: dữ liệu chơi thử trong máy bị lệch
#    (MoKhoa = 15 mà màn 15 đã có sao). Lệch vì bấm Preview thẳng một màn trong GDevelop: game chưa qua Menu nên chưa đọc
#    tiến trình, thắng màn đó thì ghi lùi MoKhoa. Sửa: (a) Menu đọc tiến trình xong thì xoá sao lạc (màn từ MoKhoa trở đi
#    mà có sao, trừ màn cuối); (b) lúc thắng, đọc lại MoKhoa và sao của màn đã lưu trong máy rồi mới so, nên không ghi lùi.
# 2. Khung thoại to nhỏ theo câu (rộng theo chữ, câu dài thì xuống dòng và cao thêm), tâm khung luôn ngang đuôi khung.
#    Nút GỢI Ý và LÀM LẠI căn giữa dưới nút KIỂM TRA (cùng tâm với khung khay đồ bên phải).
# 3. Bảng thắng to hơn: dòng "Đã cập nhật Sổ tay: ..." vẫn ở giữa; bên dưới, bên trái là Đóm cầm Sổ tay (to, "thở" nhẹ,
#    rê chuột thì phóng to, dưới có chữ "Chạm để xem Sổ tay"), bên phải là nội dung vừa học và dòng "Đồ mới cho màn sau".
#    Chạm Đóm thì mở Sổ tay đúng trang có điều vừa học (DuLieuLevel.L<màn>.TrangSoTay, do tools/ap_loi_thoai.py tính),
#    bấm QUAY LẠI thì về lại bảng thắng.
import copy, shutil, sys
from PIL import Image
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
assert len(LEVELS) == 20
assert not any(o['name'] == 'DomThang' for o in LEVELS[0]['objects']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot34.json')

SO = lambda a, op, b: C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
NV = lambda v, op, b: C('NumberVariable', v, op, b)
DAT = lambda v, op, b: A('SetNumberVariable', v, op, b)

# ---------- Hình Đóm cầm Sổ tay cho bảng thắng (ghép từ 2 hình của nhóm, đúng cỡ hiện: 178 x 170) ----------
HINH = 'assets/nhom_1612/dom_sotay_bang.png'
dom = Image.open('assets/ui/dom.png').convert('RGBA')
st = Image.open('assets/nhom_1612/dom_cam_sotay.png').convert('RGBA')
ghep = Image.new('RGBA', (max(dom.width, st.width), max(dom.height, st.height)), (0, 0, 0, 0))
ghep.alpha_composite(st, (0, 0))      # Sổ tay nằm sau Đóm, cùng góc trên trái như trong màn (Dom và SoTayDom)
ghep.alpha_composite(dom, (0, 0))
DW, DH = 178, 170
ghep.resize((DW, DH), Image.LANCZOS).save(HINH)
if not any(r['name'] == HINH for r in d['resources']['resources']):
    d['resources']['resources'].append({'alwaysLoaded': False, 'file': HINH, 'kind': 'image', 'metadata': '', 'name': HINH,
                                        'smoothed': True, 'userAdded': True})

# ---------- Bố cục bảng thắng (toạ độ màn hình 1280 x 720) ----------
BX, BY, BW, BH = 270, 110, 740, 500           # bảng (hình 560 x 360 phóng lên)
DX, DY = BX + 40, 312                         # Đóm cầm Sổ tay (cách mép trái bảng 40)
TAM = DY + DH // 2                            # tâm Đóm theo chiều dọc: cột chữ bên phải căn giữa theo đây
COT = DX + DW + 26                            # mép trái cột chữ bên phải
RONG = BX + BW - 40 - COT                     # bề ngang tối đa của cột chữ (cách mép phải bảng 40, như bên trái)
SAO_Y, LYDO_Y, NUT_Y = 166, 240, 522

# ---------- Object mới cho 20 màn ----------
for l in LEVELS:
    o = {x['name']: x for x in l['objects']}
    nd = copy.deepcopy(o['TxtSoTay'])
    nd['name'] = 'TxtNoiDungSoTay'
    nd['textAlignment'] = nd['content']['textAlignment'] = 'left'
    l['objects'].append(nd)
    l['objects'].append({
        'adaptCollisionMaskAutomatically': False, 'assetStoreId': '', 'name': 'DomThang', 'type': 'Sprite', 'updateIfNotVisible': False,
        'variables': [{'name': n, 'type': 'number', 'value': v} for n, v in
                      (('GocX', 0), ('GocY', 0), ('TiLe', 1), ('TiLeMucTieu', 1), ('CoNhipTho', 1))],
        'effects': [], 'behaviors': [],
        'animations': [{'name': 'n', 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [{
            'hasCustomCollisionMask': False, 'image': HINH, 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
            'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}]})
    nhom = {g['name']: g for g in l['objectsGroups']}
    for g, ten in (('NhomBangThangTruot', 'TxtNoiDungSoTay'), ('NhomBangThangChu', 'TxtNoiDungSoTay'),
                   ('NhomBangThangHinh', 'DomThang'), ('NhomNutBangThang', 'DomThang')):
        nhom[g]['objects'].append({'name': ten})
    goc = l.setdefault('objectsFolderStructure', {'folderName': '__ROOT', 'children': []})
    goc['children'] += [{'objectName': 'TxtNoiDungSoTay'}, {'objectName': 'DomThang'}]
    # biến tạm để đọc số đã lưu trong máy (như GiaTriDoc của Menu)
    l['variables'].append({'name': 'GiaTriDoc', 'type': 'number', 'value': 0})
    # GỢI Ý + LÀM LẠI (124 + 12 + 124 = 260 px) căn giữa dưới KIỂM TRA: tâm x = 1036
    for i in l['instances']:
        if i['name'] == 'NutGoiY':
            assert (i['x'], i['y']) == (994, 642), l['name']
            i['x'] = 906
        if i['name'] == 'NutLamLai':
            assert (i['x'], i['y']) == (1126, 642), l['name']
            i['x'] = 1042

# ---------- 1a. Menu: xoá sao lạc sau khi đọc ----------
MN = scene(d, 'Menu')['events']
assert MN[3].get('name') == 'Khởi tạo'
MN[3]['events'][0]['comment'] += (' Sao lạc: màn từ MoKhoa trở đi (chưa thắng, vì thắng màn nào thì MoKhoa đã lên màn sau) mà vẫn có sao '
                                  '(dữ liệu chơi thử cũ, ví dụ do bấm Preview thẳng một màn trong GDevelop) thì xoá về 0, cả trong máy, '
                                  'để Bản đồ làng hiện nhà đó là chưa chơi. Riêng màn cuối: khi MoKhoa đã tới màn cuối thì sao của nó là thật, giữ nguyên.')
lap = MN[3]['events'][1]['events'][2]['events'][0]
assert lap['type'].endswith('Repeat') and 'LireFichierExp' in ren(lap['events'][0]) and 'Dem, =, Dem + 1' in ren(lap['events'][1])
lap['events'].insert(1, E([NV('Dem', '>=', 'MoKhoa'), NV('MoKhoa', '<', 'ManCuoi'), SO('Sao["L" + ToString(Dem)]', '>', '0')],
                          [DAT('Sao["L" + ToString(Dem)]', '=', '0'), A('EcrireFichierExp', '"DienDom"', '"SaoL" + ToString(Dem)', '0')]))

# ---------- 1b + 3. Thắng màn ----------
T = ext(d, 'Thắng màn')[0]['events']
T[0]['comment'] = ('Thắng: tính sao, lưu tiến trình, hiện bảng thắng (nút Màn tiếp / Chọn màn / Chơi lại, Đóm cầm Sổ tay). Riêng màn 1 '
                   'lần thắng đầu thì Đóm báo trang Sổ tay mới trước; màn 5, 10, 15, 20 lần thắng đầu thì chiếu đoạn truyện ngay khi hiện bảng thắng.')
th = T[7]
assert th['events'][5]['comment'].startswith('Lưu số sao')
th['events'][5]['comment'] = ('Lưu số sao (chỉ giữ kết quả cao nhất) và mở khóa màn sau vào bộ nhớ máy. Trước khi so, đọc lại MoKhoa và số sao '
                              'của màn này đã lưu trong máy (lấy số lớn hơn): bấm Preview thẳng một màn trong GDevelop thì game chưa qua Menu '
                              'nên chưa đọc tiến trình, không đọc lại thì sẽ ghi lùi MoKhoa. GiaTriDoc là biến tạm để đọc.')
th['events'][6:6] = [
    E([C('GroupExists', '"DienDom"', '"MoKhoa"')],
      [A('ReadNumberFromStorage', '"DienDom"', '"MoKhoa"', '', 'GiaTriDoc'), DAT('MoKhoa', '=', 'max(MoKhoa, GiaTriDoc)')]),
    E([C('GroupExists', '"DienDom"', '"Sao" + MaMan')],
      [A('ReadNumberFromStorage', '"DienDom"', '"Sao" + MaMan', '', 'GiaTriDoc'), DAT('Sao[MaMan]', '=', 'max(Sao[MaMan], GiaTriDoc)')]),
]
cm_tao = th['events'][10]
assert cm_tao['comment'].startswith('Tạo bảng thắng')
cm_tao['comment'] = ('Tạo bảng thắng (bảng 740 x 500, giữa màn hình): tên màn, ba sao, dòng "Đã cập nhật Sổ tay: ..." ở giữa; bên dưới, '
                     'bên trái là Đóm cầm Sổ tay (DomThang, chạm vào thì mở Sổ tay, dưới có chữ "Chạm để xem Sổ tay"), bên phải là '
                     'điều vừa học (TxtNoiDungSoTay, xuống dòng cân đều) căn giữa theo chiều cao Đóm; hàng nút ở đáy bảng.')
tao = th['events'][11]
assert 'Create(, BangThang, 360, 160' in ren(tao)
q = lambda s: '"%s"' % s
# Xuống dòng cân đều: đo bề ngang câu khi chưa xuống dòng (W), số dòng cần = ceil(W / bề ngang tối đa), rồi cho xuống dòng ở
# W / số dòng + 24 px, nên các dòng dài gần bằng nhau (không còn một chữ lẻ loi ở dòng cuối).
CHIA = 'min({R}, {W} / ceil({W} / {R}) + 24)'
tao['actions'] = [
    A('Create', '', 'NenToi', '0', '0', ''), A('ChangeScale', 'NenToi', '=', '20'), A('SetZOrder', 'NenToi', '=', '200'),
    A('Create', '', 'BangThang', str(BX), str(BY), ''), A('ChangeScaleWidth', 'BangThang', '=', '%d / 560' % BW),
    A('ChangeScaleHeight', 'BangThang', '=', '%d / 360' % BH), A('SetZOrder', 'BangThang', '=', '201'),
    A('Create', '', 'TxtThang', '380', str(BY + 14), ''), A('SetZOrder', 'TxtThang', '=', '202'),
    A('TextObject::SetWrapping', 'TxtThang', 'yes'), A('TextObject::WrappingWidth', 'TxtThang', '=', '520'),
    A('TextObject::String', 'TxtThang', '=', '"Hoàn thành màn " + ToString(LevelHienTai) + "!"'),
    A('Create', '', 'TxtSoTay', '300', '276', ''), A('SetZOrder', 'TxtSoTay', '=', '202'),
    A('TextObject::SetWrapping', 'TxtSoTay', 'yes'), A('TextObject::WrappingWidth', 'TxtSoTay', '=', '680'),
    A('TextObject::String', 'TxtSoTay', '=', '"Đã cập nhật Sổ tay: " + DuLieuLevel[MaMan].SoTayTieuDe'),
    A('Create', '', 'DomThang', str(DX), str(DY), ''), A('SetZOrder', 'DomThang', '=', '202'),
    A('Create', '', 'TxtLyDo', str(DX + DW // 2 - 90), str(DY + DH + 3), ''), A('SetZOrder', 'TxtLyDo', '=', '202'),
    A('TextObject::SetWrapping', 'TxtLyDo', 'yes'), A('TextObject::WrappingWidth', 'TxtLyDo', '=', '181'),
    A('TextObject::String', 'TxtLyDo', '=', q('Chạm để xem Sổ tay')), A('TextObject::ChangeColor', 'TxtLyDo', q('255;226;140')),
    A('Create', '', 'TxtNoiDungSoTay', str(COT), '0', ''), A('SetZOrder', 'TxtNoiDungSoTay', '=', '202'),
    A('TextObject::String', 'TxtNoiDungSoTay', '=', 'DuLieuLevel[MaMan].SoTayNoiDung'),
    A('TextObject::SetWrapping', 'TxtNoiDungSoTay', 'no'),
    A('TextObject::WrappingWidth', 'TxtNoiDungSoTay', '=', CHIA.format(R=RONG, W='TxtNoiDungSoTay.Width()')),
    A('TextObject::SetWrapping', 'TxtNoiDungSoTay', 'yes'),
    A('MettreY', 'TxtNoiDungSoTay', '=', '%d - TxtNoiDungSoTay.Height() / 2' % TAM),
    A('Create', '', 'NutManTiep', '380', str(NUT_Y), ''), A('SetZOrder', 'NutManTiep', '=', '202'),
    A('Create', '', 'NutChonManBang', '560', str(NUT_Y + 2), ''), A('SetZOrder', 'NutChonManBang', '=', '202'),
    A('Create', '', 'NutChoiLai', '740', str(NUT_Y), ''), A('SetZOrder', 'NutChoiLai', '=', '202'),
]
cm_moi = th['events'][12]
assert cm_moi['comment'].startswith('Màn sau có dụng cụ mới')
cm_moi['comment'] = ('Màn sau có dụng cụ mới (DuLieuLevel.L<màn sau>.Moi): dưới điều vừa học thêm dòng "Đồ mới cho màn sau" kèm hình '
                     '(như nhận cây mới trong game); cả cột chữ dời lên để vẫn căn giữa theo Đóm. Đồ đó cũng vừa được thêm vào Sổ tay.')
moi = th['events'][13]
assert 'Create(, IconDoMoi, 396, 392' in ren(moi)
moi['actions'] = [
    A('MettreY', 'TxtNoiDungSoTay', '=', '%d - (TxtNoiDungSoTay.Height() + 14 + 56) / 2' % TAM),
    A('Create', '', 'IconDoMoi', str(COT), 'TxtNoiDungSoTay.Y() + TxtNoiDungSoTay.Height() + 14', ''),
    A('ChangeScale', 'IconDoMoi', '=', '0.7'), A('SetZOrder', 'IconDoMoi', '=', '202'),
    A('SetAnimationName', 'IconDoMoi', 'DuLieuLevel["L" + ToString(LevelHienTai + 1)].Moi'),
    A('Create', '', 'TxtDoMoi', str(COT + 64), '0', ''), A('SetZOrder', 'TxtDoMoi', '=', '202'),
    A('TextObject::String', 'TxtDoMoi', '=', '"Đồ mới cho màn sau: " + DungCu[DuLieuLevel["L" + ToString(LevelHienTai + 1)].Moi].Ten'),
    A('MettreY', 'TxtDoMoi', '=', 'IconDoMoi.Y() + 28 - TxtDoMoi.Height() / 2'),
]
# ba sao và chữ dưới sao: dời lên theo bảng mới
for e in th['events'][15:20]:
    for a in e['actions']:
        if a['type']['value'] == 'Create' and a['parameters'][1] == 'SaoThang':
            assert a['parameters'][3] == '214'; a['parameters'][3] = str(SAO_Y)
        if a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtLyDo':
            assert a['parameters'][3] == '288'; a['parameters'][3] = str(LYDO_Y)
# căn giữa cả khối Đóm + cột chữ theo bề ngang bảng (chạy trước khi tạo sao, lúc này TxtLyDo chỉ có dòng "Chạm để xem Sổ tay")
assert th['events'][14]['comment'].startswith('Ba sao tính riêng')
th['events'][14:14] = [
    CM('Căn giữa cả khối Đóm + cột chữ theo bề ngang bảng (tâm x = 640), để hai bên chừa đều nhau dù câu dài hay ngắn. '
       'Bề ngang cột chữ = dòng dài nhất trong điều vừa học (bề ngang xuống dòng trừ 12 cho phần dư) hoặc dòng "Đồ mới" (hình 64 + chữ). '
       'Chạy trước khi tạo sao, lúc này TxtLyDo chỉ có dòng "Chạm để xem Sổ tay" dưới Đóm.'),
    E([], [A('MettreX', 'DomThang', '=', '640 - (%d + 26 + max(TxtNoiDungSoTay.Width() - 12, 64 + TxtDoMoi.Width())) / 2' % DW),
           A('MettreX', 'TxtLyDo', '=', 'DomThang.X() + %d - 90' % (DW // 2)),
           A('MettreX', 'TxtNoiDungSoTay', '=', 'DomThang.X() + %d + 26' % DW),
           A('MettreX', 'IconDoMoi', '=', 'TxtNoiDungSoTay.X()'),
           A('MettreX', 'TxtDoMoi', '=', 'TxtNoiDungSoTay.X() + 64')]),
]
# chạm Đóm ở bảng thắng: mở Sổ tay đúng trang
assert 'NutChonManBang' in ren(T[11])
T[12:12] = [
    CM('Chạm Đóm cầm Sổ tay ở bảng thắng (DomThang): mở Sổ tay đúng trang có điều vừa học ở màn này '
       '(DuLieuLevel[MaMan].TrangSoTay; -1 = trang mặc định). Màn chỉ tạm dừng; bấm QUAY LẠI trong Sổ tay thì về lại bảng thắng.'),
    E([C('StringVariable', 'TrangThaiGame', '=', '"thang"'), C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'DomThang', '', 'yes', '')],
      [A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1'), DAT('SoTayTuMan', '=', '1'),
       DAT('TrangSoTayMo', '=', 'DuLieuLevel[MaMan].TrangSoTay'), A('PushScene', '', '"SoTay"')]),
]

# ---------- 2. Khung thoại to nhỏ theo câu ----------
CD = ext(d, 'Chuyển động giao diện')[0]['events']
assert CD[8]['comment'].startswith('Khung thoại') and 'CauThoaiCu' in ren(CD[9])
CD[8]['comment'] = ('Khung thoại (KhungThoai, đuôi DuoiThoai chỉ vào Đóm, chữ TxtGo) nảy lên mỗi khi Đóm nói câu mới (so với CauThoaiCu): '
                    'lệch xuống 14 px rồi Tween về chỗ cũ trong 0,35 giây kiểu nảy. Câu đầy đủ nằm trong TxtThoai (ẩn), dùng để đo: '
                    'tắt xuống dòng để đo bề ngang câu; dài quá 670 px thì xuống dòng cân đều (các dòng dài gần bằng nhau, không quá 670 px; khung rộng nhất 710 px, không chạm nút GỢI Ý). Khung rộng = bề ngang chữ + 40, '
                    'cao = chiều cao chữ + 34 (ít nhất 64), mép trái giữ nguyên, tâm khung ngang tâm đuôi khung (đổi GocY của khung). '
                    'TxtGo hiện dần từng chữ, 45 chữ mỗi giây, xuống dòng như TxtThoai, đặt giữa khung theo chiều cao của câu đầy đủ.')
CD[9]['actions'] += [A('TextObject::SetWrapping', 'TxtThoai', 'no'), A('TextObject::SetWrapping', 'TxtGo', 'no')]
CD[9]['events'] = [
    E([SO('TxtThoai.Width()', '>', '670')],
      [A('TextObject::WrappingWidth', 'TxtThoai', '=', CHIA.format(R=670, W='TxtThoai.Width()')), A('TextObject::SetWrapping', 'TxtThoai', 'yes'),
       A('TextObject::WrappingWidth', 'TxtGo', '=', 'TxtThoai.Width()'), A('TextObject::SetWrapping', 'TxtGo', 'yes')]),
    E([], [A('PanelSpriteObject::Width', 'KhungThoai', '=', 'max(120, TxtThoai.Width() + 40)'),
           A('PanelSpriteObject::Height', 'KhungThoai', '=', 'max(64, TxtThoai.Height() + 34)'),
           A('SetNumberObjectVariable', 'KhungThoai', 'GocY', '=', 'DuoiThoai.GocY + DuoiThoai.Height() / 2 - KhungThoai.Height() / 2')]),
]

# ---------- BẢNG BIẾN trong game ----------
BB = ext(d, 'Sự kiện chung các màn')
moc = '• DuLieuLevel: dữ liệu từng màn (L1 … L20): tên, lời thoại, đồ trong khay (Khay), đáp án (DapAn), luật riêng của màn'
assert BB[8]['comment'].count(moc) == 1
BB[8]['comment'] = BB[8]['comment'].replace(moc, moc + ', trang Sổ tay có điều vừa học (TrangSoTay, chạm Đóm ở bảng thắng thì mở trang này)')
assert BB[13]['comment'].startswith('BẢNG BIẾN – Biến của màn chơi: Đóm, gợi ý, sao') and BB[13]['comment'].count('• SoSao:') == 1
BB[13]['comment'] = BB[13]['comment'].replace('• SoSao:', '• GiaTriDoc: biến tạm để đọc số đã lưu trong máy (lúc thắng, đọc lại MoKhoa và sao của màn)\n• SoSao:')
assert BB[15]['comment'].rstrip().endswith('để hiệu ứng trượt vào đưa về đúng chỗ')
BB[15]['comment'] = BB[15]['comment'].rstrip() + (
    '\n• DomThang (Đóm cầm Sổ tay trên bảng thắng, chạm vào thì mở Sổ tay): GocX, GocY = vị trí gốc; TiLe, TiLeMucTieu = cỡ hiện tại / '
    'cỡ muốn tới (phóng to khi rê chuột); CoNhipTho = 1 thì "thở" nhẹ\n'
    '• TxtNoiDungSoTay (điều vừa học, cột bên phải bảng thắng): GocX, GocY = vị trí gốc')

save(d)
print('xong: sửa sao lạc / ghi lùi tiến trình, khung thoại theo câu, nút Gợi ý - Làm lại, bảng thắng có Đóm cầm Sổ tay')
