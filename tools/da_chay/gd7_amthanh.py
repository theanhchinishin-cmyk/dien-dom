# Tạo âm thanh hiệu ứng ngắn (WAV 44.1 kHz) cho game, để người chơi nghe là biết đúng/sai mà không cần đọc chữ.
# Âm tự tổng hợp bằng code (không bản quyền). Nhóm có âm thanh riêng thì ghi đè đúng tên file trong assets/amthanh/.
import math, struct, wave, random

SR = 44100


def song(tan_so, dai, am=0.5, kieu='sin', tat=0.02, len_=0.005, truot=None):
    n = int(SR * dai); out = []
    for i in range(n):
        t = i / SR
        f = tan_so if truot is None else tan_so + (truot - tan_so) * t / dai
        ph = 2 * math.pi * f * t
        v = math.sin(ph) if kieu == 'sin' else (1 if math.sin(ph) > 0 else -1) * 0.6 if kieu == 'vuong' else (2 * (t * f % 1) - 1) * 0.6
        bao = min(1, t / len_) * min(1, (dai - t) / tat)
        out.append(v * am * max(0, bao))
    return out


def noi(*ds): return [x for d in ds for x in d]


def tron(*ds):
    n = max(len(d) for d in ds); return [sum(d[i] for d in ds if i < len(d)) for i in range(n)]


def im(dai): return [0.0] * int(SR * dai)


def ghi(ten, mau):
    m = max(1e-6, max(abs(x) for x in mau)); k = 0.85 / m if m > 0.85 else 1
    with wave.open('assets/amthanh/' + ten + '.wav', 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(x * k * 32767)) for x in mau))
    print(ten)


# Đặt vật xuống ô: tiếng "tách" gỗ ngắn
ghi('dat', noi(song(520, 0.05, 0.6, tat=0.04), song(300, 0.04, 0.4, tat=0.03)))
# Nhấc vật / chạm khay: "bíp" nhỏ
ghi('nhac', song(880, 0.06, 0.35, tat=0.05))
# Xoay: "vút" lên
ghi('xoay', song(500, 0.09, 0.4, truot=900, tat=0.06))
# Công tắc: "cạch"
ghi('congtac', noi(song(1200, 0.02, 0.5, kieu='vuong', tat=0.015), im(0.02), song(800, 0.03, 0.4, kieu='vuong', tat=0.02)))
# Gỡ bằng kìm: "cắc" + trượt xuống
ghi('go', noi(song(900, 0.03, 0.5, kieu='vuong', tat=0.02), song(700, 0.12, 0.35, truot=300, tat=0.08)))
# Đúng: hai nốt đi lên (Đô - Sol)
ghi('dung', noi(song(523, 0.12, 0.5, tat=0.06), song(784, 0.25, 0.5, tat=0.18)))
# Sai: hai nốt trầm đi xuống
ghi('sai', noi(song(330, 0.14, 0.45, kieu='rang', tat=0.05), song(247, 0.26, 0.45, kieu='rang', tat=0.15)))
# Thắng: hợp âm rải Đô - Mi - Sol - Đô
ghi('thang', noi(song(523, 0.1, 0.45), song(659, 0.1, 0.45), song(784, 0.1, 0.45), tron(song(1047, 0.45, 0.45, tat=0.35), song(784, 0.45, 0.25, tat=0.35))))
# Bấm nút: "tíc"
ghi('nut', song(660, 0.04, 0.3, tat=0.03))
