# Đợt 31, dọn code phần 4 (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_don_4_chu_thich.py
# a) Bỏ nốt vài thứ không còn dùng (object HopPin, TxtSoDo, OCanLap; bố cục lời giải sai _Sai của phím F3 đã bỏ).
# b) Viết lại chú thích bằng lời dễ hiểu: bỏ "đợt NN", bỏ chú thích của luật cũ đã xoá, sửa chỗ sai.
# c) Thêm BẢNG BIẾN (nghĩa từng biến) vào trang "Sự kiện chung các màn" và tai_lieu/BANG_BIEN.md.
import re, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
CHUNG = ext(d, 'Sự kiện chung các màn')
assert not any('BẢNG BIẾN' in e.get('comment', '') for e in CHUNG), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-phan4.json')
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]

# ---------------------------------------------------------------- a) đồ không còn dùng
TD = ext(d, 'Tắt đèn khi mạch đổi')
e = tim(TD, 'Delete(TxtSoDo')
e['actions'] = [a for a in e['actions'] if a['parameters'][:1] != ['TxtSoDo']]
KTAO = ext(d, 'Khởi tạo')
assert xoa_event(KTAO, lambda e: 'OCanLap' in ren(e)) == 1
for l in LEVELS:
    l['objects'] = [o for o in l['objects'] if o['name'] not in ('HopPin', 'TxtSoDo', 'OCanLap')]
    for g in l['objectsGroups']:
        g['objects'] = [x for x in g['objects'] if x['name'] not in ('HopPin', 'TxtSoDo', 'OCanLap')]
n_sai = len([x for x in d['externalLayouts'] if re.search(r'_Sai\d*$', x['name'])])
d['externalLayouts'] = [x for x in d['externalLayouts'] if not re.search(r'_Sai\d*$', x['name'])]
# Kéo thả: "ô trong bảng thì thả được" là event không điều kiện nằm riêng; gộp vào event cha
KT = ext(d, 'Kéo thả')
cha = tim(KT, 'OThaCot, >=, 0', 'OThaHang, <=, 4')
con = cha['events'][1]
assert ren(con) == ' -> SetNumberVariable(OChoPhepTha, =, 1)' and 'ChiThaONetDut' in cha['events'][0]['comment']
cha['actions'] += con['actions']
cha['events'][0:2] = [CM('Ô nằm trong bảng thì thả được (OChoPhepTha = 1), trừ khi ô đã có vật (ODaCoVat = 1) hoặc nằm dưới khung sơ đồ.')]

# ---------------------------------------------------------------- b) chú thích
XOA = ('Màn có hộp pin: đi tới cột 1', 'Ampe kế trên mạch chính', 'Vôn kế nằm trên mạch chính', 'Điểm rẽ nhánh: ghi lại',
       'Màn có CoYeuCauBatTat', 'Số đo: mạch đúng thì ampe kế', 'Màn có BienKiHieuKhiThang', 'Bấm SỔ TAY trên bảng thắng',
       'Hộp pin (màn 6)', 'Ba viên pin trong hộp')

DOC_TRUOC = '''ĐỌC TRƯỚC (cho người chưa quen GDevelop)
• Scene = một màn hình của game: Menu, ChonLevel (bản đồ làng), Level1…Level20, SoTay. Scene Level1…Level20 gần như trống: chỉ đặt LevelHienTai = số màn rồi Link sang trang này.
• External Events = một trang event dùng chung. Link = "chạy trang kia ngay tại đây". Vì vậy 20 màn dùng chung một bộ luật; mỗi màn chỉ khác ở dữ liệu.
• Event = một dòng "NẾU (điều kiện bên trái) THÌ (hành động bên phải)". Không có điều kiện = luôn chạy. Event lồng bên trong chỉ chạy khi event cha đúng, và chạy sau hành động của event cha.
• Game chạy toàn bộ các trang dưới đây từ trên xuống, 60 lần mỗi giây (mỗi lần gọi là một khung hình). Trang sau dùng kết quả trang trước trong cùng khung hình, nên đừng đổi thứ tự Link.
• Biến: biến toàn cục (cả game dùng), biến scene (chỉ trong màn đang chơi), biến object (mỗi vật một bản, viết LinhKien.Loai). Số 1 = có/bật, 0 = không/tắt. Nghĩa của từng biến: xem các BẢNG BIẾN ngay dưới (bản đầy đủ: tai_lieu/BANG_BIEN.md).
• Dữ liệu từng màn không nằm trong event: lời thoại, đồ trong khay, đáp án nằm ở biến toàn cục DuLieuLevel.L<số màn>; vật lắp sẵn nằm ở External Layout "L<số màn>"; lời giải đúng cho phím test F2 ở "L<số màn>_Dung".
• Bảng mạch là lưới 8 cột × 5 hàng, mỗi ô 96 px, góc trên trái ở (40, 60). Cột 0..7 tính từ trái, hàng 0..4 tính từ trên. Vị trí ô: x = 40 + 96 × Cot, y = 60 + 96 × Hang.
• Trước khi sửa bằng script trong thư mục tools/, hãy đóng GDevelop; sửa xong mở lại (nếu không, bấm Lưu trong GDevelop sẽ ghi đè).'''

HUONG = '''BẢNG HƯỚNG XOAY (biến LinhKien.Huong). Mỗi lần xoay, Huong tăng 1. CanhHo.tren / phai / duoi / trai = 1 nghĩa là cạnh đó có đầu dây nối được.
• Dây thẳng, công tắc: 0 = nằm ngang (trái–phải) · 1 = đứng dọc (trên–dưới). Công tắc: Bat = 1 là bật (đóng), 0 là tắt (mở).
• Bóng đèn: 0 = đứng dọc · 1 = nằm ngang.
• Dây cong: 0 = dưới + phải (┌) · 1 = dưới + trái (┐) · 2 = trên + trái (┘) · 3 = trên + phải (└).
• Pin, điốt, đèn LED (cả hình thật lẫn kí hiệu): 0 = dọc, đầu + ở trên · 1 = ngang, + bên phải · 2 = dọc, + ở dưới · 3 = ngang, + bên trái. Cạnh có đầu + lưu ở CanhCucCong.
• CoDinh = 1: vật có sẵn của màn (không gỡ, không xoay được). CoDinh = 0: vật người chơi lắp. Loai = "o_khoa": ô cấm, không đặt gì lên được.'''

MA = '''BẢNG MÃ KẾT QUẢ (biến KetQua: trang "Kiểm tra mạch - Kết luận" chọn mã, trang "Đóm thông báo" đọc mã để nói). Lời Đóm nói cho từng mã nằm ở tools/noidung/man_moi.py (BAO_LOI), áp vào game bằng tools/ap_loi_thoai.py.
• OK = mạch đúng → đèn sáng, thắng. · TRONG = chưa lắp gì (không tính sai).
• Mạch hở: E1 = có chỗ đứt (ô viền đỏ) · SW_OFF = công tắc đang tắt/mở (không tính sai).
• Pin: E8 = chưa có pin · THUA_NGUON = có pin thừa · NGUOC_PIN = pin quay ngược nên dòng điện đi ngược vào đèn LED / điốt gắn cố định · NGUOC_DAY = như trên nhưng pin cũng cố định, phải đi dây lại.
• Chiều dòng điện: E4 = đèn LED ngược · DIOT_NGUOC = điốt ngược, chặn dòng điện.
• Chập mạch: E3 = dòng điện về pin mà không qua đèn nào.
• Chưa đủ: DEN_NGOAI = còn đèn nằm ngoài vòng mạch · CT_NGOAI = công tắc nằm ngoài vòng mạch · DEN_KHAY = khay còn đèn · KHAY_CON = chưa dùng hết đồ phải dùng · SAI_SO_DO = lắp khác sơ đồ (màn 12).
• Ô bị lỗi lưu ở OLoiCot, OLoiHang (-1 = không có ô cụ thể).'''

THAY = {  # đầu câu cũ -> câu mới
    'ĐỌC TRƯỚC': DOC_TRUOC, 'BẢNG HƯỚNG XOAY': HUONG, 'BẢNG MÃ KẾT QUẢ': MA,
    'Hình và cạnh nối: ': 'Hình và cạnh nối: tính cạnh có đầu dây, đầu + và hình của từng vật khi vừa đặt / xoay / bật tắt.',
    'Phím test: ': 'Phím test: F2 lắp lời giải đúng (chỉ khi CheDoTest = 1).',
    'Kiểm tra mạch - Bắt đầu: ': 'Kiểm tra mạch, bước 1: đặt lại biến của lần kiểm tra trước; chưa lắp gì thì báo TRONG.',
    'Kiểm tra mạch - Đi dây chính: ': 'Kiểm tra mạch, bước 2: đi dọc dây từ đầu + của pin.',
    'Kiểm tra mạch - Kết luận: ': 'Kiểm tra mạch, bước 3: chọn mã kết quả.',
    'Đóm thông báo: ': 'Đóm thông báo: Đóm nói theo mã KetQua, đếm lần sai, thắp đèn.',
    'Tạo bảng mạch có sẵn của màn': 'Tạo bảng mạch có sẵn của màn từ External Layout "L<số màn>".',
    'Mỗi khi một vật vừa được đặt': 'Mỗi khi một vật vừa được đặt, xoay hoặc bật/tắt (CanCapNhat = 1): tính lại cạnh nào có đầu dây (CanhHo), cạnh có đầu + (CanhCucCong) và hình theo Loai + Huong.',
    'Đợt 30: đồ lấy từ khay': 'Đồ lấy từ khay nằm đúng hướng như hình trong khay. Hướng: 0 = đầu + ở trên, 1 = bên phải, 2 = dưới, 3 = trái (xem BẢNG HƯỚNG XOAY). '
                              'Pin thật đứng dọc đầu + ở trên (0), pin kí hiệu nằm ngang đầu + bên trái (3); điốt thật 1, điốt kí hiệu 3; LED 3; bóng đèn nằm ngang (1). '
                              'Dây và công tắc giữ hướng 0. Màn 5 (băng chạy mãi) lấy hướng của món trên băng.',
    'Dụng cụ đã mở kí hiệu ở màn trước thì lấy ra': 'Dụng cụ đã mở kí hiệu ở màn trước thì lấy ra là kí hiệu ngay (không nháy hình thật).',
    'Bấm vào công tắc có sẵn': 'Bấm vào công tắc có sẵn: bật/tắt ngay. Công tắc người chơi tự lắp thì nhấc lên kéo được như vật khác; chạm nhanh vào nó là bật/tắt (xem cuối nhóm này).',
    'Xoay vật đã lắp 90°': 'Xoay vật đã lắp 90°: bấm chuột phải vào vật, hoặc rê chuột lên rồi bấm phím R (chuột trái chỉ để kéo thả).',
    'Nút Kiểm tra, Gợi ý (mỗi màn': 'Nút KIỂM TRA, Gợi ý (mỗi màn 1 lần, dùng thì mất ★3), Làm lại, Chọn màn.',
    'Gợi ý (Excel Final, đợt 26)': 'Gợi ý: mỗi màn 1 lần (dùng rồi thì mất ★3, bấm Làm lại không lấy lại được). Khung VienGoiY nháy ở ô sai đầu tiên, '
                                   'BongGoiY hiện mờ mảnh đúng 2,2 giây, Đóm nói ô đó cần gì và vì sao.',
    'PHÍM TEST': 'PHÍM TEST (chỉ chạy khi biến toàn cục CheDoTest = 1; đặt CheDoTest = 1 trong Preview để thử): F2 lắp lời giải đúng (External Layout "L<số màn>_Dung").',
    'Tắt đèn: làm tối đèn': 'Tắt đèn: làm tối đèn và bỏ quầng sáng trước mỗi lần kiểm tra và khi mạch thay đổi (TatDen = 1).',
    'KIỂM TRA MẠCH. Đi dọc dây': 'KIỂM TRA MẠCH. Đi dọc dây từ đầu + của pin, mỗi bước sang một ô, cho tới khi về đầu − (mạch kín) hoặc gặp lỗi. '
                                 'Kết quả ghi vào KetQua (OK hoặc mã lỗi, xem BẢNG MÃ KẾT QUẢ ở trang "Sự kiện chung các màn").',
    'Bước 1 (khi bấm Kiểm tra': 'Bước 1 (khi bấm KIỂM TRA): đặt lại mọi biến của lần kiểm tra trước, bật DangKiemTra = 1 để 2 bước sau chạy tiếp ngay trong khung hình này.',
    'Bước 2: chỉ chạy khi chưa có kết quả': 'Bước 2: chỉ chạy khi chưa có kết quả (KetQua rỗng). Tìm pin xuất phát (ưu tiên pin có sẵn của màn), rồi đi sang ô kề với đầu + của pin. Không có pin → E8.',
    'Gặp pin/nguồn': 'Gặp pin: khác pin xuất phát → THUA_NGUON; về đúng pin xuất phát từ đầu − → mạch kín.',
    'Ô không có đầu dây ở cạnh đi vào': 'Ô không có đầu dây ở cạnh đi vào → mạch hở (E1).',
    'Đèn LED: dòng điện vào đúng cạnh': 'Đèn LED: dòng điện vào đúng đầu + thì sáng được; vào ngược thì LedNguoc = 1 và ghi mã lỗi vào LinhKien.Loi (món cố định ghi NGUOC_DAY).',
    'Tìm cạnh đi ra': 'Tìm cạnh đi ra: cạnh có đầu dây còn lại (khác cạnh đi vào).',
    'Bước 4: chọn mã KetQua': 'Bước 3: chọn mã KetQua từ những gì bước 2 ghi nhận (xem BẢNG MÃ KẾT QUẢ), rồi tắt DangKiemTra.',
    'Chọn mã kết quả theo thứ tự ưu tiên': 'Chọn mã kết quả theo thứ tự ưu tiên: THUA_NGUON, E8, E1; nếu mạch kín: NGUOC_PIN, NGUOC_DAY, DIOT_NGUOC (điốt chặn dòng nên xét trước chập mạch), '
                                           'E3 (không qua đèn), E4, SW_OFF, DEN_NGOAI, CT_NGOAI, DEN_KHAY, KHAY_CON, SAI_SO_DO; không có lỗi nào → OK. '
                                           'Mã nào được chọn trước thì giữ, các event sau chỉ chạy khi KetQua còn rỗng.',
    'Đợt 25: mạch kín nhưng': 'Mạch kín nhưng còn đèn / đèn LED (DEN_NGOAI) hoặc công tắc (CT_NGOAI) nằm ngoài vòng mạch (QuaMach = 0, do bước Đi dây chính đánh dấu), '
                              'hoặc khay còn đèn chưa lắp (DEN_KHAY) thì chưa thắng.',
    'Đợt 26, luật dùng khay': 'Luật dùng khay: DungHet = "tat_ca" (màn 1-4, 6, 17-20) phải lắp hết đồ của khay; "linh_kien" (màn 7-16) phải lắp hết pin, công tắc, điốt, LED. '
                              'Vòng lặp đi qua từng loại trong ThuTuKhay, đếm món người chơi đã lắp (CoSan = 0) của loại đó (DemDat); ít hơn số trong khay gốc thì '
                              'KetQua = KHAY_CON và TenConLai = tên món còn thiếu.',
    'Hiện lời Đóm theo mã KetQua': 'Hiện lời Đóm theo mã KetQua, đếm số lần sai, nháy viền đỏ ô lỗi (OLoiCot, OLoiHang), thắp đèn khi đúng.',
    'Mạch ĐÚNG: đèn sáng': 'Mạch đúng: đèn sáng (màu gốc + quầng sáng vàng). Mạch sai thì đèn không sáng, để người chơi không nhìn đèn mà đoán mò.',
    '(Đợt 29) Mảnh cố định': 'Mảnh cố định (CoDinh = 1: không gỡ, không xoay được) có "ô không chỉnh sửa" của nhóm (animation "codinh" của NenOVat) lót bên dưới. '
                             'Ô cấm (Loai = o_khoa) có hình riêng nên không lót. Xoá rồi vẽ lại mỗi khung hình nên luôn đúng vị trí.',
    'Nút Chơi: vào thẳng bản đồ': 'Nút Chơi: vào bản đồ chọn màn. Nút Sổ tay mở các mục kiến thức. Chỉ chạy khi thả chuột. Nút Cài đặt mở bảng chỉnh âm lượng; lúc bảng mở thì hai nút kia không bấm được.',
    'BẢN ĐỒ LÀNG.': 'BẢN ĐỒ LÀNG. Mỗi ngôi nhà (Nha) là một màn: SoThuTu = số màn, Trang = trang 1 (nhà 1-15) hoặc 2 (nhà 16-20). Số nhà (TxtSoNha) và 3 ngôi sao '
                    '(SaoNha, ThuTu = 0..2) đặt sẵn cạnh mỗi nhà. ManMoiNhat = màn mới nhất được chơi.',
    'Bấm nhà đã mở': 'Bấm nhà đã mở (SoThuTu <= màn mới nhất) để chơi màn đó; nhà chưa mở thì kêu "sai". Nút trang đổi trang; nút Về menu.',
    'SỔ TAY CỦA ĐÓM.': 'SỔ TAY CỦA ĐÓM. Nội dung các trang nằm ở biến toàn cục SoTayTrang (thứ tự = thứ tự nhận đồ): Ma, Ten, MoKhoa (thắng màn này thì nhận đồ), '
                       'KiHieu (màn mở kí hiệu), MoTa, GhiChu (mỗi câu kèm màn phải thắng). Trang của đồ chưa nhận thì không hiện (SoTrangMo = số trang đã mở, '
                       'hàng biểu tượng tự căn giữa). TrangSoTayMo >= 0 thì mở đúng trang đó.',
}
DOI_DAU = [  # bỏ dấu vết "đợt"
    (r'\s*\((?:Excel Final, )?[Đđ]ợt \d+\w?\)', ''), (r'(?:(?<=^)|(?<=\. )|(?<=: ))[Đđ]ợt \d+\w?(?: \([^)]*\))?: ', ''),
    (r'[,;] đợt \d+\w?', ''), (r' \(Excel Final\)', ''), (r'\s*\(đợt \d+\w?[^)]*\)', ''), (r' \(góp ý chơi thử lượt 2\)', ''),
]
n_xoa = n_sua = 0
for s, evs in moi_danh_sach(d):
    n_xoa += xoa_event(evs, lambda e: e['type'].endswith('Comment') and e['comment'].startswith(XOA))
    for e in duyet(evs):
        if not e['type'].endswith('Comment'):
            continue
        c0 = e['comment']
        for dau, moi in THAY.items():
            if c0.startswith(dau):
                e['comment'] = moi
        m = re.match(r'Scene của màn (\d+): ', e['comment'])
        if m:
            k = m.group(1)
            e['comment'] = ('Màn %s: khi vào scene đặt LevelHienTai = %s và chạy video nền. Toàn bộ cách chơi nằm chung trong External Events '
                            '"Sự kiện chung các màn" (Link bên dưới). Dữ liệu riêng của màn nằm trong biến toàn cục DuLieuLevel.L%s.' % (k, k, k))
        for a, b in DOI_DAU:
            e['comment'] = re.sub(a, b, e['comment'])
        e['comment'] = e['comment'][:1].upper() + e['comment'][1:]
        n_sua += e['comment'] != c0
for l in LEVELS:
    k = l['name'][5:]
    a = tim(l['events'], 'SetNumberVariable(LevelHienTai, =, %s)' % k)
con_dot = [e['comment'][:90] for _, evs in moi_danh_sach(d) for e in duyet(evs) if e['type'].endswith('Comment') and re.search(r'[Đđ]ợt \d', e['comment'])]
assert not con_dot, con_dot

# ---------------------------------------------------------------- c) bảng biến
BIEN = {
 'Biến toàn cục (cả game)': [
  ('LevelHienTai', 'số màn đang chơi (1..20)'), ('ManCuoi', 'số màn của game (20)'), ('MoKhoa', 'màn cao nhất đã mở'),
  ('Sao', 'số sao từng màn: Sao.L1 … Sao.L20'), ('DuLieuLevel', 'dữ liệu từng màn (L1 … L20): tên, lời thoại, đồ trong khay (Khay), đáp án (DapAn), luật riêng của màn'),
  ('DungCu', 'bảng dụng cụ: tên (Ten, TenThuong), hình kí hiệu (IconKiHieu), màn mở kí hiệu (MoKiHieu), câu gợi ý (GoiYCan, GoiYXoay)'),
  ('ThuTuKhay', 'thứ tự các loại đồ trong khay'), ('SoTayTrang', 'nội dung các trang Sổ tay'), ('TrangSoTayMo', 'trang Sổ tay cần mở khi vào (-1 = trang mặc định)'),
  ('TuBangThang', 'không còn dùng (đợt sau sẽ dùng lại cho nút Sổ tay trong màn)'),
  ('SaiTichLuy', 'số lần sai của màn ManTichLuy (giữ khi bấm Làm lại)'), ('GoiYTichLuy', 'số gợi ý đã dùng của màn ManTichLuy'), ('ManTichLuy', 'màn mà hai số trên thuộc về'),
  ('TheGTDaXem', 'thẻ giới thiệu đồ mới nào đã xem trong lần mở game này'), ('CheDoTest', '1 = bật phím test F2'),
  ('NhacNen', 'bản nhạc nền đang phát ("menu", "man", "bang_chuyen")'), ('AmLuongNhac', 'âm lượng nhạc nền 0..100'), ('AmLuongHieuUng', 'âm lượng tiếng hiệu ứng 0..100'),
  ('CDMo', '1 = bảng Cài đặt đang mở'), ('CDDaTao', '1 = đã tạo hình bảng Cài đặt'), ('CDKeo', 'thanh âm lượng đang kéo ("nhac" / "hieuung")'),
  ('TrangThaiTruocCD', 'TrangThaiGame trước lúc mở Cài đặt (đóng bảng thì trả lại)')],
 'Biến của màn chơi: trạng thái': [
  ('MaMan', '"L" + số màn, để đọc DuLieuLevel[MaMan]'),
  ('TrangThaiGame', '"choi" đang chơi · "xemthe" đang xem thẻ · "caidat" đang mở Cài đặt · "thang_cho" vừa thắng, chờ bảng thắng · "thang" đang hiện bảng thắng'),
  ('TrangThaiTruocThe', 'TrangThaiGame trước lúc hiện thẻ'), ('DaVaoManXong', '1 = hiệu ứng vào màn đã chạy xong'),
  ('BangChuyen', '1 = màn băng chuyền (5, 10, 15)'), ('BangVoTan', '1 = băng chở dây chạy mãi (màn 5)'), ('CoKim', '1 = màn có kìm'),
  ('KhongXoay', 'khác rỗng = màn không xoay được, chứa câu Đóm giải thích'), ('DungHet', 'luật dùng khay: "tat_ca" hoặc "linh_kien"'),
  ('SoDoKieu', 'màn có sơ đồ: "hien", "nho", "nhoe" (rỗng = không có)'), ('ThoiGianChoi', 'số giây đã chơi'), ('ThoiGianMuc', 'thắng trong số giây này thì được ★2'),
  ('DemNguoc', '1 = hiện đồng hồ đếm ngược (màn 8)'), ('HetGio', '1 = quá ThoiGianMuc')],
 'Biến của màn chơi: khay, kéo thả, xoay': [
  ('SoLuongKhay', 'số đồ còn trong khay theo loại (SoLuongKhay.pin …)'), ('KhayThem', 'loại đồ đặt sẵn mà người chơi gỡ được về khay'),
  ('SoOKhay', 'số ô khay'), ('LoaiKhayDangXet', 'loại đồ đang xét trong vòng lặp'),
  ('DangGiuChuot', '1 = chuột trái đang giữ (để mỗi lần nhấn chỉ xử lý một lần)'), ('DangKeo', '1 = đang kéo vật hoặc kìm (các thao tác khác tạm dừng)'),
  ('DangKeoKim', '1 = đang kéo kìm'), ('CheDoGo', '1 = đang ở chế độ gỡ bằng kìm'), ('ChoNhacKhoiKhay', '1 = vừa bấm vào ô khay, chờ kéo đi đủ xa mới lấy đồ ra'),
  ('ChuotBamX, ChuotBamY', 'chỗ bấm chuột vào ô khay'), ('ChuotBamVatX, ChuotBamVatY', 'chỗ bấm chuột vào vật trên bảng'),
  ('LoaiKhayDangKeo, LoaiVatDangKeo', 'loại đồ đang kéo từ khay'), ('HuongDangKeo', 'hướng của đồ vừa lấy từ khay'),
  ('OThaCot, OThaHang', 'ô dưới chuột lúc thả'), ('OChoPhepTha', '1 = ô đó thả được'), ('ODaCoVat', '1 = ô đó đã có vật'),
  ('VuaThaVat', '1 trong khung hình vừa thả vật, để cú thả không bấm nhầm nút'), ('TatDen', '1 = mạch vừa đổi, tắt đèn'),
  ('SoVatNguoiChoi', 'số vật người chơi đã lắp')],
 'Biến của màn chơi: băng chuyền': [
  ('SoTrenBang', 'số món mỗi loại đang ở trên băng'), ('SoViTri', 'số chỗ trên băng'), ('SoChoBang', 'số chỗ trên băng lúc đầu'),
  ('BangOff', 'quãng băng đã chạy'), ('DaiBang', 'chiều dài vòng băng (px)'), ('DemBang, ChoDoi', 'biến tạm khi xáo trộn băng'),
  ('DemCho, ChoBan, ChoTrong, ChoTrongKhuat', 'biến tạm khi tìm chỗ trống để đưa món gỡ về lại băng')],
 'Biến của màn chơi: kiểm tra mạch': [
  ('YeuCauKiemTra', '1 = vừa bấm KIỂM TRA'), ('DangKiemTra', '1 = đang kiểm tra (trong khung hình này)'), ('HienKetQua', '1 = đã có kết quả, Đóm nói'),
  ('NguonCot, NguonHang', 'ô của pin xuất phát'), ('PinCoDinh', '1 = pin xuất phát là pin có sẵn'), ('TimThay', '1 = đã tìm được pin xuất phát'),
  ('DiCot, DiHang', 'ô đang đi tới'), ('CanhVao, CanhRa', 'cạnh đi vào / đi ra của ô đang xét'), ('SoBuocDi', 'số bước đã đi (chặn vòng lặp vô tận)'),
  ('TrangThaiDi', '"" đang đi · "kin" về tới pin · "E1" đứt · …'), ('CoDen', '1 = dòng điện đi qua ít nhất một đèn'),
  ('LedNguoc, DiotNguoc', '1 = có đèn LED / điốt bị ngược'), ('CoDinhNguoc', '1 = món bị ngược là món cố định'), ('TenNguoc', 'tên món bị ngược (để Đóm nói)'),
  ('CongTacMo', '1 = có công tắc đang tắt trên vòng mạch'), ('KetQua', 'mã kết quả (xem BẢNG MÃ KẾT QUẢ)'), ('OLoiCot, OLoiHang', 'ô nháy đỏ (-1 = không có)'),
  ('TenConLai', 'tên món khay còn thiếu (KHAY_CON)'), ('DemKhay, DemDat', 'biến đếm khi xét khay'), ('DemDC, KhopDC', 'biến đếm khi so với sơ đồ (màn 12)')],
 'Biến của màn chơi: Đóm, gợi ý, sao': [
  ('SoLanSai', 'số lần bấm KIỂM TRA sai'), ('SoGoiYDaDung', 'số gợi ý đã dùng (≥ 1 thì mất ★3)'), ('SoSao', 'số sao của lần thắng'),
  ('ChoGoiY', '1 = đã bấm Gợi ý một lần, bấm nữa trong 8 giây thì hiện'), ('GoiYCot, GoiYHang', 'ô sai đầu tiên mà gợi ý chỉ ra'),
  ('GoiYSo', 'thứ tự của ô sai sớm nhất đã thấy (hàng × 8 + cột; 99 = chưa thấy)'), ('GoiYKieu', 'kiểu sai: thieu, sai_mon, sai_huong, chua_bat, thua'),
  ('GoiYDA', 'ô đáp án ứng với ô sai'), ('DemDapAn', 'biến đếm khi đi qua đáp án'), ('GoiYCau, GoiYAnh', 'câu Đóm nói và hình mờ của gợi ý'),
  ('CauThoaiCu', 'câu thoại trước (để biết lúc nào đổi câu)'), ('LoiVuaBao', 'câu báo lỗi vừa nói'), ('MauDuoi', 'màu đuôi Đóm: 1 xanh, 2 đỏ'),
  ('TheKiHieuMan, TheDaMo, LoiGiaiThichKiHieu, TheGioiThieu', 'thẻ kí hiệu / thẻ giới thiệu đồ mới của màn'),
  ('SoLanXemLai, DangHienSoDo', 'nút xem lại sơ đồ (màn 13)'), ('DemO', 'biến đếm khi vẽ lưới'),
  ('DoLechKhungPhai, DoLechKhay, DoLechThoai, DoLechBangThang', 'độ trượt của hiệu ứng giao diện')],
 'Biến của mỗi vật trên bảng (LinhKien)': [
  ('Loai', 'loại vật: pin, den, congtac, diot, led, day_thang, day_goc, o_khoa'), ('LoaiKhay', 'loại ô khay mà vật trở về'),
  ('Cot, Hang', 'ô trên bảng (-1 = chưa tính)'), ('Huong', 'hướng xoay (xem BẢNG HƯỚNG XOAY)'), ('CoDinh', '1 = có sẵn, không gỡ, không xoay'),
  ('CoSan', '1 = đặt sẵn trong bố cục màn'), ('Bat', 'công tắc: 1 bật, 0 tắt'), ('CanhHo', 'CanhHo.tren/phai/duoi/trai = 1: cạnh có đầu dây'),
  ('CanhCucCong', 'cạnh có đầu +'), ('CanCapNhat', '1 = cần tính lại cạnh và hình'), ('LaKiHieu', '1 = đã vẽ bằng kí hiệu'),
  ('BuocBienKiHieu', 'hiệu ứng biến thành kí hiệu: 1 thu nhỏ, 2 phóng, 3 xong'), ('DangBiKeo', '1 = đang bị kéo'), ('LayTuKhay', '1 = vừa lấy từ khay'),
  ('CuCot, CuHang', 'ô cũ (trả về nếu thả sai chỗ)'), ('DangLac', 'đang lắc'), ('QuaMach', '1 = dòng điện đi qua vật này'),
  ('Loi', 'mã lỗi của vật bị ngược (để nháy đúng ô)'), ('CoTrongDapAn', 'biến tạm của Gợi ý: 1 = vật nằm ở ô có trong đáp án')],
 'Biến của mỗi ô khay (OKhay)': [
  ('LoaiKhay, LoaiVat', 'loại đồ của ô khay'), ('Huong', 'hướng của món (băng chuyền)'), ('ViTri', 'chỗ của món trên băng'),
  ('GocX, GocY', 'vị trí gốc'), ('TiLe, TiLeMucTieu', 'cỡ hiện tại / cỡ muốn tới (hiệu ứng phóng to)'), ('CoNhipTho', '1 = "thở" nhẹ'), ('DangChon', '1 = đang được bấm')],
}
# kiểm: bảng biến nói đủ mọi biến của màn 1, toàn cục, LinhKien
co = {x.strip() for nhom in BIEN.values() for ten, _ in nhom for x in ten.split(',')}
L1 = scene(d, 'Level1')
can = {v['name'] for v in d['variables']} | {v['name'] for v in L1['variables']} | {v['name'] for v in next(o for o in L1['objects'] if o['name'] == 'LinhKien')['variables']}
assert not (can - co), sorted(can - co)
i = next(i for i, e in enumerate(CHUNG) if e.get('comment', '').startswith('BẢNG TÊN DÙNG'))
CHUNG[i:i + 1] = [CM('BẢNG BIẾN – ' + nhom + '\n' + '\n'.join('• %s: %s' % x for x in ds)) for nhom, ds in BIEN.items()]
with open('tai_lieu/BANG_BIEN.md', 'w', encoding='utf8') as f:
    f.write('# Bảng biến của Điện Đóm\n\nTự sinh bởi tools/da_chay/dot31_don_4_chu_thich.py (đợt 31); bản trong game nằm ở đầu trang event "Sự kiện chung các màn".\n'
            'Object trên bảng mạch: LinhKien = mọi vật đặt trên bảng; OKhay = ô đồ trong khay; NutKim = cái kìm; NenOVat = ô nền dưới vật cố định; '
            'TheKiHieu = thẻ "Vật thật → Kí hiệu".\n')
    for nhom, ds in BIEN.items():
        f.write('\n## %s\n\n| Biến | Nghĩa |\n|---|---|\n' % nhom)
        f.writelines('| %s | %s |\n' % x for x in ds)

save(d)
print('bỏ %d bố cục _Sai; xoá %d chú thích cũ, sửa %d chú thích; thêm %d bảng biến' % (n_sai, n_xoa, n_sua, len(BIEN)))
