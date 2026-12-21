// Đợt 19: bộ 15 màn theo Excel nhóm (18/11): 15 màn giải được, hướng dẫn 3x3 chơi thật, màn 1 tự xoay, màn 12 sai sơ đồ, sơ đồ màn 13/14, bảng thắng + nút Sổ tay, Sổ tay chỉ hiện đồ đã nhận, gợi ý 1 câu.
// (2) bật phím test, F2 lắp lời giải, bấm Kiểm tra (màn 7: tắt rồi bật công tắc) -> phải thắng.
// node test_dot10.mjs <thư mục build> <thư mục ảnh>
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const ROOT = process.argv[2]; const OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const CHROME = process.env.USERPROFILE + '/.cache/puppeteer/chrome/win64-148.0.7778.167/chrome-win64/chrome.exe';
const mime = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/, '/index.html')); if (f.endsWith('nhac_nen.mp3')) { s.writeHead(404); s.end(); return; } fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); s.end(); } else { s.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream' }); s.end(d); } }); }).listen(0);
const PORT = 9300 + Math.floor(Math.random() * 90);
const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--window-size=1280,720', '--user-data-dir=' + process.env.TEMP + '/cdp-d10-' + Date.now(), '--autoplay-policy=no-user-gesture-required', `http://127.0.0.1:${srv.address().port}/index.html`]);
const sleep = ms => new Promise(r => setTimeout(r, ms)); let tabs;
for (let i = 0; i < 60; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (tabs.find(t => t.type === 'page')) break; } catch { } await sleep(250); }
const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = {}; const errors = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (pend[d.id]) { pend[d.id](d.result); delete pend[d.id]; } if (d.method === 'Runtime.exceptionThrown') errors.push((d.params.exceptionDetails.exception || {}).description || d.params.exceptionDetails.text); if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') errors.push(d.params.args.map(a => a.value).join(' ')); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async e => { const r = await cmd('Runtime.evaluate', { expression: e, returnByValue: true }); if (!r) return 'ERR noresult'; return r.exceptionDetails ? 'ERR ' + (r.exceptionDetails.exception || {}).description : r.result.value; };
await cmd('Runtime.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false }); await sleep(3000);
for (let i = 0; i < 60; i++) { const ok = await ev(`(() => { if (!window.gdjs || !gdjs.RuntimeScene) return false; const p = gdjs.RuntimeScene.prototype; if (p.__hook) return true; const o = p.renderAndStep; p.renderAndStep = function(...a){ window.__g = this.getGame(); return o.apply(this, a); }; p.__hook = 1; return true; })()`); if (ok === true) break; await sleep(250); }
for (let i = 0; i < 60 && !(await ev('!!window.__g')); i++) await sleep(250);
const key = async k => { const c = { F2: 113, r: 82 }[k]; await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(300); };
const mv = (x, y) => cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none', buttons: 0 });
const click = async (x, y) => { await mv(x, y); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', buttons: 1, clickCount: 1 }); await sleep(110); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', buttons: 0, clickCount: 1 }); await sleep(300); };
const shot = async n => { const r = await cmd('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, n + '.png'), Buffer.from(r.data, 'base64')); };
const SC = `window.__g.getSceneStack().getCurrentScene()`;
const V = n => ev(`(() => { try { return ${SC}.getVariables().get('${n}').getAsString(); } catch { return null } })()`);
const thoai = () => ev(`(() => { const o = ${SC}.getObjects('TxtThoai')[0]; return o ? o.getString() : '' })()`);
const okhay = loai => ev(`(() => { const o = ${SC}.getObjects('OKhay').find(o => o.getVariables().get('LoaiKhay').getAsString() === '${loai}'); return o ? [Math.round(o.getX() + 40), Math.round(o.getY() + 40)] : null })()`);
const tam = o => ev(`(() => { const o = ${SC}.getObjects('${o}')[0]; return o ? [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] : null })()`);
const o = (c, h) => [40 + 96 * c + 48, 60 + 96 * h + 48];
const keo = async (a, b) => { await mv(a[0], a[1]); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: a[0], y: a[1], button: 'left', buttons: 1, clickCount: 1 }); await sleep(120);
  for (let i = 1; i <= 8; i++) { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a[0] + (b[0] - a[0]) * i / 8, y: a[1] + (b[1] - a[1]) * i / 8, button: 'left', buttons: 1 }); await sleep(40); }
  await sleep(100); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: b[0], y: b[1], button: 'left', buttons: 0, clickCount: 1 }); await sleep(450); };
const cham = async p => { await click(p[0], p[1]); await sleep(250); };
const vat = (c, h) => ev(`(() => { const m = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('Cot').getAsNumber() === ${c} && o.getVariables().get('Hang').getAsNumber() === ${h}); return m ? [m.getVariables().get('Loai').getAsString(), m.getVariables().get('Huong').getAsNumber(), m.getVariables().get('LaKiHieu').getAsNumber(), m.getAnimationName()] : null })()`);
const kiemtra = async () => { const p = await tam('NutKiemTra'); await click(p[0], p[1]); await sleep(900); };
const GV = n => ev(`window.__g.getVariables().get('${n}').getAsString()`);
const dem = n => ev(`${SC}.getObjects('${n}').filter(o => o.isVisible()).length`);
const dahieu = async () => { for (let i = 0; i < 4; i++) { if ((await V('TrangThaiGame')) !== 'xemthe') return; const p = await tam('NutDaHieu'); if (p) await click(p[0], p[1]); await sleep(600); } };
const vao = async (ten, lv) => { await ev(`(() => { const v = window.__g.getVariables(); v.get('CheDoTest').setNumber(0); v.get('LevelHienTai').setNumber(${lv}); window.__g.getSceneStack().replace('${ten}', true); return 1 })()`); await sleep(1500); };
const tien = (mo, sao) => ev(`(() => { const g = window.__g; g.getVariables().get('MoKhoa').setNumber(${mo}); const s = ${JSON.stringify(sao)}; for (let i = 0; i <= 20; i++) g.getVariables().get('Sao').getChild('L' + i).setNumber(s[i] || 0); return 1 })()`);
await sleep(1500);


const phai = async p => { await mv(p[0], p[1]); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: p[0], y: p[1], button: 'right', buttons: 2, clickCount: 1 }); await sleep(110); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: p[0], y: p[1], button: 'right', buttons: 0, clickCount: 1 }); await sleep(400); };
const VC = (a, b) => ev(`(() => { try { return ${SC}.getVariables().get('${a}').getChild('${b}').getAsNumber(); } catch { return null } })()`);
const dem2 = n => ev(`${SC}.getObjects('${n}').length`);
const anim = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? o.getAnimationName() : null })()`);
const txt = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? [o.getString(), o.isVisible()] : null })()`);
const mon = (loai, huong) => ev(`(() => { const o = ${SC}.getObjects('OKhay').find(o => o.isVisible() && o.getY() > 120 && o.getY() < 400 && o.getVariables().get('LoaiKhay').getAsString() === '${loai}' && (${huong} < 0 || o.getVariables().get('Huong').getAsNumber() === ${huong})); return o ? [Math.round(o.getX() + 40), Math.round(o.getY() + 40)] : null })()`);
const choMon = async (loai, huong) => { for (let i = 0; i < 240; i++) { const p = await mon(loai, huong); if (p) return p; await sleep(250); } return null; };
const sao = n => GV(`Sao`).then(() => ev(`window.__g.getVariables().get('Sao').getChild('L${n}').getAsNumber()`));
const kt2 = async () => { await kiemtra(); await sleep(700); return [await V('KetQua'), await V('TrangThaiGame'), await thoai()].join(' | '); };
// đợt 33: thắng lần đầu màn 1 thì Đóm cầm sổ tay nhấp nháy (sotay_moi): bot chạm Đóm, Sổ tay mở ra thì quay lại màn; thắng lần đầu màn 5, 10, 15, 20 thì cảnh truyện (CotTruyen) hiện lên: bot bấm BỎ QUA (đoạn cuối game thì quay lại màn).
const tenScene = () => ev(`${SC}.getName()`);
const hetTruyen = () => ev(`(() => { const v = ${SC}.getVariables(); const p = window.__g.getVariables().get('PhanTruyen').getAsString(); return ${SC}.getAdhocListOfAllInstances().every(o => !o.getName().startsWith('Vd_')) })()`);   // đợt 35: hết truyện = không còn video
const thang = async () => { for (let i = 0; i < 30; i++) { const s = await tenScene();
  if (s === 'CotTruyen') { if (await hetTruyen()) await ev(`window.__g.getSceneStack().pop()`); else { const p = await tam('NutBoQua'); await click(p[0], p[1]); } await sleep(700); continue; }
  if (s === 'SoTay') { await ev(`window.__g.getSceneStack().pop()`); await sleep(600); continue; }
  const t = await V('TrangThaiGame'); if (t === 'sotay_moi') { const p = await tam('Dom'); await click(p[0], p[1]); await sleep(700); continue; }
  if (t === 'thang') { await sleep(400); if ((await tenScene()) === 'CotTruyen') continue; break; } await sleep(300); } return V('TrangThaiGame'); };

// 1. Menu -> bản đồ (không còn màn hướng dẫn)
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(2500);
const np = await tam('NutPlay'); await click(np[0], np[1]); await sleep(2000);
console.log('1. Bấm CHƠI ->', await ev(`${SC}.getName()`), '| nút Cài đặt trên bản đồ:', await dem2('NutCaiDat'));

// 2. Màn 1 chơi tay: kéo dây thẳng vào B1, thử chuột phải (không xoay), kìm cất đi
await vao('Level1', 1); await sleep(500);
console.log('2. L1 kìm ở', JSON.stringify(await tam('NutKim')), '| lời đầu:', await thoai());
await keo(await okhay('day_thang'), o(3, 1)); console.log('   L1 thả dây B1:', JSON.stringify(await vat(3, 1)));
await phai(o(4, 1)); console.log('   L1 chuột phải:', await thoai(), '| C1 vẫn', JSON.stringify(await vat(4, 1)));
console.log('   L1 kiểm tra:', await kt2()); console.log('   L1 trạng thái', await thang(), '| sao', await sao(1), '| giây', Math.round(await V('ThoiGianChoi')));

// 3. Màn 2: lắp B1, xoay C1, C2 mỗi cái 1 lần
await vao('Level2', 2); await keo(await okhay('day_thang'), o(3, 1)); await phai(o(4, 1)); await phai(o(4, 2));
console.log('3. L2:', JSON.stringify(await vat(4, 1)), JSON.stringify(await vat(4, 2)), '|', await kt2()); await thang();

// 4. Màn 3: thẻ Kìm, gỡ C1 C2 bằng kìm rồi lắp lại
await vao('Level3', 3); await sleep(1200);
console.log('4. L3 thẻ:', await V('TrangThaiGame'), await anim('TheKiHieu')); await shot('l3_the_kim'); await dahieu();
await keo(await tam('NutKim'), o(4, 1)); await keo(await tam('NutKim'), o(4, 2));
console.log('   L3 sau khi gỡ:', JSON.stringify(await vat(4, 1)), JSON.stringify(await vat(4, 2)), '| khay góc', await VC('SoLuongKhay', 'day_goc'), 'thẳng', await VC('SoLuongKhay', 'day_thang'));
await keo(await okhay('day_goc'), o(4, 1)); await phai(o(4, 1)); await keo(await okhay('day_thang'), o(4, 2)); await phai(o(4, 2));
console.log('   L3:', await kt2()); await thang();
await vao('Level3', 3); await sleep(1200); console.log('   L3 vào lại, thẻ hiện lại không:', await V('TrangThaiGame'));

// 5. Gợi ý màn 4
await vao('Level4', 4); await sleep(300);
let g = await tam('NutGoiY'); await click(g[0], g[1]); await sleep(300); console.log('   bấm 1:', await thoai()); await click(g[0], g[1]); await sleep(300);
console.log('5. L4 gợi ý:', await thoai(), '| ô', await V('GoiYCot'), await V('GoiYHang'), '| khung', await dem2('VienGoiY'), 'bóng', await dem2('BongGoiY'), await anim('BongGoiY'));
await shot('l4_goi_y'); await sleep(2600); console.log('   sau 2,6 giây bóng còn:', await dem2('BongGoiY'));
await click(g[0], g[1]); await sleep(300); console.log('   bấm lần 2:', await thoai());
await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(400); console.log('   L4 giải:', await kt2(), '| sao', (await thang()) && await sao(4), '(mong 2: dùng gợi ý)');

// 6. Màn 5 băng chuyền chạy mãi, không xoay
await vao('Level5', 5); await sleep(800);
const y0 = await ev(`${SC}.getObjects('OKhay').map(o => Math.round(o.getY())).join(',')`); await sleep(1500);
const y1 = await ev(`${SC}.getObjects('OKhay').map(o => Math.round(o.getY())).join(',')`);
console.log('6. L5 số món', await dem2('OKhay'), '| y trước', y0, '| sau 1,5s', y1, '| tiêu đề khay', JSON.stringify(await txt('TxtTieuDeKhay')), '| kìm ở', JSON.stringify(await tam('NutKim')));
await shot('l5_bang_chuyen');
let p = await choMon('day_goc', 0); await keo(p, o(2, 1)); console.log('   L5 lấy ┌ thả A1:', JSON.stringify(await vat(2, 1)), '| số món còn', await dem2('OKhay'));
await phai(o(2, 1)); console.log('   L5 chuột phải:', await thoai());
for (const [l, h, c, r] of [['day_thang', 0, 3, 1], ['day_goc', 1, 4, 1], ['day_thang', 1, 4, 2], ['day_goc', 3, 2, 3], ['day_goc', 2, 4, 3]]) { p = await choMon(l, h); await keo(p, o(c, r)); }
console.log('   L5 lắp đủ:', await kt2(), '|', await thang());

// 7. Màn 10 băng chuyền có số món: lấy rồi gỡ về
await vao('Level10', 10); await sleep(800);
const n0 = await dem2('OKhay'); p = await choMon('day_goc', -1); await keo(p, o(2, 3));
const n1 = await dem2('OKhay'); await keo(await tam('NutKim'), o(2, 3)); await sleep(600);
console.log('7. L10 món trên băng:', n0, '-> lấy 1 ->', n1, '-> gỡ về ->', await dem2('OKhay'), '| SoTrenBang góc', await VC('SoTrenBang', 'day_goc'), 'khay', await VC('SoLuongKhay', 'day_goc'));

// 8. Màn 8 đếm ngược: thanh thời gian ngắn dần, hết giờ thì ngôi sao trên thanh xám lại
const gio = () => ev(`(() => { const s = ${SC}; const t = s.getObjects('ThanhGio')[0], g = s.getObjects('SaoGio')[0]; return { dai: Math.round(t.getWidth()), hien: t.isVisible(), sao: g.getAnimationName(), saoX: Math.round(g.getX()) } })()`);
await vao('Level8', 8); await sleep(600); console.log('8. L8 thanh thời gian:', JSON.stringify(await gio()));
await shot('l8_thanh_gio');
await ev(`${SC}.getVariables().get('ThoiGianChoi').setNumber(36)`); await sleep(500);
console.log('   hết giờ:', JSON.stringify(await gio()), '|', await thoai(), '| HetGio', await V('HetGio'));
await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(400); await kt2(); console.log('   L8 thắng sau giờ:', await thang(), '| sao', await sao(8), '(mong 2: mất ★2)');
await vao('Level1', 1); await sleep(800); console.log('   màn 1 thanh thời gian:', JSON.stringify(await gio()));

// 9. Luật dùng khay: màn 16 coi điốt của khay như chưa lắp
{ await vao('Level16', 16); await sleep(800); await dahieu(); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(500);
  await ev(`(() => { const d = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('Loai').getAsString() === 'diot' && o.getVariables().get('Cot').getAsNumber() === 0); d.getVariables().get('CoSan').setNumber(1); window.__g.getVariables().get('CheDoTest').setNumber(0); return 1 })()`);
  console.log('9. L16 điốt khay chưa dùng:', await kt2()); }

// 10. Thẻ công tắc màn 6
await vao('Level6', 6); await sleep(1200); console.log('10. L6 thẻ:', await V('TrangThaiGame'), await anim('TheKiHieu')); await shot('l6_the_congtac'); await dahieu();

// 11. 20 màn: đề rồi lời giải
for (let n = 1; n <= 20; n++) {
  await vao('Level' + n, n); await sleep(1500); await dahieu(); await mv(5, 5); await sleep(200); if ([1, 2, 3, 5, 10, 15].includes(n)) await shot(`L${n}_de`);
  await ev(`window.__g.getVariables().get('CheDoTest').setNumber(0)`); await kiemtra(); const de = await V('KetQua'); await dahieu();
  await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(400); await kiemtra(); await sleep(400); await dahieu();
  await thang();
  console.log(`L${n}: đề -> ${de} | lời giải -> ${await V('KetQua')} trạng thái=${await V('TrangThaiGame')}`);
}
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
