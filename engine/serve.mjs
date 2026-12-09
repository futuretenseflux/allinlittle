// Builds, serves dist/ and rebuilds when content or src changes.   PORT=4321 npm start
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
const here = import.meta.dirname, root = path.dirname(here), port = +process.env.PORT || 4321;
const run = () => { const r = spawnSync(process.execPath, [path.join(here, 'build.mjs')], { encoding: 'utf8' }); console.log((r.stdout + r.stderr).trim()); };
run();
let timer;
for (const d of ['spaces', 'engine/src', 'engine/widgets']) fs.watch(path.join(root, d), { recursive: true }, () => { clearTimeout(timer); timer = setTimeout(run, 200); });
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.svg': 'image/svg+xml' };
http.createServer((q, s) => {
  let p = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(root, 'dist', path.normalize(p));
  if (fs.existsSync(path.join(f, 'index.html')) && f.startsWith(path.join(root, 'dist') + path.sep)) { s.writeHead(302, { location: path.posix.normalize(p) + '/' }); return s.end(); }
  if (!f.startsWith(path.join(root, 'dist') + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end('No such page.'); }
  s.writeHead(200, { 'content-type': types[path.extname(f)] ?? 'application/octet-stream', 'cache-control': 'no-cache' });
  fs.createReadStream(f).pipe(s);
}).listen(port, '127.0.0.1', () => console.log(`The book is open at http://localhost:${port}`));
