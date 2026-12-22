# Vẽ sơ đồ cây: "Sự kiện chung các màn" rẽ ra 25 trang event nhỏ -> tai_lieu/SO_DO_SU_KIEN_CHUNG.html và .pdf
# Thứ tự 25 nhánh lấy từ các dòng Link trong Đóm.json. Chạy: python -X utf8 tools/tao_so_do_su_kien_chung.py   (từ thư mục dự án)
import base64, io, json, os, subprocess
from PIL import Image

GOC = 'Sự kiện chung các màn'
d = json.load(open('Đóm.json', encoding='utf8'))
LINK = [e['target'] for e in next(x for x in d['externalEvents'] if x['name'] == GOC)['events'] if e['type'].endswith('Link')]


def anh(f, cao=None):  # ảnh trong game -> nhúng thẳng vào trang, thu nhỏ cho nhẹ
    im = Image.open(f)
    if f.endswith('.jpg'): b = open(f, 'rb').read(); return 'data:image/jpeg;base64,' + base64.b64encode(b).decode()
    im = im.convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); im.thumbnail((cao or 120,) * 2); o = io.BytesIO(); im.save(o, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(o.getvalue()).decode()


A = lambda f: '<img src="%s" alt="">' % anh('assets/' + f)
S = lambda p: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % p
# tên trang: (hình, việc nó làm)
VIEC = {
    'Khởi tạo': (S('<path d="M3 3h18v18H3zM9 3v18M15 3v18M3 9h18M3 15h18"/>'), 'Bày màn chơi ra'),
    'Hình và cạnh nối': (A('manh/day_goc_0.png'), 'Vẽ món đúng hướng, nhớ đầu dây ở đâu'),
    'Khay dụng cụ': (A('icon/pin.png'), 'Ghi số món còn lại trong khay'),
    'Kìm gỡ vật': (A('icon/go.png'), 'Gỡ món trên bảng về khay'),
    'Kéo thả': (A('manh/day_thang_0.png'), 'Kéo món từ khay thả vào ô'),
    'Băng chuyền': (A('nhom_1612/bang_chuyen.png'), 'Khay chạy vòng ở màn 5, 10, 15'),
    'Xoay vật': (S('<path d="M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5"/>'), 'Chuột phải hoặc phím R'),
    'Nút bấm': (A('nut/d10_nut_kiemtra.png'), 'Chờ người chơi bấm nút'),
    'Phím test': ('<b>F2</b>', 'Tự lắp lời giải, chỉ nhóm dùng để thử'),
    'Tắt đèn khi mạch đổi': (A('nhom_1312/den_0.png').replace('<img', '<img style="filter:brightness(.45)"'), 'Sửa mạch là đèn tắt'),
    'Kiểm tra mạch - Bắt đầu': (S('<path d="m7 21-4-4a2 2 0 0 1 0-3L13 4a2 2 0 0 1 3 0l5 5a2 2 0 0 1 0 3l-9 9zM22 21H7M5 11l9 9"/>'), 'Xoá kết quả lần trước'),
    'Kiểm tra mạch - Đi dây chính': (A('manh/pin_0.png'), 'Đi từ cực + của pin, lần theo dây'),
    'Kiểm tra mạch - Kết luận': (S('<path d="m3 12 4 4 6-8M15 9l6 6M21 9l-6 6"/>'), 'Chốt: đúng, hoặc sai vì sao'),
    'Đóm thông báo': (A('nhom_2111/dom_binhthuong_485.png'), 'Đóm nói kết quả, đúng thì bật đèn'),
    'Thắng màn': (A('nhom_1612/sao_nhom_sang.png'), 'Tính sao, hiện bảng thắng'),
    'Hiệu ứng': (A('ui/Vien_loi.png'), 'Nháy ô bị lỗi, lắc món'),
    'Con trỏ chuột': (S('<path d="m5 3 14 8-6 2-3 6z"/>'), 'Nhớ chuột đang giữ hay đã thả'),
    'Nền ô': (A('nhom_1312/o_codinh.png'), 'Lót nền xám dưới món gắn sẵn'),
    'Chuyển động giao diện': (A('nhom_2111/dom_ngac_485.png'), 'Khay trượt vào, Đóm bay lơ lửng'),
    'Biến thành kí hiệu': (A('manh/den_kh_0.png'), 'Hình thật đổi thành kí hiệu'),
    'Thẻ kí hiệu': (A('kyhieu/the_den.png'), 'Thẻ giới thiệu đồ mới'),
    'Sơ đồ': (S('<path d="M8 5H3v14h7M14 19h7V5h-5M8 2v6M12 0v10M12 5h4M8 5h0"/><circle cx="12" cy="19" r="2.5"/>'), 'Mạch mẫu ở màn 12, 13, 14'),
    'Đồng hồ': (S('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), 'Đếm giờ để tính sao'),
    'Cài đặt': (S('<path d="M11 5 6 9H2v6h4l5 4zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>'), 'Chỉnh âm lượng'),
    'Cuối khung hình': (S('<path d="M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3"/>'), 'Dọn dẹp để chạy lượt sau'),
}
NHOM = [('chuanbi', 'Chuẩn bị', 3), ('thaotac', 'Người chơi <br>thao tác', 6), ('kiemtra', 'Kiểm tra <br>mạch', 4), ('baokq', 'Báo <br>kết quả', 2), ('phu', 'Hình ảnh và <br>việc phụ', 10)]
assert list(VIEC) == LINK and sum(n for *_, n in NHOM) == len(LINK), 'Danh sách Link trong game đã đổi, sửa lại VIEC / NHOM'
lop = [m for m, _, n in NHOM for _ in range(n)]

# Khi ... thì nhánh nào chạy: (hình, tiêu đề, câu kết, [(số nhánh, nó làm gì lúc này)])
KHI = [
    ('l1_dau', 'Vừa vào màn', 'vao', [(1, 'Bày bảng mạch và khay'), (2, 'Vẽ từng món đúng hướng'), (3, 'Ghi “dây thẳng ×1”')]),
    ('l6_dau', 'Kéo dây, thả vào ô', 'keo', [(5, 'Đặt dây vào ô'), (10, 'Mạch đổi rồi, tắt đèn'), (2, 'Lượt sau: vẽ lại dây, nhớ hai đầu dây')]),
    ('l1_ho', 'Bấm KIỂM TRA, mạch sai', 'sai', [(8, 'Nhận cú bấm'), (11, 'Xoá kết quả cũ'), (12, 'Lần theo dây, gặp ô trống'), (13, 'Chốt: mạch hở'), (14, 'Đóm nói chỗ sai'), (16, 'Ô đó nháy đỏ')]),
    ('l1_sang', 'Bấm KIỂM TRA, mạch đúng', 'dung', [(8, 'Nhận cú bấm'), (11, 'Xoá kết quả cũ'), (12, 'Lần theo dây, về tới pin'), (13, 'Chốt: đúng'), (14, 'Bật đèn, Đóm khen'), (15, 'Tính sao, hiện bảng thắng')]),
    ('l6_goiy', 'Bấm GỢI Ý', 'goiy', [(8, 'Nhận cú bấm'), (11, 'Xoá kết quả cũ'), (12, 'Lần theo dây tới chỗ bị chặn'), (13, 'Chốt: vướng gì'), (14, 'Đóm chỉ chỗ đó và cách sửa')]),
]

H, G = 46, 15  # cao mỗi nhánh, khoảng hở giữa hai nhóm
cao = len(LINK) * H + (len(NHOM) - 1) * G
cong = lambda w, y0, y1: 'M0 %g C%g %g %g %g %g %g' % (y0, w * .55, y0, w * .45, y1, w, y1)
cay = ''; noi = ''; y = 0; i = 0
for m, t, n in NHOM:
    h = n * H; noi += '<path class="%s" d="%s"/>' % (m, cong(60, cao / 2, y + h / 2)); la = ''
    for k in range(n):
        ten = LINK[i]; i += 1; hinh, viec = VIEC[ten]
        la += '<li data-n="%d"><i>%d</i><span class="hinh">%s</span><span class="chu"><b>%s</b><small>%s</small></span></li>' % (i, i, hinh, ten, viec)
    cay += '<div class="nhom %s"><div class="ten"><b>%s</b></div><svg class="noi" width="54" height="%d">%s</svg><ul>%s</ul></div>' % (m, t, h, ''.join('<path d="%s"/>' % cong(54, h / 2, k * H + H / 2) for k in range(n)), la)
    y += h + G
MUI = '<svg class="mui" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
khi = ''
for f, t, ma, b in KHI:
    khi += '<section class="khi"><figure><img src="%s" class="%s" alt="Ảnh trong game: %s"></figure><div><h3>%s</h3><ol>%s</ol></div></section>' % (anh('tai_lieu/hinh_hieu_code/%s.jpg' % f), ma, t, t, ''.join(
        '<li class="%s">%s<span class="hinh">%s</span><i>%d</i><b>%s</b><small>%s</small></li>' % (lop[n - 1], MUI if k else '', VIEC[LINK[n - 1]][0], n, LINK[n - 1].replace('Kiểm tra mạch - ', ''), v) for k, (n, v) in enumerate(b)))
nut = ''.join('<button type="button" data-khi="%s">%s</button>' % (','.join(str(n) for n, _ in b), t) for _, t, _, b in KHI)

CSS = '''@font-face{font-family:LX;src:url(FONT);font-weight:100 900}
:root{--nen:#fbf7ee;--giay:#fff;--chu:#1f2940;--mo:#5c6478;--dem:#182242;--vang:#f5b82e;--vien:#e5dcc8;--chuanbi:#0f766e;--thaotac:#b45309;--kiemtra:#be123c;--baokq:#3f7d20;--phu:#475569}
*{box-sizing:border-box;margin:0;padding:0}body{font:400 15px/1.4 LX,"Segoe UI",sans-serif;background:var(--nen);color:var(--chu)}
.to{width:1000px;margin:0 auto;padding:30px 34px 22px}h1{font-size:31px;line-height:1.2;font-weight:700;letter-spacing:-.3px}.dan{color:var(--mo);font-size:15.5px;margin:5px 0 20px}
.chuanbi{--m:var(--chuanbi)}.thaotac{--m:var(--thaotac)}.kiemtra{--m:var(--kiemtra)}.baokq{--m:var(--baokq)}.phu{--m:var(--phu)}
svg{display:block}svg path,svg circle{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.cay{display:grid;grid-template-columns:206px 60px 1fr;height:CAOpx}.trai{position:relative}.noi path{stroke:var(--m);stroke-width:3}.cay>.noi path{stroke-width:5}
.man{position:absolute;left:0;right:0;top:calc(50% - 390px);text-align:center}.man ul{list-style:none;position:relative;height:148px}
.man li{position:absolute;left:18px;width:150px;height:96px;border-radius:9px;background:#33406b;border:2px solid var(--nen);overflow:hidden}.man li:nth-child(1){top:0;left:46px}.man li:nth-child(2){top:14px;left:32px}.man li:nth-child(3){top:28px}.man img{width:100%;height:100%;object-fit:cover;object-position:left top}
.man b{display:block;font-size:19px;margin-top:-12px}.man small{color:var(--mo);font-size:14px}.xuong{width:26px;height:92px;margin:8px auto 0;color:var(--dem)}
.goc{position:absolute;left:0;right:0;top:calc(50% - 82px);height:164px;border-radius:16px;background:var(--dem);color:#fff;display:flex;flex-direction:column;justify-content:center;text-align:center;padding:12px}.goc b{font-size:23px;line-height:1.2;color:var(--vang)}.goc small{font-size:14.5px;margin-top:9px;line-height:1.4}
.vong{position:absolute;left:0;right:0;top:calc(50% + 108px);text-align:center}.vong svg{width:78px;height:78px;margin:0 auto 6px;color:var(--vang)}.vong svg path{stroke-width:2.2}.vong b{display:block;font-size:18px}.vong small{font-size:14px;color:var(--mo);display:block;margin-top:3px}
.nhom{display:grid;grid-template-columns:142px 54px 1fr;margin-bottom:GAPpx}.nhom:last-child{margin-bottom:0}.ten{align-self:center;background:var(--m);color:#fff;border-radius:12px;padding:14px 8px;text-align:center;font-size:17.5px;line-height:1.25}.nhom ul{list-style:none}
.nhom li{height:CAO1px;display:flex;align-items:center;gap:10px;transition:opacity .2s}.nhom li>i,.khi i{font-style:normal;font-weight:700;font-variant-numeric:tabular-nums;color:var(--m);font-size:15px;flex:0 0 22px;text-align:right}
.hinh{flex:0 0 38px;height:38px;border-radius:9px;background:#2a3561;color:#fff;display:grid;place-items:center;overflow:hidden}.hinh img{max-width:32px;max-height:32px;display:block}.hinh svg{width:22px;height:22px}.hinh b{font-size:14px}
.chu{min-width:0;line-height:1.22}.chu b{display:block;font-size:16px;font-weight:600}.chu small{font-size:13.5px;color:var(--mo)}
.ghi{font-size:13.5px;color:var(--mo);margin-top:14px}.nut{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px;align-items:center}.nut button{font:600 15px LX;min-height:44px;padding:0 16px;border-radius:10px;border:2px solid var(--dem);background:var(--giay);color:var(--dem);cursor:pointer}.nut button[aria-pressed=true]{background:var(--dem);color:var(--vang)}.nut button:focus-visible{outline:3px solid var(--thaotac);outline-offset:2px}
.loc .nhom li:not(.on){opacity:.16}.loc .on .chu b{font-weight:800}.loc .on .hinh{box-shadow:0 0 0 3px var(--vang)}
.khi{display:grid;grid-template-columns:218px 1fr;gap:24px;background:var(--giay);border:1px solid var(--vien);border-radius:16px;padding:15px 20px;margin-bottom:14px;align-items:center;break-inside:avoid}.khi figure img{width:100%;height:186px;object-fit:cover;object-position:left top;border-radius:10px;display:block}.khi h3{font-size:20px;margin-bottom:11px}
.khi ol{list-style:none;display:grid;grid-template-columns:repeat(6,1fr);gap:10px}.khi li{position:relative;text-align:center;line-height:1.25}.khi .hinh{width:54px;height:54px;margin:0 auto 6px;border:3px solid var(--m);border-radius:13px}.khi .hinh img{max-width:42px;max-height:42px}.khi .hinh svg{width:28px;height:28px}.khi i{display:block;text-align:center}.khi li b{display:block;font-size:14px;font-weight:600}.khi li small{display:block;font-size:13px;color:var(--mo);margin-top:4px}.khi img.keo{object-position:right top}.khi li,.goc small,.vong small,.dan{text-wrap:balance}.mui{position:absolute;left:-15px;top:17px;width:20px;height:20px;color:var(--dem)}
@media print{@page{size:1000px 1414px;margin:0}body{-webkit-print-color-adjust:exact;print-color-adjust:exact}.nut{display:none}.to{height:1413px;overflow:hidden;break-after:page}.to:last-of-type{break-after:auto}}
@media screen and (max-width:1000px){.to{width:auto;padding:20px 16px}h1{font-size:25px}.cay{display:block;height:auto}.cay>.noi,.nhom>.noi,.xuong{display:none}.man,.goc,.vong{position:static}.man ul{width:186px;margin:auto}.goc{height:auto;margin:16px 0;padding:18px}.vong{margin-bottom:18px}.nhom{display:block}.ten{text-align:left;padding:10px 14px}.ten br{display:none}.nhom ul{border-left:4px solid var(--m);margin-left:16px;padding:6px 0}.nhom li{height:auto;min-height:50px}.nhom li:before{content:"";width:16px;height:3px;background:var(--m);flex:none;margin-right:-8px}.khi{grid-template-columns:1fr;gap:14px}.khi figure img{height:auto;max-width:320px}.khi ol{grid-template-columns:repeat(3,1fr);gap:18px 10px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}'''
CSS = CSS.replace('CAO1', str(H)).replace('CAO', str(cao)).replace('GAP', str(G)).replace('FONT', 'data:font/ttf;base64,' + base64.b64encode(open('assets/fonts/Lexend.ttf', 'rb').read()).decode())
man = anh('tai_lieu/hinh_hieu_code/l1_dau.jpg')
HTML = f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Sơ đồ Sự kiện chung các màn</title><style>{CSS}</style></head><body><main>
<div class="to"><h1>Một trang tổng, rẽ ra {len(LINK)} trang nhỏ</h1><p class="dan">Mỗi trang nhỏ là một External Events, lo đúng một việc.</p>
<div class="nut"><span>Bấm để xem nhánh nào chạy:</span>{nut}</div>
<div class="cay"><div class="trai"><div class="man"><ul><li></li><li></li><li><img src="{man}" alt="Màn 1 của game"></li></ul><b>20 màn chơi</b><small>Level1 … Level20</small><svg class="xuong" viewBox="0 0 26 92" aria-hidden="true"><path d="M13 2v84M4 76l9 11 9-11" style="stroke-width:4"/></svg></div>
<div class="goc"><b>{GOC}</b><small>Danh sách gọi tên {len(LINK)} trang nhỏ</small></div>
<div class="vong">{S('<path d="M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5"/>')}<b>Chạy 1 → {len(LINK)}</b><small>xong quay lại 1,<br>khoảng 60 lượt mỗi giây</small></div></div>
<svg class="noi" width="60" height="{cao}">{noi}</svg><div>{cay}</div></div>
<p class="ghi">Trong GDevelop, mỗi nhánh là một dòng Link nằm liền nhau. Năm nhóm màu là chia thêm cho dễ nhìn.</p></div>
<div class="to"><h1>Làm một việc thì nhánh nào chạy?</h1><p class="dan">Số là số nhánh ở trang trước. Đọc từ trái sang phải.</p>{khi}
<p class="ghi">Lượt nào game cũng đi qua đủ {len(LINK)} nhánh. Nhánh nào chưa có việc thì bỏ qua, ở đây chỉ vẽ những nhánh có việc.</p></div></main>
<script>const c=document.querySelector('.cay'),n=[...document.querySelectorAll('.nut button')];n.forEach(b=>{{b.setAttribute('aria-pressed',false);b.onclick=()=>{{const bat=b.getAttribute('aria-pressed')!=='true',ds=b.dataset.khi.split(',');n.forEach(x=>x.setAttribute('aria-pressed',x===b&&bat));c.classList.toggle('loc',bat);c.querySelectorAll('.nhom li').forEach(l=>l.classList.toggle('on',ds.includes(l.dataset.n)))}}}})</script></body></html>'''
F = 'tai_lieu/SO_DO_SU_KIEN_CHUNG'
open(F + '.html', 'w', encoding='utf8').write(HTML)
subprocess.run(['node', 'tools/in_pdf.mjs', F + '.html', F + '.pdf'], check=True, timeout=60)
print('xong', F, len(HTML) // 1024, 'KB')
