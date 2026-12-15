# Đợt 9: dùng âm thanh của nhóm (thư mục Music&Sound) thay cho âm do AI tổng hợp (assets/amthanh/*.wav).
#  - Chép y nguyên sang assets/amthanh/*.mp3 (tên ASCII, bản web tải được; file gốc của nhóm giữ nguyên).
#  - Mọi lệnh PlaySound đổi .wav -> .mp3; bỏ khai báo các file .wav.
#  - Nhạc nền Background_Music.mp3 -> assets/amthanh/nhac_nen.mp3: phát lặp trên kênh nhạc 1, âm lượng 35,
#    bắt đầu ở mọi scene nếu chưa phát (đổi scene không bị phát lại từ đầu). Không tải trước (nhạc rất dài, phát dạng stream).
# Chạy một lần: python -I -X utf8 tools/gd9_amthanh_nhom.py   (đóng GDevelop trước)
import json, shutil

NGUON = 'Music&Sound/'
TEN = {'dat': 'dat', 'nhac': 'nhac', 'xoay': 'xoay', 'congtac': 'congtac', 'go': 'go', 'dung': 'dung', 'sai': 'sai', 'nut': 'nut', 'Thang': 'thang'}
NHAC_NEN = 'assets/amthanh/nhac_nen.mp3'
AM_LUONG_NHAC = '35'

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(r['name'] == NHAC_NEN for r in d['resources']['resources']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-amthanh9.json')

for goc, moi in TEN.items():
    shutil.copy(NGUON + goc + '.mp3', 'assets/amthanh/' + moi + '.mp3')
shutil.copy(NGUON + 'Background_Music.mp3', NHAC_NEN)

R = d['resources']['resources']
R[:] = [r for r in R if not (r['kind'] == 'audio' and r['file'].endswith('.wav'))]
for moi in TEN.values():
    f = 'assets/amthanh/%s.mp3' % moi
    R.append({'file': f, 'kind': 'audio', 'metadata': '', 'name': f, 'preloadAsMusic': False, 'preloadAsSound': True, 'preloadInCache': False, 'userAdded': True})
R.append({'file': NHAC_NEN, 'kind': 'audio', 'metadata': '', 'name': NHAC_NEN, 'preloadAsMusic': False, 'preloadAsSound': False, 'preloadInCache': False, 'userAdded': True})


def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))


n = 0
for evs in [x['events'] for x in d['externalEvents']] + [l['events'] for l in d['layouts']]:
    for e in duyet(evs):
        for a in e.get('actions', []):
            if a['type']['value'] == 'PlaySound' and a['parameters'][1].endswith('.wav'):
                ten = a['parameters'][1].split('/')[-1][:-4]
                a['parameters'][1] = 'assets/amthanh/%s.mp3' % ten; n += 1
assert '.wav' not in json.dumps(d, ensure_ascii=False)

GHI = {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0,
       'comment': 'Nhạc nền của nhóm (assets/amthanh/nhac_nen.mp3): phát lặp trên kênh nhạc 1, âm lượng ' + AM_LUONG_NHAC +
                  '. Mỗi scene đều có dòng này nhưng chỉ phát khi kênh 1 chưa có nhạc, nên đổi màn nhạc vẫn chạy tiếp, không bị bắt đầu lại.',
       'comment2': ''}
PHAT = {'type': 'BuiltinCommonInstructions::Standard',
        'conditions': [{'type': {'value': 'MusicPlaying', 'inverted': True}, 'parameters': ['', '1']}],
        'actions': [{'type': {'value': 'PlayMusicOnChannel'}, 'parameters': ['', NHAC_NEN, '1', 'yes', AM_LUONG_NHAC, '1']}],
        'events': []}
# Màn chơi + hướng dẫn: thêm vào khối dùng chung. Menu / bản đồ / Sổ tay: thêm vào scene.
chung = next(x for x in d['externalEvents'] if x['name'] == 'Sự kiện chung các màn')
chung['events'][3:3] = [dict(GHI), json.loads(json.dumps(PHAT))]
for l in d['layouts']:
    if l['name'] in ('Menu', 'ChonLevel', 'SoTay'):
        l['events'][0:0] = [dict(GHI), json.loads(json.dumps(PHAT))]
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đổi', n, 'lệnh PlaySound sang mp3; thêm nhạc nền')
# (đã chạy thêm) Mọi scene: stopSoundsOnStartup = False, để nhạc nền không bị dừng rồi phát lại từ đầu mỗi khi đổi scene.
# (đã chạy thêm) Lệnh phát nhạc nền thêm điều kiện "thả chuột trái": chỉ bắt đầu sau cú bấm đầu tiên. Phát trước đó thì
# trình duyệt chặn, lúc mở khoá Howler tự chạy tiếp nhưng âm lượng kẹt ở 0 (nhạc chạy mà không nghe thấy).
# (đã chạy thêm) nhac_nen.mp3: preloadAsMusic = True. Để cả ba ô tải trước = False thì GDevelop vẫn tải TRỌN file (181 MB)
# vào bộ nhớ đệm lúc mở game; khai báo là nhạc thì phát dạng stream, chỉ tải phần đầu.
# (đã chạy thêm, theo yêu cầu "bật nhạc ngay khi vào Menu") Bỏ điều kiện thả chuột: nhạc phát ngay khi vào scene.
# Thêm event "kênh nhạc 1 đang phát -> đặt âm lượng kênh 1 = 35" ngay sau, để sửa lỗi kẹt âm lượng 0 khi trình duyệt
# chặn tự phát rồi mở khoá ở cú bấm đầu tiên.
