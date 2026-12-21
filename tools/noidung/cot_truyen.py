# Lời trong file PDF cốt truyện của nhóm (tu_nhom/Điện-Đóm_Cốt-Truyện-Intro-Lời-Thoại.pdf, 16/12), chép đúng từng chữ.
# Sửa lời ở đây rồi chạy: python -I -X utf8 tools/ap_loi_thoai.py   (đóng GDevelop trước)
#
# TEN_NHA: tên màn = tên ngôi nhà trên Bản đồ làng (game hiện "Màn N: <tên nhà>").
# LOI_DOM: câu Đóm nói khi vào màn và khi qua màn (bấm KIỂM TRA đúng).
# TRUYEN:  lời thoại gốc của các đoạn truyện. Từ đợt 35 (19/12) game chiếu video của nhóm thay cho các khung chữ này
#          (assets/video/truyen_*.mp4), nên TRUYEN chỉ để tham khảo, ap_loi_thoai.py không ghi vào game nữa. Cách ghi cũ:
#   Ai     tên người nói hiện trên khung thoại ('' = lời dẫn, không có tên)
#   Cau    câu nói, hiện dần từng chữ
#   TaCanh lời tả cảnh (chữ nghiêng phía trên khung thoại, '' = không có)
#   Canh   hình nền cảnh này. Nhóm chưa có hình nên game hiện khung chờ ghi "Chờ hình: ..." ('' = không cần hình nền)
#   Dom    dáng Đóm: dom, binhthuong, buon, hoang, ngac ('' = Đóm không có mặt)
#   Chap   dáng Chập (hình trong assets/nhom_1612/chap_*.png): ngac, cuoi, chong_nanh, lao_toi, keo_day, cam_pin,
#          cuoi_to, cam_so, giay_bay, ngai, che_mat, he_mat, phung_phiu ('' = Chập không có mặt)
#   Von    1 = có ông Vôn (chưa có hình, game hiện khung chờ "Chờ hình: ông Vôn")
# KET_THUC: chữ ở màn hình cuối game (sau đoạn "sau20").

TEN_NHA = {
    1: 'Quán chè cô Ba',
    2: 'Nhà anh Tũn streamer',
    3: 'Tiệm trà sữa Trân Châu',
    4: 'Nhà cụ Tám',
    5: 'Kho đồ của làng',
    6: 'Chốt gác cổng làng',
    7: 'Phòng tập nhảy Bảy Sắc',
    8: 'Lò bánh mì bác Mập',
    9: 'Cổng chợ đêm',
    10: 'Trạm điện đầu làng',
    11: 'Thư viện làng',
    12: 'Phòng Vật lí trường làng',
    13: 'Rạp chiếu bóng',
    14: 'Đài quan sát',
    15: 'Xưởng ông Vôn',
    16: 'Đường dây quanh hồ Sen',
    17: 'Ngõ Mê Cung',
    18: 'Rừng tre',
    19: 'Cây đa đầu làng',
    20: 'Quảng trường lễ hội',
}

LOI_DOM = {   # màn: (khi vào màn, khi qua màn)
    1: ('Mạch hở cạnh trên, kéo dây vào nhé!', 'Sáng rồi! Có chè miễn phí!'),
    2: ('Dây bị xoay ngược, chuột phải để xoay!', 'Anh Tũn lên sóng lại rồi!'),
    3: ('Dây bị tráo, dùng kìm gỡ rồi lắp lại!', 'Cứu được trà sữa rồi!'),
    4: ('Gỡ dây lắp bậy, lắp hết khay nhé!', 'Ai giấu pin nhỉ? Đáng ngờ...'),
    5: ('Chộp đúng hình dây, không xoay được!', 'Ơ, cái gì vừa vụt qua?!'),
    6: ('Lắp hết khay rồi bật công tắc nhé!', 'Bật công tắc là mạch kín rồi!'),
    7: ('LED chỉ sáng khi đúng chiều đấy!', 'Nhóm nhảy quẩy lại rồi!'),
    8: ('Lò sắp nguội! Sửa 3 chỗ thật nhanh!', 'Bánh mì nóng hổi cho cậu!'),
    9: ('Điốt như cửa chỉ mở một chiều!', 'Vào đầu trơn, ra đầu vạch!'),
    10: ('Chập chiếm trạm! Lắp cả điốt, công tắc!', 'Nó cướp Sổ tay chạy mất!'),
    11: ('Thợ điện vẽ pin bằng kí hiệu, thả thử!', 'Vạch dài +, vạch ngắn −!'),
    12: ('Nhìn sơ đồ rồi lắp theo nhé!', 'Chuẩn bài, 10 điểm!'),
    13: ('Lắp theo sơ đồ tiếp, nhớ nhanh nhé!', 'Trí nhớ siêu đỉnh!'),
    14: ('Sơ đồ nhòe 2 chỗ, đoán thử xem!', 'Mũi tam giác chỉ chiều dòng điện!'),
    15: ('Xưởng ông Vôn đây! Chộp đúng món nhé!', 'Hình như có ai đang run...'),
    16: ('Mạch dài, nhớ lắp cả điốt nhé!', 'Còn 4 nhà nữa thôi!'),
    17: ('Có món lắp ngược, sửa rồi nối hết dây!', 'Thoát mê cung rồi!'),
    18: ('Nhiều điốt, xem kĩ chiều dòng điện!', 'Điốt nào cũng đúng chiều!'),
    19: ('Thiếu một LED, có dây đặt nhầm!', 'LED sáng mà dịu ghê!'),
    20: ('Màn cuối! Sửa xong là cả làng sáng!', 'Cả làng sáng rồi!'),
}


def K(Ai, Cau, TaCanh='', Canh='', Dom='', Chap='', Von=0):
    return dict(Ai=Ai, Cau=Cau, TaCanh=TaCanh, Canh=Canh, Dom=Dom, Chap=Chap, Von=Von)


KHO = 'Kho đồ của làng sáng đèn (băng chuyền, xà nhà)'
TRAM = 'Trạm điện đầu làng sáng đèn'
XUONG = 'Xưởng ông Vôn sáng đèn (gầm bàn, cửa sổ)'
QUANG = 'Quảng trường lễ hội bừng sáng hàng trăm đèn LED'

TRUYEN = {
    # Intro: chiếu khi bấm CHƠI lần đầu, hoặc bấm XEM TRUYỆN ở menu. Xong khung 6 thì hiện Bản đồ làng (nhà 01 nhấp nháy).
    'mo_dau': [
        K('', 'Còn ba ngày nữa là Lễ hội Đèn đêm Rằm. Cả Làng Đom Đóm đang háo hức.',
          Canh='Làng Đom Đóm về đêm, nhà nào cũng sáng đèn, dây treo đèn lồng chăng khắp làng'),
        K('', 'Rồi bão đến. ĐÙNG! Cả làng tối om.',
          Canh='Mây đen kéo tới, sét đánh trúng cột điện, cả làng tắt phụt'),
        K('Chập', 'Xẹt xẹt! Tối om mới vui! Để xem ai sửa nổi mớ này!',
          Canh='Trong bóng tối, một đốm lửa nhỏ lăn lóc nhảy trên dây điện, kéo dây, xoay pin', Chap='keo_day'),
        K('Đóm', 'Ông Vôn đi hội chợ mất rồi, để lại đúng một dòng: "Giữ đèn cho làng nhé." Chết tớ rồi!',
          Canh='Đóm bay ra từ xưởng ông Vôn, đuôi chớp tắt chớp bật, ôm một lá thư', Dom='hoang'),
        K('Đóm', 'Cậu ơi! Cậu trông giống thợ điện đấy. Giúp tớ thắp sáng lại 20 nhà trước đêm Rằm nhé?', Dom='dom'),
        K('Đóm', 'Bắt đầu từ quán chè cô Ba. Cô Ba mà mất điện là cả làng mất chè đấy!', Dom='binhthuong'),
    ],
    # Sau màn 5 – Chập lộ mặt
    'sau5': [
        K('Chập', 'Đứa nào dám bật đèn kho của ta thế?!',
          TaCanh='Kho sáng đèn. Một đốm lửa bật ra từ sau băng chuyền, lăn trên xà nhà.', Canh=KHO, Dom='ngac', Chap='lao_toi'),
        K('Đóm', 'Kho của làng chứ kho của bạn à? Bạn là ai?', Canh=KHO, Dom='binhthuong', Chap='chong_nanh'),
        K('Chập', 'Ta là Chập, vua của bóng tối! Dây bay, pin mất, dây ngược — tuyệt tác của ta cả đấy. Xẹt xẹt!',
          Canh=KHO, Dom='ngac', Chap='cam_pin'),
        K('Đóm', 'Nó chạy về phía các nhà xa. Những nhà đó có đồ điện lạ lắm, cậu đi cùng tớ nhé!',
          TaCanh='Chập chui vào ổ điện, biến mất.', Canh=KHO, Dom='dom'),
    ],
    # Sau màn 10 – Sổ tay bị xé
    'sau10': [
        K('Chập', 'Đứng lại! Không ta xé đấy!',
          TaCanh='Trạm điện sáng. Chập bị dồn vào góc, chộp lấy cuốn Sổ tay của ông Vôn.', Canh=TRAM, Dom='hoang', Chap='cam_so'),
        K('Chập', 'Không có bản vẽ thì các ngươi sửa bằng niềm tin à? Xẹt xẹt!',
          TaCanh='Chập xé cuốn sổ, gió thổi các trang bay tứ tung khắp làng.', Canh=TRAM, Dom='ngac', Chap='giay_bay'),
        K('Đóm', 'Các trang đó toàn ký hiệu thợ điện. Nhặt được trang nào là ta học thêm được một ký hiệu!',
          Canh=TRAM, Dom='binhthuong'),
        K('Đóm', 'Đặt mục tiêu: gom lại Sổ tay, lần ra hang ổ của Chập!',
          TaCanh='Một trang giấy đáp xuống mái thư viện.', Canh='Một trang Sổ tay đáp xuống mái thư viện', Dom='dom'),
    ],
    # Sau màn 15 – Bí mật của Chập
    'sau15': [
        K('Chập', 'Tắt đi! Tắt đi! Chói quá, nóng quá!',
          TaCanh='Xưởng ông Vôn sáng. Chập co rúm dưới gầm bàn, lấy tay che mắt.', Canh=XUONG, Dom='ngac', Chap='che_mat'),
        K('Đóm đọc', '"Hôm chập điện ở xưởng, có một đốm lửa nhỏ bị bóng đèn sợi đốt làm bỏng. Tội nghiệp nó."',
          TaCanh='Đóm nhặt được trang cuối Sổ tay, có nét chữ ông Vôn.', Canh=XUONG, Dom='buon', Chap='che_mat'),
        K('Đóm', 'Ra là bạn sợ đèn... vì từng bị đèn làm đau à?', Canh=XUONG, Dom='buon', Chap='he_mat'),
        K('Chập', '...Ai bảo ngươi thế!', Canh=XUONG, Dom='buon', Chap='phung_phiu'),
        K('Chập', 'Đêm Rằm ta sẽ cắt điện cả làng! Không ai được bật đèn nữa!',
          TaCanh='Chập lao ra cửa sổ.', Canh=XUONG, Dom='hoang', Chap='lao_toi'),
        K('Đóm', 'Còn đúng một đêm. Cậu ơi, lần này ta không chỉ sửa đèn, ta phải tìm cách giúp cả Chập nữa.',
          Canh=XUONG, Dom='binhthuong'),
    ],
    # Sau màn 20 – Lễ hội Đèn (cảnh kết), xong thì hiện màn hình cuối game (KET_THUC)
    'sau20': [
        K('Chập', 'Ủa... không nóng? Không chói?',
          TaCanh='Quảng trường bừng sáng bằng hàng trăm đèn LED. Chập nhắm mắt chờ đau... rồi từ từ mở mắt.',
          Canh=QUANG, Dom='dom', Chap='he_mat'),
        K('Đóm', 'Đèn LED đấy! Sáng mà mát, lại ít tốn điện. Tớ với cậu cố ý thay toàn LED ở quảng trường vì bạn đấy.',
          Canh=QUANG, Dom='dom', Chap='ngac'),
        K('Chập', '...Thế thì bật đèn cũng... vui phết. (lí nhí) Xin lỗi vì đã phá cả làng.', Canh=QUANG, Dom='dom', Chap='ngai'),
        K('Ông Vôn', 'Giỏi lắm, thợ điện nhí. Từ nay xưởng có hai trợ lý: Đóm và Chập — chuyên kiểm tra chỗ chập mạch!',
          TaCanh='Ông Vôn trở về, đứng giữa quảng trường.', Canh=QUANG, Dom='dom', Chap='cuoi_to', Von=1),
        K('Đóm', 'Cảm ơn cậu! Đuôi tớ sáng nhất làng rồi này!',
          TaCanh='Toàn cảnh Bản đồ làng, 20 ngôi nhà sáng rực, đuôi Đóm sáng mạnh trở lại.',
          Canh='Toàn cảnh Bản đồ làng, 20 ngôi nhà sáng rực', Dom='dom', Chap='cuoi'),
    ],
}

KET_THUC = {
    'Chu': 'Hoàn thành! Cậu đã thắp sáng cả Làng Đom Đóm',   # đợt 36: bỏ dấu chấm cuối câu
    'ChoiLai': 'Chơi lại để lấy đủ sao',
}
