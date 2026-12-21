// Đợt 37 (20/12): thử ô cấm ngoài khung mạch, mã THIEU (lắp dây thay điốt), màn 12 đặt pin chỗ khác vẫn thắng.
// node _x/bot/test_d37.mjs <build> <thư mục ra>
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
const kiemTra = async () => { await h.bam('NutKiemTra'); await sleep(1500); return [await h.V('KetQua'), await choThoai()]; };

await ev(`localStorage.setItem('GDJS_DienDom', JSON.stringify({ MoKhoa: { value: 20 }, DaXemTruyen: { value: 1 } }))`);
await ev(`location.reload()`); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500);

// 1. Ô cấm ngoài khung, màn 1-20
const CHI = process.env.CHI || '123';
if (CHI.includes('1')) console.log('== 1. Ô cấm ngoài khung mạch');
for (let n = 1; n <= (CHI.includes('1') ? 20 : 0); n++) {
  await vaoMan(n);
  const [c0, r0, w, ht] = khungMan(n), bang = await h.bang();
  const ngoai = []; for (let c = 0; c < 8; c++) for (let r = 0; r < 5; r++) if (!(c >= c0 && c < c0 + w && r >= r0 && r < r0 + ht)) ngoai.push([c, r]);
  const thieu = ngoai.filter(([c, r]) => !bang.some(m => m.c === c && m.h === r && m.l === 'o_khoa'));
  const hien = await ev(`${SC}.getObjects('LinhKien').filter(o => o.getVariables().get('Loai').getAsString() === 'o_khoa' && o.isVisible()).length`);
  ok(`L${n} mọi ô ngoài khung ${w}×${ht} là ô cấm (${ngoai.length} ô)`, thieu.length === 0, `thiếu ${JSON.stringify(thieu)}, đang hiện ${hien} ô cấm`);
  if ([1, 6, 13].includes(n)) {
    await h.mv(5, 5); await h.shot(`L${n}_khung`);
    const k = (await h.khay())[0];
    if (k) { const truoc = bang.length; await h.keo([k.x, k.y], h.o(0, 0)); await sleep(500); const m = await vatO(0, 0);
      ok(`L${n} kéo ${k.lk} thả vào ô ngoài khung (0,0): không lắp được`, m && m.l === 'o_khoa' && (await h.bang()).length === truoc, `${JSON.stringify(m)} | Đóm: ${await choThoai()}`); }
  }
}

// 2. Màn 10: lắp dây thay một điốt
console.log('== 2. Màn 10 lắp dây thay một điốt');
await vaoMan(10);
const D10 = [[2, 0, 'day_thang', 0], [2, 2, 'day_goc', 1], [3, 2, 'day_goc', 3], [4, 2, 'diot', 3], [2, 3, 'day_goc', 3], [3, 3, 'congtac', 0]];
let loi = await lap(D10, true); ok('L10 lắp được mạch 1 điốt', loi.length === 0, loi.join('; '));
await h.mv(5, 5); await h.shot('L10_mot_diot');
let kq = await kiemTra(); await h.shot('L10_thieu');
ok('L10 1 điốt: Đóm báo THIEU, nói cần 2 điốt', kq[0] === 'THIEU' && kq[1].replace(/\s/g, ' ') === 'Màn này cần 2 điốt trên vòng mạch, mới có 1, cậu lắp thêm nhé', JSON.stringify(kq));
ok('L10 chưa thắng', (await TT()) !== 'thang' && (await TT()) !== 'sotay_moi', await TT());
loi = await lap([[2, 0, 'diot', 3]], true); await h.mv(5, 5); await h.shot('L10_hai_diot');
console.log('   bảng L10 sau khi thay:', JSON.stringify((await h.bang()).filter(m => m.l !== 'o_khoa' && m.l !== 'day_goc' && m.l !== 'day_thang')), 'trạng thái', await TT(), 'cảnh', await h.tenScene());
kq = await kiemTra(); await h.shot('L10_hai_diot_kq');
ok('L10 thay dây bằng điốt: thắng', kq[0] === 'OK' || ['thang', 'sotay_moi'].includes(await TT()) || (await h.tenScene()) === 'CotTruyen', JSON.stringify(kq) + ' ' + loi.join('; ') + ' | ' + await TT() + ' ' + await h.tenScene());

// 3. Màn 12: pin đặt chỗ khác (không giống sơ đồ) mà mạch đúng vẫn thắng
console.log('== 3. Màn 12 pin đặt chỗ khác');
await vaoMan(12);
const D12 = [[2, 2, 'day_goc', 1], [3, 0, 'day_goc', 0], [3, 1, 'day_goc', 2], [3, 3, 'diot', 3], [5, 0, 'day_goc', 1], [5, 1, 'pin', 0], [5, 3, 'day_goc', 2]];
loi = await lap(D12, false); await sleep(3000); await xemThe(); loi = loi.concat(await lap(D12, false));
await h.mv(5, 5); await h.shot('L12_pin_cho_khac');
kq = await kiemTra(); await h.shot('L12_kq');
ok('L12 pin ở ô (5,1) thay vì (3,3): mạch đúng nên thắng', kq[0] === 'OK', JSON.stringify(kq) + ' ' + loi.join('; '));

console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
