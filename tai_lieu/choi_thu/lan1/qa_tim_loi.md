# Báo cáo QA tìm lỗi (qa_tim_loi), game Điện Đóm

## 1. Vai và phạm vi
Kiểm thử viên tìm lỗi, dùng /mokhoa (mở tới màn 20) và /vao. Đã thử Màn 1 (kỹ nhất), 2, 3, 6, 9, 12, 17, 19, màn hình Chọn màn và Menu. Khoảng 150 thao tác. Màn 13 chỉ mới vào xem thẻ giới thiệu, chưa chơi. Đã thắng Màn 1 và Màn 2. Đã /tat.

Cách ghi: mọi ảnh nằm trong `_x/choithu/qa_tim_loi/`. Tọa độ ô (cột, hàng) đếm từ 0.

## 2. Những thứ chạy ĐÚNG
- Thả đồ lên ô xám, lên pin, lên bóng, lên khay, ra ngoài cửa sổ: bị từ chối, số đếm khay giữ nguyên (l1_c6, l1_f5).
- Đặt đè lên đồ khác: bị từ chối, khay không trừ (l1_d2).
- Số đếm khay đúng sau mỗi lần đặt và mỗi lần gỡ bằng kìm. Đã thử Màn 1, 6, 19 (l1_g5, sw4, d19_3). Lấy hết thì chữ xám "×0". Kéo thêm khi hết thì Đóm nói "Món này hết rồi".
- Kìm lên ô trống, ô xám, pin, bóng, nút KIỂM TRA: không có tác dụng. Kìm lên đồ có sẵn: "Cái này có sẵn, không gỡ được đâu".
- Chuột phải xoay đồ. Công tắc tự lắp bấm trái đúng 8 lần thì tắt, bấm 6 lần thì tắt (chẵn/lẻ đúng).
- KIỂM TRA khi bảng rỗng: "Bảng còn trống, cậu kéo đồ từ khay lên trước nhé".
- Thắng xong: bảng kết quả chặn các nút phía sau. Phím R trong bảng kết quả không làm gì. CHƠI LẠI reset sạch, kể cả `soLanSai` về 0. MÀN TIẾP bấm 3 lần liên tiếp chỉ sang 1 màn (Màn 3), không nhảy cóc.
- LÀM LẠI trả đủ số đếm khay (×4, ×2) và xóa hết dây đã đặt.

## 3. Lỗi tìm được (xếp theo mức nặng)

### [VỪA] L1. Khung "Sơ đồ" của màn 12 đè lên 4 ô chơi được
- Màn 12.
- Làm lại: vào Màn 12, bấm "Hiểu rồi", kéo dây cong từ khay thả vào (6,1), tức (664,150), nằm dưới khung "Sơ đồ" ở góc phải trên.
- Mong đợi: ô nằm dưới khung bị chặn, hoặc khung nằm ngoài vùng đặt đồ.
- Thật xảy ra: đồ vẫn đặt được. Dây bị khung tím phủ mờ nên khó thấy. Chuột phải vẫn xoay được dây dưới khung. Người chơi có thể vô tình đặt dây vào đó mà không biết.
- Ảnh: f12_1.png, f12_2.png (bản gộp m_f12.png).

### [VỪA] L2. Chuột phải / xoay đồ vừa đặt đôi khi bị bỏ qua, nên số lần xoay không khớp số lần bấm
- Màn 1 (cũng gặp ở Màn 2).
- Làm lại: kéo dây thẳng từ khay vào ô, đợi 0,5-1,5 giây, bấm chuột phải 1 lần. Dây vẫn nằm ngang, bấm thêm lần nữa mới xoay.
- Ảnh: k2.png (còn nằm ngang) và k3.png (xoay sau lần bấm sau); sol3.png và sol4.png: (4,2) vẫn ngang dù đã bấm phải; sol5.png: xoay sau lần bấm thêm.
- Cũng gặp: bấm 3 lần cho dây cong mà ra xoay 2 nấc (sol3.png). Có thể do tool giả lập bấm quá nhanh nên mất sự kiện. Chưa chắc là lỗi game, nhưng người chơi trên máy yếu có thể gặp. Cần kiểm tra lại bằng chuột thật.

### [VỪA] L3. Bấm trái lên dây vừa đặt, đang ở hướng "┘" (trái+lên), tự nhảy về hướng mặc định "┌"
- Màn 1.
- Làm lại: đặt dây cong vào ô, bấm chuột phải 2 lần để ra hình "┘", rồi bấm chuột TRÁI lên nó.
- Mong đợi: không đổi (như khi bấm trái lên "┐" và "┌", chúng giữ nguyên, ảnh t2, t4), hoặc xoay có quy luật.
- Thật xảy ra: dây đổi sang "┌". Gặp 3 lần (r3, r8, s2), lặp lại được. Xem m_r.png, m_t.png.

### [NHẸ] L4. Bấm KIỂM TRA nhiều lần đều tính là một lần sai, làm tụt sao
- Màn 1.
- Làm lại: mạch chưa kín, bấm KIỂM TRA 6 lần liên tiếp. `soLanSai` = 6. Sau khi sửa đúng và thắng, chỉ được 1 sao (win1.png).
- Mong đợi: bấm lặp lại cùng một mạch sai không bị tính thêm lỗi (hoặc có độ trễ giữa các lần kiểm tra).
- Với học sinh bấm nhiều lần lo lắng, sao bị trừ oan.

### [NHẸ] L5. Bấm đôi nhanh vào nhà ở màn Chọn màn: cú bấm thứ hai rơi vào màn chơi và làm thao tác lên đồ bên trong
- Chọn màn đến Màn 2.
- Làm lại: bấm 2 lần liên tiếp vào nhà 02 tại (440,215). Vào Màn 2, nhưng Đóm nói "Cái này có sẵn, không gỡ được đâu" thay cho lời mở màn "Mạch còn hở, có dây đang xoay sai...". Cú bấm thứ hai trúng dây có sẵn ở ô (4,1).
- Ảnh: cl2.png (số liệu `doMNoi` trong lần chạy).
- Ghi chú: cũng có thể bấm phải/trái chọn màn rồi vô ý xoay đồ ở màn mới.

### [NHẸ] L6. Nút CHỌN MÀN (góc phải trên, màn chơi) và VỀ MENU (màn Chọn màn) trùng vị trí
- Làm lại: trong màn chơi bấm đôi nhanh vào CHỌN MÀN (1175,30). Lần bấm thứ hai bấm trúng "VỀ MENU" của màn Chọn màn, game về Menu (cm1.png). Học sinh bấm đúp sẽ bị văng ra Menu.

### [NHẸ] L7. Không có phản hồi khi thả vào ô xám / lên pin / lên bóng
- Màn 1, 6.
- Thả đồ vào ô xám hoặc lên pin: không có chữ Đóm nói, không rung, không hiệu ứng, đồ chỉ "biến mất". Học sinh có thể tưởng game treo. (Thả vào ô đã có đồ, hoặc thả ra ngoài bảng, cũng vậy.)
- Ảnh: l1_b.png, l1_c6.png, a6_5.png (lời Đóm giữ nguyên "Bảng còn trống...").

### [NHẸ] L8. Cách gọi tên không thống nhất
- Khay ghi "Dây cong", câu Đóm nói khi gỡ ghi "Đã gỡ Dây góc về khay rồi" (g5.png). Nên thống nhất một tên.

### [NHẸ] L9. Pin trong khay vẽ DỌC nhưng khi đặt ra bảng thành NGANG
- Màn 6 (a6_5.png) và Màn 3 (i3_3.png). Học sinh phải đoán, có thể bấm R hoặc chuột phải.
- Khay Màn 3: chữ "MỚI" đè lên đầu pin (L3, w3.png).

### [NHẸ] L10. Đèn ở Màn 9 vẽ nhỏ, mờ, trông như hình tạm
- Màn 9: vật ở (4,1)-(4,2) là một nét sẫm hình sợi dây có nhãn +/-, khó nhận ra là đèn LED. Ảnh: L9.png, g9_2.png. Có thể là asset đang chờ (đúng quy tắc placeholder), cần xác nhận.

## 4. Những thứ không tái hiện được hoặc chỉ là hạn chế công cụ
- Thử kéo (/keo) cùng lúc với bấm LÀM LẠI bằng 2 lệnh chạy song song: dây rơi vào ô sai, LÀM LẠI không có tác dụng (p2.png). Đây là chuột giả lập dùng chung nên KHÔNG kết luận là lỗi game.
- Không thử được: bấm GỢI Ý / CHỌN MÀN khi đang kéo thật (công cụ kéo là một lệnh nguyên khối). Không thử MÀN TIẾP ở màn 20. Chưa chơi Màn 13.
- Phím R: xoay đồ vừa đặt (Màn 1: ┌ thành ┐, Màn 3: pin thành đứng). Trong bảng kết quả hoặc thẻ giới thiệu thì không làm gì (ổn).

## 5. Điều thích
- Thẻ giới thiệu (Màn 12) ngắn, hình rõ.
- Các thông báo của Đóm kịp thời ("Món này hết rồi", "Đã gỡ ... về khay rồi", "Cái này có sẵn...").
- Bảng thắng chặn đúng, CHƠI LẠI sạch.
- Số đếm khay chính xác, mờ đi khi hết.

## 6. Đề xuất theo mức quan trọng
- Cao/vừa: chặn đặt đồ dưới khung Sơ đồ (L1); kiểm tra lỗi mất sự kiện chuột phải và nhảy hướng (L2, L3).
- Vừa: không tính lỗi khi KIỂM TRA lặp lại cùng một mạch (L4).
- Thấp: phản hồi khi thả bị từ chối (L7); dời nút CHỌN MÀN / VỀ MENU; chặn cú bấm thứ hai khi đổi cảnh (L5, L6); thống nhất tên "dây cong"; pin dọc/ngang trong khay (L8, L9).

## 7. Điểm (từ góc nhìn QA, 1-10)
Vui: 7. Dễ hiểu: 7. Học được kiến thức: 8. Giao diện: 7.
