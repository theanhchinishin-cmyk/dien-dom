// Đợt 36 (19/12): phần chung cho bot chơi thử từ đầu đến cuối. Mở game trong Chrome không màn hình, trả về các hàm điều khiển.
// Server trả lời theo khúc (Range) để video chạy và tua được.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
export async function moGame(ROOT, OUT) {
  fs.mkdirSync(OUT, { recursive: true });
  const CHROME = process.env.USERPROFILE + '/.cache/puppeteer/chrome/win64-148.0.7778.167/chrome-win64/chrome.exe';
  const mime = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg' };
  const thieuFile = [];
  const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { if (!/favicon/.test(f)) thieuFile.push(q.url); s.writeHead(404); s.end(); return; } const ty = mime[path.extname(f)] || 'application/octet-stream'; const r = /bytes=(\d*)-(\d*)/.exec(q.headers.range || ''); if (r) { const a = r[1] ? +r[1] : 0, b = r[2] ? +r[2] : d.length - 1; s.writeHead(206, { 'content-type': ty, 'accept-ranges': 'bytes', 'content-range': `bytes ${a}-${b}/${d.length}`, 'content-length': b - a + 1 }); s.end(d.subarray(a, b + 1)); } else { s.writeHead(200, { 'content-type': ty, 'accept-ranges': 'bytes', 'content-length': d.length }); s.end(d); } }); }).listen(0);
  const PORT = 9300 + Math.floor(Math.random() * 90);
  const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--window-size=1280,720', '--user-data-dir=' + process.env.TEMP + '/cdp-d36-' + Date.now(), '--autoplay-policy=no-user-gesture-required', `http://127.0.0.1:${srv.address().port}/index.html`]);
  const sleep = ms => new Promise(r => setTimeout(r, ms)); let tabs;
  for (let i = 0; i < 60; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (tabs.find(t => t.type === 'page')) break; } catch { } await sleep(250); }
  const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pend = {}; const errors = [];
  ws.onmessage = m => { const d = JSON.parse(m.data); if (pend[d.id]) { pend[d.id](d.result); delete pend[d.id]; } if (d.method === 'Runtime.exceptionThrown') errors.push((d.params.exceptionDetails.exception || {}).description || d.params.exceptionDetails.text); if (d.method === 'Runtime.consoleAPICalled' && (d.params.type === 'error' || d.params.type === 'warning')) errors.push(d.params.type + ': ' + d.params.args.map(a => a.value ?? a.description).join(' ')); };
  const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async e => { const r = await cmd('Runtime.evaluate', { expression: e, returnByValue: true }); if (!r) return 'ERR noresult'; return r.exceptionDetails ? 'ERR ' + (r.exceptionDetails.exception || {}).description : r.result.value; };
  await cmd('Runtime.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false }); await sleep(3000);
  const hook = async () => { for (let i = 0; i < 80; i++) { const ok = await ev(`(() => { if (!window.gdjs || !gdjs.RuntimeScene) return false; const p = gdjs.RuntimeScene.prototype; if (p.__hook) return true; const o = p.renderAndStep; p.renderAndStep = function(...a){ window.__g = this.getGame(); return o.apply(this, a); }; p.__hook = 1; return true; })()`); if (ok === true) break; await sleep(250); }
    for (let i = 0; i < 80 && !(await ev('!!window.__g')); i++) await sleep(250); };
  await hook();
  const SC = `window.__g.getSceneStack().getCurrentScene()`;
  const KEYS = { F2: 113, r: 82, Escape: 27 };
  const h = {
    sleep, ev, cmd, errors, thieuFile, SC, hook,
    dong: () => { ch.kill(); srv.close(); },
    key: async k => { const c = KEYS[k]; await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(300); },
    mv: (x, y) => cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none', buttons: 0 }),
    shot: async n => { const r = await cmd('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, n + '.png'), Buffer.from(r.data, 'base64')); },
    V: n => ev(`(() => { try { return ${SC}.getVariables().get('${n}').getAsString(); } catch { return null } })()`),
    GV: n => ev(`(() => { try { return window.__g.getVariables().get('${n}').getAsString(); } catch { return null } })()`),
    tenScene: () => ev(`${SC}.getName()`),
    thoai: () => ev(`(() => { const o = ${SC}.getObjects('TxtThoai')[0]; return o ? o.getString() : '' })()`),
    // tâm theo khung bao (đúng cả với hình đặt gốc ở giữa như nút CÀI ĐẶT)
    tam: o => ev(`(() => { const o = ${SC}.getObjects('${o}').find(o => o.isVisible()) || ${SC}.getObjects('${o}')[0]; if (!o) return null; const a = o.getAABB(); return [Math.round((a.min[0] + a.max[0]) / 2), Math.round((a.min[1] + a.max[1]) / 2)] })()`),
    txt: n => ev(`(() => { const o = ${SC}.getObjects('${n}').filter(o => o.isVisible()); return o.length ? o.map(o => o.getString()).join(' / ') : null })()`),
    dem: n => ev(`${SC}.getObjects('${n}').filter(o => o.isVisible()).length`),
    dem2: n => ev(`${SC}.getObjects('${n}').length`),
    // mọi chữ đang hiện trên màn hình (đối tượng chữ), để rà lời thoại
    moiChu: () => ev(`(() => ${SC}.getAdhocListOfAllInstances().filter(o => o.getString && o.isVisible() && (o.getOpacity ? o.getOpacity() > 0 : true)).map(o => [o.getName(), o.getString()]).filter(x => x[1] && x[1].trim()))()`),
  };
  h.click = async (x, y, nut = 'left') => { await h.mv(x, y); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: nut, buttons: nut === 'left' ? 1 : 2, clickCount: 1 }); await sleep(110); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: nut, buttons: 0, clickCount: 1 }); await sleep(350); };
  h.keo = async (a, b) => { await h.mv(a[0], a[1]); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: a[0], y: a[1], button: 'left', buttons: 1, clickCount: 1 }); await sleep(120);
    for (let i = 1; i <= 8; i++) { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a[0] + (b[0] - a[0]) * i / 8, y: a[1] + (b[1] - a[1]) * i / 8, button: 'left', buttons: 1 }); await sleep(40); }
    await sleep(100); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: b[0], y: b[1], button: 'left', buttons: 0, clickCount: 1 }); await sleep(500); };
  h.bam = async ten => { const p = await h.tam(ten); if (!p) return false; await h.click(p[0], p[1]); return true; };
  h.choScene = async (ten, ms = 8000) => { for (let i = 0; i < ms / 200; i++) { if ((await h.tenScene()) === ten) return true; await sleep(200); } return false; };
  h.o = (c, hg) => [40 + 96 * c + 48, 60 + 96 * hg + 48];
  // các món trên bảng
  h.bang = () => ev(`${SC}.getObjects('LinhKien').filter(m => m.getVariables().get('Cot').getAsNumber() >= 0).map(m => { const v = m.getVariables(); return { l: v.get('Loai').getAsString(), c: v.get('Cot').getAsNumber(), h: v.get('Hang').getAsNumber(), hu: v.get('Huong').getAsNumber(), k: v.get('LaKiHieu').getAsNumber(), cd: v.get('CoDinh').getAsNumber(), bat: v.get('Bat').getAsNumber(), lk: v.get('LoaiKhay').getAsString() } })`);
  h.khay = () => ev(`${SC}.getObjects('OKhay').filter(o => o.isVisible()).map(o => { const v = o.getVariables(); return { lk: v.get('LoaiKhay').getAsString(), lv: v.get('LoaiVat').getAsString(), hu: v.get('Huong').getAsNumber(), x: Math.round(o.getX() + o.getWidth() / 2), y: Math.round(o.getY() + o.getHeight() / 2) } })`);
  return h;
}
