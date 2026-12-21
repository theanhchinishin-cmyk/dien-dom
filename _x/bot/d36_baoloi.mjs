// Đợt 36: thử các câu báo lỗi ít gặp: xoay ngược (180°) pin / điốt / LED, tắt công tắc, gỡ một món của khay "phải dùng hết", lắp thêm đèn ngoài mạch.
import fs from 'node:fs'; import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
const DL = JSON.parse(fs.readFileSync(OUT + '/../dulieu.json', 'utf8'));
await sleep(2000);
const vao = async n => { await ev(`(() => { const v = window.__g.getVariables(); v.get('CheDoTest').setNumber(0); v.get('LevelHienTai').setNumber(${n}); v.get('MoKhoa').setNumber(20); window.__g.getSceneStack().replace('Level${n}', true); return 1 })()`); await sleep(3500);
  for (let i = 0; i < 6; i++) { if ((await h.V('TrangThaiGame')) === 'xemthe') { await h.bam('NutDaHieu'); await sleep(700); } else await sleep(300); } };
const giai = async () => { await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await h.key('F2'); await sleep(400); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(0)`); };
const kt = async () => { await h.bam('NutKiemTra'); for (let i = 0; i < 40; i++) { if ((await h.V('DangKiemTra')) === '0' && (await h.V('KetQua')) !== '') break; await sleep(100); } await sleep(400); return [await h.V('KetQua'), await h.thoai()]; };
const ra = {};
const ghi = (k, n, r) => { (ra[r[0] + ' | ' + r[1]] ||= []).push(`L${n} ${k}`); };
for (let n = 1; n <= 20; n++) {
  if ([5, 10, 15].includes(n)) continue;
  await vao(n);
  const mon = (await h.bang()).length ? DL[n].giai.filter(g => !g.cd && ['pin', 'diot', 'led', 'congtac'].includes(g.l)) : [];
  for (const g of mon) {
    await giai(); await sleep(300); const o = h.o(g.c, g.h);
    if (g.l === 'congtac') { await h.click(o[0], o[1]); ghi('tắt công tắc', n, await kt()); }
    else if ((await h.V('KhongXoay')) === '') { await h.click(o[0], o[1], 'right'); await sleep(200); await h.click(o[0], o[1], 'right'); ghi(`xoay ngược ${g.l}`, n, await kt()); }
    if ((await h.V('TrangThaiGame')) !== 'choi') break;
  }
  // gỡ 1 dây của lời giải bằng kìm: màn "phải dùng hết" sẽ ra KHAY_CON? (không: mạch hở trước) -> thay vào đó gỡ 1 món ngoài vòng mạch nếu có
  await giai(); await sleep(300);
  if ((await h.V('TrangThaiGame')) === 'choi') { const r = await kt(); ghi('lời giải', n, r); }
  console.log('xong L' + n);
}
fs.writeFileSync(OUT + '/baoloi.json', JSON.stringify(ra, null, 1));
for (const [k, v] of Object.entries(ra)) console.log(v.length, k, '<=', v.slice(0, 4).join(', '));
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session|Audio manager/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
