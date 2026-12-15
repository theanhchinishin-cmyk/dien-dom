// Máy chơi thử cho người chơi ảo (subagent / Antigravity): mở game trong Chrome không giao diện, điều khiển bằng HTTP.
// Chạy:  node _x/bot/choi_server.mjs <thư mục build> <cổng điều khiển> <thư mục ảnh>
// Lệnh (curl http://127.0.0.1:<cổng>/...):
//   /anh?ten=abc          chụp màn hình -> <thư mục ảnh>/abc.png (trả về đường dẫn)
//   /bam?x=..&y=..        bấm chuột trái      /phai?x=..&y=..   bấm chuột phải
//   /keo?x1=..&y1=..&x2=..&y2=..   giữ chuột trái kéo từ (x1,y1) thả ở (x2,y2)
//   /phim?k=r             bấm phím           /cho?ms=1000      chờ
//   /trangthai            scene, màn, lời Đóm, trạng thái, kết quả kiểm tra
//   /mokhoa?man=N         (chỉ người kiểm thử) mở khóa tới màn N      /vao?scene=Level5  (chỉ người kiểm thử) vào thẳng scene
//   /tat                  tắt máy
// Tọa độ = điểm ảnh trên ảnh chụp (1280×720).
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const ROOT = path.resolve(process.argv[2]); const CPORT = +process.argv[3]; const OUT = path.resolve(process.argv[4]); fs.mkdirSync(OUT, { recursive: true });
const CHROME = process.env.USERPROFILE + '/.cache/puppeteer/chrome/win64-148.0.7778.167/chrome-win64/chrome.exe';
const mime = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/, '/index.html')); if (f.endsWith('nhac_nen.mp3')) { s.writeHead(404); s.end(); return; } fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); s.end(); } else { s.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream' }); s.end(d); } }); }).listen(0);
const PORT = CPORT + 100;
const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--window-size=1280,720', '--user-data-dir=' + process.env.TEMP + '/cdp-choi-' + CPORT + '-' + Date.now(), '--autoplay-policy=no-user-gesture-required', `http://127.0.0.1:${srv.address().port}/index.html`]);
const sleep = ms => new Promise(r => setTimeout(r, ms)); let tabs;
for (let i = 0; i < 80; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (tabs.find(t => t.type === 'page')) break; } catch { } await sleep(250); }
const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = {}; const errors = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (pend[d.id]) { pend[d.id](d.result); delete pend[d.id]; } if (d.method === 'Runtime.exceptionThrown') errors.push(d.params.exceptionDetails.text); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async e => { const r = await cmd('Runtime.evaluate', { expression: e, returnByValue: true }); if (!r) return null; return r.exceptionDetails ? 'ERR' : r.result.value; };
await cmd('Runtime.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false }); await sleep(3000);
for (let i = 0; i < 60; i++) { const ok = await ev(`(() => { if (!window.gdjs || !gdjs.RuntimeScene) return false; const p = gdjs.RuntimeScene.prototype; if (p.__hook) return true; const o = p.renderAndStep; p.renderAndStep = function(...a){ window.__g = this.getGame(); return o.apply(this, a); }; p.__hook = 1; return true; })()`); if (ok === true) break; await sleep(250); }
const ME = (type, x, y, button, buttons) => cmd('Input.dispatchMouseEvent', { type, x, y, button, buttons, clickCount: 1 });
const mv = (x, y, b = 'none', bs = 0) => ME('mouseMoved', x, y, b, bs);
const bam = async (x, y, nut = 'left') => { const bs = nut === 'left' ? 1 : 2; await mv(x, y); await sleep(80); await ME('mousePressed', x, y, nut, bs); await sleep(110); await ME('mouseReleased', x, y, nut, 0); await sleep(500); };
const keo = async (x1, y1, x2, y2) => { await mv(x1, y1); await sleep(80); await ME('mousePressed', x1, y1, 'left', 1); await sleep(120);
  for (let i = 1; i <= 10; i++) { await mv(x1 + (x2 - x1) * i / 10, y1 + (y2 - y1) * i / 10, 'left', 1); await sleep(40); } await sleep(100); await ME('mouseReleased', x2, y2, 'left', 0); await sleep(600); };
const SC = `window.__g.getSceneStack().getCurrentScene()`;
const trangthai = () => ev(`(() => { try { const s = ${SC}, g = window.__g.getVariables(); const v = n => { try { return s.getVariables().get(n).getAsString() } catch { return '' } };
  const t = s.getObjects('TxtThoai') && s.getObjects('TxtThoai')[0]; return { scene: s.getName(), man: g.get('LevelHienTai').getAsNumber(), doMNoi: t ? t.getString() : '', trangThai: v('TrangThaiGame'), ketQuaKiemTra: v('KetQua'), soLanSai: v('SoLanSai'), moKhoaToiMan: g.get('MoKhoa').getAsNumber() } } catch (e) { return { loi: String(e) } } })()`);
http.createServer(async (q, s) => {
  const u = new URL(q.url, 'http://x'); const p = Object.fromEntries(u.searchParams); const n = k => Math.round(+p[k]); let kq = 'ok';
  try {
    switch (u.pathname) {
      case '/anh': { await mv(2, 2); await sleep(150); const r = await cmd('Page.captureScreenshot', { format: 'png' }); const f = path.join(OUT, (p.ten || 'anh') + '.png'); fs.writeFileSync(f, Buffer.from(r.data, 'base64')); kq = f; break; }
      case '/bam': await bam(n('x'), n('y')); break;
      case '/phai': await bam(n('x'), n('y'), 'right'); break;
      case '/keo': await keo(n('x1'), n('y1'), n('x2'), n('y2')); break;
      case '/phim': { const k = p.k || 'r'; await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: 'Key' + k.toUpperCase(), windowsVirtualKeyCode: k.toUpperCase().charCodeAt(0) }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: 'Key' + k.toUpperCase(), windowsVirtualKeyCode: k.toUpperCase().charCodeAt(0) }); await sleep(400); break; }
      case '/cho': await sleep(Math.min(n('ms') || 1000, 15000)); break;
      case '/trangthai': kq = JSON.stringify(await trangthai(), null, 1); break;
      case '/mokhoa': kq = String(await ev(`(() => { window.__g.getVariables().get('MoKhoa').setNumber(${n('man')}); return 1 })()`)); break;
      case '/vao': kq = String(await ev(`(() => { window.__g.getSceneStack().replace(${JSON.stringify(p.scene)}, true); return 1 })()`)); await sleep(1500); break;
      case '/tat': s.end('tắt'); ch.kill(); process.exit(0);
      default: kq = 'lệnh không có: ' + u.pathname;
    }
  } catch (e) { kq = 'lỗi: ' + e; }
  s.writeHead(200, { 'content-type': 'text/plain; charset=utf-8' }); s.end(String(kq) + '\n');
}).listen(CPORT, '127.0.0.1');
console.log('sẵn sàng ở cổng', CPORT);
