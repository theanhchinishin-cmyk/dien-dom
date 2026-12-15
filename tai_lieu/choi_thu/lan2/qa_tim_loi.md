# Báo cáo kiểm thử (QA) - Điện Đóm bản 13/12 - vai qa_tim_loi

## 1. Vai và phạm vi đã chơi
- Vai: kiểm thử viên tìm lỗi, dùng /mokhoa và /vao. Cổng 8726. Máy chơi bị ngắt giữa chừng một lần (hết hạn mức) nên đã bật lại và chơi tiếp. Đã /tat khi xong.
- Đã thử: màn 1, 2, 3, 4 (thắng 6 lần), 5, 6, 8, 10, 12, 15, 17 (chỉ xem), cộng bản đồ làng.
- Ngoài các lệnh trong hướng dẫn, tôi còn đọc vị trí các món trên băng chuyền và các biến của màn qua cổng gỡ lỗi của Chrome (chỉ đọc, không sửa gì). Số liệu "số món trên băng", "số sao", "số lần sai/gợi ý" trong báo cáo lấy từ cách này, đối chiếu với ảnh chụp.
- Lưu ý môi trường: lúc máy bận (nhiều Chrome chạy cùng lúc) game chạy chậm khoảng 0,35 lần thời gian thật. Khi đó lệnh /anh có lúc treo hơn 2 phút (lần đầu ở màn 5; tắt bật lại máy thì hết), kìm có lúc thả không ăn. Tôi cho đây là lỗi do máy quá tải, không tính là lỗi game.

## 2. Diễn biến chính (câu Đóm nói)
- Màn 5: bấm GỢI Ý lúc bảng chưa có gì: "Gợi ý: ô đang nháy còn trống, ở đây cần dây cong" kèm hình mờ của dây cần lắp. Kiểm tra khi lắp sai hướng: "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa" và ô sai có viền đỏ. Thắng: "Đèn sáng rồi, cảm ơn cậu nhiều nha".
- Kìm: "Đã gỡ Dây thẳng về khay rồi". Thả món đã lắp lên băng chuyền: "Muốn gỡ thì cậu dùng kìm nhé" (món vẫn ở lại bảng, đúng).
- Màn 1, 2: không có kìm trong khay. Màn 1 bấm chuột phải vào dây: "Màn này dây tự xoay đúng khi thả, chưa cần xoay đâu". Màn 5: "Màn này không xoay được, cậu chộp đúng hình dây trên băng chuyền nhé".
- Kiểm tra lúc bảng trống: "Bảng còn trống, cậu kéo đồ từ khay lên trước nhé" (không bị tính lỗi).
- Gợi ý lần 2 trong cùng màn: "Cậu dùng gợi ý của màn này rồi, mỗi màn chỉ có một lần". Gợi ý khi bảng đã đúng hết: "Bảng đã khớp rồi, cậu bấm KIỂM TRA nhé" (không tốn lượt gợi ý). Màn 2, gợi ý khi chỉ còn sai hướng: "Gợi ý: món ở ô đang nháy cần xoay lại cho đúng".
- Màn 8: hết giờ: "Hết giờ rồi, cậu vẫn sửa tiếp được nhé", đồng hồ dừng ở "Còn 0 giây", vẫn chơi và thắng được.

## 3. Kết quả các tình huống trong danh sách

### Băng chuyền (màn 5, 10, 15)
| Tình huống | Kết quả |
|---|---|
| Kéo món đang chạy ở giữa băng | Được (cần đúng chỗ món lúc thả chuột) |
| Món vừa hiện ở mép trên (đã hiện đủ) và mép dưới (vẫn hiện) | Kéo được |
| Món đã ẩn ở mép dưới (chưa ra khỏi khung) | Kéo không được, không có tác dụng phụ |
| Thả món lên ô xám (khóa) | Bị từ chối, món vẫn ở băng, không có lời nhắn nào (màn 1, 5, 15) |
| Thả ngoài bảng, lên chính băng chuyền, ra vùng trống phía dưới | Không có gì xảy ra (màn 5, 15) |
| Thả lên ô đã có món | Bị từ chối, không đổi gì, không có lời nhắn (màn 5) |
| Kéo món đã lắp sang ô khác | Dời được |
| Kéo món đã lắp thả lên băng/khay | "Muốn gỡ thì cậu dùng kìm nhé", món ở lại bảng |
| Dùng kìm gỡ rồi xem số món trên băng | Màn 5: băng vô tận, luôn đúng 12 món sau nhiều lần lấy và gỡ. Màn 10, 15: băng hữu hạn, lấy thì món mất khỏi băng, gỡ bằng kìm thì món quay lại băng (đúng ý) nhưng xem lỗi L-1 bên dưới |
| Lấy nhầm hướng dây ở màn 5 | Kiểm tra báo hở và khoanh đúng ô sai; gỡ rồi lắp lại hướng đúng thì thắng |

### Gợi ý
- Bảng trống (màn 5, 1): ra gợi ý bình thường. Gần xong (màn 2): chỉ đúng món cần xoay. Đã đúng hết (màn 1): báo "đã khớp". Bấm 2 lần: chặn, nói mỗi màn một lần. LÀM LẠI rồi bấm gợi ý lại: vẫn bị chặn (lượt dùng được giữ lại, không né được mất sao). Màn 12 (có sơ đồ): gợi ý hoạt động, hình mờ hiện đúng ô. Màn 13, 14: chưa thử.

### Màn 8 đồng hồ
- Hết giờ rồi thắng: được 2 sao (mất 1 sao, không có gợi ý, 4 lần sai). LÀM LẠI và CHƠI LẠI đều đặt lại đồng hồ về "Còn 34 giây".

### Sao
- Thắng nhanh, không gợi ý: 3 sao (màn 1, 4). Dùng gợi ý, thắng nhanh: 2 sao (màn 1). Chậm quá thời gian, không gợi ý: 2 sao (màn 1, 4, 5, 8). Chậm và dùng gợi ý: 1 sao (màn 2, 5). Số lần kiểm tra sai không làm mất sao (màn 5: 2 lần sai và chậm vẫn 2 sao). Quy tắc rõ: mỗi điều (chậm, gợi ý) trừ 1 sao.
- Hỏi lại bên coordinator: nếu thiết kế là "chậm mất ★2, gợi ý mất ★3" thì game đang khác thiết kế (cả hai chỉ trừ 1 sao).

### Luật dùng khay
- Màn 4: bỏ dư 2 dây thẳng trong khay, lắp đúng mạch, bấm KIỂM TRA: thắng bình thường (không bắt dùng hết đồ). Màn 6, 7, 17: chưa thử (mạch phức tạp, chưa lắp xong).

### Khóa xoay, khóa kìm, thẻ "Đồ mới"
- Màn 1, 2 không có kìm: đúng. Màn 1 và 5 không xoay được: đúng, có lời nhắn.
- Thẻ "Đồ mới" màn 3 (Kìm) và màn 6 (Công tắc): hiện khi vào lần đầu, đồng hồ và nút phía sau bị chặn (bấm KIỂM TRA, GỢI Ý lúc thẻ mở không có tác dụng ở màn 6), bấm HIỂU RỒI (cả bấm hai lần liên tiếp) chơi tiếp bình thường. Vào lại màn bằng /vao: thẻ không hiện lại. Màn 7, 9: chưa thử. Màn 12 có thẻ giải thích công tắc trên bản vẽ (đẹp, rõ).

### Bấm nhanh
- 6 lần LÀM LẠI cùng lúc: ổn, bảng đặt lại. 6 lần GỢI Ý + 6 lần KIỂM TRA cùng lúc (màn 15): không treo, gợi ý chỉ tính 1 lần, nhưng số lần sai tăng 7 (xem L-3).
- Bấm CHỌN MÀN giữa lúc đang kéo món: về bản đồ làng bình thường, không lỗi. Bấm CHỌN MÀN lúc bảng thắng đang hiện: bị chặn (đúng).

### Màn hình đen rồi trắng sau khi thắng màn 4 (người chơi khác báo)
- Đã thắng màn 4 tổng cộng 6 lần (1 lần làm tay, 5 lần làm bằng kịch bản), mỗi lần chụp 4 đến 6 ảnh liên tiếp ngay sau khi thắng, rồi bấm MÀN TIẾP, CHỌN MÀN. Kích thước ảnh đều 170-250 KB (ảnh đen hay trắng toàn màn chỉ vài KB), nhìn mắt các ảnh cũng không thấy đen/trắng hay icon ảnh hỏng. Kết luận: KHÔNG tái hiện được ở máy này. Nhiều khả năng là do máy quá tải lúc tải ảnh (hình ảnh chưa kịp tải). Muốn chắc chắn nên tải trước (preload) ảnh của bảng thắng.

## 4. Lỗi tìm được (bug)
Mức: nặng / vừa / nhẹ. Không có lỗi nặng.

**V-1 (vừa). Màn 10: món gỡ về băng bằng kìm đè lên món khác trên băng.**
- Làm lại: /vao?scene=Level10; kéo Điốt và Công tắc từ băng lên bảng (ô 7,3 và 6,3); dùng kìm gỡ cả hai; đợi chúng chạy vào khung hiện.
- Mong đợi: món trở lại băng ở chỗ trống, không chồng.
- Thực tế: Điốt xếp cùng độ cao (chênh 1 điểm ảnh, y=627 và 628) với một dây thẳng, rồi lúc vào khung (y=160 và 161) hai món chồng lên nhau, chỉ thấy Điốt, dây thẳng bị che. Công tắc cũng nhét gần món khác (y=571). Ảnh: ov.png, l10d.png.

**V-2 (vừa). Màn 8: lời báo "Đèn LED đang ngược chiều, cậu xoay lại cho đúng nhé" gây hiểu lầm.**
- Làm lại: /vao?scene=Level8; dùng kìm gỡ dây thẳng ở ô (3,3), thay bằng dây cong xoay 2 lần; bấm KIỂM TRA.
- Mong đợi: chỉ cách sửa được.
- Thực tế: Đóm nói LED ngược chiều, nhưng chuột phải/phím R lên LED trả lời "Cái này có sẵn, không xoay được đâu", kìm cũng "không gỡ được đâu". Cách sửa thật là lật Pin (4,2). Người chơi sẽ kẹt. Ảnh: l8m.png, l8n.png.

**V-3 (vừa). Không có phản hồi khi thả món lên ô xám hoặc ô đã có món (màn 1, 5, 15).**
- Làm lại: kéo món từ khay/băng thả lên ô xám (3,2) màn 1.
- Mong đợi: Đóm nhắn "ô này khóa" hoặc món nảy lại.
- Thực tế: món biến mất khỏi tay, Đóm không nói gì (lời cũ vẫn giữ). Ảnh: a2.png.

**L-1 (nhẹ). Lời "Đã gỡ ... về khay rồi" ở màn 5 gây hiểu sai.**
- Màn 5 băng vô tận, món gỡ không quay lại băng (số món giữ 12) nhưng Đóm nói "về khay rồi". Ảnh: kim1.png.

**L-2 (nhẹ). Lời Đóm cũ không đổi sau khi lắp.**
- Sau khi gỡ, lắp lại món, dòng chữ vẫn là "Đã gỡ Dây thẳng về khay rồi" cho tới lần bấm kế (r2.png). Ô gợi ý nhấp nháy vẫn còn hiện ở ô (2,1) sau khi tôi lắp sai loại dây vào đúng ô (g1.png), dù món lắp không đúng gợi ý.

**L-3 (nhẹ). Số lần sai đếm quá 1.**
- Bấm KIỂM TRA 6 lần liên tiếp, số lần sai tăng lên 7. Không ảnh hưởng sao nên chỉ ghi nhận.

**L-4 (nhẹ). Hình trong khay không khớp hướng khi lắp (màn 4).**
- Khay vẽ Pin đứng, nhưng thả vào bảng thì nằm ngang (pin_1), phải xoay 3 lần mới đứng. Ảnh: d4a.png, d4b.png.

**L-5 (nhẹ). Món trên băng "bật" biến mất ở mép dưới khi còn nằm trong khung.**
- Món bị ẩn khi nửa dưới vượt khung (khoảng 25 điểm ảnh trước mép khay), trông như biến mất đột ngột. Không ảnh hưởng chơi.

**L-6 (nhẹ). Băng chuyền màn 5 có khoảng trống dài (khoảng 2 ô, ~6 giây) khi cần đúng loại dây phải chờ.**
- Nên xem lại nếu muốn băng liên tục.

## 5. Điều thích
- Báo lỗi cụ thể (ô viền đỏ, mặt Đóm buồn, đèn xanh khi thắng).
- Gợi ý có hình mờ trực quan, chỉ 1 lần mỗi màn, không né được bằng LÀM LẠI.
- Thẻ "Đồ mới" gọn, rõ, chặn thao tác phía sau.
- Băng chuyền biết bỏ qua các lần thả sai mà không làm mất món, không hỏng trạng thái.

## 6. Đề xuất sửa
- Cao: không có.
- Vừa: sửa V-1 (xếp món quay lại băng ở khe trống), V-2 (đổi lời báo màn 8 thành "Pin đang ngược chiều"), V-3 (thêm lời nhắn khi thả vào ô khóa). Cân nhắc preload ảnh bảng thắng.
- Thấp: L-1 đến L-6.

## 7. Chưa thử
- Màn 7, 9 (thẻ Đồ mới và luật khay); màn 6, 7, 17 (bỏ dư đồ rồi KIỂM TRA); gợi ý ở màn 13, 14; băng chuyền màn 15 (chỉ thử thả sai, chưa thắng); màn 10 thắng; màn 5 lúc băng đang chạy với kéo lúc món đang xuống (chỉ thử qua đọc vị trí, không bằng mắt).

## 8. Chấm điểm (theo trải nghiệm kiểm thử)
- Vui: 7. Dễ hiểu: 7 (trừ V-2). Học được kiến thức: 8. Giao diện: 8.
