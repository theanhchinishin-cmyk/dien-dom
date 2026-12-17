# Đợt 32 (1): thay các công thức chuyển động dài (nảy, trượt) bằng hành động Tween có sẵn của GDevelop (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot32_tween.py
# Trước đây mỗi khung hình tính vị trí bằng công thức kiểu
#   (1 - (1 + 2.70158 * pow(clamp((TimerElapsedTime("vao") - 0.05) / 0.55, 0, 1) - 1, 3) + ...)) * 440
# Giờ đặt giá trị lúc đầu một lần, đến đúng lúc thì ra lệnh "Tween biến X về 0, kiểu easeOutBack, trong 0,55 giây".
# Kiểu chuyển động: easeOutBack = trượt quá một chút rồi bật lại (nảy), easeOutCubic = chậm dần rồi dừng.
# Không thêm biến mới. Thêm hành vi Tween cho SaoThang (20 màn), NutPlay và NutSoTay (Menu).
import copy, json, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
CD = ext(d, 'Chuyển động giao diện')
assert '2.70158' in json.dumps(CD), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot32-tween.json')


def tween_bien(bien, toi, kieu, giay, ten):
    return A('Tween::TweenSceneVariableNumber3', '', '"%s"' % ten, bien, toi, '"%s"' % kieu, giay)


def sau_giay(timer, giay, *them):
    return list(them) + [C('CompareTimer', '', '"%s"' % timer, '>', giay), C('BuiltinCommonInstructions::Once')]


def bo_hanh_dong(e, *dau):
    truoc = len(e['actions'])
    e['actions'] = [a for a in e['actions'] if not all(x in ins(a) for x in dau)]
    assert len(e['actions']) == truoc - 1, (dau, truoc)


def tim1(evs, *dau):
    kq = [e for e in duyet(evs) if e['type'] == 'BuiltinCommonInstructions::Standard' and all(x in ren(e) for x in dau)]
    assert len(kq) == 1, (dau, len(kq))
    return kq[0]


def cha_va_vi_tri(evs, e):
    for x in [{'events': evs}] + list(duyet(evs)):
        if any(y is e for y in x.get('events', [])):
            ds = x['events']
            return ds, next(i for i, y in enumerate(ds) if y is e)
    raise AssertionError('không thấy event')


# ---------- 1. Màn chơi: khung phải trượt vào, dải dưới trượt lên ----------
vao = tim1(CD, 'SceneJustBegins()', 'ResetTimer(, "vao")', 'DaVaoManXong')
vao['actions'] += [A('SetNumberVariable', 'DoLechKhungPhai', '=', '440'), A('SetNumberVariable', 'DoLechKhay', '=', '170')]
cu = tim1(CD, 'SetNumberVariable(DoLechKhungPhai, =, (1 - (1 + 2.70158')
ds, i = cha_va_vi_tri(CD, cu)
ds[i:i + 1] = [
    CM('Lúc vào màn: khung phải lệch sang phải 440 px, dải dưới lệch xuống 170 px (đặt ở event trên). '
       'Sau 0,05 giây khung phải trượt về chỗ cũ trong 0,55 giây, kiểu nảy (easeOutBack). '
       'Sau 0,18 giây dải dưới trượt lên trong 0,5 giây, chậm dần (easeOutCubic).'),
    E(sau_giay('vao', '0.05'), [tween_bien('DoLechKhungPhai', '0', 'easeOutBack', '0.55', 'khungphai')]),
    E(sau_giay('vao', '0.18'), [tween_bien('DoLechKhay', '0', 'easeOutCubic', '0.5', 'khay')]),
]

# ---------- 2. Bóng thoại nảy lên mỗi khi Đóm nói câu mới ----------
moi = tim1(CD, 'CompareStrings(TxtThoai.String(), !=, CauThoaiCu)', 'ResetTimer(, "thoai")')
moi['actions'] += [A('SetNumberVariable', 'DoLechThoai', '=', '14'), tween_bien('DoLechThoai', '0', 'easeOutBack', '0.35', 'thoai')]
bt = tim1(CD, 'SetNumberVariable(DoLechThoai, =, (1 - (1 + 2.70158')
bo_hanh_dong(bt, 'SetNumberVariable(DoLechThoai')
for c in CD[0]['events']:
    if c.get('comment', '').startswith('Bóng thoại nảy lên'):
        c['comment'] = ('Bóng thoại nảy lên và chữ hiện dần mỗi khi Đóm nói câu mới (so với CauThoaiCu): bóng lệch xuống 14 px rồi '
                        'Tween về chỗ cũ trong 0,35 giây kiểu nảy; chữ rõ dần trong 0,3 giây.')

# ---------- 3. Bảng thắng trượt lên, ba ngôi sao nảy ra lần lượt ----------
mo = tim1(CD, 'StringVariable(TrangThaiGame, =, "thang")', 'BuiltinCommonInstructions::Once()', 'ResetTimer(, "bang")')
mo['actions'] += [A('SetNumberVariable', 'DoLechBangThang', '=', '70'), A('SetNumberObjectVariable', 'SaoThang', 'TiLe', '=', '0.01')]
moi_bang = [
    CM('Bảng thắng lệch xuống 70 px, sao nhỏ xíu (TiLe = 0,01, đặt ở event trên). Sau 0,1 giây bảng trượt lên trong 0,45 giây kiểu nảy. '
       'Ba ngôi sao (ThuTu 0, 1, 2 từ trái sang) lần lượt nảy to ra lúc 0,45 – 0,65 – 0,85 giây, mỗi sao trong 0,4 giây.'),
    E(sau_giay('bang', '0.1', C('StringVariable', 'TrangThaiGame', '=', '"thang"')),
      [tween_bien('DoLechBangThang', '0', 'easeOutBack', '0.45', 'bangthang')]),
]
for so, giay in ((0, '0.45'), (1, '0.65'), (2, '0.85')):
    moi_bang.append(E(sau_giay('bang', giay, C('StringVariable', 'TrangThaiGame', '=', '"thang"'),
                               C('NumberObjectVariable', 'SaoThang', 'ThuTu', '=', str(so))),
                      [A('Tween::TweenBehavior::AddObjectVariableTween3', 'SaoThang', 'Tween', '"nay"', 'TiLe', '1', '"easeOutBack"', '0.4', 'no')]))
ds, i = cha_va_vi_tri(CD, mo)
ds[i + 1:i + 1] = moi_bang
th = tim1(CD, 'StringVariable(TrangThaiGame, =, "thang")', 'SetNumberVariable(DoLechBangThang, =, (1 - (1 + 2.70158')
bo_hanh_dong(th, 'SetNumberVariable(DoLechBangThang')
bo_hanh_dong(th, 'SetNumberObjectVariable(SaoThang, TiLe')
for a in th['actions']:
    if ins(a) == 'ChangeScale(SaoThang, =, SaoThang.TiLe)':
        a['parameters'][2] = 'SaoThang.TiLe * (1 + 0.05 * sin(TimeFromStart() * 3 + SaoThang.ThuTu))'
        a['ok'] = 1
    if ins(a).startswith('MettreXY(SaoThang'):
        assert a['parameters'][2] == 'SaoThang.GocX + 36 * (1 - SaoThang.TiLe)', a['parameters']
        a['parameters'][2] = 'SaoThang.GocX + 36 * (1 - SaoThang.ScaleX())'
        a['parameters'][4] = a['parameters'][4].replace('36 * (1 - SaoThang.TiLe)', '36 * (1 - SaoThang.ScaleX())')
        assert 'ScaleX' in a['parameters'][4]
        a['ok'] = 1
assert sum(a.pop('ok', 0) for a in th['actions']) == 2
for c in CD[0]['events']:
    if c.get('comment', '').startswith('Bảng thắng: nền tối hiện dần'):
        c['comment'] = ('Bảng thắng: nền tối hiện dần; bảng, chữ, nút và dòng "Đồ mới" cùng mờ dần và trượt lên một lúc (0,1 - 0,55 giây); '
                        'sau đó ba ngôi sao bật ra lần lượt rồi lấp lánh (cỡ sao = TiLe nhân nhịp lấp lánh 5%; '
                        'vị trí sao dịch theo cỡ thật ScaleX() để tâm sao đứng yên).')
for c in CD[0]['events']:
    if c.get('comment', '').startswith('Hiệu ứng giao diện (chỉ trang trí'):
        c['comment'] += (' Các chuyển động trượt, nảy dùng hành động Tween của GDevelop: đặt giá trị lúc đầu, rồi ra lệnh '
                         '"Tween biến … về 0 trong … giây" (easeOutBack = nảy quá một chút rồi bật lại, easeOutCubic = chậm dần rồi dừng).')
        break
else:
    raise AssertionError('không thấy chú thích đầu')

for l in d['layouts']:
    if l['name'].startswith('Level'):
        sao = next(o for o in l['objects'] if o['name'] == 'SaoThang')
        assert not sao.get('behaviors')
        sao['behaviors'] = [{'name': 'Tween', 'type': 'Tween::TweenBehavior'}]

# ---------- 4. Menu: logo trượt xuống, nút Chơi và Sổ tay nảy lên ----------
M = scene(d, 'Menu')
ME = M['events']
dau = tim1(ME, 'SceneJustBegins()', 'ResetTimer(, "vao")', 'LogoGocY')
assert [ins(a) for a in dau['actions']] == ['ResetTimer(, "vao")', 'SetNumberVariable(LogoGocY, =, Logo.Y())',
                                           'SetNumberVariable(NutPlayGocY, =, NutPlay.Y())', 'SetNumberVariable(NutSoTayGocY, =, NutSoTay.Y())']
dau['actions'] = [
    A('ResetTimer', '', '"vao"'),
    A('SetNumberVariable', 'LogoGocY', '=', 'Logo.Y() - 40'),
    tween_bien('LogoGocY', 'Logo.Y()', 'easeOutCubic', '0.8', 'logo'),
    A('SetNumberVariable', 'NutPlayGocY', '=', 'NutPlay.Y()'),
    A('SetNumberVariable', 'NutSoTayGocY', '=', 'NutSoTay.Y()'),
    A('SetY', 'NutPlay', '=', 'NutPlayGocY + 340'),
    A('SetY', 'NutSoTay', '=', 'NutSoTayGocY + 340'),
]
moi_khung = tim1(ME, 'Opacity(Logo, =, 255 * clamp(TimerElapsedTime("vao") / 0.6, 0, 1))')
bo_hanh_dong(moi_khung, 'SetY(NutPlay')
bo_hanh_dong(moi_khung, 'SetY(NutSoTay')
for a in moi_khung['actions']:
    if ins(a).startswith('SetY(Logo'):
        a['parameters'][2] = 'LogoGocY + 8 * sin(TimeFromStart() * 1.4)'
ds, i = cha_va_vi_tri(ME, moi_khung)
ds[i + 1:i + 1] = [
    E(sau_giay('vao', '0.25'), [A('Tween::TweenBehavior::AddObjectPositionYTween2', 'NutPlay', 'Tween', '"len"', 'NutPlayGocY', '"easeOutBack"', '0.5', 'no')]),
    E(sau_giay('vao', '0.38'), [A('Tween::TweenBehavior::AddObjectPositionYTween2', 'NutSoTay', 'Tween', '"len"', 'NutSoTayGocY', '"easeOutBack"', '0.5', 'no')]),
]
for c in duyet(ME):
    if c.get('comment', '').startswith('Logo hiện dần rồi bay lơ lửng'):
        c['comment'] = ('Logo hiện dần trong 0,6 giây, trượt từ trên xuống 40 px trong 0,8 giây (Tween biến LogoGocY, chậm dần) rồi bay lơ lửng quanh LogoGocY. '
                        'Nút Chơi và nút Sổ tay đặt thấp xuống 340 px, rồi lần lượt lúc 0,25 và 0,38 giây nảy lên chỗ cũ (NutPlayGocY, NutSoTayGocY) '
                        'trong 0,5 giây bằng Tween vị trí Y, kiểu nảy (easeOutBack).')
        break
else:
    raise AssertionError('không thấy chú thích Menu')
for o in M['objects']:
    if o['name'] in ('NutPlay', 'NutSoTay'):
        assert not o.get('behaviors')
        o['behaviors'] = [{'name': 'Tween', 'type': 'Tween::TweenBehavior'}]

s = json.dumps([evs for _, evs in moi_danh_sach(d)], ensure_ascii=False)
assert '2.70158' not in s and 'pow(' not in s, 'còn công thức nảy'
save(d)
print('xong')
