// In file HTML ra PDF A4 bằng Chrome không màn hình. node tools/in_pdf.mjs <vào.html> <ra.pdf>
import fs from 'node:fs'; import { spawn } from 'node:child_process'; import { pathToFileURL } from 'node:url';
const [, , VAO, RA] = process.argv;
const CHROME = [process.env.USERPROFILE + '/.cache/puppeteer/chrome/win64-148.0.7778.167/chrome-win64/chrome.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(p => fs.existsSync(p));
const PORT = 9500 + Math.floor(Math.random() * 90), sleep = ms => new Promise(r => setTimeout(r, ms));
const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + process.env.TEMP + '/chrome-in-pdf-' + PORT, 'about:blank'], { stdio: 'ignore' });
setTimeout(() => { console.error('quá giờ, dừng'); ch.kill(); process.exit(1); }, +(process.env.HAN || 50) * 1000).unref();
let tab; for (let i = 0; i < 80 && !tab; i++) { try { tab = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find(t => t.type === 'page'); } catch { } if (!tab) await sleep(200); }
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const cho = {}; let xong; const tai = new Promise(r => xong = r);
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.method === 'Page.loadEventFired') xong(); if (cho[d.id]) cho[d.id](d); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; cho[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
await cmd('Page.enable'); await cmd('Page.navigate', { url: pathToFileURL(VAO).href }); await tai;
await cmd('Runtime.evaluate', { expression: 'document.fonts.ready.then(() => 1)', awaitPromise: true });
const r = await cmd('Page.printToPDF', { printBackground: true, preferCSSPageSize: true, generateDocumentOutline: true, generateTaggedPDF: true, transferMode: 'ReturnAsStream' });
if (r.error) { console.error(r.error); ch.kill(); process.exit(1); }
// đọc từng khúc: PDF vài MB gửi một lần thì WebSocket đứng
const khuc = []; for (; ;) { const k = (await cmd('IO.read', { handle: r.result.stream, size: 500000 })).result; khuc.push(Buffer.from(k.data, k.base64Encoded ? 'base64' : 'utf8')); if (k.eof) break; }
fs.writeFileSync(RA, Buffer.concat(khuc));
ch.kill(); process.exit(0);
