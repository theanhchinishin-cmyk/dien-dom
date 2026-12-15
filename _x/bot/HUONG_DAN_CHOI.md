# Cách chơi thử game "Điện Đóm" (dành cho người chơi ảo)

Game: Điện Đóm, game lắp mạch điện cho học sinh lớp 7 (GDevelop, chạy trên web). Màn hình 1280×720.
Bạn KHÔNG được sửa file nào của game. Chỉ chơi và ghi nhận xét.

## Bật máy chơi (trình duyệt riêng của bạn)
Thư mục làm việc: C:\Users\thequ\Documents\GDevelop projects\Đóm
  (node _x/bot/choi_server.mjs _x/build <CỔNG> _x/choithu/<TÊN_VAI> > _x/choithu/<TÊN_VAI>.log 2>&1 &)
  rồi chờ tới khi `curl -s 127.0.0.1:<CỔNG>/trangthai` trả về JSON (khoảng 5-15 giây). Game mở ở Menu, chưa có lưu gì.

## Điều khiển (curl -s "127.0.0.1:<CỔNG>/..."), nhớ để URL trong ngoặc kép
- /anh?ten=abc            chụp màn hình, trả về đường dẫn PNG -> mở bằng công cụ đọc ảnh (Read) để NHÌN
- /bam?x=..&y=..          bấm chuột trái (tọa độ điểm ảnh trên ảnh chụp)
- /phai?x=..&y=..         bấm chuột phải
- /keo?x1=..&y1=..&x2=..&y2=..   giữ chuột trái kéo rồi thả
- /phim?k=r               bấm phím
- /cho?ms=1500            chờ
- /trangthai              tên scene, màn, câu Đóm đang nói, kết quả lần kiểm tra
- /mokhoa?man=N, /vao?scene=LevelN   CHỈ dùng nếu vai của bạn được phép nhảy màn
- /tat                    tắt máy khi chơi xong (BẮT BUỘC tắt)

Mẹo đo: trong màn chơi, bảng lưới 8 cột × 5 hàng; tâm ô (cột c, hàng h, đếm từ 0) ≈ (88 + 96c, 108 + 96h).
Khay đồ ở cột bên phải. Sau mỗi thao tác nên chụp ảnh để xem chuyện gì xảy ra. Nhìn ảnh như người chơi thật nhìn màn hình.

## Báo cáo
Ghi file _x/choithu/<TÊN_VAI>/bao_cao.md bằng TIẾNG VIỆT, gồm:
1. Vai của bạn và bạn đã chơi tới đâu (màn nào, bao lâu, bao nhiêu lần thử)
2. Diễn biến: từng chỗ bạn nghĩ gì, làm gì, game phản hồi ra sao (trích câu Đóm nói)
3. Chỗ bối rối / khó hiểu / bực mình (kèm tên ảnh chụp)
4. Lỗi game (bug) nếu có: cách làm lại, ảnh chụp
5. Điều thích
6. Đề xuất sửa, xếp theo mức quan trọng (cao / vừa / thấp)
7. Chấm điểm 1-10: vui, dễ hiểu, học được kiến thức, giao diện
Câu trả lời cuối cùng của bạn: tóm tắt ngắn (≤ 25 dòng) các ý chính trong báo cáo.

## Nếu terminal của bạn là PowerShell (Windows)
- Bật máy chơi: Start-Process -WindowStyle Hidden node -ArgumentList '_x/bot/choi_server.mjs','_x/build','<CỔNG>','_x/choithu/<TÊN_VAI>' -WorkingDirectory 'C:\Users\thequ\Documents\GDevelop projects\Đóm'
- Gửi lệnh: dùng curl.exe (KHÔNG dùng curl, vì trong PowerShell curl là Invoke-WebRequest), ví dụ:
  curl.exe -s "http://127.0.0.1:<CỔNG>/trangthai"
  curl.exe -s "http://127.0.0.1:<CỔNG>/bam?x=640&y=430"

## Lưu ý về bản game này (bản 13/12)
- Bấm CHƠI ở Menu là vào thẳng bản đồ làng (không còn màn hướng dẫn riêng). Màn 1-3 tự dạy lắp, xoay, kìm.
- Điều khiển: giữ chuột trái kéo đồ từ khay thả vào ô; bấm chuột phải lên món trên bảng để xoay (hoặc rê chuột lên rồi bấm phím R);
  gỡ đồ bằng cách kéo cái kìm thả lên món đó; bấm chuột trái vào công tắc để bật/tắt.
- Màn 5, 10, 15: khay là băng chuyền, đồ chạy xuống liên tục. Chụp ảnh ngay trước khi kéo vì món đó đang di chuyển (khoảng 34 điểm ảnh mỗi giây).
- Trò chơi chạy trong trình duyệt không có loa: bạn KHÔNG nghe được âm thanh, đừng chấm phần âm thanh.
- BẮT BUỘC: viết báo cáo ra file bao_cao.md trong thư mục vai của bạn (đừng chỉ trả lời trong tin nhắn).
