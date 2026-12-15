# Đợt sửa 4, bước 3: viết lại ghi chú (comment) trong event cho khớp tên mới và dễ hiểu.
# Mỗi dòng: (đoạn đầu của ghi chú cũ, ghi chú mới).
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))

BANG_TEN = (
    'BẢNG TÊN DÙNG TRONG EVENT CÁC MÀN. '
    'Object: LinhKien = mọi vật đặt trên bảng mạch (dây, pin, đèn, công tắc, đồng hồ...); OKhay = ô dụng cụ trong khay; NutKim = cái kìm để gỡ; '
    'OCanLap = ô nét đứt cần lắp; HopPin = hộp 3 ngăn pin; NenOVat = ô nền dưới mỗi vật (tối = có sẵn, viền xanh = người chơi lắp); '
    'TheKiHieu = thẻ "Vật thật → Kí hiệu" và bảng kí hiệu; Nhom... = nhóm object để làm hiệu ứng. '
    'Biến của LinhKien: Loai (loại vật), Huong (hướng xoay 0..3), Cot/Hang (ô trên bảng, cột 0..7, hàng 0..4), CoDinh (1 = có sẵn, không gỡ được), '
    'CanhHo.tren/phai/duoi/trai (1 = cạnh đó có đầu dây), CanhCucCong (cạnh có cực +), DanDien (1 = cho điện đi qua), Bat (công tắc: 1 = đóng), '
    'LaKiHieu (1 = đã đổi sang hình kí hiệu), CanCapNhat (1 = cần tính lại cạnh và hình). '
    'Biến scene đặt theo nghĩa: SoLanSai, SoGoiYDaDung, CanhVao/CanhRa (cạnh đi vào/đi ra của ô đang xét), DiCot/DiHang (ô đang đi tới khi kiểm tra mạch)...'
)

THAY = [
    # Menu
    ('Đọc tiến trình đã lưu', 'Đọc tiến trình đã lưu trong bộ nhớ máy (Storage "DienDom"): MoKhoa = màn cao nhất đã mở, Sao.L1..L20 = số sao từng màn. GiaTriDoc là biến tạm để đọc.'),
    ('Nút Play mở màn chọn level', 'Nút Play mở bản đồ chọn màn, nút Sổ tay mở các mục kiến thức đã mở khóa. Chỉ chạy khi thả chuột.'),
    ('Logo hiện dần rồi bay', 'Logo hiện dần rồi bay lơ lửng; nút Play và nút Sổ tay nảy lên từ dưới, lần lượt từng nút. LogoGocY/NutPlayGocY/NutSoTayGocY là vị trí gốc lấy lúc vào scene.'),
    ('Rê chuột phóng 1.05', 'Rê chuột vào nút thì phóng 1,05 lần, nhấn xuống thì 0,95 lần. TiLeMucTieu = cỡ muốn tới, TiLe = cỡ hiện tại (đuổi dần theo cho mượt).'),
    # ChonLevel
    ('Đường đi: mỗi DoanDuong', 'Đường đi trên bản đồ: mỗi DoanDuong có SoThuTu = 0..19, nối cột đèn màn SoThuTu với màn SoThuTu + 1. Đoạn sáng khi SoThuTu < MoKhoa.'),
    ('Bản đồ làng: mỗi cột đèn', 'Mỗi CotDen là một màn (SoThuTu = số màn, đặt sẵn trên instance). Đèn sáng = đã qua, đèn vàng nhạt = màn hiện tại, đèn tối = chưa mở. SaoNho: ngôi sao nhỏ dưới cột đèn, ThuTu = 0..2.'),
    ('Thẻ chặng: mỗi TheChang', 'Thẻ chặng: TheChang / IconChang / KhoaChang / TxtSoChang / TxtTenChang / TxtSaoChang có SoThuTu = số chặng (1..4). ChangHienTai = chặng chứa màn cao nhất đã mở. Tên chặng nằm trong mảng TenChang.'),
    ('Đốm bay lượn cạnh cột đèn', 'Đóm bay cạnh cột đèn của màn mới nhất; VienDenChon là vòng sáng quanh cột đèn đang chọn (ManDangChon).'),
    ('Bảng góc phải dưới', 'Bảng thông tin góc phải dưới: màn đang chọn, chặng, tên màn, số sao, nút Chơi (đổi thành Chơi lại nếu đã có sao).'),
    ('Chạm cột đèn đã mở', 'Bấm cột đèn đã mở để chọn màn đó; bấm Chơi để vào màn đang chọn; bấm Menu để về màn hình đầu.'),
    ('Nút Chơi / Menu phóng to', 'Nút Chơi / Menu (NhomNutBanDo) phóng to khi rê chuột, lún khi bấm, nút có CoNhipTho = 1 thì "thở" nhẹ. Đổi màn đang chọn thì chữ trên bảng hiện dần.'),
    # SoTay
    ('Mục của màn đã thắng', 'Sổ tay: mỗi TxtMuc tự tính số mục (SoThuTu) từ vị trí trên màn hình (3 cột × 5 hàng). Màn đã thắng (Sao > 0) hiện tiêu đề và nội dung, chưa thắng hiện "???".'),
    ('Về menu chính.', 'Bấm nút Về menu để quay lại màn hình đầu.'),
    # Sự kiện chung các màn
    ('Đọc LevelHienTai, nạp chữ', 'Vào màn: MaMan = "L" + số màn, đọc mọi thông tin của màn trong biến toàn cục DuLieuLevel[MaMan] (tên, bài học, số dụng cụ trong khay, luật riêng...), vẽ lưới, tạo khay rồi tạo bảng mạch có sẵn.'),
    ('Vẽ lưới 8 × 5 ô', 'Vẽ lưới 8 cột × 5 hàng (mỗi ô 96px, góc trên trái của bảng ở x = 40, y = 60). DemO đếm từ 0 đến 39.'),
    ('Tạo khay: mỗi dụng cụ', 'Tạo khay: mỗi loại dụng cụ có số lượng > 0 thành một ô khay, xếp từ trái sang (ViTriKhayX tăng 130px). LoaiKhay = tên trong khay, LoaiVat = loại vật tạo ra trên bảng (vd: khay "thia" tạo vật "vat_thia").'),
    ('Tạo bảng mạch của level', 'Tạo khay dụng cụ đo và kí hiệu (từ màn 6 trở đi).'),
    ('Mỗi khi đặt hoặc xoay', 'Mỗi khi một vật vừa được đặt, xoay hoặc bật/tắt (CanCapNhat = 1): tính lại cạnh nào có đầu dây (CanhHo), cạnh cực + (CanhCucCong), có dẫn điện không (DanDien), tên hiển thị và hình theo Loai + Huong.'),
    ('Đổi hướng = đổi animation', 'Đổi hướng = đổi hình (animation) theo tên Loai_Huong, không xoay sprite.'),
    ('Loại mới đổi hình theo tên', 'Dụng cụ đo, kí hiệu, điểm rẽ nhánh cũng đổi hình theo tên Loai_Huong. Vật thật đã đổi sang kí hiệu (LaKiHieu = 1) thì dùng hình kí hiệu.'),
    ('Hiện số lượng dụng cụ', 'Ghi số lượng còn lại dưới mỗi ô khay; hết thì ô mờ đi. LoaiKhayDangXet là biến tạm để đọc SoLuongKhay[...].'),
    ('Bấm kìm để bật/tắt', 'Kìm: bấm kìm để vào chế độ Gỡ (VienKim sáng quanh kìm), rồi bấm vào một vật đã lắp để trả nó về khay. Gỡ xong hoặc bấm ra chỗ khác là tự thôi chế độ Gỡ (xem group Theo dõi chuột). Vật có sẵn (CoDinh = 1) thì lắc và Đóm nhắc.'),
    ('Kéo dụng cụ từ khay', 'Kéo dụng cụ từ khay thả vào ô; kéo vật đã lắp sang ô khác hoặc về khay; bấm công tắc để bật/tắt.'),
    ('Bắt đầu kéo từ khay', 'Bấm vào ô khay còn dụng cụ: ghi lại chỗ bấm, chưa lấy ra ngay (ChoNhacKhoiKhay = 1).'),
    ('Chỉ khi kéo chuột đi', 'Chỉ khi kéo chuột đi quá 10px mới nhấc dụng cụ ra khỏi khay (bấm nhầm thì không sao). Vật có đúng hình ngay khi xuất hiện.'),
    ('Bấm rồi thả ngay', 'Bấm rồi thả ngay mà không kéo: không lấy gì ra khỏi khay, Đóm nhắc cách kéo.'),
    ('Chuột trái vào công tắc', 'Bấm vào công tắc đã lắp (cả công tắc có sẵn): bật/tắt. Ở phần làm theo lời Đóm (màn 5, 8, 15), mỗi lần bấm mạch tự kiểm tra lại mà không tính lần sai (KiemTraNgam = 1).'),
    ('Vật có sẵn (khóa) thì lắc', 'Bấm vào vật có sẵn thì vật lắc nhẹ; bấm vào vật người chơi đã lắp (trừ công tắc, vì bấm công tắc là bật/tắt) thì nhấc lên để kéo đi. CuCot/CuHang nhớ ô cũ để trả về nếu thả sai chỗ.'),
    ('Vật đang kéo đi theo chuột', 'Vật đang kéo (DangBiKeo = 1) đi theo chuột.'),
    ('Thả chuột: ô hợp lệ', 'Thả chuột: OThaCot/OThaHang = ô dưới chuột. Ô hợp lệ (OChoPhepTha) và còn trống (ODaCoVat = 0) thì đặt vào; thả xuống khay thì trả về khay; còn lại trả vật về chỗ cũ.'),
    ('L1–L3: chỉ thả vào ô nét đứt', 'Màn có ChiThaONetDut = 1 (màn 1, 2, 3, 11): chỉ thả được vào ô nét đứt (OCanLap). Các màn khác: thả vào mọi ô trống.'),
    ('Pin trong hộp pin luôn nằm ngang', 'Màn 2: pin trong hộp pin luôn nằm ngang (Huong 1 hoặc 3).'),
    ('Trả về khay: thả vào vùng khay', 'Trả về khay khi thả vào vùng khay (y ≥ 568), hoặc khi vật vừa lấy từ khay mà thả chỗ không hợp lệ. Ba nhánh dưới loại trừ nhau để không cộng trả khay 2 lần.'),
    ('Chuột phải (hoặc phím R', 'Bấm chuột phải (hoặc phím R khi rê chuột lên) vào vật đã lắp: xoay 90°. Dây thẳng, đèn, công tắc chỉ có 2 hướng; dây góc, pin, nguồn và đồng hồ có 4 hướng.'),
    ('Pin ngoài hộp xoay 90°', 'Pin ngoài hộp xoay 90°. Pin trong hộp pin (màn 2) chỉ lật 180° (đổi chiều + −).'),
    ('Kiểm tra, Gợi ý (3 mức', 'Nút Kiểm tra, Gợi ý (3 mức, mỗi lần bấm mở thêm một mức; SoGoiYDaDung dùng để tính sao), Làm lại, Chọn màn.'),
    ('Màn 4, 5: gợi ý 3 viền mờ', 'Màn có GoiYCoVien = 1: gợi ý 3 hiện viền mờ các ô của lời giải đúng trong 3 giây (từ External Layout "L<số màn>_GoiY").'),
    ('PHÍM TEST', 'PHÍM TEST (chỉ chạy trong Preview hoặc khi CheDoTest = 1): F2 lắp lời giải đúng (External Layout "L<số màn>_Dung"). F3 lắp lần lượt các lời giải sai "L<số màn>_Sai1, Sai2..." (SoBayF3 = số bẫy của màn, LanBamF3 đếm số lần bấm).'),
    ('Tắt đèn (tint #555555', 'Tắt đèn: làm tối đèn (màu #555555), bỏ quầng sáng và số đo trước mỗi lần kiểm tra và khi mạch thay đổi (TatDen = 1).'),
    ('Kiểm tra riêng từng màn, rồi đi dọc', 'KIỂM TRA MẠCH. Kiểm tra riêng màn 1, 2 trước; sau đó đi dọc dây từ cực + của nguồn, mỗi bước sang một ô, cho tới khi về cực − (mạch kín) hoặc gặp lỗi. Kết quả ghi vào KetQua (OK hoặc mã lỗi, xem group Thông báo kết quả).'),
    ('Kiểm tra riêng màn 1', 'Màn 1: chỉ cần xem ô cần lắp (cột 1, hàng 2) có gì.'),
    ('Kiểm tra riêng màn 2', 'Màn 2: đủ 3 viên pin trong hộp, mỗi viên đúng chiều (ngăn 1, 3: + bên phải; ngăn 2: + bên trái).'),
    ('Đi dọc dây từ cực +', 'Tìm điểm xuất phát: màn có hộp pin thì cực + ra cạnh phải ô (1,1) nên bắt đầu ở ô (2,1), đi vào từ cạnh trái. Màn khác: tìm pin/nguồn (ưu tiên nguồn có sẵn) rồi đi sang ô kề với cạnh cực +. Không có nguồn → E8.'),
    ('Ô thuộc hộp pin', 'Đang ở cột 1 của màn có hộp pin: đi vào từ cạnh phải ô (1,3) là về cực − của hộp → mạch kín; vào hộp chỗ khác → hở.'),
    ('Chọn Manh có Cot = X', 'Chọn vật nằm ở ô đang đi tới (Cot = DiCot, Hang = DiHang).'),
    ('Là nguồn: màn có hộp pin', 'Gặp pin/nguồn: màn có hộp pin thì viên pin này là thừa (PIN_THUA); gặp nguồn khác nguồn xuất phát → THUA_NGUON; về đúng nguồn xuất phát từ cạnh cực − → mạch kín.'),
    ('Cạnh đi vào không hở', 'Ô không có đầu dây ở cạnh đi vào → mạch hở (E1). Vật không dẫn điện → E2.'),
    ('LED: vào đúng cạnh', 'Đèn LED: dòng điện vào đúng cạnh cực + thì sáng được, vào ngược thì LedNguoc = 1.'),
    ('Ampe kế trên mạch chính', 'Ampe kế trên mạch chính: vào đúng cạnh cực + thì đo được (AmpeDoDuoc), vào ngược thì kim quay ngược (E9).'),
    ('Vôn kế mắc nối tiếp', 'Vôn kế nằm trên mạch chính (mắc nối tiếp) → E7.'),
    ('Điểm rẽ nhánh: ghi lại', 'Điểm rẽ nhánh: ghi lại điểm rẽ gặp thứ nhất (Re1Cot, Re1Hang) và thứ hai (Re2...) cùng cạnh dẫn vào nhánh đo (Re1Canh, Re2Canh). Đi tiếp mạch chính, chưa vào nhánh.'),
    ('Tìm cạnh đi ra', 'Tìm cạnh đi ra: cạnh có đầu dây còn lại (khác cạnh đi vào và khác cạnh dẫn vào nhánh đo).'),
    ('Sang ô kế tiếp', 'Sang ô kề theo cạnh đi ra; cạnh đi vào ô mới là cạnh đối diện.'),
    ('Đi nhánh đo (chỉ khi', 'Đi nhánh đo (chỉ khi mạch chính đã kín và có 2 điểm rẽ): từ điểm rẽ thứ nhất đi theo cạnh nhánh tới điểm rẽ thứ hai. Có vôn kế đúng chiều → VonDoDuoc; nhánh không có gì → chập mạch (NhanhDoChapMach); ampe kế trên nhánh → E5.'),
    ('Tới điểm rẽ sau', 'Tới điểm rẽ thứ hai: phải vào đúng cạnh nhánh của nó thì nhánh đo mới nối xong.'),
    ('Xét kết quả theo thứ tự', 'Chọn mã kết quả theo thứ tự ưu tiên: E2, PIN_THUA, THUA_NGUON, E8, E1; nếu mạch kín: E7, E5, E3 (không qua đèn), E4, E9, SW_OFF (công tắc mở), CAN_AMPE, CAN_VON, CAN_CONGTAC; không có lỗi nào → OK.'),
    ('Màn 5: mạch đúng nhưng chưa có công tắc', 'Màn 5: mạch đúng nhưng chưa lắp công tắc → THIEU_CONGTAC (tính 1 lần sai).'),
    ('Hiện lời Đóm theo mã', 'Hiện lời Đóm theo mã KetQua, đếm số lần sai, nháy viền đỏ ô lỗi (OLoiCot, OLoiHang), thắp đèn khi đúng. Lúc KiemTraNgam = 1 (tự kiểm tra khi bấm công tắc) thì không nói và không tính sai.'),
    ('Đếm số lần sai', 'Đếm số lần sai (chỉ quên bật công tắc thì không tính).'),
    ('Ô bị lỗi nháy viền đỏ', 'Ô bị lỗi nháy viền đỏ 1 giây.'),
    ('Mạch đúng: đèn sáng', 'Mạch đúng: đèn sáng (màu gốc + quầng sáng vàng phía sau).'),
    ('Màn 5: mạch đạt thì chuyển', 'Màn có CoYeuCauBatTat = 1 (màn 5, 8, 15): mạch đúng thì chưa thắng ngay mà Đóm yêu cầu tắt đèn (BuocBatTat = 1), rồi bật lại (BuocBatTat = 2) mới thắng.'),
    ('Số đo: mạch đúng thì ampe', 'Số đo: mạch đúng thì ampe kế hiện 0,3 A và vôn kế hiện 3 V; công tắc mở thì hiện 0 A và 0 V.'),
    ('Biến thành kí hiệu "khi thắng"', 'Màn có BienKiHieuKhiThang (6: hộp pin, 12: ampe kế, 14: vôn kế): thắng xong thì vật đổi sang kí hiệu (xem group Biến thành kí hiệu và Thẻ kí hiệu).'),
    ('Tính sao, lưu tiến trình', 'Thắng: tính sao, lưu tiến trình, hiện bảng thắng (nút Màn tiếp / Chọn màn / Chơi lại).'),
    ('Sao: 3 sao nếu', 'Sao: 3 sao nếu sai tối đa 1 lần và không dùng gợi ý; 2 sao nếu sai tối đa 3 lần và dùng tối đa 1 gợi ý; còn lại 1 sao.'),
    ('Lưu số sao (giữ', 'Lưu số sao (chỉ giữ kết quả cao nhất) và mở khóa màn sau vào bộ nhớ máy.'),
    ('Hiện bảng thắng: số sao', 'Tạo bảng thắng: số sao, mục Sổ tay vừa mở khóa, các nút.'),
    ('Lắc vật khóa, nháy viền', 'Hiệu ứng: lắc vật có sẵn khi bị bấm, nháy viền lỗi, xóa viền gợi ý sau 3 giây.'),
    ('Ghi nhớ chuột trái đang giữ', 'DangGiuChuot = 1 khi chuột trái đang giữ, để mỗi lần nhấn chỉ xử lý một lần (các event phía trên đòi DangGiuChuot = 0).'),
    ('Hiệu ứng giao diện (chỉ là trang trí', 'Hiệu ứng giao diện (chỉ trang trí, không đổi luật chơi): khung bên phải trượt vào, khay trượt lên, nút phóng to khi rê chuột, Đóm bay lơ lửng, bóng thoại nảy khi đổi câu, bảng thắng hiện dần. Vị trí gốc của object lưu ở GocX/GocY lúc vào màn: muốn dời object thì cứ kéo trong editor. DoLech... là độ lệch đang trượt.'),
    ('Đốm bay lơ lửng', 'Đóm bay lơ lửng và nghiêng nhẹ.'),
    ('Bóng thoại nảy lên', 'Bóng thoại nảy lên và chữ hiện dần mỗi khi Đóm nói câu mới (so với CauThoaiCu).'),
    ('Nút Kiểm tra / Gợi ý', 'Các nút bên phải (NhomNutPhai) và ô khay (NhomOKhay): phóng to khi rê chuột, lún khi bấm; nút có CoNhipTho = 1 thì "thở" nhẹ.'),
    ('Bảng thắng: nền tối', 'Bảng thắng: nền tối hiện dần, bảng trượt lên, ba ngôi sao bật ra lần lượt (ThuTu 0..2) rồi lấp lánh.'),
    ('Dùng behavior Tween', 'Đổi sang kí hiệu bằng behavior Tween: thu nhỏ về gần 0 trong 0,25 giây, đổi hình, phóng lại trong 0,25 giây. BuocBienKiHieu: 1 đang thu nhỏ, 2 đang phóng, 3 xong. LaKiHieu = 1: vật đã thành kí hiệu.'),
    ('Hộp pin (màn 6)', 'Hộp pin (màn 6): thu nhỏ, đổi sang kí hiệu nguồn phủ 3 ô, xóa ba viên pin, phóng lại.'),
    ('Ba viên pin trong hộp', 'Ba viên pin trong hộp biến mất cùng lúc hộp đổi hình (chỉ xóa pin ở cột 1).'),
]

dem = {}


def sua(evs):
    for e in evs:
        if e['type'].endswith('Comment'):
            for cu, moi in THAY:
                if e['comment'].startswith(cu):
                    e['comment'] = moi
                    dem[cu] = dem.get(cu, 0) + 1
                    break
        sua(e.get('events', []))


for l in d['layouts']:
    n = l['name']
    if n.startswith('Level'):
        so = n[5:]
        g = l['events'][0]
        g['events'][0]['comment'] = (f'Scene của màn {so}: khi vào scene đặt LevelHienTai = {so} và chạy video nền. '
                                     'Toàn bộ cách chơi (kéo thả, xoay, gỡ, kiểm tra mạch, gợi ý, thắng) nằm chung trong External Events "Sự kiện chung các màn", '
                                     'được gọi ở event Link bên dưới. Dữ liệu riêng của màn nằm trong biến toàn cục DuLieuLevel.L' + so + '.')
    else:
        sua(l['events'])
X = d['externalEvents'][0]['events']
sua(X)
# Bảng tên ở đầu Sự kiện chung các màn.
if not (X[0]['type'].endswith('Comment') and X[0]['comment'].startswith('BẢNG TÊN')):
    X.insert(0, {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 160, 'g': 230, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': BANG_TEN})

thieu = [c for c, _ in THAY if c not in dem]
print('đã thay', sum(dem.values()), 'ghi chú; không tìm thấy:', thieu)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
