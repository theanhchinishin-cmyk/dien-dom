# Nội dung các chương của tài liệu "Đọc hiểu code Điện Đóm". File này do tools/tao_tai_lieu_hieu_code.py nạp vào (dùng các hàm CHUONG, EV, R, BANG, ANH... ở đó).
# Viết `code` trong dấu huyền, **đậm** trong hai sao. R(trang, số, chữ) kiểm tra event đó có thật và có chứa chữ đó.
KT1, KT2, KT3 = 'Kiểm tra mạch - Bắt đầu', 'Kiểm tra mạch - Đi dây chính', 'Kiểm tra mạch - Kết luận'
bang_man = lambda n: {(c, h): (l, g) for l, c, h, g in MAN[n]['DapAn']}
khoa_man = lambda n: {(x[1], x[2]) for x in MAN[n]['CoSan'] if x[0] == 'o_khoa'}
M1, K1 = bang_man(1), khoa_man(1)
M1_thieu = {k: v for k, v in M1.items() if k != (3, 1)}
M1_nham = {**M1_thieu, (3, 2): ('day_thang', 0)}
r_ok, q_ok, tt_ok, _ = di(M1); r_ho, q_ho, tt_ho, o_ho = di(M1_nham); r9, q9, tt9, _ = di(bang_man(9))
assert (tt_ok, len(q_ok), tt_ho, o_ho, tt9) == ('kin', 8, 'E1', (3, 1), 'kin')
DAU_DI = ['Bước', 'Ô đang tới', 'Vào từ cạnh', 'Game thấy gì', 'Ra cạnh', '`TrangThaiDi`']
dong_di = lambda r: [[a, b, c, g, x, '<code>%s</code>' % t] for a, b, c, g, x, t in r]

# ================================================================ 0
CHUONG('c0', 'Đọc phần này trước', 'Cả game gói trong năm câu, và nên đọc theo thứ tự nào.', f'''
<h3 id="c0-1">Cả game trong năm câu</h3>
<ol class="nam">
<li>Game có **{len(d['layouts'])} màn hình** (GDevelop gọi là scene): Menu, Bản đồ làng, 20 màn chơi, Sổ tay và cảnh truyện.</li>
<li>20 màn chơi **dùng chung một bộ luật**, chia thành {len(THU_TU)} trang event. Mỗi màn chỉ khác nhau ở dữ liệu: tên màn, đồ trong khay, mạch đặt sẵn.</li>
<li>Bảng mạch là lưới 8 cột × 5 hàng. Mỗi món trên bảng tự nhớ ba điều: mình là món gì, đang ở ô nào, đang quay hướng nào.</li>
<li>Bấm KIỂM TRA thì game **lần theo dây từ cực + của pin**, đi từng ô một, xem có về được cực − không.</li>
<li>Kết quả được ghi vào **một biến tên `KetQua`**. Các trang sau chỉ việc đọc biến này để Đóm nói, để đèn sáng, để tính sao.</li>
</ol>
{NOI('Nếu thầy bảo "em giới thiệu code đi", bạn nói lại đúng năm câu trên là đủ một phút mở đầu. Phần còn lại của tài liệu giải thích kĩ từng câu.')}
<h3 id="c0-2">Đọc theo thời gian bạn có</h3>
{BANG(['Bạn có', 'Đọc gì', 'Đọc xong làm được gì'], [
 ['30 phút', 'Năm câu ở trên, rồi chương 4 (một lượt chơi màn 1) và chương 8 (câu hỏi)', 'Kể được game chạy thế nào, trả lời được câu hỏi cơ bản'],
 ['Một buổi tối', 'Chương 1 đến 5 theo thứ tự, vừa đọc vừa mở GDevelop', 'Mở trang nào cũng biết nó làm gì, giảng được phần kiểm tra mạch'],
 ['Cần tra một trang', 'Chương 6 và 7, mỗi trang event có một mục riêng', 'Biết trang đó chạy khi nào, dùng biến nào, event nào quan trọng nhất'],
])}
<h3 id="c0-3">Cách tài liệu trích code</h3>
<p>Mỗi event trong game được vẽ lại thành một khung như dưới đây. Đây là event thật, lấy từ trang "Nút bấm":</p>
{EV('Nút bấm', '1.2', 'Nếu người chơi vừa thả chuột trên nút KIỂM TRA, đang ở lúc chơi và không kéo món nào, thì ghi nhớ rằng người chơi muốn kiểm tra mạch.', 'NutKiemTra')}
<ul>
<li>**Bên trái** là điều kiện, **bên phải** là việc sẽ làm. GDevelop cũng bày hai cột y như vậy.</li>
<li>Số <span class="so">1.2</span> là vị trí: event thứ 1 của trang, rồi event con thứ 2 bên trong nó. Đếm từ trên xuống, **tính cả dòng chú thích**.</li>
<li>Chữ xanh lá như <b class="ob">NutKiemTra</b> là tên vật trên màn hình. Chữ nền xám như `YeuCauKiemTra` là tên biến hoặc công thức.</li>
<li>Nhãn như {R('Kéo thả', '1.5', 'ChoNhacKhoiKhay')} nghĩa là "mở trang Kéo thả, tìm event 1.5".</li>
</ul>
''')

# ================================================================ 1
hinh_loc = '<svg viewBox="0 0 640 160" class="so_do" role="img" aria-label="Điều kiện lọc ra bóng đèn, hành động chỉ tô bóng đèn">' + ''.join(
    f'<g transform="translate({x} 34)"><rect width="52" height="52" rx="8" class="{"chon" if l == "den" else "thg"}"/>{mon(l, g, 26, 26, 44)}<text x="26" y="70" class="n">{t}</text></g>' for x, l, g, t in
    [(10, 'pin', 0, 'pin'), (72, 'day_thang', 0, 'dây'), (134, 'den', 1, 'bóng đèn'), (196, 'day_goc', 0, 'dây cong')]) + \
    f'<text x="130" y="20" class="d">Trên bảng có 4 LinhKien</text><text x="354" y="20" class="d">Điều kiện: Loai = "den"</text><text x="550" y="20" class="d">Hành động: tô xám</text><path d="M262 60H306" class="mt"/><path d="M402 60H500" class="mt"/><g transform="translate(328 34)"><rect width="52" height="52" rx="8" class="chon"/>{mon("den", 1, 26, 26, 44)}<text x="26" y="70" class="n">chỉ còn bóng đèn</text></g><g transform="translate(524 34)"><rect width="52" height="52" rx="8" class="thg"/><g style="filter:grayscale(1) brightness(.75)">{mon("den", 1, 26, 26, 44)}</g><text x="26" y="70" class="n">chỉ bóng đèn bị tô</text></g><text x="320" y="140" class="n">Pin và dây không bị ảnh hưởng, vì đã bị loại ở bước lọc</text></svg>'

CHUONG('c1', 'GDevelop trong 15 phút', 'Vừa đủ khái niệm để đọc được mọi event của game.', f'''
<h3 id="c1-1">Sáu từ cần biết</h3>
{BANG(['Từ', 'Hiểu đơn giản là', 'Trong Điện Đóm'], [
 ['**Scene**', 'Một màn hình của game', '`Menu`, `ChonLevel`, `Level1` … `Level20`, `SoTay`, `CotTruyen`'],
 ['**Object** (vật)', 'Cái khuôn. Khai báo một lần, đúc ra bao nhiêu cũng được', '<b class="ob">LinhKien</b> là khuôn của mọi món trên bảng'],
 ['**Instance**', 'Từng cái được đúc ra từ khuôn, đang nằm trên màn hình', 'Màn 1 có 1 pin, 1 bóng đèn, vài đoạn dây: tất cả đều là instance của <b class="ob">LinhKien</b>'],
 ['**Biến**', 'Một ô nhớ có tên, cất số hoặc chữ', '`KetQua` cất chữ "OK" hoặc mã lỗi'],
 ['**Event**', 'Một câu "Nếu … thì …"', f'Cả game có {TONG} event'],
 ['**External Events**', 'Một trang event để riêng, nhiều scene gọi chung', f'{len(d["externalEvents"])} trang. Scene gọi bằng dòng **Link**'],
])}
<h3 id="c1-2">Game chạy lại toàn bộ event khoảng 60 lần mỗi giây</h3>
<p>Đây là điều khác nhất so với đọc một bài văn. GDevelop không đọc event một lần rồi thôi. Nó đọc **từ trên xuống dưới, hết trang thì vẽ màn hình, rồi đọc lại từ đầu**. Mỗi vòng như vậy gọi là một **khung hình**.</p>
<div class="hang"><span>Đọc event 1</span><i></i><span>Đọc event 2</span><i></i><span>… đến event cuối</span><i></i><span>Vẽ màn hình</span><i></i><span class="lai">Quay lại event 1</span></div>
<p>Từ đó có hai hệ quả:</p>
<ul><li>**Thứ tự rất quan trọng.** Event ở trên ghi biến, event ở dưới đọc được ngay trong cùng khung hình.</li>
<li>**Phần lớn event đứng chờ.** Mỗi khung hình nó hỏi lại điều kiện một lần, thấy sai thì bỏ qua. Đến lúc người chơi thả chuột đúng chỗ, điều kiện mới đúng và nó mới làm việc.</li></ul>
<h3 id="c1-3">Đọc một event theo ba bước</h3>
{BUOC('Đọc cột trái, nối các dòng bằng chữ **"và"**. Tất cả phải đúng thì event mới chạy.', 'Đọc cột phải, nối các dòng bằng chữ **"rồi"**. Máy làm lần lượt từ trên xuống.', 'Nếu có event con thụt vào trong, đọc tiếp: event con **chỉ được xét khi event cha đúng**, và chạy sau hành động của cha.')}
{EV('Kéo thả', '1.3', 'Nếu vừa nhấn chuột vào một ô khay thì xem ô đó đựng loại gì. Loại đó còn thì chuẩn bị lấy ra. Hết rồi thì Đóm nói "Món này hết rồi".', 'LoaiKhayDangXet', dkc=[0, 3, 4, 5], con=[('1', [0, 1, 2]), ('2',)])}
<p>Hai event con ở trên giống hai nhánh "còn hàng" và "hết hàng". Cùng một lúc chỉ có một nhánh đúng.</p>
{TUHOI('Người chơi nhấn chuột trên nút KIỂM TRA nhưng kéo ra ngoài rồi mới thả. Game có kiểm tra mạch không? (Không. Event đòi "vừa thả chuột" **và** "chuột nằm trên nút" cùng đúng trong một khung hình.)')}
<h3 id="c1-4">Điều kiện về vật là một cái rây</h3>
<p>Đây là chỗ người mới hay hiểu nhầm nhất. Khi điều kiện nhắc tới một vật, GDevelop **lọc ra những instance thoả mãn**. Hành động phía sau chỉ tác động lên những cái còn lại trong rây.</p>
<figure class="hinh">{hinh_loc}</figure>
{EV('Tắt đèn khi mạch đổi', '1.4.2', 'Trong tất cả LinhKien, chỉ giữ lại đèn LED, rồi tô chúng thành màu xám tím (đèn tắt).', '175;175;190')}
{CHUY('Nếu event không có điều kiện nào về vật thì hành động tác động lên **tất cả** instance của vật đó.')}
<p>Kiểu lọc gặp nhiều nhất trong game là lọc theo ô: "có LinhKien mà `Cot` bằng `DiCot`" và "có LinhKien mà `Hang` bằng `DiHang`". Đọc gọn là: **lấy món đang nằm ở ô đó**.</p>
<h3 id="c1-5">Ba loại biến</h3>
{BANG(['Loại', 'Sống bao lâu', 'Ví dụ'], [
 ['Biến toàn cục', 'Suốt cả game, sang màn khác vẫn còn', '`LevelHienTai` (đang ở màn mấy), `MoKhoa` (đã mở tới màn mấy), `DuLieuLevel` (dữ liệu 20 màn)'],
 ['Biến của scene', 'Mất khi rời màn', '`KetQua`, `DangKeo`, `ThoiGianChoi`'],
 ['Biến của vật', 'Mỗi instance có một bản riêng', '`LinhKien.Loai`, `LinhKien.Huong`. Món này xoay thì món kia không đổi'],
])}
<p>Có biến chứa nhiều ngăn con, viết bằng dấu chấm hoặc ngoặc vuông. `DuLieuLevel.L1.Ten` là "ngăn L1, trong đó lấy ngăn Ten". Viết `DuLieuLevel[MaMan].Ten` cũng vậy, nhưng tên ngăn lấy từ biến `MaMan`. Nhờ thế cùng một dòng code dùng được cho cả 20 màn.</p>
<h3 id="c1-6">Biến cờ: cách các trang nhắn tin cho nhau</h3>
<p>Các trang chạy nối đuôi nhau, không trang nào gọi được trang khác giữa chừng. Muốn nhắn việc cho nhau, chúng dùng **biến cờ**: một trang phất cờ (đặt bằng 1), trang phía dưới thấy cờ thì làm việc rồi hạ cờ (đặt về 0).</p>
{BANG(['Cờ', 'Ai phất', 'Ai thấy và làm gì'], [
 ['`YeuCauKiemTra`', 'Nút bấm', 'Kiểm tra mạch - Bắt đầu: chạy kiểm tra'],
 ['`HienKetQua`', 'Kiểm tra mạch - Kết luận', 'Đóm thông báo: nói kết quả'],
 ['`TatDen`', 'Kéo thả, Xoay vật, Kìm gỡ vật', 'Tắt đèn khi mạch đổi: tắt đèn, vì mạch đã khác'],
 ['`CanCapNhat`', 'Kéo thả, Xoay vật, Biến thành kí hiệu', 'Hình và cạnh nối: tính lại đầu dây và đổi hình'],
 ['`VuaThaVat`', 'Kéo thả, Kìm gỡ vật', 'Nút bấm: bỏ qua cú thả chuột này, để không bấm nhầm nút'],
])}
<h3 id="c1-7">Ba kiểu lặp</h3>
{BANG(['Kiểu', 'Nghĩa', 'Có trong game', 'Ví dụ thật'], [
 ['**Repeat**', 'Lặp đúng N lần', LOAI['Repeat'], f'Vẽ 40 ô lưới: {R("Khởi tạo", "1.2.5", "OLuoi")}'],
 ['**For each**', 'Lấy từng instance ra xét riêng', LOAI['ForEach'], f'Tính lại từng món cần cập nhật: {R("Hình và cạnh nối", "1.2", "CanCapNhat")}'],
 ['**While**', 'Lặp chừng nào điều kiện còn đúng', LOAI['While'], f'Đi dọc dây: {R(KT2, "1.2.6", "TrangThaiDi")}. Đây là chỗ hay nhất của game'],
])}
<p>Cả ba kiểu đều lặp **xong hết trong một khung hình**, nên người chơi không thấy độ trễ.</p>
<h3 id="c1-8">Mấy công thức hay gặp</h3>
{BANG(['Viết trong code', 'Nghĩa', 'Tính thử'], [
 ['`"L" + ToString(LevelHienTai)`', 'Đổi số thành chữ rồi ghép', 'Màn 7 cho ra `"L7"`'],
 ['`40 + 96 * Cot`', 'Ô ở cột nào thì cách mép trái bao nhiêu px', 'Cột 3: 40 + 96 × 3 = 328'],
 ['`floor((CursorX() - 40) / 96)`', 'Chuột đang ở cột nào (làm tròn xuống)', 'Chuột ở x = 376: 336 ÷ 96 = 3,5, làm tròn xuống còn 3'],
 ['`mod(Huong + 1, 4)`', 'Tăng 1, tới 4 thì quay về 0 (lấy số dư)', '0 → 1 → 2 → 3 → 0'],
 ['`1 - LinhKien.Bat`', 'Đảo bật và tắt', '1 thành 0, 0 thành 1'],
 ['`TimeDelta()`', 'Thời gian của một khung hình', 'Khoảng 0,016 giây. Cộng dồn lại thành đồng hồ'],
 ['`sin(TimeFromStart() * 2)`', 'Con số đung đưa giữa −1 và 1', 'Làm Đóm bay lơ lửng, viền nhấp nháy'],
])}
<h3 id="c1-9">Gặp câu tiếng Anh trong GDevelop thì đọc thế nào</h3>
<p>Nếu máy bạn để GDevelop tiếng Anh, event sẽ hiện bằng các câu sau. Chữ in nghiêng là chỗ thay đổi.</p>
{BANG(['GDevelop ghi', 'Nghĩa'], [
 ['At the beginning of the scene', 'Khung hình đầu tiên khi vừa vào scene'],
 ['Touch or <i>Left</i> mouse button is down', 'Đang giữ chuột trái'],
 ['Touch or <i>Left</i> mouse button is released', 'Vừa thả chuột trái (đúng một khung hình)'],
 ['The cursor/touch is on <i>NutKiemTra</i>', 'Chuột đang nằm trên nút KIỂM TRA'],
 ['Trigger once', 'Chỉ chạy một lần lúc điều kiện vừa thành đúng'],
 ['The timer <i>"thang"</i> &gt; <i>1.2</i> seconds', 'Đồng hồ tên "thang" đã chạy quá 1,2 giây'],
 ['Pick the <i>LinhKien</i> that is nearest to …', 'Chọn món gần chuột nhất'],
 ['Pause the scene and start <i>"SoTay"</i>', 'Tạm dừng màn này, mở Sổ tay đè lên'],
 ['Stop the scene and go back to the previous paused one', 'Đóng Sổ tay, quay lại màn đang dừng'],
])}
''')

# ================================================================ 2
NHOM5 = [('Chuẩn bị màn', 'Chạy đầu tiên, để mọi món có đủ thông tin', 3), ('Người chơi thao tác', 'Đọc chuột và bàn phím, đổi bảng mạch', 6), ('Kiểm tra mạch', 'Mạch đổi thì tắt đèn. Bấm KIỂM TRA hoặc GỢI Ý thì lần theo dây', 4),
         ('Báo kết quả', 'Đọc KetQua để nói, thắp đèn, cho sao', 2), ('Hình ảnh và tiện ích', 'Phần nhìn, đồng hồ, cài đặt, và hai trang ghi nhớ chuột, dọn cờ', 10)]
VIEC = {'Khởi tạo': 'Đọc dữ liệu màn, vẽ lưới, tạo khay, tạo mạch đặt sẵn', 'Hình và cạnh nối': 'Tính cạnh nào có đầu dây, chọn hình', 'Khay dụng cụ': 'Ghi số lượng còn lại', 'Kìm gỡ vật': 'Kéo kìm để gỡ món về khay',
        'Kéo thả': 'Lấy đồ từ khay, đặt vào ô, bật công tắc', 'Băng chuyền': 'Khay chạy vòng ở màn 5, 10, 15', 'Xoay vật': 'Chuột phải hoặc phím R', 'Nút bấm': 'KIỂM TRA, GỢI Ý, LÀM LẠI, CHỌN MÀN, CÀI ĐẶT', 'Phím test': 'F2 lắp sẵn lời giải, chỉ để thử game',
        'Tắt đèn khi mạch đổi': 'Mạch khác đi thì đèn tắt', KT1: 'Xoá kết quả cũ', KT2: 'Lần theo dây từ cực +', KT3: 'Chọn một mã kết quả', 'Đóm thông báo': 'Nói kết quả, ghép câu gợi ý', 'Thắng màn': 'Tính sao, lưu, bảng thắng',
        'Hiệu ứng': 'Lắc, nháy viền, phát sáng', 'Con trỏ chuột': 'Nhớ chuột đang giữ hay không', 'Nền ô': 'Nền xám dưới món cố định', 'Chuyển động giao diện': 'Trượt, nảy, chữ hiện dần', 'Biến thành kí hiệu': 'Hình thật đổi thành kí hiệu',
        'Thẻ kí hiệu': 'Thẻ giới thiệu đồ mới, kí hiệu mới', 'Sơ đồ': 'Sơ đồ mẫu ở màn 12, 13, 14', 'Đồng hồ': 'Đếm giây cho sao thứ hai', 'Cài đặt': 'Hai thanh âm lượng', 'Cuối khung hình': 'Hạ cờ VuaThaVat'}
assert [n[2] for n in NHOM5] == [3, 6, 4, 2, 10] and set(VIEC) == set(THU_TU)
_k = 0; ds_trang = ''
for t, y, n in NHOM5:
    ds_trang += f'<div class="cum"><h4>{t}</h4><p>{y}</p><ol start="{_k + 1}">' + ''.join(f'<li><b>{e_(x)}</b> <span>{VIEC[x]}</span><i>{dem(x)}</i></li>' for x in THU_TU[_k:_k + n]) + '</ol></div>'; _k += n

so_scene = '''<svg viewBox="0 0 720 330" class="so_do" role="img" aria-label="Sơ đồ đi lại giữa các scene"><defs><marker id="mt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#4F46E5"/></marker><marker id="mc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#C2410C"/></marker></defs>
<g class="hopsc"><rect x="10" y="130" width="140" height="60" rx="10"/><text x="80" y="157">Menu</text><text x="80" y="176" class="n">màn hình đầu tiên</text></g>
<g class="hopsc"><rect x="230" y="10" width="150" height="60" rx="10"/><text x="305" y="37">CotTruyen</text><text x="305" y="56" class="n">video mở đầu</text></g>
<g class="hopsc"><rect x="230" y="130" width="150" height="60" rx="10"/><text x="305" y="157">ChonLevel</text><text x="305" y="176" class="n">Bản đồ làng</text></g>
<g class="hopsc chinh"><rect x="470" y="130" width="160" height="60" rx="10"/><text x="550" y="157">Level1 … Level20</text><text x="550" y="176" class="n">màn chơi</text></g>
<g class="hopsc"><rect x="470" y="260" width="160" height="60" rx="10"/><text x="550" y="287">SoTay</text><text x="550" y="306" class="n">Sổ tay của Đóm</text></g>
<g class="hopsc"><rect x="470" y="10" width="160" height="60" rx="10"/><text x="550" y="37">CotTruyen</text><text x="550" y="56" class="n">sau màn 5, 10, 15, 20</text></g>
<path class="mt" d="M100 130V40H228"/><text x="108" y="96" class="g">bấm CHƠI lần đầu</text><path class="mt" d="M305 70V128"/><text x="313" y="104" class="g">xem xong</text>
<path class="mt" d="M150 160H228"/><text x="189" y="150" class="n">các lần sau</text><path class="mt" d="M380 160H468"/><text x="424" y="150" class="n">bấm một nhà</text>
<path class="mc" d="M550 190V258"/><text x="558" y="229" class="g">chạm vào Đóm</text><path class="mc" d="M550 130V72"/><text x="558" y="104" class="g">thắng lần đầu</text><path class="mt" d="M80 190V290H468"/><text x="92" y="281" class="g">nút SỔ TAY</text></svg>'''

CHUONG('c2', 'Bản đồ cả game', 'Có những màn hình nào, một màn chơi ghép từ đâu, trang nào chạy trước.', f'''
<h3 id="c2-1">Đi lại giữa các màn hình</h3>
<figure class="hinh">{so_scene}<figcaption>Mũi tên tím: chuyển hẳn sang scene mới, scene cũ bị đóng. Mũi tên cam: mở đè lên, màn chơi chỉ tạm dừng nên mạch đang lắp vẫn còn nguyên khi quay lại.</figcaption></figure>
<h3 id="c2-2">Màn hình chơi và tên vật trong code</h3>
{ANH('l6_dau', 'Màn 6 lúc vừa vào. Số trên hình ứng với bảng bên dưới.', [(1.8, 4.3), (47, 4.3), (24, 33), (69, 21), (69, 58), (2.6, 90), (47.5, 88), (71, 83)])}
{BANG(['Số', 'Trên màn hình', 'Tên vật trong code'], [
 ['1', 'Tên màn', '<b class="ob">TxtTenMan</b>'], ['2', 'Thanh thời gian và ngôi sao', '<b class="ob">RanhGio</b>, <b class="ob">ThanhGio</b>, <b class="ob">SaoGio</b>'],
 ['3', 'Bảng mạch: ô lưới, và mọi món nằm trên đó (kể cả ô X)', '<b class="ob">OLuoi</b>, <b class="ob">LinhKien</b>'], ['4', 'Một ô khay và chữ dưới ô', '<b class="ob">OKhay</b>, <b class="ob">TxtKhay</b>'],
 ['5', 'Cái kìm', '<b class="ob">NutKim</b> (đang nằm yên), <b class="ob">KimTheo</b> (đang kéo)'], ['6', 'Đóm và cuốn Sổ tay cầm trên tay', '<b class="ob">Dom</b>, <b class="ob">SoTayDom</b>'],
 ['7', 'Khung thoại', '<b class="ob">KhungThoai</b>, <b class="ob">TxtGo</b> (chữ hiện dần), <b class="ob">TxtThoai</b> (câu đầy đủ, ẩn)'], ['8', 'Các nút', '<b class="ob">NutKiemTra</b>, <b class="ob">NutGoiY</b>, <b class="ob">NutLamLai</b>']])}
<h3 id="c2-3">Vì sao 20 màn mà không phải viết 20 lần</h3>
<p>Mở scene `Level7` ra, bạn sẽ thấy gần như trống. Nó chỉ có một event thật và một dòng Link:</p>
{EV('scene Level7', '1.2', 'Khi vừa vào scene Level7, ghi nhớ "đang ở màn 7" và chạy video nền.', 'LevelHienTai')}
<p>Dòng tiếp theo là Link tới trang **Sự kiện chung các màn**. Trang này lại Link tới {len(THU_TU)} trang nhỏ. Cả 20 màn đều đi qua đúng con đường đó, chỉ khác con số trong `LevelHienTai`.</p>
<div class="hang"><span>Level7 đặt số 7</span><i></i><span>Sự kiện chung các màn</span><i></i><span>{len(THU_TU)} trang luật chơi</span><i></i><span>Đọc dữ liệu <code>DuLieuLevel.L7</code></span></div>
{NOI('"Em tách luật chơi ra khỏi dữ liệu. Sửa luật một chỗ thì cả 20 màn đổi theo. Muốn thêm màn thì thêm dữ liệu, không phải chép lại code."')}
<h3 id="c2-4">{len(THU_TU)} trang, chạy lần lượt từ 1 tới {len(THU_TU)}</h3>
<p>Số bên phải là số event của trang. Để ý thứ tự: người chơi thao tác trước, kiểm tra mạch sau, rồi mới báo kết quả. Nhờ vậy bấm KIỂM TRA xong là có kết quả ngay trong khung hình đó.</p>
<div class="cac_cum">{ds_trang}</div>
{CHUY('Đừng đổi chỗ các dòng Link. Ví dụ đưa "Đóm thông báo" lên trước "Kết luận" thì Đóm sẽ nói chậm một nhịp so với kết quả.')}
''')

# ================================================================ 3
def o_huong(l, g): return f'<figure>{ve_bang({(0, 0): (l, g)}, rong=1, cao=1, o=58, truc=False, lop="nho")}<figcaption>{g}</figcaption></figure>'
hang_huong = ''.join(f'<div class="hh"><b>{t}</b><div>{"".join(o_huong(l, g) for g in gs)}</div><p>{y}</p></div>' for t, l, gs, y in [
    ('Dây thẳng, công tắc', 'day_thang', (0, 1), '0 nằm ngang, 1 đứng dọc'), ('Bóng đèn', 'den', (0, 1), '0 đứng dọc, 1 nằm ngang'),
    ('Dây cong', 'day_goc', (0, 1, 2, 3), '0 dưới và phải, 1 dưới và trái, 2 trên và trái, 3 trên và phải'), ('Pin, điốt, đèn LED', 'pin', (0, 1, 2, 3), 'Đầu + ở: 0 trên, 1 phải, 2 dưới, 3 trái')])
ten_khay = lambda k: ', '.join(f'{DC[l]["TenThuong"]} ×{int(k[l]) if int(k[l]) < 99 else "∞"}' for l in BIEN['ThuTuKhay'] if int(k[l]))
def dac_biet(n):
    x = DL[f'L{n}']; r = []
    if x['Moi']: r.append('đồ mới: ' + DC[x['Moi']]['TenThuong'])
    if int(x['TuXoay']): r.append('dây tự xoay')
    if int(x['BangChuyen']): r.append('băng chuyền')
    if x['KhongXoay'] and not int(x['TuXoay']): r.append('không xoay được')
    if int(x['DemNguoc']): r.append('hết giờ Đóm nhắc')
    if x['SoDo']: r.append({'hien': 'có sơ đồ', 'nho': 'sơ đồ hiện 3 giây', 'nhoe': 'sơ đồ che 2 ô'}[x['SoDo']])
    kh = [v['TenThuong'] for v in DC.values() if int(v['MoKiHieu']) == n]
    if kh: r.append('học kí hiệu ' + ', '.join(kh))
    return ', '.join(r)
can = lambda n: ', '.join(f'{int(v)} {DC[l]["TenThuong"]}' for l, v in DL[f'L{n}']['Can'].items() if int(v))
L1 = DL['L1']

CHUONG('c3', 'Game nhớ những gì', 'Bảng mạch, từng món trên bảng, và dữ liệu của 20 màn.', f'''
<h3 id="c3-1">Bảng mạch là một lưới có toạ độ</h3>
<div class="doi"><figure class="hinh">{ve_bang(M1_thieu, K1, moi=[(3, 1)])}<figcaption>Màn 1 lúc vừa vào. Ô vàng là chỗ còn thiếu dây: cột 3, hàng 1.</figcaption></figure>
<div><p>Cột đếm từ 0 tới 7, hàng đếm từ 0 tới 4. **Đếm từ 0, không phải từ 1.** Viết ô (3, 1) nghĩa là cột 3, hàng 1.</p>
<p>Mỗi ô rộng 96 px. Góc trên bên trái của bảng ở điểm (40, 60), nên:</p>
<p class="cong">x = 40 + 96 × cột<br>y = 60 + 96 × hàng</p>
<p>Ô (3, 1) có x = 40 + 288 = **328**, y = 60 + 96 = **156**.</p></div></div>
<h3 id="c3-2">Mỗi món nhớ gì về bản thân</h3>
<p>Mọi món trên bảng, kể cả ô cấm hình chữ X, đều là <b class="ob">LinhKien</b>. Chúng chỉ khác nhau ở giá trị các biến. Đây là bóng đèn của màn 1:</p>
{BANG(['Biến', 'Bóng đèn màn 1', 'Nghĩa'], [
 ['`Loai`', '"den"', 'Là món gì: `pin`, `den`, `congtac`, `diot`, `led`, `day_thang`, `day_goc`, `o_khoa`'], ['`Cot`, `Hang`', '3 và 3', 'Đang nằm ở ô nào'], ['`Huong`', '1', 'Quay hướng nào, xem hình bên dưới'],
 ['`CoDinh`', '1', '1 là món gắn sẵn: không gỡ, không xoay được. 0 là món người chơi đổi được'], ['`CanhHo`', 'trái = 1, phải = 1, trên = 0, dưới = 0', 'Cạnh nào có đầu dây thò ra'],
 ['`CanhCucCong`', 'rỗng', 'Cạnh có đầu +. Chỉ pin, điốt, đèn LED mới có'], ['`Bat`', 'không dùng', 'Riêng công tắc: 1 bật, 0 tắt'], ['`QuaMach`', '0, thành 1 khi dòng điện đi qua', 'Lần kiểm tra gần nhất có đi qua món này không']])}
<h3 id="c3-3">Hướng xoay: một con số thay cho một tấm hình</h3>
<div class="huong">{hang_huong}</div>
<p>Trang **Hình và cạnh nối** đổi con số này thành `CanhHo`. Ví dụ dây cong hướng 0:</p>
{EV('Hình và cạnh nối', '1.2.10', 'Nếu là dây cong đang ở hướng 0 thì nó có đầu dây ở cạnh dưới và cạnh phải.', 'day_goc')}
<p>Từ đây trở đi, phần kiểm tra mạch **chỉ nhìn `CanhHo`**. Nó không cần biết món đó trông ra sao, cũng không cần biết đang vẽ hình thật hay kí hiệu.</p>
<h3 id="c3-4">Dữ liệu của một màn</h3>
<p>Biến toàn cục `DuLieuLevel` có 20 ngăn, từ `L1` tới `L20`. Đây là vài dòng trong ngăn `L1`, chép đúng từ game:</p>
{BANG(['Tên ngăn', 'Giá trị ở màn 1', 'Dùng để'], [
 ['`Ten`', e_(L1['Ten']), 'Hiện tên màn'], ['`MoDau`', e_(L1['MoDau']), 'Câu Đóm nói khi vào màn'], ['`QuaMan`', e_(L1['QuaMan']), 'Câu Đóm nói khi thắng'],
 ['`Khay.day_thang`', int(L1['Khay']['day_thang']), 'Khay có 1 dây thẳng'], ['`ThoiGian`', int(L1['ThoiGian']), 'Thắng trong 20 giây thì được sao thứ hai'], ['`CoKim`', int(L1['CoKim']), 'Màn này chưa có kìm'],
 ['`TuXoay`', int(L1['TuXoay']), 'Dây thả vào đúng ô thì tự quay đúng hướng'], ['`Can.den`', int(L1['Can']['den']), 'Trên vòng mạch phải có ít nhất 1 bóng đèn'], ['`DapAn`', '8 món, kèm ô và hướng', 'Chỉ dùng cho việc tự xoay ở màn 1']])}
<p>Mạch đặt sẵn (pin, đèn, dây có sẵn, ô cấm) không nằm trong biến mà nằm ở **External Layout** tên `L1`, `L2`…: một bản bày sẵn, mở ra xem và kéo bằng chuột được.</p>
{CHUY('Game **không so mạch của người chơi với `DapAn`**. Nhiều đường nối khác nhau vẫn có thể đúng, nên game chấm bằng cách lần theo dòng điện (chương 5).')}
<h3 id="c3-5">Bảng dữ liệu 20 màn</h3>
{BANG(['Màn', 'Tên', 'Đồ trong khay', 'Vòng mạch phải có', 'Giây', 'Riêng màn này'], [[n, e_(DL[f'L{n}']['Ten']), ten_khay(DL[f'L{n}']['Khay']) or 'khay trống', can(n), int(DL[f'L{n}']['ThoiGian']), dac_biet(n)] for n in range(1, 21)], 'man')}
<p class="mo">"Giây" là hạn để giữ sao thứ hai. Dấu ∞ là lấy không hết (màn 5, băng chuyền chạy mãi).</p>
<h3 id="c3-6">Những gì được lưu trong máy</h3>
<p>Tắt game mở lại vẫn còn tiến trình, vì game ghi vào bộ nhớ của máy (Storage, tên `DienDom`): màn cao nhất đã mở (`MoKhoa`), số sao từng màn (`SaoL1` … `SaoL20`), hai mức âm lượng, và đã xem truyện mở đầu chưa (`DaXemTruyen`). Menu đọc lại tất cả khi mở game: {R('scene Menu', '4.2', 'SceneJustBegins')}.</p>
''')

# ================================================================ 4
CHUONG('c4', 'Theo chân một lượt chơi màn 1', 'Từ lúc bấm CHƠI tới lúc thắng: mỗi cú bấm làm chạy event nào, biến nào đổi.', f'''
<p>Đây là chương nên đọc kĩ nhất. Bạn mở GDevelop, bấm Preview rồi làm theo từng cảnh. Ta sẽ **cố tình lắp sai một lần** để xem game bắt lỗi ra sao.</p>
<h3 id="c4-1">Cảnh 1. Bấm CHƠI và vào màn 1</h3>
<div class="doi can"><div>{ANH('menu', 'Scene Menu')}</div><div>{ANH('bando', 'Scene ChonLevel (hình chụp khi đã thắng 5 màn)')}</div></div>
{BUOC(f'Thả chuột trên nút CHƠI. Lần đầu mở game thì `DaXemTruyen` = 0, nên game chiếu truyện mở đầu: {R("scene Menu", "5.3", "mo_dau")}. Những lần sau vào thẳng bản đồ: {R("scene Menu", "5.2", "ChonLevel")}.',
 f'Trên bản đồ, bấm nhà số 01: {R("scene ChonLevel", "8.2", "LevelHienTai")}. Game đặt `LevelHienTai` = 1 rồi chuyển sang scene `"Level" + "1"`.')}
<h3 id="c4-2">Cảnh 2. Màn 1 được dựng lên trong một khung hình</h3>
{EV('Khởi tạo', '1.2', 'Khi vừa vào màn: ghép "L" với số màn để ra mã màn "L1", rồi mở ngăn L1 của DuLieuLevel, chép tên màn, câu chào và số đồ trong khay ra dùng.', 'MaMan', chon=[0, 1, 2, 5])}
<p>Các event con ngay bên trong nó làm tiếp, theo đúng thứ tự:</p>
{BUOC(f'Vẽ lưới: lặp 40 lần, mỗi lần một ô. Lúc số đếm `DemO` = 11 thì ô nằm ở cột mod(11, 8) = 3, hàng floor(11 ÷ 8) = 1. {R("Khởi tạo", "1.2.5", "OLuoi")}',
 f'Tạo khay: đi qua 7 loại đồ, loại nào còn thì thành một ô khay. Màn 1 chỉ có dây thẳng nên có một ô. {R("Khởi tạo", "1.2.8", "ThuTuKhay")}',
 f'Đặt mạch có sẵn từ External Layout `L1`: pin, bóng đèn, dây, các ô X. {R("Khởi tạo", "1.2.19", "CreateObjectsFromExternalLayout")}',
 f'Trang kế tiếp thấy các món mới có `CanCapNhat` = 1 nên tính ô, đầu dây và hình cho từng món. {R("Hình và cạnh nối", "1.2", "CanCapNhat")}')}
<h3 id="c4-3">Cảnh 3. Bấm KIỂM TRA khi chưa lắp gì</h3>
<p>Mạch còn hở nên phần đi dây vẫn ghi nhận lỗi. Nhưng ở cuối trang Kết luận có một event đè lên mọi mã khác:</p>
{EV(KT3, '1.6.1', 'Nếu người chơi chưa lắp món nào và không phải đang xin gợi ý, thì kết quả là TRONG (bảng trống).', 'TRONG')}
<p>Đóm nói "Cậu chưa lắp món nào, kéo đồ từ khay lên bảng trước nhé". Ô hở vẫn nháy đỏ, nhưng lần này **không tính là sai**.</p>
<h3 id="c4-4">Cảnh 4. Kéo dây ra, thả nhầm vào ô (3, 2)</h3>
{BUOC(f'**Nhấn chuột vào ô khay.** Game chưa lấy dây ra. Nó chỉ nhớ chỗ bấm và đặt `ChoNhacKhoiKhay` = 1: {R("Kéo thả", "1.3.1", "ChuotBamX")}.',
 'Kéo đi quá 10 px thì dây mới hiện ra. Bấm nhầm mà không kéo thì không mất gì:')}
{EV('Kéo thả', '1.5', 'Nếu đang chờ lấy đồ, vẫn giữ chuột, và chuột đã đi xa hơn 10 px, thì tạo một LinhKien mới ngay dưới chuột, đánh dấu là đang bị kéo, và trừ 1 trong khay.', 'ChoNhacKhoiKhay', chon=[1, 3, 7, 10, 11])}
{BUOC(f'**Giữ chuột và di.** Mỗi khung hình, món có `DangBiKeo` = 1 được đặt lại theo chuột: {R("Kéo thả", "1.14", "DangBiKeo")}.', '**Thả chuột** ở điểm (376, 300). Game đổi vị trí chuột thành ô:')}
<p class="cong">cột = floor((376 − 40) ÷ 96) = floor(3,5) = 3<br>hàng = floor((300 − 60) ÷ 96) = floor(2,5) = 2</p>
{EV('Kéo thả', '1.16.4', 'Nếu ô đó thả được và còn trống, thì món đang kéo nhận ô này làm chỗ ở, nằm khít vào ô, hết bị kéo, và báo cho hai trang khác: cần tính lại đầu dây, cần tắt đèn.', 'OChoPhepTha', chon=[0, 1, 2, 3, 5, 6])}
{TRUOCSAU([('SoLuongKhay.day_thang', 1, 0), ('LinhKien.Cot, Hang (sợi dây)', '−2, −2 (đang kéo)', '3, 2'), ('LinhKien.CanCapNhat', 0, '1, rồi về 0 ở khung hình sau'), ('DangKeo', 1, 0)])}
<h3 id="c4-5">Cảnh 5. Bấm KIỂM TRA, game bắt được lỗi</h3>
<div class="doi"><div>{ANH('l1_ho', 'Ô (3, 1) nháy viền đỏ, Đóm buồn, đuôi đỏ')}</div><div>
<p>Trong **một khung hình duy nhất**, năm trang nối tiếp nhau:</p>
<ol class="gon"><li>Nút bấm: `YeuCauKiemTra` = 1</li><li>Bắt đầu: xoá kết quả cũ, `DangKiemTra` = 1</li><li>Đi dây chính: đi tới ô (3, 1) thì hết đường</li><li>Kết luận: `KetQua` = "E1"</li><li>Đóm thông báo: nói, nháy đỏ, đếm một lần sai</li></ol></div></div>
{BANG(DAU_DI, dong_di(r_ho), 'di')}
<p>Dòng điện ra khỏi pin, rẽ qua dây cong ở (2, 1), sang phải thì gặp ô (3, 1) trống. `TrangThaiDi` đổi từ "di" thành "E1" nên vòng lặp dừng. Sợi dây lắp nhầm ở (3, 2) không được nhắc tới, vì dòng điện chưa bao giờ đi tới đó.</p>
{TRUOCSAU([('KetQua', 'rỗng', '"E1"'), ('OLoiCot, OLoiHang', '−1, −1', '3, 1'), ('SoLanSai', 0, 1)])}
<h3 id="c4-6">Cảnh 6. Chuyển dây lên ô (3, 1)</h3>
<p>Nhấc món đã lắp ({R('Kéo thả', '1.12', 'CuCot')}) thì game nhớ ô cũ vào `CuCot`, `CuHang` để trả về nếu thả sai chỗ, và phất cờ `TatDen` vì mạch đã đổi. Trang **Tắt đèn khi mạch đổi** thấy cờ thì đổi luôn câu của Đóm, để câu báo lỗi cũ không nằm lại:</p>
{EV('Tắt đèn khi mạch đổi', '1.3', 'Nếu mạch vừa đổi mà Đóm vẫn đang nói câu báo lỗi cũ, thì đổi sang câu nhắc kiểm tra lại.', 'LoiVuaBao')}
<p>Riêng màn 1 có `TuXoay` = 1: thả vào đúng ô của `DapAn` thì dây tự quay đúng hướng ({R('Kéo thả', '1.16.4.3', 'TuXoay')}).</p>
<h3 id="c4-7">Cảnh 7. KIỂM TRA lần nữa, đèn sáng</h3>
<div class="doi"><div>{ANH('l1_sang', 'Đèn sáng, đuôi Đóm xanh')}</div><figure class="hinh">{ve_bang(M1, K1, q_ok)}<figcaption>Thứ tự các ô game đi qua</figcaption></figure></div>
{BANG(DAU_DI, dong_di(r_ok), 'di')}
<p>Đi 8 bước thì về lại pin, vào từ đầu −, nên `TrangThaiDi` = "kin". Trên đường có qua đèn, không có lỗi nào, `KetQua` = **"OK"**.</p>
<h3 id="c4-8">Cảnh 8. Từ đèn sáng tới bảng thắng</h3>
<p>`TrangThaiGame` lần lượt đổi như sau. Mỗi trạng thái cho phép một số event chạy và chặn những event còn lại.</p>
<div class="hang"><span><code>choi</code><small>đang chơi</small></span><i></i><span><code>thang_cho</code><small>đèn sáng, chờ 1,2 giây</small></span><i></i><span><code>sotay_moi</code><small>chỉ màn 1 lần đầu: mời chạm Đóm</small></span><i></i><span><code>dang_xem</code><small>đang mở Sổ tay</small></span><i></i><span><code>thang_cho</code><small>quay lại</small></span><i></i><span><code>thang</code><small>bảng thắng</small></span></div>
<div class="doi can"><div>{ANH('l1_sotaymoi', 'sotay_moi: màn hình tối đi, mũi tên chỉ vào Đóm')}</div><div>{ANH('l2_thang', 'thang: bảng thắng (chụp ở màn 2)')}</div></div>
<p>Các màn khác bỏ qua hai bước giữa, đi thẳng từ `thang_cho` sang `thang`: {R('Thắng màn', '1.8', 'thang_cho')}.</p>
{TUHOI('Kể lại cảnh 5 mà không nhìn tài liệu: bấm KIỂM TRA thì năm trang nào chạy, mỗi trang ghi biến gì? Kể trôi chảy là bạn đã hiểu phần quan trọng nhất của game.')}
''')

# ================================================================ 5
hinh_kn = '<svg viewBox="0 0 520 150" class="so_do be" role="img" aria-label="Ra cạnh phải của ô này là vào cạnh trái của ô kế">' + \
    f'<g transform="translate(120 20)"><rect width="110" height="110" class="thg" rx="6"/>{mon("day_goc", 0, 55, 55, 110)}</g><g transform="translate(290 20)"><rect width="110" height="110" class="chon" rx="6"/>{mon("day_thang", 0, 55, 55, 110)}</g><path d="M234 75H286" class="mt"/><text x="60" y="66" class="d">Ra cạnh</text><text x="60" y="86" class="d">PHẢI</text><text x="460" y="66" class="d">Vào từ cạnh</text><text x="460" y="86" class="d">TRÁI</text></svg>'
UT = [('1', 'THUA_NGUON', 'Đang đi thì gặp một viên pin khác', 'Hở hoặc sai nguồn', '1.2.2', 'có'), ('2', 'E8', 'Trên bảng không có pin', '', '1.2.3', 'có'), ('3', 'E1', 'Mạch hở: ô trống, hoặc hai đầu dây không gặp nhau', '', '1.2.6', 'có'),
      ('4', 'NGUOC_PIN', 'Dòng điện vào ngược món gắn sẵn, mà pin xoay được', '', '1.4.2', 'có'), ('5', 'NGUOC_DAY', 'Như trên, nhưng pin cũng gắn sẵn nên phải đi dây lại', '', '1.4.3', 'có'), ('6', 'DIOT_NGUOC', 'Có điốt bị ngược', '', '1.4.4', 'có'),
      ('7', 'E3', 'Về tới pin mà không qua đèn nào: chập mạch', '', '1.4.5', 'có'), ('8', 'E4', 'Có đèn LED bị ngược', '', '1.4.6', 'có'), ('9', 'SW_OFF', 'Công tắc trên đường đi đang tắt', '', '1.4.7', '**không**'),
      ('10', 'DEN_NGOAI', 'Có đèn trên bảng nhưng nằm ngoài vòng mạch', '', '1.4.9', 'có'), ('11', 'CT_NGOAI', 'Có công tắc nằm ngoài vòng mạch', '', '1.4.10', 'có'), ('12', 'DEN_KHAY', 'Khay còn đèn chưa lắp', '', '1.4.11', 'có'),
      ('13', 'THIEU', 'Vòng mạch ít linh kiện hơn yêu cầu của màn, ví dụ lắp dây thay cho điốt', '', '1.4.13.1.1.2', 'có'), ('14', 'OK', 'Không vướng lỗi nào ở trên', '', '1.4.14', 'thắng')]
for u in UT: R(KT3, u[4], u[1])

CHUONG('c5', 'Kiểm tra mạch: trái tim của game', 'Ba trang, một vòng lặp While, và cách chọn ra một kết quả.', f'''
<h3 id="c5-1">Ý tưởng: đặt ngón tay lên cực + rồi lần theo dây</h3>
<p>Hãy đặt ngón tay ở cực + của pin và lần theo dây, từng ô một. Ở mỗi ô bạn chỉ hỏi ba câu:</p>
{BUOC('Ô này **có món nào** không?', 'Món đó **có đầu dây ở phía mình vừa đi tới** không?', 'Đầu dây **còn lại** của nó hướng về đâu? Đi sang đó.')}
<p>Về được cực − của đúng viên pin lúc đầu là mạch kín. Vướng ở câu 1 hoặc câu 2 là mạch hở, và chỗ đang đứng chính là chỗ hở.</p>
<figure class="hinh">{hinh_kn}<figcaption>Hai ô cạnh nhau: ra cạnh phải của ô này tức là vào cạnh trái của ô kia. Code nhớ hai điều đó ở `CanhRa` và `CanhVao`.</figcaption></figure>
<h3 id="c5-2">Trang 1: Bắt đầu</h3>
<p>Lau sạch bảng trước khi tính. Không lau thì kết quả lần trước lẫn vào lần này.</p>
{EV(KT1, '1.3', 'Nếu có người yêu cầu kiểm tra: xoá dấu "dòng điện đã qua" ở mọi món, hạ cờ yêu cầu, đặt trạng thái là đang đi, xoá kết quả cũ, rồi bật cờ đang kiểm tra để hai trang sau chạy tiếp.', 'YeuCauKiemTra', chon=[0, 2, 3, 4, 9, 15])}
<h3 id="c5-3">Trang 2: Đi dây chính</h3>
<p>**Tìm chỗ xuất phát.** Ưu tiên pin gắn sẵn của màn ({RS(KT2, '1.2.1', 'CoDinh')}). Không có thì lấy pin người chơi lắp ({RS(KT2, '1.2.2', 'TimThay')}). Không có viên nào thì ghi "E8" và khỏi đi ({RS(KT2, '1.2.5', 'E8')}).</p>
<p>**Bước ra khỏi pin.** Nhìn đầu + ở cạnh nào thì sang ô kề cạnh đó:</p>
{EV(KT2, '1.2.4.1', 'Nếu đầu + của pin ở phía trên, thì ô đầu tiên là ô ngay trên pin (cùng cột, hàng trừ 1), và ta sẽ vào ô đó từ cạnh dưới.', 'CanhCucCong')}
<p>**Vòng lặp.** Event này gói toàn bộ việc đi dây. Mỗi vòng là một bước sang ô mới:</p>
{EV(KT2, '1.2.6', 'Chừng nào còn đang đi và chưa quá 60 bước thì cứ lặp lại. Mỗi vòng: đếm thêm một bước, coi như chưa thấy món nào, chưa biết đường ra.', 'SoBuocDi', con=[('1',), ('3',)])}
<p>Event <span class="so">1.2.6.3</span> là cái rây ở chương 1: lọc ra món nằm ở ô (`DiCot`, `DiHang`). Món được chọn bị đánh dấu `QuaMach` = 1. Bên trong nó, game hỏi lần lượt:</p>
{BANG(['Game hỏi', 'Nếu đúng thì', 'Event'], [
 ['Là viên pin khác?', '`TrangThaiDi` = "THUA_NGUON", dừng', RS(KT2, '1.2.6.3.2.1', 'THUA_NGUON')], ['Là pin lúc đầu, vào từ đầu −?', '`TrangThaiDi` = "kin", dừng. Mạch kín', RS(KT2, '1.2.6.3.2.2', 'kin')],
 ['Cạnh vào không có đầu dây?', '`TrangThaiDi` = "E1", dừng, nhớ ô lỗi', RS(KT2, '1.2.6.3.4', 'E1')], ['Là công tắc đang tắt?', 'Ghi `CongTacMo` = 1, **vẫn đi tiếp**', RS(KT2, '1.2.6.3.8.1', 'CongTacMo')],
 ['Là bóng đèn?', 'Ghi `CoDen` = 1, đi tiếp', RS(KT2, '1.2.6.3.9', 'CoDen')], ['Là đèn LED hoặc điốt, vào không đúng đầu +?', 'Ghi `LedNguoc` hoặc `DiotNguoc` = 1, đi tiếp', RS(KT2, '1.2.6.3.14', 'DiotNguoc')]])}
<p>**Tìm đường ra.** Mỗi món có hai đầu dây. Bỏ đầu vừa đi vào thì còn lại đầu ra:</p>
{EV(KT2, '1.2.6.3.19', 'Nếu món này có đầu dây ở cạnh phải, và ta không vào từ cạnh phải, thì ta sẽ ra bằng cạnh phải.', 'CanhRa')}
{EV(KT2, '1.2.6.7', 'Nếu ra cạnh phải thì sang cột kế bên phải, và ở ô mới ta sẽ vào từ cạnh trái.', 'CanhRa')}
<p>Nếu cả ô không có món nào thì `TimThay` vẫn bằng 0, và {RS(KT2, '1.2.6.4', 'TimThay')} ghi "E1".</p>
{CHUY('Con số 60 là dây an toàn. Bảng chỉ có 40 ô, nên đi quá 60 bước chắc chắn là có gì đó sai. Không có nó, một lỗi nhỏ cũng có thể làm vòng While chạy mãi và treo game.')}
<h3 id="c5-4">Ví dụ có điốt và đèn LED: màn 9</h3>
<div class="doi"><figure class="hinh">{ve_bang(bang_man(9), khoa_man(9), q9)}<figcaption>Lời giải màn 9. Dấu + của điốt và đèn LED là đầu dòng điện phải đi vào.</figcaption></figure>
<div><p>Pin có đầu + bên phải nên dòng điện ra bên phải trước, đi theo chiều kim đồng hồ.</p><p>Ở bước 4, dòng điện vào điốt từ cạnh **phải**. Đầu + của điốt cũng ở cạnh **phải**. Khớp nhau, nên đi qua được.</p><p>Nếu người chơi quay điốt ngược lại, đầu + sang bên trái. Cạnh vào vẫn là phải, không khớp, `DiotNguoc` = 1.</p></div></div>
{BANG(DAU_DI, dong_di(r9), 'di')}
<h3 id="c5-5">Trang 3: Kết luận, chọn đúng một mã</h3>
<p>Mạch có thể sai nhiều chỗ cùng lúc, nhưng Đóm chỉ nên nói một điều. Mỗi event ở trang này đều đòi `KetQua` **còn rỗng**. Vì vậy mã nào được xét trước thì thắng, các event sau tự bỏ qua.</p>
{EV(KT3, '1.4.5', 'Nếu chưa có kết quả nào, mà dòng điện không qua đèn nào, thì kết luận là E3: chập mạch.', 'E3')}
{BANG(['Thứ tự', 'Mã', 'Khi nào', 'Event', 'Tính là sai?'], [[u[0], '`%s`' % u[1], u[2], '<span class="so">%s</span>' % u[4], u[5]] for u in UT], 'uu')}
<p>Mã `TRONG` (chưa lắp món nào) được xét cuối cùng và đè lên tất cả. Từ mã số 4 trở đi chỉ xét khi mạch đã kín.</p>
{NOI('"Điốt ngược đứng trước chập mạch, vì điốt ngược thì chặn dòng điện, dòng không chạy nên chưa thể gọi là chập. Thứ tự này theo đúng vật lí."')}
<h3 id="c5-6">Vì sao không so với đáp án cho nhanh</h3>
<p>Cùng một đề có thể có nhiều cách đi dây đúng. So với đáp án thì học sinh làm đúng theo cách khác sẽ bị chấm sai. Lần theo dòng điện thì cách nào kín, qua đủ đèn và đúng chiều đều được nhận. Mã `THIEU` lo nốt trường hợp "sáng đèn nhưng bỏ qua món cần học".</p>
<h3 id="c5-7">Gợi ý dùng lại chính thuật toán này</h3>
<div class="doi"><div>{ANH('l6_goiy', 'Màn 6, xin gợi ý khi chưa lắp gì')}</div><div><p>Bấm GỢI Ý cũng phất cờ `YeuCauKiemTra`, kèm thêm `CheDoGoiY` = 1 ({R('Nút bấm', '1.5.1', 'CheDoGoiY')}). Ba trang trên chạy y như cũ, chỉ khác ba điểm:</p>
<ul><li>Gặp công tắc tắt, LED ngược, điốt ngược thì **dừng ngay**, để chỉ đúng chỗ bị chặn đầu tiên.</li><li>Không báo thắng, không đếm sai.</li><li>Xong thì `CheDoGoiY` = 2, nhóm "Gợi ý" ghép câu: chỗ nào, vì sao, làm gì.</li></ul></div></div>
{BANG(['Tình huống', 'Game làm gì', 'Event'], [
 ['Mạch đã đúng', 'Đóm bảo bấm KIỂM TRA đi, không mất sao', R('Đóm thông báo', '2.2.26', 'Mạch ổn rồi')], ['Bấm lần đầu', 'Báo trước "Xem gợi ý sẽ mất 1 sao"', R('Đóm thông báo', '2.2.28', 'mất 1 sao')], ['Bấm lần nữa trong 8 giây', 'Nói gợi ý, nháy viền vàng ở ô cần xem', R('Đóm thông báo', '2.2.27', 'GoiYCau')]])}
{NOI('"Gợi ý và KIỂM TRA dùng chung một thuật toán, nên hai bên không bao giờ nói ngược nhau."')}
''')

# ================================================================ 6
def TRANG(ten, khi, bien, noi, *ev):  # một mục trang: chạy khi nào, biến chính, giảng, event đáng đọc
    i = THU_TU.index(ten) + 1
    return f'<article class="tr_ev"><h3 id="t{i}">{i}. {e_(ten)}</h3><dl><dt>Làm gì</dt><dd>{VIEC[ten]}</dd><dt>Chạy khi</dt><dd>{khi}</dd><dt>Biến chính</dt><dd>{bien}</dd></dl>{noi}{"".join(ev)}</article>'

CHUONG('c6', f'Từng trang một ({len(THU_TU)} trang)', 'Mở trang nào trong GDevelop thì tra mục có số tương ứng ở đây.', f'''
<h3 class="cum_ten">Chuẩn bị màn</h3>
{TRANG('Khởi tạo', 'Một lần, ở khung hình đầu tiên của màn', '`MaMan`, `SoLuongKhay`, `SoOKhay`', f'<p>Đã đi qua ở cảnh 2 chương 4. Hai chỗ nên biết thêm:</p><ul><li>**Bấm LÀM LẠI không xoá được số lần sai và gợi ý đã dùng.** Hai số này cất ở biến toàn cục `SaiTichLuy`, `GoiYTichLuy`, chỉ về 0 khi sang màn khác: {R("Khởi tạo", "1.2.2", "ManTichLuy")}.</li><li>**Màn băng chuyền được xáo trộn mỗi lần vào.** Game không xáo bừa mà rải đều món cùng loại quanh vòng băng, để người chơi không phải chờ cả vòng mới gặp cái công tắc duy nhất: {R("Khởi tạo", "1.2.17", "DemBang")}.</li></ul>',
 EV('Khởi tạo', '1.2.5', 'Lặp 40 lần: tạo một ô lưới ở đúng cột, đúng hàng, rồi tăng số đếm. DemO chạy từ 0 đến 39.', 'OLuoi'))}
{TRANG('Hình và cạnh nối', 'Khi có món mang cờ `CanCapNhat` = 1: vừa đặt, vừa xoay, vừa bật tắt', '`CanhHo`, `CanhCucCong`, `LaKiHieu`', '<p>Trang này là người phiên dịch: đổi "loại + hướng" thành "cạnh nào có đầu dây" và "vẽ hình nào". Mỗi món cần cập nhật được xét riêng: xoá hết đầu dây cũ, rồi tuỳ loại và hướng mà bật lại hai cạnh.</p><p>Tên hình được ghép từ loại và hướng. Dây cong hướng 2 thì dùng hình tên `day_goc_2`. Nhờ vậy chỉ cần một event cho sáu loại món:</p>',
 EV('Hình và cạnh nối', '1.2.20', 'Với dây, pin, đèn, điốt, LED: đổi sang hình có tên là loại, gạch dưới, hướng.', 'SetAnimationName'))}
{TRANG('Khay dụng cụ', 'Mọi khung hình', '`SoLuongKhay`', '<p>Trang ngắn nhất để tập đọc. Với từng dòng chữ dưới ô khay, nó ghi lại "tên món × số lượng". Hết món nào thì ô đó mờ đi.</p>',
 EV('Khay dụng cụ', '1.2', 'Lấy từng dòng chữ dưới khay, xem nó thuộc loại đồ nào, rồi ghi lại tên và số lượng còn.', con=[('1',)]))}
<h3 class="cum_ten">Người chơi thao tác</h3>
{TRANG('Kìm gỡ vật', 'Khi màn có kìm (`CoKim` = 1) và người chơi kéo cái kìm', '`DangKeoKim`, `DangKeo`', f'<p>Nhấn vào kìm thì tạo ra hình <b class="ob">KimTheo</b> chạy theo chuột. Thả ra trên món nào thì xét món đó: gắn sẵn thì lắc và nhắc, của người chơi thì về khay.</p>',
 EV('Kìm gỡ vật', '1.6.1', 'Nếu thả kìm trên một món, lấy món gần chuột nhất. Món gắn sẵn thì lắc và nói không gỡ được. Món của người chơi thì trả về khay rồi xoá khỏi bảng.', 'PickNearest', con=[('1', [0, 2]), ('2', [0, 1, 2, 3, 4])]))}
{TRANG('Kéo thả', 'Khi nhấn, giữ, thả chuột trái', '`ChoNhacKhoiKhay`, `DangKeo`, `DangBiKeo`, `OThaCot`, `OThaHang`', '<p>Trang dài nhất về thao tác. Cảnh 4 chương 4 đã đi qua đường chính. Đây là toàn bộ các ngả:</p>' + BANG(['Người chơi làm', 'Kết quả', 'Event'], [
 ['Nhấn rồi thả ngay ở khay, không kéo', 'Đóm nhắc giữ chuột rồi kéo', R('Kéo thả', '1.7', 'ChoNhacKhoiKhay')], ['Nhấn công tắc gắn sẵn', 'Bật hoặc tắt ngay', R('Kéo thả', '1.9', '1 - LinhKien.Bat')], ['Chạm nhanh công tắc tự lắp', 'Bật hoặc tắt (chuột đi chưa tới 12 px)', R('Kéo thả', '1.16.2', '12')],
 ['Nhấn món gắn sẵn khác', 'Món lắc, Đóm nói không gỡ được', R('Kéo thả', '1.11', 'DangLac')], ['Thả vào ô trống', 'Đặt vào ô', R('Kéo thả', '1.16.4', 'ODaCoVat')], ['Thả đồ mới lấy vào chỗ không hợp lệ', 'Trả về khay', R('Kéo thả', '1.16.5.2', 'LayTuKhay')], ['Thả món đã lắp vào chỗ không hợp lệ', 'Quay về ô cũ', R('Kéo thả', '1.16.5.3', 'CuCot')]]) +
 '<p>**Ô cấm chặn thế nào?** Không cần luật riêng. Ô cấm cũng là một <b class="ob">LinhKien</b> nằm sẵn ở ô đó, nên ô được tính là đã có vật:</p>',
 EV('Kéo thả', '1.16.3.2', 'Nếu có một món không bị kéo đang nằm đúng ô sắp thả, thì ghi nhận là ô đã có vật.', 'ODaCoVat'))}
{TRANG('Băng chuyền', 'Màn 5, 10, 15, lúc đang chơi', '`BangOff`, `ViTri`, `DaiBang`', f'<div class="doi"><div>{ANH("l5_bang", "Màn 5")}</div><div><p>Cả băng chỉ do **một con số** điều khiển: `BangOff`, quãng đường băng đã chạy, tăng 34 px mỗi giây.</p><p>Món thứ mấy thì cách đầu băng bấy nhiêu lần 100 px. Phép lấy dư `mod` làm món chạy hết băng thì quay lại đầu.</p></div></div>',
 EV('Băng chuyền', '2', 'Nếu là màn băng chuyền và đang chơi, thì cộng thêm quãng đường vừa chạy trong khung hình này.', 'BangOff'), EV('Băng chuyền', '5', 'Chiều cao của mỗi món bằng quãng băng đã chạy cộng chỗ của nó, chạy hết vòng thì quay lại. Ra ngoài khung thì ẩn.', 'DaiBang', con=[('1',), ('2',)]))}
{TRANG('Xoay vật', 'Bấm chuột phải, hoặc phím R khi chuột nằm trên món', '`Huong`, `KhongXoay`', '<p>Xoay chỉ là tăng `Huong` thêm 1. Dây thẳng, đèn, công tắc có 2 hướng nên lấy dư cho 2. Dây cong, pin, điốt, LED có 4 hướng nên lấy dư cho 4. Màn 1 và màn 5 có `KhongXoay` khác rỗng, nên Đóm nói lý do thay vì xoay.</p>',
 EV('Xoay vật', '1.2.5', 'Nếu món không gắn sẵn và là loại có 4 hướng, thì tăng hướng thêm 1, qua 3 thì về 0, rồi báo tính lại đầu dây và tắt đèn.', 'mod(LinhKien.Huong + 1, 4)'))}
{TRANG('Nút bấm', 'Thả chuột trên một nút, lúc `TrangThaiGame` = "choi"', '`YeuCauKiemTra`, `CheDoGoiY`, `CDMo`', '<p>Trang này chỉ nghe nút rồi phất cờ. Các nút chơi đều đòi `VuaThaVat` = 0, để thả món đồ xuống đúng chỗ có nút thì không bị tính là bấm.</p>' + BANG(['Nút', 'Làm gì', 'Event'], [
 ['KIỂM TRA', '`YeuCauKiemTra` = 1', R('Nút bấm', '1.2', 'NutKiemTra')], ['GỢI Ý', 'Thêm `CheDoGoiY` = 1. Đã dùng rồi thì Đóm nhắc', R('Nút bấm', '1.5', 'NutGoiY')], ['LÀM LẠI', 'Mở lại chính scene này', R('Nút bấm', '1.6', 'CurrentSceneName')], ['Chạm Đóm', 'Mở Sổ tay đè lên', R('Nút bấm', '1.8', 'SoTay')], ['CHỌN MÀN', 'Về bản đồ', R('Nút bấm', '1.9', 'ChonLevel')], ['CÀI ĐẶT', 'Mở bảng, `TrangThaiGame` = "caidat"', R('Nút bấm', '2.2', 'caidat')]]))}
{TRANG('Phím test', 'Chỉ khi `CheDoTest` = 1. Bản phát hành để 0', '`CheDoTest`', f'<p>Dành cho nhóm thử game. Bấm F2 thì xoá món người chơi đã lắp và đặt lời giải từ External Layout `L1_Dung`, `L2_Dung`…: {R("Phím test", "1.2", "F2")}. Người chơi bình thường không dùng được.</p>')}
<h3 class="cum_ten">Kiểm tra mạch</h3>
{TRANG('Tắt đèn khi mạch đổi', 'Khi có cờ `TatDen` hoặc `YeuCauKiemTra`', '`TatDen`, `LoiVuaBao`', '<p>Đèn chỉ được sáng khi vừa kiểm tra và đúng. Mạch đổi dù chỉ một chút thì đèn phải tắt, nên người chơi không thể nhìn đèn mà đoán mò.</p>',
 EV('Tắt đèn khi mạch đổi', '1.4', 'Nếu vừa bấm kiểm tra, hoặc mạch vừa đổi, thì xoá quầng sáng và hạ cờ. Các event con tô đèn về màu tối.', 'QuangSang'))}
<p class="nhac">Trang 11, 12, 13 (**Bắt đầu**, **Đi dây chính**, **Kết luận**) đã giảng riêng ở chương 5.</p>
<h3 class="cum_ten">Báo kết quả</h3>
{TRANG('Đóm thông báo', 'Khi có cờ `HienKetQua` = 1, hoặc `CheDoGoiY` = 2', '`KetQua`, `SoLanSai`, `GoiYKieu`, `GoiYCau`', f'<p>Gồm hai nhóm. Nhóm 1 đọc `KetQua` rồi nói, mỗi mã một câu, từ event 1.2.7 tới 1.2.20. Nhóm 2 ghép câu gợi ý.</p><p>Việc đếm lần sai có chừa ra hai mã: công tắc tắt và bảng trống. Quên bật công tắc không phải là nối sai.</p>',
 EV('Đóm thông báo', '1.2.6', 'Nếu kết quả không phải đúng, không phải công tắc tắt, không phải bảng trống, thì tính là một lần sai.', 'SoLanSai'), EV('Đóm thông báo', '1.2.24', 'Nếu có ô lỗi nằm trong bảng, thì đặt một viền đỏ lên đúng ô đó và bấm giờ cho nó.', 'VienLoi'),
 '<p>Với mạch hở, gợi ý nói cụ thể hơn "mạch hở" nhờ `GoiYKieu`:</p>' + BANG(['`GoiYKieu`', 'Dòng điện vướng ở đâu'], [['`ho_trong`', 'Ô trống, cần lắp thêm'], ['`ho_mon`', 'Có món nhưng quay sai hướng'], ['`ho_codinh`', 'Đâm vào món gắn sẵn ở cạnh không có đầu dây'], ['`ho_cam`', 'Dẫn vào ô cấm'], ['`ho_ngoai`', 'Dẫn ra ngoài bảng']]))}
{TRANG('Thắng màn', '1,2 giây sau khi đèn sáng', '`SoSao`, `Sao`, `MoKhoa`, `PhanTruyen`', '<p>Bắt đầu với 1 sao, rồi cộng thêm. Hai sao sau **tính riêng**: chậm mà không dùng gợi ý thì vẫn được 2 sao.</p>',
 EV('Thắng màn', '1.8.2', 'Nếu thời gian chơi không quá hạn của màn thì cộng một sao.', 'ThoiGianMuc'), EV('Thắng màn', '1.8.3', 'Nếu chưa dùng gợi ý nào thì cộng một sao.', 'SoGoiYDaDung'), EV('Thắng màn', '1.8.9', 'Chỉ khi số sao lần này cao hơn kỉ lục cũ thì mới ghi đè và lưu vào máy.', 'SoSao'),
 f'<p>Sau đó game mở khoá màn kế ({R("Thắng màn", "1.8.10", "MoKhoa")}) và dựng bảng thắng ({R("Thắng màn", "1.8.12", "BangThang")}). Event dựng bảng rất dài nhưng dễ: chỉ là tạo vật, đặt chỗ, ghi chữ. Màn 5, 10, 15, 20 thắng lần đầu thì chiếu thêm truyện ({R("Thắng màn", "1.8.5", "PhanTruyen")}).</p>')}
<h3 class="cum_ten">Hình ảnh và tiện ích</h3>
{TRANG('Hiệu ứng', 'Mọi khung hình', '`DangLac`', '<p>Lắc món gắn sẵn trong 0,4 giây, nháy viền đỏ trong 2,5 giây, xoá viền vàng sau 6 giây, làm sáng ô khay đang kéo. Nhấp nháy là nhờ hàm `sin`:</p>', EV('Hiệu ứng', '1.4', 'Độ đậm của viền đỏ lên xuống liên tục theo thời gian, nhìn như đang nháy.', 'VienLoi'))}
{TRANG('Con trỏ chuột', 'Mọi khung hình', '`DangGiuChuot`', '<p>"Đang giữ chuột" đúng ở **mọi** khung hình khi chưa thả, nên nếu chỉ hỏi vậy thì một lần nhấn sẽ chạy hàng chục lần. Trang này ghi nhớ chuột đã giữ từ trước hay chưa. Các trang ở trên đòi "đang giữ" và `DangGiuChuot` = 0, tức là **vừa mới nhấn**. Nó phải nằm sau các trang đó thì mới đúng.</p>', EV('Con trỏ chuột', '1.2', 'Nếu chuột trái đang giữ thì ghi nhớ là đang giữ. Khung hình sau, các trang trên sẽ biết đây không còn là cú nhấn mới.', 'DangGiuChuot'))}
{TRANG('Nền ô', 'Mọi khung hình', 'không có biến riêng', f'<p>Lót nền xám dưới món gắn sẵn để người chơi biết là không đụng được. Mỗi khung hình xoá hết rồi vẽ lại ({R("Nền ô", "1.3", "NenOVat")}), nên nền luôn đúng chỗ.</p>')}
{TRANG('Chuyển động giao diện', 'Mọi khung hình', '`DoLechKhay`, `DoLechKhungPhai`, `TiLe`, `TiLeMucTieu`', f'<p>Dài nhưng chỉ để đẹp. Gần như mọi chuyển động dùng một trong hai cách:</p><ul><li>**Tween**: bảo GDevelop đổi dần một số về đích trong bao nhiêu giây. Khay trượt vào là `DoLechKhungPhai` giảm dần về 0 trong 0,55 giây: {R("Chuyển động giao diện", "1.4", "khungphai")}.</li><li>**Đuổi theo đích**: nút có cỡ hiện tại `TiLe` và cỡ muốn tới `TiLeMucTieu`. Mỗi khung hình nhích lại gần một đoạn: {R("Chuyển động giao diện", "1.16", "TiLeMucTieu")}.</li></ul><p>Chữ của Đóm hiện dần là cắt câu theo thời gian, 45 chữ cái mỗi giây: {R("Chuyển động giao diện", "1.11", "45")}.</p>')}
{TRANG('Biến thành kí hiệu', 'Khi đặt món ở đúng màn học kí hiệu của nó (màn 11 đến 14)', '`BuocBienKiHieu`, `LaKiHieu`', '<p>Diễn ra theo ba bước, nhớ trong `BuocBienKiHieu`: 1 là thu nhỏ, 2 là phóng to lại, 3 là xong. Hình được đổi đúng lúc món nhỏ xíu nên mắt không thấy bị giật.</p>', EV('Biến thành kí hiệu', '1.2', 'Nếu đang ở bước 1 và đã thu nhỏ xong, thì đánh dấu là kí hiệu, báo vẽ lại hình, sang bước 2 và phóng to lại.', 'BuocBienKiHieu'))}
{TRANG('Thẻ kí hiệu', 'Món vừa đổi thành kí hiệu, hoặc vừa vào màn có đồ mới', '`TheDaMo`, `TheGTDaXem`, `TrangThaiTruocThe`', f'<p>Hiện thẻ "Vật thật và kí hiệu" ({R("Thẻ kí hiệu", "1.2", "TheKiHieuMan")}) hoặc thẻ giới thiệu kìm, công tắc, LED, điốt ({R("Thẻ kí hiệu", "1.4", "TheGioiThieu")}). Lúc xem thẻ, `TrangThaiGame` = "xemthe" nên cả màn đứng yên. Trạng thái cũ cất ở `TrangThaiTruocThe`, bấm HIỂU RỒI thì trả lại.</p>')}
{TRANG('Sơ đồ', 'Màn 12, 13, 14', '`SoDoKieu`, `DangHienSoDo`, `SoLanXemLai`', f'<p>Vẽ mạch mẫu bằng kí hiệu trong khung nhỏ. Màn 12 luôn hiện. Màn 13 hiện 3 giây rồi ẩn ({R("Sơ đồ", "1.3", "sodo")}), được xem lại một lần. Màn 14 che hai ô bằng dấu hỏi. Ba màn chung một trang, khác nhau ở chữ trong `SoDoKieu`: "hien", "nho", "nhoe".</p>')}
{TRANG('Đồng hồ', 'Lúc `TrangThaiGame` = "choi"', '`ThoiGianChoi`, `ThoiGianMuc`', '<p>Mở Cài đặt, xem thẻ hay mở Sổ tay thì `TrangThaiGame` khác "choi" hoặc màn bị tạm dừng, nên đồng hồ tự dừng. Hết giờ chỉ mất một sao, không thua.</p>', EV('Đồng hồ', '2', 'Nếu đang chơi thì cộng thêm thời gian của khung hình này.', 'ThoiGianChoi'))}
{TRANG('Cài đặt', 'Khi `CDMo` = 1', '`AmLuongNhac`, `AmLuongHieuUng`, `CDKeo`', f'<p>Dùng chung cho Menu, bản đồ và các màn. Kéo bóng đèn trên thanh thì đổi vị trí chuột thành số từ 0 tới 100 ({R("Cài đặt", "14", "AmLuongNhac")}). Thả tay ra thì lưu vào máy ({R("Cài đặt", "18", "AmLuongNhac")}).</p>', EV('Cài đặt', '14', 'Đang kéo thanh nhạc: lấy vị trí chuột, trừ điểm đầu thanh, chia cho 3,6 px mỗi nấc, làm tròn. Hàm clamp ép kết quả nằm trong khoảng 0 đến 100.', 'clamp'))}
{TRANG('Cuối khung hình', 'Mọi khung hình, luôn chạy cuối cùng', '`VuaThaVat`', '<p>Chỉ một event: hạ cờ `VuaThaVat`. Cờ này chỉ được sống trong đúng một khung hình, nên phải có người dọn ở cuối.</p>')}
''')

# ================================================================ 7
CHUONG('c7', 'Bốn màn hình còn lại', 'Menu, Bản đồ làng, Sổ tay và cảnh truyện.', f'''
<h3 id="c7-1">Menu</h3>
<p>Việc quan trọng nhất là **đọc lại tiến trình** khi mở game: {R('scene Menu', '4.2.1', 'MoKhoa')} đọc màn đã mở, rồi lặp 20 lần để đọc sao từng màn. Mục nào chưa từng lưu thì bỏ qua, giữ giá trị ban đầu.</p>
{EV('scene Menu', '4.2.1', 'Nếu trong máy đã có mục MoKhoa thì đọc ra biến tạm, rồi chép sang MoKhoa.', 'MoKhoa')}
<p>Phần còn lại là bốn nút ({R('scene Menu', '5.2', 'NutPlay')} tới {R('scene Menu', '5.6', 'NutCaiDat')}) và chuyển động của logo, nút.</p>
<h3 id="c7-2">Bản đồ làng (ChonLevel)</h3>
<p>20 ngôi nhà đặt sẵn, mỗi nhà nhớ số màn của mình ở `SoThuTu`. Mỗi khung hình, game so số đó với `ManMoiNhat` (màn mới nhất được chơi) rồi tô màu:</p>
{BANG(['Nhà', 'Trông thế nào', 'Event'], [['Đã thắng', 'Sáng, có sao vàng', R('scene ChonLevel', '5.2', 'Nha')], ['Chơi được, chưa thắng', 'Tối nhẹ, sao xám. Nhà mới nhất nhấp nháy', R('scene ChonLevel', '5.3', '150;150;185')], ['Chưa mở', 'Tối hẳn, không có sao', R('scene ChonLevel', '5.4', '85;85;115')]])}
{EV('scene ChonLevel', '8.2', 'Nếu bấm vào một nhà đã mở, thì ghi nhớ số màn của nhà đó và chuyển sang scene Level tương ứng.', 'SoThuTu')}
<p>Vừa thắng màn mới thì nhà cũ sáng dần, Đóm bay sang nhà mới. Game biết vậy nhờ `DomDungONha`, nhà mà Đóm đứng lần trước: {R('scene ChonLevel', '4.2.2', 'DomDungONha')}.</p>
<h3 id="c7-3">Sổ tay</h3>
<p>Nội dung nằm trong biến `SoTayTrang`. Mỗi trang ghi "thắng màn nào thì mở", mỗi câu ghi chú cũng vậy. Sổ tay chỉ ghép những câu của màn đã có sao:</p>
{EV('scene SoTay', '6.3.2.1', 'Nếu đã có sao ở màn dạy câu này, thì nối thêm câu đó vào phần ghi chú.', 'GhiChu')}
<p>Nút góc trái có hai nghĩa. Mở từ Menu thì về Menu. Mở từ màn chơi (`SoTayTuMan` = 1) thì đóng Sổ tay, màn đang dừng chạy tiếp: {R('scene SoTay', '7.5', 'PopScene')}.</p>
<h3 id="c7-4">Cảnh truyện (CotTruyen)</h3>
<p>Một scene chiếu được cả năm video. Biến `PhanTruyen` cho biết đoạn nào ("mo_dau", "sau5", "sau10", "sau15", "sau20"). Tên video ghép từ biến đó: {R('scene CotTruyen', '4', 'Vd_')}. Hết video hay bấm BỎ QUA thì đều xoá video, và "không còn video" nghĩa là xem xong:</p>
{EV('scene CotTruyen', '6.4', 'Nếu không còn video nào, và đây là đoạn sau màn 5, 10 hoặc 15, thì đóng cảnh truyện, quay về bảng thắng đang chờ.', 'PopScene')}
''')

# ================================================================ 8
QA = [
    ('Code của em chia thế nào?', f'Mỗi scene màn chơi chỉ đặt số màn rồi Link sang trang "Sự kiện chung các màn". Trang đó gọi {len(THU_TU)} trang nhỏ theo thứ tự: chuẩn bị, thao tác, kiểm tra mạch, báo kết quả, hình ảnh. Cả 20 màn dùng chung, chỉ khác dữ liệu trong `DuLieuLevel`.'),
    ('Làm sao game biết mạch đúng?', 'Lần theo dây từ cực + của pin bằng vòng lặp While. Mỗi bước sang một ô, xem món ở đó có đầu dây ở phía đi vào không, rồi ra bằng đầu còn lại. Về được cực − là mạch kín. Sau đó xét thêm: có qua đèn không, điốt và LED có đúng chiều không, công tắc có bật không.'),
    ('Sao không so với đáp án?', 'Vì có nhiều cách đi dây đúng. So đáp án sẽ chấm sai học sinh làm đúng theo cách khác. Lần theo dòng điện thì đúng với bài học Vật lí hơn.'),
    ('Điốt ngược thì phát hiện thế nào?', 'Mỗi điốt nhớ cạnh có đầu + trong `CanhCucCong`. Khi đi tới điốt, nếu cạnh đi vào khác cạnh đó thì là ngược, ghi `DiotNguoc` = 1.'),
    ('Mạch sai hai chỗ thì báo lỗi nào?', 'Báo lỗi đứng trước trong thứ tự ưu tiên. Mỗi event kết luận chỉ chạy khi `KetQua` còn rỗng, nên mã được chọn đầu tiên sẽ giữ nguyên.'),
    ('Vòng While có bị lặp vô tận không?', 'Không. Điều kiện của nó có thêm "số bước nhỏ hơn 60". Bảng chỉ có 40 ô nên 60 là đủ cho mọi mạch.'),
    ('Kéo thả làm thế nào để đồ nằm khít vào ô?', 'Lấy vị trí chuột trừ mép bảng, chia 96, làm tròn xuống thì ra số cột và số hàng. Rồi đặt món ở 40 + 96 × cột, 60 + 96 × hàng.'),
    ('Ba sao tính thế nào?', 'Qua màn được 1 sao. Trong thời gian quy định thêm 1. Không dùng gợi ý thêm 1. Hai sao sau tính riêng nhau, và chỉ lưu khi cao hơn kỉ lục cũ.'),
    ('Tắt game mở lại có mất tiến trình không?', 'Không. Game lưu màn đã mở, số sao, âm lượng vào bộ nhớ của máy (Storage). Menu đọc lại khi mở.'),
    ('Bấm gợi ý thì game làm gì?', 'Chạy lại chính phần kiểm tra mạch ở chế độ gợi ý, dừng ở chỗ đầu tiên dòng điện bị chặn, rồi nói chỗ đó, vì sao và cần làm gì. Dùng thì mất một sao, mỗi màn một lần.'),
    ('Muốn thêm màn 21 thì làm gì?', 'Thêm ngăn `L21` trong `DuLieuLevel`, thêm External Layout `L21` cho mạch đặt sẵn, tạo scene Level21 giống Level20, tăng `ManCuoi` lên 21, và thêm một ngôi nhà trên bản đồ. Không phải viết luật mới.'),
    ('Có viết JavaScript không?', 'Không. Toàn bộ là event của GDevelop' + ('' if LOAI.get('JsCode') is None else ' (SAI)') + f', có {LOAI["Comment"]} dòng chú thích tiếng Việt để người khác đọc được.'),
]
assert not LOAI.get('JsCode')
M2s = {**bang_man(2), (4, 1): ('day_goc', 0)}; r2, _, t2, o2 = di(M2s); assert (t2, o2) == ('E1', (4, 1))
QUIZ = [
    ('Ô (5, 2) có góc trên trái ở điểm nào?', 'x = 40 + 96 × 5 = 520, y = 60 + 96 × 2 = 252.'),
    ('Thả chuột ở điểm (250, 200) thì trúng ô nào?', 'Cột floor(210 ÷ 96) = 2, hàng floor(140 ÷ 96) = 1. Ô (2, 1).'),
    ('Dây cong đang ở hướng 3, xoay một lần thì có đầu dây ở cạnh nào?', 'Hướng về 0, có đầu dây ở dưới và phải.'),
    ('Dòng điện vào dây cong hướng 1 từ cạnh trái thì ra cạnh nào?', 'Hướng 1 có đầu dây ở dưới và trái. Vào trái thì ra **dưới**.'),
    ('Màn 2: đã lắp dây thẳng vào (3, 1) nhưng chưa xoay dây cong ở (4, 1), nó vẫn ở hướng 0. Game báo mã gì, ô nào đỏ?', 'E1, ô (4, 1). Dòng điện tới từ cạnh trái, mà dây cong hướng 0 chỉ có đầu dây ở dưới và phải.'),
    ('Mạch kín, có đèn, nhưng công tắc trên đường đang tắt và còn một đèn nằm ngoài vòng. Đóm nói lỗi nào?', 'Công tắc đang tắt (`SW_OFF`), vì đứng trước `DEN_NGOAI` trong thứ tự ưu tiên. Lần này không tính là sai.'),
    ('Thắng màn 1 sau 35 giây, không dùng gợi ý, được mấy sao?', 'Hai sao. Hạn của màn 1 là 20 giây nên mất sao thời gian, vẫn có sao không gợi ý.'),
    ('Vì sao trang "Con trỏ chuột" phải nằm sau trang "Kéo thả"?', 'Nếu nằm trước, `DangGiuChuot` đã thành 1 trước khi trang Kéo thả kịp nhìn, và sẽ không bao giờ có "cú nhấn mới".'),
]
for a in ('ThoiGian',): assert int(L1[a]) == 20

CHUONG('c8', 'Luyện trả lời', 'Câu thầy có thể hỏi, bài tự kiểm tra, và chỗ cần mở khi muốn sửa.', f'''
<h3 id="c8-1">Câu thầy có thể hỏi</h3>
<div class="hoidap">{''.join(f'<div class="qa"><h4>{q}</h4><p>{a}</p></div>' for q, a in QA)}</div>
<h3 id="c8-2">Tự kiểm tra: làm ra giấy trước, rồi mới xem đáp án</h3>
<ol class="quiz">{''.join(f'<li>{q}</li>' for q, _ in QUIZ)}</ol>
<h3 id="c8-3">Muốn sửa thì mở chỗ nào</h3>
{BANG(['Muốn đổi', 'Mở'], [
 ['Câu Đóm nói khi vào màn, khi thắng', 'Biến toàn cục `DuLieuLevel`, ngăn của màn, mục `MoDau` và `QuaMan`'], ['Số giây để giữ sao thứ hai', '`DuLieuLevel`, mục `ThoiGian`'], ['Số đồ trong khay', '`DuLieuLevel`, mục `Khay`'], ['Mạch đặt sẵn, ô cấm', 'External Layout tên `L` và số màn'],
 ['Câu báo lỗi', f'Trang Đóm thông báo, event {R("Đóm thông báo", "1.2.7", "TRONG")} tới {R("Đóm thông báo", "1.2.20", "THIEU")}'], ['Thời gian viền đỏ nháy', f'Số 2.5 ở {R("Hiệu ứng", "1.5", "2.5")}'], ['Tốc độ băng chuyền', f'Số 34 ở {R("Băng chuyền", "2", "34")}'],
 ['Thời gian chờ trước bảng thắng', f'Số 1.2 ở {R("Thắng màn", "1.5", "1.2")} (màn 1 lần đầu) và {R("Thắng màn", "1.8", "1.2")}'], ['Kéo bao xa thì đồ mới ra khỏi khay', f'Số 10 ở {R("Kéo thả", "1.5", "10")}']])}
{CHUY('Trước khi sửa, chép file `Đóm.json` ra một bản dự phòng. Sửa xong bấm Preview thử lại đúng màn đó.')}
<h3 id="c8-4">Đáp án phần tự kiểm tra</h3>
<ol class="quiz dap">{''.join(f'<li>{a}</li>' for _, a in QUIZ)}</ol>
''')
