// Đợt 36: thử nút XEM TRUYỆN ở Menu
import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
await sleep(2500);
for (const lan of ['chưa xem truyện', 'đã xem truyện']) {
  if (lan === 'đã xem truyện') { await ev(`localStorage.setItem('GDJS_DienDom', JSON.stringify({ MoKhoa: { value: 20 }, DaXemTruyen: { value: 1 } }))`); await ev('location.reload()'); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500); }
  console.log(lan, 'scene', await h.tenScene(), 'nút', await ev(`JSON.stringify(${SC}.getAdhocListOfAllInstances().filter(o => /^Nut/.test(o.getName())).map(o => [o.getName(), o.isVisible(), o.getOpacity ? o.getOpacity() : -1, (() => { const a = o.getAABB(); return [Math.round(a.min[0]), Math.round(a.min[1]), Math.round(a.max[0]), Math.round(a.max[1])] })()]))`));
  console.log('  chữ', JSON.stringify(await h.moiChu()));
  await h.shot('menu_' + (lan === 'đã xem truyện' ? 2 : 1));
  const ok = await h.bam('NutXemTruyen'); await sleep(2000);
  console.log('  bấm XEM TRUYỆN', ok, '->', await h.tenScene());
  if ((await h.tenScene()) === 'CotTruyen') { await sleep(2000); await h.shot('xemtruyen_' + lan.length); await h.bam('NutBoQua'); await h.choScene('Menu'); await sleep(1500); }
}
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
