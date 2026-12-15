# Dọn thư mục dự án (15/12): dời đồ cũ vào luu_tru/, đồ gốc của nhóm vào tu_nhom/, tài liệu vào tai_lieu/,
# script đã chạy một lần vào tools/da_chay/, video nền và hình rời trong assets/ vào thư mục con (sửa đường dẫn trong Đóm.json).
# Thứ cần xóa không xóa ở đây: ghi danh sách vào _x/can_xoa.txt để đưa vào Thùng rác.
# Chạy thử: python -I -X utf8 tools/don_thu_muc.py      Chạy thật: python -I -X utf8 tools/don_thu_muc.py lam
import json, os, shutil, sys
LAM = len(sys.argv) > 1 and sys.argv[1] == 'lam'
BS = chr(92)
d = json.load(open('Đóm.json', encoding='utf8'))
dung = {r['file'].replace(BS, '/') for r in d['resources']['resources'] if r.get('file')}
chu_json = open('Đóm.json', encoding='utf8').read()
doi = []   # (cũ, mới)

def toi(cu, thu_muc, ten=None):
    doi.append((cu, thu_muc.rstrip('/') + '/' + (ten or os.path.basename(cu.rstrip('/')))))

# Đồ nhóm gửi
for f in ['Final_20_Level_Điện_Đóm.xlsx', 'Điện-Đóm_Demo.html', 'Nhóm 6_Worksheet 4 - 21.11.docx']: toi(f, 'tu_nhom')
for f in ['Game II_ Điện Đóm', '18-10', 'Music&Sound']: toi(f, 'tu_nhom/goc')
# Tài liệu
for f in ['Nhóm 6.xlsx', 'CREDITS.md']: toi(f, 'tai_lieu')
for lan, src in (('lan1', '_x/choithu'), ('lan2', '_x/choithu2')):
    toi(src + '/TONG_HOP.md', 'tai_lieu/choi_thu/' + lan)
    for vai in sorted(os.listdir(src)):
        if os.path.isfile(f'{src}/{vai}/bao_cao.md'): toi(f'{src}/{vai}/bao_cao.md', 'tai_lieu/choi_thu/' + lan, vai + '.md')
# Lưu trữ
for f in ['15_LV_đầu_Game_II (bản sửa).xlsx', '15-Level-Điện-Đóm.xlsx', '20-Level-Điện-Đóm.xlsx']: toi(f, 'luu_tru/excel_cu')
for f in ['LOITHOAI.docx', 'LOI_THOAI_DIEN_DOM_dot10.docx', 'LOI_THOAI_DIEN_DOM_18-11.docx', 'LOI_THOAI_DIEN_DOM_moi.docx',
          'LOI_THOAI_DOM_15-level.docx', 'SO_TAY_DOM_15-level.docx']: toi(f, 'luu_tru/loi_thoai_cu')
for f in ['Worksheet 4 - 21.11 (đã điền).docx', 'Worksheet_4_-_21_11.docx']: toi(f, 'luu_tru/worksheet_cu')
toi('_x/Worksheet4.goc.docx', 'luu_tru/worksheet_cu', 'Worksheet 4 - 21.11 (mẫu gốc).docx')
for f in ['CAN_NHOM_VE_15level.md', 'CAN_NHOM_VE_dot10.md', 'TODO_ASSETS.md', 'Prompt_ClaudeCode_L6-15_Dom.md', 'DANH_SACH_ASSET_TU_VE.md',
          'DANH_SACH_ASSET_TU_VE.pdf', 'DANH_SACH_ASSET_TU_VE_anh', 'SO_DO_CODE_DIEN_DOM.html', '_x/HOI_LAI_SAU.cu-1911.md']: toi(f, 'luu_tru/ghi_chu_cu')
for r, ds, fs in os.walk('assets'):
    for f in fs:
        p = os.path.join(r, f).replace(BS, '/')
        if p in dung or p.startswith('assets/fonts/'): continue   # font gốc + giấy phép để cạnh font đang dùng
        assert '"' + p + '"' not in chu_json, p   # hình không dùng: không được nhắc ở đâu trong Đóm.json
        toi(p, 'luu_tru/hinh_khong_dung/' + os.path.dirname(p)[len('assets/'):])
# Tài nguyên game: video nền ở gốc, hình rời trong assets/
DICH = {'Nut_': 'assets/nut', 'bg_': 'assets/nen', 'dom.png': 'assets/ui', 'logo.png': 'assets/ui', 'OKhoa.png': 'assets/icon',
        'Sao_sang.png': 'assets/icon', 'hoppin_des8.png': 'assets/manh'}
for p in sorted(dung):
    if '/' not in p: toi(p, 'assets/video')
    elif p.count('/') == 1:
        ten = p.split('/')[1]
        toi(p, next(v for k, v in DICH.items() if ten.startswith(k)))
# _x: giữ 2 bản lưu, bot, hướng dẫn chơi thử
for f in ['Dom.before-dot26.json', 'Dom.before-dot28.json']: toi('_x/' + f, '_x/sao_luu')
for f in ['test_d26', 'test_d28', 'do_thang2', 'do_ui', 'do_cau', 'do_the_de', 'choi_server']: toi(f'_x/{f}.mjs', '_x/bot')
toi('_x/choithu2/HUONG_DAN_CHOI.md', '_x/bot')
# tools: script dùng lại ở lại, còn lại vào da_chay
GIU = {'excel_15_level', 'ap_loi_thoai', 'kiem_tra_man_moi', 'dong_goi_zip', 'kiem_tra_bien', 'kiem_tra_bieuthuc', 'xem_event',
       'dung_layout', 'bo_cham_cuoi', 'gd6_sua_font', 'don_thu_muc'}
for f in sorted(os.listdir('tools')):
    if f.endswith('.py') and f[:-3] not in GIU: toi('tools/' + f, 'tools/da_chay')
doi.append(('tools/gd6_sua_font.py', 'tools/sua_font_grian.py'))
for f in ['loi_man.py', 'loi_bao_loi.py']: toi('tools/noidung/' + f, 'tools/da_chay/noidung_cu')

# Kiểm tra trước khi dời
cu = [a for a, b in doi]; moi = [b for a, b in doi]
assert len(set(cu)) == len(cu) and len(set(moi)) == len(moi), 'trùng'
thieu = [a for a in cu if not os.path.exists(a)]; assert not thieu, thieu
da_co = [b for b in moi if os.path.exists(b)]; assert not da_co, da_co

# Thứ cần xóa (đưa vào Thùng rác ở bước sau)
GIU_X = {'sao_luu', 'bot', 'build32', 'Worksheet4.goc.docx', 'HOI_LAI_SAU.cu-1911.md', 'Dom.before-dot26.json', 'Dom.before-dot28.json'} \
        | {f'{f}.mjs' for f in ['test_d26', 'test_d28', 'do_thang2', 'do_ui', 'do_cau', 'do_the_de', 'choi_server']}
xoa = ['Đóm.json.autosave', 'Đóm.json.bak', '~$I_THOAI_DIEN_DOM.docx', '.github', 'tools/__pycache__', 'tools/noidung/__pycache__']
xoa += ['_x/' + f for f in sorted(os.listdir('_x')) if f not in GIU_X]
xoa = [x for x in xoa if os.path.exists(x)]

print('dời', len(doi), 'mục | xóa', len(xoa), 'mục')
from collections import Counter
print(Counter(b.split('/')[0] + ('/' + b.split('/')[1] if b.count('/') > 1 else '') for b in moi).most_common())
if not LAM: sys.exit()

for a, b in doi:
    os.makedirs(os.path.dirname(b), exist_ok=True); shutil.move(a, b)
# Đường dẫn mới trong Đóm.json
bang = {a: b for a, b in doi if a in dung}
n = 0
for r in d['resources']['resources']:
    f = r.get('file', '').replace(BS, '/')
    if f in bang: r['file'] = bang[f]; n += 1
json.dump(d, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
with open('_x/don_dep_15-12.txt', 'w', encoding='utf8') as g:
    g.write('# Dọn thư mục 15/12: chỗ cũ -> chỗ mới\n' + ''.join(f'{a} -> {b}\n' for a, b in doi))
with open('_x/can_xoa.txt', 'w', encoding='utf8') as g: g.write(''.join(os.path.abspath(x) + '\n' for x in xoa))
print('đã dời; sửa', n, 'đường dẫn trong Đóm.json')
