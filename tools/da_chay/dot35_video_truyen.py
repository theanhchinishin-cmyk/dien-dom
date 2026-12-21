# Đợt 35 (19/12): thay các đoạn truyện chữ ở scene CotTruyen bằng 5 video của nhóm.
#   Vd_mo_dau  <- intro_chinh_thuc.mp4              (nén lại 720p H.264 vì bản gốc HEVC 1080p 43 MB)
#   Vd_sau5    <- outro1_sau_man5_kho.mp4
#   Vd_sau10   <- outro2_sau_man10_tram_dien.mp4
#   Vd_sau15   <- outro3_sau_man15_xuong_von.mp4
#   Vd_sau20   <- outro4_sau_man20_quang_truong.mp4
# Video gốc ở tu_nhom/goc/drive_19-12/, bản dùng trong game ở assets/video/truyen_*.mp4.
# Trailer không đưa vào game (người dùng chọn).
# Chạy từ thư mục game, đóng GDevelop trước:  python -I -X utf8 tools/da_chay/dot35_video_truyen.py
import os, shutil, sys, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dot31_chung import P, load, save, scene, C, A, E, CM

shutil.copy(P, '_x/sao_luu/Dom.before-dot35.json')
d = load()
CT = scene(d, 'CotTruyen')
DOAN = ['mo_dau', 'sau5', 'sau10', 'sau15', 'sau20']

# 1. File video vào danh sách tài nguyên
co = {r['name'] for r in d['resources']['resources']}
for doan in DOAN:
    ten = 'truyen_%s.mp4' % doan
    assert os.path.exists('assets/video/' + ten), ten
    if ten not in co:
        d['resources']['resources'].append({'file': 'assets/video/' + ten, 'kind': 'video', 'metadata': '', 'name': ten, 'userAdded': True})

# 2. Bỏ các đối tượng chỉ dùng cho khung thoại chữ; thêm 5 đối tượng video + nhóm VideoTruyen
BO = {'KhungCanh', 'TxtCanh', 'KhungVon', 'TxtVon', 'KhungThoai', 'TxtAi', 'TxtTaCanh', 'TxtLoi', 'TxtCham'}
CT['objects'] = [o for o in CT['objects'] if o['name'] not in BO]
CT['instances'] = [i for i in CT['instances'] if i['name'] not in BO]
CT['objectsFolderStructure']['children'] = [c for c in CT['objectsFolderStructure']['children'] if c.get('objectName') not in BO]
for doan in DOAN:
    ten = 'Vd_' + doan
    if any(o['name'] == ten for o in CT['objects']):
        continue
    CT['objects'].append({'assetStoreId': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'type': 'Video::VideoObject',
                          'variables': [], 'effects': [], 'behaviors': [],
                          'content': {'opacity': 255, 'loop': False, 'volume': 100, 'videoResource': 'truyen_%s.mp4' % doan}})
    CT['objectsFolderStructure']['children'].append({'objectName': ten})
CT['objectsGroups'] = [g for g in CT['objectsGroups'] if g['name'] != 'VideoTruyen']
CT['objectsGroups'].append({'name': 'VideoTruyen', 'objects': [{'name': 'Vd_' + x} for x in DOAN]})

# 3. Biến: bỏ KhungSo, DemChu (không còn khung thoại); Truyen chỉ còn KetThuc (chữ màn hình cuối game)
CT['variables'] = [v for v in CT['variables'] if v['name'] not in ('KhungSo', 'DemChu')]
TR = next(v for v in CT['variables'] if v['name'] == 'Truyen')
TR['children'] = [c for c in TR['children'] if c['name'] == 'KetThuc']

# 4. Event
ev = CT['events']
CON_VIDEO = C('SceneInstancesCount', '', 'VideoTruyen', '>', '0')
HET_VIDEO = C('SceneInstancesCount', '', 'VideoTruyen', '=', '0')
NUT = A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1')

ev[0]['comment'] = ('CẢNH TRUYỆN. Chiếu video truyện của nhóm theo biến toàn cục PhanTruyen: "mo_dau" (đoạn mở đầu: lần đầu bấm CHƠI, '
                    'hoặc bấm XEM TRUYỆN ở menu), "sau5", "sau10", "sau15", "sau20" (thắng lần đầu màn 5, 10, 15, 20: màn chơi mở scene '
                    'này đè lên, xem xong quay lại bảng thắng của màn). Mỗi đoạn là một đối tượng video tên "Vd_" + PhanTruyen '
                    '(Vd_mo_dau, Vd_sau5, ...), cả 5 nằm trong nhóm VideoTruyen. Hết video hoặc bấm BỎ QUA thì video bị xoá; '
                    'không còn video nghĩa là hết đoạn truyện. Đoạn sau màn 20 xong thì hiện màn hình cuối game.')
ev[1]['comment'] = ('BẢNG BIẾN – Biến của scene CotTruyen\n'
                    '• Truyen.KetThuc: chữ ở màn hình cuối game (Chu, ChoiLai), ghi bằng tools/ap_loi_thoai.py\n'
                    '• TongSao, DemMan: cộng sao 20 màn ở màn hình cuối game')

bd = ev[2]
assert bd['conditions'][0]['type']['value'] == 'SceneJustBegins'
bd['actions'] = [a for a in bd['actions'] if not (a['type']['value'] == 'SetNumberVariable' and a['parameters'][0] in ('KhungSo', 'DemChu'))]
bd['actions'] += [
    A('Hide', 'NvDom'), A('Hide', 'NvChap'),
    A('CreateByName', '', 'VideoTruyen', '"Vd_" + PhanTruyen', '0', '0', '""'),
    A('SetZOrder', 'VideoTruyen', '=', '15'),
    A('Video::SetVolume', 'VideoTruyen', '=', 'AmLuongNhac'),
    A('Video::Play', 'VideoTruyen'),
    A('SetMusicChannelVolume', '', '1', '=', '0'),
]
ev.insert(2, CM('Vào cảnh: tạo đúng video của đoạn cần chiếu (đè lên mọi thứ, chỉ dưới nút BỎ QUA), tiếng video to bằng thanh Nhạc nền '
                'trong Cài đặt, rồi cho nhạc nền im đi trong lúc chiếu.'))

nhom_video = ev[4]
assert nhom_video['type'] == 'BuiltinCommonInstructions::Group'
bay = nhom_video['events'][3]
assert bay['actions'][0]['parameters'][0] == 'NvDom', bay
nhom_video['name'] = 'Chiếu video'
nhom_video['events'] = [
    CM('Video chạy hết thì xoá video đi.'),
    E([C('Video::Ended', 'VideoTruyen')], [A('Delete', 'VideoTruyen', '')]),
    CM('Nút BỎ QUA: xoá video luôn (video dừng lại), coi như đã xem hết.'),
    E([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutBoQua', '', 'yes', ''), CON_VIDEO], [NUT, A('Delete', 'VideoTruyen', '')]),
    CM('Không còn video: nhạc nền to lại như trong Cài đặt.'),
    E([HET_VIDEO, C('MusicPlaying', '', '1')], [A('SetMusicChannelVolume', '', '1', '=', 'AmLuongNhac')]),
]

# Bỏ nhóm "Bấm chuột" (bấm sang khung thoại sau), nút BỎ QUA đã nằm trong nhóm Chiếu video
assert ev[5]['type'] == 'BuiltinCommonInstructions::Group' and ev[5]['name'] == 'Bấm chuột'
del ev[5]

het = ev[5]
assert het['name'] == 'Hết đoạn truyện'
for e in het['events']:
    if 'conditions' not in e:
        continue
    dk = e['conditions'][0]
    assert dk['type']['value'] == 'BuiltinCommonInstructions::CompareNumbers' and dk['parameters'][0] == 'KhungSo', dk
    e['conditions'][0] = HET_VIDEO
    e['actions'] = [a for a in e['actions'] if not (a['type']['value'] == 'Hide' and a['parameters'][0] in BO)]
het['events'][4]['comment'] = ('Đoạn sau màn 20 (cảnh kết): Đóm và Chập vui vẻ, hiện chữ hoàn thành và tổng số sao của 20 màn. '
                               'Chưa đủ sao thì nhắc chơi lại để lấy đủ sao. Bấm CHỌN MÀN thì về Bản đồ làng '
                               '(đóng luôn màn 20 đang tạm dừng phía sau).')
het['events'].append(CM('Màn hình cuối game: Đóm và Chập bay lơ lửng. Chập đứng giữa phần bên phải.'))
het['events'].append(bay)

save(d)
print('xong đợt 35: video truyện')
