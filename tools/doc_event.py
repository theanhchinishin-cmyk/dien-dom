# Đọc Đóm.json và dịch event sang câu tiếng Việt. Dùng chung cho tools/tao_tai_lieu_hieu_code.py.
# - dk / hd: một điều kiện / một hành động -> một câu.   - tim('Kéo thả', '1.5'): lấy đúng event theo số thứ tự.
# - ve(...): dịch cả một cây event (phụ lục).   - ve_bang / di: vẽ bảng mạch và chạy tay thuật toán đi dây.
import html, json, re, sys

sys.path.insert(0, 'tools/noidung')
d = json.load(open('Đóm.json', encoding='utf8'))
e_ = html.escape

# ---------- từ điển biến (lấy từ tai_lieu/BANG_BIEN.md) ----------
NGHIA = {}
for l in open('tai_lieu/BANG_BIEN.md', encoding='utf8'):
    m = re.match(r'\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|', l)
    if m and not set(m.group(1)) <= set('-: ') and m.group(1) not in ('Biến', 'Tên'):
        for t in re.split(r',\s*', m.group(1)):
            t = t.strip('` ')
            if re.match(r'^[A-Za-z_][A-Za-z0-9_.]*$', t): NGHIA.setdefault(t, m.group(2))
TU = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, NGHIA), key=len, reverse=True)) + r')\b') if NGHIA else None


def ma(s):  # đoạn code (biểu thức) + gắn nghĩa biến khi rê chuột
    s = e_(str(s))
    if TU: s = TU.sub(lambda m: '<abbr title="%s">%s</abbr>' % (e_(NGHIA[m.group(1)]), m.group(1)), s)
    return '<code>%s</code>' % s


SS = {'=': 'bằng', '!=': 'khác', '<': 'nhỏ hơn', '>': 'lớn hơn', '<=': 'không quá', '>=': 'ít nhất là'}
GAN = {'=': 'đặt bằng', '+': 'cộng thêm', '-': 'trừ đi', '*': 'nhân với', '/': 'chia cho'}
def ss(op): return SS.get(op, op)
def gan(op, chu=False): return 'nối thêm chữ' if (op == '+' and chu) else GAN.get(op, op)
def ob(o): return '<b class="ob">%s</b>' % e_(o)
def chuot(n): return {'Left': 'trái', 'Right': 'phải', 'Middle': 'giữa'}.get(n.strip('"'), n)
def yn(v): return 'có' if v in ('yes', 'true', 'True') else 'không'
def tep(f): return '<span class="tep">%s</span>' % e_(f.strip('"').split('/')[-1])


def dk(t, p):  # điều kiện -> câu
    g = lambda i: p[i] if i < len(p) else ''
    T = {
        'NumberVariable': lambda: '%s %s %s' % (ma(g(0)), ss(g(1)), ma(g(2))),
        'StringVariable': lambda: 'chữ trong %s %s %s' % (ma(g(0)), ss(g(1)), ma(g(2))),
        'NumberObjectVariable': lambda: 'có %s mà biến %s của nó %s %s <i>(chỉ giữ lại những %s như vậy)</i>' % (ob(g(0)), ma(g(1)), ss(g(2)), ma(g(3)), e_(g(0))),
        'StringObjectVariable': lambda: 'có %s mà chữ trong biến %s của nó %s %s <i>(chỉ giữ lại những %s như vậy)</i>' % (ob(g(0)), ma(g(1)), ss(g(2)), ma(g(3)), e_(g(0))),
        'BuiltinCommonInstructions::CompareNumbers': lambda: 'số %s %s %s' % (ma(g(0)), ss(g(1)), ma(g(2))),
        'BuiltinCommonInstructions::CompareStrings': lambda: 'chữ %s %s %s' % (ma(g(0)), ss(g(1)), ma(g(2))),
        'BuiltinCommonInstructions::Once': lambda: 'chỉ chạy <b>một lần</b> ngay lúc các điều kiện phía trên vừa trở thành đúng (Trigger once)',
        'CompareObjectTimer': lambda: 'đồng hồ riêng %s của %s %s %s giây' % (ma(g(1)), ob(g(0)), ss(g(2)), ma(g(3))),
        'CompareTimer': lambda: 'đồng hồ %s của scene %s %s giây' % (ma(g(1)), ss(g(2)), ma(g(3))),
        'DepartScene': lambda: 'scene <b>vừa bắt đầu</b> (khung hình đầu tiên)',
        'SceneJustBegins': lambda: 'scene <b>vừa bắt đầu</b> (khung hình đầu tiên)',
        'GroupExists': lambda: 'bộ nhớ máy %s đã có mục %s' % (ma(g(0)), ma(g(1))),
        'IsCursorOnObject': lambda: 'chuột đang nằm trên %s' % ob(g(0)),
        'KeyReleased': lambda: 'vừa nhả phím %s' % ma(g(1).strip('"').upper()),
        'MouseButtonPressed': lambda: 'đang giữ nút chuột %s' % chuot(g(1)),
        'MouseButtonReleased': lambda: 'vừa nhả nút chuột %s' % chuot(g(1)),
        'MusicPlaying': lambda: 'kênh nhạc %s đang phát' % ma(g(1)),
        'PickNearest': lambda: 'chọn %s nằm gần điểm (%s, %s) nhất' % (ob(g(0)), ma(g(1)), ma(g(2))),
        'PosX': lambda: 'vị trí X của %s %s %s' % (ob(g(0)), ss(g(1)), ma(g(2))),
        'PosY': lambda: 'vị trí Y của %s %s %s' % (ob(g(0)), ss(g(1)), ma(g(2))),
        'SceneInstancesCount': lambda: 'số %s đang có trên scene %s %s' % (ob(g(1)), ss(g(2)), ma(g(3))),
        'Tween::HasFinished': lambda: 'hiệu ứng tween %s của %s đã chạy xong' % (ma(g(2)), ob(g(0))),
        'Video::Ended': lambda: 'video %s đã chiếu hết' % ob(g(0)),
        'Visible': lambda: '%s đang hiện' % ob(g(0)),
    }
    return T[t]() if t in T else '<span class="la">[%s] %s</span>' % (e_(t), ma(', '.join(p)))


def hd(t, p):  # hành động -> câu
    g = lambda i: p[i] if i < len(p) else ''
    T = {
        'BuiltinExternalLayouts::CreateObjectsFromExternalLayout': lambda: 'tạo mọi vật đặt sẵn trong External Layout tên %s' % ma(g(1)),
        'ChangeColor': lambda: 'tô màu %s thành %s (đỏ;xanh lá;xanh dương)' % (ob(g(0)), ma(g(1))),
        'ChangeScale': lambda: 'cỡ của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'ChangeScaleHeight': lambda: 'cỡ chiều cao của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'ChangeScaleWidth': lambda: 'cỡ chiều ngang của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'Create': lambda: 'tạo mới một %s ở x = %s, y = %s <i>(các hành động sau trong event này áp cho vật vừa tạo)</i>' % (ob(g(1)), ma(g(2)), ma(g(3))),
        'CreateByName': lambda: 'tạo vật có tên %s (thuộc nhóm %s) ở x = %s, y = %s' % (ma(g(2)), ob(g(1)), ma(g(3)), ma(g(4))),
        'Delete': lambda: 'xoá %s <i>(những cái đang được chọn)</i>' % ob(g(0)),
        'EcrireFichierExp': lambda: 'ghi số %s vào bộ nhớ máy %s, mục %s' % (ma(g(2)), ma(g(0)), ma(g(1))),
        'FlipX': lambda: 'lật ngang %s: %s' % (ob(g(0)), yn(g(1))),
        'Hide': lambda: 'ẩn %s' % ob(g(0)),
        'Show': lambda: 'hiện %s' % ob(g(0)),
        'LireFichierExp': lambda: 'đọc số ở mục %s trong bộ nhớ máy %s, cất vào biến %s' % (ma(g(1)), ma(g(0)), ma(g(3))),
        'ReadNumberFromStorage': lambda: 'đọc số ở mục %s trong bộ nhớ máy %s, cất vào biến %s' % (ma(g(1)), ma(g(0)), ma(g(3))),
        'MettreX': lambda: 'vị trí X của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'MettreY': lambda: 'vị trí Y của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'SetX': lambda: 'vị trí X của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'SetY': lambda: 'vị trí Y của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'MettreXY': lambda: 'đặt %s tới x %s %s, y %s %s' % (ob(g(0)), gan(g(1)), ma(g(2)), gan(g(3)), ma(g(4))),
        'SetXY': lambda: 'đặt %s tới x %s %s, y %s %s' % (ob(g(0)), gan(g(1)), ma(g(2)), gan(g(3)), ma(g(4))),
        'Opacity': lambda: 'độ đậm của %s (0 = trong suốt, 255 = rõ hẳn) %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'PanelSpriteObject::Height': lambda: 'chiều cao khung %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'PanelSpriteObject::Width': lambda: 'bề ngang khung %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'PlayMusicOnChannel': lambda: 'phát nhạc %s trên kênh %s, lặp lại: %s, âm lượng %s' % (tep(g(1)), ma(g(2)), yn(g(3)), ma(g(4))),
        'PlaySound': lambda: 'phát tiếng %s, âm lượng %s' % (tep(g(1)), ma(g(3))),
        'PopScene': lambda: 'đóng scene đang đè lên, quay về scene nằm dưới (scene đó chạy tiếp từ chỗ đã dừng)',
        'PushScene': lambda: 'mở scene %s đè lên trên <i>(scene này tạm dừng, mọi thứ còn nguyên)</i>' % ma(g(1)),
        'Scene': lambda: 'chuyển sang scene %s <i>(scene cũ bị đóng hẳn)</i>' % ma(g(1)),
        'RemoveTimer': lambda: 'bỏ đồng hồ %s' % ma(g(1)),
        'ResetObjectTimer': lambda: 'cho đồng hồ riêng %s của %s chạy lại từ 0' % (ma(g(1)), ob(g(0))),
        'ResetTimer': lambda: 'cho đồng hồ %s của scene chạy lại từ 0' % ma(g(1)),
        'SetAngle': lambda: 'góc xoay của %s %s %s độ' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'SetAnimationName': lambda: 'đổi hình (animation) của %s thành %s' % (ob(g(0)), ma(g(1))),
        'SetEffectDoubleParameter': lambda: 'chỉnh hiệu ứng %s của %s: %s = %s' % (ma(g(1)), ob(g(0)), ma(g(2)), ma(g(3))),
        'SetMusicChannelVolume': lambda: 'âm lượng kênh nhạc %s %s %s' % (ma(g(1)), gan(g(2)), ma(g(3))),
        'SetNumberObjectVariable': lambda: 'biến %s của %s %s %s' % (ma(g(1)), ob(g(0)), gan(g(2)), ma(g(3))),
        'SetStringObjectVariable': lambda: 'chữ trong biến %s của %s %s %s' % (ma(g(1)), ob(g(0)), gan(g(2), True), ma(g(3))),
        'SetNumberVariable': lambda: '%s %s %s' % (ma(g(0)), gan(g(1)), ma(g(2))),
        'SetStringVariable': lambda: 'chữ trong %s %s %s' % (ma(g(0)), gan(g(1), True), ma(g(2))),
        'TextObject::ChangeColor': lambda: 'màu chữ của %s thành %s' % (ob(g(0)), ma(g(1))),
        'TextObject::Opacity': lambda: 'độ đậm chữ %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'TextObject::SetWrapping': lambda: 'cho chữ %s tự xuống dòng: %s' % (ob(g(0)), yn(g(1))),
        'TextObject::String': lambda: 'chữ hiện trên %s %s %s' % (ob(g(0)), gan(g(1), True), ma(g(2))),
        'TextObject::WrappingWidth': lambda: 'bề ngang tối đa trước khi xuống dòng của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'TiledSpriteObject::YOffset': lambda: 'dịch hình lặp của %s theo chiều dọc %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'Tween::TweenBehavior::AddObjectPositionYTween2': lambda: 'Tween %s: đưa %s tới y = %s trong %s giây, kiểu chuyển động %s' % (ma(g(2)), ob(g(0)), ma(g(3)), ma(g(5)), ma(g(4))),
        'Tween::TweenBehavior::AddObjectScaleTween3': lambda: 'Tween %s: đổi cỡ %s về %s trong %s giây, kiểu %s' % (ma(g(2)), ob(g(0)), ma(g(3)), ma(g(5)), ma(g(4))),
        'Tween::TweenBehavior::AddObjectVariableTween3': lambda: 'Tween %s: đổi dần biến %s của %s về %s trong %s giây, kiểu %s' % (ma(g(2)), ma(g(3)), ob(g(0)), ma(g(4)), ma(g(6)), ma(g(5))),
        'Tween::TweenSceneVariableNumber3': lambda: 'Tween %s: đổi dần biến %s về %s trong %s giây, kiểu %s' % (ma(g(1)), ma(g(2)), ma(g(3)), ma(g(5)), ma(g(4))),
        'SetZOrder': lambda: 'lớp vẽ (Z, số lớn nằm trên) của %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
        'Video::Play': lambda: 'chạy video %s' % ob(g(0)),
        'Video::SetVolume': lambda: 'âm lượng video %s %s %s' % (ob(g(0)), gan(g(1)), ma(g(2))),
    }
    return T[t]() if t in T else '<span class="la">[%s] %s</span>' % (e_(t), ma(', '.join(p)))


def cau_dk(i):
    t = i['type']['value']; p = i['parameters']
    if t == 'BuiltinCommonInstructions::Or':
        return 'ÍT NHẤT MỘT trong các điều sau đúng:<ul>' + ''.join('<li>%s</li>' % cau_dk(s) for s in i.get('subInstructions', [])) + '</ul>'
    if t == 'BuiltinCommonInstructions::And':
        return 'TẤT CẢ các điều sau đúng:<ul>' + ''.join('<li>%s</li>' % cau_dk(s) for s in i.get('subInstructions', [])) + '</ul>'
    if t == 'BuiltinCommonInstructions::Not':
        return 'KHÔNG đúng điều sau:<ul>' + ''.join('<li>%s</li>' % cau_dk(s) for s in i.get('subInstructions', [])) + '</ul>'
    c = dk(t, p)
    if i['type'].get('inverted'): c = '<b class="dao">KHÔNG</b> phải: ' + c
    return c


# ---------- lấy trang, lấy event theo số ----------
def trang(ten):
    if ten.startswith('scene '): return next(x for x in d['layouts'] if x['name'] == ten[6:])['events']
    return next(x for x in d['externalEvents'] if x['name'] == ten)['events']


def loai(e): return e['type'].split('::')[-1]


def tim(ten, so):  # event số '1.5.2' của trang (đếm từ trên xuống, tính cả chú thích)
    evs = trang(ten); e = None
    for k in so.split('.'): e = evs[int(k) - 1]; evs = e.get('events', [])
    return e


def dem_loai(evs, r=None):
    r = {} if r is None else r
    for e in evs: r[loai(e)] = r.get(loai(e), 0) + 1; dem_loai(e.get('events', []), r)
    return r


def dem(ten): return sum(v for k, v in dem_loai(trang(ten)).items() if k not in ('Comment', 'Group', 'Link'))


SC = trang('Sự kiện chung các màn')
THU_TU = [e['target'] for e in SC if loai(e) == 'Link']
slug = lambda t: re.sub(r'\W+', '-', t).strip('-')
gon = lambda s: re.sub(r'\s*<i>\((?:chỉ giữ|các hành động sau|những cái|scene cũ|scene này).*?\)</i>', '', s)


def dau_lap(e):
    return {'ForEach': 'Lặp qua từng %s, mỗi lần xét một cái' % ob(e.get('objectsToPick') or e.get('object') or 'vật'),
            'Repeat': 'Lặp lại %s lần' % ma(e.get('repeatExpression', '')), 'While': 'Lặp chừng nào còn đúng'}.get(loai(e), '')


def hai_cot(e, chon=None, chon_dk=None):  # một event thành hai cột NẾU / THÌ; chon = chỉ số các hành động muốn hiện
    dks = e.get('conditions', []); hds = e.get('actions', []); wh = e.get('whileConditions', [])
    cd = [gon(cau_dk(i)) for i in dks]; ch = [gon(hd(i['type']['value'], i['parameters'])) for i in hds]
    if chon_dk is not None: cd = [cd[i] for i in chon_dk] + (['<i class="mo">… và %d điều kiện nữa</i>' % (len(dks) - len(chon_dk))] if len(chon_dk) < len(dks) else [])
    if chon is not None: ch = [ch[i] for i in chon] + (['<i class="mo">… và %d hành động nữa</i>' % (len(hds) - len(chon))] if len(chon) < len(hds) else [])
    li = lambda a: '<ul>' + ''.join('<li>%s</li>' % x for x in a) + '</ul>'
    tr = '<b class="nhan">Chừng nào</b>' + li([gon(cau_dk(i)) for i in wh]) if wh else ''
    if cd: tr += '<b class="nhan">Nếu</b>' + li(cd)
    elif not wh: tr += '<b class="nhan">Luôn chạy</b><p class="mo">không có điều kiện</p>'
    ph = '<b class="nhan">Thì</b>' + li(ch) if ch else '<b class="nhan">Thì</b><p class="mo">%s</p>' % ('xét các event con bên trong' if e.get('events') else 'không làm gì')
    return '<div class="hai"><div class="tr">%s</div><div class="ph">%s</div></div>' % (tr, ph)


DEM = {'ev': 0, 'dk': 0, 'hd': 0}


def ve(evs, so=()):  # cả cây event, dùng cho phụ lục
    out = []
    for k, e in enumerate(evs):
        s = so + (k + 1,); nhan = '.'.join(map(str, s)); t = loai(e)
        if t == 'Comment': out.append('<div class="cm"><span class="so">%s</span> %s</div>' % (nhan, e_(e.get('comment', '')).replace('\n', '<br>'))); continue
        if t == 'Group': out.append('<div class="nhom"><h5><span class="so">%s</span> Nhóm: %s</h5>%s</div>' % (nhan, e_(e['name']), ve(e.get('events', []), s))); continue
        if t == 'Link': out.append('<div class="ev lk"><span class="so">%s</span> Link: chạy trang <a href="#pl-%s">%s</a> ngay tại đây</div>' % (nhan, slug(e['target']), e_(e['target']))); continue
        DEM['ev'] += 1; DEM['dk'] += len(e.get('conditions', [])) + len(e.get('whileConditions', [])); DEM['hd'] += len(e.get('actions', []))
        l = dau_lap(e); con = ve(e.get('events', []), s)
        out.append('<div class="ev"><div class="dau"><span class="so">%s</span> %s</div>%s%s</div>' % (nhan, l, hai_cot(e), '<div class="con">%s</div>' % con if con else ''))
    return ''.join(out)


# ---------- bảng mạch: vẽ và chạy tay ----------
CANH = {'day_thang': {0: 'trai phai', 1: 'tren duoi'}, 'den': {0: 'tren duoi', 1: 'trai phai'}, 'congtac': {0: 'trai phai', 1: 'tren duoi'},
        'day_goc': {0: 'duoi phai', 1: 'duoi trai', 2: 'tren trai', 3: 'tren phai'}}
for l in ('pin', 'diot', 'led'): CANH[l] = {0: 'tren duoi', 1: 'trai phai', 2: 'tren duoi', 3: 'trai phai'}
DI = {'tren': (0, -1), 'duoi': (0, 1), 'trai': (-1, 0), 'phai': (1, 0)}
DOI = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}
CUC = {0: 'tren', 1: 'phai', 2: 'duoi', 3: 'trai'}
VN = {'tren': 'trên', 'duoi': 'dưới', 'trai': 'trái', 'phai': 'phải'}
TEN = {'day_goc': 'dây cong', 'day_thang': 'dây thẳng', 'pin': 'pin', 'den': 'bóng đèn', 'congtac': 'công tắc', 'diot': 'điốt', 'led': 'đèn LED', 'o_khoa': 'ô cấm'}


def mon(l, hg, cx, cy, o):  # hình một món, vẽ bằng nét đơn giản
    r = o / 2; s = []; a, b = [(cx + DI[k][0] * r, cy + DI[k][1] * r) for k in CANH[l][hg].split()]
    if l == 'day_goc': s.append('<path class="day" d="M%g %g Q%g %g %g %g"/>' % (*a, cx, cy, *b))
    else: s.append('<path class="day" d="M%g %g L%g %g"/>' % (*a, *b))
    q = {'tren': 0, 'phai': 90, 'duoi': 180, 'trai': 270}.get(CUC.get(hg), 0) if l in ('pin', 'diot', 'led') else (0 if hg == 0 else 90)
    k = o / 44; T = '<g transform="translate(%g %g) rotate(%g) scale(%g)">' % (cx, cy, q, k)
    if l == 'pin': s.append(T + '<rect x="-7" y="-15" width="14" height="30" rx="2" fill="#2563EB"/><rect x="-7" y="-15" width="14" height="15" rx="2" fill="#DC2626"/><rect x="-3" y="-18" width="6" height="3" fill="#94A3B8"/><path d="M-3.5 -8H3.5M0 -11.5V-4.5M-3.5 8H3.5" stroke="#fff" stroke-width="2"/></g>')
    elif l == 'den': s.append('<circle cx="%g" cy="%g" r="%g" fill="#FDE68A" stroke="#B45309" stroke-width="2"/><path d="M%g %gl%g %gM%g %gl%g %g" stroke="#B45309" stroke-width="2"/>' % (cx, cy, 11 * k, cx - 7 * k, cy - 7 * k, 14 * k, 14 * k, cx + 7 * k, cy - 7 * k, -14 * k, 14 * k))
    elif l in ('diot', 'led'):
        mau = '#64748B' if l == 'diot' else '#A21CAF'
        s.append(T + '<path d="M-9 -9H9L0 7z" fill="%s"/><path d="M-9 8H9" stroke="%s" stroke-width="3"/><text transform="translate(%d -9) rotate(%g)" class="cuc">+</text></g>' % (mau, mau, -14 if hg == 0 else 14, -q))
    elif l == 'congtac': s.append(T.replace('rotate(%g)' % q, 'rotate(%g)' % q) + '<rect x="-13" y="-6" width="26" height="12" rx="3" fill="#475569"/><rect x="1" y="-4" width="10" height="8" rx="2" fill="#E2E8F0"/></g>')
    return ''.join(s)


def ve_bang(dap, khoa=(), buoc=(), loi=None, vang=None, moi=(), rong=8, cao=5, tu=(0, 0), o=44, truc=True, lop=''):
    m = 20 if truc else 3; W, H = rong * o + m + 3, cao * o + m + 3; c0, h0 = tu
    X, Y = (lambda c: m + (c - c0) * o), (lambda h: m + (h - h0) * o)
    s = ['<svg viewBox="0 0 %g %g" class="bang %s" role="img" aria-label="Hình vẽ bảng mạch">' % (W, H, lop)]
    if truc:
        s += ['<text class="truc" x="%g" y="13">%d</text>' % (X(c) + o / 2, c) for c in range(c0, c0 + rong)]
        s += ['<text class="truc" x="9" y="%g">%d</text>' % (Y(h) + o / 2 + 4, h) for h in range(h0, h0 + cao)]
    for c in range(c0, c0 + rong):
        for h in range(h0, h0 + cao):
            x, y = X(c), Y(h); k = (c, h) in khoa
            s.append('<rect x="%g" y="%g" width="%g" height="%g" class="%s"/>' % (x, y, o, o, 'okhoa' if k else ('omoi' if (c, h) in moi else 'o')))
            if k: s.append('<path class="x" d="M%g %gl%g %gm0 %gl%g %g"/>' % (x + o * .3, y + o * .3, o * .4, o * .4, -o * .4, -o * .4, o * .4))
    for (c, h), (l, hg) in dap.items(): s.append(mon(l, hg, X(c) + o / 2, Y(h) + o / 2, o))
    for v, k in ((loi, 'loi'), (vang, 'vang')):
        if v: s.append('<rect x="%g" y="%g" width="%g" height="%g" rx="5" class="%s"/>' % (X(v[0]) + 3, Y(v[1]) + 3, o - 6, o - 6, k))
    for n, (c, h) in enumerate(buoc, 1): s.append('<circle cx="%g" cy="%g" r="7.5" class="buoc"/><text x="%g" y="%g" class="sob">%d</text>' % (X(c) + o - 8.5, Y(h) + 8.5, X(c) + o - 8.5, Y(h) + 12, n))
    return ''.join(s) + '</svg>'


def di(dap):  # chạy tay đúng thuật toán của trang "Kiểm tra mạch - Đi dây chính"; trả về (các dòng bảng, các ô đã qua, trạng thái, ô lỗi)
    (pc, ph), (_, hp) = next((k, v) for k, v in dap.items() if v[0] == 'pin')
    c, h, vao = pc + DI[CUC[hp]][0], ph + DI[CUC[hp]][1], DOI[CUC[hp]]
    rows = [('0', 'pin ở ô (%d, %d), đầu + ở cạnh %s' % (pc, ph, VN[CUC[hp]]), '', 'xuất phát', VN[CUC[hp]], 'di')]; qua = []
    for n in range(1, 60):
        o = '(%d, %d)' % (c, h); m = dap.get((c, h))
        if not m: return rows + [(str(n), '%s ô trống' % o, VN[vao], 'không có món nào ở đây', '', 'E1')], qua, 'E1', (c, h)
        l, hg = m; qua.append((c, h)); t = '%s %s' % (o, TEN[l])
        if l == 'pin':
            if (c, h) == (pc, ph) and vao == DOI[CUC[hp]]: return rows + [(str(n), t, VN[vao], 'về đúng pin xuất phát, vào từ đầu&nbsp;−', '', 'kin')], qua, 'kin', None
            raise SystemExit('ví dụ có pin lạ')
        if vao not in CANH[l][hg].split(): return rows + [(str(n), t + ', hướng %d' % hg, VN[vao], 'cạnh %s không có đầu dây' % VN[vao], '', 'E1')], qua, 'E1', (c, h)
        ghi = 'có đầu dây, nối được'
        if l == 'den': ghi += '; <code>CoDen = 1</code>'
        if l == 'led': ghi += '; vào đúng đầu&nbsp;+, <code>CoDen = 1</code>' if CUC[hg] == vao else '; vào ngược, <code>LedNguoc = 1</code>'
        if l == 'diot': ghi += '; vào đúng đầu&nbsp;+, đi qua được' if CUC[hg] == vao else '; vào ngược, <code>DiotNguoc = 1</code>'
        if l == 'congtac': ghi += '; đang bật'
        ra = next(x for x in CANH[l][hg].split() if x != vao)
        rows.append((str(n), t + ', hướng %d' % hg, VN[vao], ghi, VN[ra], 'di')); c, h, vao = c + DI[ra][0], h + DI[ra][1], DOI[ra]
