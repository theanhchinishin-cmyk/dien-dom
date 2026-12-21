// Đợt 36: lấy dữ liệu 20 màn (bảng lúc đầu, khay, lời giải của phím F2) để bot chơi tay ở d36_choi.mjs. node _x/bot/d36_dulieu.mjs <build> <thư mục ra>
import fs from 'node:fs'; import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
const vao = async n => { await ev(`(() => { const v = window.__g.getVariables(); v.get('CheDoTest').setNumber(0); v.get('LevelHienTai').setNumber(${n}); v.get('MoKhoa').setNumber(20); window.__g.getSceneStack().replace('Level${n}', true); return 1 })()`); await sleep(1800); };
const kq = {};
for (let n = 1; n <= 20; n++) {
  await vao(n);
  for (let i = 0; i < 4 && (await h.V('TrangThaiGame')) === 'xemthe'; i++) { await h.bam('NutDaHieu'); await sleep(600); }
  const dau = await h.bang(), khay = await h.khay();
  await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await h.key('F2'); await sleep(500);
  const giai = await h.bang();
  await h.bam('NutKiemTra'); await sleep(1500);
  kq[n] = { dau, khay, giai, ketqua: await h.V('KetQua'), trangthai: await h.V('TrangThaiGame'), xoay: await h.V('KhongXoay'), bang: await h.V('BangChuyen') };
  console.log(n, kq[n].ketqua, kq[n].trangthai, 'đầu', dau.length, 'giải', giai.length, 'khay', khay.map(k => k.lk + ':' + k.lv + ':' + k.hu).join(' '));
}
fs.writeFileSync(OUT + '/dulieu.json', JSON.stringify(kq, null, 1));
console.log('ERRORS', JSON.stringify(h.errors.slice(0, 10)));
h.dong(); process.exit(0);
