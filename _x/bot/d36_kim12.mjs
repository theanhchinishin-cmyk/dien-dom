// Đợt 36: thử kìm ở màn 12 (bot chơi thử thấy kìm không gỡ được dây thẳng ô 3,1)
import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
await sleep(2000);
await ev(`(() => { const v = window.__g.getVariables(); v.get('LevelHienTai').setNumber(12); v.get('MoKhoa').setNumber(20); window.__g.getSceneStack().replace('Level12', true); return 1 })()`); await sleep(2500);
console.log('TT', await h.V('TrangThaiGame'), 'kìm', JSON.stringify(await h.tam('NutKim')), 'ô 3,1', JSON.stringify((await h.bang()).filter(m => m.c === 3 && m.h === 1)));
console.log('vật ở ô 3,1:', await ev(`JSON.stringify(${SC}.getAdhocListOfAllInstances().filter(o => o.isVisible() && o.getAABB && (() => { const a = o.getAABB(); return a.min[0] <= 376 && a.max[0] >= 376 && a.min[1] <= 204 && a.max[1] >= 204 })()).map(o => [o.getName(), o.getZOrder(), o.getLayer()]))`));
await h.bam('NutKiemTra'); await sleep(1200); console.log('KIỂM TRA', await h.V('KetQua'), await h.V('DangKiemTra'), await h.V('HienKetQua'), await h.V('TrangThaiGame'));
for (const cho of [0, 1500, 3000, 5000]) { await sleep(cho); await h.keo(await h.tam('NutKim'), h.o(3, 1)); await sleep(500); const con = (await h.bang()).some(m => m.c === 3 && m.h === 1); console.log(`kìm sau KIỂM TRA + ${cho} ms: ${con ? 'KHÔNG gỡ được' : 'gỡ được'}`, 'TT', await h.V('TrangThaiGame'), 'HienKetQua', await h.V('HienKetQua'), 'thoại', await h.thoai()); if (!con) break; }
console.log('sau kìm lần 1:', JSON.stringify((await h.bang()).filter(m => m.c === 3 && m.h === 1)), 'thoại', await h.thoai());
await h.shot('kim12_1');
await h.keo(await h.tam('NutKim'), h.o(3, 1)); await sleep(800);
console.log('sau kìm lần 2:', JSON.stringify((await h.bang()).filter(m => m.c === 3 && m.h === 1)), 'thoại', await h.thoai());
// so: kìm gỡ dây ở màn 4
h.dong(); process.exit(0);
