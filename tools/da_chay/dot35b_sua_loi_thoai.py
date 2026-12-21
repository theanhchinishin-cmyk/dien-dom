# Đợt 35b (19/12): áp 17 góp ý lời thoại người dùng đồng ý ("sửa hết") từ tai_lieu/LOI_THOAI_DOM_20-man.docx.
# Thay chữ trực tiếp trong Đóm.json (giữ nguyên định dạng file), mỗi câu phải khớp đúng số chỗ dự kiến, sai là dừng không ghi.
# Hai câu gợi ý xoay của đèn và công tắc trùng chữ với dây nên tìm theo tên món trong biến DungCu.
# Sao lưu: _x/sao_luu/Dom.before-dot35b-loi-thoai.json. Đóng GDevelop trước khi chạy.
# Chạy: python -I -X utf8 tools/da_chay/dot35b_sua_loi_thoai.py
import json, shutil, sys

F = 'Đóm.json'
THAY = [  # (câu cũ, câu mới, số chỗ dự kiến)
    ('Mũi tên LED chỉ chiều điện!', 'Mũi tam giác chỉ chiều dòng điện!', 1),
    ('Công tắc đóng là mạch kín!', 'Bật công tắc là mạch kín rồi!', 1),
    ('Thợ điện vẽ pin bằng ký hiệu, thả thử!', 'Thợ điện vẽ pin bằng kí hiệu, thả thử!', 1),
    ('Nhiều điốt, xem kỹ chiều dòng điện!', 'Nhiều điốt, xem kĩ chiều dòng điện!', 1),
    ('Dòng điện đi từ cực dương của pin, qua mạch rồi về cực âm', 'Dòng điện đi ra từ cực + của pin, qua mạch rồi về cực −', None),
    ('Dòng điện đi ra từ cực + nên điốt phải xoay theo chiều đó', 'Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −', None),
    ('Bảng còn trống nên chưa có mạch để kiểm tra, cậu kéo đồ từ khay lên nhé', 'Bảng còn trống, cậu kéo đồ từ khay lên trước nhé', None),
    ('Mạch còn hở ở ô viền đỏ nên dòng điện chưa chạy hết vòng, cậu nối dây cho khớp nhé', 'Mạch còn hở ở ô viền đỏ, cậu nối dây cho khớp nhé', None),
    ('Chập mạch rồi, dòng điện chạy thẳng về pin mà không qua đèn nào, cậu nối đèn vào vòng mạch nhé', 'Chập mạch rồi, điện chạy về pin mà không qua đèn, cậu nối đèn vào nhé', None),
    ('Dòng điện đang vào đầu − của đèn LED nên đèn không sáng, cậu xoay lại cho đúng chiều nhé', 'Đèn LED đang ngược chiều nên không sáng, cậu xoay lại nhé', None),
    ('Điốt chỉ cho dòng điện đi một chiều mà đang bị ngược, cậu xoay lại cho đúng chiều nhé', 'Điốt đang ngược chiều nên điện không qua được, cậu xoay lại nhé', None),
    ('Chưa có pin thì không có nguồn điện cho đèn, cậu lắp pin vào trước nhé', 'Chưa có pin thì đèn không có điện, cậu lắp pin vào trước nhé', None),
    ('Đèn sáng rồi nhưng chưa giống sơ đồ, thợ điện phải lắp đúng bản vẽ, cậu đặt lại nhé', 'Đèn sáng rồi nhưng chưa giống sơ đồ, cậu lắp lại theo bản vẽ nhé', None),
    ('Đèn ở ô viền đỏ nằm ngoài vòng mạch nên không có dòng điện đi qua, cậu nối nó vào nhé', 'Đèn ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé', None),
    ('Công tắc ở ô viền đỏ nằm ngoài vòng mạch nên không bật tắt được đèn, cậu nối nó vào nhé', 'Công tắc ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé', None),
]
XOAY_CU = 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'
XOAY_MOI = {'den': 'hai đầu đèn phải chạm dây bên cạnh, cậu xoay lại nhé',
            'congtac': 'hai đầu công tắc phải chạm dây bên cạnh, cậu xoay lại nhé'}

raw = open(F, 'rb').read().decode('utf8')
for cu, moi, so in THAY:
    n = raw.count(cu)
    if n == 0 or (so is not None and n != so):
        sys.exit('DỪNG: "%s" thấy %d chỗ' % (cu, n))
    raw = raw.replace(cu, moi)
    print('%d chỗ: %s' % (n, moi))

# Gợi ý xoay của đèn / công tắc: đi theo dòng trong file, nhớ đang ở món nào của DungCu
dong = raw.split('\r\n')
dau = next(i for i, l in enumerate(dong) if l.strip() == '"name": "DungCu",')
mon, doi = None, 0
for i in range(dau, dau + 400):
    s = dong[i].strip()
    if s.startswith('"name": "') and s[9:-2] in ('day_thang', 'day_goc', 'pin', 'den', 'congtac', 'led', 'diot'):
        mon = s[9:-2]
    if XOAY_CU in s and mon in XOAY_MOI:
        dong[i] = dong[i].replace(XOAY_CU, XOAY_MOI[mon]); doi += 1
        print('DungCu.%s.GoiYXoay: %s' % (mon, XOAY_MOI[mon]))
if doi != 2:
    sys.exit('DỪNG: gợi ý xoay đèn/công tắc đổi %d chỗ (cần 2)' % doi)
raw = '\r\n'.join(dong)
json.loads(raw)  # vẫn là JSON hợp lệ

shutil.copyfile(F, '_x/sao_luu/Dom.before-dot35b-loi-thoai.json')
open(F, 'wb').write(raw.encode('utf8'))
print('đã ghi', F)
