// Đợt 38 (20/12): thử Gợi ý kiểu "Đóm đi theo dòng điện": bấm lần đầu báo mất sao, lần hai hiện câu + ô viền vàng; mạch đúng thì không mất sao.
// node _x/bot/test_d38.mjs <build> <thư mục ra>
import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
let soSai = 0;
const ok = (ten, dk, them = '') => { console.log((dk ? 'ĐẠT  ' : 'SAI  ') + ten + (them !== '' ? '  | ' + them : '')); if (!dk) soSai++; };
const TT = () => h.V('TrangThaiGame');
const KHUNG = { 3: [2, 1, 3, 3], 5: [1, 0, 5, 4] };   // cột đầu, hàng đầu, rộng, cao
const khungMan = n => n <= 5 ? KHUNG[3] : n <= 12 ? KHUNG[5] : n <= 15 ? [1, 0, 5, 5] : [0, 0, 8, 5];
const xemThe = async () => { for (let i = 0; i < 4 && (await TT()) === 'xemthe'; i++) { await sleep(700); await h.bam('NutDaHieu'); await sleep(900); } };
const choThoai = async () => { for (let i = 0; i < 30; i++) { const a = await h.txt('TxtGo'), b = await h.thoai(); if (!a || a === b) return b; await sleep(200); } return h.thoai(); };
const vaoMan = async n => {
  await ev(`window.__g.getSceneStack().replace('Level${n}', true)`); await h.choScene('Level' + n); await sleep(3500); await xemThe(); await sleep(500); await xemThe();
};
const vatO = async (c, r) => (await h.bang()).find(m => m.c === c && m.h === r);
const khayCo = async (lk, bang) => { for (let i = 0; i < (bang ? 300 : 10); i++) { const k = (await h.khay()).filter(k => k.lk === lk && (!bang || (k.y > 140 && k.y < 560))); if (k.length) return [k[0].x, k[0].y]; await sleep(200); } return null; };
// lắp theo danh sách đích [[cột, hàng, loại, hướng]] (các ô khác giữ nguyên); công tắc bật hết
const lap = async (dich, bang) => {
  const loi = [];
  for (const [c, r, l, hu] of dich) {
    let m = await vatO(c, r);
    if (m && !m.cd && m.l !== l) { await h.keo(await h.tam('NutKim'), h.o(c, r)); await xemThe(); m = await vatO(c, r); }
    if (!m) { const p = await khayCo(l, bang); if (!p) { loi.push('không thấy ' + l); continue; } await h.keo(p, h.o(c, r)); await xemThe(); m = await vatO(c, r); }
    for (let i = 0; i < 4 && m && m.hu !== hu && !m.cd; i++) { const o = h.o(c, r); await h.click(o[0], o[1], 'right'); await xemThe(); m = await vatO(c, r); }
    if (!m || m.l !== l || m.hu !== hu) loi.push(`ô ${c},${r} ${JSON.stringify(m)} cần ${l} ${hu}`);
  }
  for (const m of (await h.bang()).filter(m => m.l === 'congtac' && !m.bat)) { const o = h.o(m.c, m.h); await h.click(o[0], o[1]); await xemThe(); }
  return loi;
};
const kiemTraX = async () => { await h.bam('NutKiemTra'); await sleep(1500); return [await h.V('KetQua'), await choThoai()]; };


const kiemTra = async () => { await h.bam('NutKiemTra'); await sleep(1500); return [await h.V('KetQua'), await choThoai()]; };
const lai = () => ev(`(() => { const s = ${SC}.getVariables(); s.get('SoGoiYDaDung').setNumber(0); s.get('ChoGoiY').setNumber(0); window.__g.getVariables().get('GoiYTichLuy').setNumber(0); return 1 })()`);
const vien = () => ev(`${SC}.getObjects('VienGoiY').map(o => [Math.round((o.getX() - 40) / 96), Math.round((o.getY() - 60) / 96)])`);
const goiY = async (ten) => { await lai(); await h.bam('NutGoiY'); await sleep(600); const a = await choThoai(); const b1 = await h.V('SoGoiYDaDung');
  await h.bam('NutGoiY'); await sleep(600); const b = await choThoai(); const r = { hoi: a, cau: b.replace(/\s/g, ' '), o: [+(await h.V('GoiYCot')), +(await h.V('GoiYHang'))], vien: await vien(), dung: await h.V('SoGoiYDaDung'), dungSau1: b1, tt: await TT() };
  await h.mv(5, 5); await h.shot('goiy_' + ten); return r; };
const dapAn = n => ev(`(() => { const d = window.__g.getVariables().get('DuLieuLevel').getChild('L${n}').getChild('DapAn'); const r = []; for (let i = 0; i < d.getChildrenCount(); i++) { const x = d.getChild(String(i)); r.push([x.getChild('Cot').getAsNumber(), x.getChild('Hang').getAsNumber(), x.getChild('Loai').getAsString(), x.getChild('Huong').getAsNumber()]); } return r; })()`);

await ev(`localStorage.setItem('GDJS_DienDom', JSON.stringify({ MoKhoa: { value: 20 }, DaXemTruyen: { value: 1 } }))`);
await ev(`location.reload()`); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500);
const HOI = 'Xem gợi ý sẽ mất 1 sao, cậu bấm lần nữa để xem nhé';

console.log('== 1. Màn 1 mới vào: ô (3,1) còn trống');
await vaoMan(1);
let r = await goiY('L1_trong');
ok('bấm lần 1: Đóm báo mất 1 sao, chưa tính là dùng', r.hoi.replace(/\s/g, ' ') === HOI && r.dungSau1 === '0', r.hoi + ' | ' + r.dungSau1);
ok('bấm lần 2: câu "hết đường", ô (3,1) viền vàng', r.cau === 'Gợi ý: dòng điện chạy tới ô này thì hết đường, cậu lắp tiếp vào ô này nhé' && r.vien.length === 1 && r.vien[0][0] === 3 && r.vien[0][1] === 1, JSON.stringify(r));
ok('đã tính 1 gợi ý, màn vẫn đang chơi', r.dung === '1' && r.tt === 'choi', r.dung + ' ' + r.tt);

console.log('== 3. Màn 1 mạch đúng: không mất sao');
await lap([[3, 1, 'day_thang', 0]], false); await lai(); await h.bam('NutGoiY'); await sleep(700); let t = (await choThoai()).replace(/\s/g, ' ');
ok('Đóm nói "Mạch ổn rồi", không tính gợi ý, chưa thắng', t === 'Mạch ổn rồi, cậu bấm KIỂM TRA đi' && (await h.V('SoGoiYDaDung')) === '0' && (await TT()) === 'choi', t + ' | ' + await TT());
let kq = await kiemTra(); ok('bấm KIỂM TRA thì thắng như thường', kq[0] === 'OK', JSON.stringify(kq));

console.log('== 4. Màn 10 lắp dây thay một điốt');
await vaoMan(10);
const D10 = [[2, 0, 'day_thang', 0], [2, 2, 'day_goc', 1], [3, 2, 'day_goc', 3], [4, 2, 'diot', 3], [2, 3, 'day_goc', 3], [3, 3, 'congtac', 0]];
let loi = await lap(D10, true); r = await goiY('L10_thieu');
ok('câu thiếu điốt', loi.length === 0 && r.cau === 'Gợi ý: màn này cần 2 điốt trên vòng mạch, mới có 1, cậu thay một đoạn dây bằng điốt nhé' && r.vien.length === 0, JSON.stringify(r) + loi.join(';'));

console.log('== 5. Màn 9: điốt ngược, công tắc tắt');
await vaoMan(9);
const D9 = (await dapAn(9)); const vatSan = await h.bang();
const D9lap = D9.filter(([c, r_]) => !vatSan.some(m => m.c === c && m.h === r_ && m.cd));
const di = D9.find(x => x[2] === 'diot');
loi = await lap(D9lap.map(x => x[2] === 'diot' ? [x[0], x[1], 'diot', (x[3] + 2) % 4] : x), false);
for (const m of (await h.bang()).filter(m => m.l === 'congtac' && !m.bat)) { const p = h.o(m.c, m.h); await h.click(p[0], p[1]); await xemThe(); }
r = await goiY('L9_diot_nguoc');
ok('điốt ngược: câu xoay điốt, ô điốt', r.cau === 'Gợi ý: dòng điện đi vào điốt này ngược chiều nên bị chặn, cậu xoay điốt lại nhé' && r.o.join() === di[0] + ',' + di[1], JSON.stringify(r) + loi.join(';') + ' điốt ' + di);
loi = await lap([di], false);
const ct = (await h.bang()).find(m => m.l === 'congtac'); { const p = h.o(ct.c, ct.h); await h.click(p[0], p[1]); await xemThe(); }
r = await goiY('L9_cong_tac');
ok('công tắc tắt: câu bật công tắc, ô công tắc', /^Gợi ý: công tắc này đang (tắt|mở) nên chặn dòng điện, cậu chạm vào để (bật|đóng) nhé$/.test(r.cau) && r.o.join() === ct.c + ',' + ct.h, JSON.stringify(r) + ' ' + JSON.stringify(ct));

console.log('== 6. Màn 9: một dây cong xoay sai');
loi = await lap([[ct.c, ct.h, 'congtac', ct.hu]], true);
const goc = D9lap.find(x => x[2] === 'day_goc'); loi = await lap([[goc[0], goc[1], 'day_goc', (goc[3] + 1) % 4]], false);
r = await goiY('L9_goc_sai');
ok('dây cong sai hướng: Đóm chỉ một món chưa nối / dẫn ra ô cấm, bảo xoay', /^Gợi ý: món ở ô này (chưa nối với dây đi tới|chưa nối vào món gắn sẵn bên cạnh|dẫn dòng điện vào ô cấm|dẫn dòng điện ra ngoài bảng), cậu xoay nó lại nhé$/.test(r.cau) && r.vien.length === 1, JSON.stringify(r) + ' dây cong ' + goc + loi.join(';'));

console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
