# Đợt sửa 6: chia External Events "Sự kiện chung các màn" (hơn 500 event) thành nhiều External Events nhỏ, mỗi cái một việc.
# "Sự kiện chung các màn" chỉ còn là MỤC LỤC: các event Link theo đúng thứ tự cũ, nên game chạy y như trước.
# Tên mỗi phần bắt đầu bằng "Man_" + số thứ tự để trong GDevelop chúng xếp cạnh nhau, đúng thứ tự chạy.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
goc = [x for x in d['externalEvents'] if x['name'] == 'Sự kiện chung các màn'][0]
X = goc['events']

# (tên group cũ, tên External Events mới, mô tả ngắn)
PHAN = [
    ('Khởi tạo', 'Khởi tạo', 'Vào màn: đọc dữ liệu màn, vẽ lưới, tạo khay, tạo bảng mạch có sẵn.'),
    ('Cập nhật cạnh hở', 'Hình và cạnh nối', 'Tính cạnh có đầu dây, cực +, dẫn điện, tên và hình của từng vật khi vừa đặt / xoay / bật tắt.'),
    ('Khay', 'Khay dụng cụ', 'Ghi số lượng còn lại dưới mỗi ô khay.'),
    ('Gỡ', 'Kìm gỡ vật', 'Cái kìm: gỡ vật đã lắp về khay.'),
    ('Kéo thả', 'Kéo thả', 'Kéo dụng cụ từ khay, kéo vật sang ô khác, thả, bấm công tắc.'),
    ('Xoay', 'Xoay vật', 'Xoay vật: chạm nhanh, chuột phải, phím R.'),
    ('Gợi ý và nút bấm', 'Nút bấm', 'Nút Kiểm tra, Gợi ý, Làm lại, Chọn màn.'),
    ('Phím test', 'Phím test', 'Phím F2 / F3 để thử (chỉ khi CheDoTest = 1).'),
    ('Đèn', 'Tắt đèn khi mạch đổi', 'Tắt đèn khi mạch thay đổi; bật cờ tự kiểm tra ngầm.'),
    ('Kiểm tra mạch', 'Man_10_KiemTraMach', 'Đi dọc dây từ cực + để biết mạch kín hay hở, ra mã KetQua.'),
    ('Thông báo kết quả', 'Đóm thông báo', 'Đóm nói theo mã KetQua, đếm lần sai, thắp đèn, hiện số đo.'),
    ('Thắng', 'Thắng màn', 'Tính sao, lưu tiến trình, bảng thắng.'),
    ('Hiệu ứng', 'Hiệu ứng', 'Lắc vật có sẵn, nháy ô lỗi, xoá viền gợi ý.'),
    ('Theo dõi chuột', 'Con trỏ chuột', 'Nhớ chuột đang giữ; tự thôi chế độ Gỡ.'),
    ('Nền ô', 'Nền ô', 'Ô nền dưới mỗi vật: có sẵn / người chơi lắp.'),
    ('Chuyển động UI', 'Chuyển động giao diện', 'Hiệu ứng giao diện (trang trí).'),
    ('Biến thành kí hiệu', 'Biến thành kí hiệu', 'Vật thật thu nhỏ rồi phóng lại thành kí hiệu.'),
    ('Thẻ kí hiệu', 'Thẻ kí hiệu', 'Thẻ "… trên bản vẽ" và bảng kí hiệu đã học.'),
    ('Cuối khung hình', 'Cuối khung hình', 'Xoá cờ cuối mỗi khung hình.'),
]

bang_ten = X[0] if X[0]['type'].endswith('Comment') else None
theo_ten = {g.get('name'): g for g in X if g['type'].endswith('Group')}
assert set(theo_ten) == {p[0] for p in PHAN}, set(theo_ten) ^ {p[0] for p in PHAN}


def comment(t, mau=(255, 243, 196)):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': mau[0], 'g': mau[1], 'b': mau[2], 'textR': 0, 'textG': 0, 'textB': 0}, 'comment': t}


moi = []
muc_luc = [comment('MỤC LỤC CÁC MÀN CHƠI. Mỗi dòng Link dưới đây gọi một External Events nhỏ (tên bắt đầu bằng "Man_"), chạy lần lượt từ trên xuống mỗi khung hình. '
                   'Muốn sửa phần nào thì mở External Events đó. Thứ tự Link quan trọng: đừng đổi chỗ.', (200, 230, 255))]
if bang_ten:
    muc_luc.append(bang_ten)
for ten_cu, ten_moi, mo_ta in PHAN:
    g = theo_ten[ten_cu]
    moi.append({'associatedLayout': 'Level1', 'lastChangeTimeStamp': 0, 'name': ten_moi, 'events': [g]})
    muc_luc.append(comment(f'{ten_moi}: {mo_ta}'))
    muc_luc.append({'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': ten_moi})

goc['events'] = muc_luc
d['externalEvents'] = [goc] + moi
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã chia thành', len(moi), 'phần')
