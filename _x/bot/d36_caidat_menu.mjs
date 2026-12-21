// Đợt 36: thử nút CÀI ĐẶT ở Menu (bot chơi thử thấy bấm vào không mở bảng). node _x/bot/d36_caidat_menu.mjs <build> <thư mục ra>
import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
await sleep(2500);
console.log('hộp', await ev(`(() => { const o = ${SC}.getObjects('NutCaiDat')[0]; const a = o.getAABB(); return JSON.stringify({x: o.getX(), y: o.getY(), w: o.getWidth(), h: o.getHeight(), aabb: [a.min, a.max], cx: o.getCenterXInScene(), cy: o.getCenterYInScene(), anim: o.getAnimationName(), cam: [o.getRuntimeScene().getLayer(o.getLayer()).getCameraX(), o.getLayer()]}) })()`));
h.tam = async n => ev('(() => { const o = ' + SC + '.getObjects("' + n + '").find(o => o.isVisible()); if (!o) return null; const a = o.getAABB(); return [Math.round((a.min[0] + a.max[0]) / 2), Math.round((a.min[1] + a.max[1]) / 2)] })()');
console.log('scene', await h.tenScene(), 'NutCaiDat', JSON.stringify(await h.tam('NutCaiDat')), 'số', await h.dem2('NutCaiDat'), 'hiện', await h.dem('NutCaiDat'));
for (const cho of [0, 1500, 3000]) {
  await sleep(cho);
  await h.bam('NutCaiDat'); await sleep(1000);
  console.log(`sau ${cho} ms bấm: CDMo=`, await h.GV('CDMo'), 'NutCDXong hiện', await h.dem('NutCDXong'), 'CDBang hiện', await h.dem('CDBang'), 'chữ', JSON.stringify(await h.moiChu()));
  await h.shot('caidat_menu_' + cho);
  if (await h.dem('NutCDXong')) { await h.bam('NutCDXong'); await sleep(800); }
}
console.log('ERRORS', JSON.stringify(h.errors.filter(e => !/texture for resource ""|creating the session/.test(e)).slice(0, 5)));
h.dong(); process.exit(0);
