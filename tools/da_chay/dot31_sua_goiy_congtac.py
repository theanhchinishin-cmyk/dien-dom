# Đợt 31, sửa câu gợi ý công tắc cho giống trước khi gọn code (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_sua_goiy_congtac.py
# Lúc gộp event (dot31_don_2_gop.py) câu "ô này cần công tắc" bị đổi thành "... để nối hoặc ngắt mạch điện" ở mọi màn.
# Trước đó: màn 1-11 (công tắc thật) "... để bật, tắt đèn", từ màn 12 (công tắc trên bản vẽ) "... để đóng, mở mạch".
import copy, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *
d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-goiycongtac.json')
DC = next(v for v in d['variables'] if v['name'] == 'DungCu')
ct = next(c for c in DC['children'] if c['name'] == 'congtac')
g = next(c for c in ct['children'] if c['name'] == 'GoiYCan')
assert g['value'] == 'ô này cần công tắc để nối hoặc ngắt mạch điện', 'script này đã chạy rồi'
g['value'] = 'ô này cần công tắc để bật, tắt đèn'
NB = ext(d, 'Nút bấm')
DK = [C('NumberVariable', 'LevelHienTai', '>=', '12'), C('BuiltinCommonInstructions::CompareStrings', 'DuLieuLevel[MaMan].DapAn[GoiYDA].Loai', '=', '"congtac"')]
for kieu, dau in (('thieu', 'Gợi ý: '), ('sai_mon', 'Gợi ý: món ở đây chưa đúng, ')):
    e = tim(NB, 'StringVariable(GoiYKieu, =, "%s")' % kieu, 'GoiYCan')
    e.setdefault('events', []).append(E(copy.deepcopy(DK), [A('SetStringVariable', 'GoiYCau', '=', '"%sô này cần công tắc để đóng, mở mạch"' % dau)]))
for c in duyet(NB):
    if c.get('comment', '').startswith('Câu Đóm nói và hình mờ của mảnh đúng'):
        c['comment'] += ' Công tắc từ màn 12 (vẽ bằng kí hiệu) nói "đóng, mở" thay cho "bật, tắt".'
save(d)
print('xong')
