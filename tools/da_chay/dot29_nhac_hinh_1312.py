# Đợt 29 (15/12/2026): áp nhạc nền và hình mới nhóm gửi (Thắng, Drive, thư mục "13/12").
#   - 3 nhạc nền: Menu, Sổ tay, Chọn màn dùng nhac_menu.mp3; màn thường nhac_man.mp3;
#     màn băng chuyền (DuLieuLevel.L<số>.BangChuyen = 1: màn 5, 10, 15) nhac_bang_chuyen.mp3.
#     Bỏ nhac_nen.mp3 (181 MB; bản gốc vẫn ở tu_nhom/goc/Music&Sound/Background_Music.mp3).
#     Biến toàn cục NhacNen nhớ bản đang phát: sang scene cần bản khác thì đổi bài, cùng bản thì chạy tiếp.
#   - Bóng đèn mới (có hai đầu dây): den_1 = hình nhóm (đầu dây trái-phải), den_0 = hình đó xoay 90 độ.
#   - Ô cấm mới, ô không chỉnh sửa (lót dưới mảnh cố định CoDinh = 1, trừ ô cấm).
#   - Ba nhà bản đồ mới (Des Game Điện Đóm (23)/(24)/(25)) KHÔNG dùng: người dùng dặn giữ nguyên chỗ chọn màn.
# Chạy từ thư mục gốc dự án, sau khi đóng GDevelop. Chỉ chạy một lần.
import copy, json, os, shutil
from PIL import Image

P = 'Đóm.json'
GOC = 'tu_nhom/goc/drive_15-12/'
d = json.load(open(P, encoding='utf8'))
assert not any(v['name'] == 'NhacNen' for v in d['variables']), 'đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot29.json')

# ---------- 1. Hình: thu về cỡ ô 96 px (icon khay 80 px), không vẽ thêm gì ----------
os.makedirs('assets/nhom_1312', exist_ok=True)
den = Image.open(GOC + 'hinh/Bóng đèn (mới).png').convert('RGBA')
den1 = den.resize((96, 96), Image.LANCZOS)
den1.save('assets/nhom_1312/den_1.png')                               # Huong 1 = ngang
den1.transpose(Image.ROTATE_270).save('assets/nhom_1312/den_0.png')   # Huong 0 = dọc
den.resize((80, 80), Image.LANCZOS).save('assets/nhom_1312/icon_den.png')
Image.open(GOC + 'hinh/Ô cấm.png').convert('RGBA').resize((96, 96), Image.LANCZOS).save('assets/nhom_1312/o_cam.png')
Image.open(GOC + 'hinh/Des Game Điện Đóm (20).png').convert('RGBA').resize((96, 96), Image.LANCZOS).save('assets/nhom_1312/o_codinh.png')

# ---------- 2. Nhạc ----------
NHAC = {'menu': 'assets/amthanh/nhac_menu.mp3', 'man': 'assets/amthanh/nhac_man.mp3',
        'bang_chuyen': 'assets/amthanh/nhac_bang_chuyen.mp3'}
for src, k in [('Background_Music_Menu.mp3', 'menu'), ('Background_Music_ClassicLV.mp3', 'man'),
               ('Background_Music_SpecialLV.mp3', 'bang_chuyen')]:
    shutil.copyfile(GOC + 'nhac/' + src, NHAC[k])

# ---------- 3. Tài nguyên ----------
R = d['resources']['resources']
cu = {r['name']: r for r in R}
DOI = {'assets/manh/den_0.png': 'assets/nhom_1312/den_0.png',
       'assets/manh/den_1.png': 'assets/nhom_1312/den_1.png',
       'assets/icon/den.png': 'assets/nhom_1312/icon_den.png',
       'assets/nhom_2111/o_cam.png': 'assets/nhom_1312/o_cam.png',
       'assets/kyhieu/nen_codinh.png': 'assets/nhom_1312/o_codinh.png'}
NHAC_CU = 'assets/amthanh/nhac_nen.mp3'
for a, b in DOI.items():
    R.append({'file': b, 'kind': 'image', 'metadata': '', 'name': b,
              'smoothed': cu[a].get('smoothed', True), 'userAdded': True})
for f in NHAC.values():
    R.append({'file': f, 'kind': 'audio', 'metadata': '', 'name': f, 'preloadAsMusic': True,
              'preloadAsSound': False, 'preloadInCache': False, 'userAdded': True})

def tat_ca_object():
    yield from d.get('objects', [])
    for l in d['layouts']:
        yield from l['objects']

n = 0
for o in tat_ca_object():
    for a in o.get('animations', []):
        for di in a.get('directions', []):
            for sp in di.get('sprites', []):
                if sp['image'] in DOI:
                    sp['image'] = DOI[sp['image']]; n += 1
assert n == 233, n   # 63 den_0 + 85 den_1 + 43 icon + 21 ô cấm + 21 nền cố định
R[:] = [r for r in R if r['name'] not in DOI and r['name'] != NHAC_CU]

# ---------- 4. Biến toàn cục NhacNen ----------
d['variables'].append({'name': 'NhacNen', 'type': 'string', 'value': ''})

# ---------- 5. Event nhạc ----------
L = {l['name']: l for l in d['layouts']}
E = {e['name']: e for e in d['externalEvents']}

def dk(t, params):
    return {'type': {'value': t}, 'parameters': params}

def hoac(*ds):
    return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(ds)}

def doi_su_kien_nhac(e, ten, them_dk=()):
    """e: event cũ '!MusicPlaying(1) -> PlayMusicOnChannel(nhac_nen)'. Đổi bài khi NhacNen khác ten."""
    assert [c['type']['value'] for c in e['conditions']] == ['MusicPlaying'] and e['conditions'][0]['type'].get('inverted')
    assert e['actions'][0]['type']['value'] == 'PlayMusicOnChannel' and e['actions'][0]['parameters'][1] == NHAC_CU
    khong_phat = e['conditions'][0]
    e['conditions'] = list(them_dk) + [hoac(khong_phat, dk('StringVariable', ['NhacNen', '!=', f'"{ten}"']))]
    e['actions'][0]['parameters'][1] = NHAC[ten]
    e['actions'].append(dk('SetStringVariable', ['NhacNen', '=', f'"{ten}"']))
    return e

GHI_CHU_MENU = ('Nhạc nền menu của nhóm (assets/amthanh/nhac_menu.mp3, dùng chung cho Menu, Sổ tay, Chọn màn; '
                'đợt 29): phát lặp trên kênh nhạc 1, âm lượng 35. Biến toàn cục NhacNen nhớ bản đang phát: '
                'từ màn chơi quay ra thì đổi sang nhạc menu, còn đi giữa Menu, Sổ tay, Chọn màn thì nhạc chạy tiếp. '
                'Trên trình duyệt web, nhạc chỉ vang lên sau lần bấm/chạm đầu tiên (luật chống tự phát của trình duyệt); '
                'dòng thứ hai giữ âm lượng 35 để lúc trình duyệt mở khoá âm thanh nhạc không bị kẹt ở âm lượng 0.')
for sc in ('Menu', 'ChonLevel', 'SoTay'):
    ev = L[sc]['events']
    assert 'Nhạc nền' in ev[0]['comment']
    ev[0]['comment'] = GHI_CHU_MENU
    doi_su_kien_nhac(ev[1], 'menu')

ch = E['Sự kiện chung các màn']['events']
assert 'Nhạc nền' in ch[3]['comment']
ch[3]['comment'] = ('Nhạc nền của nhóm (đợt 29): màn thường phát assets/amthanh/nhac_man.mp3, màn băng chuyền '
                    '(DuLieuLevel.L<số màn>.BangChuyen = 1, tức màn 5, 10, 15) phát nhac_bang_chuyen.mp3. '
                    'Phát lặp trên kênh nhạc 1, âm lượng 35. Biến toàn cục NhacNen nhớ bản đang phát: vào màn cần bản khác '
                    'thì đổi bài, cùng bản (ví dụ màn 6 sang màn 7) thì nhạc chạy tiếp. Đọc thẳng DuLieuLevel theo LevelHienTai '
                    'vì biến BangChuyen của scene chỉ có sau khi Khởi tạo chạy. Trên trình duyệt web, nhạc chỉ vang lên sau lần '
                    'bấm/chạm đầu tiên; dòng cuối giữ âm lượng 35 khi trình duyệt mở khoá âm thanh.')
BC = 'DuLieuLevel["L" + ToString(LevelHienTai)].BangChuyen'
cu4 = ch[4]
man = doi_su_kien_nhac(copy.deepcopy(cu4), 'man', [dk('BuiltinCommonInstructions::CompareNumbers', [BC, '!=', '1'])])
bang = doi_su_kien_nhac(copy.deepcopy(cu4), 'bang_chuyen', [dk('BuiltinCommonInstructions::CompareNumbers', [BC, '=', '1'])])
ch[4:5] = [man, bang]
assert ch[6]['conditions'][0]['type']['value'] == 'MusicPlaying' and ch[6]['actions'][0]['type']['value'] == 'SetMusicChannelVolume'

# ---------- 6. Ô không chỉnh sửa dưới mảnh cố định ----------
g = E['Nền ô']['events'][0]
assert g['type'] == 'BuiltinCommonInstructions::Group' and 'Đợt 22' in g['events'][0]['comment']
g['events'][0]['comment'] = (
    '(Đợt 29) Mảnh cố định (CoDinh = 1: không gỡ, không xoay được) có "ô không chỉnh sửa" của nhóm '
    '(assets/nhom_1312/o_codinh.png, animation "codinh" của NenOVat) lót bên dưới, giống chấm trắng trong bản demo của nhóm. '
    'Ô cấm (Loai = o_khoa) có hình riêng nên không lót. Xoá rồi vẽ lại mỗi khung hình nên luôn đúng vị trí. '
    'Muốn bỏ thì tắt (Disable) vòng "For each" cuối nhóm này. Hai vòng "For each" đang tắt ở giữa là kiểu cũ (đợt 22 tắt theo ý nhóm): '
    'ô nền cho mọi vật, ô viền xanh nét đứt cho vật người chơi lắp; giữ lại để tham khảo.')
g['events'].append({
    'type': 'BuiltinCommonInstructions::ForEach', 'object': 'LinhKien',
    'conditions': [dk('NumberObjectVariable', ['LinhKien', 'DangBiKeo', '=', '0']),
                   dk('NumberObjectVariable', ['LinhKien', 'Cot', '>=', '0']),
                   dk('NumberObjectVariable', ['LinhKien', 'CoDinh', '=', '1']),
                   dk('StringObjectVariable', ['LinhKien', 'Loai', '!=', '"o_khoa"'])],
    'actions': [dk('Create', ['', 'NenOVat', '40 + 96 * LinhKien.Cot', '60 + 96 * LinhKien.Hang', '']),
                dk('SetZOrder', ['NenOVat', '=', '-3']),
                dk('SetAnimationName', ['NenOVat', '"codinh"'])],
    'events': []})

# ---------- 7. Kiểm tra rồi ghi ----------
s = json.dumps(d, ensure_ascii=False)
for a in list(DOI) + [NHAC_CU]:
    assert a not in s, a
for f in list(DOI.values()) + list(NHAC.values()):
    assert os.path.isfile(f) and f'"{f}"' in s, f
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong: đổi', n, 'khung hình; nhạc', list(NHAC.values()))
