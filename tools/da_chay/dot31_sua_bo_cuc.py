# Đợt 31, chỉnh bố cục sau khi chụp thử (đóng GDevelop trước): python -I -X utf8 tools/da_chay/dot31_sua_bo_cuc.py
# - Lời Đóm giữ rộng 700 px như cũ (650 làm câu một dòng bị xuống dòng); hàng nút dưới dịch sang phải cho khỏi chạm chữ.
# - Nút CÀI ĐẶT ở bản đồ canh giữa theo chiều dọc với nút VỀ MENU.
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *
d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-bocuc.json')
for l in d['layouts']:
    if l['name'].startswith('Level'):
        ins_ = {i['name']: i for i in l['instances']}
        assert ins_['NutSoTay']['x'] in (846, 862)
        ins_['NutSoTay']['x'], ins_['NutGoiY']['x'], ins_['NutLamLai']['x'] = 862, 994, 1126
        ins_['TxtThoai']['width'] = 700
next(i for i in scene(d, 'ChonLevel')['instances'] if i['name'] == 'NutCaiDat')['y'] = 38
save(d)
print('xong')
