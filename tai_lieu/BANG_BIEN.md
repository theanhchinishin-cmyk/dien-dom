# Bảng biến của Điện Đóm

Tự sinh bởi tools/da_chay/dot31_don_4_chu_thich.py (đợt 31), sửa tay ở đợt 33 (cốt truyện, Đóm cầm Sổ tay, thanh thời gian, Bản đồ làng hình rắn); bản trong game nằm ở đầu trang event "Sự kiện chung các màn".
Object trên bảng mạch: LinhKien = mọi vật đặt trên bảng; OKhay = ô đồ trong khay; NutKim = cái kìm; NenOVat = ô nền dưới vật cố định; TheKiHieu = thẻ "Vật thật → Kí hiệu".

## Biến toàn cục (cả game)

| Biến | Nghĩa |
|---|---|
| LevelHienTai | số màn đang chơi (1..20) |
| ManCuoi | số màn của game (20) |
| MoKhoa | màn cao nhất đã mở |
| Sao | số sao từng màn: Sao.L1 … Sao.L20 |
| DuLieuLevel | dữ liệu từng màn (L1 … L20): tên nhà (Ten), câu Đóm nói khi vào / qua màn (MoDau, QuaMan, lấy từ PDF cốt truyện), lời thoại khác, đồ trong khay (Khay), đáp án (DapAn), luật riêng của màn, trang Sổ tay có điều vừa học (TrangSoTay, tools/ap_loi_thoai.py tự tính; chạm Đóm ở bảng thắng thì mở trang này, -1 = trang mặc định) |
| DungCu | bảng dụng cụ: tên (Ten, TenThuong), hình kí hiệu (IconKiHieu), màn mở kí hiệu (MoKiHieu), câu gợi ý (GoiYCan, GoiYXoay) |
| ThuTuKhay | thứ tự các loại đồ trong khay |
| SoTayTrang | nội dung các trang Sổ tay |
| TrangSoTayMo | trang Sổ tay cần mở khi vào (-1 = trang mặc định) |
| SoTayTuMan | 1 = Sổ tay đang mở từ màn chơi (chạm Đóm cầm Sổ tay; nút QUAY LẠI về màn) |
| PhanTruyen | đoạn truyện cần chiếu ở scene CotTruyen: "mo_dau", "sau5", "sau10", "sau15", "sau20" |
| DaXemTruyen | 1 = đã xem đoạn mở đầu (lưu trong máy; lần sau bấm CHƠI vào thẳng bản đồ) |
| DomDungONha | nhà Đóm đứng trên Bản đồ làng lần trước (nhỏ hơn màn mới nhất nghĩa là vừa mở nhà mới, thì cho Đóm bay sang) |
| SaiTichLuy | số lần sai của màn ManTichLuy (giữ khi bấm Làm lại) |
| GoiYTichLuy | số gợi ý đã dùng của màn ManTichLuy |
| ManTichLuy | màn mà hai số trên thuộc về |
| TheGTDaXem | thẻ giới thiệu đồ mới nào đã xem trong lần mở game này |
| CheDoTest | 1 = bật phím test F2 |
| NhacNen | bản nhạc nền đang phát ("menu", "man", "bang_chuyen") |
| AmLuongNhac | âm lượng nhạc nền 0..100 |
| AmLuongHieuUng | âm lượng tiếng hiệu ứng 0..100 |
| CDMo | 1 = bảng Cài đặt đang mở |
| CDDaTao | 1 = đã tạo hình bảng Cài đặt |
| CDKeo | thanh âm lượng đang kéo ("nhac" / "hieuung") |
| TrangThaiTruocCD | TrangThaiGame trước lúc mở Cài đặt (đóng bảng thì trả lại) |

## Biến của màn chơi: trạng thái

| Biến | Nghĩa |
|---|---|
| MaMan | "L" + số màn, để đọc DuLieuLevel[MaMan] |
| TrangThaiGame | "choi" đang chơi · "xemthe" đang xem thẻ · "caidat" đang mở Cài đặt · "thang_cho" vừa thắng, chờ bảng thắng · "sotay_moi" thắng lần đầu màn 1, Đóm chờ được chạm để mở Sổ tay · "dang_xem" đang mở Sổ tay từ lúc đó · "thang" đang hiện bảng thắng |
| TrangThaiTruocThe | TrangThaiGame trước lúc hiện thẻ |
| DaVaoManXong | 1 = hiệu ứng vào màn đã chạy xong |
| BangChuyen | 1 = màn băng chuyền (5, 10, 15) |
| BangVoTan | 1 = băng chở dây chạy mãi (màn 5) |
| CoKim | 1 = màn có kìm |
| KhongXoay | khác rỗng = màn không xoay được, chứa câu Đóm giải thích |
| DungHet | luật dùng khay: "tat_ca" hoặc "linh_kien" |
| SoDoKieu | màn có sơ đồ: "hien", "nho", "nhoe" (rỗng = không có) |
| ThoiGianChoi | số giây đã chơi |
| ThoiGianMuc | thắng trong số giây này thì được ★2; thanh thời gian trên cùng dài theo phần còn lại |
| DemNguoc | 1 = màn đếm ngược (màn 8): hết giờ thì Đóm nhắc một câu |
| HetGio | 1 = quá ThoiGianMuc |

## Biến của màn chơi: khay, kéo thả, xoay

| Biến | Nghĩa |
|---|---|
| SoLuongKhay | số đồ còn trong khay theo loại (SoLuongKhay.pin …) |
| KhayThem | loại đồ đặt sẵn mà người chơi gỡ được về khay |
| SoOKhay | số ô khay |
| LoaiKhayDangXet | loại đồ đang xét trong vòng lặp |
| DangGiuChuot | 1 = chuột trái đang giữ (để mỗi lần nhấn chỉ xử lý một lần) |
| DangKeo | 1 = đang kéo vật hoặc kìm (các thao tác khác tạm dừng) |
| DangKeoKim | 1 = đang kéo kìm |
| CheDoGo | 1 = đang ở chế độ gỡ bằng kìm |
| ChoNhacKhoiKhay | 1 = vừa bấm vào ô khay, chờ kéo đi đủ xa mới lấy đồ ra |
| ChuotBamX, ChuotBamY | chỗ bấm chuột vào ô khay |
| ChuotBamVatX, ChuotBamVatY | chỗ bấm chuột vào vật trên bảng |
| LoaiKhayDangKeo, LoaiVatDangKeo | loại đồ đang kéo từ khay |
| HuongDangKeo | hướng của đồ vừa lấy từ khay |
| OThaCot, OThaHang | ô dưới chuột lúc thả |
| OChoPhepTha | 1 = ô đó thả được |
| ODaCoVat | 1 = ô đó đã có vật |
| VuaThaVat | 1 trong khung hình vừa thả vật, để cú thả không bấm nhầm nút |
| TatDen | 1 = mạch vừa đổi, tắt đèn |
| SoVatNguoiChoi | số vật người chơi đã lắp |

## Biến của màn chơi: băng chuyền

| Biến | Nghĩa |
|---|---|
| SoTrenBang | số món mỗi loại đang ở trên băng |
| SoViTri | số chỗ trên băng |
| SoChoBang | số chỗ trên băng lúc đầu |
| BangOff | quãng băng đã chạy |
| DaiBang | chiều dài vòng băng (px) |
| DemBang | biến đếm khi xáo trộn băng |
| NhomBang | khi xáo băng, đếm món theo loại + hướng (Tong, Dem) và số ngẫu nhiên của nhóm (Lech) |
| DemCho, ChoBan, ChoTrong, ChoTrongKhuat | biến tạm khi tìm chỗ trống để đưa món gỡ về lại băng |

## Biến của màn chơi: kiểm tra mạch

| Biến | Nghĩa |
|---|---|
| YeuCauKiemTra | 1 = vừa bấm KIỂM TRA |
| DangKiemTra | 1 = đang kiểm tra (trong khung hình này) |
| HienKetQua | 1 = đã có kết quả, Đóm nói |
| NguonCot, NguonHang | ô của pin xuất phát |
| PinCoDinh | 1 = pin xuất phát là pin có sẵn |
| TimThay | 1 = đã tìm được pin xuất phát |
| DiCot, DiHang | ô đang đi tới |
| CanhVao, CanhRa | cạnh đi vào / đi ra của ô đang xét |
| SoBuocDi | số bước đã đi (chặn vòng lặp vô tận) |
| TrangThaiDi | "" đang đi · "kin" về tới pin · "E1" đứt · … |
| CoDen | 1 = dòng điện đi qua ít nhất một đèn |
| LedNguoc, DiotNguoc | 1 = có đèn LED / điốt bị ngược |
| CoDinhNguoc | 1 = món bị ngược là món cố định |
| TenNguoc | tên món bị ngược (để Đóm nói) |
| CongTacMo | 1 = có công tắc đang tắt trên vòng mạch |
| KetQua | mã kết quả (xem BẢNG MÃ KẾT QUẢ) |
| OLoiCot, OLoiHang | ô nháy đỏ (-1 = không có) |
| TenConLai | tên món khay còn thiếu (KHAY_CON) |
| DemKhay, DemDat | biến đếm khi xét khay |
| DemDC, KhopDC | biến đếm khi so với sơ đồ (màn 12) |

## Biến của màn chơi: Đóm, gợi ý, sao

| Biến | Nghĩa |
|---|---|
| SoLanSai | số lần bấm KIỂM TRA sai |
| SoGoiYDaDung | số gợi ý đã dùng (≥ 1 thì mất ★3) |
| SoSao | số sao của lần thắng |
| GiaTriDoc | biến tạm để đọc số đã lưu trong máy: lúc thắng, đọc lại MoKhoa và sao của màn đã lưu rồi lấy số lớn hơn (bấm Preview thẳng một màn thì game chưa qua Menu, không đọc lại sẽ ghi lùi MoKhoa) |
| ChoGoiY | 1 = đã bấm Gợi ý một lần, bấm nữa trong 8 giây thì hiện |
| GoiYCot, GoiYHang | ô sai đầu tiên mà gợi ý chỉ ra |
| GoiYSo | thứ tự của ô sai sớm nhất đã thấy (hàng × 8 + cột; 99 = chưa thấy) |
| GoiYKieu | kiểu sai: thieu, sai_mon, sai_huong, chua_bat, thua |
| GoiYDA | ô đáp án ứng với ô sai |
| DemDapAn | biến đếm khi đi qua đáp án |
| GoiYCau, GoiYAnh | câu Đóm nói và hình mờ của gợi ý |
| CauThoaiCu | câu thoại trước (để biết lúc nào đổi câu) |
| LoiVuaBao | câu báo lỗi vừa nói |
| MauDuoi | màu đuôi Đóm: 1 xanh, 2 đỏ |
| TheKiHieuMan, TheDaMo, LoiGiaiThichKiHieu, TheGioiThieu | thẻ kí hiệu / thẻ giới thiệu đồ mới của màn |
| SoLanXemLai, DangHienSoDo | nút xem lại sơ đồ (màn 13) |
| DemO | biến đếm khi vẽ lưới |
| DoLechKhungPhai, DoLechKhay, DoLechThoai, DoLechBangThang | độ trượt của hiệu ứng giao diện (lúc đầu lệch đi, rồi hành động Tween đưa dần về 0) |

## Biến của mỗi vật trên bảng (LinhKien)

| Biến | Nghĩa |
|---|---|
| Loai | loại vật: pin, den, congtac, diot, led, day_thang, day_goc, o_khoa |
| LoaiKhay | loại ô khay mà vật trở về |
| Cot, Hang | ô trên bảng (-1 = chưa tính) |
| Huong | hướng xoay (xem BẢNG HƯỚNG XOAY) |
| CoDinh | 1 = có sẵn, không gỡ, không xoay |
| CoSan | 1 = đặt sẵn trong bố cục màn |
| Bat | công tắc: 1 bật, 0 tắt |
| CanhHo | CanhHo.tren/phai/duoi/trai = 1: cạnh có đầu dây |
| CanhCucCong | cạnh có đầu + |
| CanCapNhat | 1 = cần tính lại cạnh và hình |
| LaKiHieu | 1 = đã vẽ bằng kí hiệu |
| BuocBienKiHieu | hiệu ứng biến thành kí hiệu: 1 thu nhỏ, 2 phóng, 3 xong |
| DangBiKeo | 1 = đang bị kéo |
| LayTuKhay | 1 = vừa lấy từ khay |
| CuCot, CuHang | ô cũ (trả về nếu thả sai chỗ) |
| DangLac | đang lắc |
| QuaMach | 1 = dòng điện đi qua vật này |
| Loi | mã lỗi của vật bị ngược (để nháy đúng ô) |
| CoTrongDapAn | biến tạm của Gợi ý: 1 = vật nằm ở ô có trong đáp án |

## Biến của mỗi ô khay (OKhay)

| Biến | Nghĩa |
|---|---|
| LoaiKhay, LoaiVat | loại đồ của ô khay |
| Huong | hướng của món (băng chuyền) |
| Khoa | số dùng để xếp thứ tự khi xáo băng chuyền |
| ViTri | chỗ của món trên băng |
| GocX, GocY | vị trí gốc |
| TiLe, TiLeMucTieu | cỡ hiện tại / cỡ muốn tới (hiệu ứng phóng to) |
| CoNhipTho | 1 = "thở" nhẹ |
| DangChon | 1 = đang được bấm |

## Biến của object giao diện trong màn

| Object | Biến | Nghĩa |
|---|---|---|
| KhungThoai, DuoiThoai, TxtGo (khung thoại xanh đậm, đuôi khung, chữ hiện dần) | GocX, GocY | vị trí gốc, để hiệu ứng trượt vào đưa về đúng chỗ |
| NenBangChuyen (hình băng chuyền của nhóm, màn 5, 10, 15) | GocX, GocY | vị trí gốc, như khung bên phải |
| DomThang (Đóm cầm Sổ tay trên bảng thắng, chạm vào thì mở Sổ tay) | GocX, GocY | vị trí gốc, để bảng thắng trượt lên và nút phóng to quanh tâm |
| DomThang | TiLe, TiLeMucTieu | cỡ hiện tại / cỡ muốn tới (rê chuột thì 1,05, bấm thì 0,95) |
| DomThang | CoNhipTho | 1 = "thở" nhẹ (to nhỏ 3%) cho người chơi để ý |
| TxtNoiDungSoTay (điều vừa học, cột chữ bên phải bảng thắng) | GocX, GocY | vị trí gốc, như các chữ khác của bảng thắng |

## Biến của scene Cảnh truyện (CotTruyen)

| Biến | Nghĩa |
|---|---|
| Truyen | lời các đoạn truyện (chép từ PDF qua tools/noidung/cot_truyen.py): Truyen.<đoạn>[số khung] có Ai (người nói), Cau (câu nói), TaCanh (lời tả cảnh), Canh (hình nền cần vẽ), Dom / Chap (dáng Đóm / Chập), Von (1 = có ông Vôn); Truyen.KetThuc là chữ màn hình cuối game |
| KhungSo | khung đang chiếu (0 = khung đầu) |
| DemChu | số chữ của câu đã hiện (tăng 45 chữ mỗi giây; -1 = vừa sang khung mới) |
| TongSao | tổng số sao 20 màn (màn hình cuối game) |
| DemMan | biến đếm khi cộng sao |

## Biến của Menu và Bản đồ làng

| Scene / object | Biến | Nghĩa |
|---|---|---|
| Menu | LogoGocY, NutPlayGocY, NutSoTayGocY, NutXemTruyenGocY | chỗ gốc của logo và 3 nút, để hiệu ứng nảy lên đưa về đúng chỗ |
| Menu | GiaTriDoc, Dem | biến tạm để đọc tiến trình đã lưu trong máy; biến đếm màn khi đọc sao (sao của màn chưa thắng mà vẫn có số > 0 là sao lạc, xoá về 0) |
| ChonLevel | ManMoiNhat | màn mới nhất được chơi |
| ChonLevel | DomX, DomY | chỗ Đóm đứng trên bản đồ (Tween đổi 2 biến này khi Đóm bay sang nhà mới) |
| ChonLevel | BayTu | Đóm đang bay từ nhà số mấy sang nhà mới (0 = không bay) |
| ChonLevel | SangDan | nhà vừa thắng sáng dần lên: 0 = còn tối, 1 = sáng hẳn |
| Nha (ChonLevel) | DungX, DungY | chỗ Đóm đứng trước cửa nhà này (bên trái nhà ở hàng 01–05, 11–15; bên phải nhà ở hàng 06–10, 16–20) |
| Nha, TxtSoNha, DuongNoi (ChonLevel) | SoThuTu | số màn của ngôi nhà / số nhà / nhà mà đoạn đường dẫn tới |
| SaoNha (ChonLevel) | SoThuTu, ThuTu | màn của ngôi sao; sao thứ mấy trên mái (0..2) |
