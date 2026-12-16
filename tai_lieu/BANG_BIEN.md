# Bảng biến của Điện Đóm

Tự sinh bởi tools/da_chay/dot31_don_4_chu_thich.py (đợt 31); bản trong game nằm ở đầu trang event "Sự kiện chung các màn".
Object trên bảng mạch: LinhKien = mọi vật đặt trên bảng; OKhay = ô đồ trong khay; NutKim = cái kìm; NenOVat = ô nền dưới vật cố định; TheKiHieu = thẻ "Vật thật → Kí hiệu".

## Biến toàn cục (cả game)

| Biến | Nghĩa |
|---|---|
| LevelHienTai | số màn đang chơi (1..20) |
| ManCuoi | số màn của game (20) |
| MoKhoa | màn cao nhất đã mở |
| Sao | số sao từng màn: Sao.L1 … Sao.L20 |
| DuLieuLevel | dữ liệu từng màn (L1 … L20): tên, lời thoại, đồ trong khay (Khay), đáp án (DapAn), luật riêng của màn |
| DungCu | bảng dụng cụ: tên (Ten, TenThuong), hình kí hiệu (IconKiHieu), màn mở kí hiệu (MoKiHieu), câu gợi ý (GoiYCan, GoiYXoay) |
| ThuTuKhay | thứ tự các loại đồ trong khay |
| SoTayTrang | nội dung các trang Sổ tay |
| TrangSoTayMo | trang Sổ tay cần mở khi vào (-1 = trang mặc định) |
| SoTayTuMan | 1 = Sổ tay đang mở từ nút SỔ TAY trong màn (nút QUAY LẠI về màn) |
| TracNghiem | câu hỏi trắc nghiệm sau khi thắng, theo màn (TracNghiem.L1 …) |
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
| TrangThaiGame | "choi" đang chơi · "xemthe" đang xem thẻ · "caidat" đang mở Cài đặt · "thang_cho" vừa thắng, chờ bảng thắng · "thang" đang hiện bảng thắng |
| TrangThaiTruocThe | TrangThaiGame trước lúc hiện thẻ |
| DaVaoManXong | 1 = hiệu ứng vào màn đã chạy xong |
| BangChuyen | 1 = màn băng chuyền (5, 10, 15) |
| BangVoTan | 1 = băng chở dây chạy mãi (màn 5) |
| CoKim | 1 = màn có kìm |
| KhongXoay | khác rỗng = màn không xoay được, chứa câu Đóm giải thích |
| DungHet | luật dùng khay: "tat_ca" hoặc "linh_kien" |
| SoDoKieu | màn có sơ đồ: "hien", "nho", "nhoe" (rỗng = không có) |
| ThoiGianChoi | số giây đã chơi |
| ThoiGianMuc | thắng trong số giây này thì được ★2 |
| DemNguoc | 1 = hiện đồng hồ đếm ngược (màn 8) |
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
| TracNghiemXong | 1 = đã xong câu hỏi trắc nghiệm (bảng thắng mới hiện) |
| DaTraLoiDung | 1 = đã chọn đúng câu hỏi trắc nghiệm |
| DoLechKhungPhai, DoLechKhay, DoLechThoai, DoLechBangThang | độ trượt của hiệu ứng giao diện |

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
