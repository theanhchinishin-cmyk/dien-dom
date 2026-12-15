# Đợt 28 (15/12): sửa các chỗ giao diện đã rà (_x/anh_ui) và các việc sau lượt chơi thử 2 (_x/choithu2/TONG_HOP.md), bạn đã đồng ý.
#  1. Đèn LED chưa sáng sáng hơn (trước chìm vào nền, nặng nhất màn 16-20); bóng đèn cũng sáng hơn một chút.
#  2. Bản đồ: nhà chưa mở tô tối, không hiện sao; bấm vào thì báo phải thắng màn nào. Đóm chỉ hiện ở trang có màn đang chơi tới.
#  3. Màn 1 bỏ ô xám giữa (dữ liệu: excel_15_level.py). Màn 2 bỏ ô "Dây cong ×0". Màn 5 đổi thứ tự dây trên băng chuyền.
#  4. Màn 12-14: vùng có sơ đồ không còn ô lưới bên dưới, thả đồ vào đó thì Đóm nhắc.
#  5. Dòng điện ngược vào món gắn cố định: bảo xoay pin (pin xoay được) hoặc nối lại dây (pin cố định), không bảo xoay LED nữa.
#  6. Bảng thắng: ★2, ★3 tô riêng theo đúng điều kiện, dưới mỗi sao ghi lý do được / mất.
#  7. Tiêu đề khay ghi luôn luật: "phải dùng hết" hoặc "dây thừa cũng được".
#  8. Gợi ý: bấm lần 1 báo sẽ mất 1 sao, bấm lần 2 (trong 8 giây) mới hiện; câu gợi ý nói cả vì sao.
#  9. Thống nhất "Dây cong" (trước có chỗ ghi "Dây góc"); tên LED trong câu nói viết hoa đúng.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd28_giao_dien.py   rồi   python -I -X utf8 tools/ap_loi_thoai.py
import json, uuid, copy, shutil, sys
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert 'TxtLyDo' not in json.dumps(d), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot28.json')

def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
A = C
def OR(*s): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(s)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def SO(a, op, b): return C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
def NV(n, op, v): return C('NumberVariable', n, op, v)
def SV(n, op, v): return C('StringVariable', n, op, v)
def N(n, v, op='='): return A('SetNumberVariable', n, op, v)
def S(n, v): return A('SetStringVariable', n, '=', v)
def NOI(cau): return A('TextObject::String', 'TxtThoai', '=', cau)
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)
def duyet(evs):
    for e in evs: yield e; yield from duyet(e.get('events', []))
CHOI = [l for l in d['layouts'] if l['name'].startswith('Level') or l['name'] == 'HuongDan']
G = {v['name']: v for v in d['variables']}

# ---------- khai báo biến, object mới ----------
for L in CHOI:
    co = {v['name'] for v in L['variables']}
    for t in ('CoDinhNguoc', 'PinCoDinh', 'ChoGoiY', 'GoiYBuoc'):
        if t not in co: L['variables'].append({'name': t, 'type': 'number', 'value': 0})
    L['variables'].append({'name': 'TenNguoc', 'type': 'string', 'value': ''})
    ob = {o['name']: o for o in L['objects']}
    ld = copy.deepcopy(ob['TxtDoMoi']); ld['name'] = 'TxtLyDo'; ld['characterSize'] = ld['content']['characterSize'] = 15
    ld['textAlignment'] = ld['content']['textAlignment'] = 'center'
    L['objects'].append(ld); L['objectsFolderStructure']['children'].append({'objectName': 'TxtLyDo'})
    for g in L['objectsGroups']:
        if g['name'] in ('NhomBangThangTruot', 'NhomBangThangChu'): g['objects'].append({'name': 'TxtLyDo'})
for c in G['DungCu']['children']:
    ten = next(x['value'] for x in c['children'] if x['name'] == 'Ten')
    c['children'].append({'name': 'TenThuong', 'type': 'string', 'value': ten[0].lower() + ten[1:]})

# ---------- 1. đèn chưa sáng ----------
def sang_hon(evs):
    n = 0
    for e in list(duyet(evs)):
        for k, x in enumerate(list(e.get('events', []))):
            if any(a['type']['value'] == 'ChangeColor' and a['parameters'] == ['LinhKien', '"85;85;85"'] for a in x.get('actions', [])):
                for a in x['actions']:
                    if a['parameters'] == ['LinhKien', '"85;85;85"']: a['parameters'][1] = '"115;115;115"'
                led = copy.deepcopy(x); led['events'] = []
                led['actions'] = [A('ChangeColor', 'LinhKien', '"175;175;190"')]
                led['conditions'].insert(0, C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))
                e['events'].insert(e['events'].index(x) + 1, led); n += 1
    return n
assert sang_hon(ext('Hình và cạnh nối')) == 1 and sang_hon(ext('Tắt đèn khi mạch đổi')) == 1

# ---------- 2. bản đồ ----------
CL = lay('ChonLevel'); HT = next(e for e in CL['events'] if e.get('name') == 'Hiện trang')['events']
i = next(k for k, e in enumerate(HT) if any(a['type']['value'] == 'MettreXY' and a['parameters'][0] == 'DomBay' for a in e.get('actions', [])))
HT[i]['actions'] = [A('Hide', 'DomBay')]
HT[i + 1]['actions'].append(A('Show', 'DomBay', ''))
HT[i - 1]['comment'] = 'Đóm bay bên phải nhà của màn mới nhất; trang đang xem không có nhà đó thì ẩn Đóm.'
j = next(k for k, e in enumerate(HT) if any(a['type']['value'] == 'Opacity' and 'sin(TimeFromStart' in a['parameters'][2] for a in e.get('actions', [])))
HT[j:j] = [GHI('Đợt 28: nhà chưa mở (SoThuTu > màn mới nhất) tô tối và không hiện sao, để phân biệt với nhà chơi được.'),
           EV([C('NumberObjectVariable', 'TxtSoNha', 'SoThuTu', '<=', 'ManMoiNhat')], [A('TextObject::Opacity', 'TxtSoNha', '=', '255')]),
           EV([C('NumberObjectVariable', 'Nha', 'SoThuTu', '>', 'ManMoiNhat')], [A('ChangeColor', 'Nha', '"85;85;115"')]),
           EV([C('NumberObjectVariable', 'TxtSoNha', 'SoThuTu', '>', 'ManMoiNhat')], [A('TextObject::Opacity', 'TxtSoNha', '=', '120')]),
           EV([C('NumberObjectVariable', 'SaoNha', 'SoThuTu', '>', 'ManMoiNhat')], [A('Hide', 'SaoNha')])]
BAM = next(e for e in CL['events'] if e.get('name') == 'Bấm')['events']
next(e for e in HT if any(a['parameters'] == ['Nha', '=', '255'] for a in e.get('actions', [])))['actions'].append(A('ChangeColor', 'Nha', '"255;255;255"'))
khoa = next(e for e in BAM if any(c['parameters'][1:3] == ['SoThuTu', '>'] for c in e.get('conditions', [])))
khoa['actions'] += [A('TextObject::String', 'TxtTieuDe', '=', '"Thắng màn " + ToString(ManMoiNhat) + " để đi tiếp nhé"'), A('ResetTimer', '', '"nhackhoa"')]
BAM.insert(BAM.index(khoa) + 1, EV([C('CompareTimer', '', '"nhackhoa"', '>', '2')], [A('TextObject::String', 'TxtTieuDe', '=', '"Bản đồ làng"'), A('RemoveTimer', '', '"nhackhoa"')]))

# ---------- 3. dữ liệu màn 1, 2, 5 ----------
DL = {c['name']: {x['name']: x for x in c['children']} for c in G['DuLieuLevel']['children']}
DL['L2']['KhayThem']['value'] = ''
def bien(ten, gt):
    if isinstance(gt, dict): return {'name': ten, 'type': 'structure', 'children': [bien(k, v) for k, v in gt.items()]}
    return {'name': ten, 'type': 'string' if isinstance(gt, str) else 'number', 'value': gt}
assert len(DL['L5']['DoBang']['children']) == len(MAN[5]['DoBang'])
DL['L5']['DoBang']['children'] = [bien('', {'Loai': l, 'Huong': h}) for l, h in MAN[5]['DoBang']]
E1 = next(e for e in d['externalLayouts'] if e['name'] == 'L1')
truoc = len(E1['instances'])
E1['instances'] = [x for x in E1['instances'] if not any(v['name'] == 'Loai' and v['value'] == 'o_khoa' for v in x['initialVariables'])]
assert truoc - len(E1['instances']) == 1 and len(E1['instances']) == len(MAN[1]['CoSan'])

# ---------- 4. vùng sơ đồ ----------
DUOI = 'NenSoDo.Y() + NenSoDo.Height() - 20'
tao = next(e for e in ext('Sơ đồ')[0]['events'] if any(a['parameters'][1:2] == ['NenSoDo'] for a in e.get('actions', [])))
tao['events'].append(EV([C('PosX', 'OLuoi', '>=', '600'), C('PosY', 'OLuoi', '<', DUOI)], [A('Hide', 'OLuoi')]))
KE = ext('Kéo thả')[0]['events']
tha = next(e for e in KE if any(a['parameters'][:1] == ['OThaCot'] for a in e.get('actions', [])))
trong = next(e for e in tha['events'] if any(c['parameters'][:2] == ['OThaCot', '>='] for c in e.get('conditions', [])))
trong['events'] += [GHI('Đợt 28: màn có sơ đồ (12-14) không đặt đồ được vào vùng khung sơ đồ (cột 6-7).'),
                    EV([SV('SoDoKieu', '!=', '""'), NV('OThaCot', '>=', '6'), SO('60 + 96 * OThaHang', '<', DUOI)],
                       [N('OChoPhepTha', '0'), NOI('"Chỗ đó có sơ đồ rồi, cậu đặt ở ô khác nhé"')])]

# ---------- 5. dòng điện ngược vào món cố định ----------
bd = ext('Kiểm tra mạch - Bắt đầu')[0]['events'][2]
assert any(a['parameters'][0] == 'CoDen' for a in bd['actions'])
bd['actions'] += [N('CoDinhNguoc', '0'), N('PinCoDinh', '0')]
n = 0
for e in duyet(ext('Kiểm tra mạch - Đi dây chính')):
    if any(a['parameters'][0] == 'NguonCot' for a in e.get('actions', [])): e['actions'].append(N('PinCoDinh', 'LinhKien.CoDinh')); n += 1
    for bien_, ten in (('LedNguoc', '"đèn LED"'), ('DiotNguoc', '"điốt"')):
        if any(a['parameters'] == [bien_, '=', '1'] for a in e.get('actions', [])):
            e.setdefault('events', []).append(EV([C('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1')], [N('CoDinhNguoc', '1'), S('TenNguoc', ten)])); n += 1
assert n == 4, n
kin = ext('Kiểm tra mạch - Kết luận')[0]['events'][1]['events'][0]['events'][6]['events']
i = next(k for k, e in enumerate(kin) if any(c['parameters'] == ['DiotNguoc', '=', '1'] for c in e.get('conditions', [])))
kin[i:i] = [GHI('Đợt 28: dòng điện đi ngược vào LED / điốt gắn cố định (không xoay được) thì lỗi nằm ở pin hoặc đường dây: NGUOC_PIN (pin xoay được, nháy ô pin) hoặc NGUOC_DAY (pin cố định).'),
            EV([SV('KetQua', '=', '""'), NV('CoDinhNguoc', '=', '1'), NV('PinCoDinh', '=', '0')], [S('KetQua', '"NGUOC_PIN"'), N('OLoiCot', 'NguonCot'), N('OLoiHang', 'NguonHang')]),
            EV([SV('KetQua', '=', '""'), NV('CoDinhNguoc', '=', '1')], [S('KetQua', '"NGUOC_DAY"')])]
TB = ext('Đóm thông báo')[0]['events'][1]['events']
mau = next(e for e in TB if any(c['parameters'] == ['KetQua', '=', '"DIOT_NGUOC"'] for c in e.get('conditions', [])))
for ma, cau in (('NGUOC_DAY', '"Dòng điện đang vào ngược " + TenNguoc + ", cậu nối lại đường dây nhé"'), ('NGUOC_PIN', '"Dòng điện đang vào ngược " + TenNguoc + ", cậu xoay pin lại nhé"')):
    e = copy.deepcopy(mau); e['conditions'][1]['parameters'][2] = '"%s"' % ma; e['actions'][0]['parameters'][2] = cau; TB.insert(TB.index(mau) + 1, e)
ngac = [c for e in duyet(TB) if any(a['parameters'] == ['Dom', '"ngac"'] for a in e.get('actions', [])) for c in e['conditions'] if c.get('subInstructions')]
assert len(ngac) == 1
ngac[0]['subInstructions'] += [SV('KetQua', '=', '"NGUOC_PIN"'), SV('KetQua', '=', '"NGUOC_DAY"')]

# ---------- 6. bảng thắng: sao đúng điều kiện + lý do ----------
TM = ext('Thắng màn')[0]['events'][1]['events']
sao = [e for e in TM if any(a['type']['value'] == 'Create' and a['parameters'][1] == 'SaoThang' for a in e.get('actions', []))]
assert len(sao) == 5
k = TM.index(sao[0])
for e in sao: TM.remove(e)
def ngoi(x, hinh, ly_do, mau): return [
    A('Create', '', 'SaoThang', str(x - 36), '214', ''), A('SetZOrder', 'SaoThang', '=', '202'), A('SetAnimationName', 'SaoThang', '"%s"' % hinh),
    A('Create', '', 'TxtLyDo', str(x - 62), '288', ''), A('SetZOrder', 'TxtLyDo', '=', '202'), A('TextObject::SetWrapping', 'TxtLyDo', 'yes'),
    A('TextObject::WrappingWidth', 'TxtLyDo', '=', '124'), A('TextObject::String', 'TxtLyDo', '=', ly_do), A('TextObject::ChangeColor', 'TxtLyDo', '"%s"' % mau)]
DUOC, MAT = '255;226;140', '165;165;200'
TM[k:k] = [GHI('Đợt 28: ba sao tính riêng và tô riêng; dưới mỗi sao ghi vì sao được (chữ vàng, sao sáng) hoặc mất (chữ xám, sao tối).'),
           EV([], ngoi(520, 'sang', '"Qua màn"', DUOC)),
           EV([SO('ThoiGianChoi', '<=', 'ThoiGianMuc')], ngoi(640, 'sang', '"Trong " + ToString(ThoiGianMuc) + " giây"', DUOC)),
           EV([SO('ThoiGianChoi', '>', 'ThoiGianMuc')], ngoi(640, 'tat', '"Quá " + ToString(ThoiGianMuc) + " giây"', MAT)),
           EV([NV('SoGoiYDaDung', '=', '0')], ngoi(760, 'sang', '"Không gợi ý"', DUOC)),
           EV([NV('SoGoiYDaDung', '>', '0')], ngoi(760, 'tat', '"Đã dùng gợi ý"', MAT))]
Y = {'TxtThang': ('184', '174'), 'TxtSoTay': ('308', '314'), 'IconDoMoi': ('388', '392'), 'TxtDoMoi': ('406', '410')}; n = 0
for e in duyet(TM):
    for a in e.get('actions', []):
        if a['type']['value'] == 'Create' and a['parameters'][1] in Y:
            cu, moi = Y[a['parameters'][1]]; assert a['parameters'][3] == cu, a; a['parameters'][3] = moi; n += 1
assert n == 4, n
n = 0
for e in duyet(ext('Chuyển động giao diện')):
    for a in e.get('actions', []):
        if a['parameters'][:2] == ['SaoThang', 'ThuTu']: assert a['parameters'][3] == 'round((SaoThang.X() - 530) / 84)'; a['parameters'][3] = 'round((SaoThang.X() - 484) / 120)'; n += 1
assert n == 1

# ---------- 7. tiêu đề khay ghi luật ----------
KT = ext('Khởi tạo')[0]['events'][1]['events']
i = next(k for k, e in enumerate(KT) if any(a['parameters'][:1] == ['TxtTieuDeKhay'] for a in e.get('actions', [])))
KT[i + 1:i + 1] = [GHI('Đợt 28: tiêu đề khay ghi luôn luật dùng đồ của màn (DungHet). Màn 3 khay trống nên không ghi.'),
                   EV([SV('DungHet', '=', '"tat_ca"'), NV('LevelHienTai', '!=', '3')], [A('TextObject::String', 'TxtTieuDeKhay', '=', '"Khay đồ (phải dùng hết)"')]),
                   EV([SV('DungHet', '=', '"linh_kien"'), NV('BangChuyen', '=', '0')], [A('TextObject::String', 'TxtTieuDeKhay', '=', '"Khay đồ (dây thừa cũng được)"')]),
                   EV([SV('DungHet', '=', '"linh_kien"'), NV('BangChuyen', '=', '1')], [A('TextObject::String', 'TxtTieuDeKhay', '=', '"Băng chuyền (dây thừa cũng được)"')])]

# ---------- 8. gợi ý ----------
NB = next(e for e in ext('Nút bấm')[0]['events'] if any(c['parameters'][:1] == ['NutGoiY'] for c in e.get('conditions', [])))['events']
gy = next(e for e in NB if any(x['type'].endswith('JsCode') for x in e.get('events', [])))['events']
js = gy[0]; code = js['inlineCode']
a0 = code.index("let kq = null;"); a1 = code.index("sv.get('GoiYTimThay')")
code = code[:a0] + r"""// Mỗi gợi ý nói cả vì sao, không chỉ nói đáp án.
const kh = lv >= 12, khongXoay = sv.get('KhongXoay').getAsString() !== '';
const viSao = { day_goc: 'mạch rẽ hướng ở ô này nên cần dây cong', day_thang: 'mạch đi thẳng qua ô này nên cần dây thẳng', pin: 'mạch phải có nguồn điện, ô này cần pin',
  den: 'ô này cần bóng đèn', congtac: 'ô này cần công tắc để ' + (kh ? 'đóng, mở mạch' : 'bật, tắt đèn'), diot: 'ô này cần điốt để dòng điện đi một chiều', led: 'ô này cần đèn LED, dòng điện vào đầu +' };
const xoay = { pin: 'dòng điện ra từ cực +, cậu xoay pin lại cho đúng chiều nhé', led: 'dòng điện phải vào đầu + của đèn LED, cậu xoay lại nhé', diot: 'điốt đang ngược chiều dòng điện, cậu xoay lại nhé' };
let kq = null;
for (let h = 0; h < 5 && !kq; h++) for (let c = 0; c < 8 && !kq; c++) {
  const a = ans[c + ',' + h], p = bd[c + ',' + h];
  if (p && p.l === 'o_khoa') continue;
  if (!a && !p) continue;
  if (a && !p) kq = { c, h, cau: 'Gợi ý: ' + (viSao[a.l] || 'ô này cần ' + ten(a.l)), anh: hinh(a) };
  else if (!a) kq = { c, h, cau: 'Gợi ý: món này nằm ngoài vòng mạch, cậu dùng kìm gỡ ra nhé', anh: '' };
  else if (goc(p.l) !== a.l) kq = { c, h, cau: 'Gợi ý: món ở đây chưa đúng, ' + (viSao[a.l] || 'ô này cần ' + ten(a.l)), anh: hinh(a) };
  else if ((hai[a.l] ? p.h % 2 : p.h) !== (hai[a.l] ? a.h % 2 : a.h)) kq = { c, h, anh: hinh(a), cau: 'Gợi ý: ' + (khongXoay ? 'dây này sai hướng, cậu gỡ ra lấy dây khác nhé' : xoay[a.l] || 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé') };
  else if (a.l === 'congtac' && p.bat === 0) kq = { c, h, cau: kh ? 'Gợi ý: công tắc đang mở thì mạch còn hở, cậu bấm để đóng nhé' : 'Gợi ý: công tắc chưa bật thì mạch còn hở, cậu bấm để bật nhé', anh: '' };
}
""" + code[a1:]
code = code.replace(".getChild('Ten').getAsString().toLowerCase()", ".getChild('TenThuong').getAsString()")
js['inlineCode'] = code
hien = next(e for e in gy if any(c['parameters'][:3] == ['GoiYTimThay', '=', '1'] for c in e.get('conditions', [])))
hien['conditions'].append(NV('GoiYBuoc', '=', '1'))
gy.insert(0, EV([], [N('GoiYBuoc', 'ChoGoiY')]))
gy.append(EV([NV('GoiYTimThay', '=', '1'), NV('GoiYBuoc', '=', '0')], [N('ChoGoiY', '1'), A('ResetTimer', '', '"hoigoiy"'), NOI('"Xem gợi ý sẽ mất 1 sao, cậu bấm lần nữa để xem nhé"'), A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '100', '1')]))
NB[0]['comment'] += ' Đợt 28: bấm lần 1 Đóm báo sẽ mất 1 sao (ChoGoiY = 1), bấm lần 2 trong 8 giây mới hiện gợi ý; câu gợi ý nói cả vì sao.'
ext('Đồng hồ').append(EV([NV('ChoGoiY', '=', '1'), C('CompareTimer', '', '"hoigoiy"', '>', '8')], [N('ChoGoiY', '0')]))

# ---------- 9. tên gọi ----------
n = 0
for x in d['externalEvents']:
    for e in duyet(x['events']):
        for a in e.get('actions', []):
            for q, p in enumerate(a['parameters']):
                if p == '"Dây góc"': a['parameters'][q] = '"Dây cong"'; n += 1
                if 'ToLowerCase(TenConLai)' in p: a['parameters'][q] = p.replace('ToLowerCase(TenConLai)', 'TenConLai'); n += 1
                if a['parameters'][:1] == ['TenConLai'] and p.endswith('].Ten'): a['parameters'][q] = p + 'Thuong'; n += 1
assert n == 9, n
# màn 1, 2 chưa có kìm: kéo món đã lắp về khay thì không nhắc dùng kìm
nhac = [e for e in duyet(KE) if any(a['parameters'] == ['TxtThoai', '=', '"Muốn gỡ thì cậu dùng kìm nhé"'] for a in e.get('actions', []))]
assert len(nhac) == 1
nhac[0]['events'].append(EV([NV('CoKim', '=', '0')], [NOI('"Cậu kéo món này sang ô đúng nhé, chưa cần trả về khay"')]))
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 28')
