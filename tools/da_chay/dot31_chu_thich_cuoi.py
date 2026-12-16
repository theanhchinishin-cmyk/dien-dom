# Đợt 31, sửa chú thích mục lục cho khớp tính năng mới (đóng GDevelop trước): python -I -X utf8 tools/da_chay/dot31_chu_thich_cuoi.py
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *
d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-chuthich.json')
DOI = {'Nút bấm: Nút Kiểm tra, Gợi ý, Làm lại, Chọn màn.': 'Nút bấm: Nút Kiểm tra, Gợi ý, Làm lại, Sổ tay, Chọn màn.',
       'Thắng màn: Tính sao, lưu tiến trình, bảng thắng.': 'Thắng màn: câu hỏi trắc nghiệm (lần thắng đầu ở màn có câu hỏi), tính sao, lưu tiến trình, bảng thắng.',
       'Thắng: tính sao, lưu tiến trình, hiện bảng thắng (nút Màn tiếp / Chọn màn / Chơi lại).':
           'Thắng: hỏi câu trắc nghiệm (nếu có), tính sao, lưu tiến trình, hiện bảng thắng (nút Màn tiếp / Chọn màn / Chơi lại).'}
n = 0
for _, evs in moi_danh_sach(d):
    for e in duyet(evs):
        if e.get('comment') in DOI:
            e['comment'] = DOI[e['comment']]; n += 1
assert n == len(DOI), n
save(d)
print('xong', n)
