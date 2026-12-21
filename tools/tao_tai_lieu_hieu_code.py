# Tạo tài liệu "Hiểu code Điện Đóm" (tai_lieu/HIEU_CODE_DIEN_DOM.html) từ Đóm.json.
# Phần đầu viết tay (cách GDevelop chạy, bản đồ game, sơ đồ các luồng chính, ví dụ chạy tay màn 1, hỏi đáp).
# Phần cuối tự sinh: dịch TỪNG event, điều kiện, hành động của mọi trang sang câu tiếng Việt, đánh số giống thứ tự trong GDevelop.
# Chạy lại mỗi khi sửa code: python -I -X utf8 tools/tao_tai_lieu_hieu_code.py
import html, json, re, sys

sys.path.insert(0, 'tools/noidung')
d = json.load(open('Đóm.json', encoding='utf8'))
OUT = 'tai_lieu/HIEU_CODE_DIEN_DOM.html'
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


DEM = {'ev': 0, 'dk': 0, 'hd': 0}


def ve(evs, so=()):
    out = []
    for k, e in enumerate(evs):
        t = e['type'].split('::')[-1]; s = so + (k + 1,); nhan = '.'.join(map(str, s))
        tat = ' tat' if e.get('disabled') else ''
        if t == 'Comment':
            out.append('<div class="cm">💬 %s</div>' % e_(e.get('comment', '')).replace('\n', '<br>')); continue
        if t == 'Group':
            out.append('<details class="nhom" open><summary><span class="so">%s</span> NHÓM: %s</summary>%s</details>' % (nhan, e_(e['name']), ve(e.get('events', []), s))); continue
        if t == 'Link':
            out.append('<div class="ev lk"><span class="so">%s</span> 🔗 <b>CHẠY TRANG</b> <a href="#trang-%s">%s</a> ngay tại đây</div>' % (nhan, e_(re.sub(r'\W+', '-', e['target'])), e_(e['target']))); continue
        DEM['ev'] += 1
        dau = {'Standard': '', 'ForEach': 'LẶP QUA TỪNG %s (mỗi lần chỉ xét một cái): ' % ob(e.get('objectsToPick', '')),
               'Repeat': 'LẶP LẠI %s LẦN: ' % ma(e.get('repeatExpression', '')), 'While': 'CHỪNG NÀO còn đúng: '}.get(t, t + ': ')
        dks = e.get('conditions', []); hds = e.get('actions', []); wh = e.get('whileConditions', [])
        DEM['dk'] += len(dks) + len(wh); DEM['hd'] += len(hds)
        trai = ''
        if wh: trai += '<div class="nhan">CHỪNG NÀO</div><ol>' + ''.join('<li>%s</li>' % cau_dk(i) for i in wh) + '</ol><div class="nhan">thì lặp lại, mỗi vòng xét thêm</div>'
        trai += ('<div class="nhan">NẾU</div><ol>' + ''.join('<li>%s</li>' % cau_dk(i) for i in dks) + '</ol>') if dks else '<div class="nhan luon">LUÔN CHẠY</div><div class="nho">(không có điều kiện)</div>'
        phai = ('<div class="nhan">THÌ</div><ol>' + ''.join('<li>%s</li>' % hd(i['type']['value'], i['parameters']) for i in hds) + '</ol>') if hds else '<div class="nho">(không có hành động, chỉ để chứa event con)</div>'
        con = ve(e.get('events', []), s)
        out.append('<div class="ev%s"><div class="dau"><span class="so">%s</span> %s%s</div><div class="hai"><div class="tr">%s</div><div class="ph">%s</div></div>%s</div>' % (
            tat, nhan, dau, ' <i>(đang tắt, không chạy)</i>' if tat else '', trai, phai, ('<div class="con">%s</div>' % con) if con else ''))
    return ''.join(out)


# ---------- thứ tự trang ----------
SC = next(x for x in d['externalEvents'] if x['name'] == 'Sự kiện chung các màn')['events']
THU_TU = [e['target'] for e in SC if e['type'].endswith('Link')]
VIEC = {}
for i, e in enumerate(SC):
    if e['type'].endswith('Link') and i > 0 and SC[i - 1]['type'].endswith('Comment'):
        VIEC[e['target']] = SC[i - 1]['comment'].split(':', 1)[-1].strip() if ':' in SC[i - 1]['comment'][:40] else SC[i - 1]['comment']


def dem(evs):
    n = 0
    for e in evs:
        if not e['type'].endswith(('Comment', 'Group', 'Link')): n += 1
        n += dem(e.get('events', []))
    return n


# ---------- hình: bảng mạch màn 1 và đường đi của dòng điện ----------
CANH = {'day_thang': {0: 'trai phai', 1: 'tren duoi'}, 'den': {0: 'tren duoi', 1: 'trai phai'}, 'congtac': {0: 'trai phai', 1: 'tren duoi'},
        'day_goc': {0: 'duoi phai', 1: 'duoi trai', 2: 'tren trai', 3: 'tren phai'}}
for l in ('pin', 'diot', 'led'): CANH[l] = {0: 'tren duoi', 1: 'trai phai', 2: 'tren duoi', 3: 'trai phai'}
DI = {'tren': (0, -1), 'duoi': (0, 1), 'trai': (-1, 0), 'phai': (1, 0)}
DOI = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}
CUC = {0: 'tren', 1: 'phai', 2: 'duoi', 3: 'trai'}
VN = {'tren': 'trên', 'duoi': 'dưới', 'trai': 'trái', 'phai': 'phải'}
TEN = {'day_goc': 'dây cong', 'day_thang': 'dây thẳng', 'pin': 'pin', 'den': 'bóng đèn', 'congtac': 'công tắc', 'diot': 'điốt', 'led': 'đèn LED', 'o_khoa': 'ô cấm'}
from man_moi import MAN
M1 = MAN[1]
DAP1 = {(c, h): (l, hg) for l, c, h, hg in M1['DapAn']}
KHOA1 = {(c, h) for l, c, h, hg, *_ in M1['CoSan'] if l == 'o_khoa'}


def ve_bang(dap, khoa, buoc=None, o_sang=None, rong=8, cao=5, o=44):
    W, H = rong * o + 20, cao * o + 20
    s = ['<svg viewBox="0 0 %d %d" class="bang">' % (W, H)]
    for c in range(rong):
        for h in range(cao):
            x, y = 10 + c * o, 10 + h * o
            s.append('<rect x="%d" y="%d" width="%d" height="%d" class="%s"/>' % (x, y, o, o, 'okhoa' if (c, h) in khoa else 'o'))
            if (c, h) in khoa: s.append('<path d="M%d %d L%d %d M%d %d L%d %d" class="x"/>' % (x + 10, y + 10, x + o - 10, y + o - 10, x + o - 10, y + 10, x + 10, y + o - 10))
            if o_sang and (c, h) == o_sang: s.append('<rect x="%d" y="%d" width="%d" height="%d" class="sang"/>' % (x + 2, y + 2, o - 4, o - 4))
    for (c, h), (l, hg) in dap.items():
        cx, cy = 10 + c * o + o / 2, 10 + h * o + o / 2
        for ca in CANH[l][hg].split():
            dx, dy = DI[ca]; s.append('<line x1="%g" y1="%g" x2="%g" y2="%g" class="day"/>' % (cx, cy, cx + dx * o / 2, cy + dy * o / 2))
        if l == 'pin':
            dx, dy = DI[CUC[hg]]
            s.append('<rect x="%g" y="%g" width="16" height="24" class="pin"/>' % (cx - 8, cy - 12))
            s.append('<text x="%g" y="%g" class="cuc">+</text>' % (cx + dx * 9, cy + dy * 9 + 4))
        elif l == 'den': s.append('<circle cx="%g" cy="%g" r="10" class="den"/>' % (cx, cy))
        elif l == 'congtac': s.append('<rect x="%g" y="%g" width="18" height="10" class="ct"/>' % (cx - 9, cy - 5))
    if buoc:
        for n, (c, h) in enumerate(buoc, 1):
            s.append('<circle cx="%g" cy="%g" r="9" class="buoc"/><text x="%g" y="%g" class="sob">%d</text>' % (10 + c * o + o - 11, 10 + h * o + 11, 10 + c * o + o - 11, 10 + h * o + 15, n))
    s.append('</svg>'); return ''.join(s)


def di_tay(dap):  # chạy tay thuật toán đi dây, trả về các bước
    (pc, ph), (_, hp) = next((k, v) for k, v in dap.items() if v[0] == 'pin')
    rows = []; c, h = pc + DI[CUC[hp]][0], ph + DI[CUC[hp]][1]; vao = DOI[CUC[hp]]; buoc = []
    rows.append(('0', 'pin (%d,%d)' % (pc, ph), 'đầu + ở cạnh %s' % VN[CUC[hp]], '—', 'đi sang ô (%d,%d), vào ô đó từ cạnh %s' % (c, h, VN[vao]), 'di'))
    n = 0
    while True:
        n += 1; l, hg = dap[(c, h)]; buoc.append((c, h))
        if l == 'pin':
            rows.append((str(n), 'ô (%d,%d): pin xuất phát' % (c, h), 'vào từ cạnh %s' % VN[vao], '—', 'vào pin từ đầu − (đối diện đầu +) → về tới pin', 'kin')); break
        ra = [x for x in CANH[l][hg].split() if x != vao][0]
        c2, h2 = c + DI[ra][0], h + DI[ra][1]
        them = ' · CoDen = 1' if l in ('den', 'led') else ''
        rows.append((str(n), 'ô (%d,%d): %s, hướng %d' % (c, h, TEN[l], hg), 'vào từ cạnh %s (có đầu dây ✓)' % VN[vao], VN[ra], 'sang ô (%d,%d)%s' % (c2, h2, them), 'di'))
        c, h, vao = c2, h2, DOI[ra]
    return rows, buoc


ROWS1, BUOC1 = di_tay(DAP1)

# ---------- phần viết tay ----------
P = []
def A(s): P.append(s)

A('''<section id="p0"><h1>Hiểu code game Điện Đóm, từ tổng quát tới từng dòng</h1>
<p class="lead">Tài liệu này giúp bạn đọc hiểu code của Điện Đóm trong GDevelop 5.6 để đi báo cáo. Đi theo ba tầng, giống xem bản đồ: <b>nhìn cả nước → nhìn một thành phố → nhìn từng con phố</b>. Đọc xong tầng nào thì tự trả lời được câu hỏi của tầng đó rồi mới đọc tiếp.</p>
<div class="tang">
<div><b>Tầng 1 · Bức tranh lớn</b><br>Phần 1–2. Game gồm những màn hình nào, chạy theo vòng lặp ra sao, code nằm ở đâu.<br><i>Tự hỏi: "Bấm CHƠI thì game đi qua những scene nào?"</i></div>
<div><b>Tầng 2 · Các luồng chính</b><br>Phần 3–5. Dữ liệu một màn, kéo thả, KIỂM TRA mạch, gợi ý, thắng và sao, có sơ đồ và ví dụ chạy tay.<br><i>Tự hỏi: "Bấm KIỂM TRA thì code làm gì, theo thứ tự nào?"</i></div>
<div><b>Tầng 3 · Từng dòng code</b><br>Phần 7. Mọi event của game được dịch sang câu tiếng Việt, đánh số y như thứ tự trong GDevelop.<br><i>Tự hỏi: "Dòng này nghĩa là gì, vì sao nó cần?"</i></div></div>
<h3>Cách học nhanh nhất (đã chọn lọc từ các cách đọc code được khuyên nhiều nhất)</h3>
<ol>
<li><b>Đi từ cửa vào, không đọc từ trên xuống.</b> Bắt đầu từ chỗ game bắt đầu (scene Menu) rồi lần theo đúng một hành động thật, ví dụ "bấm KIỂM TRA ở màn 1", đi hết từ đầu tới cuối.</li>
<li><b>Chỉ đọc phần cần cho câu hỏi đang có.</b> Không cố hiểu 610 event cùng lúc. Mỗi lần chọn một trang (ví dụ "Kéo thả"), đọc chú thích 💬 trước, rồi mới đọc event.</li>
<li><b>Chạy tay bằng giấy bút.</b> Phần 4.3 có bảng chạy tay thuật toán kiểm tra mạch màn 1 từng bước. Tự làm lại cho màn 2 trên giấy là sẽ nhớ rất lâu.</li>
<li><b>Vừa đọc vừa mở GDevelop.</b> Số thứ tự ở Phần 7 (vd <span class="so">1.3.2</span>) là vị trí event: event thứ 1 → event con thứ 3 → event con thứ 2. Mở đúng trang trong GDevelop và đối chiếu.</li>
<li><b>Tự giảng lại.</b> Sau mỗi phần, nói to 2–3 câu giải thích cho người khác (hoặc cho cái gối). Chỗ nào nói không trôi là chỗ chưa hiểu, quay lại đọc.</li>
<li><b>Dùng bot làm "bài kiểm tra".</b> Các bot trong <code>_x/bot/</code> chơi thử game và báo ĐẠT/SAI, cho thấy mỗi luật được kiểm tra ra sao.</li></ol>
<p class="nho">Rê chuột lên tên biến (gạch chấm) để xem biến đó nghĩa là gì, lấy từ <code>tai_lieu/BANG_BIEN.md</code>.</p></section>''')

A('''<section id="p1"><h2>Phần 1. GDevelop chạy thế nào (10 phút)</h2>
<div class="the2">
<div class="the"><h4>Scene = một màn hình</h4>Menu, bản đồ làng (ChonLevel), 20 màn chơi (Level1…Level20), Sổ tay (SoTay), cảnh truyện (CotTruyen). Mỗi scene có vật (object) và các dòng event riêng.</div>
<div class="the"><h4>Object và instance</h4><b>Object</b> là "khuôn", ví dụ <code>LinhKien</code> (mọi món trên bảng). <b>Instance</b> là từng cái thật đặt trên màn hình. Màn 1 có nhiều instance LinhKien: pin, bóng đèn, các dây…</div>
<div class="the"><h4>Biến = ô nhớ có tên</h4>Ba tầng: <b>toàn cục</b> (cả game nhớ, vd <code>MoKhoa</code>), <b>của scene</b> (mất khi rời scene, vd <code>KetQua</code>), <b>của từng vật</b> (mỗi instance một bản, vd <code>LinhKien.Huong</code>). Biến có thể là số, chữ, hay cấu trúc lồng nhau (vd <code>DuLieuLevel.L1.Ten</code>).</div>
<div class="the"><h4>Event = NẾU … THÌ …</h4>Bên trái là <b>điều kiện</b>, bên phải là <b>hành động</b>. Mọi điều kiện đúng thì làm mọi hành động. Không có điều kiện thì luôn làm.</div></div>
<h3>1.1 Vòng lặp khung hình: "đọc từ trên xuống, 60 lần mỗi giây"</h3>
<div class="flow ngang"><div class="b">Khung hình bắt đầu</div><div class="mt">→</div><div class="b">Chạy event 1, 2, 3… từ trên xuống dưới</div><div class="mt">→</div><div class="b">Vẽ màn hình</div><div class="mt">→</div><div class="b">Khung hình sau (≈ 1/60 giây)</div><div class="mt">↺</div></div>
<p>Vì vậy <b>thứ tự event rất quan trọng</b>: event ở trên chạy trước. Ví dụ trong một khung hình, trang "Nút bấm" (bấm KIỂM TRA) chạy trước ba trang "Kiểm tra mạch", nên ngay khung hình đó đã có kết quả.</p>
<h3>1.2 Một event trông thế nào</h3>
<div class="ev"><div class="dau"><span class="so">ví dụ</span></div><div class="hai"><div class="tr"><div class="nhan">NẾU</div><ol><li>vừa nhả nút chuột trái</li><li>chuột đang nằm trên <b class="ob">NutKiemTra</b></li></ol></div><div class="ph"><div class="nhan">THÌ</div><ol><li><code>YeuCauKiemTra</code> đặt bằng <code>1</code></li></ol></div></div></div>
<p>Đọc là: <i>"Nếu vừa thả chuột trên nút KIỂM TRA thì ghi nhớ là người chơi muốn kiểm tra."</i> Trang khác thấy <code>YeuCauKiemTra = 1</code> thì bắt đầu kiểm tra mạch. Đây là cách các trang "nói chuyện" với nhau: <b>qua biến</b>.</p>
<h3>1.3 Event con (lồng bên trong)</h3>
<p>Event con chỉ chạy khi event cha đúng, và chạy <b>sau</b> hành động của cha. Giống "nếu trời mưa → (mang ô; và nếu gió to → mặc áo mưa)".</p>
<h3>1.4 Chọn vật (picking) — điều quan trọng nhất cần hiểu</h3>
<p>Điều kiện về object <b>lọc</b> ra những instance thoả mãn, và các hành động sau chỉ áp lên những instance đó. Ví dụ:</p>
<div class="ev"><div class="hai"><div class="tr"><div class="nhan">NẾU</div><ol><li>có <b class="ob">LinhKien</b> mà chữ trong biến <code>Loai</code> = <code>"den"</code></li></ol></div><div class="ph"><div class="nhan">THÌ</div><ol><li>tô màu <b class="ob">LinhKien</b> thành xám</li></ol></div></div></div>
<p>Chỉ <b>bóng đèn</b> bị tô xám, dây và pin không bị gì. Không có điều kiện lọc thì hành động áp lên <b>tất cả</b> LinhKien. Trong code Điện Đóm, kiểu "chọn ô theo cột, hàng" (<code>LinhKien.Cot = DiCot</code> và <code>LinhKien.Hang = DiHang</code>) dùng rất nhiều: nghĩa là "lấy món đang nằm ở ô đó".</p>
<h3>1.5 Các loại event có trong game</h3>
<table><tr><th>Loại</th><th>Nghĩa</th><th>Số lượng</th></tr>
<tr><td>Thường (Standard)</td><td>NẾU … THÌ …</td><td>531</td></tr>
<tr><td>Chú thích (Comment) 💬</td><td>Ghi chú tiếng Việt, không chạy</td><td>220</td></tr>
<tr><td>Nhóm (Group)</td><td>Gom event cho gọn, giống thư mục</td><td>59</td></tr>
<tr><td>Link 🔗</td><td>"Chạy trang External Events kia ngay tại đây"</td><td>47</td></tr>
<tr><td>Lặp từng vật (For each)</td><td>Xét lần lượt từng instance, mỗi lần một cái</td><td>19</td></tr>
<tr><td>Lặp N lần (Repeat)</td><td>Chạy event con N lần liền</td><td>14</td></tr>
<tr><td>Lặp khi còn đúng (While)</td><td>Lặp chừng nào điều kiện còn đúng (dùng cho "đi dọc dây")</td><td>1</td></tr></table>
<h3>1.6 External Events, External Layout, Trigger once, Timer, Tween</h3>
<ul>
<li><b>External Events</b>: một trang event không thuộc scene nào, scene khác "Link" tới để dùng chung. Điện Đóm có 25 trang như vậy, 20 màn dùng chung.</li>
<li><b>External Layout</b>: một bản bố trí vật đặt sẵn, tạo ra bằng một hành động. <code>L1</code>… <code>L20</code> là mạch có sẵn lúc vào màn, <code>L1_Dung</code>… là lời giải (phím F2 khi thử), <code>L12_SoDo</code>… là sơ đồ kí hiệu.</li>
<li><b>Trigger once</b>: chỉ chạy một lần lúc điều kiện vừa đúng, không lặp lại mỗi khung hình.</li>
<li><b>Timer (đồng hồ)</b>: đếm giây kể từ lúc "cho chạy lại từ 0". Dùng để hẹn giờ (vd 1,2 giây sau khi mạch sáng thì hiện bảng thắng).</li>
<li><b>Tween</b>: tự đổi dần một giá trị (vị trí, cỡ, biến) trong một khoảng thời gian, cho chuyển động mượt.</li>
<li><b>Bộ nhớ máy (Storage)</b>: lưu tiến trình (màn đã mở, số sao, âm lượng) để tắt game mở lại vẫn còn.</li></ul>
<h3>1.7 Đọc biểu thức (phần chữ tím trong code)</h3>
<table><tr><th>Viết trong code</th><th>Nghĩa</th></tr>
<tr><td><code>DuLieuLevel[MaMan].Khay</code></td><td>vào biến cấu trúc: <code>[...]</code> lấy con theo tên nằm trong biến khác (MaMan = "L7" thì là <code>DuLieuLevel.L7.Khay</code>)</td></tr>
<tr><td><code>LinhKien.Huong</code> · <code>LinhKien.X()</code></td><td>biến <code>Huong</code> của vật LinhKien đang được chọn · vị trí X của nó (cũng có <code>Y()</code>, <code>Width()</code>, <code>Height()</code>, <code>ScaleX()</code>)</td></tr>
<tr><td><code>"L" + ToString(LevelHienTai)</code></td><td>ghép chữ: số 7 đổi thành chữ "7", ghép thành "L7"</td></tr>
<tr><td><code>CursorX()</code>, <code>CursorY()</code></td><td>vị trí chuột</td></tr>
<tr><td><code>mod(a, b)</code> · <code>floor(x)</code> · <code>round</code>, <code>ceil</code></td><td>số dư của a chia b · làm tròn xuống · làm tròn / làm tròn lên</td></tr>
<tr><td><code>min</code>, <code>max</code>, <code>clamp(x, a, b)</code>, <code>abs</code></td><td>nhỏ nhất, lớn nhất, ép x nằm trong [a, b], giá trị tuyệt đối</td></tr>
<tr><td><code>sin(TimeFromStart() * 2)</code></td><td>số dao động lên xuống theo thời gian: dùng cho Đóm bay lơ lửng, nút "thở"</td></tr>
<tr><td><code>TimeDelta()</code></td><td>thời gian của một khung hình (≈ 0,016 giây): cộng dồn để đếm giây, chạy băng chuyền</td></tr>
<tr><td><code>TimerElapsedTime("vao")</code></td><td>số giây đồng hồ "vao" đã chạy</td></tr>
<tr><td><code>VariableChildCount(ThuTuKhay)</code></td><td>số phần tử trong biến danh sách / cấu trúc</td></tr>
<tr><td><code>RandomFloat(1)</code></td><td>số ngẫu nhiên từ 0 đến 1 (xáo băng chuyền)</td></tr>
<tr><td><code>NewLine()</code>, <code>SubStr</code>, <code>StrFind</code>, <code>StrLength</code></td><td>xuống dòng, cắt chữ, tìm chữ, độ dài chữ</td></tr></table></section>''')

# Phần 2 bản đồ
hang = ''.join('<tr><td>%d</td><td><a href="#trang-%s">%s</a></td><td>%s</td><td>%d</td></tr>' % (
    i + 1, re.sub(r'\W+', '-', t), e_(t), e_(VIEC.get(t, '')), dem(next(x for x in d['externalEvents'] if x['name'] == t)['events'])) for i, t in enumerate(THU_TU))
A('''<section id="p2"><h2>Phần 2. Bản đồ cả game</h2>
<h3>2.1 Các scene và đường đi giữa chúng</h3>
<svg viewBox="0 0 860 300" class="sodo">
<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#555"/></marker></defs>
<g class="nut"><rect x="10" y="120" width="150" height="56" rx="10"/><text x="85" y="145">Menu</text><text x="85" y="163" class="n">CHƠI · SỔ TAY · TRUYỆN</text></g>
<g class="nut"><rect x="220" y="20" width="140" height="56" rx="10"/><text x="290" y="45">CotTruyen</text><text x="290" y="63" class="n">video truyện</text></g>
<g class="nut"><rect x="220" y="120" width="140" height="56" rx="10"/><text x="290" y="145">ChonLevel</text><text x="290" y="163" class="n">bản đồ làng 20 nhà</text></g>
<g class="nut chinh"><rect x="450" y="120" width="160" height="56" rx="10"/><text x="530" y="145">Level1 … Level20</text><text x="530" y="163" class="n">màn chơi</text></g>
<g class="nut"><rect x="450" y="230" width="160" height="56" rx="10"/><text x="530" y="255">SoTay</text><text x="530" y="273" class="n">Sổ tay kiến thức</text></g>
<g class="nut"><rect x="690" y="20" width="150" height="56" rx="10"/><text x="765" y="45">CotTruyen</text><text x="765" y="63" class="n">sau màn 5,10,15,20</text></g>
<path d="M160 135 L218 60" class="mui"/><text x="150" y="88" class="nh">lần đầu bấm CHƠI</text>
<path d="M290 76 L290 118" class="mui"/><text x="296" y="102" class="nh">xem xong</text>
<path d="M160 150 L218 150" class="mui"/>
<path d="M360 148 L448 148" class="mui"/><text x="368" y="140" class="nh">bấm một nhà</text>
<path d="M530 176 L530 228" class="mui"/><text x="536" y="205" class="nh">chạm Đóm (đè lên)</text>
<path d="M610 130 L688 60" class="mui"/><text x="630" y="88" class="nh">thắng lần đầu (đè lên)</text>
<path d="M85 176 L85 258 L448 258" class="mui"/><text x="150" y="250" class="nh">nút Sổ tay</text></svg>
<p><b>"Chuyển scene"</b> đóng hẳn scene cũ. <b>"Mở đè lên"</b> (Push) chỉ tạm dừng scene dưới: đang chơi mở Sổ tay rồi QUAY LẠI thì mạch đang lắp còn nguyên.</p>
<h3>2.2 Một màn chơi được ghép từ đâu</h3>
<div class="flow"><div class="b">Scene <b>Level7</b>: chỉ có 2 dòng: đặt <code>LevelHienTai = 7</code>, chạy video nền, rồi 🔗 Link "Sự kiện chung các màn"</div><div class="mt">↓</div>
<div class="b">Trang <b>Sự kiện chung các màn</b>: chú thích hướng dẫn, các BẢNG (biến, hướng xoay, mã kết quả), nhạc nền, rồi 25 dòng 🔗 Link theo đúng thứ tự dưới đây</div><div class="mt">↓</div>
<div class="b">Mọi luật chơi dùng chung đọc dữ liệu riêng của màn từ <code>DuLieuLevel["L7"]</code> và vật đặt sẵn từ External Layout <code>L7</code></div></div>
<p><b>Ý chính để nói với thầy:</b> 20 màn <b>dùng chung một bộ luật</b>, mỗi màn chỉ khác ở <b>dữ liệu</b>. Sửa luật một chỗ là cả 20 màn đổi theo; thêm màn mới chỉ cần thêm dữ liệu, không phải chép code.</p>
<h3>2.3 25 trang chạy lần lượt mỗi khung hình</h3>
<table><tr><th>#</th><th>Trang (External Events)</th><th>Làm gì</th><th>Số event</th></tr>%s</table>
<p class="nho">Thứ tự Link là thứ tự chạy trong một khung hình. Ví dụ "Kéo thả" chạy trước "Kiểm tra mạch", "Cuối khung hình" luôn ở cuối để xoá các cờ một-khung-hình.</p></section>''' % hang)

# Phần 3 dữ liệu
huong = '''<table><tr><th>Món</th><th>Huong 0</th><th>Huong 1</th><th>Huong 2</th><th>Huong 3</th></tr>
<tr><td>Dây thẳng, công tắc</td><td>ngang ─</td><td>dọc │</td><td colspan=2>(chỉ 2 hướng)</td></tr>
<tr><td>Bóng đèn</td><td>dọc</td><td>ngang</td><td colspan=2>(chỉ 2 hướng)</td></tr>
<tr><td>Dây cong</td><td>┌ dưới + phải</td><td>┐ dưới + trái</td><td>┘ trên + trái</td><td>└ trên + phải</td></tr>
<tr><td>Pin, điốt, LED</td><td>dọc, + ở trên</td><td>ngang, + bên phải</td><td>dọc, + ở dưới</td><td>ngang, + bên trái</td></tr></table>'''
A('''<section id="p3"><h2>Phần 3. Dữ liệu: game "nhớ" những gì</h2>
<h3>3.1 Bảng mạch 8 cột × 5 hàng</h3>
<div class="hai2"><div>%s</div><div>
<p>Mỗi ô 96 px. Ô ở cột <code>c</code>, hàng <code>h</code> (đếm từ 0) có góc trên trái tại:</p>
<p class="cong">x = 40 + 96 × c &nbsp;&nbsp; y = 60 + 96 × h</p>
<p>Hình bên là màn 1: khung 3×3 ở giữa, mọi ô ngoài khung là <b>ô cấm</b> (dấu X, đợt 37). Mỗi món là một instance của object <b class="ob">LinhKien</b> với các biến riêng:</p>
<ul><li><code>Loai</code>: pin, den, congtac, diot, led, day_thang, day_goc, o_khoa</li><li><code>Cot</code>, <code>Hang</code>: ô đang nằm</li><li><code>Huong</code>: hướng xoay (bảng dưới)</li><li><code>CoDinh</code>: 1 = có sẵn, không gỡ, không xoay</li><li><code>CanhHo.tren/phai/duoi/trai</code>: cạnh nào có đầu dây</li><li><code>CanhCucCong</code>: cạnh có đầu + (pin, điốt, LED)</li><li><code>QuaMach</code>: 1 = dòng điện đi qua món này lúc kiểm tra</li></ul></div></div>
<h3>3.2 Hướng xoay (biến Huong): mỗi lần xoay, Huong tăng 1</h3>%s
<p>Trang <a href="#trang-Hình-và-cạnh-nối">Hình và cạnh nối</a> đọc <code>Loai</code> + <code>Huong</code> để biết cạnh nào có đầu dây (<code>CanhHo</code>) và chọn hình vẽ. Thuật toán kiểm tra mạch chỉ cần <code>CanhHo</code> và <code>CanhCucCong</code>, không cần biết hình.</p>
<h3>3.3 Dữ liệu từng màn: biến toàn cục DuLieuLevel</h3>
<div class="cay"><b>DuLieuLevel</b><ul><li><b>L1</b> … <b>L20</b> (một màn)<ul>
<li><code>Ten</code>, <code>MoDau</code>, <code>QuaMan</code>: tên nhà, câu Đóm nói lúc vào màn và lúc qua màn</li>
<li><code>Khay</code>: số đồ của từng loại trong khay (vd <code>Khay.day_thang = 1</code>)</li>
<li><code>DapAn</code>: đáp án (loại, cột, hàng, hướng từng ô) — chỉ dùng cho phím test và màn 1 tự xoay</li>
<li><code>Can</code>: số đèn / LED / điốt / công tắc phải có trên vòng mạch (đợt 37)</li>
<li><code>DungHet</code>: luật dùng khay ("tat_ca" phải dùng hết, "linh_kien" phải dùng hết linh kiện)</li>
<li><code>ThoiGian</code>: số giây để giữ ★2 · <code>CoKim</code>, <code>KhongXoay</code>, <code>TuXoay</code>, <code>BangChuyen</code>, <code>SoDo</code>…: luật riêng của màn</li>
<li><code>SoTayNoiDung</code>, <code>TrangSoTay</code>: điều học được, trang Sổ tay mở ra</li></ul></li></ul>
<b>DungCu</b>: tên từng món (<code>Ten</code>, <code>TenThuong</code>), hình kí hiệu, màn bắt đầu vẽ bằng kí hiệu · <b>ThuTuKhay</b>: thứ tự các loại trong khay · <b>Sao</b>: số sao từng màn · <b>MoKhoa</b>: màn cao nhất đã mở.</div>
<p>Dữ liệu này không gõ tay trong GDevelop mà sinh từ file Excel của nhóm: <code>tools/excel_15_level.py</code> → <code>tools/noidung/man_moi.py</code> → <code>tools/ap_loi_thoai.py</code> ghi vào <code>Đóm.json</code>.</p></section>''' % (ve_bang(DAP1, KHOA1), huong))

# Phần 4 luồng chính
buoc_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><code>%s</code></td></tr>' % r for r in ROWS1)
A('''<section id="p4"><h2>Phần 4. Các luồng chính (có sơ đồ)</h2>
<h3>4.1 Vào màn (trang Khởi tạo, chạy 1 lần lúc scene bắt đầu)</h3>
<div class="flow"><div class="b">Scene LevelN đặt <code>LevelHienTai = N</code></div><div class="mt">↓</div>
<div class="b"><code>MaMan = "L" + N</code>; đọc luật của màn từ <code>DuLieuLevel[MaMan]</code> (số đồ trong khay, có kìm không, xoay được không, thời gian ★2…)</div><div class="mt">↓</div>
<div class="b">Vẽ lưới 40 ô (Repeat 40 lần: ô thứ <code>DemO</code> ở cột <code>DemO mod 8</code>, hàng <code>floor(DemO / 8)</code>)</div><div class="mt">↓</div>
<div class="b">Tạo khay: đi lần lượt <code>ThuTuKhay</code>, loại nào còn số lượng thì thành một ô khay (màn 5, 10, 15 thì thành băng chuyền)</div><div class="mt">↓</div>
<div class="b">Tạo mạch có sẵn từ External Layout <code>L<i>N</i></code> (pin, đèn, dây, ô cấm…)</div><div class="mt">↓</div>
<div class="b">Mỗi món có <code>CanCapNhat = 1</code> → trang <i>Hình và cạnh nối</i> tính <code>CanhHo</code>, <code>CanhCucCong</code>, chọn hình</div></div>
<h3>4.2 Kéo thả (trang Kéo thả), xoay (Xoay vật), gỡ (Kìm gỡ vật)</h3>
<div class="flow"><div class="b">Nhấn chuột vào ô khay còn đồ → nhớ chỗ bấm (<code>ChoNhacKhoiKhay = 1</code>), <b>chưa</b> lấy ra</div><div class="mt">↓ kéo đi quá 10 px</div>
<div class="b">Tạo một LinhKien mới theo loại của ô khay, <code>DangBiKeo = 1</code>, đi theo chuột mỗi khung hình</div><div class="mt">↓ thả chuột</div>
<div class="b">Tính ô dưới chuột (<code>OThaCot</code>, <code>OThaHang</code>). Ô nằm trong bảng, không phải ô cấm, chưa có vật → đặt vào, trừ 1 trong khay. Không hợp lệ → trả về khay.</div><div class="mt">↓</div>
<div class="b"><code>CanCapNhat = 1</code> → tính lại cạnh; <code>TatDen = 1</code> → tắt đèn (mạch đã đổi, phải KIỂM TRA lại)</div></div>
<p><b>Xoay:</b> chuột phải (hoặc phím R) lên món người chơi lắp → <code>Huong</code> tăng 1 (quay vòng 0→1→…), tính lại cạnh. <b>Kìm:</b> kéo cái kìm thả lên món → món về khay (món có sẵn thì lắc, Đóm nhắc). <b>Công tắc:</b> chạm nhanh để bật/tắt (<code>Bat</code>).</p>

<h3>4.3 KIỂM TRA mạch: thuật toán "đi dọc dây" (trái tim của game)</h3>
<p>Ý tưởng giống đặt ngón tay ở cực + của pin rồi lần theo dây: mỗi bước sang một ô, xem dây ở ô đó có nối vào từ phía mình đi tới không, rồi đi ra phía đầu dây còn lại. Về được tới đầu − của pin là <b>mạch kín</b>.</p>
<div class="flow"><div class="b xanh">Bấm KIỂM TRA → <code>YeuCauKiemTra = 1</code> (trang Nút bấm)</div><div class="mt">↓</div>
<div class="b"><b>Bước 1 · Bắt đầu</b>: xoá kết quả cũ (<code>KetQua = ""</code>, <code>QuaMach = 0</code> …), đếm số món người chơi đã lắp, bật <code>DangKiemTra = 1</code></div><div class="mt">↓</div>
<div class="b"><b>Bước 2 · Đi dây chính</b>: tìm pin → đi sang ô sát đầu + → <b>While</b> (chừng nào <code>TrangThaiDi = "di"</code>): lấy món ở ô <code>(DiCot, DiHang)</code>; không có món hoặc không có đầu dây ở <code>CanhVao</code> → <code>"E1"</code> (hở); gặp pin khác → <code>"THUA_NGUON"</code>; về pin từ đầu − → <code>"kin"</code>; còn lại tìm <code>CanhRa</code>, đi sang ô kế bên. Dọc đường ghi lại: qua đèn (<code>CoDen</code>), LED/điốt ngược, công tắc tắt, đánh dấu <code>QuaMach = 1</code>.</div><div class="mt">↓</div>
<div class="b"><b>Bước 3 · Kết luận</b>: chọn MỘT mã <code>KetQua</code> theo thứ tự ưu tiên (bảng 4.4)</div><div class="mt">↓</div>
<div class="b xanh"><b>Đóm thông báo</b>: nói câu theo mã, nháy viền đỏ ô lỗi, đếm lần sai; <code>OK</code> thì đèn sáng → 1,2 giây sau trang <i>Thắng màn</i> hiện bảng thắng</div></div>
<p>Cả ba bước chạy trong <b>cùng một khung hình</b> (vì nằm liền nhau theo thứ tự Link), nên người chơi thấy kết quả ngay.</p>
<h4>Chạy tay màn 1 (lời giải đúng)</h4>
<div class="hai2"><div>%s<p class="nho">Số tròn = thứ tự bước đi.</p></div><div>
<table class="nho2"><tr><th>Bước</th><th>Ô / món</th><th>Đi vào</th><th>Cạnh ra</th><th>Đi tiếp</th><th>TrangThaiDi</th></tr>%s</table></div></div>
<p>8 bước, về tới pin từ đầu − → <code>TrangThaiDi = "kin"</code>. Bước 3 thấy mạch kín, có qua đèn (<code>CoDen = 1</code>), không có lỗi nào → <code>KetQua = "OK"</code>. Thử tưởng tượng ô (3,1) để trống: bước 2 không tìm thấy món → <code>"E1"</code>, ô (3,1) nháy đỏ, Đóm nói "Mạch còn hở ở ô viền đỏ…".</p>
<h3>4.4 Bậc thang chọn mã kết quả (trang Kết luận)</h3>
<p>Mỗi event chỉ chạy khi <code>KetQua</code> còn rỗng, nên <b>mã nào đứng trước thắng</b>. Thứ tự này quyết định Đóm nói lỗi nào khi mạch sai nhiều chỗ.</p>
<table><tr><th>Ưu tiên</th><th>Mã</th><th>Khi nào</th><th>Tính là sai?</th></tr>
<tr><td>1</td><td>THUA_NGUON</td><td>đi dây gặp viên pin thứ hai</td><td>có</td></tr>
<tr><td>2</td><td>E8</td><td>không có pin</td><td>có</td></tr>
<tr><td>3</td><td>E1</td><td>mạch hở (ô trống hoặc dây không khớp)</td><td>có</td></tr>
<tr><td colspan=4 class="giua">— từ đây trở xuống: mạch đã kín —</td></tr>
<tr><td>4</td><td>NGUOC_PIN / NGUOC_DAY</td><td>dòng điện đi ngược vào LED / điốt gắn sẵn</td><td>có</td></tr>
<tr><td>5</td><td>DIOT_NGUOC</td><td>điốt ngược chiều (chặn dòng điện)</td><td>có</td></tr>
<tr><td>6</td><td>E3</td><td>về pin mà không qua đèn nào (chập mạch)</td><td>có</td></tr>
<tr><td>7</td><td>E4</td><td>LED ngược</td><td>có</td></tr>
<tr><td>8</td><td>SW_OFF</td><td>công tắc đang tắt</td><td><b>không</b></td></tr>
<tr><td>9</td><td>DEN_NGOAI / CT_NGOAI</td><td>đèn / công tắc có sẵn nằm ngoài vòng mạch</td><td>có</td></tr>
<tr><td>10</td><td>DEN_KHAY</td><td>khay còn đèn chưa lắp</td><td>có</td></tr>
<tr><td>11</td><td>THIEU</td><td>trên vòng mạch ít linh kiện hơn yêu cầu <code>Can</code> (vd lắp dây thay điốt)</td><td>có</td></tr>
<tr><td>12</td><td>KHAY_CON</td><td>màn bắt dùng hết đồ mà khay còn</td><td>có</td></tr>
<tr><td>13</td><td><b>OK</b></td><td>không có lỗi nào → thắng</td><td>—</td></tr>
<tr><td>đè lên tất cả</td><td>TRONG</td><td>người chơi chưa lắp món nào</td><td><b>không</b></td></tr></table>
<p><b>Vì sao chấm theo dòng điện chứ không so đáp án?</b> Một mạch có thể nối theo nhiều đường mà vẫn đúng về điện. So đáp án sẽ bắt sai học sinh làm đúng. Đi theo dòng điện thì đúng với bài học Vật lí lớp 7 (dòng điện đi từ cực + qua các món về cực −).</p>

<h3>4.5 Gợi ý: "Đóm đi theo dòng điện" (đợt 38)</h3>
<div class="flow"><div class="b xanh">Bấm GỢI Ý → <code>YeuCauKiemTra = 1</code> và <code>CheDoGoiY = 1</code></div><div class="mt">↓</div>
<div class="b">Chạy đúng 3 bước KIỂM TRA ở trên, nhưng ở chế độ gợi ý: đi dây <b>dừng ngay</b> ở món chặn dòng điện đầu tiên (công tắc tắt, LED/điốt ngược); không báo kết quả, không thắng; <code>CheDoGoiY = 2</code></div><div class="mt">↓</div>
<div class="b">Nhóm "Gợi ý" (trang Đóm thông báo) ghép câu theo mã: <b>chỗ nào</b> (ô viền vàng) + <b>vì sao</b> + <b>làm gì</b>. Mạch hở chia nhỏ: ô trống / món chưa nối / dẫn vào ô cấm / ra ngoài bảng / không nối vào món gắn sẵn</div><div class="mt">↓</div>
<div class="b">Mạch đúng → "Mạch ổn rồi, cậu bấm KIỂM TRA đi" (không mất sao). Chưa đúng → lần bấm đầu báo "mất 1 sao", bấm lần nữa trong 8 giây mới hiện; mỗi màn 1 lần</div></div>
<p><b>Điểm hay để nói:</b> gợi ý <b>dùng lại</b> chính thuật toán kiểm tra mạch, không phải viết thuật toán thứ hai, nên gợi ý và KIỂM TRA không bao giờ nói ngược nhau.</p>

<h3>4.6 Thắng màn và 3 sao</h3>
<div class="flow ngang"><div class="b">★1: qua màn</div><div class="b">★2: qua trong <code>ThoiGian</code> giây (thanh thời gian trên cùng)</div><div class="b">★3: không dùng gợi ý</div></div>
<p>1,2 giây sau khi đèn sáng: tính sao → lưu vào bộ nhớ máy (chỉ giữ số sao cao nhất, mở khoá màn sau) → hiện bảng thắng (Đóm cầm Sổ tay, điều vừa học, nút Màn tiếp / Chọn màn / Chơi lại). Màn 1 lần đầu: Đóm báo trang Sổ tay mới trước. Màn 5, 10, 15, 20 lần đầu: mở đè scene CotTruyen chiếu video truyện.</p>
<h3>4.7 Các phần khác</h3>
<table><tr><th>Phần</th><th>Ý chính</th></tr>
<tr><td>Băng chuyền (màn 5, 10, 15)</td><td>Các ô khay xếp thành cột chạy xuống 34 px/giây. Vị trí món = <code>105 + (BangOff + ViTri × 100) mod DaiBang − 100</code>: một con số <code>BangOff</code> tăng dần là đủ làm cả băng chạy vòng.</td></tr>
<tr><td>Kí hiệu (màn 11 trở đi)</td><td>Món đã học kí hiệu (<code>DungCu.MoKiHieu</code> &lt; màn đang chơi) được vẽ bằng kí hiệu. Lần đầu: Tween thu nhỏ → đổi hình → phóng lại, hiện thẻ "… trên bản vẽ".</td></tr>
<tr><td>Sơ đồ (màn 12–14)</td><td>Khung nhỏ bên phải vẽ mạch đúng bằng kí hiệu (External Layout <code>L12_SoDo</code>…): màn 12 luôn hiện, 13 hiện 3 giây, 14 bị che 2 ô.</td></tr>
<tr><td>Đồng hồ</td><td><code>ThoiGianChoi</code> tăng theo thời gian khi đang chơi (dừng khi xem thẻ, Cài đặt, Sổ tay); thanh ngắn dần, hết thì mất ★2 nhưng vẫn chơi tiếp.</td></tr>
<tr><td>Chuyển động giao diện</td><td>Chỉ trang trí: khung trượt vào, Đóm bay lơ lửng, khung thoại nảy, chữ hiện dần… phần lớn bằng Tween.</td></tr>
<tr><td>Cài đặt</td><td>Hai thanh âm lượng, lưu vào bộ nhớ máy; khi mở thì <code>TrangThaiGame = "caidat"</code> nên mọi thao tác chơi dừng.</td></tr>
<tr><td>Trạng thái game</td><td><code>TrangThaiGame</code>: "choi" · "xemthe" · "caidat" · "thang_cho" · "sotay_moi" · "dang_xem" · "thang". Hầu hết event chơi đòi <code>TrangThaiGame = "choi"</code>, nên chỉ cần đổi một biến là "đóng băng" cả màn.</td></tr></table>
</section>''' % (ve_bang(DAP1, KHOA1, BUOC1), buoc_rows))

# Phần 5 thiết kế & kiểm thử, Phần 6 hỏi đáp
A('''<section id="p5"><h2>Phần 5. Cách nhóm giữ code dễ đọc và đúng</h2>
<ul><li><b>Chỉ dùng event</b>, không có khối JavaScript, ai biết GDevelop cũng đọc được.</li>
<li><b>Chú thích tiếng Việt</b> (220 dòng 💬) ở đầu mỗi nhóm event; ba BẢNG ở trang "Sự kiện chung các màn": bảng biến, bảng hướng xoay, bảng mã kết quả.</li>
<li><b>Một bộ luật, nhiều dữ liệu</b>: 20 màn dùng chung 25 trang; dữ liệu sinh từ Excel của nhóm bằng script.</li>
<li><b>Các trang nói chuyện qua biến cờ</b>: <code>YeuCauKiemTra</code>, <code>HienKetQua</code>, <code>CanCapNhat</code>, <code>TatDen</code>, <code>VuaThaVat</code>… Một trang bật cờ, trang sau thấy cờ thì làm, rồi tắt cờ.</li>
<li><b>Kiểm thử bằng bot</b>: chương trình mở game trong trình duyệt ẩn, tự kéo thả và bấm như người, so kết quả với mong đợi (vd <code>_x/bot/test_d38.mjs</code> thử gợi ý; <code>d36_choi.mjs</code> chơi hết 20 màn). Một công cụ mô phỏng liệt kê <b>mọi</b> cách lắp thắng của từng màn để tìm cách lắp lạ (đợt 37).</li></ul></section>''')

QA = [
    ('Game của nhóm có bao nhiêu màn, code chia thế nào?', '20 màn. Mỗi scene LevelN chỉ đặt số màn rồi Link sang trang "Sự kiện chung các màn"; trang này Link 25 trang External Events (khởi tạo, kéo thả, kiểm tra mạch, thông báo, thắng màn…). Màn nào cũng chạy chung bộ luật đó, chỉ khác dữ liệu trong biến DuLieuLevel.'),
    ('Game biết mạch đúng bằng cách nào?', 'Đi dọc dây từ cực + của pin (vòng lặp While): mỗi bước sang ô kề, kiểm tra món ở đó có đầu dây ở cạnh đi vào không, rồi đi ra cạnh còn lại. Về tới cực − của pin là mạch kín. Dọc đường ghi lại có qua đèn không, điốt/LED có ngược không, công tắc có tắt không. Bước kết luận chọn một mã kết quả theo thứ tự ưu tiên.'),
    ('Sao không so với đáp án cho dễ?', 'Vì một mạch đúng có thể đi nhiều đường. So đáp án sẽ bắt sai học sinh làm đúng. Chấm theo dòng điện đúng với kiến thức Vật lí 7. Để học sinh không đi đường quá lạ, nhóm vây ô cấm ngoài khung mạch của từng màn.'),
    ('Điốt ngược thì code phát hiện ra sao?', 'Mỗi điốt có biến CanhCucCong = cạnh có đầu +. Khi đi dây vào ô điốt, nếu cạnh đi vào (CanhVao) khác CanhCucCong thì dòng điện vào ngược → DiotNguoc = 1, ghi mã lỗi vào chính món đó để nháy đúng ô.'),
    ('Mạch có hai lỗi thì Đóm nói lỗi nào?', 'Lỗi đứng trước trong bậc thang ưu tiên (bảng 4.4). Mỗi event kết luận chỉ chạy khi KetQua còn rỗng, nên mã đầu tiên được chọn sẽ giữ. Ô nháy đỏ chọn sau khi đã có mã nên luôn khớp với câu Đóm nói.'),
    ('Gợi ý hoạt động thế nào?', 'Bấm GỢI Ý thì chạy lại chính thuật toán kiểm tra ở chế độ gợi ý: dừng ở chỗ đầu tiên dòng điện bị chặn rồi nói chỗ nào, vì sao, làm gì. Mạch đã đúng thì không mất sao. Dùng gợi ý thì mất ★3.'),
    ('Sao được tính thế nào và lưu ở đâu?', '★1 qua màn, ★2 qua trong thời gian của màn, ★3 không dùng gợi ý. Lưu vào bộ nhớ máy (Storage "DienDom") nên tắt game vẫn còn; chỉ giữ kết quả cao nhất.'),
    ('Kéo thả chống bấm nhầm thế nào?', 'Nhấn vào khay chưa lấy đồ ra ngay, phải kéo quá 10 px mới nhấc. Thả xuống ô không hợp lệ thì trả về khay. Cờ VuaThaVat chặn cú thả không bấm nhầm nút nằm dưới chuột.'),
    ('Thêm màn 21 thì phải làm gì?', 'Thêm dòng trong file Excel của nhóm (khay, đáp án, lời thoại), chạy script để sinh DuLieuLevel.L21 và External Layout L21, tạo scene Level21 chỉ có 2 dòng như các màn khác. Không phải viết luật mới.'),
    ('Làm sao biết game không lỗi?', 'Nhóm có bot tự chơi trong trình duyệt ẩn: chơi hết 20 màn, thử từng kiểu sai, thử gợi ý từng màn; và một chương trình mô phỏng đếm mọi cách lắp thắng của từng màn để tìm cách lắp lạ.'),
    ('Event nằm trên chạy trước có ảnh hưởng gì?', 'Có. Mỗi khung hình chạy từ trên xuống. Vì "Nút bấm" đứng trước "Kiểm tra mạch", bấm KIỂM TRA xong ngay khung hình đó đã có kết quả. "Cuối khung hình" đứng cuối để xoá các cờ chỉ dùng trong một khung hình.'),
    ('Biến toàn cục khác biến scene ở chỗ nào?', 'Biến toàn cục sống suốt cả game (vd MoKhoa, Sao, DuLieuLevel). Biến scene mất khi rời scene (vd KetQua). Biến của vật thì mỗi instance một bản (vd LinhKien.Huong).'),
]
A('<section id="p6"><h2>Phần 6. Câu thầy có thể hỏi và cách trả lời</h2>' + ''.join(
    '<details class="qa"><summary>%s</summary><p>%s</p></details>' % (e_(q), e_(a)) for q, a in QA) + '</section>')

# Phần 7: từng dòng
CANH_SCENE = ['Menu', 'ChonLevel', 'Level1', 'SoTay', 'CotTruyen']
p7 = ['<section id="p7"><h2>Phần 7. Từng dòng code</h2><p>Mỗi khối là một event: <b>NẾU</b> (điều kiện) bên trái, <b>THÌ</b> (hành động) bên phải, event con thụt vào trong. Số thứ tự đúng như vị trí trong GDevelop. 💬 là chú thích của nhóm. Bấm tên nhóm để thu gọn / mở ra.</p>']
p7.append('<h3>7.A Các scene</h3><p class="nho">Level2 … Level20 giống hệt Level1, chỉ khác số màn.</p>')
for n in CANH_SCENE:
    l = next(x for x in d['layouts'] if x['name'] == n)
    p7.append('<h3 id="scene-%s">Scene %s</h3>%s' % (n, n, ve(l['events'])))
p7.append('<h3>7.B Các trang External Events (theo thứ tự chạy)</h3>')
for n in ['Sự kiện chung các màn'] + THU_TU:
    x = next(x for x in d['externalEvents'] if x['name'] == n)
    p7.append('<h3 id="trang-%s">Trang: %s</h3>%s' % (re.sub(r'\W+', '-', n), e_(n), ve(x['events'])))
p7.append('</section>')
P.append(''.join(p7))

muc = ''.join('<a href="#%s">%s</a>' % (a, b) for a, b in [('p0', 'Cách đọc'), ('p1', '1. GDevelop chạy thế nào'), ('p2', '2. Bản đồ game'), ('p3', '3. Dữ liệu'), ('p4', '4. Các luồng chính'),
                                                            ('p5', '5. Giữ code dễ đọc'), ('p6', '6. Hỏi đáp'), ('p7', '7. Từng dòng code')])
muc += ''.join('<a class="nho" href="#trang-%s">· %s</a>' % (re.sub(r'\W+', '-', t), e_(t)) for t in ['Sự kiện chung các màn'] + THU_TU)

CSS = '''
*{box-sizing:border-box}body{margin:0;font:15px/1.6 "Segoe UI",Arial,sans-serif;color:#1d2433;background:#f6f7fb}
nav{position:fixed;top:0;left:0;bottom:0;width:240px;overflow:auto;background:#1f2a44;padding:14px 10px}nav a{display:block;color:#dfe6ff;text-decoration:none;padding:3px 8px;border-radius:6px;font-size:14px}nav a:hover{background:#33416a}nav a.nho{font-size:12px;color:#aab6dd}
nav .t{color:#ffd166;font-weight:700;padding:4px 8px 10px}main{margin-left:240px;padding:24px 40px;max-width:1150px}
h1{font-size:28px;margin:0 0 8px}h2{font-size:23px;border-bottom:3px solid #ffd166;padding-bottom:4px;margin-top:48px}h3{font-size:18px;margin-top:28px;color:#24407a}h4{margin:14px 0 6px}
.lead{font-size:16px}.tang{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.tang>div{background:#fff;border-left:5px solid #4a6fd1;padding:10px 12px;border-radius:8px}
.the2{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}.the{background:#fff;border-radius:10px;padding:10px 14px;border:1px solid #e2e6f0}.the h4{margin:0 0 4px;color:#24407a}
code{background:#eef1f8;border-radius:4px;padding:0 4px;font:13px Consolas,monospace;color:#9a2b5a;word-break:break-word}abbr{text-decoration:underline dotted #9a2b5a;cursor:help}
b.ob{color:#0b6b3a}.tep{font:13px Consolas,monospace;color:#555}.dao{color:#c0392b}.nho{color:#667;font-size:13px}i{color:#556}
table{border-collapse:collapse;width:100%;background:#fff;margin:8px 0;font-size:14px}th,td{border:1px solid #dde2ee;padding:5px 8px;vertical-align:top}th{background:#eef1f8;text-align:left}td.giua{text-align:center;color:#667;background:#fafbff}
.flow{display:flex;flex-direction:column;align-items:center;gap:2px;margin:10px 0}.flow.ngang{flex-direction:row;flex-wrap:wrap;justify-content:center}.flow .b{background:#fff;border:2px solid #4a6fd1;border-radius:10px;padding:8px 14px;max-width:820px;text-align:center}.flow .b.xanh{border-color:#1e9e5a;background:#effaf3}.flow .mt{color:#4a6fd1;font-size:18px;font-weight:700}
.hai2{display:grid;grid-template-columns:400px 1fr;gap:18px;align-items:start}.cong{font:18px Consolas,monospace;background:#fff8e1;padding:6px 10px;border-radius:6px;display:inline-block}
svg.bang{width:400px;background:#fff;border-radius:8px}svg.bang .o{fill:#e9edf7;stroke:#c7cfe3}svg.bang .okhoa{fill:#c9cde0;stroke:#b5bbd3}svg.bang .x{stroke:#8790b8;stroke-width:3}svg.bang .day{stroke:#e2a400;stroke-width:5;stroke-linecap:round}svg.bang .pin{fill:#c0392b;stroke:#7b1e14}svg.bang .cuc{font:bold 13px Arial;fill:#000;text-anchor:middle}svg.bang .den{fill:#ffe08a;stroke:#a87f00;stroke-width:2}svg.bang .ct{fill:#555}svg.bang .buoc{fill:#24407a}svg.bang .sob{fill:#fff;font:bold 11px Arial;text-anchor:middle}svg.bang .sang{fill:none;stroke:#ffb400;stroke-width:3}
svg.sodo{width:100%;max-width:860px;background:#fff;border-radius:10px}.sodo .nut rect{fill:#eef3ff;stroke:#4a6fd1;stroke-width:2}.sodo .nut.chinh rect{fill:#fff3cf;stroke:#e2a400}.sodo text{text-anchor:middle;font:bold 15px Segoe UI}.sodo text.n{font:12px Segoe UI;fill:#556}.sodo .mui{stroke:#555;stroke-width:2;fill:none;marker-end:url(#m)}.sodo text.nh{text-anchor:start;font:12px Segoe UI;fill:#a0522d}
.cay{background:#fff;border-radius:10px;padding:10px 16px}.cay ul{margin:4px 0}
.ev{background:#fff;border:1px solid #d7dcea;border-left:5px solid #4a6fd1;border-radius:8px;margin:6px 0;padding:6px 8px}.ev.tat{opacity:.55}.ev.lk{border-left-color:#e2a400;background:#fffbea}
.ev .dau{font-weight:700;color:#24407a;font-size:13px}.ev .hai{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ev .tr{background:#f3f6ff;border-radius:6px;padding:4px 8px}.ev .ph{background:#f2fbf5;border-radius:6px;padding:4px 8px}
.ev ol{margin:2px 0 2px 18px;padding:0}.ev ul{margin:2px 0 2px 16px;padding:0}.nhan{font-weight:700;font-size:12px;letter-spacing:.5px;color:#4a6fd1}.ph .nhan{color:#1e9e5a}.nhan.luon{color:#1e9e5a}
.con{margin-left:22px;border-left:2px dashed #c3cbe0;padding-left:8px}.cm{background:#fff8e1;border-left:4px solid #ffcf4a;border-radius:6px;padding:6px 10px;margin:6px 0;font-size:14px}
.so{display:inline-block;background:#24407a;color:#fff;border-radius:5px;padding:0 6px;font:12px Consolas,monospace;margin-right:4px}
details.nhom{background:#fbfcff;border:1px solid #d7dcea;border-radius:8px;margin:8px 0;padding:4px 8px}details.nhom>summary{cursor:pointer;font-weight:700;color:#24407a}
details.qa{background:#fff;border:1px solid #d7dcea;border-radius:8px;margin:6px 0;padding:6px 12px}details.qa summary{cursor:pointer;font-weight:600}
.la{color:#999}.nho2 td,.nho2 th{font-size:13px;padding:3px 6px}
@media print{nav{display:none}main{margin:0;max-width:none;padding:0 10px}details{open:true}.ev,.cm,.flow .b,table,svg{break-inside:avoid}h2{break-before:page}}
'''
html_doc = '<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Hiểu code Điện Đóm</title><style>%s</style></head><body><nav><div class="t">⚡ Hiểu code Điện Đóm</div>%s</nav><main>%s<p class="nho">Tài liệu tự sinh từ Đóm.json bằng tools/tao_tai_lieu_hieu_code.py: %d event, %d điều kiện, %d hành động.</p></main></body></html>' % (CSS, muc, ''.join(P), DEM['ev'], DEM['dk'], DEM['hd'])
open(OUT, 'w', encoding='utf8').write(html_doc)
la = len(re.findall(r'class="la"', html_doc))
print('đã ghi', OUT, '| event', DEM['ev'], 'điều kiện', DEM['dk'], 'hành động', DEM['hd'], '| dòng chưa dịch được:', la, '| biến có nghĩa:', len(NGHIA))
