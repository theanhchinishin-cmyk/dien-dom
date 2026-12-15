# LỜI ĐÓM NÓI KHI BẤM KIỂM TRA (đợt sửa 6). Sửa chữ ở đây rồi chạy:  python tools/gd6_noidung.py
#
# Mỗi câu có 3 phần: chuyện gì xảy ra  ·  VÌ SAO  ·  SỬA THẾ NÀO.
# Giá trị là BIỂU THỨC GDevelop (chuỗi phải nằm trong ngoặc kép "..."; ghép biến bằng dấu +).
# Mã lỗi do group "Kiểm tra mạch 4: kết luận" (Kiểm tra mạch - Kết luận) chọn.

BAO_LOI = {
    'TRONG': '"Cậu chưa lắp gì cả. Kéo một dụng cụ từ khay lên bảng mạch trước nhé."',
    'E1': '"Mạch còn chỗ hở nên dòng điện chưa đi được một vòng. Ô viền đỏ là chỗ bị đứt: nối dây hoặc xoay dây cho hai đầu chạm nhau."',
    'PIN_NGANG': '"Pin đang nằm ngang nên hai đầu pin không chạm hai đầu dây, mạch còn hở. Chạm nhanh vào pin để xoay cho nó đứng dọc."',
    'E2': 'TenVat + " là vật cách điện, dòng điện không chạy qua được nên mạch vẫn hở. Thử một vật bằng kim loại xem."',
    'E3': '"Ối, có đoạn dây nối tắt qua đèn: dòng điện chọn đường tắt, không đi qua đèn. Đó là chập mạch, dây nóng lên rất nguy hiểm! Đường vòng đó cần một đồng hồ, không phải dây trần."',
    'E4': '"Đèn LED chỉ cho dòng điện đi vào đầu ⊕. Bây giờ dòng điện đang đi vào đầu ⊖ nên đèn không sáng. Lần theo dây từ cực + của pin tới đầu ⊕ nhé."',
    'E6': '"Viên pin ở ngăn " + ToString(NganPinNguoc) + " bị ngược nên nó đẩy dòng điện ngược lại. Chạm nhanh vào nó để lật, cho đầu + của pin trùng dấu + của ngăn."',
    'E8': '"Mạch chưa có nguồn điện nên đèn không thể sáng. Đèn cần pin hoặc nguồn để có điện."',
    'SW_OFF': '"Công tắc đang mở (hở ra) nên mạch hở, dòng điện bị chặn lại. Chạm vào công tắc để đóng nó."',
    'DIENTHOAI': '"Điện thoại hết pin rồi, nó cũng đang cần điện như bóng đèn, không cho điện được. Tìm thứ khác trong khay nhé."',
    'THIEU_PIN': '"Hộp còn " + ToString(3 - SoPinTrongHop) + " ngăn trống. Ba ngăn phải đủ pin thì điện mới đi qua cả hộp."',
    'THIEU_CONGTAC': '"Mạch nối kín rồi, nhưng chưa bật tắt được vì chưa có công tắc. Thay một đoạn dây bằng công tắc nhé."',
    'PIN_THUA_3': '"Mạch có hộp pin rồi, không cần thêm pin. Chỗ đứt này cần một vật cho điện chạy qua để nối hai đầu dây."',
    'PIN_THUA_4': '"Mạch có hộp pin rồi, không cần thêm pin ở đây. Lấy pin ra và nối bằng dây nhé."',
    'THUA_NGUON': '"Mạch đã có nguồn rồi, không cần thêm nguồn nữa. Lấy bớt ra và nối bằng dây nhé."',
    'E5': '"Ampe kế đang nằm trên đường vòng bên cạnh đèn, dòng điện sẽ đi tắt qua nó và có thể làm hỏng đồng hồ. Ampe kế phải nằm ngay trên đường dây chính để dòng điện chạy xuyên qua."',
    'E7': '"Vôn kế gần như chặn dòng điện, nên đặt trên đường chính thì đèn không sáng. Hãy đặt vôn kế trên đường vòng nối hai đầu đèn."',
    'E9': '"Đồng hồ bị mắc ngược nên kim quay ngược. Dòng điện phải đi vào đầu + (chấm đỏ): chạm nhanh để xoay đầu + về phía dòng điện đi tới."',
    'CAN_AMPE': '"Mạch nối kín rồi, nhưng nhiệm vụ là đo dòng điện. Muốn đo thì dòng điện phải chạy xuyên qua ampe kế. Thay một đoạn dây trên đường chính bằng ampe kế nhé."',
    'CAN_VON': '"Mạch nối kín rồi, nhưng vôn kế chưa nối vào hai đầu bóng đèn. Đặt nó trên đường vòng bên cạnh đèn nhé."',
    'CAN_CONGTAC': '"Mạch nối kín rồi, nhưng chưa có công tắc nên không bật tắt được. Thay một đoạn dây bằng công tắc nhé."',
}
