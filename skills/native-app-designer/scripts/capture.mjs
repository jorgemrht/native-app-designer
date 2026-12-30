#!/usr/bin/env node
/* Draws every screen of a design and joins the pictures in sheets, to be looked at one by one. No dependencies: it serves
   the folder on 127.0.0.1 and drives a Chromium with no window. Needs Node 22 and a Chrome or Chromium (or $CHROMIUM).

   node capture.mjs <docs/design> <out> [--platforms ios,macos] [--screens a,b] [--appearance light,dark]
        [--text AX5 (Android: 1.5 or 2; Apple Watch: AX3)] [--lang es] [--device ios=iphone-17e] [--audit]
        [--views]   also Flow, Components and Palette, whole, as view--<platform>--<view>--<appearance>.png
   node capture.mjs <docs/design> <out> --options      the page to choose from (options.html): the board in light and dark,
        the main screens of every design in the recommended palette, and options-audit.json
   node capture.mjs <docs/design> <out> --structure    structure.html, the grey-block picture, in light and dark
   node capture.mjs <docs/design> <out> --icon --compare   every icon/option-*.svg side by side, at 256, 60 and 29
   node capture.mjs <docs/design> <out> --icon         icon/app-icon.svg as PNG (1024) and one sheet at real sizes, cut as
        each system of the design cuts it (run icon.py build first); with Android, also icon/google-play/ (512)

   A screen with a split view also gets sheet--<platform>--<screen>--sidebar--…: iPad in landscape, with the sidebar hidden, shown over
   the usual size and in a narrow window; Mac with the sidebar hidden. Look at them: people see all of these.

   Writes <out>/sheet--<platform>--<screen>--<appearance>--<n>.png, one picture per state beside them, audit.json with
   --audit, and js-errors.txt. Exit 1 if a page had a JavaScript error, 2 if it could not finish; what the audit finds is
   printed, not an exit code. Keep <out> outside the design's folder. */
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import zlib from 'node:zlib';
import { spawn } from 'node:child_process';

const [design, out, ...rest] = process.argv.slice(2);
const HELP = fs.readFileSync(new URL(import.meta.url), 'utf8').split('/*')[1].split('*/')[0];
if (design === '--help' || design === '-h') { console.log(HELP.trim()); process.exit(0); }
if (!design || !out) { console.error(HELP.trim()); process.exit(2); }
const opt = {}; for (let i = 0; i < rest.length; i++) if (rest[i].startsWith('--')) opt[rest[i].slice(2)] = rest[i + 1] && !rest[i + 1].startsWith('--') ? rest[++i] : true;
const list = (v) => (typeof v === 'string' ? v.split(',') : null);
const root = path.resolve(design);

function browser() {
  if (process.env.CHROMIUM) return process.env.CHROMIUM;
  for (const base of [path.join(os.homedir(), 'Library/Caches/ms-playwright'), path.join(os.homedir(), '.cache/ms-playwright')])
    for (const d of fs.existsSync(base) ? fs.readdirSync(base).filter((x) => x.startsWith('chromium_headless_shell')).sort().reverse() : [])
      for (const s of fs.readdirSync(path.join(base, d))) for (const b of ['chrome-headless-shell', 'headless_shell']) { const f = path.join(base, d, s, b); if (fs.existsSync(f)) return f; }
  const known = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find((f) => fs.existsSync(f));
  if (known) return known;
  console.error('No Chrome or Chromium found: name one in $CHROMIUM, or take the screenshots with the browser you drive'); process.exit(3);
}
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png' };
const server = http.createServer((q, r) => {
  let rel; try { rel = path.normalize(decodeURIComponent(new URL(q.url, 'http://x').pathname)).replace(/^\/+/, ''); } catch { r.writeHead(400); return r.end(); }
  let f = path.join(root, rel);
  if (rel.startsWith('__out/')) f = path.join(path.resolve(out), rel.slice(6));
  if ((!f.startsWith(root) && !f.startsWith(path.resolve(out))) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream', 'cache-control': 'no-store' }); fs.createReadStream(f).pipe(r);
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const origin = 'http://127.0.0.1:' + server.address().port;
fs.mkdirSync(out, { recursive: true });
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'capture-'));
let proc = null, ending = false;
const finish = async (code) => { if (ending) return; ending = true; proc?.kill(); server.close(); await new Promise((r) => setTimeout(r, 400)); fs.rmSync(profile, { recursive: true, force: true, maxRetries: 3 }); process.exit(code); };
const stop = (e) => { if (!ending) console.error('capture stopped: ' + (e?.message || e)); finish(2); };
process.on('uncaughtException', stop); process.on('unhandledRejection', stop);
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(signal, () => stop(signal));
const plain = (x) => String(x).replace(/[^\p{L}\p{N}_.-]+/gu, '-');
proc = spawn(browser(), ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + profile, '--hide-scrollbars', '--no-first-run', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const wsUrl = await new Promise((ok, no) => { let b = ''; proc.stderr.on('data', (d) => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) ok(m[0]); }); proc.on('error', no); proc.on('exit', () => { no(new Error('Chromium did not start: ' + b)); stop('Chromium closed'); }); });
const ws = new WebSocket(wsUrl); await new Promise((ok) => ws.addEventListener('open', ok));
let n = 0; const waiting = new Map(), errors = new Set();
ws.addEventListener('message', (e) => {
  const m = JSON.parse(e.data);
  if (m.id && waiting.has(m.id)) { const [ok, no] = waiting.get(m.id); waiting.delete(m.id); m.error ? no(new Error(m.error.message)) : ok(m.result); }
  if (m.method === 'Runtime.exceptionThrown') errors.add(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
});
const inside = (file, data) => {
  const base = fs.realpathSync(root), up = (d) => (fs.existsSync(d) ? fs.realpathSync(d) : path.join(up(path.dirname(d)), path.basename(d)));
  if (!(up(path.dirname(file)) + path.sep).startsWith(base + path.sep) || fs.lstatSync(file, { throwIfNoEntry: false })?.isSymbolicLink()) throw new Error(file + ' is a symbolic link or leaves ' + root + ': not written');
  fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, data);
};
const call = (session, method, params = {}) => new Promise((ok, no) => { const id = ++n; waiting.set(id, [ok, no]); ws.send(JSON.stringify({ id, method, params, sessionId: session })); });
const settle = 'new Promise(r=>{const g=()=>document.readyState==="complete"&&document.fonts.status==="loaded"?requestAnimationFrame(()=>setTimeout(r,120)):setTimeout(g,30);g()})';
let turn = 0;
async function page() {
  const { targetId } = await call(undefined, 'Target.createTarget', { url: 'about:blank' });
  const session = (await call(undefined, 'Target.attachToTarget', { targetId, flatten: true })).sessionId, send = (m, p) => call(session, m, p);
  await send('Page.enable'); await send('Runtime.enable'); await send('Emulation.setFocusEmulationEnabled', { enabled: true });
  await send('Emulation.setDeviceMetricsOverride', { width: 2600, height: 1800, deviceScaleFactor: 1, mobile: false });
  const js = async (expression) => { const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
  const go = async (make) => { const id = 't' + ++turn + '_'; await send('Page.navigate', { url: make(id) }); for (let i = 0; i < 200; i++) { try { if (await js('location.href.includes(' + JSON.stringify(id) + ')')) break; } catch {} await new Promise((r) => setTimeout(r, 25)); } await js(settle); };
  const shoot = async (clip, file) => { const { data } = await send('Page.captureScreenshot', { format: 'png', clip: { ...clip, scale: 1 }, captureBeyondViewport: true }); fs.writeFileSync(path.join(out, file), Buffer.from(data, 'base64')); };
  return { js, go, shoot };
}

if (opt.icon) {
  const pg = await page(), folder = path.join(root, 'icon'), files = ['app-icon', 'app-icon-dark'].filter((f) => fs.existsSync(path.join(folder, f + '.svg')));
  const rivals = opt.compare && fs.existsSync(folder) ? fs.readdirSync(folder).filter((f) => /^option-.*\.svg$/.test(f)).sort() : [];
  if (opt.compare ? !rivals.length : !files.length) { console.error(opt.compare ? 'no icon/option-*.svg in ' + root : 'no icon/app-icon.svg in ' + root); await finish(2); }
  const has = (f) => fs.existsSync(path.join(folder, f)), blank = async (body, bg) => { const f = path.join(out, 'icon-page.html'); fs.writeFileSync(f, `<!doctype html><meta charset=utf-8><style>body{margin:0;background:${bg};font:600 14px system-ui;color:#fff}img{display:block}</style>${body}`); await pg.go((id) => `${origin}/__out/icon-page.html?${id}`); await pg.js('Promise.all([...document.images].map((i)=>i.decode()))'); fs.unlinkSync(f); };
  const spec = path.join(root, 'design.spec.json'), asked = list(opt.platforms) || (fs.existsSync(spec) && JSON.parse(fs.readFileSync(spec, 'utf8')).platforms) || [has('apple') && 'ios', has('watch') && 'watchos', has('android') && 'android', has('tvos') && 'tvos'].filter(Boolean);
  const wants = (...p) => p.some((x) => asked.includes(x));
  const data = (f) => 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(folder, f)).toString('base64');
  if (!opt.compare) for (const f of files) { await blank(`<img src="${data(f + '.svg')}" width=1024 height=1024>`, '#fff'); await pg.shoot({ x: 0, y: 0, width: 1024, height: 1024 }, `${f}-1024.png`); }
  if (wants('android') && !opt.compare) await pg.js(`(async()=>{const i=new Image();i.src=${JSON.stringify(data('app-icon.svg'))};await i.decode();const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.drawImage(i,0,0,512,512);return [...x.getImageData(0,0,512,512).data].map((v)=>String.fromCharCode(v)).join('')})()`).then((raw) => { const px = Buffer.from(raw, 'latin1'), rows = Buffer.alloc(512 * 2049), be = (n) => { const b = Buffer.alloc(4); b.writeUInt32BE(n >>> 0); return b; }; for (let y = 0; y < 512; y++) px.copy(rows, y * 2049 + 1, y * 2048, (y + 1) * 2048); const chunk = (t, d) => { const b = Buffer.concat([Buffer.from(t), d]); return Buffer.concat([be(d.length), b, be(zlib.crc32(b))]); }; inside(path.join(folder, 'google-play', 'app-icon-512.png'), Buffer.concat([Buffer.from('89504e470d0a1a0a', 'hex'), chunk('IHDR', Buffer.concat([be(512), be(512), Buffer.from([8, 6, 0, 0, 0])])), chunk('IDAT', zlib.deflateSync(rows, { level: 9 })), chunk('IEND', Buffer.alloc(0))])); });
  const cut = (f, n, r) => `<div style="width:${n}px;height:${n}px;border-radius:${r};overflow:hidden"><img src="${data(f)}" width=${n} height=${n}></div>`, row = (t, items) => `<p style="margin:0 0 8px">${t}</p><div style="display:flex;gap:26px;align-items:flex-end;margin-bottom:26px">${items.join('')}</div>`;
  const adaptive = (n, r, l) => `<div style="position:relative;width:${n}px;height:${n}px;border-radius:${r};overflow:hidden;${l ? 'background:#d6e3f8' : ''}">${(l || ['background', 'foreground']).map((x) => `<img style="position:absolute;left:${-n / 4}px;top:${-n / 4}px" src="${data('android/ic_launcher_' + x + '.svg')}" width=${n * 1.5} height=${n * 1.5}>`).join('')}</div>`;
  let body = ''; if (opt.compare) for (const f of rivals) body += row(f.replace('.svg', ''), [256, 60, 29].map((n) => cut(f, n, '23%')).concat(`<div style="filter:grayscale(1)">${cut(f, 120, '23%')}</div>`));
  else if (wants('ios', 'ipados', 'macos') || !asked.length) for (const f of files) body += row((f.endsWith('dark') ? 'dark' : 'light') + ' · 256, 120, 80, 58, 40, 29', [256, 120, 80, 58, 40, 29].map((n) => cut(f + '.svg', n, '23%')));
  if (!opt.compare && wants('ios', 'ipados', 'macos')) body += row('without colour: do the layers still read?', files.map((f) => `<div style="filter:grayscale(1)">${cut(f + '.svg', 120, '23%')}</div>`));
  if (!opt.compare && wants('watchos') && has('watch')) body += row('watch, a circle', [128, 64, 44].map((n) => cut('app-icon.svg', n, '50%')));
  if (!opt.compare && wants('android') && has('android')) body += row('Android: circle, squircle, one colour, small', [adaptive(128, '50%'), adaptive(128, '32%'), adaptive(128, '50%', ['monochrome']), adaptive(48, '50%'), adaptive(32, '50%')]);
  if (!opt.compare && wants('tvos') && has('tvos')) body += row('Apple TV', [`<div style="position:relative;width:400px;height:240px;border-radius:26px;overflow:hidden">${fs.readdirSync(path.join(folder, 'tvos')).filter((x) => x.endsWith('.svg')).sort().map((x) => `<img style="position:absolute;inset:0" src="${data('tvos/' + x)}" width=400 height=240>`).join('')}</div>`]);
  const others = ['#fff,#e2483d,50%', '#35a56f,#fff,22%', '#f4c430,#3b2f00,0', '#6a5acd,#fff,50%', '#111,#fff,22%'].map((x) => { const [bg, fg, r] = x.split(','); return `<div style="width:60px;height:60px;border-radius:23%;background:${bg};display:grid;place-items:center"><div style="width:26px;height:26px;border-radius:${r};background:${fg}"></div></div>`; });
  if (!opt.compare) body += row('beside other icons, at 60', [others[0], others[1], cut('app-icon.svg', 60, '23%'), others[2], ...(has('app-icon-dark.svg') ? [others[3], cut('app-icon-dark.svg', 60, '23%')] : []), others[4]]);
  await blank(`<div id=s style="padding:28px;width:max-content;background:linear-gradient(160deg,#6d8fb3,#3d4a66)">${body}</div>`, '#3d4a66');
  await pg.shoot(await pg.js('(()=>{const r=document.getElementById("s").getBoundingClientRect();return{x:0,y:0,width:r.width,height:r.height}})()'), opt.compare ? 'icon--compare.png' : 'icon--sizes.png');
  console.log(opt.compare ? 'icon--compare.png in ' + out : 'icon--sizes.png, ' + files.map((f) => f + '-1024.png').join(', ') + ' in ' + out + (wants('android') ? '; icon/google-play/app-icon-512.png beside the drawing' : ''));
  await finish(errors.size ? 1 : 0);
}

if (opt.structure) {
  const pg = await page(), done = [];
  if (!fs.existsSync(path.join(root, 'structure.html'))) { console.error('no structure.html in ' + root + ': kit.py structure creates it'); await finish(2); }
  for (const a of ['light', 'dark']) { await pg.go((id) => `${origin}/structure.html?${id}#${a}`); const f = `structure--${a}.png`; await pg.shoot(await pg.js('(()=>{document.body.style.width="max-content";document.body.style.maxWidth="2000px";const r=document.body.getBoundingClientRect();return{x:0,y:0,width:r.width,height:r.height}})()'), f); done.push(path.join(out, f)); }
  const cut = await pg.js('[...document.querySelectorAll(".f *")].filter((e)=>e.children.length===0&&e.textContent&&e.scrollWidth>e.clientWidth+1).map((e)=>e.textContent)');
  console.log(done.join('\n')); if (cut.length) console.log('text that does not fit: ' + cut.join(', ')); if (errors.size) console.log('JavaScript errors:', [...errors].join('\n'));
  await finish(errors.size ? 1 : 0);
}

if (opt.options) {
  const pg = await page(), cfg = JSON.parse(fs.readFileSync(path.join(root, 'options.html'), 'utf8').match(/<script[^>]*id="pd-config"[^>]*>([\s\S]*?)<\/script>/)[1]), O = cfg.options, done = [];
  const palette = O.recommended?.palette || O.palettes[0].id, box = (id) => `(()=>{const r=document.getElementById('${id}').getBoundingClientRect();return{x:Math.max(0,r.x+scrollX-16),y:r.y+scrollY-16,width:r.width+32,height:r.height+32}})()`;
  for (const p of cfg.platforms) {
    for (const a of ['light', 'dark']) { await pg.go((id) => `${origin}/options.html?${id}#a=${a}&p=${p}&c=${palette}`); await pg.js('po.audit().renders'); const f = `options--${plain(p)}--board--${a}.png`; await pg.shoot(await pg.js(box('po-board')), f); done.push(f); }
    for (const d of O.designs) for (const q of O.palettes) { await pg.go((id) => `${origin}/options.html?${id}#a=light&p=${p}&d=${d.id}&c=${q.id}`); const f = `options--${plain(p)}--${plain(d.id)}${plain(q.id)}.png`; await pg.shoot(await pg.js(box('po-detail')), f); done.push(f); }
  }
  const r = await pg.js('JSON.parse(JSON.stringify(po.audit()))'), where = {}; fs.writeFileSync(path.join(out, 'options-audit.json'), JSON.stringify(r, null, 1));
  console.log('options audit', JSON.stringify(r.counts), r.renders + ' renders'); 
  for (const f of r.findings) { const k = [f.severity, f.check, f.design, f.screen, f.element].join('|'); (where[k] ||= { f, at: new Set() }).at.add(f.palette + ' ' + f.appearance); }
  for (const { f, at } of Object.values(where)) console.log(`${f.severity}  ${f.check}  ${f.design} › ${f.screen}  “${f.element}”  ${f.detail}  [palette ${[...at].join(', ')}]`);
  console.log(done.join('\n')); if (errors.size) console.log('JavaScript errors:', [...errors].join('\n'));
  await finish(errors.size ? 1 : 0);
}

const html = fs.readFileSync(path.join(root, 'design.html'), 'utf8');
const spec = JSON.parse(html.match(/<script[^>]*id="pd-config"[^>]*>([\s\S]*?)<\/script>/)[1]);
const platforms = list(opt.platforms) || spec.platforms, looks = ['light', 'dark'].includes(spec.appearance) ? [spec.appearance] : list(opt.appearance) || ['light', 'dark'], only = list(opt.screens);
const devices = Object.fromEntries((list(opt.device) || []).map((x) => x.split('=')));
const index = [], jobs = [];
const SIZES = { android: ['0.85', '1', '1.15', '1.3', '1.5', '1.8', '2'], watchos: ['Large', 'xLarge', 'AX1', 'AX3'] }, APPLE = ['xSmall', 'Small', 'Medium', 'Large', 'xLarge', 'xxLarge', 'xxxLarge', 'AX1', 'AX2', 'AX3', 'AX4', 'AX5'];
if (typeof opt.text === 'string') for (const p of platforms) { const all = SIZES[p] || (['ios', 'ipados'].includes(p) ? APPLE : []); if (!all.includes(opt.text)) console.log(`NOTE ${p}: no text size «${opt.text}», drawn at the normal one` + (all.length ? `; use one of ${all.join(', ')}` : '')); }
for (const p of platforms) for (const s of spec.screens) if (!s.system && (!only || only.includes(s.id)) && (!s.platforms || s.platforms.includes(p))) for (const a of p === 'watchos' ? ['dark'] : looks) jobs.push([p, s, a]);
async function sheet({ js, go, shoot }, [p, s, a]) {
  const on = s.statesOn || {}, states = (s.states?.length ? s.states : ['default']).filter((x) => !on[x] || on[x].includes(p));
  const cells = await cellsOf(states.map((st) => ({ st })));
  let views = [];
  if (cells.length && await js(`!!document.querySelector('[data-sidebar]')`)) {
    const st = states[0];
    views = await cellsOf(p === 'ipados' ? [{ st, tag: 'landscape', more: { o: 'landscape', sb: 'auto' } }, { st, tag: 'landscape, sidebar hidden', more: { o: 'landscape', sb: 'hidden' } }, { st, tag: 'portrait, sidebar shown', more: { sb: 'shown' } }, { st, tag: 'narrow window', more: { d: 'ipad-window' } }] : [{ st, tag: 'sidebar hidden', more: { sb: 'hidden' } }]);
  }
  await join(cells, ''); await join(views, 'sidebar--');
  async function cellsOf(wanted) { const cells = []; for (const { st, tag, more } of wanted) {
    const h = new URLSearchParams({ v: 'screens', sm: 'gallery', p, s: s.id, st, a, n: 'off', l: typeof opt.lang === 'string' ? opt.lang : spec.languages?.[0] || 'en', ...(typeof opt.text === 'string' ? { t: opt.text } : {}), ...(devices[p] ? { d: devices[p] } : {}), ...more });
    await go((id) => `${origin}/design.html?${id}#${h}`);
    const box = await js(`(()=>{const e=document.querySelector('.pd-screen');if(!e||e.closest('[data-missing]'))return null;const r=e.getBoundingClientRect();return{x:r.x+scrollX-12,y:r.y+scrollY-12,width:r.width+24,height:r.height+24}})()`);
    if (!box) continue;
    const file = [p, s.id, st, ...(tag ? [tag.replace(/[ ,]+/g, '-')] : []), a].map(plain).join('--') + '.png'; await shoot(box, file); cells.push({ file, st: tag || st, w: box.width });
  } return cells; }
  async function join(cells, kind) {
  const per = cells[0]?.w > 600 ? 2 : 4;
  for (let i = 0, k = 1; i < cells.length; i += per, k++) {
    const part = cells.slice(i, i + per), name = `sheet--${plain(p)}--${plain(s.id)}--${kind}${plain(a)}--${k}`, w = per === 2 ? 760 : 400;
    fs.writeFileSync(path.join(out, name + '.html'), `<!doctype html><meta charset=utf-8><style>body{margin:16px;font:600 15px system-ui;background:#8a8f98;color:#fff;display:flex;gap:16px;width:max-content;align-items:flex-start}img{display:block;width:${w}px;margin-top:6px}</style>` + part.map((c) => `<div>${p} · ${s.id} · ${c.st} · ${a}<img src="${c.file}"></div>`).join(''));
    await go((id) => `${origin}/__out/${name}.html?${id}`);
    await shoot(await js('({x:0,y:0,width:document.body.offsetWidth+32,height:document.body.offsetHeight+32})'), name + '.png');
    fs.unlinkSync(path.join(out, name + '.html')); index.push(name + '.png');
  } }
}
let audit = null;
const work = Array.from({ length: Math.min(4, jobs.length) }, async () => { const pg = await page(); while (jobs.length) await sheet(pg, jobs.shift()); });
if (opt.audit) work.push((async () => { const pg = await page(); await pg.go((id) => `${origin}/design.html?${id}#v=screens`); audit = await pg.js('Promise.resolve(pd.audit()).then(x=>JSON.parse(JSON.stringify(x)))'); })());
if (opt.views) work.push((async () => { const pg = await page(); for (const p of platforms) for (const v of ['flow', 'components', 'palette']) for (const a of p === 'watchos' ? ['dark'] : looks) {
  await pg.go((id) => `${origin}/design.html?${id}#${new URLSearchParams({ v, p, a, l: typeof opt.lang === 'string' ? opt.lang : spec.languages?.[0] || 'en' })}`);
  await pg.shoot(await pg.js('({x:0,y:0,width:Math.min(2400,Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)),height:Math.min(6000,document.documentElement.scrollHeight)})'), `view--${plain(p)}--${v}--${plain(a)}.png`); } })());
await Promise.all(work);
if (audit) { fs.writeFileSync(path.join(out, 'audit.json'), JSON.stringify(audit, null, 1)); console.log('audit', JSON.stringify(audit.counts), audit.renders + ' renders, ' + (audit.waived || []).length + ' waived'); for (const f of audit.findings) console.log(`${f.severity}  ${f.check}  ${f.platform} › ${f.screen}  ${f.element}  ${f.detail}  [${f.where.join(' | ')}] ×${f.count}`); }
fs.writeFileSync(path.join(out, 'js-errors.txt'), [...errors].join('\n'));
console.log(`${index.length} sheets in ${out}; JavaScript errors: ${errors.size}`);
await finish(errors.size ? 1 : 0);
