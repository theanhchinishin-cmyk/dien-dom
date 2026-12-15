# Giai đoạn 2 - phần dữ liệu: đối tượng mới, biến scene/object, scene Level6..15, external layout L6..L15 (+ _Dung/_Sai/_GoiY), DuLieuLevel, màn chọn level.
# Đọc _x/Dom.gd2-engine.json, ghi Đóm.json.
import json, copy, sys
sys.path.insert(0, 'tools')
from gd2_common import *
from gd2_levels import LEVELS, TEXT

p = json.load(open('_x/Dom.gd2-engine.json', encoding='utf8'))
LAY = {l['name']: l for l in p['layouts']}
EXT = {e['name']: e for e in p['externalLayouts']}
res = p['resources']['resources']
have = {r['name'] for r in res}


def addres(f, kind='image'):
    if f not in have:
        r = {'file': f, 'kind': kind, 'metadata': '', 'name': f, 'userAdded': True}
        if kind == 'image':
            r.update(smoothed=True, alwaysLoaded=False)
        res.append(r)
        have.add(f)
    return f


# ======================================================== đối tượng và biến mới trong Level1 (rồi nhân bản sang Level6..15)
L1 = LAY['Level1']
objs = {o['name']: o for o in L1['objects']}
manh = objs['Manh']
have_an = {a['name'] for a in manh['animations']}
base_anim = copy.deepcopy(manh['animations'][0])


def add_anim(name, img):
    if name in have_an:
        return
    a = copy.deepcopy(base_anim)
    a['name'] = name
    a['directions'][0]['sprites'][0]['image'] = addres(img)
    manh['animations'].append(a)
    have_an.add(name)


for base in ['nguon_kh', 'ampe', 'ampe_kh', 'von', 'von_kh', 're_nhanh']:
    for h in range(4):
        add_anim(f'{base}_{h}', f'assets/manh/{base}_{h}.png')
add_anim('den_kh_0', 'assets/manh/den_kh_0.png'); add_anim('den_kh_1', 'assets/manh/den_kh_1.png')
for h in (0, 1):
    add_anim(f'congtac_kh_{h}_bat', f'assets/manh/congtac_kh_{h}_bat.png')
    add_anim(f'congtac_kh_{h}_tat', f'assets/manh/congtac_kh_{h}_tat.png')
add_anim('o_khoa', 'assets/manh/o_khoa.png')
# LED mới: bóng đèn có hai dây ra hai cạnh trái-phải; đầu + trùng CucCong (led_0: + bên trái, led_1: + bên phải)
# (assets/manh/led_0 = Bongden_duongam_tren, led_1 = Bongden_amduong_tren đã thay ở Giai đoạn 1)

mvars = {v['name'] for v in manh['variables']}
for n, v in [('CanhNhanh', ''), ('KH', 0), ('BienKH', 0)]:
    if n not in mvars:
        manh['variables'].append(svar(n, v))
# behavior Tween cho Manh và HopPin
for o in (manh, objs['HopPin']):
    if not any(b['type'] == 'Tween::TweenBehavior' for b in o['behaviors']):
        o['behaviors'].append({'name': 'Tween', 'type': 'Tween::TweenBehavior'})
hp = objs['HopPin']
if not any(a['name'] == 'kh' for a in hp['animations']):
    a = copy.deepcopy(hp['animations'][0]); a['name'] = 'kh'
    a['directions'][0]['sprites'][0]['image'] = addres('assets/manh/hoppin_kh.png')
    hp['animations'].append(a)
if 'BienKH' not in {v['name'] for v in hp.get('variables', [])}:
    hp.setdefault('variables', []).append(svar('BienKH', 0))
# khay: thêm animation cho ô khay mới (icon)
ko = objs['KhayO']
have_k = {a['name'] for a in ko['animations']}
for n in ['nguon_kh', 'den', 'den_kh', 'congtac_kh', 'ampe', 'ampe_kh', 'von', 'von_kh']:
    if n not in have_k:
        a = copy.deepcopy(ko['animations'][0]); a['name'] = n
        a['directions'][0]['sprites'][0]['image'] = addres(f'assets/icon/{n}.png')
        ko['animations'].append(a)
# TxtSoDo: chữ số đo, font cũ, màu vàng
if 'TxtSoDo' not in objs:
    t = copy.deepcopy(objs['TxtKhay'])
    t['name'] = 'TxtSoDo'
    t['variables'] = []
    t['characterSize'] = 17
    t['color'] = {'r': 245, 'g': 184, 'b': 51}
    t['content']['characterSize'] = 17
    t['content']['color'] = '245;184;51'
    t['textAlignment'] = 'center'; t['content']['textAlignment'] = 'center'
    L1['objects'].append(t)
# biến scene mới
sv = {v['name'] for v in L1['variables']}
for n, v in [('CoYeuCau', 0), ('ChiONetDut', 1), ('GoiYVien', 0), ('CanAmpe', 0), ('CanVon', 0), ('CanCongTac', 0), ('SoSai', 0), ('LanSai', 0),
             ('KhiDat', ''), ('KhiThang', ''), ('LoiKH', ''), ('NguonX', 0), ('NguonY', 0), ('VonChinh', 0), ('CoAmpe', 0), ('CoVon', 0),
             ('AmpeNguoc', 0), ('VonNguoc', 0), ('NhanhHo', 0), ('NhanhE5', 0), ('NhanhE3', 0), ('NSoRe', 0), ('NhX0', 0), ('NhY0', 0),
             ('NhX1', 0), ('NhY1', 0), ('NhC0', ''), ('NhC1', ''), ('TT2', '')]:
    if n not in sv:
        L1['variables'].append(svar(n, v))
        sv.add(n)

# ======================================================== nhân bản Level6..Level15 từ Level1 (đã có đủ biến, đối tượng, nhóm)
vid = {n: LAY[f'Level{n}'].get('events') for n in range(1, 6)}
for n in range(2, 6):  # đồng bộ biến/đối tượng mới sang Level2..5
    L = LAY[f'Level{n}']
    L['objects'] = copy.deepcopy(L1['objects'])
    L['variables'] = copy.deepcopy(L1['variables'])
    L['objectsGroups'] = copy.deepcopy(L1['objectsGroups'])
    L['objectsFolderStructure'] = copy.deepcopy(L1['objectsFolderStructure'])
    # giữ video riêng của từng scene
    bg = [o for o in LAY[f'Level{n}']['objects'] if o['name'] == 'Background'][0]

videos = {1: 'nen_dong_bau_troi3.mp4', 2: 'nen_dong_bau_troi4.mp4', 3: 'nen_dong_bau_troi5.mp4', 4: 'nen_dong_bau_troi.mp4', 5: 'nen_dong_bau_troi.mp4'}
for n in range(1, 6):
    bg = [o for o in LAY[f'Level{n}']['objects'] if o['name'] == 'Background'][0]
    bg['content']['videoResource'] = videos[n]

VID = ['nen_dong_bau_troi.mp4', 'nen_dong_bau_troi2.mp4', 'nen_dong_bau_troi3.mp4', 'nen_dong_bau_troi4.mp4', 'nen_dong_bau_troi5.mp4']
for n in range(6, 16):
    L = copy.deepcopy(LAY['Level5'])
    L['name'] = f'Level{n}'
    L['mangledName'] = f'Level{n}'
    L['title'] = ''
    L['objects'] = copy.deepcopy(L1['objects'])
    L['variables'] = copy.deepcopy(L1['variables'])
    L['objectsGroups'] = copy.deepcopy(L1['objectsGroups'])
    L['objectsFolderStructure'] = copy.deepcopy(L1['objectsFolderStructure'])
    for o in L['objects']:
        if o['name'] == 'Background':
            o['content']['videoResource'] = VID[(n - 1) % 5]
    for i in L['instances']:
        i['persistentUuid'] = uid()
    s = json.dumps(L['events'], ensure_ascii=False).replace('"LevelHienTai", "=", "5"', f'"LevelHienTai", "=", "{n}"').replace('Màn 5', f'Màn {n}').replace('màn 5', f'màn {n}')
    L['events'] = json.loads(s)
    if f'Level{n}' not in LAY:
        p['layouts'].append(L)
    else:
        p['layouts'][p['layouts'].index(LAY[f'Level{n}'])] = L
    LAY[f'Level{n}'] = L
# đưa scene SoTay xuống cuối cho đẹp thứ tự
so = [l for l in p['layouts'] if l['name'] == 'SoTay'][0]
p['layouts'].remove(so); p['layouts'].append(so)


# ======================================================== external layout
def mk_inst(m, z=5):
    iv = [svar('Loai', m['loai']), svar('Huong', m['huong']), svar('Khoa', m['khoa'])]
    if 'bat' in m:
        iv.append(svar('Bat', m['bat']))
    if m.get('canh'):
        iv.append(svar('CanhNhanh', m['canh']))
    i = inst('Manh', 40 + 96 * m['c'], 60 + 96 * m['r'], z)
    i['initialVariables'] = iv
    return i


def make_ext(name, manhs, extra=None):
    e = {'associatedLayout': 'Level5', 'name': name, 'instances': [], 'editionSettings': copy.deepcopy(EXT['L5']['editionSettings'])}
    if extra:
        e['instances'] += extra
    e['instances'] += [mk_inst(m) for m in manhs]
    p['externalLayouts'] = [x for x in p['externalLayouts'] if x['name'] != name] + [e]
    return e


def ocanlap(c, r):
    i = inst('OCanLap', 40 + 96 * c, 60 + 96 * r, -3)
    return i


def vien(c, r):
    return inst('VienGoiY', 40 + 96 * c, 60 + 96 * r, 50)


for n, lv in LEVELS.items():
    ns = f'L{n}'
    khoa = [dict(m, khoa=1) for m in lv['khoa']]
    extra = []
    if lv.get('cohop'):
        extra.append(inst('HopPin', 40 + 96, 60 + 96, -2))
    for (c, r) in lv.get('o_khoa', []):
        khoa.append(dict(c=c, r=r, loai='o_khoa', huong=0, khoa=1))
    if 'ban' in lv:
        # L10: mạch hỏng dựng sẵn; mọi mảnh trừ nguồn và đèn gỡ/xoay được
        khoa = khoa + [dict(m, khoa=0) for m in lv['ban']]
    if lv.get('cohop'):
        # L6: hộp pin đủ ba viên pin ở (1,1)-(1,3), pin ngang, khóa
        pins = [dict(c=1, r=1, loai='pin', huong=1, khoa=1), dict(c=1, r=2, loai='pin', huong=3, khoa=1), dict(c=1, r=3, loai='pin', huong=1, khoa=1)]
        khoa = pins + khoa
    only = lv.get('only')
    cells = [ocanlap(c, r) for (c, r) in lv.get('only', [])]
    make_ext(ns, khoa, extra + cells)
    # lời giải đúng (F2): chỉ phần cần thêm/đổi
    dung = [dict(m) for m in lv['dung']]
    make_ext(f'{ns}_Dung', dung)
    # viền gợi ý mức 3
    if lv.get('goiy_o'):
        e = {'associatedLayout': 'Level5', 'name': f'{ns}_GoiY', 'instances': [vien(c, r) for (c, r) in lv['goiy_o']],
             'editionSettings': copy.deepcopy(EXT['L5']['editionSettings'])}
        p['externalLayouts'] = [x for x in p['externalLayouts'] if x['name'] != f'{ns}_GoiY'] + [e]

# --- bẫy F3 (mỗi layout cho ra đúng mã lỗi đã ghi)
G = {}
# L10: F3 là mạch hỏng trước khi sửa (layout 'ban' đã được vào lúc bắt đầu), cho F3 = lắp lại đúng mạch hỏng -> mã E2 (thước nhựa)
G[10] = [dict(m) for m in LEVELS[10]['ban']]
# L11: dây thẳng thay ampe kế -> CAN_AMPE; ngược chốt -> E9
G[11] = [[M for M in [dict(c=6, r=2, loai='day_thang', huong=1, khoa=0)]], [dict(c=6, r=2, loai='ampe', huong=0, khoa=0)]]
G[13] = [[dict(c=5, r=3, loai='von', huong=3, khoa=0)],                        # E7: vôn kế ở mạch chính
         [dict(c=5, r=3, loai='day_thang', huong=0, khoa=0), dict(c=2, r=0, loai='day_goc', huong=0, khoa=0), dict(c=3, r=0, loai='day_thang', huong=0, khoa=0),
          dict(c=4, r=0, loai='day_thang', huong=0, khoa=0), dict(c=5, r=0, loai='day_thang', huong=0, khoa=0), dict(c=6, r=0, loai='day_goc', huong=1, khoa=0)],  # E3
         [dict(c=5, r=3, loai='day_thang', huong=0, khoa=0), dict(c=2, r=0, loai='day_goc', huong=0, khoa=0), dict(c=3, r=0, loai='von', huong=1, khoa=0),
          dict(c=4, r=0, loai='day_thang', huong=0, khoa=0), dict(c=5, r=0, loai='day_thang', huong=0, khoa=0), dict(c=6, r=0, loai='day_goc', huong=1, khoa=0)]]  # E9
G[14] = [[dict(c=2, r=0, loai='day_thang', huong=0, khoa=0), dict(c=3, r=0, loai='day_thang', huong=0, khoa=0), dict(c=7, r=3, loai='day_goc', huong=2, khoa=0),
          dict(c=7, r=2, loai='von', huong=0, khoa=0), dict(c=7, r=1, loai='day_goc', huong=1, khoa=0)]]  # vôn kế ngược -> E9
G[15] = [[dict(c=2, r=1, loai='day_thang', huong=0, khoa=0), dict(c=3, r=1, loai='day_thang', huong=0, khoa=0), dict(c=6, r=2, loai='congtac_kh', huong=1, khoa=0, bat=1),
          dict(c=5, r=3, loai='day_thang', huong=0, khoa=0), dict(c=4, r=3, loai='day_thang', huong=0, khoa=0), dict(c=3, r=3, loai='day_thang', huong=0, khoa=0),
          dict(c=2, r=3, loai='day_thang', huong=0, khoa=0), dict(c=4, r=0, loai='day_goc', huong=0, khoa=0), dict(c=5, r=0, loai='ampe_kh', huong=3, khoa=0),
          dict(c=6, r=0, loai='day_goc', huong=1, khoa=0)],                                                                   # E5: ampe kế ở nhánh
         [dict(c=2, r=1, loai='day_thang', huong=0, khoa=0), dict(c=3, r=1, loai='von_kh', huong=3, khoa=0), dict(c=6, r=2, loai='congtac_kh', huong=1, khoa=0, bat=1),
          dict(c=5, r=3, loai='day_thang', huong=0, khoa=0), dict(c=4, r=3, loai='day_thang', huong=0, khoa=0), dict(c=3, r=3, loai='day_thang', huong=0, khoa=0),
          dict(c=2, r=3, loai='day_thang', huong=0, khoa=0), dict(c=4, r=0, loai='day_goc', huong=0, khoa=0), dict(c=5, r=0, loai='day_thang', huong=0, khoa=0),
          dict(c=6, r=0, loai='day_goc', huong=1, khoa=0)],                                                                   # E7: vôn kế ở mạch chính
         [dict(c=2, r=1, loai='day_thang', huong=0, khoa=0), dict(c=3, r=1, loai='day_thang', huong=0, khoa=0), dict(c=6, r=2, loai='congtac_kh', huong=1, khoa=0, bat=1),
          dict(c=5, r=3, loai='ampe_kh', huong=3, khoa=0), dict(c=4, r=3, loai='day_thang', huong=0, khoa=0), dict(c=3, r=3, loai='day_thang', huong=0, khoa=0),
          dict(c=2, r=3, loai='day_thang', huong=0, khoa=0), dict(c=4, r=0, loai='day_goc', huong=0, khoa=0), dict(c=5, r=0, loai='von_kh', huong=3, khoa=0),
          dict(c=6, r=0, loai='day_goc', huong=1, khoa=0)]]                                                                   # E9: ampe hàng 3, + bên trái... đặt + phải: xem ghi chú
for n, lst in G.items():
    if n == 10:
        make_ext('L10_Sai1', lst)
        continue
    for k, layer in enumerate(lst, 1):
        make_ext(f'L{n}_Sai{k}', layer)
    LEVELS[n]['so_sai'] = len(lst)

# L4 giữ layout bẫy cũ nhưng đặt lại tên theo quy ước mới (L4_Sai1) để phím F3 dùng chung cho mọi level
if 'L4_Sai' in EXT and not any(x['name'] == 'L4_Sai1' for x in p['externalLayouts']):
    c = copy.deepcopy(EXT['L4_Sai']); c['name'] = 'L4_Sai1'
    p['externalLayouts'].append(c)

# ======================================================== DuLieuLevel
dl = [v for v in p['variables'] if v['name'] == 'DuLieuLevel'][0]
sao = [v for v in p['variables'] if v['name'] == 'Sao'][0]
for i in range(1, 6):
    L = [c for c in dl['children'] if c['name'] == f'L{i}'][0]
    have_c = {c['name'] for c in L['children']}
    K = [c for c in L['children'] if c['name'] == 'Khay'][0]
    kh = {c['name'] for c in K['children']}
    for k in ['nguon_kh', 'den', 'den_kh', 'congtac_kh', 'ampe', 'ampe_kh', 'von', 'von_kh']:
        if k not in kh:
            K['children'].append(svar(k, 0))
    defaults = dict(CoYeuCau=1 if i == 5 else 0, ChiONetDut=1 if i <= 3 else 0, GoiYVien=1 if i >= 4 else 0, CanAmpe=0, CanVon=0, CanCongTac=0, SoSai=1 if i == 4 else 0,
                    KhiDat='', KhiThang='', LoiKH='', YcTat='Sáng quá, tớ chói mắt. Cậu tắt đèn giúp tớ nhé!', YcBat='Giờ bật lại để tớ đọc sách nào.',
                    YcXong='Tuyệt! Giờ tớ tự bật tắt đèn được rồi!')
    for k, v in defaults.items():
        if k not in have_c:
            L['children'].append(svar(k, v))
KH_INFO = {6: ('hoppin', 'Hộp pin đổi thành kí hiệu nguồn: hai vạch song song, vạch dài là cực +.'),
           7: ('den', 'Bóng đèn đổi thành vòng tròn có dấu chéo. Trên bản vẽ, đèn là kí hiệu này.'),
           8: ('congtac', 'Công tắc đổi thành thanh gạch. Mở thì hở ra, đóng thì nằm sát.'),
           12: ('ampe', 'Ampe kế đổi thành vòng tròn có chữ A.'),
           14: ('von', 'Vôn kế đổi thành vòng tròn có chữ V.')}
for n, lv in LEVELS.items():
    t = TEXT[n]
    khay = {k: 0 for k in ['caosu', 'congtac', 'day_goc', 'day_thang', 'dienthoai', 'dinh', 'pin', 'thia', 'thuoc', 'nguon_kh', 'den', 'den_kh', 'congtac_kh', 'ampe', 'ampe_kh', 'von', 'von_kh']}
    khay.update(lv['khay'])
    d = dict(BaiHoc=t['BaiHoc'], CoHop=lv.get('cohop', 0), GoiY1=t['GoiY1'], GoiY2=t['GoiY2'], GoiY3=t['GoiY3'], Khay=khay, MoDau=t['MoDau'],
             NhiemVu=t['NhiemVu'], SoTayNoiDung=t['SoTayNoiDung'], SoTayTieuDe=t['SoTayTieuDe'], Ten=t['Ten'],
             CoYeuCau=1 if lv.get('yeu_cau_bat_tat') else 0, ChiONetDut=1 if (lv.get('only') or n in ()) else 0,
             GoiYVien=1 if lv.get('goiy_o') and n in (9, 12, 15) else (1 if n >= 4 and n <= 5 else 0),
             CanAmpe=1 if (lv.get('can_ampe') or n in (11, 12)) else 0, CanVon=1 if (lv.get('can_von') or n in (13, 14)) else 0,
             CanCongTac=1 if lv.get('can_congtac') else 0, SoSai=lv.get('so_sai', 0),
             KhiDat='', KhiThang='', LoiKH='',
             YcTat='Tắt đèn giúp tớ để xem kí hiệu công tắc mở trông thế nào.' if n == 8 else ('Tắt công tắc xem hai đồng hồ chỉ bao nhiêu nhé.' if n == 15 else ''),
             YcBat='Giờ bật lại nào.' if n == 8 else ('Bật lại nào!' if n == 15 else ''),
             YcXong='Tuyệt! Mạch chạy rồi!' if n in (8, 15) else '')
    if n in KH_INFO:
        d['KhiThang'] = KH_INFO[n][0]
        d['LoiKH'] = KH_INFO[n][1]
    if n == 7:
        d['KhiDat'] = 'den'; d['KhiThang'] = ''
    if n == 8:
        d['KhiDat'] = 'congtac'; d['KhiThang'] = ''
    dl['children'] = [c for c in dl['children'] if c['name'] != f'L{n}'] + [struct(f'L{n}', d)]
    if not any(c['name'] == f'L{n}' for c in sao['children']):
        sao['children'].append(svar(f'L{n}', 0))
# bổ sung vào L1..L5 các trường mới nếu thiếu
json.dump(p, open(DST, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('build ok', len(p['layouts']), len(p['externalLayouts']))
