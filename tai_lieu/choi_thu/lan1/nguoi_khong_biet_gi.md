# Báo cáo chơi thử: nguoi_khong_biet_gi

## 1. Vai và phạm vi
- Vai: người hoàn toàn không biết gì về điện, ít chơi game, thiếu kiên nhẫn, hay bấm thử mọi thứ, không đọc chữ dài. Không dùng /mokhoa, /vao.
- Đã chơi: Menu, Sổ tay (lúc trống và sau khi thắng 4 màn), Màn hướng dẫn, Màn 1, 2, 3, 4. Cả 4 màn đều thắng. Khoảng 110 thao tác, mỗi màn thử 1 lượt (màn hướng dẫn thử khoảng 10 lần sai/lạ).
- Kết quả: Màn HD không hiện sao, Màn 1: 3 sao (0 lỗi), Màn 2: 3 sao (1 lỗi), Màn 3: 3 sao (0 lỗi), Màn 4: 2 sao (0 lỗi, đã bấm Gợi ý 1 lần, đã gỡ dây bằng kìm).

## 2. Diễn biến
- Menu (01_menu): 2 nút CHƠI và SỔ TAY, rõ ràng. Bấm SỔ TAY: trang trống, "Sổ tay còn trống ... Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé" (02_sotay). Bấm lung tung lên trang giấy không có gì xảy ra. Hợp lý.
- Màn hướng dẫn (03): Đóm nói "Chào, tớ là Đóm! Cậu hãy kéo pin vào ô còn trống trong mạch". Ô trống có viền vàng nét đứt nên dễ thấy.
  - Bấm KIỂM TRA khi chưa có pin: "Chưa có pin thì đèn không sáng, cậu lắp pin vào trước nhé". Tốt, đúng mức. (04)
  - Bấm GỢI Ý 3 lần: cả 3 lần đều ra "Gợi ý: Làm theo lời tớ trong bóng thoại này nhé, từng bước một." Không có ích gì, như đang bị đá về chỗ cũ. (05)
  - Bấm chuột trái lên pin trong khay: "Cậu giữ chuột rồi kéo nó lên bảng nhé". Tốt.
  - Kéo pin thả vào ô lưới trống, thả ra ngoài bảng, thả lên bóng đèn: pin bật về khay, KHÔNG có lời nào giải thích tại sao (07, 08). Câu Đóm vẫn là câu cũ.
  - Kéo "Dây cong x0" ra bảng: "Món này hết rồi". Tốt.
  - Kéo kìm thả lên ô trống: "Cậu kéo kìm tới món muốn gỡ rồi thả ra nhé". Tốt.
  - Thả pin đúng ô: pin nằm ngang, Đóm nói "Bấm chuột phải vào pin để xoay cho khớp với mạch". Trước đó tôi bấm chuột trái lên pin (giống người chơi bình thường) thì không có gì xảy ra và câu Đóm không đổi. Bấm KIỂM TRA lúc chưa xoay: "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa" (13). Ô viền đỏ là ô dây ở giữa, không phải ô pin, nên người chơi sẽ nghĩ lỗi nằm ở dây, không phải ở pin.
  - Bấm chuột phải: pin xoay, Đóm nói tiếp "Giữa mạch đang có sợi dây thừa, cậu dùng kìm gỡ nhé" (14). Kéo pin đã lắp về khay: không được, cũng không có lời giải thích. (15)
  - Dùng kìm gỡ dây thừa: "Cậu bấm kiểm tra xem đèn sáng chưa nha", dây về khay (Dây cong x1). Bấm KIỂM TRA: "Đèn sáng rồi, giờ cùng tớ đi thắp sáng làng đêm nhé", đèn sáng, đom đóm xanh. (17)
  - Sau khoảng 3 giây tự chuyển sang bản đồ làng. Không có nút "Tiếp tục" hay hiệu ứng báo thắng ở màn này (không có bảng sao như các màn sau).
- Bản đồ làng (18): 15 ngôi nhà giống hệt nhau, chỉ nhà 01 mở. Bấm nhà 02 (khóa): không phản hồi gì, không biểu tượng khóa (19). Nút "Đi tiếp >" chuyển sang trang 16-20 (20), toàn nhà khóa.
- Màn 1 (21): Đóm nói "Nhà tớ bị mất mấy đoạn dây, cậu lắp dây vào giúp tớ nhé". Trên bảng có pin, bóng đèn và một ô xám sáng bật ở giữa, rất bắt mắt. Tôi nghĩ ô xám là chỗ cần lắp dây nên kéo dây thẳng, rồi dây cong vào ô xám: bị từ chối im lặng 2 lần (22, 24). Câu Đóm vẫn là "Bảng còn trống, cậu kéo đồ từ khay lên trước nhé" (câu này còn sai vì bảng có pin và đèn rồi). Ô xám thật ra là ô khóa/trang trí, không ai nói điều đó. Tôi phải thả dây vào ô trống bất kỳ mới thấy dây ra, rồi tự đoán đường dây quanh pin và đèn.
  - Kéo dây đã đặt về khay: "Muốn gỡ thì cậu dùng kìm nhé". Tốt.
  - Dùng kìm: lần 1 thả lệch tâm ô (cách tâm khoảng 10-20 điểm ảnh) thì không gỡ được và không có phản hồi; lần 2 thả đúng tâm thì ra "Đã gỡ Dây góc về khay rồi". Tên "Dây góc" khác với "Dây cong" trong khay.
  - Bấm LÀM LẠI: màn reset ngay, không hỏi xác nhận, không mất gì. (30)
  - Tôi nhầm cột khi đặt nên đặt dây sai chỗ, phải Làm lại. Sau khi đặt đúng cột, dây đã tự xoay đúng hướng nên KIỂM TRA thắng ngay: "Đèn sáng rồi, cảm ơn cậu nhiều nha", 3 sao, bảng "Hoàn thành màn 1! ... Đã cập nhật Sổ tay: Mạch kín. Dòng điện chỉ chạy khi mạch nối thành một vòng kín". (32)
- Màn 2 (33): "Mạch còn hở, có dây đang xoay sai, cậu tìm giúp tớ nha". Không chỉ rõ dây nào. Bấm KIỂM TRA: "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa". Tôi bấm chuột phải đúng dây (hơi đoán), sau đó đặt 3 dây bên trái, trong đó dây thẳng và dây cong cần xoay thêm. Sau khi sửa xong, câu Đóm vẫn là lời báo lỗi cũ "Mạch còn hở ở ô viền đỏ" cho đến khi bấm lại KIỂM TRA (36). Thắng, 3 sao dù đã sai 1 lần. Bảng báo "Đồ mới cho màn sau: Pin". (37)
- Màn 3 (38): "Mạch chưa có nguồn nên đèn chưa sáng, cậu lắp pin giúp tớ nhé". KIỂM TRA khi còn trống: "Bảng còn trống, cậu kéo đồ từ khay lên trước nhé" (lại sai vì bảng có đèn và 2 dây). Kéo pin và 4 dây cong vào các vị trí, xoay: thắng, 3 sao.
- Màn 4 (41): "Mạch có dây lắp nhầm, cậu dùng kìm tháo ra rồi lắp lại nha". Bấm GỢI Ý: "Gợi ý: Góc thì phải dùng dây cong, ở giữa còn một dây thừa" (42), hữu ích và cụ thể hơn gợi ý ở màn hướng dẫn. Gỡ 2 dây thẳng sai bằng kìm, lắp lại, thắng nhưng chỉ 2 sao (45). Không rõ vì sao bị mất sao, vì số lần sai là 0. Có thể do dùng gợi ý hoặc số lần gỡ, game không nói.
- Sổ tay sau 4 màn (46, 47): có 3 thẻ (dây, bóng đèn, pin), mỗi thẻ có hình và vài câu, rất dễ đọc. Trên mỗi thẻ có dòng chữ "HÌNH MINH HỌA" (giống chữ giữ chỗ chưa thay).

## 3. Chỗ bối rối / khó hiểu / bực mình
1. Ô xám ở Màn 1 trông như "chỗ cần lắp" nhưng kéo dây vào thì bị từ chối im lặng, không biết vì sao (22, 24, 25). Đây là chỗ khó chịu nhất.
2. Thả đồ sai chỗ (ô lưới trống ở màn HD, thả ngoài bảng): đồ bay về khay, Đóm không nói gì (07, 08).
3. Gợi ý ở màn HD vô nghĩa, lặp lại câu "làm theo lời tớ" 3 lần liền (05).
4. Câu "Bảng còn trống" xuất hiện khi trên bảng đã có pin, đèn và dây (22, 39).
5. Câu báo lỗi cũ không tự biến mất sau khi sửa đúng (36). Người chơi không biết đã sửa xong hay chưa nếu không bấm KIỂM TRA.
6. Lỗi "ô viền đỏ" ở màn HD chỉ vào ô dây giữa, nhưng nguyên nhân thật là pin chưa xoay (13).
7. Không có cách biết "bấm chuột phải để xoay" nếu không ở màn HD. Ở các màn 2-4 không có lời nhắc nào nhắc lại, người chơi mới trên máy tính bảng/laptop không có chuột phải sẽ kẹt. Bấm chuột trái lên linh kiện không làm gì (12).
8. Kìm phải thả đúng tâm ô, thả lệch một chút thì im lặng không làm gì (27).
9. Bản đồ làng: nhà khóa và nhà mở nhìn giống hệt nhau, bấm nhà khóa không có phản hồi (19).
10. Màn HD kết thúc rồi tự nhảy sang bản đồ, không có bảng chúc mừng/ sao, người chơi ít chữ nghĩa dễ nghĩ game bị lỗi chuyển cảnh.
11. Quy tắc tính sao không rõ (Màn 4: 0 lỗi mà vẫn 2 sao).
12. Tên "Dây góc" (thông báo) khác "Dây cong" (khay).

## 4. Lỗi game (bug)
- Không có crash. Lỗi nhỏ:
  - Câu "Bảng còn trống" sai khi đã có đồ cố định trên bảng (Màn 1, Màn 3; ảnh 22, 39).
  - Câu báo lỗi cũ còn nguyên sau khi sửa đúng (Màn 2, ảnh 36).
  - Không kéo được pin đã lắp ở màn HD về khay (ảnh 15); có thể là cố ý nhưng không giải thích.
  - Kìm thả lệch tâm ô không gỡ được, không phản hồi (ảnh 27, tái hiện: thả cách tâm khoảng 10-20 điểm ảnh).
  - Nhãn "HÌNH MINH HỌA" lộ ra trong Sổ tay (46, 47).

## 5. Điều thích
- Giao diện đẹp, nền trời đêm, đom đóm dễ thương, chữ to và rõ.
- Màn HD dẫn từng bước, mỗi bước Đóm đổi câu, rất dễ làm theo.
- Phản hồi khi KIỂM TRA lúc bảng trống, khi hết đồ ("Món này hết rồi"), khi kéo đồ lắp xuống rồi dùng kìm đều đúng và ngắn.
- Dây tự xoay đúng ở Màn 1 làm người mới thắng nhanh, tạo cảm giác tự tin.
- Đèn sáng và đom đóm xanh khi thắng, đom đóm đỏ khi sai, dễ hiểu.
- Bảng thắng ngắn gọn kèm câu kiến thức; Sổ tay ghi lại đẹp mắt; gỡ dây có kìm là ý hay.
- LÀM LẠI an toàn, không phạt.

## 6. Đề xuất sửa
Cao:
- Màn 1: giải thích ô xám (đổi hình/màu cho khác hẳn ô để đặt, hoặc ẩn đi, hoặc Đóm nói "Ô này bị khóa") và khi thả vào ô khóa/ô sai hãy có một câu ngắn.
- Mọi lần thả sai chỗ: Đóm nói một câu ngắn ("Chỗ này không đặt được nhé") thay vì im lặng.
- Gợi ý ở màn HD phải theo từng bước (bước pin/xoay/kìm), không lặp câu chung.
- Nhắc lại "chuột phải để xoay" ở màn 2 và thêm một cách xoay khác (bấm đúp, hoặc nút xoay) cho người không có chuột phải; hoặc cho chuột trái xoay.
- Tự xóa/cập nhật câu báo lỗi cũ khi người chơi thay đổi bảng (nhất là sau khi sửa đúng).
Vừa:
- Sửa câu "Bảng còn trống" khi bảng đã có đồ cố định (đổi thành "Cậu chưa lắp gì cả").
- Khi lỗi hở ở màn HD do pin chưa xoay, ô viền đỏ nên chỉ vào pin.
- Nới vùng thả của kìm (cả ô, không chỉ giữa).
- Thêm biểu tượng khóa cho nhà bị khóa và một câu khi bấm vào ("Thắng màn trước để mở nhé").
- Thêm bảng chúc mừng ngắn khi xong màn HD.
- Giải thích cách tính sao (vd "Dùng gợi ý thì mất 1 sao").
- Thống nhất "Dây góc" / "Dây cong".
Thấp:
- Thay chữ "HÌNH MINH HỌA" bằng chú thích thật hoặc bỏ.
- Cho phép kéo đồ đã lắp về khay mà không cần kìm ở màn HD, hoặc nói rõ lý do.

## 7. Chấm điểm (1-10)
- Vui: 7
- Dễ hiểu: 6 (màn HD tốt, nhưng ô xám Màn 1, thả sai chỗ im lặng, chuột phải và gợi ý lặp làm hụt)
- Học được kiến thức: 7 (mạch kín, nguồn, xoay linh kiện, mạch hở hiện ra qua bảng thắng và Sổ tay; người chơi ít đọc có thể bỏ qua)
- Giao diện: 8

Ảnh chụp nằm trong thư mục: C:\Users\thequ\Documents\GDevelop projects\Đóm\_x\choithu\nguoi_khong_biet_gi\ (01_menu.png ... 47_sotay_den.png).
