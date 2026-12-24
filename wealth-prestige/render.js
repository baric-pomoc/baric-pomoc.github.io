// usage: node render.js <work dir> still <h> <outdir> t1 t2 ...   |   node render.js <work dir> video <h> <out.mp4> <firstFrame> <endFrame>
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process'), { chromium } = require('playwright');
const [work, mode, h, out, ...r] = process.argv.slice(2), FPS = 24, T = { '.srt': 'text/plain', '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
(async () => {
  const srv = http.createServer((q, s) => { const u = q.url.split('?')[0], f = u.startsWith('/nm/') ? path.join(work, 'w/node_modules', u.slice(4)) : u.startsWith('/work/') ? path.join(work, u.slice(6)) : path.join(__dirname, u === '/' ? 'index.html' : u); fs.readFile(f, (e, d) => { s.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); s.end(e ? '' : d); }); });
  await new Promise(k => srv.listen(0, k));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
  p.on('pageerror', e => { console.error('PAGE', e.message, e.stack); process.exit(1); }); p.on('console', m => m.type() === 'error' && console.error('CONSOLE', m.text().slice(0, 1500)));
  await p.goto(`http://localhost:${srv.address().port}/?h=${h}${process.env.THUMB ? '&thumb=' + process.env.THUMB : ''}${process.env.SHORT ? '&short=' + process.env.SHORT : ''}`); await p.waitForFunction('window.ready', null, { timeout: 60000 });
  const shot = t => p.evaluate(t => { frame(t); return document.getElementById('c').toDataURL('image/jpeg', .95).slice(23); }, t).then(s => Buffer.from(s, 'base64'));
  if (mode === 'still') { fs.mkdirSync(out, { recursive: true }); for (let t of r) { if (t.includes('@')) { const [i, k] = t.split('@').map(Number); t = await p.evaluate(([i, k]) => { const [a, b] = shots[i]; return a + (b - a) * k; }, [i, k]).then(x => x.toFixed(2)); } const a = Date.now(); fs.writeFileSync(`${out}/${String(t).padStart(6, '0')}.jpg`, await shot(+t)); console.log(t, Date.now() - a, 'ms'); } }
  else { const [a, z] = r.map(Number), ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', FPS, out + '.part.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] }); const done = new Promise(k => ff.on('close', k));
    for (let f = a; f < z; f++) { const d = await shot(f / FPS); if (!ff.stdin.write(d)) await new Promise(k => ff.stdin.once('drain', k)); if ((f - a) % 24 === 0) fs.writeFileSync(out + '.progress', `${f - a}/${z - a}`); }
    ff.stdin.end(); if (await done) process.exit(1); fs.renameSync(out + '.part.mp4', out); fs.rmSync(out + '.progress', { force: true }); }
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
