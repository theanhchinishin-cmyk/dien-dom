// Đợt 36: thử CÀI ĐẶT trong màn: game dừng (đồng hồ đứng), kéo thanh nhạc, XONG thì chơi tiếp
import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
await sleep(2000);
await ev(`(() => { const v = window.__g.getVariables(); v.get('LevelHienTai').setNumber(9); v.get('MoKhoa').setNumber(20); window.__g.getSceneStack().replace('Level9', true); return 1 })()`); await sleep(2500);
for (let i = 0; i < 4 && (await h.V('TrangThaiGame')) === 'xemthe'; i++) { await h.bam('NutDaHieu'); await sleep(700); }
await sleep(1500);
const tg = () => h.V('ThoiGianChoi');
console.log('trước', await h.V('TrangThaiGame'), 'thời gian', await tg());
await h.bam('NutCaiDat'); await sleep(800);
const t1 = await tg(); await sleep(3000); const t2 = await tg();
console.log('mở Cài đặt:', await h.V('TrangThaiGame'), 'thời gian', t1, '->', t2, '(đứng yên?)', 'chữ', JSON.stringify((await h.moiChu()).filter(x => /^CD/.test(x[0]))));
await h.shot('caidat_trong_man');
// thử kéo một thứ trên bảng khi đang mở Cài đặt
const truoc = (await h.bang()).length; const k = (await h.khay())[0]; if (k) await h.keo([k.x, k.y], h.o(0, 0));
console.log('kéo đồ khi đang Cài đặt: số món', truoc, '->', (await h.bang()).length);
await h.bam('NutCDXong'); await sleep(800);
const t3 = await tg(); await sleep(2000);
console.log('XONG:', await h.V('TrangThaiGame'), 'thời gian', t3, '->', await tg(), 'Cài đặt còn hiện', await h.dem('CDBang'));
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session|Audio manager/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
