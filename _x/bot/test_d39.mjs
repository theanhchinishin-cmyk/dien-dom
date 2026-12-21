// Đợt 39 (21/12): bỏ luật "phải dùng hết đồ trong khay". Thử: tiêu đề khay 20 màn ("Khay" / "Băng chuyền"); màn 4, 6, 17, 20
// lắp vòng ngắn hơn đáp án, đồ thừa để lại khay (hoặc đặt bừa trên bảng ở màn 6) vẫn thắng. node _x/bot/test_d39.mjs <build> <thư mục ra>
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
const kiemTra = async () => { await h.bam('NutKiemTra'); await sleep(300); const kq = await h.V('KetQua'), sc = await ev(`${SC}.getName()`); await sleep(1200); return [kq, await choThoai(), await TT(), sc, await ev(`${SC}.getName()`)]; };
const VONG = {"4": {"dich": [[2, 2, "day_goc", 0], [2, 3, "day_goc", 3], [3, 2, "pin", 1], [4, 2, "day_goc", 1]], "sua_ngoai": []}, "6": {"dich": [[2, 0, "day_goc", 0], [2, 1, "day_goc", 3], [3, 0, "congtac", 0], [4, 0, "pin", 1], [4, 1, "day_thang", 0], [5, 0, "day_goc", 1], [5, 1, "day_goc", 2]], "sua_ngoai": []}, "17": {"dich": [[0, 1, "day_thang", 1], [0, 3, "diot", 2], [0, 4, "day_goc", 3], [1, 4, "led", 1], [2, 0, "day_goc", 1], [2, 1, "day_goc", 3], [2, 4, "day_goc", 2], [3, 3, "day_thang", 0], [4, 3, "day_thang", 0], [5, 0, "day_goc", 0], [5, 1, "day_goc", 2], [5, 2, "day_goc", 0], [5, 3, "day_goc", 2], [6, 2, "day_thang", 0], [7, 0, "day_goc", 1], [7, 2, "day_goc", 2]], "sua_ngoai": [[7, 3]]}, "20": {"dich": [[0, 1, "day_goc", 0], [0, 2, "day_thang", 1], [0, 3, "day_goc", 3], [1, 0, "day_goc", 0], [1, 1, "day_goc", 2], [1, 3, "day_thang", 0], [2, 3, "day_thang", 0], [3, 0, "day_goc", 1], [3, 1, "day_goc", 3], [3, 3, "day_thang", 0], [4, 3, "day_goc", 1], [4, 4, "day_goc", 3], [5, 0, "day_goc", 0], [5, 1, "day_goc", 2], [5, 2, "day_goc", 0], [5, 3, "day_goc", 3], [6, 0, "day_thang", 0], [6, 3, "day_goc", 1], [7, 0, "day_goc", 1], [7, 2, "day_goc", 2]], "sua_ngoai": []}};
const dichMan = n => VONG[n].dich;

await ev(`localStorage.setItem('GDJS_DienDom', JSON.stringify({ MoKhoa: { value: 20 }, DaXemTruyen: { value: 1 } }))`);
await ev(`location.reload()`); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500);

console.log('== 1. Tiêu đề khay 20 màn');
const sai = [];
for (let n = 1; n <= (process.env.CHI ? 0 : 20); n++) {
  await vaoMan(n); const t = (await h.txt('TxtTieuDeKhay')).replace(/\s/g, ' '); const muon = [5, 10, 15].includes(n) ? 'Băng chuyền' : 'Khay';
  if (t !== muon) sai.push(n + ': ' + JSON.stringify(t));
  if (n === 1 || n === 5) { await h.mv(5, 5); await h.shot('tieude_L' + n); }
}
ok('màn thường "Khay", màn 5, 10, 15 "Băng chuyền", không thêm chữ nào', sai.length === 0, sai.join(' | '));

for (const n of (process.env.CHI ? process.env.CHI.split(',').map(Number) : [4, 6, 17, 20])) {
  console.log('== 2. Màn ' + n + ': vòng ngắn hơn đáp án, đồ thừa để lại khay');
  await vaoMan(n);
  for (const [c, r_] of VONG[n].sua_ngoai) { await h.keo(await h.tam('NutKim'), h.o(c, r_)); await xemThe(); }
  let loi = await lap(dichMan(n), false); if (loi.length) loi = await lap(dichMan(n), false);   // lượt 2: món sửa gỡ về khay ở lượt 1 mới lắp được
  const soBang = (await h.bang()).length, khay = (await h.khay()).map(k => k.lk);
  await h.mv(5, 5); await h.shot('thua_L' + n);
  const kq = await kiemTra();
  ok('màn ' + n + ' thắng dù khay còn đồ', loi.length === 0 && kq[0] === 'OK' && kq[2] !== 'choi', JSON.stringify(kq) + ' | trên bảng ' + soBang + ' món | khay: ' + khay.join(',') + ' | ' + loi.join(';'));
}

if (!process.env.CHI) {
console.log('== 3. Màn 6: vòng ngắn, 2 dây cong thừa đặt bừa lên bảng ngoài vòng mạch');
await vaoMan(6);
{
  const loi = await lap(dichMan(6), false);
  const [c0, h0, w, hh] = khungMan(6); const ban = new Set((await h.bang()).map(m => m.c + ',' + m.h)); const trong = [];
  for (let r_ = h0; r_ < h0 + hh; r_++) for (let c = c0; c < c0 + w; c++) if (!ban.has(c + ',' + r_)) trong.push([c, r_]);
  let dat = 0;
  for (const [c, r_] of trong) { if (dat >= 2) break; const p = await khayCo('day_goc', false); if (!p) break; await h.keo(p, h.o(c, r_)); await xemThe(); if ((await vatO(c, r_))?.l === 'day_goc') dat++; }
  await h.mv(5, 5); await h.shot('thua_L6_datbua');
  const kq = await kiemTra();
  ok('màn 6 thắng dù 2 dây cong thừa nằm ngoài vòng mạch', loi.length === 0 && dat === 2 && kq[0] === 'OK', JSON.stringify(kq) + ' | đặt ' + dat + ' dây vào ' + JSON.stringify(trong.slice(0, 4)) + ' | ' + loi.join(';'));
}

}
console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
