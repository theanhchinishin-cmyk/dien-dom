# Đợt 37 (20/12): bớt các cách lắp lạ ("nhiều ending") mà người dùng tự chơi thử ra lỗi. Người dùng duyệt:
#   1. Mọi ô ngoài khung mạch trong file Excel (3×3 ở màn 1-5, 5×4 ở màn 6-12, 5×5 ở màn 13-15) thành ô cấm (dấu X).
#      Trong khung giữ nguyên như Excel. Màn 16-20 dùng cả bảng 8×5 nên không đổi.
#   2. Pin chỉ cần có trong mạch, không bắt đặt đúng ô: bỏ luật màn 12 so linh kiện với sơ đồ (DungCho, mã SAI_SO_DO).
#   3. Mạch sáng nhưng trên vòng mạch ít linh kiện hơn đáp án (vd màn 10 lắp 1 điốt, chỗ còn lại lắp dây) thì Đóm nói rõ:
#      mã mới THIEU, "Màn này cần 2 điốt trên vòng mạch, mới có 1, cậu lắp thêm nhé" (hai chữ cuối nối bằng dấu cách không ngắt dòng).
#      Số linh kiện cần (DuLieuLevel.L<n>.Can) do tools/excel_15_level.py đếm trên vòng mạch của đáp án.
# Dữ liệu lấy từ tools/noidung/man_moi.py (chạy tools/excel_15_level.py trước). Sao lưu: _x/sao_luu/Dom.before-dot37.json.
# Đóng GDevelop trước khi chạy. Chạy: python -I -X utf8 tools/da_chay/dot37_vay_khung.py && python -I -X utf8 tools/ap_loi_thoai.py
import copy, json, shutil, sys, uuid
NB = '\u00a0'   # dấu cách không ngắt dòng
sys.path.insert(0, 'tools/noidung'); from man_moi import MAN

F = 'Đóm.json'
d = json.load(open(F, encoding='utf8'))
shutil.copyfile(F, '_x/sao_luu/Dom.before-dot37.json')


def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def con(st, ten): return next(c for c in st['children'] if c['name'] == ten)
def bien(i, ten): return next((v['value'] for v in i.get('initialVariables', []) if v['name'] == ten), None)
def cmt(s): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': s, 'comment2': ''}
def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def E(dk, hd, con_=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': dk, 'actions': hd, 'events': list(con_)}


# --- 1. ô cấm ngoài khung: thêm vật o_khoa vào External Layout L<n> ---
mau = next(i for e in d['externalLayouts'] if e['name'] == 'L10' for i in e['instances'] if bien(i, 'Loai') == 'o_khoa')
tong = 0
for n, m in MAN.items():
    lay = next(e for e in d['externalLayouts'] if e['name'] == 'L%d' % n)
    co = {(round((i['x'] - 40) / 96), round((i['y'] - 60) / 96)) for i in lay['instances'] if i['name'] == 'LinhKien'}
    them = [(v[1], v[2]) for v in m['CoSan'] if v[0] == 'o_khoa' and (v[1], v[2]) not in co]
    for c, h in them:
        i = copy.deepcopy(mau); i['x'], i['y'], i['persistentUuid'] = 40 + 96 * c, 60 + 96 * h, str(uuid.uuid4())
        lay['instances'].append(i)
    so_khoa = sum(1 for i in lay['instances'] if bien(i, 'Loai') == 'o_khoa')
    assert so_khoa == sum(1 for v in m['CoSan'] if v[0] == 'o_khoa'), (n, so_khoa)
    tong += len(them)
print('1. thêm %d ô cấm ngoài khung (màn 1-15)' % tong)

# --- 2 và 3: dữ liệu màn: bỏ DungCho, thêm Can ---
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
LOAI = [c['value'] for c in next(v for v in d['variables'] if v['name'] == 'ThuTuKhay')['children']]
for st in DL['children']:
    st['children'] = [c for c in st['children'] if c['name'] not in ('DungCho', 'Can')]
    n = int(st['name'][1:])
    can = MAN[n]['Can'] if n in MAN else {}
    st['children'].append({'name': 'Can', 'type': 'structure', 'children': [{'name': l, 'type': 'number', 'value': can.get(l, 0)} for l in LOAI]})
print('2. bỏ DungCho; 3. thêm DuLieuLevel.L<n>.Can')

# --- Kiểm tra mạch - Kết luận ---
K = ext('Kiểm tra mạch - Kết luận')
kin = K[0]['events'][3]['events']
assert 'DuLieuLevel.DungCho' in kin[13]['comment'] and kin[14]['events'][0]['repeatExpression'] == 'VariableChildCount(DuLieuLevel[MaMan].DungCho)'
del kin[13:15]
assert kin[10]['actions'][0]['parameters'] == ['KetQua', '=', '"DEN_KHAY"'] and kin[11]['comment'].startswith('Luật dùng khay')
lap = {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': 'VariableChildCount(ThuTuKhay)', 'conditions': [], 'actions': [],
       'events': [E([C('StringVariable', 'KetQua', '=', '""')],
                    [C('SetStringVariable', 'LoaiKhayDangXet', '=', 'ThuTuKhay[DemKhay]'), C('SetNumberVariable', 'DemDat', '=', '0')],
                    [E([C('StringObjectVariable', 'LinhKien', 'Loai', '=', 'LoaiKhayDangXet'), C('NumberObjectVariable', 'LinhKien', 'QuaMach', '=', '1')],
                       [C('SetNumberVariable', 'DemDat', '=', 'Count(LinhKien)')]),
                     E([C('BuiltinCommonInstructions::CompareNumbers', 'DemDat', '<', 'DuLieuLevel[MaMan].Can[LoaiKhayDangXet]')],
                       [C('SetStringVariable', 'KetQua', '=', '"THIEU"'),
                        C('SetStringVariable', 'TenConLai', '=', 'ToString(DuLieuLevel[MaMan].Can[LoaiKhayDangXet]) + " " + DungCu[LoaiKhayDangXet].TenThuong + " trên vòng mạch, mới có " + ToString(DemDat)')])]),
                  E([], [C('SetNumberVariable', 'DemKhay', '=', 'DemKhay + 1')])]}
kin[11:11] = [cmt('Đủ linh kiện trên vòng mạch (đợt 37): mạch sáng nhưng số đèn, đèn LED, điốt, công tắc nằm trên vòng mạch (QuaMach = 1) ít hơn đáp án '
                  '(DuLieuLevel.Can, vd màn 10 lắp dây thay một điốt) thì KetQua = THIEU, TenConLai = cần mấy món và đang có mấy món.'),
              E([C('StringVariable', 'KetQua', '=', '""')], [C('SetNumberVariable', 'DemKhay', '=', '0')], [lap])]
c0 = K[0]['events'][1]['events'][0]
assert 'DEN_KHAY, KHAY_CON, SAI_SO_DO;' in c0['comment']
c0['comment'] = c0['comment'].replace('DEN_KHAY, KHAY_CON, SAI_SO_DO;', 'DEN_KHAY, THIEU, KHAY_CON;')
print('3. Kết luận: bỏ so sơ đồ (SAI_SO_DO), thêm mã THIEU')

# --- Đóm thông báo ---
TB = ext('Đóm thông báo')[0]['events'][1]['events']
ngac = TB[3]['events'][1]['conditions'][0]['subInstructions']
n0 = len(ngac); ngac[:] = [s for s in ngac if s['parameters'][2] != '"SAI_SO_DO"']; assert len(ngac) == n0 - 1
sd = next(e for e in TB if e.get('conditions') and e['conditions'][0]['parameters'] == ['KetQua', '=', '"SAI_SO_DO"'])
sd['conditions'][0]['parameters'][2] = '"THIEU"'
sd['actions'][0]['parameters'][2] = '"Màn này cần " + TenConLai + ", cậu lắp thêm' + NB + 'nhé"'
TB[2]['comment'] = TB[2]['comment'].replace(' hoặc sai sơ đồ', '')
print('3. Đóm thông báo: câu THIEU thay câu SAI_SO_DO')

# --- Bảng mã, bảng biến, biến scene ---
S = ext('Sự kiện chung các màn')
a = ' · SAI_SO_DO = lắp khác sơ đồ (màn 12).'
assert a in S[2]['comment']
S[2]['comment'] = S[2]['comment'].replace(a, ' · THIEU = mạch sáng nhưng trên vòng mạch ít đèn / điốt / công tắc hơn đáp án (vd lắp dây thay điốt).')
b = S[12]['comment']
for cu, moi in [('• TenConLai: tên món khay còn thiếu (KHAY_CON)', '• TenConLai: tên món khay còn thiếu (KHAY_CON), hoặc câu cần mấy món / đang có mấy món (THIEU)'),
                ('• DemKhay, DemDat: biến đếm khi xét khay', '• DemKhay, DemDat: biến đếm khi xét khay và khi đếm linh kiện trên vòng mạch'),
                ('\n• DemDC, KhopDC: biến đếm khi so với sơ đồ (màn 12)', '')]:
    assert cu in b, cu; b = b.replace(cu, moi)
S[12]['comment'] = b
bo = 0
for l in d['layouts']:
    n0 = len(l.get('variables', []))
    l['variables'] = [v for v in l.get('variables', []) if v['name'] not in ('DemDC', 'KhopDC')]
    bo += n0 - len(l['variables'])
print('   bỏ biến DemDC, KhopDC ở %d chỗ' % bo)

raw = json.dumps(d, ensure_ascii=False, indent=2)
for t in ('SAI_SO_DO', 'DemDC', 'KhopDC', 'DungCho'):
    assert t not in raw, t
open(F, 'w', encoding='utf8').write(raw)
print('đã ghi', F, '- chạy tiếp tools/ap_loi_thoai.py')
