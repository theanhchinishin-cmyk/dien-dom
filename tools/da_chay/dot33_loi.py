# Đợt 33 (2): dọn file nội dung theo file PDF cốt truyện (chạy một lần):
#   python -I -X utf8 tools/da_chay/dot33_loi.py
# - Tên màn và câu Đóm nói khi vào màn chuyển sang tools/noidung/cot_truyen.py (chép từ PDF), nên bỏ 'Ten', 'MoDau'
#   khỏi tools/noidung/man_moi.py và khỏi bộ viết file đó (tools/excel_15_level.py).
# - Bỏ câu hỏi trắc nghiệm (TRAC_NGHIEM) và câu qua màn chung (CAU_CHUNG['THANG']): mỗi màn giờ có câu qua màn riêng.
import re, shutil

NOTE = ('# Tên màn (tên nhà) và câu Đóm nói khi vào / qua màn lấy từ file PDF cốt truyện của nhóm, nằm ở tools/noidung/cot_truyen.py.\n')


def sua(f, *doi):
    s = open(f, encoding='utf8').read()
    shutil.copy(f, '_x/sao_luu/' + f.replace('/', '_') + '.before-dot33')
    for mau, thay, so in doi:
        s, n = re.subn(mau, thay, s, flags=re.S)
        assert n == so, (f, mau[:40], n)
    open(f, 'w', encoding='utf8').write(s)
    print('đã sửa', f)


TN = r"\n# Câu hỏi trắc nghiệm sau lần thắng đầu tiên.*?\n}\n"
THANG = r"\n    'THANG': 'Đèn sáng rồi, cảm ơn cậu nhiều nha',"
sua('tools/noidung/man_moi.py',
    (r"'Ten': '[^'\n]*',\n\s*'MoDau': '[^'\n]*',\n\s*", '', 20),
    (TN, '\n', 1), (THANG, '', 1),
    (r'(nhập bằng tools/nhap_loi_thoai_nhom.py.\n)', r'\1' + NOTE, 1))
sua('tools/excel_15_level.py',
    (r"Ten='[^'\n]*', MoDau='[^'\n]*',\s*", '', 20),
    (TN, '\n', 1), (THANG, '', 1),
    (r'(nhập bằng tools/nhap_loi_thoai_nhom.py.\n)', r'\1' + NOTE, 1))
