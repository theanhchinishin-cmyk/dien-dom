# Hình nhóm cần vẽ cho bộ 15 màn mới (đợt 10)

Game đang dùng **ô tạm** (khung nét đứt đỏ có chữ) cho những hình dưới đây. Vẽ xong, lưu **đúng tên file, đúng cỡ** rồi chép đè vào thư mục ghi bên cạnh. Game tự dùng hình mới, không cần sửa code.

## Phải có (đang là ô tạm)

Điốt thật và nhà sáng / tối: **đã nhận** (Drive 10/11), đang dùng trong game. Còn thiếu:

| File | Cỡ (px) | Vẽ gì |
|---|---|---|
| `assets/o_tam/diot_kh_1.png` … `diot_kh_3.png`, `diot_kh_0.png` | 96×96 | Kí hiệu điốt (tam giác chạm vạch, mũi tam giác chỉ chiều dòng điện), 4 hướng giống điốt thật (`_0` điện vào từ trên, `_1` vào từ phải, `_2` vào từ dưới, `_3` vào từ trái). Ví dụ `_1`: dòng điện đi vào từ phải nên tam giác chỉ sang TRÁI. |
| `assets/o_tam/icon_diot_kh.png` | 80×80 | Kí hiệu điốt cho ô khay đồ (từ màn 15). |
| `assets/o_tam/the_diot.png` | 600×350 | Thẻ "Điốt trên bản vẽ": hình thật → kí hiệu, một dòng chú thích (giống các thẻ kí hiệu khác). |

## Nên vẽ lại (hình cũ Claude vẽ, chưa khớp bộ màn mới)

| File | Vấn đề |
|---|---|
| `assets/kyhieu/the_nguon.png` | Thẻ "Nguồn điện trên bản vẽ" còn vẽ **hộp 3 pin**; bộ màn mới chỉ dùng **1 viên pin**. |
| `assets/manh/nguon_kh_*.png`, `den_kh_*.png`, `congtac_kh_*_bat/tat.png` | Kí hiệu nguồn / đèn / công tắc trên bảng (vẫn là hình AI cũ, đang dùng tạm theo ý nhóm). |
| `assets/kyhieu/the_den.png`, `the_congtac.png` | Thẻ kí hiệu đèn, công tắc (hình AI cũ). |
| `assets/icon/nguon_kh.png`, `den_kh.png`, `congtac_kh.png` | Ô khay đồ khi đã mở kí hiệu (hình AI cũ). |

## Đã lấy từ hình của nhóm (không phải vẽ)

- Ngôi nhà trên Bản đồ làng (sáng / tối) và điốt thật: file nhóm gửi trên Drive 10/11, chép vào `assets/nhom_1111/` (điốt chỉ thu nhỏ và lật cho đủ 4 hướng).
- Nút KIỂM TRA / GỢI Ý / LÀM LẠI / CHỌN MÀN / VỀ MENU, sao, ổ khóa: thu nhỏ từ file gốc của nhóm (`assets/nut/d10_*.png`).
- Đường nét đứt trên bản đồ: game kẻ bằng code theo đúng đường trong mockup.
